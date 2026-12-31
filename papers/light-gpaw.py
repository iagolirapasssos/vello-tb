# light-gpaw.py - the DFT behind papers/data/light-dft.json and papers/wannier: one layer of MoS2 with PBE and plane waves of
# 400 eV in GPAW 24.1. The conductivity, the shift current and the tight-binding models come out of the same calculation.
#   mpirun -n 4 python3 light-gpaw.py scf      the density
#   mpirun -n 4 python3 light-gpaw.py states   48 bands on 24 x 24 points, with every momentum matrix element
#   python3 light-gpaw.py light 0.1            sigma_xx (e2/4hbar) and sigma_yyy of the shift current (nm uA/V2)
#   python3 light-gpaw.py path                 the bands along G-K-M-G
#   python3 light-gpaw.py wannier              the _hr.dat files with 11 and 5 orbitals
import sys, json, numpy as np

if sys.argv[1]=='scf':
    from ase import Atoms
    from gpaw import GPAW, PW, FermiDirac
    a=3.190; z=3.130/2; L=16+2*z
    cell=[(a,0,0),(a/2,a*np.sqrt(3)/2,0),(0,0,L)]
    # the metal in the middle of a prism of sulphur, as in the "mx2" prototype of the library
    f=[(1/3,1/3,.5),(2/3,2/3,.5+z/L),(2/3,2/3,.5-z/L)]
    at=Atoms('MoS2',cell=cell,pbc=(1,1,1)); at.set_scaled_positions(f)
    c=GPAW(mode=PW(400),xc='PBE',kpts=(12,12,1),occupations=FermiDirac(0.01),txt='scf.txt')
    at.calc=c; at.get_potential_energy(); c.write('scf.gpw')

elif sys.argv[1]=='states':
    from gpaw import GPAW
    from gpaw.mpi import world
    from gpaw.nlopt.matrixel import make_nlodata
    c=GPAW('scf.gpw',txt=None).fixed_density(kpts=dict(size=(24,24,1),gamma=True),symmetry={'point_group':False},nbands=56,convergence={'bands':48},txt='nscf24.txt')
    c.write('nscf24.gpw',mode='all')
    d=make_nlodata('nscf24.gpw',world,ni=0,nf=48)
    if world.rank==0: np.savez('nlo24.npz',w=d.w_sk,f=d.f_skn,E=d.E_skn,p=d.p_skvnn)

elif sys.argv[1]=='light':
    d=np.load('nlo24.npz'); E=d['E'][0]; p=d['p'][0]; w=d['w'][0]; w=w/w.sum(); f=(d['f'][0]>.5)*1.0
    A=3.190**2*np.sqrt(3)/2; D=p*7.61996/0.529177
    om=np.linspace(0,8,401); wid=float(sys.argv[2]); nv=13
    def gauss(x): return np.exp(-(x/wid)**2/2)/wid/np.sqrt(2*np.pi)
    out={}
    for name,lo,hi in (('all',0,48),('11',6,17),('5',12,17)):
        s=np.zeros(len(om)); sh=np.zeros(len(om))
        for k in range(len(E)):
            e=E[k]; v=D[k]
            O=e[:,None]-e[None,:]; inv=O/(O**2+.02**2)
            a=v[1]; da=np.real(np.diag(a)); 
            for i in range(lo,nv):
                for j in range(nv,hi):
                    de=e[j]-e[i]
                    if de>8.5: continue
                    g=gauss(om-de)
                    s+=w[k]*2*abs(v[0][j,i])**2/de*g
                    l=np.ones(48,bool); l[i]=l[j]=False
                    x=2*a[i,j]*(da[i]-da[j])/(-de)+ (a[i,l]*a[l,j]*inv[l,j]).sum()-(a[i,l]*a[l,j]*inv[i,l]).sum()
                    sh+=w[k]*2*g*2*np.imag(a[j,i]*x)/(de*-de)
        out[name]={'sigma':list(np.round(4*np.pi*s/A,4)),'shift':list(np.round(.1*np.pi/2*243.4134807/A*sh,3))}
        print(name,np.round(4*np.pi*s/A,2)[::25],np.round(.1*np.pi/2*243.4134807/A*sh,1)[::25])
    out['omega']=list(np.round(om,3)); json.dump(out,open('light.json','w'))

elif sys.argv[1]=='path':
    from gpaw import GPAW
    from ase.dft.kpoints import bandpath
    sp={'G':[0,0,0],'K':[1/3,2/3,0],'M':[0,.5,0]}
    c0=GPAW('scf.gpw',txt=None); cell=c0.atoms.cell
    P=['G','K','M','G']; ks=[]; xs=[]; x=0; tick=[0]
    B=np.linalg.inv(cell[:]).T*2*np.pi
    for a,b in zip(P,P[1:]):
        n=20
        A=np.array(sp[a]);D=np.array(sp[b])-A; L=np.linalg.norm(D@B)
        for i in range(n): ks.append(A+D*i/n); xs.append(x+L*i/n)
        x+=L; tick.append(x)
    ks.append(np.array(sp['G'],float)); xs.append(x)
    c=c0.fixed_density(kpts=ks,symmetry='off',nbands=24,convergence={'bands':19},txt='path.txt')
    E=np.array([c.get_eigenvalues(k) for k in range(len(ks))])
    np.savez('path.npz',x=xs,ticks=tick,E=E)

elif sys.argv[1]=='wannier':
    from gpaw import GPAW
    c=GPAW('nscf24.gpw',txt=None); n=24
    at=c.atoms; cell=at.cell[:2,:2]; ef=c.get_fermi_level()
    kb=c.wfs.kd.bzk_kc; ib=c.wfs.kd.ibzk_kc; N=len(ib)
    E=np.array([c.get_eigenvalues(k) for k in range(N)])[:, :48]
    nb=E.shape[1]
    S=c.wfs.setups
    P=[]
    for u in range(N):
        kpt=c.wfs.kpt_u[u]; P.append([kpt.projections[a][:].copy() for a in range(3)])
    def col(a,l,which):
        i=0;f=[]
        for j,L in enumerate(S[a].l_j):
            if L==l: f.append(i)
            i+=2*L+1
        return list(range(f[which],f[which]+2*l+1))
    iMo=col(0,2,0); iS=col(1,1,0)
    nv=13
    val=E[:,nv-1].max(); con=E[:,nv].min(); print('gap',con-val,'ibz',N)
    def model(kind):
        if kind==11: b=slice(6,17); A=[np.hstack([p[0][b][:,iMo],p[1][b][:,iS],p[2][b][:,iS]]) for p in P]; own=[0]*5+[1]*3+[2]*3
        else: b=slice(12,17); A=[p[0][b][:,iMo] for p in P]; own=[0]*5
        m=len(own); H={}; sm=9
        key=lambda k: tuple(int(x) for x in np.round(np.array(k[:2])*n).astype(int)%n)
        for i in range(N):
            U,s,V=np.linalg.svd(A[i],full_matrices=False); sm=min(sm,s.min()/s.max()); W=U@V
            # <w|H|w'> = sum_n A*_nw E_n A_nw' with A_nw = <w|psi_n>* ...
            h=(W.T*(E[i][b]-val))@W.conj()
            H[key(ib[i])]=h
            H.setdefault(key(-ib[i]),h.conj())
        assert len(H)==n*n,len(H)
        out={}; R=range(-n//2+1,n//2+1)
        K=np.array(list(H)); HH=np.array([H[tuple(k)] for k in K])
        for r1 in R:
            for r2 in R:
                ph=np.exp(-2j*np.pi*(K@np.array([r1,r2]))/n)
                out[(r1,r2)]=(ph[:,None,None]*HH).sum(0)/n**2
        imag=max(abs(v.imag).max() for v in out.values()); print(kind,'smallest/largest singular',sm,'largest imaginary part',imag)
        return own,out
    tau=at.positions
    def dist(R,i,j,own): return np.linalg.norm(tau[own[j]]-tau[own[i]]+R[0]*at.cell[0]+R[1]*at.cell[1])
    sym=lambda h: (h+h.conj().T)/2
    def ham(out,own,k,keep):
        m=len(own); h=np.zeros((m,m),complex)
        for R,v in out.items(): h+=np.exp(2j*np.pi*(k[0]*R[0]+k[1]*R[1]))*v*keep[R]
        return h
    for kind in (11,5):
        own,out=model(kind); m=len(own)
        a=at.cell[0,0]
        for name,cut in (('all',99.),('nnn',a*np.sqrt(3)+.01),('nn',a+.01)):
            tot=0; keep={}
            for R,v in out.items():
                d=np.array([[dist(R,i,j,own) for j in range(m)] for i in range(m)])
                keep[R]=(d<cut)&(abs(v)>.01) if name!='raw' else np.ones_like(d)
                tot+=keep[R].sum()
            b=slice(6,17) if kind==11 else slice(12,17); err=[]
            for i in range(0,N):
                e=np.linalg.eigvalsh(sym(ham(out,own,ib[i],keep))); err.append(e-(E[i][b]-val))
            err=np.array(err); print(kind,name,'rmse %.1f meV'%(1e3*np.sqrt((err**2).mean())),'hoppings',tot,'range',max([np.linalg.norm(R[0]*at.cell[0]+R[1]*at.cell[1]) for R in keep if keep[R].any()]))
            Rs=[R for R in out if keep[R].any()]
            f=open(f'mos2-{kind}-{name}_hr.dat','w'); f.write(f'MoS2, {kind} bands, PBE with GPAW, projected Wannier functions, hoppings above 10 meV'+('' if name=='all' else f' up to {cut-.01:.2f} A')+f'\n{m:12d}\n{len(Rs):12d}\n')
            for q in range(0,len(Rs),15): f.write(''.join('%5d'%1 for _ in Rs[q:q+15])+'\n')
            for R in Rs:
                for j in range(m):
                    for i in range(m): f.write('%5d%5d%5d%5d%5d%12.6f%12.6f\n'%(R[0],R[1],0,i+1,j+1,out[R][i,j].real*keep[R][i,j],0.0))
            f.close()
        f=open(f'mos2-{kind}_centres.xyz','w'); f.write(f'{m+3}\nWannier centres at the atoms\n')
        for o in own: f.write('X %12.6f %12.6f %12.6f\n'%tuple(tau[o]))
        for s,p in zip(at.symbols,tau): f.write('%s %12.6f %12.6f %12.6f\n'%(s,*p))
        f.close()
    f=open('mos2.win','w'); f.write('begin unit_cell_cart\nAng\n'+''.join('%12.6f %12.6f %12.6f\n'%tuple(v) for v in at.cell)+'end unit_cell_cart\n\nbegin kpoint_path\nG 0 0 0  K 0.333333 0.666667 0\nK 0.333333 0.666667 0  M 0 0.5 0\nM 0 0.5 0  G 0 0 0\nend kpoint_path\n'); f.close()
