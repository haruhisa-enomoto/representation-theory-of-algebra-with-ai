"""A coefficient-independent bar test from the full host's simple Betti numbers."""

import sys
import json
from pathlib import Path

import numpy as np


def extract_dimensions(manifest):
    host = manifest["hosts"]["Y"]
    names = host["simple_order"]
    max_degree = host["global_dimension"]
    ext = np.zeros((max_degree + 1, len(names), len(names)), dtype=np.int64)
    for record in host["resolutions"]:
        source = names.index(record["target"])
        for row in record["steps"]:
            for endpoint in row["projectives"]:
                ext[row["degree"], source, names.index(endpoint)] += 1
    return names, ext


def certified_cycle(names, ext, mask):
    omitted = [i for i in range(len(names)) if not (mask >> i) & 1]
    layer = ext[:, omitted, :][:, :, omitted]
    weight = layer[1:]
    max_weight = len(weight) - 2
    cap = 1 + int(layer.max())

    # Minimal products landing in degree d use at least two inputs and total
    # weight d-2. Capped Kleene iteration also handles Ext1 paths of weight 0.
    longer = np.zeros_like(weight)
    while True:
        updated = np.zeros_like(longer)
        for total in range(max_weight + 1):
            for first in range(total + 1):
                updated[total] += (longer[first] + weight[first]) @ weight[
                    total - first
                ]
        np.minimum(updated, cap, out=updated)
        if np.array_equal(updated, longer):
            break
        longer = updated

    size = len(omitted)
    edges = {i: [] for i in range(size)}
    for i in range(size):
        for j in range(size):
            for degree in range(1, len(layer)):
                possible_inputs = longer[degree - 2, i, j] if degree >= 2 else 0
                closed = int(layer[degree, i, j] - possible_inputs)
                if closed > 0:
                    edges[i].append((i, j, degree - 1, closed))

    def unobstructed(path):
        if not any(edge[2] for edge in path):
            return False
        for start in range(len(path)):
            total = path[start][2]
            length = 1
            while total + 2 < len(layer):
                edge = path[(start + length) % len(path)]
                total += edge[2]
                length += 1
                if total + 2 < len(layer) and layer[total + 2, path[start][0], edge[1]]:
                    return False
        return True

    for start in range(size):
        queue = [(start, [], {start})]
        while queue:
            last, path, visited = queue.pop()
            for edge in edges[last]:
                endpoint = edge[1]
                new_path = path + [edge]
                if endpoint == start and unobstructed(new_path):
                    return [
                        (names[omitted[i]], names[omitted[j]], w + 1, q)
                        for i, j, w, q in new_path
                    ]
                if endpoint > start and endpoint not in visited:
                    queue.append((endpoint, new_path, visited | {endpoint}))
    return []


def main():
    manifest, screens = (json.loads(Path(v).read_text()) for v in sys.argv[1:])
    names, ext = extract_dimensions(manifest)
    assert names == screens["labels"]
    masks = screens["arithmetic_masks"]
    results = {
        mask: witness
        for mask in masks
        if (witness := certified_cycle(names, ext, mask))
    }
    assert len(masks) == 253 and len(results) == 119
    for mask in (26875, 59899, 63739):
        cycle = results[mask]
        assert sum(d - 1 for _, _, d, _ in cycle) == 4
        assert np.prod([q for _, _, _, q in cycle]) >= 2
    print(
        json.dumps(
            {
                "input_masks": len(masks),
                "certified": len(results),
                "witnesses": results,
            },
            indent=2,
        )
    )


if __name__ == "__main__":
    main()
