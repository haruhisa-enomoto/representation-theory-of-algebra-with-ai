"""Certify representation-finite gentle or quadratic-string rank-four g-fans over GF(5).

The string field-transfer lemma extends the certified fans to every
field. The presentation search includes loops and has no length or AR cap.
"""

import argparse
from collections import Counter
from datetime import datetime
from importlib.metadata import version
import json
import hashlib
from pathlib import Path
import platform
import sys
import time

sys.path.insert(0, str(Path(__file__).resolve().parents[2]))

import qpa
from sympy import Matrix
from lib.finite_gentle_presentations import finite_gentle_presentations, finite_quadratic_string_presentations
from lib.finite_type_g_fan_certificate import encode_g_fan, verify_g_fan, ray_module_witnesses
from lib.finite_type_g_fan_qpa import finite_type_g_fan
from lib.g_fan_geometry import block_sizes, canonical, check_geometry
from lib.g_fan_realization_qpa import verify_convex_fan_realization, verify_nonconvexity_witness


def algebra(arrows, relations):
    named = [(i, j, f"a{i}{j}") for i, j in arrows]
    path_algebra = qpa.PathAlgebra(qpa.Field.prime(5), qpa.Quiver(
        [str(i) for i in range(4)], [(str(i), str(j), name) for i, j, name in named]))
    zero = [path_algebra.generator(f"a{i}{j}") * path_algebra.generator(f"a{j}{k}")
            for i, j, k in relations]
    return path_algebra.quotient(zero), named


def nonconvex_witness(fan):
    rays, cones = fan
    for cone in cones:
        normal = tuple(map(int, Matrix([rays[i] for i in cone]).inv() * Matrix.ones(4, 1)))
        for i, ray in enumerate(rays):
            value = sum(x * y for x, y in zip(normal, ray))
            if value > 1:
                return {"cone": cone, "normal": normal, "violating_ray": i, "value": value}
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mode", choices=("generate", "verify", "verify-fans"))
    parser.add_argument("certificate", type=Path)
    parser.add_argument("--family", choices=("gentle", "quadratic-string"), default="gentle")
    parser.add_argument("--min-modules", type=int, default=0, help="Select whole presentations by their proved finite string count")
    parser.add_argument("--max-modules", type=int, help="Select whole presentations; this is not an AR enumeration cap")
    parser.add_argument("--reuse", type=Path, nargs="*", default=[], help="Reuse already verified complete presentation certificates")
    args = parser.parse_args()
    enumerate_scope = finite_gentle_presentations if args.family == "gentle" else finite_quadratic_string_presentations
    scope = json.loads(json.dumps(enumerate_scope(4)))
    assert len(scope["finite"]) == (268 if args.family == "gentle" else 2971)
    if args.family != "gentle" or args.min_modules or args.max_modules is not None:
        scope["selection"] = {"family": args.family, "min_modules": args.min_modules, "max_modules": args.max_modules}
        scope["finite"] = [r for r in scope["finite"] if r["expected_modules"] >= args.min_modules
                           and (args.max_modules is None or r["expected_modules"] <= args.max_modules)]
    start = time.monotonic()
    metadata = {"date": datetime.now().astimezone().isoformat(),
                "command": [sys.executable, *sys.argv], "python": platform.python_version(),
                "engine": "qpa-rust", "engine_version": version("qpa-rust"),
                "field": "GF(5)", "side": "right", "path_product": "left to right",
                "relation_encoding": "zero-based vertex sequences"}
    if args.mode == "generate":
        known = {}
        reused = {}
        for source_path in args.reuse:
            source = json.loads(source_path.read_text())
            verification = json.loads(source_path.with_name(source_path.stem + "-verification.json").read_text())
            assert source["status"] == "complete" and verification["status"] == "verified-computationally"
            assert source["field"] == "GF(5)" and source["side"] == "right"
            reused[str(source_path)] = hashlib.sha256(source_path.read_bytes()).hexdigest()
            for row in source["cases"]:
                known[tuple(map(tuple, row["arrows"])), tuple(map(tuple, row["relations"]))] = source_path, row
        if args.certificate.exists():
            result = json.loads(args.certificate.read_text())
            assert result["presentation_scope"] == scope
            assert result.get("reused_certificates", {}) == reused
        else:
            result = {**metadata, "presentation_scope": scope, "cases": [],
                      "scope": "All selected rank-four representation-finite presentations in the specified quadratic string family, up to vertex permutation and opposite; full GF(5) fans, with field independence supplied by the accompanying proof"}
            if reused:
                result["reused_certificates"] = reused
        classes = {}
        for row in result["cases"]:
            if row["status"] == "convex":
                fan = (tuple(map(tuple, row["rays"])), tuple(map(tuple, row["maximal_cones"])))
                classes[canonical(fan)] = row["fan_class"]

        def checkpoint():
            result["updated"] = datetime.now().astimezone().isoformat()
            temporary = args.certificate.with_suffix(".json.tmp")
            temporary.write_text(json.dumps(result, indent=2) + "\n")
            temporary.replace(args.certificate)

        try:
            for index in range(len(result["cases"]), len(scope["finite"])):
                row = {"index": index, **scope["finite"][index]}
                result.update(status="running", current_case=index)
                checkpoint()
                case_start = time.monotonic()
                saved = known.get((tuple(map(tuple, row["arrows"])), tuple(map(tuple, row["relations"]))))
                if saved:
                    source_path, prior = saved
                    for key in ("modules", "tau_hom_dimensions", "rigid_module_indices", "module_g_vectors",
                                "rays", "maximal_cones", "algebra_dimension"):
                        row[key] = prior[key]
                    row["reused_from"] = {"certificate": str(source_path), "case": prior["index"]}
                    fan = tuple(map(tuple, row["rays"])), tuple(map(tuple, row["maximal_cones"]))
                else:
                    a, named = algebra(row["arrows"], row["relations"])
                    fan_result = finite_type_g_fan(a)
                    row.update(encode_g_fan(fan_result, named))
                    row["algebra_dimension"] = int(a.dimension())
                    fan = fan_result.fan
                assert len(row["modules"]) == row["expected_modules"]
                witness = nonconvex_witness(fan)
                if witness:
                    row.update(status="nonconvex", nonconvex_witness=witness)
                else:
                    key = canonical(fan)
                    classes.setdefault(key, len(classes) + 1)
                    row.update(status="convex", fan_class=classes[key],
                               block_sizes=block_sizes(fan),
                               mutation_coefficients=check_geometry(fan))
                row["elapsed_seconds"] = time.monotonic() - case_start
                result["cases"].append(row)
                checkpoint()
                print(json.dumps({"case": index, "status": row["status"],
                                  "modules": len(row["modules"]), "classes": len(classes),
                                  "seconds": row["elapsed_seconds"]}), flush=True)
        except Exception as error:
            result.update(status="failed", error=f"{type(error).__name__}: {error}")
            checkpoint()
            raise
        result.update(status="complete", current_case=None, convex_fan_classes=len(classes),
                      status_counts=dict(Counter(r["status"] for r in result["cases"])),
                      elapsed_seconds=time.monotonic() - start)
        result.pop("error", None)
        checkpoint()
        print(json.dumps({k: v for k, v in result.items() if k not in ("cases", "presentation_scope")}, indent=2))
    else:
        result = json.loads(args.certificate.read_text())
        assert result["status"] == "complete" and result["presentation_scope"] == scope
        assert len(result["cases"]) == len(scope["finite"])
        classes = {}
        for index, row in enumerate(result["cases"]):
            assert row["index"] == index
            assert all(row[k] == v for k, v in scope["finite"][index].items())
            assert len(row["modules"]) == row["expected_modules"]
            a, _ = algebra(row["arrows"], row["relations"])
            assert int(a.dimension()) == row["algebra_dimension"]
            if args.mode == "verify-fans":
                fan = tuple(map(tuple, row["rays"])), tuple(map(tuple, row["maximal_cones"]))
                if row["status"] == "convex":
                    verify_convex_fan_realization(a, fan, ray_module_witnesses(row))
                else:
                    required = set(row["nonconvex_witness"]["cone"]) | {row["nonconvex_witness"]["violating_ray"]}
                    verify_nonconvexity_witness(a, fan, row["nonconvex_witness"], ray_module_witnesses(row, required))
            else:
                fan = verify_g_fan(a, row)
            if row["status"] == "convex":
                assert check_geometry(fan) == row["mutation_coefficients"]
                assert list(block_sizes(fan)) == row["block_sizes"]
                key = canonical(fan)
                classes.setdefault(key, row["fan_class"])
                assert classes[key] == row["fan_class"]
            else:
                assert row["status"] == "nonconvex"
                witness = row["nonconvex_witness"]
                assert tuple(witness["cone"]) in fan[1]
                assert all(sum(x * y for x, y in zip(witness["normal"], fan[0][i])) == 1 for i in witness["cone"])
                assert sum(x * y for x, y in zip(witness["normal"], fan[0][witness["violating_ray"]])) == witness["value"] > 1
            print(json.dumps({"verified_case": index}), flush=True)
        assert len(classes) == result["convex_fan_classes"]
        assert set(classes.values()) == set(range(1, len(classes) + 1))
        verification = {**metadata, "status": "verified-computationally",
                        "scope": "Every saved algebra and complete AR module catalog, independently counted strings, tau-Hom matrix, g-vector, complete fan, convexity decision, and fan-equivalence class",
                        "certificate": str(args.certificate), "verified_presentations": len(result["cases"]),
                        "convex_classes": len(classes), "elapsed_seconds": time.monotonic() - start}
        if args.mode == "verify-fans":
            verification["scope"] = "Every selected presentation: complete convex fans certified by module witnesses and exact coverage; nonconvexity certified by an actual maximal g-simplex and a violating g-ray; no audit of the other saved AR modules or nonconvex fan cones"
        args.certificate.with_name(args.certificate.stem + "-verification.json").write_text(json.dumps(verification, indent=2) + "\n")
        print(json.dumps(verification, indent=2))


if __name__ == "__main__":
    main()
