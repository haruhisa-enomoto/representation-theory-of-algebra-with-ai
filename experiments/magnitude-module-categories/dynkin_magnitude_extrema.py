"""Exact D4 covering enumeration and three explicit D5/E6 witnesses.

Module operations use source-faithful QPA over GF(5). The accompanying note
proves that positive/negative Euler pairings give the same hereditary Hom/Ext
data over every algebraically closed field. D4 enumerates all connected
compatible root-shift candidates, a covering set sufficient for the theorem;
it does not rely on claiming every candidate generates the derived category.
"""
from __future__ import annotations
import collections
import importlib.metadata
import itertools
import json
import platform
import sys
from pathlib import Path
import qpa
import sympy as sp

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "lib"))
from ar_knitting_qpa import knit_indecomposables, _irreducible_maps

def magnitude(matrix):
    return sum(sp.Matrix(matrix).inv())

def hereditary_base(n, edges, count):
    names = [str(i) for i in range(n)]
    arrows = [(str(i), str(j), f"a{k}") for k, (i, j) in enumerate(edges)]
    algebra = qpa.PathAlgebra(qpa.Field.prime(5), qpa.Quiver(names, arrows))
    run = knit_indecomposables(algebra, expected_count=count)
    assert run.complete and len(run.modules) == count
    modules = list(run.modules)
    dimensions = [m.dimension_vector for m in modules]
    assert len({tuple(d) for d in dimensions}) == count
    hom = [[len(x.hom_basis_to(y) or []) for y in modules] for x in modules]
    ext = [[x.ext1(y).dimension for y in modules] for x in modules]
    for i, x in enumerate(dimensions):
        for j, y in enumerate(dimensions):
            euler = sum(a*b for a, b in zip(x, y)) - sum(x[u]*y[v] for u, v in edges)
            assert hom[i][j] == max(euler, 0)
            assert ext[i][j] == max(-euler, 0)
        assert hom[i][i] == 1 and ext[i][i] == 0
    return dict(rank=n, edges=edges, root_count=count, dimensions=dimensions,
                hom=hom, ext1=ext, ar_exhausted=True)

def compatible_shifts(base, ids):
    hom, ext = base["hom"], base["ext1"]
    graph = {i: [] for i in ids}
    for i in ids:
        for j in ids:
            if i == j:
                continue
            for degree, matrix in ((0, hom), (1, ext)):
                if matrix[i][j]:
                    graph[i].append((j, degree))
                    graph[j].append((i, -degree))
    shifts = {ids[0]: 0}
    queue = [ids[0]]
    for i in queue:
        for j, delta in graph[i]:
            value = shifts[i] + delta
            if j in shifts:
                if shifts[j] != value:
                    return None
            else:
                shifts[j] = value
                queue.append(j)
    if len(shifts) != len(ids):
        return None  # Connected target algebras cannot have this graph.
    return [shifts[i] for i in ids]

def heart(base, ids, shifts):
    hom, ext = base["hom"], base["ext1"]
    objects = []
    for x in range(base["root_count"]):
        required = set()
        for i, shift in zip(ids, shifts):
            if hom[i][x]:
                required.add(shift)
            if ext[i][x]:
                required.add(shift+1)
        assert required, "A candidate unexpectedly has a right orthogonal root"
        if len(required) == 1:
            objects.append((x, required.pop()))
    def dh(x, t, y, u):
        return hom[x][y] if u == t else ext[x][y] if u == t+1 else 0
    matrix = [[dh(x,t,y,u) for y,u in objects] for x,t in objects]
    simples = [(x,t) for x,t in objects
        if sum(dh(i,s,x,t) for i,s in zip(ids,shifts)) == 1]
    assert len(simples) == base["rank"]
    degrees = [t-u+d for x,t in simples for y,u in simples
               for d, m in ((0,hom),(1,ext)) if m[x][y]]
    assert min(degrees) >= 0
    chi = magnitude(matrix)
    projective_hom = [[dh(i,s,j,t) for j,t in zip(ids,shifts)]
                      for i,s in zip(ids,shifts)]
    return dict(tilt=list(ids), shifts=shifts, objects=objects, simples=simples,
        hom=matrix, projective_hom=projective_hom, magnitude=str(chi),
        global_dimension=max(degrees), indecomposables=len(objects),
        arrows_from_formula=2*len(objects)-int(chi)-base["rank"])

def covering_enumeration(base):
    rows = []
    for ids in itertools.combinations(range(base["root_count"]), base["rank"]):
        shifts = compatible_shifts(base, ids)
        if shifts is not None:
            rows.append(heart(base, ids, shifts))
    return rows

def chosen_heart(base, terms):
    ids = [base["dimensions"].index(d) for d,s in terms]
    shifts = [s for d,s in terms]
    solved = compatible_shifts(base, ids)
    assert solved is not None
    assert [s-shifts[0] for s in shifts] == solved
    return heart(base, ids, shifts)

def direct_algebra(vertices, arrows, relations, expected):
    path = qpa.PathAlgebra(qpa.Field.prime(5), qpa.Quiver(vertices, arrows))
    rels = [path.generator(a)*path.generator(b) for a,b in relations]
    algebra = path.quotient(rels)
    run = knit_indecomposables(algebra, expected_count=expected)
    assert run.complete and len(run.modules) == expected
    hom = [[len(x.hom_basis_to(y) or []) for y in run.modules] for x in run.modules]
    simple_pd = [s.projective_dimension(6) for s in algebra.simple_modules()]
    assert all(d is not None for d in simple_pd)
    outgoing = [sum(len(f.range.decompose()) for f in
        _irreducible_maps(m, "irreducible_morphisms_starting_in")) for m in run.modules]
    chi = magnitude(hom)
    assert chi == 2*expected-sum(outgoing)-len(vertices)
    return dict(vertices=vertices, arrows=arrows, relations=relations,
        dimension=algebra.dimension(), indecomposables=expected,
        dimensions=[m.dimension_vector for m in run.modules], hom=hom,
        simple_projective_dimensions=simple_pd, global_dimension=max(simple_pd),
        magnitude=str(chi), ar_outgoing_counts=outgoing, ar_arrows=sum(outgoing),
        ar_exhausted=True)

def main():
    d4 = hereditary_base(4, [(0,1),(0,2),(0,3)], 12)
    expected_roots = {(1,)+tail for tail in itertools.product((0,1), repeat=3)}
    expected_roots.update({(0,1,0,0),(0,0,1,0),(0,0,0,1),(2,1,1,1)})
    assert {tuple(d) for d in d4["dimensions"]} == expected_roots
    rows = covering_enumeration(d4)
    distribution = collections.Counter((r["magnitude"],r["indecomposables"],
        r["global_dimension"]) for r in rows)
    assert distribution == {("5",12,1):24, ("4",8,2):18,
                            ("4",9,2):18, ("4",11,2):9}
    d5 = hereditary_base(5, [(0,1),(0,2),(0,3),(3,4)], 20)
    e6 = hereditary_base(6, [(0,1),(1,2),(0,3),(3,4),(0,5)], 36)
    eq5 = chosen_heart(d5, [
        ([1,1,1,1,1],0),([0,1,0,0,0],0),([0,0,1,0,0],0),
        ([0,0,0,0,1],0),([1,1,1,0,0],0)])
    high5 = chosen_heart(d5, [
        ([0,1,0,0,0],0),([0,0,1,0,0],1),([0,0,0,0,1],2),
        ([1,1,0,0,0],0),([0,0,0,1,0],1)])
    eq6 = chosen_heart(e6, [
        ([1,1,1,1,1,1],0),([0,0,1,0,0,0],0),([0,0,0,1,1,0],0),
        ([0,0,0,0,1,0],0),([0,0,0,0,0,1],0),([1,0,0,1,1,1],0)])
    vertices = ["a","b","c","p","x"]
    eq_arrows = [("a","p","ap"),("b","p","bp"),("c","p","cp"),("p","x","px")]
    direct5 = direct_algebra(vertices, eq_arrows, [("cp","px")], 19)
    direct_high = direct_algebra(vertices,
        [("a","p","ap"),("p","b","pb"),("p","c","pc"),("c","x","cx")],
        [("ap","pb"),("ap","pc"),("pc","cx")], 10)
    direct6 = direct_algebra(vertices+["d"], eq_arrows+[("d","a","da")],
        [("cp","px")], 35)
    for abstract, direct, expected in [
        (eq5,direct5,("7",2,19,26)), (high5,direct_high,("5",3,10,10)),
        (eq6,direct6,("11",2,35,53))]:
        got=(abstract["magnitude"],abstract["global_dimension"],
             abstract["indecomposables"],abstract["arrows_from_formula"])
        assert got == expected
        assert (direct["magnitude"],direct["global_dimension"],
                direct["indecomposables"],direct["ar_arrows"]) == expected
        assert int(direct["dimension"]) == sum(map(sum,abstract["projective_hom"]))
    output = dict(python=platform.python_version(), qpa=importlib.metadata.version("qpa-rust"),
        sympy=sp.__version__, executed_field="GF(5)", d4_base=d4, d4_candidates=rows,
        d5_base=d5,e6_base=e6,d5_equality_heart=eq5,d5_higher_heart=high5,
        e6_equality_heart=eq6,d5_equality_algebra=direct5,d5_higher_algebra=direct_high,
        e6_equality_algebra=direct6)
    dest=ROOT/"data/magnitude-module-categories/dynkin_magnitude_extrema.json"
    dest.parent.mkdir(parents=True,exist_ok=True)
    dest.write_text(json.dumps(output,indent=2)+"\n")
    print(json.dumps(dict(d4_candidates=len(rows),
        d4_distribution={str(k):v for k,v in distribution.items()},
        d5_equality=[7,2,19,26], d5_higher=[5,3,10,10],
        e6_equality=[11,2,35,53], output=str(dest))))

if __name__ == "__main__":
    main()
