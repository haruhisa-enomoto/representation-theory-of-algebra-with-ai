#!/usr/bin/env python3
"""Replay the exact P9666 degree-eight gauge transversal.

Without the flag this preserves the earlier 4,096-case degree-five-only
slice.  With ``--include-d7-top-complement`` it replays the complete
16,384-representative degree-five/degree-seven gauge cover.
"""

from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor
import importlib.metadata
import importlib.util
import json
from pathlib import Path
import platform
import sys
import time

import qpa


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from lib.cartan_rank_two.filtered_tail_rank import _reduced_binary_span  # noqa: E402
from lib.cartan_rank_two.qpa import (  # noqa: E402
    gf2_multi_filtered_bipartite_qpa_quotient,
)


HERE = Path(__file__).resolve().parent
OUTPUT_DIR = (
    ROOT / "data/cartan-determinant-counterexample/p9666-first-orbit-recurrence"
)
VERIFY_PATH = (
    ROOT / "experiments/cartan-determinant-counterexample/"
    "verify-p9666-filtered-minimality-correction.py"
)
_FIXTURE = None

# Exact chart data.  The active state is a 16-bit coordinate vector.  Its
# free coordinates are (0,1,2,3,4,5,11,14), while coordinates 10 and 13 are
# the two quadratic graph functions built in _active_states().
ACTIVE_TAIL_BASIS = (
    2049,
    35184372088836,
    131072,
    16,
    16384,
    512,
    536870912,
    524288,
    2097152,
    34359738368,
    2147483648,
    140737488359424,
    8589934592,
    268435456,
    4398046511232,
    17179869184,
)
INACTIVE_TAIL_BASIS = (
    2251799813685248,
    1125899906842624,
    562949953421312,
    281474976710656,
    34368126976,
    17314086912,
    8594128896,
    4294967296,
    2148532224,
    1073741824,
    301989888,
    67108864,
    16777216,
    262144,
)
D5_TRANSLATION_BASIS = (8196, 2176, 1024, 256, 64, 32, 16, 1)
ALLOWED_INACTIVE_COORDINATE_BASIS = (
    1,
    4,
    8,
    16,
    32,
    64,
    128,
    256,
    1024,
    2048,
    4096,
    8192,
)
D7_TOP_TRANSLATION_BASIS = (1, 8)


def _load_fixture():
    spec = importlib.util.spec_from_file_location("p9666_fixture", VERIFY_PATH)
    if spec is None or spec.loader is None:
        raise RuntimeError("could not load fixture")
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def _initialize() -> None:
    global _FIXTURE
    _FIXTURE = _load_fixture()


def _linear_combination(basis, mask: int) -> int:
    answer = 0
    while mask:
        bit = mask & -mask
        answer ^= basis[bit.bit_length() - 1]
        mask ^= bit
    return answer


def _independent_complement(
    subspace_basis: tuple[int, ...],
    ambient_basis: tuple[int, ...],
) -> tuple[int, ...]:
    current = _reduced_binary_span(subspace_basis)
    answer = []
    for value in ambient_basis:
        enlarged = _reduced_binary_span((*current, value))
        if len(enlarged) > len(current):
            answer.append(value)
            current = enlarged
    return tuple(answer)


def _active_states() -> tuple[int, ...]:
    coordinates = (0, 1, 2, 3, 4, 5, 11, 14)
    answer = []
    for inputs in range(256):
        state = sum(
            ((inputs >> index) & 1) << coordinate
            for index, coordinate in enumerate(coordinates)
        )
        bit10 = ((inputs >> 1) & 1) * ((inputs >> 4) & 1) ^ ((inputs >> 3) & 1) * (
            (inputs >> 6) & 1
        )
        bit13 = ((inputs >> 0) & 1) * ((inputs >> 5) & 1) ^ ((inputs >> 2) & 1) * (
            (inputs >> 7) & 1
        )
        state |= bit10 << 10
        state |= bit13 << 13
        answer.append(state)
    return tuple(answer)


def _replay(task):
    active_state, complement_state, top_state, tail = task
    fixture = _FIXTURE
    if fixture is None:
        raise RuntimeError("worker was not initialized")
    quotient = gf2_multi_filtered_bipartite_qpa_quotient(
        fixture.MINIMAL_RELATION_LAYERS,
        fixture._slots(),
        tail,
        fixture.ARROWS,
    )
    module = quotient.module_from_integer_matrices(
        [1, 1],
        [
            ("x0", [[0]]),
            ("x1", [[1]]),
            ("y0", [[0]]),
            ("y1", [[0]]),
            ("y2", [[0]]),
            ("y3", [[0]]),
        ],
    )
    second = module.first_syzygy().first_syzygy()
    forward = module.hom_basis_to(second)
    backward = second.hom_basis_to(module)
    if forward is None or backward is None:
        raise RuntimeError("Hom calculation failed")
    pairing_rows = []
    nonzero = 0
    for inclusion in forward:
        row = 0
        for index, retraction in enumerate(backward):
            if not inclusion.compose(retraction).is_zero:
                row |= 1 << index
                nonzero += 1
        pairing_rows.append(row)
    return (
        active_state,
        complement_state,
        top_state,
        tail,
        int(quotient.dimension()),
        len(forward),
        len(backward),
        nonzero,
        len(_reduced_binary_span(pairing_rows)),
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--include-d7-top-complement",
        action="store_true",
        help=(
            "also exhaust the four degree-8 classes left after the "
            "rank-2 degree-7-lift translation space"
        ),
    )
    parser.add_argument("--workers", type=int, default=4)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.workers < 1:
        raise ValueError("--workers must be positive")
    started = time.perf_counter()
    active_basis = ACTIVE_TAIL_BASIS
    inactive_basis = INACTIVE_TAIL_BASIS
    active_states = _active_states()
    if len(active_states) != 256 or len(set(active_states)) != 256:
        raise RuntimeError("the literal active-core graph is not injective")
    allowed_coordinates = ALLOWED_INACTIVE_COORDINATE_BASIS
    degree5_basis = _reduced_binary_span(D5_TRANSLATION_BASIS)
    complement_basis = _independent_complement(
        degree5_basis,
        allowed_coordinates,
    )
    if (
        len(degree5_basis) != 8
        or len(complement_basis) != 4
        or _reduced_binary_span((*degree5_basis, *complement_basis))
        != _reduced_binary_span(allowed_coordinates)
    ):
        raise RuntimeError("degree-5 gauge quotient changed")
    fixture = _load_fixture()
    degree8_tail_basis = tuple(
        1 << index
        for index, slot in enumerate(fixture._slots())
        if slot.target_degree == 8
    )
    if len(degree8_tail_basis) != 4:
        raise RuntimeError("degree-eight tail basis changed")
    if args.include_d7_top_complement:
        d7_translation_basis = D7_TOP_TRANSLATION_BASIS
        top_complement_basis = _independent_complement(
            d7_translation_basis,
            (1, 2, 4, 8),
        )
        if (
            len(_reduced_binary_span(d7_translation_basis)) != 2
            or len(top_complement_basis) != 2
            or _reduced_binary_span((*d7_translation_basis, *top_complement_basis))
            != _reduced_binary_span((1, 2, 4, 8))
        ):
            raise RuntimeError("degree-7 top gauge quotient changed")
    else:
        d7_translation_basis = ()
        top_complement_basis = ()
    tasks = []
    for active_state in active_states:
        active_tail = _linear_combination(active_basis, active_state)
        for complement_state in range(1 << len(complement_basis)):
            inactive_state = _linear_combination(
                complement_basis,
                complement_state,
            )
            base_tail = active_tail ^ _linear_combination(
                inactive_basis,
                inactive_state,
            )
            for top_state in range(1 << len(top_complement_basis)):
                degree8_state = _linear_combination(
                    top_complement_basis,
                    top_state,
                )
                tail = base_tail ^ _linear_combination(
                    degree8_tail_basis,
                    degree8_state,
                )
                tasks.append((active_state, complement_state, top_state, tail))
    expected_replay_count = 16_384 if args.include_d7_top_complement else 4_096
    if len(tasks) != expected_replay_count:
        raise RuntimeError("unexpected gauge-transversal size")
    if len({task[3] for task in tasks}) != len(tasks):
        raise RuntimeError("the reconstructed gauge-transversal tails collide")
    records = []
    with ProcessPoolExecutor(
        max_workers=args.workers,
        initializer=_initialize,
    ) as executor:
        for index, row in enumerate(
            executor.map(_replay, tasks, chunksize=8),
            start=1,
        ):
            records.append(row)
            if index % 512 == 0:
                print(
                    f"{index}/{len(tasks)}; {time.perf_counter() - started:.2f}s",
                    flush=True,
                )
    distribution: dict[str, int] = {}
    for row in records:
        key = f"{row[4]},{row[5]},{row[6]},{row[7]},{row[8]}"
        distribution[key] = distribution.get(key, 0) + 1
    failures = [row for row in records if row[8] == 0]
    wrong_dimensions = [row for row in records if row[4] != 36]
    if wrong_dimensions:
        raise RuntimeError(
            f"{len(wrong_dimensions)} replay quotients have dimension != 36"
        )
    if failures:
        raise RuntimeError(
            f"{len(failures)} representatives have zero composition pairing"
        )
    output = {
        "schema": (
            "p9666-degree8-d5-d7-gauge-transversal-replays-v1"
            if args.include_d7_top_complement
            else "p9666-degree8-d5-gauge-transversal-replays-v1"
        ),
        "degree5_translation_basis": list(degree5_basis),
        "allowed_inactive_coordinate_basis": list(allowed_coordinates),
        "complement_basis": list(complement_basis),
        "degree7_lift_degree8_translation_basis": list(d7_translation_basis),
        "degree8_top_complement_basis": list(top_complement_basis),
        "active_state_count": len(active_states),
        "complement_state_count": 1 << len(complement_basis),
        "degree8_top_state_count": 1 << len(top_complement_basis),
        "replay_count": len(records),
        "distribution": distribution,
        "recurrence_failure_count": len(failures),
        "failures": failures,
        "seconds": time.perf_counter() - started,
        "scope": {
            "field": "GF(2)",
            "module_side": "right",
            "path_multiplication": "left-to-right",
            "profile": "D36-S042-(2,4)-P9666",
            "homogeneous_orbit": 1,
            "module": ("dimension vector (1,1), x0=0, x1=1, y0=y1=y2=y3=0"),
        },
        "coverage": {
            "active_core": ("all 256 states of z10=u1*u4+u3*u6, z13=u0*u5+u2*u7"),
            "forbidden_inactive_coordinates": [1, 9],
            "assumed_degree5_gauge_subgroup": list(degree5_basis),
            "inactive_quotient_complement": list(complement_basis),
            "assumed_degree7_top_gauge_subgroup": list(d7_translation_basis),
            "degree8_top_quotient_complement": list(top_complement_basis),
        },
        "software": {
            "python": platform.python_version(),
            "qpa_boundary": "Python import qpa",
            "qpa_package": f"qpa-rust {importlib.metadata.version('qpa-rust')}",
            "qpa_port_commit": qpa.PORT_GIT_COMMIT,
        },
        "command": (
            "uv run python experiments/cartan-determinant-counterexample/"
            "p9666-first-orbit-recurrence/replay_transversal.py"
            + (" --include-d7-top-complement" if args.include_d7_top_complement else "")
            + f" --workers {args.workers}"
        ),
    }
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    path = args.output or (
        OUTPUT_DIR
        / (
            "d5_d7_transversal.json"
            if args.include_d7_top_complement
            else "d5_transversal.json"
        )
    )
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(output, indent=2) + "\n")
    print(json.dumps(output, indent=2))


if __name__ == "__main__":
    main()
