"""Check the rational transfer construction with one or two new sinks."""

import argparse
import hashlib
import json
import platform
from importlib.metadata import version
from pathlib import Path

import qpa


ROOT = Path(__file__).resolve().parents[2]
DATA = ROOT / "data/gorenstein-symmetry-counterexample"


def build(source, count):
    field = qpa.Field.rational()
    sinks = [f"s{i + 1}" for i in range(count)]
    arrows = ([("1", "2", f"a{i}") for i in range(1, 5)]
              + [("2", "3", f"b{i}") for i in range(1, 6)]
              + [("h", "2", "u"), ("h", "2", "v")]
              + [("2", sink, f"t{i + 1}") for i, sink in enumerate(sinks)])
    path = qpa.PathAlgebra(field, qpa.Quiver(["1", "2", "3", "h", *sinks], arrows))
    arrow = path.generator
    relations = []
    for row in source["relations"]:
        terms = [(arrow(f"a{i}") * arrow(f"b{j}")).scale_left(field.element(c))
                 for c, j, i in row]
        relation = terms[0]
        for term in terms[1:]:
            relation = relation + term
        relations.append(relation)
    relations.append(arrow("u") * arrow("b1") + arrow("v") * arrow("b3"))
    for i in range(count):
        t = arrow(f"t{i + 1}")
        relations.extend([arrow("a1") * t - (arrow("a2") * t).scale_left(field.element(3)),
                          arrow("a3") * t])
    algebra = path.quotient(relations)
    raw = source["modules"]["G"]
    matrices = [(f"{prefix}{i}", [list(col) for col in zip(*matrix)])
                for prefix in ("a", "b") for i, matrix in enumerate(raw[prefix], 1)]
    last = algebra.module_from_integer_matrices([1, 2, 4, 0] + [0] * count, matrices)
    return algebra, last


def ext_dimensions(source, target):
    return [source.hom_dimension_to(target), source.ext1_dimension(target),
            source.nth_syzygy(1).ext1_dimension(target)]


def shifted_serre(source):
    resolution = source.projective_resolution()
    second = resolution.differential(2).nakayama()
    first = resolution.differential(1).nakayama()
    assert first.cokernel().is_zero and second.compose(first).is_zero
    assert second.image_module().dimension_vector == first.kernel().dimension_vector
    return second.kernel()


def verify(source, count):
    algebra, last = build(source, count)
    simples = algebra.simple_modules()
    assert all(s.projective_resolution().object(3).is_zero for s in simples)
    head = simples[3]
    sinks = simples[4:]
    injectives = algebra.indecomposable_injectives()[4:]
    first_quotient = shifted_serre(head)
    assert first_quotient.dimension_vector == [5, 3, 1, 6] + [0] * count
    assert all(s.projective_resolution().object(1).is_zero for s in sinks)
    labels = ["H"] + [f"S{i + 1}" for i in range(count)]
    exceptional = [head, *sinks]
    quotients = [first_quotient, *injectives]
    groups = {}

    def check(label, x, y, expected):
        result = ext_dimensions(x, y)
        assert result == expected, (label, result, expected)
        groups[label] = result

    zero = [0, 0, 0]
    check("L,L", last, last, [1, 0, 0])
    for i, (label, obj) in enumerate(zip(labels, exceptional)):
        check(f"L,{label}", last, obj, zero)
        check(f"{label},L", obj, last, zero)
        for j, other in enumerate(exceptional):
            check(f"{label},{labels[j]}", obj, other, [int(i == j), 0, 0])
            unit = [0, 0, 1] if i == 0 else [1, 0, 0]
            check(f"{label},P{j}", obj, quotients[j], unit if i == j else zero)
        check(f"L,P{i}", last, quotients[i], zero)
        check(f"P{i},L", quotients[i], last, [0, 0, 55 if i == 0 else 24])

    middles = []
    for i, simple in enumerate(sinks):
        quotient = quotients[i]
        ext = quotient.ext1(simple)
        assert ext.dimension == 1
        pushout = ext.syzygy_inclusion.push_out_with(ext.basis[0])
        assert pushout is not None
        middle = pushout[0].range
        assert middle.dimension_vector == [
            x + y for x, y in zip(quotient.dimension_vector, simple.dimension_vector)]
        check(f"L,Z{i + 1}", last, middle, zero)
        middles.append(middle.dimension_vector)

    old = int(algebra.dimension())
    coefficient = last.dimension + sum(q.dimension for q in quotients[:-1])
    open_dimension = 2 * (old + count + 1 + coefficient)
    assert old == 37 + 6 * count and open_dimension == 108 + 26 * count
    closed_dimension = open_dimension + 2 * (1 + injectives[-1].dimension)
    assert closed_dimension == open_dimension + 14
    return {"sinks": count, "base_dimension": old, "max_simple_pd_at_most": 2,
            "orbit_module_dimensions": [obj.dimension_vector for obj in exceptional],
            "quotient_dimensions": [q.dimension_vector for q in quotients],
            "nonsplit_middle_dimensions": middles,
            "nonsplit_extension_space_dimensions": [1] * count,
            "ext_dimensions_0_1_2": groups, "open_chain_dimension": open_dimension,
            "closed_chain_dimension": closed_dimension}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=DATA / "liu_shen_phantom_seed_maps.json")
    parser.add_argument("--output", type=Path, default=DATA / "delayed-kernel-transfer.json")
    args = parser.parse_args()
    source_bytes = args.source.read_bytes()
    source = json.loads(source_bytes)
    results = [verify(source, count) for count in (1, 2)]
    certificate = {
        "field": "Q", "convention": "QPA right rows over the opposite of the left algebra",
        "python": platform.python_version(), "qpa_rust": version("qpa-rust"),
        "source_sha256": hashlib.sha256(source_bytes).hexdigest(),
        "verifier_sha256": hashlib.sha256(Path(__file__).read_bytes()).hexdigest(),
        "cases": results}
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(certificate, indent=2) + "\n")
    print(args.output)


if __name__ == "__main__":
    main()
