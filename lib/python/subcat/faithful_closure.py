"""Exact GF(2) trace/reject closures from a parsed faithful QPA oracle.

The quotient closure adds a target once the traces of all currently selected
sources span it.  The dual submodule closure adds a source once the joint map
to all currently selected targets is injective.  Masks use the zero-based
module ordering returned by :mod:`subcat.faithful_oracle`.
"""
from __future__ import annotations

from collections import defaultdict
from collections.abc import Callable

from .nonsb_op_test import (
    add_to_packed_basis,
    iter_bits,
    pack_row,
    packed_basis,
)


def _rank_packed(rows) -> int:
    return len(packed_basis(list(rows)))


class TraceRejectClosureMachine:
    """Trace and reject closures attached to one parsed QPA module list."""

    def __init__(self, parsed: dict):
        self.n = len(parsed["dimensions"])
        self.dimensions = parsed["dimensions"]
        self.packed_images = {
            key: [pack_row(row) for row in rows]
            for key, rows in parsed["images"].items()
        }

        self._q_by_source: dict[int, list[tuple[int, list[int]]]] = defaultdict(list)
        for (source, target), rows in self.packed_images.items():
            if rows:
                self._q_by_source[source].append((target, rows))

        # For a fixed source y, concatenate all Hom(y,z) coordinate blocks.
        # Selecting z exposes its block; full row rank means that the joint
        # map y -> direct_sum z is injective and forces y into Sub(selected).
        self._s_blocks: dict[int, list[tuple[int, list[int]]]] = {}
        for source in range(self.n):
            dim_source = self.dimensions[source]
            blocks = []
            offset = 0
            for target in range(self.n):
                data = self.packed_images.get((source, target), [])
                if not data:
                    continue
                if len(data) % dim_source:
                    raise AssertionError("IMG row count is not divisible by source dimension")
                hom_count = len(data) // dim_source
                rows = [0] * dim_source
                for hom in range(hom_count):
                    for row in range(dim_source):
                        rows[row] |= data[hom * dim_source + row] << (
                            offset + hom * self.dimensions[target]
                        )
                blocks.append((target, rows))
                offset += hom_count * self.dimensions[target]
            self._s_blocks[source] = blocks

    def quotient_close(self, seed: int) -> int:
        """Return ``Fac(seed)`` as a module mask."""

        closed = seed
        trace_bases: list[list[int]] = [[] for _ in range(self.n)]

        def add_source(source: int) -> None:
            for target, rows in self._q_by_source.get(source, []):
                if len(trace_bases[target]) == self.dimensions[target]:
                    continue
                for row in rows:
                    add_to_packed_basis(trace_bases[target], row)
                    if len(trace_bases[target]) == self.dimensions[target]:
                        break

        for source in iter_bits(seed):
            add_source(source)
        changed = True
        while changed:
            changed = False
            for target in range(self.n):
                bit = 1 << target
                if closed & bit:
                    continue
                if len(trace_bases[target]) == self.dimensions[target]:
                    closed |= bit
                    add_source(target)
                    changed = True
        return closed

    def submodule_close(self, seed: int) -> int:
        """Return ``Sub(seed)`` as a module mask."""

        closed = seed
        changed = True
        while changed:
            changed = False
            for source in range(self.n):
                bit = 1 << source
                if closed & bit:
                    continue
                rows = [0] * self.dimensions[source]
                for target, block in self._s_blocks[source]:
                    if closed & (1 << target):
                        for row in range(self.dimensions[source]):
                            rows[row] |= block[row]
                if _rank_packed(rows) == self.dimensions[source]:
                    closed |= bit
                    changed = True
        return closed

    def closed_stratum(self, close: Callable[[int], int], bottom: int) -> list[int]:
        """Enumerate all closed masks above a closed ``bottom`` mask."""

        if close(bottom) != bottom:
            raise ValueError("bottom must be closed")
        found = {bottom}
        frontier = [bottom]
        while frontier:
            current = frontier.pop()
            for vertex in range(self.n):
                bit = 1 << vertex
                if current & bit:
                    continue
                following = close(current | bit)
                if following not in found:
                    found.add(following)
                    frontier.append(following)
        return sorted(found)
