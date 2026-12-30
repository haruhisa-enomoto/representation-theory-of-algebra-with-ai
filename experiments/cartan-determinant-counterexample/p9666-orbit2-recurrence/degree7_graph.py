#!/usr/bin/env python3
"""Put the orbit-2 degree-seven flat active set in an exact ANF chart."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT))

from _shared import (  # noqa: E402
    add_output_dir_argument,
    graph_chart,
    read_json,
    write_json,
)
from fixture import source_block  # noqa: E402


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    add_output_dir_argument(parser)
    args = parser.parse_args()
    degree7 = read_json(args.output_dir, "degree7_active_enum.json")
    ambient_dimension = int(degree7["active_parameter_dimension"])
    states = tuple(degree7["flat_active_states"])
    chart = graph_chart(
        states,
        ambient_dimension=ambient_dimension,
        input_dimension=8,
    )
    output = {
        "schema": "p9666-orbit2-degree7-flat-active-anf-graph-v1",
        "source": source_block(),
        "ambient_active_parameter_dimension": ambient_dimension,
        "flat_active_state_count": len(states),
        **chart,
    }
    # Orbit 2 has a seventeenth active direction which is forced to zero.
    # Keeping it in the chart prevents the old 16-coordinate orbit-1 chart
    # from passing by accidental projection.
    if (
        ambient_dimension != 17
        or 16 not in output["output_coordinates"]
        or output["coordinate_anfs"]["16"]["monomial_masks"] != []
    ):
        raise RuntimeError("the forced-zero seventeenth coordinate changed")
    path = write_json(args.output_dir, "degree7_graph.json", output)
    print(path)


if __name__ == "__main__":
    main()
