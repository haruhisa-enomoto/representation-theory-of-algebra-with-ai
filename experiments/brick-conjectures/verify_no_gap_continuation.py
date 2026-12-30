"""Generate/replay eleven fixed F5 censuses from the October 18 no-gap attack.

All algebra, module, Hom/Ext, isomorphism, and AR operations use QPA.
No discovery inputs are needed. Replay checks saved modules and AR closure;
--generate rebuilds the same fixed censuses (not the exploratory search).
"""
import argparse
from datetime import datetime
import importlib.metadata
import json
from pathlib import Path
import sys
import time

import qpa

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from lib.ar_knitting_qpa import _knitting_neighbors, knit_indecomposables

NAMES = ['R6', 'R24', 'ext-4', 'ext-7', 'ext-15', 'co-2', 'co-30',
         'co-39', 'square-out', 'square-in-b', 'square-in-e']
COUNTS = [114, 117, 59, 60, 113, 59, 63, 108, 53, 53, 38]
BRICK_COUNTS = [21, 23, 19, 20, 20, 19, 20, 25, 38, 38, 32]
BASE_ARROWS = [('c', '0', 'u'), ('0', '0', 'x'),
               ('0', 'e', 'v'), ('c', 'b', 'w')]
BASE_MATRICES = [ [[1,0,0],[0,1,0]], [[0,0,1],[0,0,0],[0,0,0]],
                  [[1],[1],[0]], [[0],[1]] ]


def presentation(name):
    vertices = ['c', '0', 'e', 'b', 'new']
    arrows = BASE_ARROWS + [('new', 'c', 't' if name in ['R6','R24'] else 't0')]
    paths = ['x*x', 'x*v']
    extra = {'R6': ['t*w','t*u*x'], 'R24': ['t*w','t*u*v'],
             'ext-4': ['t0*u','t0*w'], 'ext-7': ['t0*u'],
             'ext-15': ['t0*w','t0*u*x','t0*u*v']}
    if name in extra:
        paths += extra[name]
    elif name.startswith('co-'):
        vertices = [v+'_op' for v in vertices[:-1]] + ['new']
        arrows = [(v+'_op',u+'_op',a+'_op') for u,v,a in BASE_ARROWS]
        arrows += [('new','e_op','t0')]
        paths = ['x_op*x_op','v_op*x_op']
        if name == 'co-2': paths += ['t0*v_op']
        elif name == 'co-30': paths += ['t0*v_op*u_op','t0*v_op*x_op']
        else:
            assert name == 'co-39'
            arrows += [('new','b_op','t1')]
            paths += ['t1*w_op+t0*v_op*u_op','t0*v_op*x_op']
    else:
        assert name.startswith('square-')
        vertices = ['1','2','3','4','5','6']
        arrows = [('1','2','a'),('2','4','b'),('1','3','c'),
                  ('3','4','d'),('2','5','e')]
        arrows += [('2','6','f')] if name == 'square-out' else [('6','2','f')]
        paths = ['a*b', {'square-out':'a*f','square-in-b':'f*b','square-in-e':'f*e'}[name]]
    return dict(vertices=vertices, arrows=[list(a) for a in arrows], relations=paths)


def algebra(spec):
    P = qpa.PathAlgebra(qpa.Field.prime(5), qpa.Quiver(
        spec['vertices'], [tuple(a) for a in spec['arrows']]))
    relations = []
    for expression in spec['relations']:
        relation = P.zero()
        for word in expression.split('+'):
            names = word.split('*'); term = P.generator(names[0])
            for name in names[1:]: term = term * P.generator(name)
            relation = relation + term
        relations.append(relation)
    return P.quotient(relations)


def module(A, spec, row):
    support = {v for v,d in zip(spec['vertices'],row['dimension_vector']) if d}
    return A.module_from_integer_matrices(row['dimension_vector'], [
        (a,m) for (u,v,a),m in zip(spec['arrows'],row['matrices'])
        if u in support and v in support])


def encode(M):
    return dict(dimension_vector=M.dimension_vector,
                matrices=[[[x.representative for x in r] for r in m]
                          for m in M.arrow_matrices])


def inherited_brick(A, spec, name):
    matrices = BASE_MATRICES
    if name.startswith('co-'):
        matrices = [[list(r) for r in zip(*m)] for m in matrices]
    return A.module_from_integer_matrices([2,3,1,1,0], [
        (a,m) for (_,_,a),m in zip(spec['arrows'],matrices)])


def verify_case(name, rows):
    spec = presentation(name); A = algebra(spec)
    modules = [module(A,spec,r) for r in rows]
    assert len(modules) == COUNTS[NAMES.index(name)], (name,'count')
    buckets = {}
    for i,M in enumerate(modules):
        key = tuple(M.dimension_vector)
        assert all(not M.isomorphic_to(modules[j]) for j in buckets.get(key,[])), (name,'duplicate',i)
        buckets.setdefault(key,[]).append(i)
    def index(M):
        for i in buckets.get(tuple(M.dimension_vector),[]):
            if M.isomorphic_to(modules[i]): return i
        raise AssertionError((name,'missing module',M.dimension_vector))
    for family in [A.simple_modules(),A.indecomposable_projectives(),A.indecomposable_injectives()]:
        for M in family: index(M)
    bricks = []; hard = []; faithful = []; simple = A.simple_modules()
    for i,M in enumerate(modules):
        end = M.endomorphism_algebra()
        assert end.dimension-len(end.radical_basis_matrices)==1, (name,'nonsplit/nonlocal End',i)
        for N in _knitting_neighbors(M): index(N)
        if end.dimension != 1: continue
        bricks.append(i)
        if not M.annihilator(): faithful.append(i)
        if M.dimension == 1: continue
        s = M.socle().dimension_vector; t = M.top().dimension_vector
        e = M.ext1_dimensions(simple); f = [S.ext1_dimension(M) for S in simple]
        if max([x-y for x,y in zip(s,e)]+[x-y for x,y in zip(t,f)]) <= 0:
            assert not name.startswith('square-'), (name,'unexpected hard brick',i)
            assert M.isomorphic_to(inherited_brick(A,spec,name)), (name,'new hard brick',i)
            hard.append(i)
    assert len(bricks)==BRICK_COUNTS[NAMES.index(name)], (name,'brick count')
    assert len(hard)==(0 if name.startswith('square-') else 1), (name,'hard count')
    vectors={tuple(modules[i].dimension_vector) for i in bricks}
    for i in bricks:
        d=modules[i].dimension_vector
        if sum(d)>1:
            assert any(dj and tuple(x-(j==k) for k,x in enumerate(d)) in vectors for j,dj in enumerate(d)), (name,'coordinate gap',i)
    spectrum=sorted({sum(v) for v in vectors})
    assert spectrum==list(range(1,max(spectrum)+1)), (name,'dimension gap')
    return dict(name=name, algebra_dimension=int(A.dimension()), indecomposables=len(modules),
                bricks=len(bricks), spectrum=spectrum, all_End_residues_F5=True,
                AR_closed=True, coordinate_descent=True, hard_bricks=hard,
                faithful_bricks=faithful)


def main():
    parser=argparse.ArgumentParser()
    group=parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--generate',type=Path)
    group.add_argument('--verify',type=Path)
    parser.add_argument('--report',type=Path)
    args=parser.parse_args(); start=time.monotonic()
    if args.generate:
        cases=[]
        for name in NAMES:
            spec=presentation(name); A=algebra(spec)
            c=knit_indecomposables(A,expected_count=COUNTS[NAMES.index(name)])
            assert c.complete
            cases.append(dict(name=name,presentation=spec,modules=[encode(M) for M in c.modules]))
        data=dict(schema='no-gap-continuation-v1',field='F5',cases=cases)
        args.generate.parent.mkdir(parents=True,exist_ok=True)
        args.generate.write_text(json.dumps(data,indent=2)+'\n')
    else: data=json.loads(args.verify.read_text())
    assert data['schema']=='no-gap-continuation-v1' and data['field']=='F5'
    assert [c['name'] for c in data['cases']]==NAMES
    reports=[]
    for case in data['cases']:
        assert case['presentation']==presentation(case['name'])
        report=verify_case(case['name'],case['modules']); reports.append(report)
        print(json.dumps(report),flush=True)
    result=dict(date=datetime.now().astimezone().isoformat(),engine='qpa-rust',
                engine_version=importlib.metadata.version('qpa-rust'),field='F5',
                cases=reports,seconds=time.monotonic()-start,status='PASS')
    if args.report:
        args.report.parent.mkdir(parents=True,exist_ok=True)
        args.report.write_text(json.dumps(result,indent=2)+'\n')
    print('PASS',len(reports),'presentations',sum(r['indecomposables'] for r in reports),'module entries',flush=True)

if __name__=='__main__': main()
