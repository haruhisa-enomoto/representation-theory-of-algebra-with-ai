"""Verify the Frobenius orbits for the four positive 3-blocks of 2.M22."""

import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import tempfile
from urllib.request import urlopen


BUNDLE = Path(__file__).resolve().parent
DATA = BUNDLE.parents[2] / "data" / "stable-simple-rank"
INPUTS = DATA / "m22_frobenius_inputs"


def source_matrices():
    statements = []
    manifest = json.loads((BUNDLE / "sources.json").read_text())
    for name, source in manifest.items():
        path = INPUTS / f"{name}.txt"
        if path.is_file():
            raw = path.read_bytes()
        else:
            with urlopen(source["url"], timeout=30) as response:
                raw = response.read()
        if hashlib.sha256(raw).hexdigest() != source["sha256"]:
            raise ValueError(f"Source checksum mismatch for {name}")
        if not path.is_file():
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(raw)
        magma = raw.decode("ascii")
        perms = re.search(r"PermutationGroup\s*<\s*22\s*\|(.*?)>;", magma, re.S)
        pattern = r"Matrix\(GF\(3\)\s*,\s*(\d+)\s*,\s*(\d+)\s*,\s*\[([\s\d,]*)\]\s*\)"
        matrices = []
        for rows, columns, entries in re.findall(pattern, magma):
            size = int(rows)
            values = [int(x) for x in re.findall(r"\d+", entries)]
            if size != int(columns) or len(values) != size * size or max(values) > 2:
                raise ValueError(f"Invalid square matrix for {name}")
            matrices.append([values[j:j + size] for j in range(0, len(values), size)])
        if not matrices or perms is None:
            raise ValueError(f"Missing data for {name}")
        statements.append(f"{name}Perms := [{perms[1]}];;")
        statements.append(f"{name}Mats := List({matrices}, m -> ImmutableMatrix(GF(3), m * One(GF(3))));;")
    return "\n".join(statements)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--simultaneous", action="store_true",
                        help="also check the outer involution and stabilizer multipliers")
    args = parser.parse_args()
    with tempfile.TemporaryDirectory() as tmp:
        (Path(tmp) / "inputs.g").write_text(source_matrices())
        if args.simultaneous:
            (Path(tmp) / "simultaneous.g").write_text((BUNDLE / "simultaneous.g").read_text())
        result = subprocess.run(
            ["gap", "-q", "-b", "--quitonbreak", str(BUNDLE / "verify.g")],
            cwd=tmp, check=True, stdout=subprocess.PIPE, text=True,
        )
    blocks = []
    for labels, images, target in re.findall(r"Block \[([^]]+)\] gives (\d+) = (\d+)", result.stdout):
        blocks.append({
            "source_simple_dimensions": [int(x) for x in labels.split(",")],
            "image_orbits": int(images),
            "target_orbits": int(target),
        })
    versions = re.search(r"GAP ([\d.]+), CTblLib ([\d.]+)\. Local characters", result.stdout)
    if len(blocks) != 4 or versions is None:
        raise ValueError(f"Incomplete GAP output\n{result.stdout}")
    certificate = {
        "group": "2.M22", "ground_field_order": 3,
        "gap": versions[1], "ctbllib": versions[2], "blocks": blocks,
        "gap_output": result.stdout.splitlines(),
    }
    output = DATA / "m22_frobenius.json"
    if args.simultaneous:
        rows = re.findall(r"Stabilizer (\w+) \[([^\]]+)\]", result.stdout)
        residues = {label: [int(x) for x in values.split(",")] for label, values in rows}
        if set(residues) != {"W", "U", "eta", "D", "Ddual"}:
            raise ValueError(f"Incomplete stabilizer output\n{result.stdout}")
        action = re.search(r"Outer Brauer row permutation ([^\n]+)", result.stdout)
        if action is None or "".join(action[1].split()) != "(5,6)(15,16)(17,18)":
            raise ValueError("Missing outer character-table permutation")
        certificate["stabilizer_residues_mod_3"] = residues
        certificate["outer_brauer_transpositions"] = [[5, 6], [15, 16], [17, 18]]
        output = DATA / "m22_simultaneous_involutions.json"
    output.write_text(json.dumps(certificate, indent=2) + "\n")
    print(result.stdout, end="")


if __name__ == "__main__":
    main()
