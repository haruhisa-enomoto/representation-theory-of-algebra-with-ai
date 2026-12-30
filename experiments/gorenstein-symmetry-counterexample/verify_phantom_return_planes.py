"""Compute the ranks in all ten row-plane charts over Q using the QPA seed differential."""

from itertools import combinations
import json
from pathlib import Path
import subprocess
import platform
from tempfile import TemporaryDirectory


SEED_FILE = Path('data/gorenstein-symmetry-counterexample/liu_shen_phantom_seed_maps.json')

# Row and column operations in the fraction field of Q[variables]/P. No division
# is needed, since a nonzero pivot in this field is invertible. Reduction by the
# Groebner basis of P detects the zero polynomial at its generic point.
RANK_PROCEDURE = '''
proc genericRank(matrix M, ideal P)
{
    M=reduce(M,P);
    int r,i,j,h,k,p,q,d;
    poly x,y,tmp;
    while (r<nrows(M) && r<ncols(M)) {
        p=0; d=100000;
        for(i=r+1;i<=nrows(M);i++) {
            for(j=r+1;j<=ncols(M);j++) {
                if(M[i,j]!=0 && deg(M[i,j])<d) {d=deg(M[i,j]);p=i;q=j;}
            }
        }
        if(p==0) {return(r);}
        r++;
        for(j=r;j<=ncols(M);j++) {tmp=M[r,j];M[r,j]=M[p,j];M[p,j]=tmp;}
        for(i=r;i<=nrows(M);i++) {tmp=M[i,r];M[i,r]=M[i,q];M[i,q]=tmp;}
        x=M[r,r];
        for(i=r+1;i<=nrows(M);i++) {
            y=M[i,r];
            if(y!=0) {
                for(j=r+1;j<=ncols(M);j++) {M[i,j]=reduce(x*M[i,j]-y*M[r,j],P);}
            }
        }
    }
    return(r);
}
'''


def rref_chart(first, second):
    rows = [[0] * 5 for _ in range(2)]
    rows[0][first] = rows[1][second] = 1
    variables = []
    for i, pivot in enumerate((first, second)):
        for j in range(pivot + 1, 5):
            if j == second:
                continue
            name = f'x{i+1}{j+1}'
            rows[i][j] = name
            variables.append(name)
    return rows, variables


def relation_matrix(relations, rows):
    entries = []
    for relation in relations:
        for arrow in range(1,5):
            for h in range(2):
                terms = [f'({c})*{rows[h][j-1]}' for c,j,i in relation if i == arrow]
                entries.append('+'.join(terms) or '0')
    return ','.join(entries)


def differential_matrix(seed, rows):
    terms = seed['targets']['E']['projective_terms']['-1']['arrow_matrices']
    for j, matrix in enumerate(terms[4:]):
        assert matrix['entries'] == [[r, 5*r+j, 1, 1] for r in range(10)]
    differential = seed['targets']['E']['projective_differentials']['-2']['vertex_matrices'][2]
    assert (differential['rows'], differential['columns']) == (12,50)
    coefficients = {(i,j): (a,b) for i,j,a,b in differential['entries']}
    entries = []
    for i in range(12):
        for j in range(10):
            for h in range(2):
                terms = []
                for k in range(5):
                    if (i,5*j+k) in coefficients:
                        a,b = coefficients[i,5*j+k]
                        terms.append(f'({a}/{b})*{rows[h][k]}')
                entries.append('+'.join(terms) or '0')
    return ','.join(entries)


def check(seed, first, second, work):
    rows, variables = rref_chart(first, second)
    symbols = ','.join(variables or ['dummy'])
    section = 'dummy' if not variables else '0'
    source = f'''LIB "primdec.lib";
ring r=0,({symbols}),dp;
option(redSB);
{RANK_PROCEDURE}
matrix A[7][8]={relation_matrix(seed['relations'],rows)};
matrix d[12][20]={differential_matrix(seed,rows)};
ideal I=std(minor(A,6)+ideal({section}));
list L=minAssGTZ(I);
ideal P; int n;
for(int t=1;t<=size(L);t++) {{
    P=std(L[t]);
    if(reduce(1,P)!=0) {{
        n=genericRank(d,P);
        print("rank="+string(n));
        if(n==12) {{print("point="+string(P));}}
    }}
}}
quit;
'''
    target = work/f'chart-{first}{second}.sing'
    target.write_text(source)
    out = subprocess.run(['Singular','-q',str(target)],text=True,capture_output=True,check=True)
    lines = out.stdout.strip().splitlines()
    assert all(x.startswith(('rank=','point=')) for x in lines), (out.stdout,out.stderr)
    return sorted(int(line[5:]) for line in lines if line.startswith('rank=')), [x[6:] for x in lines if x.startswith('point=')]


def main():
    seed = json.loads(SEED_FILE.read_text())
    expected = {(0,1):[10], (0,2):[9,9,12], (0,4):[9,9,10], (2,4):[8], (3,4):[8]}
    report = {
        "field": "Q",
        "python": platform.python_version(),
        "singular": subprocess.check_output(["Singular", "--version"], text=True).splitlines()[0],
        "seed_file": str(SEED_FILE),
        "charts": [],
    }
    with TemporaryDirectory() as work:
        for first, second in combinations(range(5),2):
            ranks,points = check(seed,first,second,Path(work))
            assert ranks == expected.get((first,second),[]), (first,second,ranks)
            if (first,second)==(0,2):
                assert len(points)==1 and set(points[0].split(','))=={'x25','x24-2','x15','x14','x12-1'}, points
            else:
                assert not points
            report["charts"].append({
                "pivots": [first, second],
                "generic_ranks": ranks,
                "rank_twelve_prime": points,
            })
    print(json.dumps(report, indent=2))


if __name__=='__main__':
    main()
