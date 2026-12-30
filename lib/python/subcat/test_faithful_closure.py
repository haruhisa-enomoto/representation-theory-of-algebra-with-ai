"""GAP-free tests for exact trace/reject closure machinery."""
from __future__ import annotations

from subcat.faithful_closure import TraceRejectClosureMachine


def test_trace_and_reject_closure_propagate_in_opposite_directions():
    # Three one-dimensional objects with nonzero maps 0 -> 1 -> 2 and
    # identities.  Trace closure propagates forward; reject closure propagates
    # backward because a nonzero map between one-dimensional spaces is mono.
    parsed = {
        "dimensions": [1, 1, 1],
        "images": {
            (0, 0): [[1]],
            (1, 1): [[1]],
            (2, 2): [[1]],
            (0, 1): [[1]],
            (1, 2): [[1]],
        },
    }
    machine = TraceRejectClosureMachine(parsed)

    assert machine.quotient_close(0b001) == 0b111
    assert machine.quotient_close(0b010) == 0b110
    assert machine.submodule_close(0b100) == 0b111
    assert machine.submodule_close(0b010) == 0b011


def test_closed_stratum_enumerates_each_closed_mask_once():
    parsed = {
        "dimensions": [1, 1],
        "images": {
            (0, 0): [[1]],
            (1, 1): [[1]],
            (0, 1): [[1]],
        },
    }
    machine = TraceRejectClosureMachine(parsed)

    assert machine.closed_stratum(machine.quotient_close, 0) == [0, 0b10, 0b11]
    assert machine.closed_stratum(machine.submodule_close, 0) == [0, 0b01, 0b11]
