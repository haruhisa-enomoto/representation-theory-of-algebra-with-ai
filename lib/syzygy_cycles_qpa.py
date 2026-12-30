"""Reusable QPA search for cycles of indecomposable syzygy summands."""

from __future__ import annotations

from collections import Counter, deque
from dataclasses import dataclass
from typing import Any, Collection, Iterable, Literal, Sequence


CycleStatus = Literal["cycle_certified", "search_bound", "acyclic_exhausted"]
SIMPLE_SYZYGY_SCREEN_ORDERING = (
    "depth-interleaved, smaller current total dimension first"
)
PREVIOUS_SIMPLE_SYZYGY_SCREEN_ORDERING = "one simple at a time, index order"
ADAPTIVE_SIMPLE_SYZYGY_SCREEN_ORDERING = (
    "depth-interleaved, only the smaller frontier at maximum depth"
)
SimpleSyzygyScreenOrder = Literal[
    "dimension_adaptive_last_depth",
    "dimension_interleaved",
    "simple_sequential",
]


def _module_algebra(algebra: Any) -> Any:
    """Unwrap QPA's ``QuiverAlgebra`` facade when one is supplied."""

    if callable(getattr(algebra, "simple_modules", None)):
        return algebra
    for attribute in ("quotient_algebra", "path_algebra"):
        candidate = getattr(algebra, attribute, None)
        if candidate is not None and callable(
            getattr(candidate, "simple_modules", None)
        ):
            return candidate
    raise TypeError(
        "algebra must expose QPA simple_modules or wrap a path/quotient algebra"
    )


def find_directed_cycle(
    adjacency: Sequence[Collection[int]],
) -> tuple[int, ...] | None:
    """Return a directed cycle with its initial vertex repeated."""

    state = [0] * len(adjacency)
    stack: list[int] = []
    positions: dict[int, int] = {}

    def visit(vertex: int) -> tuple[int, ...] | None:
        state[vertex] = 1
        positions[vertex] = len(stack)
        stack.append(vertex)
        for target in sorted(adjacency[vertex]):
            if target < 0 or target >= len(adjacency):
                raise ValueError("adjacency contains an out-of-range target")
            if state[target] == 0:
                answer = visit(target)
                if answer is not None:
                    return answer
            elif state[target] == 1:
                return tuple(stack[positions[target] :] + [target])
        stack.pop()
        positions.pop(vertex)
        state[vertex] = 2
        return None

    for vertex in range(len(adjacency)):
        if state[vertex] == 0:
            answer = visit(vertex)
            if answer is not None:
                return answer
    return None


def _access_path(parents: Sequence[int | None], vertex: int) -> tuple[int, ...]:
    answer = []
    while True:
        answer.append(vertex)
        parent = parents[vertex]
        if parent is None:
            return tuple(reversed(answer))
        vertex = parent


def _scalar_representative(value: Any) -> int | str:
    representative = value.representative
    return representative if isinstance(representative, int) else str(representative)


def _module_arrow_matrices(
    module: Any,
) -> tuple[tuple[tuple[int | str, ...], ...], ...]:
    return tuple(
        tuple(
            tuple(_scalar_representative(value) for value in row)
            for row in arrow_matrix
        )
        for arrow_matrix in module.arrow_matrices
    )


def bounded_simple_syzygy_screen(
    algebra: Any,
    *,
    max_depth: int,
    source_dimension_cap: int,
    target_dimension_cap: int,
    ordering: SimpleSyzygyScreenOrder = "dimension_interleaved",
    root_simple_indices: Collection[int] | None = None,
) -> dict[str, object]:
    """Screen simple resolutions for termination or a repeated summand.

    A reported recurrence is a direct-summand certificate of infinite
    projective dimension.  ``root_simple_indices`` can restrict a residual
    replay to selected root simples.  A ``bounded`` result records only that
    the stated depth or dimension cap was reached and has no finiteness
    implication.
    """

    if min(max_depth, source_dimension_cap, target_dimension_cap) < 0:
        raise ValueError("resolution-screen bounds must be nonnegative")
    if ordering not in {
        "dimension_adaptive_last_depth",
        "dimension_interleaved",
        "simple_sequential",
    }:
        raise ValueError("unknown simple-syzygy screen ordering")
    algebra = _module_algebra(algebra)
    simples = tuple(algebra.simple_modules())
    if root_simple_indices is None:
        selected_indices = tuple(range(len(simples)))
    else:
        try:
            selected_indices = tuple(root_simple_indices)
        except TypeError as error:
            raise ValueError(
                "root_simple_indices must select root simples"
            ) from error
        if (
            not selected_indices
            or len(set(selected_indices)) != len(selected_indices)
            or tuple(sorted(selected_indices)) != selected_indices
            or any(
                not isinstance(index, int)
                or isinstance(index, bool)
                or index < 0
                or index >= len(simples)
                for index in selected_indices
            )
        ):
            raise ValueError(
                "root_simple_indices must be distinct sorted valid indices"
            )
    chains = [[simple] for simple in simples]
    trace_rows: list[list[dict[str, object]]] = [[] for _simple in simples]
    trace_statuses = ["depth_bound" for _simple in simples]
    active = set(selected_indices)
    next_depths = [1 for _simple in simples]
    recurrence = None
    while active:
        if ordering in {
            "dimension_adaptive_last_depth",
            "dimension_interleaved",
        }:
            depth = min(next_depths[index] for index in active)
            if depth > max_depth:
                break
            eligible = [index for index in active if next_depths[index] == depth]
            simple_index = min(
                eligible,
                key=lambda index: (
                    sum(int(value) for value in chains[index][-1].dimension_vector),
                    index,
                ),
            )
        else:
            simple_index = min(active)
            depth = next_depths[simple_index]
            if depth > max_depth:
                active.remove(simple_index)
                continue
        chain = chains[simple_index]
        adaptive_final_step = (
            ordering == "dimension_adaptive_last_depth" and depth == max_depth
        )
        current = chain[-1].first_syzygy()
        dimensions = [int(value) for value in current.dimension_vector]
        total = sum(dimensions)
        row = {
            "depth": depth,
            "dimension_vector": dimensions,
            "total_dimension": total,
            "is_zero": bool(current.is_zero),
            "is_projective": bool(current.is_projective),
            "earlier_syzygy_summands": [],
        }
        trace_rows[simple_index].append(row)
        if current.is_zero or current.is_projective:
            trace_statuses[simple_index] = "terminated"
            active.remove(simple_index)
            if adaptive_final_step:
                for skipped_index in active:
                    if next_depths[skipped_index] == depth:
                        trace_statuses[skipped_index] = "adaptive_branch_skipped"
                break
            continue
        if total > target_dimension_cap:
            trace_statuses[simple_index] = "target_dimension_cap"
            active.remove(simple_index)
            if adaptive_final_step:
                for skipped_index in active:
                    if next_depths[skipped_index] == depth:
                        trace_statuses[skipped_index] = "adaptive_branch_skipped"
                break
            continue
        for source_depth, earlier in enumerate(chain):
            if (
                sum(int(value) for value in earlier.dimension_vector)
                > source_dimension_cap
            ):
                continue
            if earlier.is_direct_summand_of(current):
                row["earlier_syzygy_summands"].append(source_depth)
                recurrence = {
                    "simple_index": simple_index,
                    "source_depth": source_depth,
                    "target_depth": depth,
                    "source_dimension_vector": [
                        int(value) for value in earlier.dimension_vector
                    ],
                    "target_dimension_vector": dimensions,
                    "qpa_direct_summand_test": True,
                }
                break
        chain.append(current)
        next_depths[simple_index] += 1
        if recurrence is not None:
            trace_statuses[simple_index] = "recurrence_certified"
            break
        if adaptive_final_step:
            for skipped_index in active:
                if (
                    skipped_index != simple_index
                    and next_depths[skipped_index] == depth
                ):
                    trace_statuses[skipped_index] = "adaptive_branch_skipped"
            break
    if recurrence is not None:
        recurring_simple = int(recurrence["simple_index"])
        for simple_index in active:
            if (
                simple_index != recurring_simple
                and next_depths[simple_index] <= max_depth
            ):
                trace_statuses[simple_index] = "interrupted_by_recurrence"
    traces = [
        {
            "simple_index": simple_index,
            "status": trace_statuses[simple_index],
            "rows": rows,
        }
        for simple_index, rows in enumerate(trace_rows)
        if simple_index in selected_indices
        and (recurrence is None or rows)
    ]
    both_terminated = len(traces) == len(selected_indices) and all(
        trace["status"] == "terminated" for trace in traces
    )
    if recurrence is not None:
        simple_index = int(recurrence["simple_index"])
        source_depth = int(recurrence["source_depth"])
        target_depth = int(recurrence["target_depth"])
        replay = simples[simple_index]
        source = replay if source_depth == 0 else None
        for depth in range(1, target_depth + 1):
            replay = replay.first_syzygy()
            if depth == source_depth:
                source = replay
        if source is None or not source.is_direct_summand_of(replay):
            raise RuntimeError(
                "a recomputed bounded syzygy recurrence failed verification"
            )
        recurrence["qpa_direct_summand_test_replayed"] = True
    return {
        "status": (
            "recurrence_certified"
            if recurrence is not None
            else ("both_simples_terminated" if both_terminated else "bounded")
        ),
        "bounds": {
            "max_depth": max_depth,
            "source_dimension_cap": source_dimension_cap,
            "target_dimension_cap": target_dimension_cap,
        },
        "root_simple_indices": list(selected_indices),
        "ordering": (
            ADAPTIVE_SIMPLE_SYZYGY_SCREEN_ORDERING
            if ordering == "dimension_adaptive_last_depth"
            else (
                SIMPLE_SYZYGY_SCREEN_ORDERING
                if ordering == "dimension_interleaved"
                else PREVIOUS_SIMPLE_SYZYGY_SCREEN_ORDERING
            )
        ),
        "recurrence": recurrence,
        "traces": traces,
    }


def _replay_root_simple_edge(
    algebra: Any,
    source: int,
    target: int,
    depth: int,
) -> bool:
    simples = algebra.simple_modules()
    current = simples[source]
    for _step in range(depth):
        current = current.first_syzygy()
    return bool(simples[target].is_direct_summand_of(current))


def root_simple_syzygy_cycle_screen(
    algebra: Any,
    *,
    max_depth: int,
) -> dict[str, object]:
    """Find a directed cycle among root simples in bounded syzygy depths.

    An edge ``i -> j`` means that the simple ``S_j`` is a direct summand of
    ``Omega^d(S_i)`` for some ``1 <= d <= max_depth``.  Every edge in a
    reported cycle is recomputed before return, so ``cycle_certified`` is an
    infinite-projective-dimension certificate.  ``no_cycle_within_bound`` has
    no finiteness implication.
    """

    if max_depth < 0:
        raise ValueError("the syzygy depth bound must be nonnegative")
    algebra = _module_algebra(algebra)
    simples = tuple(algebra.simple_modules())
    adjacency = [set() for _simple in simples]
    occurrences: dict[tuple[int, int], list[int]] = {}
    traces = []
    for source_index, simple in enumerate(simples):
        current = simple
        rows = []
        for depth in range(1, max_depth + 1):
            current = current.first_syzygy()
            summands = []
            if not current.is_zero and not current.is_projective:
                for target_index, target in enumerate(simples):
                    if target.is_direct_summand_of(current):
                        adjacency[source_index].add(target_index)
                        summands.append(target_index)
                        occurrences.setdefault(
                            (source_index, target_index),
                            [],
                        ).append(depth)
            rows.append(
                {
                    "depth": depth,
                    "dimension_vector": [
                        int(value) for value in current.dimension_vector
                    ],
                    "is_zero": bool(current.is_zero),
                    "is_projective": bool(current.is_projective),
                    "simple_direct_summands": summands,
                }
            )
            if current.is_zero or current.is_projective:
                break
        traces.append(
            {
                "source_simple_index": source_index,
                "rows": rows,
            }
        )

    cycle = find_directed_cycle(adjacency)
    witness_edges = []
    if cycle is not None:
        for source, target in zip(cycle[:-1], cycle[1:], strict=True):
            depth = min(occurrences[(source, target)])
            if not _replay_root_simple_edge(
                algebra,
                source,
                target,
                depth,
            ):
                raise RuntimeError("root-simple cycle edge replay failed")
            witness_edges.append(
                {
                    "source_simple_index": source,
                    "target_simple_index": target,
                    "syzygy_depth": depth,
                    "direct_summand_edge_reverified": True,
                }
            )
    return {
        "status": ("cycle_certified" if cycle is not None else "no_cycle_within_bound"),
        "depth_bound": max_depth,
        "adjacency": [sorted(targets) for targets in adjacency],
        "cycle": list(cycle) if cycle is not None else None,
        "witness_edges": witness_edges,
        "traces": traces,
    }


@dataclass(frozen=True)
class RootSimpleNode:
    simple_index: int
    node: int

    def to_dict(self) -> dict[str, int]:
        return {"simple_index": self.simple_index, "node": self.node}


@dataclass(frozen=True)
class SyzygyCycleNode:
    node: int
    dimension_vector: tuple[int, ...]
    depth: int
    parent: int | None
    root_simple_index: int
    radical_series: Any | None = None
    arrow_matrices: tuple[tuple[tuple[int | str, ...], ...], ...] | None = None

    def to_dict(self) -> dict[str, object]:
        answer: dict[str, object] = {
            "node": self.node,
            "dimension_vector": list(self.dimension_vector),
            "depth": self.depth,
            "parent": self.parent,
            "root_simple_index": self.root_simple_index,
        }
        if self.radical_series is not None:
            answer["radical_series"] = self.radical_series
        if self.arrow_matrices is not None:
            answer["arrow_matrices"] = [
                [list(row) for row in matrix] for matrix in self.arrow_matrices
            ]
        return answer


@dataclass(frozen=True)
class SyzygyCycleEdge:
    source: int
    target: int
    multiplicity: int

    def to_dict(self) -> dict[str, int]:
        return {
            "source": self.source,
            "target": self.target,
            "multiplicity": self.multiplicity,
        }


@dataclass(frozen=True)
class CycleSearchStatistics:
    node_count: int
    edge_count: int
    expansions: int
    maximum_discovery_depth: int
    syzygy_computations: int
    decompositions: int
    isomorphism_tests: int
    projective_summands_discarded: int

    def to_dict(self) -> dict[str, int]:
        return {
            "node_count": self.node_count,
            "edge_count": self.edge_count,
            "expansions": self.expansions,
            "maximum_discovery_depth": self.maximum_discovery_depth,
            "syzygy_computations": self.syzygy_computations,
            "decompositions": self.decompositions,
            "isomorphism_tests": self.isomorphism_tests,
            "projective_summands_discarded": self.projective_summands_discarded,
        }


@dataclass(frozen=True)
class SyzygyCycleCertificate:
    status: CycleStatus
    bound_reason: str | None
    root_simple_nodes: tuple[RootSimpleNode, ...]
    nodes: tuple[SyzygyCycleNode, ...]
    edges: tuple[SyzygyCycleEdge, ...]
    cycle: tuple[int, ...] | None
    access_path_from_simple: tuple[int, ...] | None
    witness_edges_reverified_as_direct_summands: bool
    statistics: CycleSearchStatistics

    @property
    def cycle_length(self) -> int | None:
        return len(self.cycle) - 1 if self.cycle is not None else None

    def to_dict(self) -> dict[str, object]:
        return {
            "status": self.status,
            "bound_reason": self.bound_reason,
            "root_simple_nodes": [row.to_dict() for row in self.root_simple_nodes],
            "nodes": [row.to_dict() for row in self.nodes],
            "edges": [row.to_dict() for row in self.edges],
            "cycle": list(self.cycle) if self.cycle is not None else None,
            "cycle_length": self.cycle_length,
            "access_path_from_simple": (
                list(self.access_path_from_simple)
                if self.access_path_from_simple is not None
                else None
            ),
            "cycle_edges_reverified_as_direct_summands": (
                self.witness_edges_reverified_as_direct_summands
            ),
            "access_and_cycle_edges_reverified_as_direct_summands": (
                self.witness_edges_reverified_as_direct_summands
            ),
            "statistics": self.statistics.to_dict(),
        }


def find_syzygy_summand_cycle(
    algebra: Any,
    *,
    max_nodes: int = 128,
    max_expansions: int = 128,
    max_module_dimension: int | None = None,
    include_module_data: bool = False,
) -> SyzygyCycleCertificate:
    """Explore from nonprojective simples through syzygy summands.

    A reported cycle is a mathematical certificate of infinite projective
    dimension: every access and cycle edge is recomputed and checked as a
    direct-summand inclusion before this function returns.
    """

    if any(
        not isinstance(value, int)
        or isinstance(value, bool)
        or value < 0
        for value in (max_nodes, max_expansions)
    ):
        raise ValueError("search bounds must be nonnegative integers")
    if (
        max_module_dimension is not None
        and (
            not isinstance(max_module_dimension, int)
            or isinstance(max_module_dimension, bool)
            or max_module_dimension < 0
        )
    ):
        raise ValueError(
            "max_module_dimension must be a nonnegative integer or None"
        )
    algebra = _module_algebra(algebra)
    modules: list[Any] = []
    dimension_buckets: dict[tuple[int, ...], list[int]] = {}
    adjacency: list[set[int]] = []
    edge_multiplicities: Counter[tuple[int, int]] = Counter()
    parents: list[int | None] = []
    depths: list[int] = []
    root_simple_for_node: list[int] = []
    root_simple_nodes: list[RootSimpleNode] = []
    queue: deque[int] = deque()
    isomorphism_tests = 0
    syzygy_computations = 0
    decompositions = 0
    projective_summands_discarded = 0
    bound_reason: str | None = None

    def intern(
        module: Any,
        *,
        parent: int | None,
        depth: int,
        root_simple: int,
    ) -> tuple[int, bool]:
        nonlocal isomorphism_tests, bound_reason
        dimension_vector = tuple(int(value) for value in module.dimension_vector)
        if (
            max_module_dimension is not None
            and sum(dimension_vector) > max_module_dimension
        ):
            bound_reason = "max_module_dimension"
            return -1, False
        for index in dimension_buckets.get(dimension_vector, []):
            isomorphism_tests += 1
            if module.isomorphic_to(modules[index]):
                return index, False
        if len(modules) >= max_nodes:
            bound_reason = "max_nodes"
            return -1, False
        index = len(modules)
        modules.append(module)
        dimension_buckets.setdefault(dimension_vector, []).append(index)
        adjacency.append(set())
        parents.append(parent)
        depths.append(depth)
        root_simple_for_node.append(root_simple)
        queue.append(index)
        return index, True

    for simple_index, simple in enumerate(algebra.simple_modules()):
        if simple.is_projective:
            continue
        node, is_new = intern(
            simple,
            parent=None,
            depth=0,
            root_simple=simple_index,
        )
        if node < 0:
            break
        if not is_new:
            raise RuntimeError("distinct root simples unexpectedly became isomorphic")
        root_simple_nodes.append(RootSimpleNode(simple_index, node))

    cycle = find_directed_cycle(adjacency)
    expansions = 0
    while queue and cycle is None and bound_reason is None:
        if expansions >= max_expansions:
            bound_reason = "max_expansions"
            break
        source = queue.popleft()
        expansions += 1
        syzygy = modules[source].first_syzygy()
        syzygy_computations += 1
        if syzygy.is_zero or syzygy.is_projective:
            continue
        if (
            max_module_dimension is not None
            and sum(int(value) for value in syzygy.dimension_vector)
            > max_module_dimension
        ):
            bound_reason = "max_module_dimension"
            break

        parts = syzygy.decompose()
        decompositions += 1
        if not all(part.is_indecomposable is True for part in parts):
            raise RuntimeError("QPA decomposition returned a nonindecomposable part")
        reconstructed_dimension = tuple(
            sum(int(part.dimension_vector[index]) for part in parts)
            for index in range(len(syzygy.dimension_vector))
        )
        if reconstructed_dimension != tuple(
            int(value) for value in syzygy.dimension_vector
        ):
            raise RuntimeError("QPA decomposition changed the dimension vector")

        for part in parts:
            if part.is_projective:
                projective_summands_discarded += 1
                continue
            target, _is_new = intern(
                part,
                parent=source,
                depth=depths[source] + 1,
                root_simple=root_simple_for_node[source],
            )
            if target < 0:
                break
            adjacency[source].add(target)
            edge_multiplicities[(source, target)] += 1
        cycle = find_directed_cycle(adjacency)
        if cycle is not None:
            bound_reason = None

    access = _access_path(parents, cycle[0]) if cycle is not None else None
    witness_edges_reverified = False
    if cycle is not None and access is not None:
        witness_pairs: list[tuple[int, int]] = []
        for pair in (*zip(access, access[1:]), *zip(cycle, cycle[1:])):
            if pair not in witness_pairs:
                witness_pairs.append(pair)
        recheck_syzygies: dict[int, Any] = {}
        for source, target in witness_pairs:
            if target not in adjacency[source] or modules[target].is_projective:
                raise RuntimeError("the graph witness contains an invalid edge")
            if source not in recheck_syzygies:
                recheck_syzygies[source] = modules[source].first_syzygy()
            if not modules[target].is_direct_summand_of(recheck_syzygies[source]):
                raise RuntimeError("a recomputed witness edge failed verification")
        witness_edges_reverified = True

    nodes = tuple(
        SyzygyCycleNode(
            node=index,
            dimension_vector=tuple(int(value) for value in module.dimension_vector),
            depth=depths[index],
            parent=parents[index],
            root_simple_index=root_simple_for_node[index],
            radical_series=(module.radical_series() if include_module_data else None),
            arrow_matrices=(
                _module_arrow_matrices(module) if include_module_data else None
            ),
        )
        for index, module in enumerate(modules)
    )
    edges = tuple(
        SyzygyCycleEdge(
            source=source,
            target=target,
            multiplicity=edge_multiplicities[(source, target)],
        )
        for source in range(len(adjacency))
        for target in sorted(adjacency[source])
    )
    status: CycleStatus = (
        "cycle_certified"
        if cycle is not None
        else ("search_bound" if bound_reason is not None else "acyclic_exhausted")
    )
    statistics = CycleSearchStatistics(
        node_count=len(modules),
        edge_count=len(edges),
        expansions=expansions,
        maximum_discovery_depth=max(depths, default=0),
        syzygy_computations=syzygy_computations,
        decompositions=decompositions,
        isomorphism_tests=isomorphism_tests,
        projective_summands_discarded=projective_summands_discarded,
    )
    return SyzygyCycleCertificate(
        status=status,
        bound_reason=bound_reason,
        root_simple_nodes=tuple(root_simple_nodes),
        nodes=nodes,
        edges=edges,
        cycle=cycle,
        access_path_from_simple=access,
        witness_edges_reverified_as_direct_summands=witness_edges_reverified,
        statistics=statistics,
    )


def summarize_cycle_certificates(
    certificates: Iterable[SyzygyCycleCertificate],
) -> dict[str, object]:
    """Summarize cycle lengths, bounds, and maximum search sizes."""

    rows = tuple(certificates)
    certified = [row for row in rows if row.status == "cycle_certified"]
    return {
        "cycle_length_distribution": dict(
            sorted(Counter(row.cycle_length for row in certified).items())
        ),
        "bound_reason_distribution": dict(
            sorted(
                Counter(
                    row.bound_reason for row in rows if row.status != "cycle_certified"
                ).items(),
                key=lambda item: str(item[0]),
            )
        ),
        "maximum_nodes_before_certificate_or_bound": max(
            (row.statistics.node_count for row in rows), default=0
        ),
        "maximum_expansions_before_certificate_or_bound": max(
            (row.statistics.expansions for row in rows), default=0
        ),
        "maximum_discovery_depth_before_certificate_or_bound": max(
            (row.statistics.maximum_discovery_depth for row in rows), default=0
        ),
    }
