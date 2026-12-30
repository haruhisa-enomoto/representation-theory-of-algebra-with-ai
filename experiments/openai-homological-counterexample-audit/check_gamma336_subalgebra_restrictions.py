"""Exact restriction obstructions for all subalgebras containing the radical square.

QPA reconstructs A and its canonical path basis. SymPy computes only graded
Cartan identities. The complete scan covers 1,099,597 dimension profiles of arrow subspaces
across all 52 vertex partitions. Five exceptions to the integer-evaluation
filter receive full polynomial checks. Subspace directions are not sampled.
"""
from datetime import datetime
from hashlib import sha256
from importlib.metadata import version
from itertools import product
from pathlib import Path
from collections import Counter
import json
import qpa
import sympy as sp
from sympy.polys.matrices import DomainMatrix
from sympy.polys.matrices.exceptions import DMNonInvertibleMatrixError

source=Path('data/openai-homological-counterexample-audit/gamma336-verification.json')
cert=json.loads(source.read_text());field=qpa.Field.rational()
quiver=qpa.Quiver([str(i) for i in range(5)],[tuple(a) for a in cert['arrows']])
path=qpa.PathAlgebra(field,quiver);relations=[]
for terms in cert['relations']:
    relation=path.zero()
    for coefficient,word in terms:
        relation+=path.element(quiver.path(word)).scale_left(field.element(coefficient))
    relations.append(relation)
algebra=path.quotient(relations)
assert int(algebra.dimension())==336
z=sp.Symbol('z');C=sp.zeros(5)
for b in algebra.canonical_basis():
    w=b.leading_monomial
    C[int(w.source),int(w.target)]+=z**w.length
assert C.subs(z,1)==sp.Matrix(cert['cartan_matrix'])
h=sp.Matrix([[z**4,4*z**3,6*z**2,4*z,1]])

def partitions(values):
    if not values:
        yield []
        return
    first,*rest=values
    for part in partitions(rest):
        yield [(first,)]+part
        for i in range(len(part)):
            yield part[:i]+[(first,)+part[i]]+part[i+1:]

def obstruction(matrix,hilbert):
    coordinates=sp.Matrix([[sp.cancel(x) for x in hilbert*matrix.inv(method='DM')]])
    assert all(sp.cancel(x)==0 for x in coordinates*matrix-hilbert)
    bad=[i for i,x in enumerate(coordinates)
         if len(sp.Poly(sp.denom(x),z).terms())>1]
    assert bad,'Unexpected passing subalgebra'
    return {'graded_cartan':[[str(x) for x in row] for row in matrix.tolist()],
            'module_hilbert':[str(x) for x in hilbert],
            'euler_coordinates':[str(x) for x in coordinates],
            'non_laurent_coordinates':bad}

partition_records=[]
for part in partitions(list(range(5))):
    if len(part)==5:
        continue
    F=sp.zeros(len(part),5)
    for i,block in enumerate(part):
        for j in block:
            F[i,j]=1
    B=F*C*F.T-sp.diag(*[len(block)-1 for block in part])
    record={'partition':part,'dimension':int(sum(B.subs(z,1)))}
    assert record['dimension']==331+len(part)
    record.update(obstruction(B,h*F.T));partition_records.append(record)
assert len(partition_records)==51
assert Counter(r['dimension'] for r in partition_records)=={332:1,333:15,334:25,335:10}
print('All 51 proper radical-preserving subalgebras obstruct every N_m.',flush=True)

arrow_records=[]
Ddown=1+2*z**2+12*z**4+24*z**6+16*z**8
Dup=1+5*z**2+20*z**4+40*z**6+40*z**8+16*z**10
for i in range(4):
    for a,b in [(i+1,i),(i,i+1)]:
        B=C.copy();B[a,b]-=z
        record={'source':a,'target':b,'arrow_space_dimension':int(C[a,b].coeff(z)),
                'dimension':335}
        record.update(obstruction(B,h))
        coordinate=i+1 if a==i+1 else i
        expected=(-1)**coordinate*z**(4-coordinate)/(Ddown if a==i+1 else Dup)
        assert sp.cancel(sp.sympify(record['euler_coordinates'][coordinate])-expected)==0
        record['displayed_coordinate']=coordinate
        record['displayed_obstruction']=str(expected)
        arrow_records.append(record)
assert len(arrow_records)==8
print('All eight arrow-space hyperplane families obstruct every N_m.',flush=True)

# Every subalgebra containing rad(A)^2 is conjugate to one with a
# partition idempotent algebra and a sub-bimodule of the degree-one space.
# C_B(0)=I makes the formal coefficients of h_B C_B^{-1} integral.
# A nonintegral value at z=2 therefore disproves polynomiality over Q.
all_partitions=[[(i,) for i in range(5)]]+[r['partition'] for r in partition_records]
scan_records=[];exceptions=[];by_blocks=Counter();by_dimension=Counter()
for number,part in enumerate(all_partitions):
    F=sp.zeros(len(part),5)
    for i,block in enumerate(part):
        for j in block:F[i,j]=1
    CC=F*C*F.T-sp.diag(*[len(block)-1 for block in part]);hh=h*F.T
    assert CC.subs(z,0)==sp.eye(len(part))
    iv=DomainMatrix.from_Matrix(hh.subs(z,2)).convert_to(sp.ZZ);base=CC.subs(z,2)
    spaces=[(a,b,int(CC[a,b].coeff(z))) for a in range(len(part)) for b in range(len(part)) if CC[a,b].coeff(z)]
    count=0;fallbacks=0
    for removed in product(*[range(d+1) for a,b,d in spaces]):
        if len(part)==5 and not any(removed):continue
        B=base.copy()
        for (a,b,d),r in zip(spaces,removed):B[a,b]-=2*r
        dm=DomainMatrix.from_Matrix(B).convert_to(sp.ZZ)
        try:
            inverse,denominator=dm.inv_den()
            values=(iv*inverse).to_Matrix();denominator=int(denominator)
            bad=[i for i,x in enumerate(values) if x%denominator]
        except DMNonInvertibleMatrixError:
            denominator=0;bad=[]
        if not bad:
            BP=CC.copy()
            for (a,b,d),r in zip(spaces,removed):BP[a,b]-=z*r
            record={'partition':part,'spaces':spaces,'removed_dimensions':removed,
                    'dimension':331+len(part)-sum(removed),
                    'evaluation_inverse_denominator':denominator}
            record.update(obstruction(BP,hh));exceptions.append(record);fallbacks+=1
        count+=1;by_dimension[331+len(part)-sum(removed)]+=1
    by_blocks[len(part)]+=count
    scan_records.append({'partition':part,'arrow_spaces':spaces,'profiles':count,'polynomial_fallbacks':fallbacks})
    print('Partition',number,'profiles',count,'fallbacks',fallbacks,flush=True)
assert dict(by_blocks)=={5:104975,4:563760,3:409304,2:21529,1:29}
assert sum(by_blocks.values())==1099597
assert len(exceptions)==5
assert min(by_dimension)==304 and max(by_dimension)==335

output={'date':datetime.now().astimezone().isoformat(),'agent':'/root','field':'Q',
        'backend':'qpa-rust','version':version('qpa-rust'),'sympy_version':sp.__version__,
        'input':str(source),'input_sha256':sha256(source.read_bytes()).hexdigest(),
        'script_sha256':sha256(Path(__file__).read_bytes()).hexdigest(),
        'convention':'right modules; QPA traversal products; C_ij counts paths i to j',
        'graded_cartan':[[str(x) for x in row] for row in C.tolist()],
        'base_module_hilbert':[str(x) for x in h],
        'partition_cases':partition_records,'arrow_space_cases':arrow_records,
        'all_radical_square_subalgebras':{'partitions':scan_records,
         'profiles':sum(by_blocks.values()),'counts_by_blocks':dict(by_blocks),
         'counts_by_dimension':dict(by_dimension),'polynomial_fallbacks':exceptions},
        'scope':'restrictions of N_m, all m>=0; no finitistic-dimension bound'}
out=Path('data/openai-homological-counterexample-audit/gamma336-subalgebra-restrictions.json')
out.write_text(json.dumps(output,indent=2)+'\n');print(out)
