// Run the numerical code embedded in the portable page, using only Node built-ins.
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');

const html = fs.readFileSync(path.join(__dirname, 'size-and-divisibility.html'), 'utf8');
const scripts = [...html.matchAll(/<script(?: id="math-engine")?>([\s\S]*?)<\/script>/g)];
assert.equal(scripts.length, 2);
const E = vm.runInNewContext(scripts[0][1] + '\nE');
new vm.Script(scripts[1][1]); // DOM wiring must also parse.
const close = (x, y) => assert.ok(Math.abs(x - y) < 1e-8, x + ' differs from ' + y);

// Compare the exhaustive search with independent enumeration in paley.py.
const largest = {13:3, 17:3, 29:4, 37:4, 41:5, 53:5, 61:5, 73:5, 89:5, 97:6, 101:5, 109:6, 113:7};
for (const [key, count] of Object.entries(largest)) {
  const p = Number(key);
  const K = E.maxPlusSet(p);
  assert.equal(K.length, count);
  assert.ok(count <= E.divBound(p) && count <= E.sizeBound(p));
  const result = E.stepanov(p, K);
  assert.ok(result.isPlus && result.G.every(v => v === 0));
  assert.equal(result.deg, (p - 1) / 2);
  assert.ok(K.every(x => E.multiplicity(result.F, x, p) >= count - 1));
}
const poly = E.stepanov(17, [0, 1, 2]);
assert.deepEqual([...poly.c], [9, 16, 9]);
assert.deepEqual([...poly.F.slice(0, 9)], [0, 0, 3, 5, 16, 11, 8, 14, 11]);
assert.equal(poly.total, 8);
assert.equal(E.stepanov(17, [0, 1, 3]).isPlus, false);
console.log('PASS  Paley cliques, both bounds and Stepanov multiplicities');

for (const p of [13, 17, 29, 37, 41]) {
  const S = E.signTable(p);
  assert.equal(E.rankMod(S, p), (p + 1) / 2);
  assert.equal(E.rankExact(S), p - 1);
  E.matmul(S, S).forEach((row, i) => row.forEach((v, j) => assert.equal(v, i === j ? p - 1 : -1)));
  const sums = Array.from({length: p - 2}, (_, i) => E.signSum(p, 1, [0, 1, i + 2]));
  assert.equal(sums.reduce((sum, t) => sum + t * t, 0), p * (p - 2) - 3);
}
const signed = [1, 2, 3].map(m => E.signSum(17, m, [0, 1, 3]));
assert.deepEqual(signed, [6, -2, -90]);
assert.equal(E.signSum(41, 3, [0, 1, 5]), -522);
console.log('PASS  Row overlaps, ranks, second moments and direct extension-field counts');

const P = E.petersen();
const walks = E.walkTables(P.A, 2, 12);
const powers = E.powering(P, 12);
for (const row of powers) {
  const m = row.m;
  assert.ok(row.tr <= row.trBest + 1e-8);
  walks.B[m].forEach((r, i) => r.forEach((v, j) => assert.ok((v - walks.Pw[m][i][j]) % 2 === 0)));
  for (const r of walks.W[m]) assert.equal(r.reduce((a, b) => a + b), 3 * 2 ** (m - 1));
  for (const r of walks.T[m]) assert.equal(r.reduce((a, b) => a + b), 2 ** m + 1);
}
assert.ok(powers[5].ord > powers[5].ordBest);
close(E.walker(P, 0, 4)[3].tv, 0.2);
assert.ok(E.factors(E.doubleRing(20)).worst > 2 * Math.SQRT2);
console.log('PASS  Walk counts, three powerings and a non-Ramanujan prism');

const R = E.doubleRing(8);
const signs = R.edges.map(([a, b]) => (a === 0 && b === 1) || (a === 8 && b === 9) ? -1 : 1);
const cover = E.doubled(R, signs);
const old = E.jacobi(R.A).values;
const added = E.jacobi(cover.As).values;
const both = [...old, ...added].sort((a, b) => a - b);
E.jacobi(cover.A2).values.sort((a, b) => a - b).forEach((x, i) => close(x, both[i]));
close(Math.max(...added), 1 + 2 * Math.cos(Math.PI / 8));
assert.ok(E.connected(cover.A2) && E.factors(R).worst < 2 * Math.SQRT2);
assert.ok(Math.max(...added) > 2 * Math.SQRT2);
console.log('PASS  A prescribed doubling can cross the band');
