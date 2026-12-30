"""Build the integer support enumeration and write a standalone JSON certificate."""

import argparse
import json
import subprocess
import tempfile
from collections import Counter
from pathlib import Path


def transpose(mask):
    return sum(
        ((mask >> (5 * i + j)) & 1) << (5 * j + i) for i in range(5) for j in range(5)
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--compiler", default="g++")
    args = parser.parse_args()
    source = Path(__file__).with_suffix(".cpp")
    with tempfile.TemporaryDirectory() as location:
        executable = Path(location) / "census"
        subprocess.run(
            [
                args.compiler,
                "-std=c++17",
                "-O3",
                "-Wall",
                "-Wextra",
                "-pedantic",
                str(source),
                "-o",
                str(executable),
            ],
            check=True,
        )
        process = subprocess.run(
            [str(executable)], check=True, text=True, capture_output=True
        )
    output = json.loads(process.stderr)
    records = []
    for line in process.stdout.splitlines():
        kernel, size, left, right, top, parts = json.loads(line.removesuffix(","))
        records.append(
            {
                "kernel": kernel,
                "weight": kernel.bit_count(),
                "orbit_size": size,
                "symmetric": kernel == transpose(kernel),
                "left_order": left,
                "right_order": right,
                "forced_top": top,
                "component_count": parts,
            }
        )
    assert (
        len({row["kernel"] for row in records})
        == len(records)
        == output["stages"]["poset_with_top"]["orbits"]
    )
    assert (
        sum(row["orbit_size"] for row in records)
        == output["stages"]["poset_with_top"]["raw"]
    )
    output["encoding"] = (
        "Five sites 0,1,2,3,4. Site 0 is the center. Entry (i,j) uses bit 5*i+j. An action-order (i,j) has source i and target j. Each orbit is represented by its least integer."
    )
    output["surviving_orbits_by_weight"] = dict(
        sorted(Counter(row["weight"] for row in records).items())
    )
    output["surviving_symmetric_orbits"] = sum(row["symmetric"] for row in records)
    output["representatives"] = records
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(output, indent=2) + "\n")


if __name__ == "__main__":
    main()
