"""Build the standalone HTML visualization of the 7708-dimensional ARC example.

Reads the recorded presentation, witness, connecting-quotient grading and core
Cartan matrix, embeds them into the template, and writes the page.
"""

import argparse
import datetime
import json
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data" / "auslander-reiten-counterexample"
TEMPLATE = Path(__file__).with_name("arc_7708_visual_template.html")
OUTPUT = ROOT / "results" / "auslander-reiten-counterexample" / "arc-7708-visual.html"


def load(name):
    return json.loads((DATA / name).read_text())


def build_data():
    pres = load("arc-explicit-presentation.json")
    wit = load("arc-explicit-witness.json")
    quot = load("arc-connecting-quotient.json")
    core = load("arc-diagonal-core-compact.json")

    assert pres["dimension"] == 7708 and len(pres["arrows"]) == 43
    relations = pres["internal_relations"] + pres["connecting_relations"]
    assert len(relations) == 106
    assert wit["dimension"] == 110 and wit["vertices"] == pres["vertices"]

    grad = [[*v, d] for v, d in zip(quot["graded_vertices"], quot["graded_dimension_vector"])]
    cart_m = Counter()
    for i, j, _, _, d in grad:
        cart_m[i, j] += d
    cartan_m = [[cart_m[i, j] for j in range(4)] for i in range(4)]
    cartan_r = core["cartan"]
    assert sum(map(sum, cartan_m)) == pres["connecting_bimodule_dimension"] == 7328
    assert 2 * sum(map(sum, cartan_r)) + 7328 == 7708

    matrices = [
        {"name": m["name"], "shape": m["shape"], "entries": m["entries"]}
        for m in wit["arrow_matrices"]
        if m["entries"]
    ]
    assert sum(len(m["entries"]) for m in matrices) == wit["nonzero_entries"] == 439

    return {
        "vertices": pres["vertices"],
        "arrows": pres["arrows"],
        "relations": relations,
        "cartanR": cartan_r,
        "cartanM": cartan_m,
        "Mgrad": grad,
        "witness": {"dimvec": wit["dimension_vector"], "matrices": matrices},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    parser.add_argument("--fragment", type=Path, help="also write the page body without a document skeleton")
    args = parser.parse_args()

    data = json.dumps(build_data(), separators=(",", ":"), ensure_ascii=False)
    built = datetime.datetime.now().astimezone().strftime("%Y-%m-%d")
    body = TEMPLATE.read_text().replace("__DATA__", data).replace("__BUILT__", built)

    page = (
        '<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
        "</head>\n<body>\n" + body + "\n</body>\n</html>\n"
    )
    args.output.write_text(page)
    print(f"wrote {args.output} ({len(page)} bytes)")
    if args.fragment:
        args.fragment.write_text(body)
        print(f"wrote {args.fragment}")


if __name__ == "__main__":
    main()
