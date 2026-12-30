import numpy as np, probe, gen
def to_algebra(h1,h2,mats):
    h=h1+h2; n=2+h
    gens=[]
    for a in range(h1): gens.append(gen.unit(n,0,2+a))
    for a in range(h2): gens.append(gen.unit(n,1,2+h1+a))
    for m in mats[1:]:
        g=np.zeros((n,n),dtype=np.int64); g[2:,2:]=m.T; gens.append(g)
    return gen.Algebra((1,1,h),gens)
for (h1,h2) in [(2,1),(3,3),(4,2)]:
    fam=probe.family(h1,h2)
    for idx,(info,mats) in enumerate(fam):
        P=probe.Problem(h1,h2,mats)
        if probe.x1_ok(P) or probe.box_failures(P,3): continue
        res=probe.close_chambers(P)
        A=to_algebra(h1,h2,mats)
        r2=gen.close_fan(A)
        inO=sum(1 for ch in [0] ) 
        rays=r2['rays']
        nO=len([g for g in rays if g[0]>=0 and g[1]>=0 and g[2]<=0])
        print((h1,h2),idx,'orthant engine: ch',res['chambers'],'rays',len(res['rays']),'| general: closed',r2['closed'],'chambers',r2['chambers'],'rays in O',nO, 'dimA',sum(A.dim.values()))
