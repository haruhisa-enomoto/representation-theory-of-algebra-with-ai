"""Generate and verify two E7 extensions with the same defect support.

Run with --generate to regenerate the local certificate, or without it to
check the saved matrices and injections without a search for witnesses.
"""
import sys,json,itertools,importlib.metadata,argparse
from datetime import datetime
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[2]))
import qpa
from lib.ar_knitting_qpa import knit_indecomposables
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--certificate',type=Path,default=Path('data/extension-closed-subcategories/defect-support-ambiguity.json'))
parser.add_argument('--generate',action='store_true')
args=parser.parse_args()
edges=[('0','1','a'),('1','2','b'),('3','2','c'),('4','3','d'),('5','2','e'),('6','4','x6')]
f=qpa.Field.prime(5);a=qpa.PathAlgebra(f,qpa.Quiver([str(i) for i in range(7)],edges)).quotient([])
if not args.generate:
    saved=json.loads(args.certificate.read_text())
    assert saved['field']==5 and saved['edges']==[list(e) for e in edges]
    def decode(record):
        return a.module_from_integer_matrices(record['dim'],[(name,matrix) for (s,t,name),matrix in zip(edges,record['arrows']) if record['dim'][int(s)] and record['dim'][int(t)]])
    modules=[decode(record) for record in saved['catalog']]
    dims=[tuple(m.dimension_vector) for m in modules]
    assert len(modules)==63 and len(set(dims))==63
    assert all(len(m.hom_basis_to(m))==1 for m in modules)
    # E7 has 63 positive roots. These 63 pairwise different absolutely
    # indecomposable modules exhaust its indecomposables after base change.
    sub,quotient=decode(saved['U']),decode(saved['V'])
    middles=[]
    for witness in saved['witnesses']:
        middle=decode(witness['middle'])
        matrices=[[[f.element(c) for c in row] for row in matrix] for matrix in witness['injection']]
        injection=sub.homomorphism_to(middle,matrices)
        assert injection.is_injective and injection.cokernel().isomorphic_to(quotient)
        middles.append(middle)
    assert not middles[0].isomorphic_to(middles[1])
    hom=lambda x,y:len(x.hom_basis_to(y))
    defects=[[hom(t,sub)+hom(t,quotient)-hom(t,middle) for t in modules] for middle in middles]
    assert defects==saved['defects'] and defects[0]!=defects[1]
    assert all((x>0)==(y>0) for x,y in zip(*defects))
    print('verified: two exact sequences, different middle terms, equal defect supports on all 63 E7 indecomposables')
    sys.exit(0)
cat=knit_indecomposables(a,expected_count=63);assert cat.complete
ms=list(cat.modules);bydim={tuple(m.dimension_vector):m for m in ms}
U=bydim[0,0,1,0,0,0,0];V=bydim[1,2,3,3,2,2,1]
E=bydim[1,2,4,3,2,2,1]
parts=[bydim[1,1,2,1,1,1,0],bydim[0,1,2,2,1,1,1]]
F=qpa.MatrixModule.direct_sum(parts)
encode=lambda xs:[[[z.representative for z in r] for r in m] for m in xs]
def module(m):return dict(dim=m.dimension_vector,arrows=encode(m.arrow_matrices))
ws=[]
for mid in (E,F):
 basis=U.hom_basis_to(mid)
 for coeffs in itertools.product(range(5),repeat=len(basis)):
  if not any(coeffs) or next(x for x in coeffs if x)!=1:continue
  inc=basis[0].zero()
  for c,b in zip(coeffs,basis):
   if c:inc=inc.add(b.scale(f.element(c)))
  if inc.is_injective and inc.cokernel().isomorphic_to(V):
   ws.append(dict(middle=module(mid),injection=encode(inc.vertex_matrices)));break
 else:raise RuntimeError('no witness')
 print('witness found',coeffs,flush=True)
H=lambda x,y:len(x.hom_basis_to(y))
deltas=[[H(t,U)+H(t,V)-H(t,mid) for t in ms] for mid in (E,F)]
assert all((x>0)==(y>0) for x,y in zip(*deltas)) and deltas[0]!=deltas[1]
assert all(H(t,t)==1 for t in ms)
payload=dict(date=datetime.now().astimezone().isoformat(),agent='/root',engine='qpa-rust',version=importlib.metadata.version('qpa-rust'),field=5,edges=edges,conventions='right modules; traversal-order paths; row matrices',catalog=[module(m) for m in ms],U=module(U),V=module(V),witnesses=ws,defects=deltas)
args.certificate.parent.mkdir(parents=True,exist_ok=True)
args.certificate.write_text(json.dumps(payload,indent=2)+'\n')
print('different at',[(ms[t].dimension_vector,x,y) for t,(x,y) in enumerate(zip(*deltas)) if x!=y])
