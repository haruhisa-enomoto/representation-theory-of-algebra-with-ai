"""Classify every normalized six-vertex table surviving the necessary conditions."""

from __future__ import annotations

import argparse
import gzip
import io
import json
import os
import subprocess
import sys
import tempfile
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from importlib.metadata import version
from pathlib import Path

import qpa

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.rigid_simple_mutations_qpa import OrthogonalExtensionPair, explore_rigid_simple_mutations
from lib.triangular_schurian_table_qpa import table_algebra


EXPECTED_STAGES = [27449, 11513, 8054, 324790, 21363, 8849, 3608]
EXPECTED_OUTCOMES = {"brick_finite": 225, "orthogonal_extension": 387}


def enumerate_tables():
    source = Path(__file__).with_name("enumerate_triangular_rank_six_tables.cpp")
    with tempfile.TemporaryDirectory() as tmp:
        program = Path(tmp) / "tables"
        subprocess.run(["c++", "-std=c++20", "-O3", str(source), "-o", str(program)], check=True)
        lines = subprocess.check_output([str(program)], text=True).splitlines()
    header = lines[0].split()
    if header[:2] != ["#", "stage_counts"] or list(map(int, header[2:])) != EXPECTED_STAGES:
        raise ValueError(f"Unexpected enumeration counts: {lines[0]}")
    tables = [tuple(map(int, line.split())) for line in lines[1:]]
    if len(tables) != 612 or tables != sorted(set(tables)):
        raise ValueError("The enumerator did not return the expected 612 ordered representatives")
    return tables


def represent(scalar):
    if scalar.representative is not None:
        return int(scalar.representative)
    numerator, denominator = int(scalar.numerator), int(scalar.denominator)
    return numerator if denominator == 1 else f"{numerator}/{denominator}"


def module_record(module):
    return {
        "dimension_vector": list(module.dimension_vector),
        "arrow_matrices": [
            [[represent(entry) for entry in row] for row in matrix] for matrix in module.arrow_matrices
        ],
    }


def classify(job):
    characteristic, edge_mask, triangle_mask = job
    field = qpa.Field.prime(characteristic) if characteristic else qpa.Field.rational()
    algebra = table_algebra(field, 6, edge_mask, triangle_mask)
    result = explore_rigid_simple_mutations(algebra)
    record = {
        "rank": 6,
        "field": f"GF({characteristic})" if characteristic else "Q",
        "qpa_rust_version": version("qpa-rust"),
        "edge_mask": edge_mask,
        "triangle_mask": triangle_mask,
    }
    if isinstance(result, OrthogonalExtensionPair):
        record.update(
            classification="orthogonal_extension",
            endpoints=[module_record(result.source), module_record(result.target)],
            ext_dimension=result.ext_dimension,
        )
    else:
        record.update(
            classification="brick_finite",
            heart_count=len(result.states),
            brick_count=len(result.modules),
            modules={i: module_record(m) for i, m in result.modules.items()},
            signed_states=result.states,
            neighbors=result.neighbors,
            local_updates=[[i,j,label] for (i,j),label in sorted(result.updates.items())],
            update_space_dimensions=dict(sorted(result.space_counts.items())),
            shifted_standard_index=result.shifted_standard_index,
        )
    return record


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--field", choices=(0,2), default=2, type=int, help="Choose 0 for Q, 2 for GF(2)")
    parser.add_argument("--workers", default=min(4, os.cpu_count() or 1), type=int)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    if args.workers < 1:
        parser.error("--workers must be positive")
    suffix = "f2" if args.field else "q"
    output = args.output or Path(f"data/brick-semibrick-bicompact/triangular-rank-six-mutations-{suffix}.jsonl.gz")
    output.parent.mkdir(parents=True, exist_ok=True)
    tables = enumerate_tables()
    counts = Counter()
    hearts = 0
    # Publish one complete, sorted set of records, including when multiple workers are used.
    with tempfile.NamedTemporaryFile(dir=output.parent, delete=False) as tmp:
        temporary_name = Path(tmp.name)
    try:
        with temporary_name.open("wb") as raw, gzip.GzipFile(
            filename="", fileobj=raw, mode="wb", compresslevel=3, mtime=0
        ) as packed, io.TextIOWrapper(packed, encoding="utf-8", newline="\n") as stream:
            with ProcessPoolExecutor(max_workers=args.workers) as pool:
                jobs = ((args.field,e,f) for e,f in tables)
                for record in pool.map(classify, jobs):
                    counts[record["classification"]] += 1
                    hearts += record.get("heart_count", 0)
                    stream.write(json.dumps(record, separators=(",", ":")) + "\n")
        if dict(counts) != EXPECTED_OUTCOMES or hearts != 509928:
            raise ValueError(f"Unexpected outcome totals: {counts}, {hearts} hearts")
        temporary_name.replace(output)
    finally:
        temporary_name.unlink(missing_ok=True)
    print(f"{len(tables)} tables, {counts['brick_finite']} finite graphs, {hearts} hearts, "
          f"{counts['orthogonal_extension']} orthogonal extension witnesses")


if __name__ == "__main__":
    main()
