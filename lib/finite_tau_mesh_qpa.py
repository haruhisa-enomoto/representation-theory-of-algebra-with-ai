"""Minimal weak kernels from finite split tau quivers, via finite layered covers.

The field is supplied explicitly. For acyclic quivers, tau sequences construct
compatible arrow bases and the category is equivalent to its mesh presentation.
For arbitrary finite split tau categories, a cover with 3*l+1 layers suffices,
where radical^(l+1)=0. Only that acyclic cover is realized as a mesh category;
the original category need not be standard. All algebra/module work uses QPA.

Vertices are zero-based. An arrow (u,v) denotes a categorical map U_u -> U_v;
tau[v] is its intrinsic right translate, or None. Parallel arrows are repeated.
QPA right projectives over the opposite presentation represent C(-,U_v).
"""

from collections import Counter
from dataclasses import dataclass

import qpa

from lib.finite_ar_reconstruction import FiniteARGraph, _apply, _ladder_sum, _unit


@dataclass(frozen=True)
class SplitTauQuiver:
    arrows: tuple[tuple[int, int], ...]
    tau: tuple[int | None, ...]

    def __post_init__(self):
        n = len(self.tau)
        if not n:
            raise ValueError("at least one vertex is required")
        if any(not 0 <= u < n or not 0 <= v < n for u, v in self.arrows):
            raise ValueError("unknown arrow endpoint")
        translates = [t for t in self.tau if t is not None]
        if any(not 0 <= t < n for t in translates) or len(set(translates)) != len(translates):
            raise ValueError("tau must be a partial injection on vertices")
        for x, t in enumerate(self.tau):
            if t is None:
                continue
            incoming = Counter(u for u, v in self.arrows if v == x)
            outgoing = Counter(v for u, v in self.arrows if u == t)
            if not incoming or incoming != outgoing:
                raise ValueError("intrinsic translation has a zero or mismatched mesh")

    def max_radical_degree(self) -> int:
        """Compute l with radical^l != 0 and radical^(l+1)=0 (l=0 if semisimple).

        Input must be the quiver of a Hom-finite category with finitely many indecs.
        The tau-ladder theorem guarantees termination in that scope. Repeated nonzero
        states are rejected; no cutoff is silently interpreted as nilpotence.
        """
        graph = self.graph()
        maximum = 0
        for x in range(len(self.tau)):
            previous = (0,) * len(self.tau)
            current = _unit(len(self.tau), x)
            degree = 0
            seen = set()
            while any(current):
                state = (previous, current)
                if state in seen:
                    raise ValueError("nonterminating tau ladder")
                seen.add(state)
                maximum = max(maximum, degree)
                following = tuple(max(0, a - b) for a, b in zip(
                    _apply(graph.theta_right, current), _apply(graph.tau_right, previous)
                ))
                previous, current = current, following
                degree += 1
        return maximum

    def layered_cover(self) -> "SplitDirectedTauQuiver":
        n = len(self.tau)
        last = 3 * self.max_radical_degree()
        arrows = tuple((level * n + u, (level + 1) * n + v)
                       for level in range(last) for u, v in self.arrows)
        tau = tuple((level - 2) * n + t if level >= 2 and t is not None else None
                    for level in range(last + 1) for t in self.tau)
        return SplitDirectedTauQuiver(arrows, tau)

    def cover_model(self, field) -> "LayeredTauModel":
        cover = self.layered_cover()
        return LayeredTauModel(self, cover.realize(field))

    def topological_order(self) -> tuple[int, ...]:
        adjacency = [[] for _ in self.tau]
        indegrees = [0] * len(self.tau)
        for u, v in self.arrows:
            adjacency[u].append(v)
            indegrees[v] += 1
        order = [u for u, degree in enumerate(indegrees) if degree == 0]
        for u in order:
            for v in adjacency[u]:
                indegrees[v] -= 1
                if indegrees[v] == 0:
                    order.append(v)
        if len(order) != len(self.tau):
            raise ValueError("the quiver has an oriented cycle")
        return tuple(order)

    def graph(self) -> FiniteARGraph:
        n = len(self.tau)
        right = [[0] * n for _ in range(n)]
        translation = [[0] * n for _ in range(n)]
        for u, v in self.arrows:
            right[u][v] += 1
        for x, t in enumerate(self.tau):
            if t is not None:
                translation[t][x] = 1
        right, translation = tuple(map(tuple, right)), tuple(map(tuple, translation))
        return FiniteARGraph(right, tuple(zip(*right)), translation, tuple(zip(*translation)))

    def mesh_relations(self) -> tuple[tuple[tuple[int, int], ...], ...]:
        """Relations as sums of categorical length-two paths (arrow indices)."""
        relations = []
        for x, t in enumerate(self.tau):
            if t is None:
                continue
            terms = []
            for middle in range(len(self.tau)):
                first = [i for i, edge in enumerate(self.arrows) if edge == (t, middle)]
                second = [i for i, edge in enumerate(self.arrows) if edge == (middle, x)]
                terms.extend(zip(first, second))
            relations.append(tuple(terms))
        return tuple(relations)

    def realize(self, field):
        self.topological_order()
        n = len(self.tau)
        opposite = [(str(v), str(u), f"a{i}") for i, (u, v) in enumerate(self.arrows)]
        pa = qpa.PathAlgebra(field, qpa.Quiver(list(map(str, range(n))), opposite))
        relations = []
        for mesh in self.mesh_relations():
            terms = [pa.generator(f"a{j}") * pa.generator(f"a{i}") for i, j in mesh]
            relation = terms[0]
            for term in terms[1:]:
                relation = relation + term
            relations.append(relation)
        algebra = pa.quotient(relations)
        projectives = tuple(algebra.indecomposable_projectives())
        graph = self.graph()
        for x, projective in enumerate(projectives):
            expected = _ladder_sum(graph.theta_right, graph.tau_right, _unit(n, x))
            if tuple(projective.dimension_vector) != expected:
                raise RuntimeError("mesh presentation disagrees with tau-quiver Hom ladders")
        return TauProjectiveModel(self, algebra, projectives)


@dataclass(frozen=True)
class SplitDirectedTauQuiver(SplitTauQuiver):
    def __post_init__(self):
        super().__post_init__()
        self.topological_order()


@dataclass
class TauProjectiveModel:
    """Projectives of a specified realization; no standardness is inferred here."""

    quiver: SplitTauQuiver
    algebra: object
    projectives: tuple

    def approximation(self, kept: frozenset[int], target: int) -> tuple[tuple[int, ...], tuple[int, ...]]:
        """Return source and minimal weak-kernel multiplicities, including kept summands."""
        n = len(self.projectives)
        if not 0 <= target < n or any(not 0 <= i < n for i in kept):
            raise ValueError("unknown approximation vertex")
        zero = (0,) * n
        if target in kept:
            return _unit(n, target), zero
        kept = frozenset(i for i in kept if self.projectives[target].dimension_vector[i])
        if not kept:
            return zero, zero
        generator = qpa.MatrixModule.direct_sum([self.projectives[i] for i in sorted(kept)])
        morphism = generator.minimal_right_add_approximation(self.projectives[target])
        cover = morphism.kernel().projective_cover()
        return tuple(morphism.source.top().dimension_vector), tuple(cover.source.top().dimension_vector)


@dataclass
class LayeredTauModel:
    quiver: SplitTauQuiver
    model: TauProjectiveModel

    def approximation(self, kept: frozenset[int], target: int) -> tuple[tuple[int, ...], tuple[int, ...]]:
        n = len(self.quiver.tau)
        if not 0 <= target < n or any(not 0 <= i < n for i in kept):
            raise ValueError("unknown approximation vertex")
        layers = len(self.model.quiver.tau) // n
        lifted = frozenset(level * n + i for level in range(layers) for i in kept)
        source, kernel = self.model.approximation(lifted, (layers - 1) * n + target)
        return tuple(sum(source[level * n + i] for level in range(layers)) for i in range(n)), tuple(
            sum(kernel[level * n + i] for level in range(layers)) for i in range(n)
        )
