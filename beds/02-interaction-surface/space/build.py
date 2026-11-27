#!/usr/bin/env python3
"""Build surface.html: the repository as a building you fly through.

Reads the repository read-only (git ls-files, git log, the files themselves), computes
  * the ground plan: every file one square, folders as districts, siblings in birth order;
  * the height of every file: first written -> last changed, with a ring at every change;
  * the links the lab book makes to the notes and scripts (claims table, shard headers);
  * the real text of each file (in full for writing, the head of programs and of output),
and writes everything, gzip-compressed, into one self-contained HTML file next to this script.

Re-runnable:  python3 build.py
Nothing is hand-typed: every number in the page comes from here.
"""
import base64, collections, csv, datetime as dt, gzip, json, math, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
ARCH = 'deprecated-2026-11-12/'
BED = 'beds/02-interaction-surface/'
SIBLINGS = (BED + 'time/', BED + 'structure/')   # the other designers' folders: never read
SELF_SKIP = (BED + 'space/surface.html', BED + 'space/shots/')

def git(*a):
    return subprocess.run(['git', '-C', REPO] + list(a), capture_output=True, text=True, check=True).stdout

# ------------------------------------------------------------------ the files
tracked = [f for f in git('ls-files', '-z').split('\0') if f]
garden = []
for top in ('beds', 'tools'):
    for root, dirs, files in os.walk(os.path.join(REPO, top)):
        rel = os.path.relpath(root, REPO) + '/'
        dirs[:] = sorted(d for d in dirs if not (rel + d + '/').startswith(SIBLINGS) and not d.startswith('.')
                         and d not in ('node_modules', '__pycache__'))
        for fn in sorted(files):
            p = rel + fn
            if p.startswith(SIBLINGS) or p.startswith(SELF_SKIP) or fn.startswith('.'):
                continue
            garden.append(p)
paths = sorted(set(tracked) | set(garden))

# ------------------------------------------------------------------ history
# Paths in history are the old ones, before the archive was moved into deprecated-2026-11-12/.
log = git('log', '--reverse', '--no-renames', '--name-only', '--format=@@%H\t%at\t%s')
commits, touched = [], collections.defaultdict(list)
for line in log.split('\n'):
    if line.startswith('@@'):
        h, t, s = line[2:].split('\t', 2)
        commits.append({'t': int(t), 's': s, 'n': 0})
        continue
    if line.strip() and commits:
        touched[ARCH + line.strip()].append(len(commits) - 1)
        commits[-1]['n'] += 1

T0 = int(dt.datetime(2026, 9, 11, 0, 0, tzinfo=dt.timezone(dt.timedelta(hours=2))).timestamp())
def hours(t): return round((t - T0) / 3600, 3)

def size_of(p):
    try: return os.path.getsize(os.path.join(REPO, p))
    except OSError: return 0

EXT_WORDS = {'.md', '.tex', '.tsv', '.bib', '.txt_note'}
EXT_CODE = {'.py', '.c', '.h', '.cpp', '.gp', '.sh', '.js', '.mjs', '.jl', '.css', '.mk'}
EXT_PICT = {'.png', '.svg', '.pdf', '.html', '.jpg', '.webp'}
def kind(p):
    b = os.path.basename(p); e = os.path.splitext(b)[1].lower()
    if b in ('Makefile',): return 'code'
    if b in ('LICENSE', 'README', '.gitignore'): return 'words'
    if e in EXT_WORDS: return 'words'
    if e in EXT_CODE: return 'code'
    if e in EXT_PICT: return 'pict'
    return 'data'

# ------------------------------------------------------------------ text
CAP = {'words': 40000, 'code': 9000, 'data': 1600, 'pict': 0}
FULL = {ARCH + 'db/claims.tsv', ARCH + 'db/definitions.tsv', ARCH + 'db/notation.tsv',
        ARCH + 'HANDOFF.md', ARCH + 'transcript/transcript.md'}
def read_text(p, k):
    cap = 10**7 if p in FULL else CAP[k]
    if p.endswith('.html'):           # rendered copies of notes: carry their visible words only
        cap = 0
    if cap == 0: return '', 0
    try:
        with open(os.path.join(REPO, p), 'rb') as fh: raw = fh.read(cap + 4)
    except OSError: return '', 0
    if b'\0' in raw[:4000]: return '', 0
    try: txt = raw.decode('utf-8')
    except UnicodeDecodeError:
        txt = raw.decode('utf-8', 'ignore')
        if not txt: return '', 0
    total = size_of(p)
    cut = len(raw) > cap
    txt = txt[:cap]
    if cut:  # end on a line
        j = txt.rfind('\n'); txt = txt[:j] if j > cap * 0.6 else txt
    return txt, (total if cut else 0)

def title_of(p, txt):
    b = os.path.basename(p)
    if p.endswith('.tex'):
        m = re.search(r'%\s*SHARD-TITLE:\s*(.+)', txt) or re.search(r'\\section\*?\{(.+?)\}\s*$', txt, re.M)
        if m: return m.group(1).strip()[:120]
    if p.endswith('.md'):
        for line in txt.split('\n')[:40]:
            m = re.match(r'#{1,3}\s+(.+)', line)
            if m: return m.group(1).strip().strip('*')[:120]
    if p.endswith('.py'):
        m = re.search(r'^(?:#!.*\n)?(?:#.*coding.*\n)?\s*[rRuU]?("""|\'\'\')\s*(.+)', txt)
        if m: return m.group(2).strip()[:120]
        for line in txt.split('\n')[:8]:
            if line.startswith('# ') and 'coding' not in line: return line[2:].strip()[:120]
    if p.endswith(('.c', '.h', '.cpp')):
        m = re.search(r'/\*\s*\**\s*(.+?)(\*/|\n)', txt)
        if m: return m.group(1).strip()[:120]
    return ''

# ------------------------------------------------------------------ records
files = []
for p in paths:
    k = kind(p)
    ch = touched.get(p, [])
    if ch:
        times = sorted(set(hours(commits[i]['t']) for i in ch))
    else:  # the garden: not in git; its time is when the file was last written to disk
        times = [hours(int(os.path.getmtime(os.path.join(REPO, p))))]
    txt, total = read_text(p, k)
    files.append({'p': p, 'k': k, 'b': size_of(p), 'tt': times, 'ttl': title_of(p, txt),
                  'txt': txt, 'cut': total})

# ------------------------------------------------------------------ the tree
class Node:
    def __init__(s, name, parent=None):
        s.name, s.parent, s.kids, s.files = name, parent, {}, []
    def all_files(s):
        out = list(s.files)
        for c in s.kids.values(): out += c.all_files()
        return out

root = Node('')
arch = Node('archive', root); gard = Node('garden', root)
root.kids = {'archive': arch, 'garden': gard}
for i, f in enumerate(files):
    p = f['p']
    if p.startswith(ARCH): node, rest = arch, p[len(ARCH):].split('/')
    else: node, rest = gard, p.split('/')
    for part in rest[:-1]:
        node = node.kids.setdefault(part, Node(part, node))
    node.files.append(i)

def birth(i): return files[i]['tt'][0]
def node_birth(n):
    fs = n.all_files()
    return min(birth(i) for i in fs) if fs else 1e9

# ------------------------------------------------------------------ the plan
CELL = 10.0  # every file one square of 10 x 10 units of ground
PAD = [20.0, 10.0, 5.0, 3.0, 2.0, 1.5, 1.0]
GUT = [30.0, 16.0, 7.0, 4.0, 3.0, 2.0, 2.0]   # the street between sibling folders

def measure(n, depth):
    """Bottom-up: the size a folder needs so that every file gets exactly one CELL square.
    Its own files stand in rows along its front edge, in birth order; its sub-folders are
    packed below them on shelves, tallest first. Returns (w, h) and stores the plan on the node."""
    pad = PAD[min(depth, len(PAD) - 1)]; gut = GUT[min(depth + 1, len(GUT) - 1)]
    fl = sorted(n.files, key=lambda i: (birth(i), files[i]['p']))
    kids = [(measure(c, depth + 1), c) for c in n.kids.values()]
    kids.sort(key=lambda k: (-k[0][1], -k[0][0], k[1].name))
    area = sum(w * h for (w, h), _ in kids) + len(fl) * CELL * CELL
    if not kids:
        cols = max(1, math.ceil(math.sqrt(len(fl))))
        W = cols * CELL
    else:
        W = max(max(w for (w, h), _ in kids), math.sqrt(area) * 1.08)
        cols = max(1, int(W // CELL))
        W = max(W, min(len(fl), cols) * CELL)
    plan, y = [], 0.0
    for j, i in enumerate(fl):
        plan.append(('f', i, (j % cols + 0.5) * CELL, (j // cols + 0.5) * CELL))
    if fl: y = math.ceil(len(fl) / cols) * CELL + (gut if kids else 0)
    x, shelf = 0.0, 0.0
    for (w, h), c in kids:
        if x > 0 and x + w > W + 1e-6:
            x, y = 0.0, y + shelf + gut; shelf = 0.0
        plan.append(('d', c, x, y)); x += w + gut; shelf = max(shelf, h)
    H = y + shelf if kids else y
    n.plan, n.size, n.pad = plan, (W + 2 * pad, H + 2 * pad), pad
    return n.size

districts = []   # every folder: name, path, rect [x, z, w, d], depth, parent index, number of files
cells = {}
def place(n, x, y, depth, parent, path):
    idx = len(districts)
    w, h = n.size
    districts.append({'n': n.name, 'path': path, 'r': [round(x, 2), round(y, 2), round(w, 2), round(h, 2)],
                      'd': depth, 'up': parent, 'nf': len(n.all_files())})
    for tag, obj, px, py in n.plan:
        if tag == 'f':
            cells[obj] = (x + n.pad + px, y + n.pad + py, CELL, idx)
        else:
            place(obj, x + n.pad + px, y + n.pad + py, depth + 1, idx, path + obj.name + '/')
    return idx

aw, ah = measure(arch, 1); gw, gh = measure(gard, 1)
districts.append({'n': 'the whole repository', 'path': '', 'r': [0, 0, 0, 0], 'd': 0, 'up': -1, 'nf': len(files)})
a_i = place(arch, 0, 0, 1, 0, ARCH)
districts[a_i]['n'] = 'the archive'
GAP = aw * 0.12
g_i = place(gard, aw + GAP, ah - gh, 1, 0, '')
districts[g_i]['n'] = 'the garden'
districts[0]['r'] = [0, 0, round(aw + GAP + gw, 2), round(max(ah, gh), 2)]

# ------------------------------------------------------------------ links the lab book makes
pidx = {f['p']: i for i, f in enumerate(files)}
links = []   # [from file, to file, how] how: 0 = claim proved/checked in, 1 = shard header names it
claim_rows = list(csv.DictReader(open(os.path.join(REPO, ARCH, 'db/claims.tsv'), encoding='utf-8'), delimiter='\t'))
seen = set()
for r in claim_rows:
    s = pidx.get(ARCH + r['shard'])
    for col in ('proof', 'review'):
        for ref in re.split(r'[;, ]+', r[col]):
            t = pidx.get(ARCH + ref.split('#')[0])
            if s is not None and t is not None and (s, t) not in seen:
                seen.add((s, t)); links.append([s, t, 0])
for i, f in enumerate(files):
    if f['p'].startswith(ARCH + 'report/sections/') and f['p'].endswith('.tex'):
        for m in re.finditer(r'%\s*SHARD-(?:NOTES|SCRIPTS):\s*(.+)', f['txt']):
            for ref in re.split(r'[;, ]+', m.group(1)):
                t = pidx.get(ARCH + ref.strip())
                if t is not None and (i, t) not in seen:
                    seen.add((i, t)); links.append([i, t, 1])
claims_per = collections.Counter()
for r in claim_rows: claims_per[ARCH + r['shard']] += 1

# ------------------------------------------------------------------ write
out_files, texts = [], []
for i, f in enumerate(files):
    x, z, c, d = cells[i]
    out_files.append([round(x, 2), round(z, 2), round(c, 2), d, f['k'], f['b'], f['tt'], f['ttl'], f['cut'],
                      claims_per.get(f['p'], 0)])
    texts.append(f['txt'])
payload = {
    'T0': T0, 'paths': [f['p'] for f in files], 'files': out_files, 'districts': districts,
    'commits': [[hours(c['t']), c['s'], c['n']] for c in commits], 'links': links,
    'archivePrefix': ARCH, 'built': dt.datetime.now(dt.timezone.utc).strftime('%Y-%m-%d %H:%M UTC'),
    'nClaims': len(claim_rows),
}
meta = json.dumps(payload, separators=(',', ':'), ensure_ascii=False)
blob = meta + '\u0001' + '\u0000'.join(texts)
gz = gzip.compress(blob.encode('utf-8'), 9)
b64 = base64.b64encode(gz).decode('ascii')

tpl = open(os.path.join(HERE, 'surface.src.html'), encoding='utf-8').read()
html = tpl.replace('/*__DATA__*/', b64)
open(os.path.join(HERE, 'surface.html'), 'w', encoding='utf-8').write(html)
print(f'{len(files)} files ({len(garden)} in the garden), {len(districts)} folders, {len(commits)} commits, '
      f'{len(links)} links; text {len(blob)/1e6:.1f} MB -> gzip {len(gz)/1e6:.2f} MB; page {len(html)/1e6:.2f} MB')
