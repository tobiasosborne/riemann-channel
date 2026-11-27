#!/usr/bin/env python3
"""Build surface.html: the repository as a film of its own making.

Reads the git history of /home/tobias/Projects/riemann-channel strictly read-only (git log,
git cat-file, git ls-files) plus the untracked garden (beds/, tools/) from the file system,
and writes surface.html beside this script with all data inside it.

Model
-----
* One frame per commit, in order of author time. A last, extra frame stands for the working
  folder as it is now (not a commit): the archive moved under deprecated-2026-11-12/ and the
  garden begun.
* "The repository at frame f" is the union of everything written so far on any branch: each
  file is in the state of the latest commit (by time) that wrote it. Branches ran in parallel
  (cloud sessions), so this is the honest "what existed by then" rather than one branch's tree.
* A file's size is its blob size in bytes. Text is carried as per-version line edits for
  written material (Markdown, LaTeX, the db tables, the transcript) and code; machine output
  carries only the opening lines of its latest version.

usage: python3 build.py            (writes surface.html, prints a size report)
"""
import base64, collections, datetime, difflib, gzip, json, os, re, subprocess, sys, time

REPO = '/home/tobias/Projects/riemann-channel'
HERE = os.path.dirname(os.path.abspath(__file__))
ARCHIVE = 'deprecated-2026-11-12/'
SKIP_GARDEN = ('beds/02-interaction-surface/space/', 'beds/02-interaction-surface/structure/',
               'beds/02-interaction-surface/time/')
KEEP_OWN = ('beds/02-interaction-surface/time/NOTES.md', 'beds/02-interaction-surface/time/build.py')

WORD_EXT = {'md', 'tex', 'bib', 'rst'}
CODE_EXT = {'py', 'c', 'h', 'sh', 'gp', 'js', 'mjs', 'jl', 'sage', 'm'}
BINARY_EXT = {'png', 'pdf', 'npz', 'npy', 'webp', 'jpg', 'jpeg', 'gif', 'gz', 'zip', 'ico', 'woff', 'woff2'}

# What text is carried (the page must stay near 8 MB; see NOTES.md):
WORD_LINES = 400       # written words: every version, its first 400 lines
LINE_CHARS = 1600      # any carried line is cut at this many characters
CODE_LINES = 120       # code: the latest version only, its first 120 lines
OUT_HEAD_LINES = 20    # machine output: the opening lines of its latest version
OUT_HEAD_CHARS = 160


def git(*args, inp=None):
    return subprocess.run(['git', '-C', REPO, *args], input=inp, capture_output=True, check=True).stdout


def ext_of(path):
    base = path.rsplit('/', 1)[-1]
    return base.rsplit('.', 1)[-1].lower() if '.' in base else ''


def kind_of(path):
    """0 = written words, 1 = code, 2 = machine output (what code or tools produced)."""
    e = ext_of(path)
    base = path.rsplit('/', 1)[-1]
    if e in WORD_EXT or path.startswith('db/') or path.startswith('transcript/') or base in ('LICENSE',):
        return 0
    if e in CODE_EXT or base in ('Makefile', '.gitignore'):
        return 1
    return 2


def group_of(path):
    """The line of work a file belongs to: a folder one or two levels deep."""
    parts = path.split('/')
    if len(parts) == 1:
        return '(top level)'
    top = parts[0]
    if top == 'beds' and len(parts) > 2:
        if parts[1] == '02-interaction-surface' and len(parts) > 3:
            return 'beds/02-interaction-surface'
        return 'beds/' + parts[1]
    if top in ('notes',):
        return 'notes/' + parts[1] if len(parts) > 2 else 'notes (single files)'
    if top == 'docs':
        return 'docs/worklog' if parts[1] == 'worklog' else 'docs'
    if top == 'report':
        return 'report/sections' if parts[1] == 'sections' else 'report'
    return top


GLOSS = {  # plain words for the top-level folders, written by the designer
    '(top level)': 'the front files: read-me, hand-over, build rules',
    'notes': 'write-ups, one folder per topic',
    'notes (single files)': 'the early write-ups, before topics had folders',
    'report': 'the lab book: its main file and catalogue',
    'report/sections': 'the lab book, one piece per section',
    'db': 'tables: every stated result, definition, symbol and source',
    'docs': 'hand-over archive and index',
    'docs/worklog': 'one log per working day',
    'scripts': 'Python programs',
    'outputs': 'what the programs printed',
    'figures': 'pictures',
    'zst': 'a C program (certified computation)',
    'ihz': 'a second C program',
    'refs': 'fetched papers and the script that fetched them',
    'viz': 'interactive pictures',
    'transcript': 'the founding conversation',
    'data': 'stored numbers',
    'beds': 'the new garden, begun 12 November',
    'tools': 'helpers for the garden',
}


def decode(b):
    return b.decode('utf-8', errors='replace')


def is_binary(path, blob):
    return ext_of(path) in BINARY_EXT or b'\0' in blob[:8000]


def split_lines(text):
    lines = text.split('\n')
    if lines and lines[-1] == '':
        lines.pop()
    return lines


def edit_ops(a, b):
    """Edits turning line list a into b: flat list [start, delete_count, insert_count, *lines]."""
    sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    out = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            continue
        out += [i1, i2 - i1, j2 - j1, *b[j1:j2]]
    return out


def fast_ops(a, b):
    # difflib is quadratic on long, much-edited files; trim the common head and tail first
    n, m = len(a), len(b)
    lo = 0
    while lo < n and lo < m and a[lo] == b[lo]:
        lo += 1
    hi = 0
    while hi < n - lo and hi < m - lo and a[n - 1 - hi] == b[m - 1 - hi]:
        hi += 1
    ops = edit_ops(a[lo:n - hi], b[lo:m - hi])
    i = 0
    while i < len(ops):
        ops[i] += lo
        i += 3 + ops[i + 2]
    return ops


def main():
    t0 = time.time()
    # ---------- commits ----------
    fmt = '%H%x1f%at%x1f%an%x1f%P%x1f%s'
    raw = decode(git('log', '--topo-order', '--reverse', '--format=' + fmt))
    commits = []
    for line in raw.splitlines():
        h, at, an, parents, subj = line.split('\x1f')
        commits.append(dict(h=h, t=int(at), a=an, merge=len(parents.split()) > 1, s=subj))
    order = {c['h']: i for i, c in enumerate(commits)}
    commits.sort(key=lambda c: (c['t'], order[c['h']]))
    idx = {c['h']: i for i, c in enumerate(commits)}

    # ---------- what each commit wrote (diff against its first parent) ----------
    raw = decode(git('log', '--diff-merges=first-parent', '--raw', '--no-renames', '--no-abbrev',
                     '--format=@@@%H'))
    writes = collections.defaultdict(list)  # frame -> [(path, blob or None)]
    cur = None
    for line in raw.splitlines():
        if line.startswith('@@@'):
            cur = idx[line[3:]]
        elif line.startswith(':'):
            meta, path = line.split('\t', 1)
            _, _, _, newsha, status = meta.split()
            writes[cur].append((path, None if status == 'D' else newsha))

    # lines added per (frame, path), against the first parent: how much of a file a save wrote
    raw = decode(git('log', '--diff-merges=first-parent', '--numstat', '--no-renames', '--format=@@@%H'))
    added = {}
    for line in raw.splitlines():
        if line.startswith('@@@'):
            cur = idx[line[3:]]
        elif line.strip():
            a, _, path = line.split('\t', 2)
            if a != '-':
                added[(cur, path)] = int(a)

    # ---------- per-file version lists under the union model ----------
    versions = collections.defaultdict(list)  # path -> [(frame, blob)]
    for f in range(len(commits)):
        for path, blob in sorted(writes[f]):
            v = versions[path]
            if v and v[-1][1] == blob:
                continue  # a merge carrying a version already written
            if not v and blob is None:
                continue
            v.append((f, blob))

    blobs = sorted({b for v in versions.values() for _, b in v if b})
    sizes = {}
    out = decode(git('cat-file', '--batch-check', inp='\n'.join(blobs).encode()))
    for line in out.splitlines():
        sha, _, sz = line.split()
        sizes[sha] = int(sz)

    # ---------- garden frame: the working folder now ----------
    G = len(commits)
    garden = []
    for root in ('beds', 'tools'):
        for dp, dn, fn in os.walk(os.path.join(REPO, root)):
            dn.sort()
            for name in sorted(fn):
                full = os.path.join(dp, name)
                rel = os.path.relpath(full, REPO)
                if rel.startswith(SKIP_GARDEN) and rel not in KEEP_OWN:
                    continue
                if any(p.startswith('.') for p in rel.split('/')):
                    continue
                garden.append(rel)
    garden_mtime = max(os.path.getmtime(os.path.join(REPO, p)) for p in garden) if garden else time.time()
    worktree_now = int(max(garden_mtime, commits[-1]['t'] + 3600))

    # ---------- file table ----------
    def birth(p):
        return versions[p][0][0]
    all_paths = list(versions) + garden
    group_birth = {}
    for p in versions:
        g = group_of(p)
        group_birth[g] = min(group_birth.get(g, 10 ** 9), birth(p))
    for p in garden:
        group_birth.setdefault(group_of(p), G)
    groups = sorted(group_birth, key=lambda g: (group_birth[g], g))
    gindex = {g: i for i, g in enumerate(groups)}

    def sort_key(p):
        b = birth(p) if p in versions else G
        return (gindex[group_of(p)], b, p)
    all_paths.sort(key=sort_key)

    # ---------- texts ----------
    blob_cache = {}

    def load_blobs(shas):
        need = [s for s in shas if s and s not in blob_cache]
        if not need:
            return
        data = git('cat-file', '--batch', inp=('\n'.join(need) + '\n').encode())
        pos = 0
        while pos < len(data):
            nl = data.index(b'\n', pos)
            sha, _, sz = data[pos:nl].split()
            sz = int(sz)
            blob_cache[sha.decode()] = data[nl + 1:nl + 1 + sz]
            pos = nl + 1 + sz + 1

    files = []
    texts = {}
    heads = {}
    stats = collections.Counter()
    for fid, p in enumerate(all_paths):
        k = kind_of(p)
        if p in versions:
            v = versions[p]
            load_blobs([b for _, b in v if b])
            vs = []
            for q, (f, b) in enumerate(v):
                # third number: the share of the file this save wrote (lines added / lines after), 1 for births,
                # deletions and binary files
                w = 1.0
                if q > 0 and b and (f, p) in added:
                    w = min(1.0, added[(f, p)] / max(1, blob_cache[b].count(b'\n')))
                vs.append([f, sizes[b] if b else -1, round(w, 3)])  # size -1 marks a deletion
        else:
            full = os.path.join(REPO, p)
            vs = [[G, os.path.getsize(full)]]
        files.append(dict(p=p, k=k, g=gindex[group_of(p)], v=vs))

        # text carried for this file
        if p in versions:
            shas = [b for _, b in versions[p] if b]
            load_blobs(shas)
            lastblob = next((b for _, b in reversed(versions[p]) if b), None)
            if lastblob is None or is_binary(p, blob_cache[lastblob]):
                stats['binary'] += 1
                continue
            seq = [(f, split_lines(decode(blob_cache[b])) if b else []) for f, b in versions[p]]
        else:
            with open(os.path.join(REPO, p), 'rb') as fh:
                b = fh.read()
            if is_binary(p, b):
                continue
            seq = [(G, split_lines(decode(b)))]
        if k == 2:
            lines = seq[-1][1]
            heads[fid] = [len(lines), [ln[:OUT_HEAD_CHARS] for ln in lines[:OUT_HEAD_LINES]]]
            stats['outhead'] += 1
            continue
        if k == 1:
            f, lines = seq[-1]
            texts[fid] = [[f, len(lines), [0, 0, min(len(lines), CODE_LINES),
                                           *[ln[:LINE_CHARS] for ln in lines[:CODE_LINES]]]]]
            stats['code_last'] += 1
            continue
        hist = []
        prev = []
        for f, lines in seq:
            cut = [ln[:LINE_CHARS] for ln in lines[:WORD_LINES]]
            hist.append([f, len(lines), fast_ops(prev, cut)])
            prev = cut
        texts[fid] = hist
        stats['words_hist'] += 1
    # free memory
    blob_cache.clear()

    # ---------- per-frame facts ----------
    frames = []
    for i, c in enumerate(commits):
        frames.append(dict(h=c['h'][:7], t=c['t'], a=c['a'], s=c['s'], m=1 if c['merge'] else 0))
    frames.append(dict(h='', t=worktree_now, a='', m=0,
                       s='Not a commit: the folder as it stands on 12 November. Everything above has been moved '
                         'into deprecated-2026-11-12/ (staged, not committed) and new work has begun in beds/.'))

    worklogs = {}
    for p in versions:
        m = re.match(r'docs/worklog/(\d{4}-\d\d-\d\d)\.md$', p)
        if m:
            lastblob = next((b for _, b in reversed(versions[p]) if b), None)
            load_blobs([lastblob])
            first = decode(blob_cache[lastblob]).split('\n', 1)[0]
            title = re.sub(r'^#\s*', '', first)
            title = re.sub(r'^\d{4}-\d\d-\d\d\s*[—–-]?\s*', '', title)
            worklogs[m.group(1)] = [title, all_paths.index(p)]

    meta = dict(
        built=datetime.datetime.now().strftime('%Y-%m-%d %H:%M'),
        frames=frames, groups=[dict(n=g, b=group_birth[g], gl=GLOSS.get(g, GLOSS.get(g.split('/')[0], '')))
                               for g in groups],
        files=files, worklogs=worklogs, garden=G,
    )
    meta_js = json.dumps(meta, separators=(',', ':'), ensure_ascii=False).encode()
    text_js = json.dumps(dict(t=texts, h=heads), separators=(',', ':'), ensure_ascii=False).encode()
    meta_b64 = base64.b64encode(gzip.compress(meta_js, 9)).decode()
    text_b64 = base64.b64encode(gzip.compress(text_js, 9)).decode()

    with open(os.path.join(HERE, 'surface.src.html'), encoding='utf-8') as fh:
        page = fh.read()
    page = page.replace('/*@META@*/', meta_b64).replace('/*@TEXT@*/', text_b64)
    with open(os.path.join(HERE, 'surface.html'), 'w', encoding='utf-8') as fh:
        fh.write(page)

    print('frames %d (+1 garden), files %d, groups %d' % (len(commits), len(files), len(groups)))
    print('meta %.2f MB raw, %.2f MB b64; text %.2f MB raw, %.2f MB b64; page %.2f MB' % (
        len(meta_js) / 1e6, len(meta_b64) / 1e6, len(text_js) / 1e6, len(text_b64) / 1e6, len(page.encode()) / 1e6))
    print(dict(stats), '%.1fs' % (time.time() - t0))


if __name__ == '__main__':
    main()
