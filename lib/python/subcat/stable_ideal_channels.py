"""Exact stable-ideal arithmetic for representation-labelled channels.

The QPA oracle records Hom-space matrices over GF(2). ``StableIdeals`` forms
blockwise subspaces modulo maps through injectives, multiplies them by
composition, and constructs coordinate ideals of maps factoring through
chosen indecomposable vertices. It preserves the oracle's source-to-target
block convention.
"""

from __future__ import annotations

from functools import lru_cache

from collections import defaultdict

from subcat.faithful_closure import TraceRejectClosureMachine


def _iter_bits(value: int):
    while value:
        bit = value & -value
        yield bit.bit_length() - 1
        value ^= bit


def vertex_mask(vertices) -> int:
    return sum(1 << vertex for vertex in vertices)


def translate_mask(value: int, mapping) -> int:
    return vertex_mask(mapping[vertex] for vertex in _iter_bits(value))


def exact_shadow_fibers(data):
    """Return the exact Q/S common-core fibers in costable coordinates."""

    machine = TraceRejectClosureMachine(data)
    injectives = vertex_mask(data["injectives"])
    projectives = vertex_mask(data["projectives"])
    q_fixed = {
        wall & ~injectives
        for wall in machine.closed_stratum(
            machine.quotient_close,
            machine.quotient_close(injectives),
        )
    }
    s_fixed = {
        translate_mask(wall & ~projectives, data["tau"])
        for wall in machine.closed_stratum(
            machine.submodule_close,
            machine.submodule_close(projectives),
        )
    }
    q_by = defaultdict(list)
    for state in q_fixed:
        core = translate_mask(
            machine.submodule_close(
                projectives | translate_mask(state, data["tau_minus"])
            )
            & ~projectives,
            data["tau"],
        )
        q_by[core].append(state)
    s_by = defaultdict(list)
    for state in s_fixed:
        core = machine.quotient_close(injectives | state) & ~injectives
        s_by[core].append(state)
    return q_fixed, s_fixed, q_by, s_by


class GF2Basis:
    """A reduced row basis for bit-packed vectors over GF(2)."""

    def __init__(self):
        self.rows: dict[int, int] = {}

    def reduce(self, value: int) -> int:
        while value:
            pivot = value.bit_length() - 1
            if pivot not in self.rows:
                break
            value ^= self.rows[pivot]
        return value

    def add(self, value: int) -> bool:
        value = self.reduce(value)
        if not value:
            return False
        pivot = value.bit_length() - 1
        self.rows[pivot] = value
        for other, row in list(self.rows.items()):
            if other != pivot and row & (1 << pivot):
                self.rows[other] = row ^ value
        return True

    def signature(self) -> tuple[int, ...]:
        return tuple(self.rows[pivot] for pivot in sorted(self.rows, reverse=True))


def pack_matrix(rows: list[list[int]]) -> int:
    """Pack a row-major GF(2) matrix into one integer."""

    result = offset = 0
    for row in rows:
        for bit in row:
            if bit:
                result |= 1 << offset
            offset += 1
    return result


def unpack_matrix(value: int, nrows: int, ncols: int) -> list[int]:
    """Unpack a matrix as a list of bit-packed rows."""

    result = []
    for _ in range(nrows):
        result.append(value & ((1 << ncols) - 1))
        value >>= ncols
    return result


class StableIdeals:
    """Blockwise stable ideals inside the QPA oracle's Hom algebra."""

    def __init__(self, data):
        self.data = data
        self.dims = data["dimensions"]
        self.inj = tuple(sorted(data["injectives"]))
        self.vertices = tuple(
            vertex for vertex in range(len(self.dims)) if vertex not in self.inj
        )
        self.blocks = tuple(
            (source, target)
            for source in self.vertices
            for target in self.vertices
        )

    @lru_cache(None)
    def hom(self, source: int, target: int) -> tuple[int, ...]:
        rows = self.data["images"].get((source, target), [])
        return tuple(
            pack_matrix(rows[start : start + self.dims[source]])
            for start in range(0, len(rows), self.dims[source])
        )

    def compose(
        self,
        first: int,
        source: int,
        middle: int,
        second: int,
        target: int,
    ) -> int:
        """Compose ``source -> middle`` first and ``middle -> target`` second."""

        first_rows = unpack_matrix(first, self.dims[source], self.dims[middle])
        second_rows = unpack_matrix(second, self.dims[middle], self.dims[target])
        output_rows = []
        for row in first_rows:
            result = 0
            index = 0
            while row:
                if row & 1:
                    result ^= second_rows[index]
                row >>= 1
                index += 1
            output_rows.append(result)
        return sum(
            row << (index * self.dims[target])
            for index, row in enumerate(output_rows)
        )

    @lru_cache(None)
    def through_one(self, source: int, target: int, middle: int) -> tuple[int, ...]:
        basis = GF2Basis()
        for first in self.hom(source, middle):
            for second in self.hom(middle, target):
                basis.add(self.compose(first, source, middle, second, target))
        return basis.signature()

    @lru_cache(None)
    def zero(self, source: int, target: int) -> tuple[int, ...]:
        basis = GF2Basis()
        for middle in self.inj:
            for value in self.through_one(source, target, middle):
                basis.add(value)
        return basis.signature()

    def reduce_candidates(
        self,
        source: int,
        target: int,
        candidates,
    ) -> tuple[int, ...]:
        basis = GF2Basis()
        for value in self.zero(source, target):
            basis.add(value)
        representatives = []
        for value in sorted(set(candidates), reverse=True):
            if basis.add(value):
                representatives.append(value)
        return tuple(representatives)

    @lru_cache(None)
    def through(self, middle_mask: int):
        output = {}
        middles = tuple(_iter_bits(middle_mask))
        for source, target in self.blocks:
            candidates = []
            for middle in middles:
                candidates.extend(self.through_one(source, target, middle))
            output[source, target] = self.reduce_candidates(
                source, target, candidates
            )
        return output

    def multiply(self, left, right):
        """Multiply ideals in the oracle block convention by composition."""

        output = {}
        for source, target in self.blocks:
            candidates = []
            for middle in self.vertices:
                for first in left[source, middle]:
                    for second in right[middle, target]:
                        candidates.append(
                            self.compose(first, source, middle, second, target)
                        )
            output[source, target] = self.reduce_candidates(
                source, target, candidates
            )
        return output

    def add_ideals(self, left, right):
        return {
            block: self.reduce_candidates(*block, left[block] + right[block])
            for block in self.blocks
        }

    def signature(self, ideal):
        answer = []
        for source, target in self.blocks:
            answer.append(self.block_signature(ideal, source, target))
        return tuple(answer)

    def block_signature(self, ideal, source: int, target: int) -> tuple[int, ...]:
        """Canonical lifted signature of one stable block.

        The fixed subspace of maps through injectives is included. Thus two
        signatures agree exactly when the corresponding quotient subspaces
        agree, without choosing a quotient basis.
        """

        basis = GF2Basis()
        for value in self.zero(source, target):
            basis.add(value)
        for value in ideal[source, target]:
            basis.add(value)
        return basis.signature()

    def dimension(self, ideal) -> int:
        return sum(len(ideal[block]) for block in self.blocks)

    def is_subset(self, left, right) -> bool:
        for block in self.blocks:
            basis = GF2Basis()
            for value in self.zero(*block):
                basis.add(value)
            for value in right[block]:
                basis.add(value)
            if any(basis.reduce(value) for value in left[block]):
                return False
        return True
