"""Compute g-fans of elementary representation-finite algebras using QPA.

QPA performs AR knitting, DTr, Hom, tops, and syzygies. This layer assembles
the compatibility graph of support-tau-rigid pairs and its full-rank cliques.
It is not an enumerator for arbitrary tau-tilting-finite algebras.
"""

from dataclasses import dataclass
from itertools import combinations
from typing import Any

from lib.ar_knitting_qpa import knit_indecomposables
from lib.finite_cliques import graph_cliques
from lib.g_fan_geometry import normalize


@dataclass(frozen=True)
class FiniteTypeGFan:
    fan: tuple
    modules: tuple[Any, ...]
    tau_hom_dimensions: tuple[tuple[int, ...], ...]
    rigid_module_indices: tuple[int, ...]
    module_g_vectors: tuple[tuple[int, ...], ...]
    completeness_basis: str = "finite-ar-components and support-tau-tilting correspondence"


def finite_type_g_fan(algebra: Any, *, cap: int | None = None) -> FiniteTypeGFan:
    """Compute a complete fan only after the QPA AR enumeration exhausts.

    The algebra must be elementary, as with QPA's bound quiver algebras:
    top dimension vectors then equal projective-cover multiplicities.
    A cap hit raises and must never be read as a complete fan.
    """
    result = knit_indecomposables(algebra, cap=cap)
    if not result.exhausted:
        raise RuntimeError(f"Incomplete AR enumeration: cap {cap}, {result.module_count} modules")
    modules = result.modules
    n = len(algebra.simple_modules())
    tau = [m.d_tr() for m in modules]
    hom = tuple(tuple(len(m.hom_basis_to(t) or []) for t in tau) for m in modules)
    rigid = tuple(i for i in range(len(modules)) if hom[i][i] == 0)
    vectors = tuple(
        tuple(a - b for a, b in zip(m.top().dimension_vector, m.first_syzygy().top().dimension_vector))
        for m in modules
    )
    rays = [vectors[i] for i in rigid]
    r = len(rays)
    rays.extend(tuple(-int(i == j) for j in range(n)) for i in range(n))

    def compatible(i: int, j: int) -> bool:
        if i >= r:
            return True
        if j >= r:
            return modules[rigid[i]].dimension_vector[j - r] == 0
        return hom[rigid[i]][rigid[j]] == hom[rigid[j]][rigid[i]] == 0

    edges = {(i, j) for i, j in combinations(range(len(rays)), 2) if compatible(i, j)}
    cones = list(graph_cliques(range(len(rays)), edges, n, n))
    if set().union(*(set(c) for c in cones)) != set(range(len(rays))):
        raise RuntimeError("A rigid vertex has no full-rank completion")
    fan = normalize(rays, [[rays[i] for i in cone] for cone in cones])
    return FiniteTypeGFan(fan, modules, hom, rigid, vectors)
