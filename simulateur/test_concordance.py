"""Compare le simulateur (JavaScript de index.html) au code Python du dépôt.
Usage : python simulateur/test_concordance.py   (Node.js 18 ou plus, numpy et matplotlib requis)"""
import json, math, pathlib, re, subprocess, sys
ICI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent / 'simulation'))
import generate_figures as g, dti as d, energie as e, figure_3_2_dsgm as f

html = (ICI / 'index.html').read_text(encoding='utf-8')
ist = re.search(r'const IST = \(\(\) => \{.*?\n\}\)\(\);', html, re.S)[0]
pre = re.search(r'const PRESETS = \{.*?\n\};', html, re.S)[0]
tosc = re.search(r'const toSc = .*?;\n', html, re.S)[0]
dpre = re.search(r'const DPRE = \{.*?\};', html, re.S)[0]
pairs = re.search(r'const PAIRS = .*?;', html, re.S)[0]
js = ist + pre + tosc + dpre + pairs + """
const r = { G: {}, V: {}, dti: {}, dsgm: {}, en: [] };
for (const k in PRESETS) { const q = PRESETS[k]; r.G[k] = q.sc.map(s => IST.runG(toSc(s, q.T), IST.GDEF, q.T));
  r.V[k] = q.sc.map((s, i) => IST.viability(toSc(s, q.T), IST.GDEF, r.G[k][i])); }
for (const k in DPRE) r.dti[k] = IST.dti(DPRE[k].S, DPRE[k].R, PAIRS);
for (const [m, t] of [['none', 0], ['moderate', 6], ['aggressive', 5]]) r.dsgm[m] = IST.dsgm(IST.DSGM_DEF, IST.DSGM_INIT, IST.POLICIES[m], t, 20);
for (const [a, q] of [[.25, 10], [.5, 30], [1, 100]]) r.en.push(IST.energy({ users: 6e8, adoption: a, req: q, lambda: 1, wh: 5, mb: 5, ci: .456, prodTWh: 965 }));
console.log(JSON.stringify(r));"""
J = json.loads(subprocess.run(['node', '-'], input=js, capture_output=True, text=True, check=True, encoding='utf-8').stdout)

ecarts = {}
def compare(nom, a, b):
    ecarts[nom] = max(ecarts.get(nom, 0), abs(float(a) - float(b)))

p, T = g.ModelParameters(), 25
A = [min(.65, .25 + .02 * t) for t in range(T)]
com = [g.ScenarioConfig('S4', .33, .40, .45, A, [max(.45, .80 - .015 * t) for t in range(T)], True, True, True, 'b', '-'),
       g.ScenarioConfig('SQ', .33, .40, .45, A, [.80] * T, False, False, False, 'r', '-')]
for nom, scs, n in (('com', com, T), ('four', g._build_4_scenarios(20), 20)):
    for h, sc in zip(J['G'][nom], scs):
        ref = g.run_simulation_G(sc, p, n)
        for v in 'ISTRG':
            assert len(h[v]) == len(ref[v]) == n
            for x, y in zip(h[v], ref[v]): compare(f'G(t), {nom}', x, y)
S_A, R_A = [.50, .75, .25, .50, .25], [.75, .75, .50, .75, .50, 1.]
S_B, R_B = [.75, .75, .50, .75, .75], [.25, 0, .25, 0, .25, 0]
for k, S, R in (('com', d.S_com, d.R_com), ('A', S_A, R_A), ('B', S_B, R_B)):
    ref = d.dti(S, R, d.P_com)
    for c in ref: compare('DTI', J['dti'][k][c], ref[c])
for m, (_, t0, pi, _) in zip(('none', 'moderate', 'aggressive'), f.SC):
    P = f.simule(t0, pi); I, H = f.indices(P)
    assert len(J['dsgm'][m]) == len(P) == 21
    for t, o in enumerate(J['dsgm'][m]):
        for x, y in zip(o['P'], P[t]): compare('DSGM', x, y)
        compare('DSGM', o['I'], I[t]); compare('DSGM', o['H'], H[t])
for o, (_, a, q) in zip(J['en'], e.PROFILS):
    n = e.req(a, q)
    compare('Énergie', o['gwh'], e.gwh(n, 5)); compare('Énergie', o['pb'], e.po(n, 5)); compare('Énergie', o['mt'], e.mt(e.gwh(n, 5)))
# thèse, § 6.2.3 : les scénarios 3 et 4 satisfont les conditions de viabilité, 1 et 2 non
assert [v['all'] for v in J['V']['four']] == [False, False, True, True]
for k, v in ecarts.items(): print(f'{k:16s} écart maximal {v:.1e}')
assert max(ecarts.values()) < 1e-9
print('Concordance vérifiée.')
if '-v' in sys.argv:
    for k in J['V']: print(k, [v['path'] + f" {[v[c] for c in 'STIR']}" for v in J['V'][k]])
