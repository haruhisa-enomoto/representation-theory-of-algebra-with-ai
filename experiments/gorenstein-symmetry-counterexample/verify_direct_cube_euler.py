"""Check polynomial or modular nonzero-seed certificates using integers.

The construction note and full generator establish Q=UV and N=VU.
For the integer certificate this checks N*p(N)=0 and u*N*v witnesses.
For a disk certificate it also checks Q=UV, N=VU and N^r*V*w modulo101.
It verifies both persistent numerical seed obstructions, not an algebra
presentation or a counterexample to Gorenstein symmetry.
"""
import argparse
import json
from pathlib import Path


def matmul(a,b):
    return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]


def evaluate(coefficients,a):
    n=len(a)
    result=[[0]*n for _ in range(n)]
    for c in coefficients:
        result=matmul(result,a)
        for i in range(n):
            result[i][i]+=c
    return result


def verify_modular_disk(cert):
    assert cert['prime']==101
    p=cert['prime']
    def mm(a,b):
        return [[x%p for x in row] for row in matmul(a,b)]
    for side in ('forward','reverse'):
        data=cert[side]
        q,u,v,n,s=(data[key] for key in ('Q','U','V','N','seed'))
        r=data['rank']
        assert r>0 and len(q)==len(u)==len(s)==243
        for matrix,rows,cols in ((q,243,243),(u,243,r),(v,r,243),(n,r,r),(s,243,1)):
            assert len(matrix)==rows and all(len(row)==cols for row in matrix)
            assert all(isinstance(x,int) and 0<=x<p for row in matrix for x in row)
        assert mm(u,v)==q and mm(v,u)==n
        probe=mm(v,s)
        for _ in range(r):
            probe=mm(n,probe)
        assert probe==data['stable_probe'] and any(row[0] for row in probe)
        print(f'{side}: nonzero stable seed probe in a {r}-dimensional factor over F_{p}')
    assert cert['H_dim']==42051 and cert['seed_columns']==255
    assert cert['mirror_dim']==2*32400+2*cert['H_dim']+cert['E_dim']
    print('Verified both persistent modular seed orbits and dimension totals.')


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('certificate',type=Path)
    args=parser.parse_args()
    cert=json.loads(args.certificate.read_text())
    if cert.get('mode')=='modular_disk':
        verify_modular_disk(cert)
        return
    for key,poly_key,witness_key in [
        ('N','polynomial_coefficients','forward_Q2_seed_witness'),
        ('N_right','right_polynomial_coefficients','reverse_Q2_seed_witness')]:
        n=cert[key]
        assert len(n)==6 and all(len(row)==6 for row in n)
        coefficients=cert[poly_key]
        assert len(coefficients)==7 and coefficients[0]==1
        assert coefficients[-1]==0 and coefficients[-2]!=0
        assert evaluate(coefficients,n)==[[0]*6 for _ in range(6)]
        w=cert[witness_key]
        assert len(w['u'])==len(w['v'])==6
        value=matmul(matmul([w['u']],n),[[x] for x in w['v']])[0][0]
        assert value==w['value'] and value!=0
        print(f"{witness_key}: row {w['row']}, column {w['column']}, value {value}")
    assert cert['H_dim']==sum(cert['M_dimensions'])+32000
    assert cert['mirror_dim']==2*32400+2*cert['H_dim']+cert['E_dim']
    print('Verified both persistent seed obstructions and the dimension totals.')


if __name__=='__main__':
    main()
