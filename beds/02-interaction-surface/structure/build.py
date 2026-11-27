#!/usr/bin/env python3
"""Build surface.html: a section through the riemann-channel repository.

Reads the repository read-only (git ls-files, the claims register, the lab-book shards, the
text of every tracked file) and writes one self-contained page with its data inside it.

    python3 build.py            # writes surface.html next to this file

Nothing here is hand-typed data: every number in the page is computed below.
"""
import collections, csv, json, math, os, re, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
ARCH = 'deprecated-2026-11-12/'
A = os.path.join(ROOT, ARCH)

# ---------------------------------------------------------------- geometry (world units)
BW, BH = 1.5, 1.0          # one brick (a stated result)
FW = 1.0                   # the width of one file lane under the ground
GAP = 0.18                 # mortar between bricks
LABEL_BAND = 2.6          # room under the ground line for the section's name
COLGAP = 1.2               # space between two lab-book sections

csv.field_size_limit(10**8)


def git(*args):
    return subprocess.run(['git', *args], cwd=ROOT, capture_output=True, text=True, check=True).stdout


def read(path, limit=None):
    try:
        with open(path, 'rb') as f:
            b = f.read(limit) if limit else f.read()
    except OSError:
        return None
    if b'\x00' in b[:4096]:
        return None
    try:
        return b.decode('utf-8')
    except UnicodeDecodeError:
        return b.decode('latin-1')


# ---------------------------------------------------------------- 1. what exists
tracked = [f for f in git('ls-files', '-z').split('\0') if f]
files = []                                    # repository-relative path, archive prefix kept
for f in tracked:
    p = os.path.join(ROOT, f)
    if not os.path.isfile(p):
        continue
    files.append(f)

# the garden: untracked new work in beds/ and tools/, walked tolerantly. The sibling
# prototypes of this bed are left out (they are being written as this runs, and three
# designers drawing each other would be noise).
SKIP = {'beds/02-interaction-surface/space', 'beds/02-interaction-surface/time',
        'beds/02-interaction-surface/structure'}
garden = []
for top in ('beds', 'tools'):
    for dp, dns, fns in os.walk(os.path.join(ROOT, top)):
        rel = os.path.relpath(dp, ROOT)
        dns[:] = sorted(d for d in dns if os.path.join(rel, d) not in SKIP
                        and d not in ('node_modules', '.git', '__pycache__'))
        for fn in sorted(fns):
            garden.append(os.path.join(rel, fn))
files += [g for g in garden if g not in set(files)]


def short(f):
    return f[len(ARCH):] if f.startswith(ARCH) else f


# ---------------------------------------------------------------- 2. kinds of file
WRITING = {'md', 'tex', 'html', 'bib', 'txt_doc'}
CODE = {'py', 'c', 'h', 'sh', 'gp', 'js', 'mjs', 'makefile', 'jl', 'sage', 'm', 'gitignore'}
PICTURE = {'png', 'svg', 'pdf', 'jpg', 'webp', 'gif'}


def ext(f):
    b = os.path.basename(f)
    if b == 'Makefile':
        return 'makefile'
    if b == 'LICENSE':
        return 'txt_doc'
    if b.startswith('.'):
        return b[1:]
    return b.rsplit('.', 1)[-1].lower() if '.' in b else 'none'


def layer(f):
    e = ext(f)
    if e in WRITING:
        return 0
    if e in CODE:
        return 1
    return 2                               # raw output: numbers, tables, logs, pictures


LAYER_NAMES = ['written notes', 'code', 'raw output']

# ---------------------------------------------------------------- 3. the lab book
report = read(os.path.join(A, 'report.tex'))
order = re.findall(r'\\include\{(report/sections/[A-Za-z0-9_]+)\}', report)
sections = []
for s in order:
    t = read(os.path.join(A, s + '.tex')) or ''
    meta = collections.defaultdict(list)
    for k, v in re.findall(r'^% SHARD-([A-Z]+): (.*)$', t, re.M):
        meta[k].append(v.strip())
    code = os.path.basename(s).split('_')[0]
    title = meta['TITLE'][0] if meta['TITLE'] else os.path.basename(s)
    sections.append(dict(path=ARCH + s + '.tex', code=code, title=title,
                         summary=' '.join(meta['SUMMARY']), text=t))
sec_index = {s['path']: i for i, s in enumerate(sections)}

# chapters: the leading number of a section code. Named by the book's own first title.
chapters = []
for i, s in enumerate(sections):
    num = re.match(r'\d+', s['code']).group(0)
    if not chapters or chapters[-1]['num'] != num:
        chapters.append(dict(num=num, first=i, last=i, title=s['title']))
    chapters[-1]['last'] = i
for c in chapters:   # "Definitions, Continued: ..." → "Definitions"; keep the book's words
    t = c['title'].replace('--', '–').replace("\\'", '')
    c['title'] = re.split(r':|\.|,', t)[0].strip()
    if c['num'] in ('00', '01', '02') and c['first'] != c['last'] or c['num'] == '02':
        pass

# ---------------------------------------------------------------- 4. the stated results
rows = list(csv.DictReader(open(os.path.join(A, 'db/claims.tsv'), encoding='utf-8'), delimiter='\t'))
cid = {r['id']: i for i, r in enumerate(rows)}
deps = []                                    # (i rests on j)
for i, r in enumerate(rows):
    for d in re.split(r'[;,]', r['deps']):
        d = d.strip()
        if d and d != '-' and d in cid:
            deps.append((i, cid[d]))
down = collections.defaultdict(list)
up = collections.defaultdict(list)
for i, j in deps:
    down[i].append(j)
    up[j].append(i)

sys.setrecursionlimit(10000)
_h = {}


def height(i):                               # longest chain of results beneath i
    if i not in _h:
        _h[i] = 0 if not down[i] else 1 + max(height(j) for j in down[i])
    return _h[i]


_anc = {}


def above(i):                                # every result that rests on i, however indirectly
    seen, st = set(), [i]
    while st:
        k = st.pop()
        for u in up[k]:
            if u not in seen:
                seen.add(u)
                st.append(u)
    return seen


STATUS = {  # the register's word → plain words, and the fill class used in the drawing
    'proved': ('proved here', 'solid'),
    'numerical': ('found by computation', 'computed'),
    'cited': ('taken from the literature', 'given'),
    'assumed': ('assumed, not proved', 'given'),
    'sketched': ('argued in outline, not checked', 'open'),
    'open': ('an open question', 'open'),
    'conjectured': ('guessed, not shown', 'open'),
    'refuted': ('shown to be false', 'false'),
}
KIND = {'proposition': 'proposition', 'theorem': 'theorem', 'citedfact': 'fact from the literature',
        'observation': 'observation', 'numerical': 'numerical result', 'assumption': 'assumption',
        'lemma': 'lemma', 'corollary': 'corollary', 'conjecture': 'conjecture'}

# the lab-book text of each result: the LaTeX environment carrying its \label, and the proof after it
claim_tex = {}
for s in sections:
    t = s['text']
    for m in re.finditer(r'\\label\{([^}]+)\}', t):
        lab = m.group(1)
        if lab not in cid:
            continue
        b = t.rfind('\\begin{', 0, m.start())
        if b < 0:
            continue
        env = re.match(r'\\begin\{([a-z*]+)\}', t[b:])
        if not env:
            continue
        e = t.find('\\end{' + env.group(1) + '}', m.end())
        if e < 0:
            continue
        e += len(env.group(1)) + 6
        body = t[b:e]
        rest = t[e:e + 400].lstrip()
        if rest.startswith('\\begin{proof}'):
            pe = t.find('\\end{proof}', e)
            if pe > 0:
                body += '\n\n' + t[e:pe + 11].strip()
        claim_tex[lab] = body[:5000]

# ---------------------------------------------------------------- 5. files that mention files
rel = [short(f) for f in files]
relset = {r: f for r, f in zip(rel, files)}
by_base = collections.defaultdict(list)
for r in rel:
    by_base[os.path.basename(r)].append(r)
PAT = re.compile(r'[A-Za-z0-9_\-./]+\.(?:md|tex|py|txt|json|c|h|sh|gp|tsv|csv|html|png|svg|pdf|npz|npy|js|data|jl|in|out|log)\b')
DIRPAT = re.compile(r'(?<![A-Za-z0-9_\-./])(?:\./)?((?:[A-Za-z0-9_\-]+/)+)(?![A-Za-z0-9_\-.])')
TEXTY = ('.md', '.tex', '.py', '.sh', '.txt', '.html', '.tsv', '.c', '.h', '.gp', '.js', 'Makefile', '.jl', '.bib')
mentions = collections.Counter()
info = {}
for f, r in zip(files, rel):
    p = os.path.join(ROOT, f)
    size = os.path.getsize(p)
    head = read(p, 400_000)
    lines = head.count('\n') + (1 if head and not head.endswith('\n') else 0) if head is not None else 0
    if head is not None and size > 400_000:
        lines = None                          # counted below without holding it
        with open(p, 'rb') as fh:
            lines = sum(ch.count(b'\n') for ch in iter(lambda: fh.read(1 << 20), b''))
    info[f] = dict(size=size, lines=lines, text=head)
    if head is None or not r.endswith(TEXTY) or size > 3_000_000:
        continue
    for m in set(PAT.findall(head if size <= 400_000 else read(p))):
        m = m.lstrip('./')
        tgt = None
        if m in relset:
            tgt = m
        else:
            cand = os.path.normpath(os.path.join(os.path.dirname(r), m))
            if cand in relset:
                tgt = cand
            elif len(by_base.get(os.path.basename(m), [])) == 1:
                tgt = by_base[os.path.basename(m)][0]
        if tgt and tgt != r:
            mentions[(relset[r], relset[tgt])] += 1
    for m in set(DIRPAT.findall(head if size <= 400_000 else read(p))):
        d = m.lstrip('./').rstrip('/')
        for idx in ('README.md', 'index.html', 'index.md'):
            tgt = d + '/' + idx
            if tgt in relset and tgt != r:
                mentions[(relset[r], relset[tgt])] += 1
                break

# results point at files too: the proof column, the review column, and paths in the note column
res_files = collections.defaultdict(list)       # result index → [(file, why)]
for i, r in enumerate(rows):
    for col, why in (('proof', 'written out in'), ('review', 'checked in'), ('note', 'mentions')):
        for m in PAT.findall(r[col] or ''):
            m = m.lstrip('./')
            if m in relset:
                res_files[i].append((relset[m], why))

# ---------------------------------------------------------------- 6. where each file lives
# Columns, left to right: the project's bookkeeping; the lab-book sections in book order;
# files the lab book never reaches, by folder; the garden.
def is_bookkeeping(f):
    r = short(f)
    if not f.startswith(ARCH):
        return False
    return ('/' not in r or r.startswith(('docs/', 'db/', 'transcript/'))
            or (r.startswith('report/') and not r.startswith('report/sections/')))


nbr = collections.defaultdict(collections.Counter)
for (a, b), n in mentions.items():
    nbr[a][b] += 1
    nbr[b][a] += 1
pointed_by = collections.defaultdict(collections.Counter)
for (a, b), n in mentions.items():
    pointed_by[b][a] += 1
home = {}
for s_i, s in enumerate(sections):
    home[s['path']] = ('sec', s_i)
book = [f for f in files if is_bookkeeping(f)]
for f in book:
    home.setdefault(f, ('book', 0))
votes = collections.defaultdict(collections.Counter)
for i, r in enumerate(rows):
    s_i = sec_index.get(ARCH + r['shard'])
    if s_i is None:
        continue
    for f, why in res_files[i]:
        if f not in home:
            votes[f][('sec', s_i)] += 3 if why == 'written out in' else 1
hops = {}
frontier = 0
while True:
    frontier += 1
    new = {}
    for f in files:
        if f in home:
            continue
        v = collections.Counter(votes[f])
        # first step: anything the section mentions or that mentions it (a note distilled into
        # it names it); after that only downwards: what those files mention in turn
        for g, n in (nbr[f] if frontier == 1 else pointed_by[f]).items():
            h = home.get(g)
            if h and h[0] == 'sec':
                v[h] += 1
        if v:
            best = max(v.items(), key=lambda kv: (kv[1], -kv[0][1]))[0]
            new[f] = best
    if not new:
        break
    for f, h in new.items():
        home[f] = h
        hops[f] = frontier
    votes.clear()
for f in files:
    if f in home:
        continue
    r = short(f)
    if not f.startswith(ARCH):
        home[f] = ('garden', 0)
        continue
    parts = r.split('/')
    grp = '/'.join(parts[:2]) if parts[0] == 'notes' and len(parts) > 2 else parts[0]
    home[f] = ('loose', grp)

# ---------------------------------------------------------------- 7. the drawing
columns = []                                    # each: kind, label, files, results


def newcol(kind, key, label, sub=''):
    columns.append(dict(kind=kind, key=key, label=label, sub=sub, files=[], results=[]))
    return len(columns) - 1


col_of = {}
col_of[('book', 0)] = newcol('book', ('book', 0), 'the project’s own bookkeeping',
                             'logs, plans, the register of results, the lab book’s machinery')
for s_i, s in enumerate(sections):
    col_of[('sec', s_i)] = newcol('sec', ('sec', s_i), s['title'], s['code'])
loose_groups = sorted({h[1] for h in home.values() if h[0] == 'loose'},
                      key=lambda g: -sum(1 for h in home.values() if h == ('loose', g)))
for g in loose_groups:
    col_of[('loose', g)] = newcol('loose', ('loose', g), g + '/', 'nothing in the lab book reaches these')
if any(h[0] == 'garden' for h in home.values()):
    col_of[('garden', 0)] = newcol('garden', ('garden', 0), 'the garden: new work',
                                   'beds/ and tools/, started 2026-11-12, not yet linked')
for f in files:
    columns[col_of[home[f]]]['files'].append(f)
for i, r in enumerate(rows):
    s_i = sec_index.get(ARCH + r['shard'])
    columns[col_of[('sec', s_i)] if s_i is not None else 0]['results'].append(i)


def fheight(size):     # height grows by a third of a brick for every tenfold in size
    return max(0.3, 0.32 * (math.log10(max(size, 10)) - 1)) * BH


# results: rows by height, ordered left to right so each brick sits over what it rests on
pos = {}
x = 0.0
colx = []
for c in columns:
    lv = collections.defaultdict(list)
    for i in c['results']:
        lv[height(i)].append(i)
    widest = max((len(v) for v in lv.values()), default=0)
    # file lanes: roughly square roots, but never wider than needed
    mass = sum(fheight(info[f]['size']) + GAP for f in c['files'])
    flanes = int(math.ceil(math.sqrt(mass / (FW + GAP) * 0.9))) if c['files'] else 1
    w = max(widest * (BW + GAP) - GAP, flanes * (FW + GAP) - GAP, 2 * BW + GAP if c['kind'] == 'sec' else BW)
    lanes = max(widest, 1)
    flanes = max(1, int((w + GAP) // (FW + GAP)))
    c['lanes'] = lanes
    c['x0'] = x
    c['w'] = w
    # order within a level: barycentre of the bricks it rests on (same column), a few sweeps
    slot = {}
    levels = sorted(lv)
    for lvl in levels:
        lv[lvl].sort(key=lambda i: rows[i]['id'])
    for sweep in range(6):
        for lvl in levels:
            def key(i):
                below = [slot[j] for j in down[i] if j in slot]
                abv = [slot[j] for j in up[i] if j in slot] if sweep % 2 else []
                ref = below + abv
                return (sum(ref) / len(ref)) if ref else (slot.get(i, 0))
            if lvl > 0 or sweep % 2:
                lv[lvl].sort(key=key)
            n = len(lv[lvl])
            off = (lanes - n) / 2.0
            for k, i in enumerate(lv[lvl]):
                slot[i] = off + k
    for lvl in levels:
        n = len(lv[lvl])
        off = (w - (n * (BW + GAP) - GAP)) / 2.0
        for k, i in enumerate(lv[lvl]):
            pos[('r', i)] = (x + off + k * (BW + GAP), -(lvl + 1) * (BH + GAP), BW, BH)
    c['top'] = -(max(levels) + 1) * (BH + GAP) if levels else 0
    # files below ground: layers in order, each filled as masonry (next file into the shallowest lane)
    lanes = flanes
    fx0 = x + (w - (lanes * (FW + GAP) - GAP)) / 2.0
    depth = [LABEL_BAND] * lanes
    c['layers'] = []
    for L in range(3):
        fs = [f for f in c['files'] if layer(f) == L]
        if not fs:
            continue
        # files the lab book points at directly come first, then by folder and name
        fs.sort(key=lambda f: (hops.get(f, 0) if c['kind'] == 'sec' else 0, short(f)))
        start = max(depth)
        depth = [start] * lanes
        for f in fs:
            k = min(range(lanes), key=lambda q: (depth[q], q))
            hgt = fheight(info[f]['size'])
            pos[('f', f)] = (fx0 + k * (FW + GAP), depth[k], FW, hgt)
            depth[k] += hgt + GAP
        c['layers'].append((L, start, max(depth)))
        depth = [max(depth) + GAP * 3] * lanes
    c['bottom'] = max(depth) if c['files'] else 0
    x += c['w'] + COLGAP * (2.5 if c['kind'] != 'sec' else 1)
    colx.append(c['x0'])
WORLD_W = x

# ---------------------------------------------------------------- 8. the page's data
nodes = []      # flat list; index = node id in the page
nid = {}
for i, r in enumerate(rows):
    nid[('r', i)] = len(nodes)
    bx, by, bw, bh = pos[('r', i)]
    lab, fill = STATUS.get(r['status'], (r['status'], 'open'))
    s_i = sec_index.get(ARCH + r['shard'])
    nodes.append(dict(t='r', x=round(bx, 3), y=round(by, 3), w=bw, h=bh, c=columns.index(next(c for c in columns if i in c['results'])),
                      id=r['id'], kind=KIND.get(r['kind'], r['kind']), st=r['status'], fill=fill,
                      stw=lab, hgt=height(i), s=r['statement'], tex=claim_tex.get(r['id'], ''),
                      au=r['author'], sec=s_i, nabove=len(above(i))))
for f in files:
    nid[('f', f)] = len(nodes)
    bx, by, bw, bh = pos[('f', f)]
    inf = info[f]
    t = inf['text']
    L = layer(f)
    budget = {0: 6000, 1: 2400, 2: 1200}[L]
    if f in sec_index:
        budget = 0                           # sections are read through their results and summary
    excerpt = t[:budget] if t else ''
    nodes.append(dict(t='f', x=round(bx, 3), y=round(by, 3), w=bw, h=round(bh, 3),
                      c=col_of[home[f]], p=short(f), L=L, sz=inf['size'], ln=inf['lines'],
                      txt=excerpt, cut=bool(t and len(t) > budget), bin=t is None,
                      hop=hops.get(f, 0), arch=f.startswith(ARCH)))
links = []      # [from, to, kind]  kind: 0 result rests on result, 1 file mentions file, 2 result→file
for i, j in deps:
    links.append([nid[('r', i)], nid[('r', j)], 0])
for (a, b), n in mentions.items():
    links.append([nid[('f', a)], nid[('f', b)], 1])
for i, fl in res_files.items():
    for f, why in fl:
        links.append([nid[('r', i)], nid[('f', f)], 2])
cols = []
for c in columns:
    d = dict(k=c['kind'], label=c['label'], sub=c['sub'], x=round(c['x0'], 3), w=round(c['w'], 3),
             top=round(c['top'], 3), bot=round(c['bottom'], 3), nf=len(c['files']), nr=len(c['results']),
             layers=[[L, round(a, 3), round(b, 3)] for L, a, b in c['layers']])
    if c['kind'] == 'sec':
        s = sections[c['key'][1]]
        d['summary'] = s['summary']
        d['path'] = short(s['path'])
        d['node'] = nid[('f', s['path'])]
    cols.append(d)
# cross-section reliance, gathered into one arc per pair of sections
pair = collections.Counter()
for i, j in deps:
    a, b = nodes[nid[('r', i)]]['c'], nodes[nid[('r', j)]]['c']
    if a != b:
        pair[(a, b)] += 1
arcs = [[a, b, n] for (a, b), n in sorted(pair.items())]
chap = [dict(num=c['num'], title=c['title'], a=col_of[('sec', c['first'])], b=col_of[('sec', c['last'])]) for c in chapters]

counts = dict(files=len(files), tracked=len(tracked), garden=len([f for f in files if not f.startswith(ARCH)]),
              results=len(rows), deps=len(deps), mentions=len(mentions),
              alone=sum(1 for i in range(len(rows)) if not down[i] and not up[i]),
              tallest=max(height(i) for i in range(len(rows))),
              loose=sum(1 for f in files if home[f][0] == 'loose'),
              reached=sum(1 for f in files if home[f][0] == 'sec'),
              book=sum(1 for f in files if home[f][0] == 'book'),
              sections=len(sections), crossarcs=len(arcs),
              status=dict(collections.Counter(r['status'] for r in rows)),
              layer=[sum(1 for f in files if layer(f) == L) for L in range(3)],
              bytes=sum(info[f]['size'] for f in files),
              head=git('log', '-1', '--format=%h %cs').strip())
macros = {}
mt = read(os.path.join(A, 'report/macros.tex')) or ''
for m in re.finditer(r'\\newcommand\{\\([A-Za-z]+)\}(?:\[(\d)\])?\{(.*)\}\s*$', mt, re.M):
    macros['\\' + m.group(1)] = m.group(3)

data = dict(nodes=nodes, links=links, cols=cols, arcs=arcs, chap=chap, counts=counts,
            world=dict(w=round(WORLD_W, 3), top=min(c['top'] for c in cols), bot=max(c['bot'] for c in cols)),
            layers=LAYER_NAMES, macros=macros, brick=[BW, BH])
blob = json.dumps(data, ensure_ascii=False, separators=(',', ':')).replace('</', '<\\/')

tpl = open(os.path.join(HERE, 'surface.src.html'), encoding='utf-8').read()
out = tpl.replace('/*DATA*/null', blob)
with open(os.path.join(HERE, 'surface.html'), 'w', encoding='utf-8') as f:
    f.write(out)
print('surface.html', round(len(out.encode()) / 1e6, 2), 'MB;', len(nodes), 'nodes,', len(links), 'links,',
      len(cols), 'columns; world', round(WORLD_W), 'x', round(data['world']['bot'] - data['world']['top']))
print(json.dumps({k: v for k, v in counts.items()}, indent=None))
