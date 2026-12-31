# organic-shapes.py - the shapes of the molecules of Costa et al., Opt. Mater. 58, 51 (2016). The paper keeps its own in
# the supporting information, so these are ours: each molecule is written as SMILES, folded with RDKit and relaxed with
# GFN2-xTB. The complexes are the meridional isomer, built around the metal.
#   pip install numpy scipy ase tblite rdkit
#   python papers/organic-shapes.py al-q a-3t      writes papers/molecules/NAME.xyz (all of them with no name)
#   python papers/organic-shapes.py --field        gaps of the organic ones in the shapes of the MMFF94 force field
import os, sys
import numpy as np
from rdkit import Chem
from rdkit.Chem import AllChem

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'molecules')
def alpha(n): return 'c1ccsc1' + '-c1ccc(s1)' * (n - 2) + '-c1cccs1'

ORGANIC = {
    '8-hq': 'Oc1cccc2cccnc12',
    'ddp': 'c1ccccc1N(c1ccccc1)c1ccc(cc1)N(c1ccccc1)c1ccccc1',
    'p-ttp': 'Cc1ccc(cc1)N(c1ccccc1)c1ccc(cc1)N(c1ccccc1)c1ccc(C)cc1',
    'tpb': 'c1ccccc1N(c1ccccc1)c1ccc(cc1)-c1ccc(cc1)N(c1ccccc1)c1ccccc1',
    'tpd': 'Cc1cccc(c1)N(c1ccccc1)c1ccc(cc1)-c1ccc(cc1)N(c1ccccc1)c1cccc(C)c1',
    'tdab': 'c1ccccc1N(c1ccccc1)c1cc(cc(c1)N(c1ccccc1)c1ccccc1)N(c1ccccc1)c1ccccc1',
    'm-mtdab': 'Cc1cccc(c1)N(c1ccccc1)c1cc(cc(c1)N(c1ccccc1)c1cccc(C)c1)N(c1ccccc1)c1cccc(C)c1',
    'npb': 'c1ccccc1N(c1cccc2ccccc12)c1ccc(cc1)-c1ccc(cc1)N(c1ccccc1)c1cccc2ccccc12',
    'a-npd': 'c1ccccc1N(c1cccc2ccccc12)c1ccc(c(C)c1)-c1ccc(cc1C)N(c1ccccc1)c1cccc2ccccc12',
    'naphthalene': 'c1ccc2ccccc2c1', 'anthracene': 'c1ccc2cc3ccccc3cc2c1', 'tetracene': 'c1ccc2cc3cc4ccccc4cc3cc2c1',
    'pentacene': 'c1ccc2cc3cc4cc5ccccc5cc4cc3cc2c1',
    'rubrene': 'c1ccccc1-c1c2ccccc2c(-c2ccccc2)c2c(-c3ccccc3)c3ccccc3c(-c3ccccc3)c12',
    'b-2t': 'c1cc(cs1)-c1ccsc1', 'b-3t': 'c1cc(cs1)-c1ccc(s1)-c1ccsc1', **{f'a-{n}t': alpha(n) for n in range(2, 7)}}
LIGAND = {'q': '[O-]c1cccc2cccnc12', 'qno2': '[O-]c1ccc([N+](=O)[O-])c2cccnc12', 'qcl': '[O-]c1ccc(Cl)c2cccnc12', 'qbr': '[O-]c1c(Br)ccc2cccnc12'}
BOND = {'al': ('Al', 1.87, 2.07), 'ga': ('Ga', 1.95, 2.11), 'in': ('In', 2.10, 2.28)}   # first guess, metal to O and to N
COMPLEX = ['al-q', 'ga-q', 'in-q', 'al-qno2', 'al-qcl', 'al-qbr', 'in-qno2', 'in-qcl', 'in-qbr']

def folded(name, count=30, seed=7):
    m = Chem.AddHs(Chem.MolFromSmiles(ORGANIC[name]))
    ids = list(AllChem.EmbedMultipleConfs(m, count, randomSeed=seed))
    e = [r[1] for r in AllChem.MMFFOptimizeMoleculeConfs(m, maxIters=4000)]
    return m, sorted(zip(e, ids))

def relaxed(el, x, steps=300):
    from ase import Atoms
    from ase.optimize import LBFGS
    from tblite.ase import TBLite
    a = Atoms(el, x)
    a.calc = TBLite(method='GFN2-xTB', verbosity=0)
    if not LBFGS(a, logfile=None).run(fmax=0.03, steps=steps): print('not converged')
    return a.get_potential_energy(), el, a.get_positions()

def organic(name):
    m, order = folded(name)
    el, tried, best = [a.GetSymbol() for a in m.GetAtoms()], [], None
    for e, i in order:                       # the three best folds that differ
        if any(abs(e - t) < 0.02 for t in tried): continue
        tried.append(e)
        if len(tried) > 3: break
        r = relaxed(el, m.GetConformer(i).GetPositions())
        if best is None or r[0] < best[0]: best = r
    return best

def chelate(name):
    metal, lig = name.split('-')
    symbol, do, dn = BOND[metal]
    m = Chem.AddHs(Chem.MolFromSmiles(LIGAND[lig]))
    AllChem.EmbedMolecule(m, randomSeed=3)
    AllChem.MMFFOptimizeMolecule(m)
    x, el = m.GetConformer().GetPositions(), [a.GetSymbol() for a in m.GetAtoms()]
    ring = m.GetSubstructMatch(Chem.MolFromSmarts('[O-]c1cccc2cccnc12'))
    o, n = ring[0], next(i for i in ring if el[i] == 'N')
    unit = lambda v: v / np.linalg.norm(v)
    u, far = unit(x[n] - x[o]), np.linalg.norm(x[n] - x[o])
    along = (do ** 2 - dn ** 2 + far ** 2) / (2 * far)
    out = x[o] + u * along - x.mean(0)
    out = unit(out - u * (out @ u))
    y = x - (x[o] + u * along + out * np.sqrt(max(do ** 2 - along ** 2, 0.01)))    # the metal at the origin
    def frame(p, q):
        s, t = unit(p + q), unit(p - q)
        return np.array([s, t, np.cross(s, t)])
    ex, ey, ez = np.eye(3)
    els, pos, F = [symbol], [np.zeros(3)], frame(unit(y[o]), unit(y[n]))
    for N, O in ((ex, -ey), (-ex, -ez), (ey, ez)):
        turn = frame(O, N).T @ F
        els += el
        pos += [turn @ p for p in y]
    return relaxed(els, np.array(pos))

def write(name, el, x):
    x = x - x.mean(0)
    V = np.linalg.eigh(x.T @ x)[1][:, ::-1]                 # the long axis along x
    if np.linalg.det(V) < 0: V[:, 2] *= -1
    rows = '\n'.join(f'{e:2s} {p[0]:9.4f} {p[1]:9.4f} {p[2]:9.4f}' for e, p in zip(el, x @ V))
    open(os.path.join(OUT, name + '.xyz'), 'w').write(f'{len(el)}\n{name}, relaxed with GFN2-xTB\n{rows}\n')

if __name__ == '__main__':
    if sys.argv[1:] == ['--field']:
        from rdkit.Chem import rdEHTTools                   # the same extended Hückel model, of another program
        for name in ORGANIC:
            m, order = folded(name)
            e = rdEHTTools.RunMol(m, confId=order[0][1])[1]
            v, half = e.GetOrbitalEnergies(), e.numElectrons // 2
            print(name, round(v[half] - v[half - 1], 2))
    else:
        for name in sys.argv[1:] or list(ORGANIC) + COMPLEX:
            write(name, *(chelate(name) if name in COMPLEX else organic(name))[1:])
            print(name, flush=True)
