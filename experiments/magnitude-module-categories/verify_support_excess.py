"""Exact finite-scope tests of vertex-support Moebius coefficients of magnitude.

The algebra/module engine is QPA. SymPy performs exact rational matrix algebra.
Tree scope: every monomial quotient of every orientation of D4,D5,D6,E6.
Poset scope: every unlabeled poset of size <=7 with positive definite
symmetrized Euler form. This is an explicit filter, not a claim to cover all
representation-finite incidence algebras. Knitting is uncapped in the durable
run; the discovery run exhausted every selected case.
Trivial-extension scope: all eight D4 orientations, two D5, and two E6.
"""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime
from importlib.metadata import version
from itertools import combinations
import json
from pathlib import Path
import platform
import shlex
import sys
import time

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
import qpa
import sympy as sp
from lib.ar_knitting_qpa import isomorphism_class_index, knit_indecomposables
from lib.incidence_posets import unlabeled_posets

TREES = {
    'D4': (4, ((0,1),(0,2),(0,3))),
    'D5': (5, ((0,2),(1,2),(2,3),(3,4))),
    'D6': (6, ((0,2),(1,2),(2,3),(3,4),(4,5))),
    'E6': (6, ((0,1),(1,2),(2,3),(3,4),(2,5))),
}


def mobius(values, n):
    answer = values.copy()
    for i in range(n):
        for subset in range(1 << n):
            if subset >> i & 1:
                answer[subset] -= answer[subset ^ (1 << i)]
    return answer


def integral(value):
    value = sp.Rational(value)
    if value.q != 1:
        raise AssertionError(f'nonintegral magnitude {value}')
    return int(value)


def incoming(module):
    try:
        return module.irreducible_morphisms_ending_in()
    except qpa.InvalidInputError as error:
        if 'decompose a zero map source' not in str(error):
            raise
        return []


def acyclic(vertex_count, arrows):
    degrees = [0] * vertex_count
    outgoing = [[] for _ in degrees]
    for u,v in arrows:
        degrees[v] += 1
        outgoing[u].append(v)
    queue = [i for i,d in enumerate(degrees) if not d]
    for u in queue:
        for v in outgoing[u]:
            degrees[v] -= 1
            if not degrees[v]:
                queue.append(v)
    return len(queue) == vertex_count


def full_profile(algebra, n):
    knitting = knit_indecomposables(algebra)
    assert knitting.exhausted
    modules = list(knitting.modules)
    dimensions = [list(m.dimension_vector) for m in modules]
    N = len(modules)
    H = sp.Matrix([[len(x.hom_basis_to(y) or []) for y in modules] for x in modules])
    Phi = sp.eye(N)
    ar_arrows = []
    tau = []
    for j, module in enumerate(modules):
        for mapping in incoming(module):
            i = isomorphism_class_index(modules, mapping.source)
            assert i is not None
            Phi[i,j] -= 1
            ar_arrows.append([i,j])
        if not module.is_projective:
            i = isomorphism_class_index(modules, module.almost_split_sequence()[0].source)
            assert i is not None
            Phi[i,j] += 1
            tau.append([j,i])
    # Full matrix certificate for the split AR formula, not only its total sum.
    assert H * Phi == sp.eye(N)
    f = []
    for subset in range(1 << n):
        indices = [j for j,v in enumerate(dimensions)
                   if all(not d or subset >> i & 1 for i,d in enumerate(v))]
        f.append(integral(sum(H.extract(indices,indices).inv())) - subset.bit_count()
                 if indices else 0)
    assert f[-1] == 2 * (N-n) - len(ar_arrows)
    mu = mobius(f,n)
    return {'rank': n, 'N': N, 'arrows': ar_arrows, 'tau': tau,
            'dimension_vectors': dimensions,
            'hom_matrix': [list(map(int,H.row(i))) for i in range(N)],
            'knitting_exhausted': True, 'hom_times_mesh_is_identity': True,
            'ar_quiver_acyclic': acyclic(N,ar_arrows),
            'surplus_by_support': f, 'mobius': mu,
            'nonthin_indecomposables': sum(max(v)>1 for v in dimensions)}


def path_algebra(n, arrows):
    return qpa.PathAlgebra(qpa.Field.prime(5), qpa.Quiver(
        [str(i) for i in range(n)],
        [(str(u),str(v),f'a{i}') for i,(u,v) in enumerate(arrows)]))


def monomial_algebra(n, arrows, relations):
    parent = path_algebra(n,arrows)
    generators = []
    for relation in relations:
        z = parent.generator(f'a{relation[0]}')
        for i in relation[1:]:
            z = z * parent.generator(f'a{i}')
        generators.append(z)
    return parent.quotient(generators) if generators else parent


def directed_paths(n, arrows):
    outgoing = [[] for _ in range(n)]
    for i,(u,v) in enumerate(arrows):
        outgoing[u].append((i,v))
    answer = []
    def walk(v, labels):
        for i,u in outgoing[v]:
            extended = labels + (i,)
            if len(extended) >= 2:
                answer.append(extended)
            walk(u,extended)
    for v in range(n):
        walk(v,())
    return answer


def path_antichains(paths):
    def divides(short,long):
        return any(long[i:i+len(short)] == short for i in range(len(long)-len(short)+1))
    for mask in range(1 << len(paths)):
        relations = tuple(p for i,p in enumerate(paths) if mask >> i & 1)
        if not any(divides(p,q) or divides(q,p) for p,q in combinations(relations,2)):
            yield relations


def incidence_algebra(up):
    n = len(up)
    leq = lambda i,j: bool(up[i] >> j & 1)
    arrows = [(i,j) for i in range(n) for j in range(n)
              if i != j and leq(i,j) and not any(
                  t not in (i,j) and leq(i,t) and leq(t,j) for t in range(n))]
    parent = path_algebra(n,arrows)
    paths = {}
    def walk(start,v,z):
        for i,(u,w) in enumerate(arrows):
            if u == v:
                extended = z * parent.generator(f'a{i}')
                paths.setdefault((start,w),[]).append(extended)
                walk(start,w,extended)
    for v in range(n):
        walk(v,v,parent.generator(str(v)))
    relations = [z - entries[0] for entries in paths.values() for z in entries[1:]]
    return parent.quotient(relations) if relations else parent


def hereditary_weight(n, arrows, subset):
    vertices = {i for i in range(n) if subset >> i & 1}
    if not vertices:
        return 0
    edges = [(u,v) for u,v in arrows if u in vertices and v in vertices]
    reached = {next(iter(vertices))}
    for _ in vertices:
        reached |= {v for u,v in edges if u in reached} | {u for u,v in edges if v in reached}
    if reached != vertices:
        return 0
    degrees = {v: sum(v in edge for edge in edges) for v in vertices}
    branches = [v for v,d in degrees.items() if d==3]
    if not branches:
        return 0
    assert len(branches)==1
    center = branches[0]
    lengths = []
    for edge in edges:
        if center not in edge:
            continue
        prev,v = center, next(x for x in edge if x!=center)
        length = 1
        while degrees[v]==2:
            nxt = next(y if x==v else x for x,y in edges if v in (x,y) and prev not in (x,y))
            prev,v = v,nxt
            length += 1
        lengths.append(length)
    lengths.sort()
    return 1 if lengths[:2]==[1,1] else {6:2,7:4,8:10}[len(vertices)]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--stratum', choices=['base','nonstandard'], default='base')
    parser.add_argument('--output', type=Path,
                        default=ROOT/'data/magnitude-module-categories/support-excess.json')
    args = parser.parse_args()
    start = time.time()
    rows = []
    statistics = Counter()
    rejected_posets = Counter()
    complete = False
    def append(row, algebra, n):
        row.update(full_profile(algebra,n))
        if row['family'] in TREES or row['family'].startswith('poset'):
            assert row['ar_quiver_acyclic']
        assert min(row['mobius']) >= 0, ('negative coefficient',row)
        for subset in range(1 << n):
            assert sum(row['mobius'][t] for t in range(1 << n) if t & subset == t) == row['surplus_by_support'][subset]
        rows.append(row)
        statistics[row['family']] += 1
    def save():
        args.output.parent.mkdir(parents=True,exist_ok=True)
        result = {'date': datetime.now().astimezone().isoformat(timespec='seconds'),
                  'agent': 'Codex (GPT-6)', 'engine': 'QPA Rust Python binding',
                  'qpa_version': version('qpa-rust'), 'python': platform.python_version(),
                  'sympy': sp.__version__, 'field': 'GF(5)' if args.stratum=='base' else 'GF(2)',
                  'conventions': 'right modules, row actions, paths in traversal order; support masks use bit i for vertex i',
                  'command': 'uv run python '+shlex.join([str(Path(__file__).relative_to(ROOT)), *sys.argv[1:]]),
                  'complete': complete, 'scope': __doc__ if args.stratum=='base' else 'Nonstandard D_(3m) family and undeformed presentation controls, m=2,3,4; GF(2)', 'counts': dict(statistics),
                  'non_PD_posets_excluded': dict(rejected_posets), 'rows': rows}
        temporary = args.output.with_suffix('.tmp')
        temporary.write_text(json.dumps(result,indent=2)+'\n')
        temporary.replace(args.output)
    if args.stratum == 'nonstandard':
        for m in (2,3,4):
            for deformed in (False,True):
                arrows = [(i,(i+1)%m) for i in range(m)] + [(0,0)]
                parent = qpa.PathAlgebra(qpa.Field.prime(2),qpa.Quiver(
                    [str(i) for i in range(m)],
                    [(str(u),str(v),f'a{i}') for i,(u,v) in enumerate(arrows)]))
                aa = [parent.generator(f'a{i}') for i in range(m)]
                beta = parent.generator(f'a{m}')
                cycle = aa[0]
                for a in aa[1:]:
                    cycle = cycle*a
                relations = [cycle-beta*beta]
                for start_vertex in range(m):
                    path = aa[start_vertex]
                    for step in range(1,m+1):
                        path = path*aa[(start_vertex+step)%m]
                    relations.append(path)
                tail = aa[-1]*aa[0]
                relations.append(aa[-1]*beta*aa[0]-tail if deformed else tail)
                row = {'family': 'nonstandard' if deformed else 'undeformed-control',
                       'm': m, 'deformed': deformed,
                       'presentation_source': ('Opposite of Dugas arXiv:0808.1311v2, Section 6; Claim 94'
                                               if deformed else 'Undeformed presentation control; not a claimed standard partner')}
                append(row,parent.quotient(relations),m)
                assert row['surplus_by_support'][-1]==2*(m-1)
                save()
                print(row['family'],m,'mu',row['mobius'],flush=True)
        complete = True
        save()
        print('complete',dict(statistics),'output',str(args.output),flush=True)
        return
    for name,(n,edges) in TREES.items():
        for orientation in range(1 << len(edges)):
            arrows = tuple((v,u) if orientation >> i & 1 else (u,v) for i,(u,v) in enumerate(edges))
            for relations in path_antichains(directed_paths(n,arrows)):
                row = {'family': name, 'orientation': orientation,
                       'quiver_arrows': arrows, 'relations': relations}
                append(row,monomial_algebra(n,arrows,relations),n)
                expected = []
                for subset in range(1 << n):
                    surviving_relation = any(all(all(subset >> v & 1 for v in arrows[i]) for i in rel) for rel in relations)
                    expected.append(0 if surviving_relation else hereditary_weight(n,arrows,subset))
                assert row['mobius']==expected, ('tree coefficient formula',row,expected)
        save()
        print(name,statistics[name],f'{time.time()-start:.1f}s',flush=True)
    for n in range(1,8):
        family = f'poset{n}'
        for index,up in enumerate(unlabeled_posets(n)):
            Z = sp.Matrix([[int(i==j or up[i] >> j & 1) for j in range(n)] for i in range(n)])
            E = Z.inv(); form = E+E.T
            if not all(form[:i,:i].det()>0 for i in range(1,n+1)):
                rejected_posets[n] += 1
                continue
            append({'family': family, 'poset_index': index, 'up_masks': up},incidence_algebra(up),n)
        save()
        print(family,statistics[family],f'{time.time()-start:.1f}s',flush=True)
    for name,orientations in [('D4',range(8)),('D5',[0,5]),('E6',[0,10])]:
        n,edges = TREES[name]
        for orientation in orientations:
            arrows = tuple((v,u) if orientation >> i & 1 else (u,v) for i,(u,v) in enumerate(edges))
            trivial = qpa.QuiverAlgebra.from_path_algebra(path_algebra(n,arrows)).trivial_extension()
            assert trivial is not None
            append({'family': f'T({name})', 'orientation': orientation, 'quiver_before_extension': arrows},
                   trivial.path_algebra or trivial.quotient_algebra,n)
        save()
        print(f'T({name})',statistics[f'T({name})'],f'{time.time()-start:.1f}s',flush=True)
    complete = True
    save()
    print('complete',dict(statistics),'output',str(args.output),flush=True)
    directed = [row for row in rows if not row['family'].startswith('T(')]
    print('excess-one/nonthin distribution', dict(Counter(row['nonthin_indecomposables'] for row in directed if row['surplus_by_support'][-1]==1)),flush=True)
    print('quadratic thick bound failures',sum(row['nonthin_indecomposables'] > row['surplus_by_support'][-1]*(row['surplus_by_support'][-1]+1)//2 for row in directed),flush=True)

if __name__ == '__main__':
    main()
