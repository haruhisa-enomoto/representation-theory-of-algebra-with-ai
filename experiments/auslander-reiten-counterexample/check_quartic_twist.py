"""Check the Q(i) twisted extension, represented as a 40-dimensional Q-algebra.

This checks finite algebra identities only. It does not construct the very
large induction bimodule or certify the final all-degree Ext argument.
"""
import argparse
from datetime import datetime
from importlib.metadata import version
from itertools import product
import json
from pathlib import Path
import platform
import qpa


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    field = qpa.Field.rational()
    letters = 'exyzuvtjfn'
    index = {a: j for j, a in enumerate(letters)}
    degrees = [0, 2, 2, 4, 1, 3, 1, 3, 0, 2]
    corners = [(0, 0)]*4 + [(0, 1)]*2 + [(1, 0)]*2 + [(1, 1)]*2
    ctable = [[[0]*10 for _ in letters] for _ in letters]
    def put(a, b, c, coefficient=1):
        ctable[index[a]][index[b]][index[c]] += coefficient
    for a, (left, right) in zip(letters, corners):
        put('ef'[left], a, a)
        if a not in 'ef': put(a, 'ef'[right], a)
    for a, b, c, coefficient in [
        ('x','y','z',2), ('y','x','z',1), ('x','u','v',1), ('y','u','v',1),
        ('t','x','j',1), ('t','y','j',4), ('u','t','y',1), ('u','t','x',2),
        ('v','t','z',2), ('u','j','z',1), ('t','u','n',3), ('n','t','j',2), ('u','n','v',1),
    ]: put(a,b,c,coefficient)
    # Complex coefficients are encoded by powers of i. The only twist is
    # phi * a = phi alpha(a), alpha(a)=i^degree(a) a, on the dual's right side.
    products = {}
    for a,b,c in product(range(10), repeat=3):
        if ctable[a][b][c]: products.setdefault((a,b),[]).append((c,ctable[a][b][c],0))
        if ctable[c][a][b]: products.setdefault((a,b+10),[]).append((c+10,ctable[c][a][b],0))
        if ctable[a][c][b]: products.setdefault((b+10,a),[]).append((c+10,ctable[a][c][b],degrees[a]))
    table = [[[0]*40 for _ in range(40)] for _ in range(40)]
    for a,b in product(range(40),repeat=2):
        for c,coefficient,power in products.get((a//2,b//2),[]):
            exponent=(a%2+b%2+power)%4
            table[a][b][2*c+exponent%2] += coefficient*(1 if exponent<2 else -1)
    algebra=qpa.StructureConstantsAlgebra(field,[[[field.element(v) for v in row] for row in plane] for plane in table])
    basis=algebra.basis_elements
    multiplied=[[a*b for b in basis] for a in basis]
    for a,b,c in product(range(40),repeat=3):
        assert multiplied[a][b]*basis[c] == basis[a]*multiplied[b][c], ('associativity',a,b,c)
    unit=[int(j in [0,16]) for j in range(40)]
    assert algebra.find_multiplicative_identity()==algebra.element([field.element(v) for v in unit])
    imaginary=algebra.element([field.element(int(j in [1,17])) for j in range(40)])
    assert imaginary*imaginary==algebra.element([field.element(-v) for v in unit])
    assert all(imaginary*a==a*imaginary for a in basis)

    vectors=qpa.PathAlgebra(field,qpa.Quiver(['v'],[])).module_from_integer_matrices([40],[])
    nu_matrix=[[field.element(0)]*40 for _ in range(40)]
    signed_permutation=[]
    for a in range(40):
        letter=a//2
        exponent=(a%2+(-degrees[letter] if letter<10 else degrees[letter-10]))%4
        target=2*letter+exponent%2
        sign=1 if exponent<2 else -1
        nu_matrix[a][target]=field.element(sign)
        signed_permutation.append([target,sign])
    nu=vectors.homomorphism_to(vectors,[nu_matrix])
    assert nu.compose(nu).compose(nu).compose(nu).vertex_matrices==vectors.identity().vertex_matrices
    def apply_nu(a):
        return algebra.element(nu.image(vectors.element([a.coordinates])).basis_coefficients)
    nu_basis=[apply_nu(a) for a in basis]
    def trace(a):
        coords=a.coordinates
        assert all(coords[j].denominator=='1' for j in [20,36])
        return sum(int(coords[j].numerator) for j in [20,36])
    gram=[]
    for a in range(40):
        gram.append([])
        for b in range(40):
            assert apply_nu(multiplied[a][b])==nu_basis[a]*nu_basis[b], ('Nakayama automorphism',a,b)
            value=trace(multiplied[a][b])
            assert value==trace(basis[b]*nu_basis[a]), ('Frobenius identity',a,b)
            gram[-1].append(field.element(value))
    assert vectors.homomorphism_to(vectors,[gram]).kernel().dimension==0

    # The complex trace of alpha^{-1} on each C-corner: record real and
    # imaginary parts by summing the known diagonal eigenvalues i^{-degree}.
    weighted=[]
    for left,right in product(range(2),repeat=2):
        parts=[0,0]
        for j,corner in enumerate(corners):
            if corner==(left,right):
                exponent=(-degrees[j])%4
                parts[exponent%2] += 1 if exponent<2 else -1
        assert parts==[0,0], (left,right,parts)
        weighted.append({'corner':[left,right],'weighted_trace_Q_i':parts})
    output={
        'schema':1,'date':datetime.now().astimezone().isoformat(),'agent':'/root',
        'backend':{'name':'qpa-rust','version':version('qpa-rust'),'python':platform.python_version()},
        'field':'Q(i), represented by restriction of scalars to Q','q':2,
        'basis':'for each letter in exyzuvtjfnEXYZUVTJFN, the letter followed by i times the letter',
        'dimension_over_Q':40,'associativity_triples':64000,'frobenius_pairs':1600,
        'frobenius_pairing_rank':40,'nakayama_fourth_power_identity':True,
        'nakayama_signed_permutation':signed_permutation,'weighted_corner_traces':weighted,
        'structure_constants':[[a,b,c,v] for a in range(40) for b in range(40) for c,v in enumerate(table[a][b]) if v],
        'scope':'finite seed identities only; no finite computation of the final ARC module or its Ext groups',
    }
    args.output.parent.mkdir(parents=True,exist_ok=True)
    args.output.write_text(json.dumps(output,indent=2)+'\n')
    print(json.dumps({'output':str(args.output),'passed':True,'associativity_triples':64000,'frobenius_rank':40}))


if __name__=='__main__':
    main()
