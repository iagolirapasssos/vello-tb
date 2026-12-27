# goldene-gpaw.py - our own PBE calculation of the sheet with plane waves (GPAW), to see how much two DFT programs differ:
#   python3 goldene-gpaw.py pw
import sys, numpy as np, time
from ase import Atoms
from gpaw import GPAW, PW, FermiDirac
mode=sys.argv[1]; a=2.59381
at=Atoms('Au',positions=[(0,0,8)],cell=[(a,0,0),(-a/2,a*np.sqrt(3)/2,0),(0,0,16)],pbc=(1,1,0 if mode=='lcao' else 1))
t=time.time()
kw=dict(mode='lcao',basis='dzp',h=0.18) if mode=='lcao' else dict(mode=PW(400),nbands=14,convergence={'bands':10})
c=GPAW(xc='PBE',kpts=(18,18,1),occupations=FermiDirac(0.05),txt=f'sheet-{mode}.txt',**kw)
at.calc=c; E=at.get_potential_energy(); ef=c.get_fermi_level()
print(mode,'E',E,'t',time.time()-t)
b=c.fixed_density(kpts=[(0,0,0),(0.5,0,0),(1/3,1/3,0)],symmetry='off',txt=None,**({} if mode=='lcao' else dict(nbands=14,convergence={'bands':10})))
for k,n in enumerate('GMK'): print(n,np.round(b.get_eigenvalues(k)-ef,2)[:12])
print('t',time.time()-t)
