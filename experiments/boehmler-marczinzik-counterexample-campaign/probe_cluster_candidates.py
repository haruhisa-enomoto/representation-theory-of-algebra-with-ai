#!/usr/bin/env python3
"""Probe cluster-tilting candidates derived from arXiv:2608.09701v1."""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
import re
import tomllib
from pathlib import Path

import qpa


DEFAULT_SOURCE = Path(
    "references/items/arxiv/2608.09701v1/source/Mainfilenew_revised_1_.tex"
)
DEFAULT_OUTPUT = Path(
    "data/boehmler-marczinzik-counterexample-campaign/cluster-candidate-probes.json"
)
EXPECTED_SOURCE_TEX_SHA256 = (
    "f392d335883016ee8ea07323a5ad867167f03fca82b3fc4454c313baf8e4ee3f"
)


def qpa_version() -> str:
    root = Path(qpa.__file__).resolve().parents[2]
    metadata = tomllib.loads((root / "pyproject.toml").read_text(encoding="utf-8"))
    return metadata["project"]["version"]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "candidate",
        choices=(
            "section2-direct",
            "section3-direct",
            "section2-tau2",
            "section2-pair-deletions",
            "section2-single-deletions",
        ),
    )
    parser.add_argument("--prime", type=int, default=101)
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    return parser.parse_args()


def one_vertex_path_algebra(field: qpa.Field, names: list[str]):
    quiver = qpa.Quiver(["v"], [("v", "v", name) for name in names])
    path_algebra = qpa.PathAlgebra(field, quiver)
    generators = {name: path_algebra.generator(name) for name in names}
    return path_algebra, generators


def magma_expressions(block: str, generators: dict[str, object]) -> list[object]:
    block = re.sub(r"//[^\n]*", "", block)
    pieces = [piece.strip() for piece in block.split(",") if piece.strip()]
    values = []
    for piece in pieces:
        piece = re.sub(r"\b([A-Za-z]\w*)\^2\b", r"\1*\1", piece)
        piece = re.sub(
            r"\b2\*([A-Za-z]\w*)\*\1\b",
            r"(\1*\1+\1*\1)",
            piece,
        )
        values.append(eval(piece, {"__builtins__": {}}, generators))
    return values


def build_section2(source: str, prime: int = 101):
    match = re.search(r"rel := rel cat \[(.*?)\n\];", source, re.DOTALL)
    assert match is not None
    path_algebra, generators = one_vertex_path_algebra(
        qpa.Field.prime(prime),
        [f"{letter}{index}" for index in range(1, 10) for letter in ("x", "y")],
    )
    values = list(generators.values())
    relations = [
        values[j] * values[i] - values[i] * values[j]
        for i in range(17)
        for j in range(i + 1, 18)
    ]
    relations.extend(magma_expressions(match.group(1), generators))
    assert len(relations) == 297
    return path_algebra.quotient(relations)


def build_section2_deleting_generators(
    source: str, prime: int, deleted: set[str]
):
    match = re.search(r"rel := rel cat \[(.*?)\n\];", source, re.DOTALL)
    assert match is not None
    all_names = [
        f"{letter}{index}" for index in range(1, 10) for letter in ("x", "y")
    ]
    assert deleted and deleted < set(all_names)
    remaining_names = [name for name in all_names if name not in deleted]
    path_algebra, remaining = one_vertex_path_algebra(
        qpa.Field.prime(prime), remaining_names
    )
    generators = {
        name: path_algebra.zero() if name in deleted else remaining[name]
        for name in all_names
    }
    values = list(remaining.values())
    relations = [
        values[j] * values[i] - values[i] * values[j]
        for i in range(len(values) - 1)
        for j in range(i + 1, len(values))
    ]
    relations.extend(magma_expressions(match.group(1), generators))
    return path_algebra.quotient(relations)


def build_section2_pair_deletion(source: str, prime: int, pair: int):
    assert 1 <= pair <= 9
    return build_section2_deleting_generators(
        source, prime, {f"x{pair}", f"y{pair}"}
    )


def section3_supports(source: str) -> list[list[int]]:
    match = re.search(r"supports := \[(.*?)\n\];", source, re.DOTALL)
    assert match is not None
    supports = eval("[" + match.group(1) + "]", {"__builtins__": {}}, {})
    assert len(supports) == 91
    return supports


def section3_module_supports(source: str) -> dict[str, list[int]]:
    supports = {
        label: [int(index) for index in indices.split(",")]
        for label, indices in re.findall(
            r"\b([ab][123]) := lin\(\[([0-9,]+)\]\);", source
        )
    }
    assert len(supports) == 6
    return supports


def build_section3(source: str):
    path_algebra, generators = one_vertex_path_algebra(
        qpa.Field.prime(2), [f"x{index}" for index in range(1, 15)]
    )
    values = list(generators.values())
    relations = [
        values[j] * values[i] - values[i] * values[j]
        for i in range(13)
        for j in range(i + 1, 14)
    ]
    pairs = [(i, j) for i in range(1, 14) for j in range(i, 14)]
    for (i, j), support in zip(pairs, section3_supports(source), strict=True):
        linear = path_algebra.zero()
        for index in support:
            linear = linear + generators[f"x{index}"]
        relations.append(values[i] * values[j] + generators["x1"] * linear)
    assert len(relations) == 182
    return path_algebra.quotient(relations)


def build_section3_module(algebra, source: str):
    regular = algebra.indecomposable_projectives()[0]
    free_module = qpa.MatrixModule.direct_sum([regular, regular])
    assert free_module is not None
    inclusions = free_module.direct_sum_inclusions()
    generator = regular.minimal_generating_set()[0]
    free = [inclusion.image(generator) for inclusion in inclusions]

    def linear(indices: list[int]):
        result = algebra.zero()
        for index in indices:
            result = result + algebra.generator(f"x{index}")
        return result

    supports = section3_module_supports(source)
    images = [
        free[0].act_by_quotient_element(linear(supports[f"a{index}"]))
        + free[1].act_by_quotient_element(linear(supports[f"b{index}"]))
        for index in range(1, 4)
    ]
    return regular, free_module.subrepresentation_inclusion(images).cokernel()


def exact_quiver(modules: list[object]) -> dict[str, object]:
    # QPA computes radical/radical-square, hence the quiver, before the
    # bounded path-relation search.  Bound 1 therefore leaves the quiver exact.
    converted = qpa.MatrixModule.endomorphism_as_quiver_algebra_of_basic(modules, 1)
    arrows = [list(arrow) for arrow in converted.quiver.arrows]
    loops = [arrow for arrow in arrows if arrow[0] == arrow[1]]
    return {
        "arrows": arrows,
        "arrow_count": len(arrows),
        "loops": loops,
        "loop_count": len(loops),
        "quiver_is_exact": True,
        "relation_search_bound": converted.search_bound,
        "relations_may_be_incomplete": converted.relations_may_be_incomplete,
    }


def section2_direct(source: str, prime: int) -> dict[str, object]:
    algebra = build_section2(source, prime)
    assert algebra.dimension() == "48"
    regular = algebra.indecomposable_projectives()[0]
    dual = algebra.indecomposable_injectives()[0]
    assert dual.dimension == 48
    assert (
        qpa.QuiverAlgebra.from_quotient_algebra(algebra).is_selfinjective_algebra()
        is False
    )
    assert dual.ext1(regular).dimension == 0
    generator = qpa.MatrixModule.direct_sum([regular, dual])
    assert generator is not None
    summands = [regular, dual]
    cartan = [
        [len(source.hom_basis_to(target)) for target in summands]
        for source in summands
    ]
    determinant = cartan[0][0] * cartan[1][1] - cartan[0][1] * cartan[1][0]
    endomorphism_dimension = generator.endomorphism_algebra().dimension
    assert sum(sum(row) for row in cartan) == endomorphism_dimension == 193
    assert determinant == -48
    return {
        "candidate": "section2-direct",
        "coefficient_field": f"GF({prime})",
        "module_side": "right",
        "algebra_dimension": 48,
        "dual_dimension": 48,
        "selfinjective": False,
        "ext1_DR_R": 0,
        "endomorphism_algebra_dimension": endomorphism_dimension,
        "endomorphism_cartan_matrix": cartan,
        "endomorphism_cartan_determinant": determinant,
        "finite_global_dimension_ruled_out_by_nonunimodular_cartan_matrix": True,
    }


def section3_direct(source: str) -> dict[str, object]:
    algebra = build_section3(source)
    assert algebra.dimension() == "30"
    regular, module = build_section3_module(algebra, source)
    assert module.dimension == 31
    omega1 = module.first_syzygy()
    omega2 = omega1.first_syzygy()
    ext = [
        module.ext1(module).dimension,
        omega1.ext1(module).dimension,
        omega2.ext1(module).dimension,
    ]
    assert ext == [0, 0, 404]
    generator = qpa.MatrixModule.direct_sum([regular, module])
    assert generator is not None
    quiver = exact_quiver([regular, module])
    assert quiver["loop_count"] > 0
    return {
        "candidate": "section3-direct",
        "coefficient_field": "GF(2)",
        "module_side": "right",
        "algebra_dimension": 30,
        "module_dimension": 31,
        "self_ext_dimensions_1_to_3": ext,
        "endomorphism_algebra_dimension": generator.endomorphism_algebra().dimension,
        "endomorphism_quiver": quiver,
        "finite_global_dimension_ruled_out_by_loop": True,
    }


def section2_tau2_first_dimension(source: str, prime: int) -> dict[str, object]:
    algebra = build_section2(source, prime)
    regular = algebra.indecomposable_projectives()[0]
    dual = algebra.indecomposable_injectives()[0]
    omega1 = dual.first_syzygy()
    omega2 = omega1.first_syzygy()
    beta0 = len(omega1.minimal_generating_set())
    beta1 = len(omega2.minimal_generating_set())
    hom_dimension = len(omega1.hom_basis_to(regular))
    tau2_dimension = regular.dimension * (beta1 - beta0) + hom_dimension
    return {
        "candidate": "section2-tau2-first-dimension",
        "coefficient_field": f"GF({prime})",
        "module_side": "right",
        "algebra_dimension": int(algebra.dimension()),
        "dual_dimension": dual.dimension,
        "omega_DR_dimension": omega1.dimension,
        "omega2_DR_dimension": omega2.dimension,
        "beta0_omega_DR": beta0,
        "beta1_omega_DR": beta1,
        "hom_omega_DR_to_R_dimension": hom_dimension,
        "tau2_DR_dimension": tau2_dimension,
        "tau2_DR_cannot_be_regular_by_dimension": tau2_dimension
        != regular.dimension,
    }


def section2_pair_deletion(source: str, prime: int, pair: int) -> dict[str, object]:
    algebra = build_section2_pair_deletion(source, prime, pair)
    dimension = int(algebra.dimension())
    regular = algebra.indecomposable_projectives()[0]
    dual = algebra.indecomposable_injectives()[0]
    radical_series = [sum(layer) for layer in regular.radical_series()]
    socle_dimension = regular.socle().dimension
    selfinjective = qpa.QuiverAlgebra.from_quotient_algebra(
        algebra
    ).is_selfinjective_algebra()
    omega1 = dual.first_syzygy()
    hom_omega_to_regular = len(omega1.hom_basis_to(regular))
    hom_dual_to_regular = len(dual.hom_basis_to(regular))
    projective_cover_hom_dimension = dimension * socle_dimension
    ext1 = (
        hom_omega_to_regular
        - projective_cover_hom_dimension
        + hom_dual_to_regular
    )
    result: dict[str, object] = {
        "deleted_pair": pair,
        "deleted_generators": [f"x{pair}", f"y{pair}"],
        "coefficient_field": f"GF({prime})",
        "module_side": "right",
        "algebra_dimension": dimension,
        "radical_series_dimensions": radical_series,
        "socle_dimension": socle_dimension,
        "selfinjective": selfinjective,
        "ext1_DR_R": ext1,
        "ext1_dimension_formula": {
            "hom_omega_DR_to_R": hom_omega_to_regular,
            "hom_projective_cover_to_R": projective_cover_hom_dimension,
            "hom_DR_to_R": hom_dual_to_regular,
        },
    }
    if ext1 == 0 and selfinjective is False:
        omega2 = omega1.first_syzygy()
        beta0 = len(omega1.minimal_generating_set())
        beta1 = len(omega2.minimal_generating_set())
        hom_dimension = len(omega1.hom_basis_to(regular))
        tau2_dimension = dimension * (beta1 - beta0) + hom_dimension
        result["tau2"] = {
            "omega_DR_dimension": omega1.dimension,
            "omega2_DR_dimension": omega2.dimension,
            "beta0_omega_DR": beta0,
            "beta1_omega_DR": beta1,
            "hom_omega_DR_to_R_dimension": hom_dimension,
            "tau2_DR_dimension": tau2_dimension,
        }
    return result


def section2_single_deletion(
    source: str, prime: int, generator: str, position: int
) -> dict[str, object]:
    algebra = build_section2_deleting_generators(source, prime, {generator})
    dimension = int(algebra.dimension())
    regular = algebra.indecomposable_projectives()[0]
    dual = algebra.indecomposable_injectives()[0]
    radical_series = [sum(layer) for layer in regular.radical_series()]
    socle_dimension = regular.socle().dimension
    selfinjective = qpa.QuiverAlgebra.from_quotient_algebra(
        algebra
    ).is_selfinjective_algebra()
    omega1 = dual.first_syzygy()
    hom_omega_to_regular = len(omega1.hom_basis_to(regular))
    hom_dual_to_regular = len(dual.hom_basis_to(regular))
    projective_cover_hom_dimension = dimension * socle_dimension
    ext1 = (
        hom_omega_to_regular
        - projective_cover_hom_dimension
        + hom_dual_to_regular
    )
    result: dict[str, object] = {
        "position": position,
        "deleted_generator": generator,
        "coefficient_field": f"GF({prime})",
        "module_side": "right",
        "algebra_dimension": dimension,
        "radical_series_dimensions": radical_series,
        "socle_dimension": socle_dimension,
        "selfinjective": selfinjective,
        "ext1_DR_R": ext1,
        "ext1_dimension_formula": {
            "hom_omega_DR_to_R": hom_omega_to_regular,
            "hom_projective_cover_to_R": projective_cover_hom_dimension,
            "hom_DR_to_R": hom_dual_to_regular,
        },
    }
    if ext1 == 0 and selfinjective is False:
        omega2 = omega1.first_syzygy()
        beta0 = len(omega1.minimal_generating_set())
        beta1 = len(omega2.minimal_generating_set())
        hom_dimension = hom_omega_to_regular
        tau2_dimension = dimension * (beta1 - beta0) + hom_dimension
        result["tau2"] = {
            "omega_DR_dimension": omega1.dimension,
            "omega2_DR_dimension": omega2.dimension,
            "beta0_omega_DR": beta0,
            "beta1_omega_DR": beta1,
            "hom_omega_DR_to_R_dimension": hom_dimension,
            "tau2_DR_dimension": tau2_dimension,
        }
    return result


def checkpoint_pair_deletions(
    args: argparse.Namespace,
    source_sha256: str,
    source: str,
) -> dict[str, object]:
    def current_payload() -> dict[str, object]:
        return {
            "source": {
                "arxiv_id": "2608.09701v1",
                "tex_path": str(args.source),
                "tex_sha256": source_sha256,
            },
            "software": {
                "python": platform.python_version(),
                "qpa": qpa_version(),
            },
            "result": {
                "candidate": "section2-pair-deletions",
                "coefficient_field": f"GF({args.prime})",
                "module_side": "right",
                "complete": len(rows) == 9,
                "cases": rows,
            },
        }

    rows: list[dict[str, object]] = []
    if args.output.exists():
        try:
            previous = json.loads(args.output.read_text(encoding="utf-8"))
            if (
                previous.get("source", {}).get("tex_sha256") == source_sha256
                and previous.get("result", {}).get("candidate")
                == "section2-pair-deletions"
                and previous.get("result", {}).get("coefficient_field")
                == f"GF({args.prime})"
            ):
                rows = previous["result"].get("cases", [])
        except (json.JSONDecodeError, KeyError, TypeError):
            rows = []
    completed = {
        int(row["deleted_pair"])
        for row in rows
        if "ext1_dimension_formula" in row
    }
    for pair in range(1, 10):
        if pair in completed:
            continue
        print(f"starting deleted pair {pair}/9", flush=True)
        row = section2_pair_deletion(source, args.prime, pair)
        rows = [
            previous
            for previous in rows
            if int(previous["deleted_pair"]) != pair
        ]
        rows.append(row)
        rows.sort(key=lambda item: int(item["deleted_pair"]))
        payload = current_payload()
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
        print(
            "finished deleted pair "
            f"{pair}: dim={row['algebra_dimension']}, "
            f"socle={row['socle_dimension']}, Ext1={row['ext1_DR_R']}",
            flush=True,
        )
    return current_payload()


def checkpoint_single_deletions(
    args: argparse.Namespace,
    source_sha256: str,
    source: str,
) -> dict[str, object]:
    rows: list[dict[str, object]] = []
    if args.output.exists():
        try:
            previous = json.loads(args.output.read_text(encoding="utf-8"))
            if (
                previous.get("source", {}).get("tex_sha256") == source_sha256
                and previous.get("result", {}).get("candidate")
                == "section2-single-deletions"
                and previous.get("result", {}).get("coefficient_field")
                == f"GF({args.prime})"
            ):
                rows = previous["result"].get("cases", [])
        except (json.JSONDecodeError, KeyError, TypeError):
            rows = []

    names = [
        f"{letter}{index}" for index in range(1, 10) for letter in ("x", "y")
    ]

    def current_payload() -> dict[str, object]:
        return {
            "source": {
                "arxiv_id": "2608.09701v1",
                "tex_path": str(args.source),
                "tex_sha256": source_sha256,
            },
            "software": {
                "python": platform.python_version(),
                "qpa": qpa_version(),
            },
            "result": {
                "candidate": "section2-single-deletions",
                "coefficient_field": f"GF({args.prime})",
                "module_side": "right",
                "complete": len(rows) == len(names),
                "cases": rows,
            },
        }

    completed = {str(row["deleted_generator"]) for row in rows}
    for position, generator in enumerate(names, start=1):
        if generator in completed:
            continue
        print(
            f"starting deleted generator {position}/{len(names)}: {generator}",
            flush=True,
        )
        row = section2_single_deletion(source, args.prime, generator, position)
        rows.append(row)
        rows.sort(key=lambda item: int(item["position"]))
        payload = current_payload()
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
        print(
            "finished deleted generator "
            f"{generator}: dim={row['algebra_dimension']}, "
            f"socle={row['socle_dimension']}, Ext1={row['ext1_DR_R']}",
            flush=True,
        )
    return current_payload()


def main() -> None:
    args = parse_args()
    source_bytes = args.source.read_bytes()
    source_sha256 = hashlib.sha256(source_bytes).hexdigest()
    assert source_sha256 == EXPECTED_SOURCE_TEX_SHA256
    source = source_bytes.decode("latin-1")
    if args.candidate == "section2-pair-deletions":
        payload = checkpoint_pair_deletions(args, source_sha256, source)
        print(json.dumps(payload, indent=2))
        return
    if args.candidate == "section2-single-deletions":
        payload = checkpoint_single_deletions(args, source_sha256, source)
        print(json.dumps(payload, indent=2))
        return
    if args.candidate == "section2-direct":
        result = section2_direct(source, args.prime)
    elif args.candidate == "section3-direct":
        result = section3_direct(source)
    else:
        result = section2_tau2_first_dimension(source, args.prime)
    payload = {
        "source": {
            "arxiv_id": "2608.09701v1",
            "tex_path": str(args.source),
            "tex_sha256": source_sha256,
        },
        "software": {
            "python": platform.python_version(),
            "qpa": qpa_version(),
        },
        "result": result,
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(payload, indent=2))


if __name__ == "__main__":
    main()
