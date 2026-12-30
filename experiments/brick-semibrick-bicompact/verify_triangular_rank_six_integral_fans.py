"""Verify integral two-term fan covers for every finite table in the rank-six census."""

import argparse
from concurrent.futures import ProcessPoolExecutor
import gzip
from gzip import GzipFile
from itertools import combinations
import json
from pathlib import Path
import sys
from tempfile import NamedTemporaryFile

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
from lib.integral_two_term_fans import certify_compatible_pairs


DATA = Path("data/brick-semibrick-bicompact")


def multiplication(edge_mask, face_mask):
    edges = [pair for bit, pair in enumerate(combinations(range(6), 2)) if edge_mask >> bit & 1]
    return ({face for bit, face in enumerate(combinations(range(6), 3)) if face_mask >> bit & 1}
            | {(i, i, i) for i in range(6)}
            | {(i, i, j) for i, j in edges}
            | {(i, j, j) for i, j in edges})


def dual_bases_and_facets(dimensions, states):
    normals = np.array([[[a if i > 0 else -a for a in dimensions[str(abs(i))]] for i in state]
                        for state in states], dtype=np.int64)
    # Floating point only suggests an inverse. All acceptance tests use integers.
    guess = np.rint(np.linalg.inv(normals).transpose((0, 2, 1)))
    if not np.isfinite(guess).all() or np.abs(guess).max() >= 2**52:
        raise ValueError("Dual candidates are not integral values representable exactly")
    dual = guess.astype(np.int64)
    bound = 6 * int(np.abs(normals).max()) * int(np.abs(dual).max())
    if bound >= 2**63 or not np.all(normals @ dual.transpose((0, 2, 1)) == np.eye(6, dtype=int)):
        raise ValueError("Exact inversion of the proposed bases failed")
    ordered, inverse = np.unique(dual.reshape((-1, 6)), axis=0, return_inverse=True)
    rays = ordered.tolist()
    cones = inverse.reshape((-1, 6)).tolist()
    facets = {}
    for cone, basis in zip(cones, normals.tolist(), strict=True):
        for j, normal in enumerate(basis):
            face = tuple(sorted(cone[:j] + cone[j + 1:]))
            if face not in facets:
                facets[face] = normal
            else:
                other = facets[face]
                if other is None or sum(a * b for a, b in zip(other, rays[cone[j]], strict=True)) >= 0:
                    raise ValueError("Face lacks a unique neighbor on the opposite side")
                facets[face] = None
    if any(normal is not None for normal in facets.values()):
        raise ValueError("Unmatched facet")
    return rays, cones


def certify(record):
    edge_mask, face_mask, dimensions, states = record
    rays, cones = dual_bases_and_facets(dimensions, states)
    products = multiplication(edge_mask, face_mask)
    salt = 0
    while True:
        seed = edge_mask + face_mask + salt
        certificate = certify_compatible_pairs(rays, cones, products, seed)
        if certificate is not None:
            break
        salt += 1
        if salt > 100:
            raise ValueError(f"No unit-minor certificate found for table {edge_mask}, {face_mask}")
    differentials, minors = certificate
    return {"edge_mask": edge_mask, "face_mask": face_mask, "seed": seed,
            "rays": rays, "differentials": differentials, "cones": cones, "unit_minors": minors}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DATA / "triangular-rank-six-mutations-f2.jsonl.gz")
    parser.add_argument("--output", type=Path, default=DATA / "triangular-rank-six-integral-fans.jsonl.gz")
    parser.add_argument("--workers", type=int, default=4)
    args = parser.parse_args()
    records = read_records(args.input)
    if len(records) != 225 or len({(e, f) for e, f, _, _ in records}) != 225:
        raise ValueError("The full finite list of 225 distinct tables is required")
    counts = [0, 0, 0]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with NamedTemporaryFile(dir=args.output.parent, delete=False) as raw:
        temporary = Path(raw.name)
    try:
        with temporary.open("wb") as raw, GzipFile(filename="", mode="wb", fileobj=raw, mtime=0) as out:
            with ProcessPoolExecutor(args.workers) as pool:
                for result in pool.map(certify, sorted(records)):
                    out.write(json.dumps(result, separators=(",", ":")).encode() + b"\n")
                    for i, key in enumerate(("cones", "rays", "unit_minors")):
                        counts[i] += len(result[key])
        temporary.replace(args.output)
    finally:
        temporary.unlink(missing_ok=True)
    print(f"{len(records)} tables, {counts[0]} cones, {counts[1]} rays counted per table, "
          f"{counts[2]} ordered unit-minor certificates")


def read_records(path):
    finite = []
    table_ids = set()
    with gzip.open(path, "rt") as stream:
        for line in stream:
            row = json.loads(line)
            key = row["edge_mask"], row["triangle_mask"]
            if key in table_ids:
                raise ValueError(f"Duplicate census table {key}")
            table_ids.add(key)
            if row["classification"] == "brick_finite":
                dimensions = {i: data["dimension_vector"] for i, data in row["modules"].items()}
                finite.append((*key, dimensions, row["signed_states"]))
            elif row["classification"] != "orthogonal_extension":
                raise ValueError(f"Unexpected table classification for {key}")
    if len(table_ids) != 612:
        raise ValueError("The complete census of 612 tables is required")
    return finite


if __name__ == "__main__":
    main()
