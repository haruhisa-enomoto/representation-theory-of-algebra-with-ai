"""Exact convex fan completion from all coordinate-hyperplane subfans.

This is lattice geometry, not an algebraic realization test. The caller
supplies a proved finite ray universe. Rational orthant volumes and exact
pairwise cone separation certify coverage and the fan property. Convex
support inequalities, positive mutation relations, and flagness are enforced.
No default cap is imposed on the finite search.
"""

from collections import defaultdict, deque
from dataclasses import dataclass
from functools import lru_cache
from itertools import combinations, combinations_with_replacement, product
from math import gcd, lcm, prod

from sympy import Matrix
import numpy as np
import z3

from lib.g_fan_geometry import coordinate_subfan, facet_normals, normalize
from lib.finite_cliques import graph_cliques


def _dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def _lift(v, j):
    return v[:j] + (0,) + v[j:]


@lru_cache(maxsize=None)
def _ternary_normals(n):
    return tuple(a for a in product((-1,0,1),repeat=n) if any(a))


@lru_cache(maxsize=None)
def _corner_normal_masks(corner,j):
    n=len(corner[0][0])+1
    normals=_ternary_normals(n)
    boundary=[_lift(v,j) for v in corner[0]]
    allowed=sum(1<<i for i,a in enumerate(normals) if all(_dot(a,v)<=1 for v in boundary))
    required=[]
    for normal in facet_normals(corner):
        mask=sum(1<<i for i,a in enumerate(normals) if a[:j]+a[j+1:]==normal)
        required.append((normal,mask))
    return allowed,tuple(required)


def corner_normal_obstruction(corners):
    """Return an impossible corner-facet lift, or None if every facet lifts.

    A facet of a coordinate section must extend to a facet of any containing
    reflexive g-polytope; its new normal coordinate must be -1, 0, or 1.
    Passing this test is only necessary.
    """
    masks=[_corner_normal_masks(c,j) for j,c in enumerate(corners)]
    allowed=(1<<len(_ternary_normals(len(corners))))-1
    for mask,_ in masks:
        allowed &= mask
    for j,(_,required) in enumerate(masks):
        for normal,mask in required:
            if not allowed&mask:
                return {"omitted_coordinate":j,"corner_facet_normal":normal}
    return None


def _separation_masks(rays):
    """Exact normals sufficient to separate any pair of full-rank ray cones.

    A pointed cone of weak separators has extreme rays perpendicular to
    n-1 independent input rays. Their positive sums give a strict separator
    precisely when every exclusive ray is strict for at least one normal.
    The bit masks store these signs for all such normals, including both signs.
    """
    n=len(rays[0])
    normals=set()
    for face in combinations(rays,n-1):
        matrix=Matrix(face)
        a=tuple((-1)**j*int(matrix[:,[k for k in range(n) if k!=j]].det()) for j in range(n))
        divisor=gcd(*a)
        if divisor:
            a=tuple(x//divisor for x in a)
            normals.add(a)
            normals.add(tuple(-x for x in a))
    normals=sorted(normals)
    positive=[sum(1<<i for i,a in enumerate(normals) if _dot(a,v)>0) for v in rays]
    negative=[sum(1<<i for i,a in enumerate(normals) if _dot(a,v)<0) for v in rays]
    return positive,negative,(1<<len(normals))-1


def _cone_weak_masks(cone,positive,negative,all_normals):
    weak_positive=weak_negative=all_normals
    for i in cone:
        weak_positive &= ~negative[i]
        weak_negative &= ~positive[i]
    return weak_positive,weak_negative


@lru_cache(maxsize=None)
def _corner_ray_mask(corner,j,universe):
    if not universe:
        return 0
    vectors=np.array(universe,dtype=np.int64)
    normals=np.array(facet_normals(corner),dtype=np.int64)
    # The campaign's bounded integer coordinates make these products exact
    # in int64; reject inputs outside that explicit arithmetic boundary.
    largest=int(abs(vectors).max())*int(abs(normals).max())*vectors.shape[1]
    if largest>=2**62:
        raise ValueError("Coordinates exceed exact int64 filter range")
    mask=(np.delete(vectors,j,axis=1)@normals.T <= (1+abs(vectors[:,j]))[:,None]).all(axis=1)
    return int.from_bytes(np.packbits(mask,bitorder="little").tobytes(),"little")


def corner_ray_candidates(corners, universe):
    """Apply every corner section inequality to possible full-support rays."""
    n = len(corners)
    boundary = set()
    for j, (rays, cones) in enumerate(corners):
        boundary.update(_lift(v, j) for v in rays)
    universe=tuple(tuple(v) for v in universe if all(v))
    if any(len(v)!=n for v in universe):
        raise ValueError("Ray universe dimension mismatch")
    mask=(1<<len(universe))-1
    for j,corner in enumerate(corners):
        mask &= _corner_ray_mask(corner,j,universe)
    interior=[v for i,v in enumerate(universe) if mask>>i&1]
    return tuple(sorted(boundary | set(interior)))


def _candidate_cones_by_mutation(rays, normals, allowed_faces, sign_coherent_normals=False):
    """All admissible cones reachable from the positive projective cone.

    The dual graph of a complete fan is connected. Every target wall move
    replaces x by -x plus at most two common rays, counted with multiplicity.
    Thus graph closure loses no cone that can occur in a target completion.
    """
    n = len(rays[0])
    index = {v: i for i, v in enumerate(rays)}
    seed = tuple(sorted(index[tuple(int(i == j) for j in range(n))] for i in range(n)))
    normals = set(normals)
    seen, cones, queue = set(), {}, deque()

    def admit(c, inverse):
        if c in seen:
            return
        seen.add(c)
        signs = []
        for j in range(n):
            values = {1 if rays[i][j] > 0 else -1 for i in c if rays[i][j]}
            if len(values) != 1:
                return
            signs.append(values.pop())
        if any(frozenset(rays[i] for i in c if rays[i][j] == 0) not in allowed_faces[j] for j in range(n)):
            return
        if sign_coherent_normals and any(not (all(x>=0 for x in row) or all(x<=0 for x in row)) for row in inverse):
            return
        normal = tuple(sum(row[j] for row in inverse) for j in range(n))
        if normal not in normals:
            return
        volume = z3.Q(1, prod(sum(abs(x) for x in rays[i]) for i in c))
        cones[c] = tuple(signs), normal, inverse, volume
        queue.append(c)

    # The seed columns are standard basis vectors in a possibly permuted order.
    admit(seed, tuple(rays[i] for i in seed))
    while queue:
        c = queue.popleft()
        inverse = cones[c][2]
        for x in c:
            wall = [i for i in c if i != x]
            sums = [(0,)*n] + [rays[i] for i in wall]
            sums += [tuple(a+b for a, b in zip(rays[i], rays[j])) for i, j in combinations_with_replacement(wall, 2)]
            for total in sums:
                y = index.get(tuple(a-b for a, b in zip(total, rays[x])))
                if y is not None:
                    candidate = tuple(sorted((*wall, y)))
                    if candidate in seen:
                        continue
                    # Replacing x by -x + sum(a_k v_k) is an involutory
                    # integer column operation. Apply the same operation
                    # on inverse rows, then reorder for the sorted columns.
                    old_row = inverse[c.index(x)]
                    rows = {y: tuple(-a for a in old_row)}
                    for k in wall:
                        coefficient = _dot(inverse[c.index(k)], total)
                        rows[k] = tuple(a + coefficient*b for a, b in zip(inverse[c.index(k)], old_row))
                    admit(candidate, tuple(rows[k] for k in candidate))
    return cones


@dataclass
class CompletionProblem:
    rays: tuple
    cones: tuple
    solver: object
    variables: tuple
    cone_volumes: tuple
    orthants: tuple
    flag_cuts: int = 0
    intersection_cuts: int = 0
    emitted: int = 0
    exhausted: bool = False

    def fans(self):
        """Yield all labelled completions; exhaustion is set only on UNSAT."""
        n = len(self.rays[0])
        sets = [frozenset(c) for c in self.cones]
        while True:
            answer = self.solver.check()
            if answer == z3.unsat:
                self.exhausted = True
                return
            if answer != z3.sat:
                raise RuntimeError(f"Completion solver returned {answer}: {self.solver.reason_unknown()}")
            model = self.solver.model()
            selected = [i for i, v in enumerate(self.variables) if z3.is_true(model.eval(v, model_completion=True))]
            by_orthant = defaultdict(list)
            for i in selected:
                by_orthant[self.orthants[i]].append(i)
            separator = z3.SolverFor("QF_LRA")
            a = [z3.Real(f"separator_{j}") for j in range(n)]
            values = [z3.Sum([a[j]*v[j] for j in range(n)]) for v in self.rays]
            cuts = []
            for members in by_orthant.values():
                for i, j in combinations(members, 2):
                    c, d = sets[i], sets[j]
                    if len(c & d) == n-1:
                        continue  # opposite unimodular wall neighbours already checked
                    separator.push()
                    for k in c | d:
                        separator.add(values[k] == 0 if k in c & d else values[k] >= 1 if k in c else values[k] <= -1)
                    answer = separator.check()
                    separator.pop()
                    if answer == z3.unsat:
                        cuts.append(z3.Or(z3.Not(self.variables[i]), z3.Not(self.variables[j])))
                    elif answer != z3.sat:
                        raise RuntimeError(f"Cone separator returned {answer}")
            if cuts:
                self.solver.add(*cuts)
                self.intersection_cuts += len(cuts)
                continue
            active = set().union(*(sets[i] for i in selected))
            edges = {e for i in selected for e in combinations(self.cones[i], 2)}
            cuts = []
            for clique in graph_cliques(active, edges, 3, n+1):
                if any(set(clique) <= sets[i] for i in selected):
                    continue
                edge_present = [z3.Or([self.variables[i] for i, c in enumerate(sets) if set(e) <= c])
                                for e in combinations(clique, 2)]
                face_present = z3.Or([self.variables[i] for i, c in enumerate(sets) if set(clique) <= c])
                cuts.append(z3.Implies(z3.And(edge_present), face_present))
            if cuts:
                self.solver.add(*cuts)
                self.flag_cuts += len(cuts)
                continue
            self.solver.add(z3.Not(z3.And([self.variables[i] for i in selected])))
            self.emitted += 1
            yield normalize([self.rays[i] for i in active],
                            [[self.rays[j] for j in self.cones[i]] for i in selected])


def build_completion_problem(corners, universe, *, progress=None, sign_coherent_normals=False):
    """Build an exhaustive rank-three/four geometric completion problem.

    ``corners[j]`` is the complete convex g-fan in coordinates other than j,
    in increasing order. Its input fan property and convexity are premises;
    overlap agreement is checked. ``universe`` must contain every possible
    full-support primitive ray. Non-full-support rays are fixed by corners.
    The optional wall-normal condition is necessary for g-fans and narrows
    the geometric class being enumerated; it is not enabled implicitly.
    """
    n = len(corners)
    if n not in (3, 4):
        raise ValueError("Only ranks three and four are supported")
    for i, j in combinations(range(n), 2):
        coordinates_i = [k for k in range(n) if k != i]
        coordinates_j = [k for k in range(n) if k != j]
        left = coordinate_subfan(corners[i], [k for k, v in enumerate(coordinates_i) if v != j])
        right = coordinate_subfan(corners[j], [k for k, v in enumerate(coordinates_j) if v != i])
        if left != right:
            raise ValueError("Coordinate corner fans disagree on an overlap")
    rays = corner_ray_candidates(corners, universe)
    boundary = [v for v in rays if not all(v)]
    allowed_faces = []
    for j, (crays, ccones) in enumerate(corners):
        allowed_faces.append({frozenset(_lift(crays[i], j) for i in face)
                              for c in ccones for size in range(n)
                              for face in combinations(c, size)})
    normals = [a for a in product((-1,0,1), repeat=n) if any(a)
               and all(_dot(a, v) <= 1 for v in boundary)]
    cones = _candidate_cones_by_mutation(rays, normals, allowed_faces, sign_coherent_normals)
    ordered = tuple(sorted(cones))
    if progress:
        progress({"phase":"candidate_cones", "rays":len(rays), "cones":len(ordered)})
    solver = z3.Solver()
    variables = tuple(z3.Bool(f"cone_{i}") for i in range(len(ordered)))
    ray_variables = [z3.Or([variables[i] for i,c in enumerate(ordered) if j in c]) for j in range(len(rays))]
    by_orthant, by_wall = defaultdict(list), defaultdict(list)
    for i,c in enumerate(ordered):
        sign, normal, _, volume = cones[c]
        by_orthant[sign].append(i)
        for wall in combinations(c,n-1):
            by_wall[wall].append(i)
        for j,v in enumerate(rays):
            if _dot(normal,v)>1:
                solver.add(z3.Implies(variables[i],z3.Not(ray_variables[j])))
    for sign in product((-1,1),repeat=n):
        members=by_orthant[sign]
        denominators=[cones[ordered[i]][3].denominator_as_long() for i in members]
        denominator=lcm(*denominators)
        weights=[denominator//d for d in denominators]
        if members and denominator < 2**31:
            solver.add(z3.PbEq(list(zip((variables[i] for i in members),weights)),denominator))
        else:
            terms=[z3.If(variables[i],cones[ordered[i]][3],z3.Q(0,1)) for i in members]
            solver.add(z3.Sum(terms)==1)
    # A common codimension-one face imposes the g-convex mutation relation.
    for wall, adjacent in by_wall.items():
        reference=ordered[adjacent[0]]
        x=next(k for k in reference if k not in wall)
        sides={-1:[],1:[]}
        for i in adjacent:
            y=next(k for k in ordered[i] if k not in wall)
            sign=_dot(cones[reference][2][reference.index(x)],rays[y])
            if sign not in (-1,1):
                raise AssertionError("Non-unimodular adjacent wall candidate")
            sides[sign].append(variables[i])
        for side in sides.values():
            if side:
                solver.add(z3.PbLe([(v,1) for v in side],1))
        solver.add(z3.Or(sides[-1])==z3.Or(sides[1]))
        if any(all(rays[k][j]==0 for k in wall) for j in range(n)):
            solver.add(z3.Or(sides[1]))
        for i,j in combinations(adjacent,2):
            c,d=ordered[i],ordered[j]
            x=next(k for k in c if k not in wall)
            y=next(k for k in d if k not in wall)
            total=tuple(a+b for a,b in zip(rays[x],rays[y]))
            coeff=tuple(_dot(row,total) for row in cones[c][2])
            if coeff[c.index(x)] != 0 or any(a<0 for a in coeff) or sum(coeff)>2:
                solver.add(z3.Or(z3.Not(variables[i]),z3.Not(variables[j])))
    # Across different orthants, compatible corners ensure the intersection
    # property. Within an orthant add exact separation cuts only when a
    # candidate model actually selects the pair; fans() checks every model.
    if progress:
        progress({"phase":"constraints_complete", "intersection_checks":"lazy rational separation"})
    return CompletionProblem(rays,ordered,solver,variables,
                             tuple(cones[c][3] for c in ordered),
                             tuple(cones[c][0] for c in ordered))
