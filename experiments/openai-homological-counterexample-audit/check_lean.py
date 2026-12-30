"""Reproduce the three pinned OpenAI Lean checks in an isolated Lake project.

No OpenAI source is changed. Mathlib is pinned to the upstream manifest.
Run from this repository with uv run; Lake always runs in its own project.
"""

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess


COMMIT = "adc7f1241b42e322a6451854ab7e4b4c146bf78a"
MATHLIB = "d13f23b723b8a846827a245b89c10fc7d3f11612"
TOOLCHAIN = "leanprover/lean4:v4.34.1"
TARGETS = {
    "OAI.Algebra.AuslanderReiten.All": "OAI.ArExplicit.Statement.main",
    "OAI.RingTheory.Tachikawa.Counterexample": "OAI.Tachikawa.main_theorem",
    "OAI.Algebra.Finitistic.Main": "OAI.LittleFinitistic.Main.exists_counterexample",
}


def strip_comments(source):
    """Remove nested Lean block/line comments and strings for a token scan."""
    result, i, depth = [], 0, 0
    while i < len(source):
        if source.startswith("/-", i):
            depth += 1
            i += 2
        elif depth and source.startswith("-/", i):
            depth -= 1
            i += 2
        elif depth:
            result.append("\n" if source[i] == "\n" else " ")
            i += 1
        elif source.startswith("--", i):
            end = source.find("\n", i)
            i = len(source) if end < 0 else end
        elif source[i] == '"':
            i += 1
            while i < len(source) and source[i] != '"':
                i += 2 if source[i] == "\\" else 1
            i += 1
            result.append('""')
        else:
            result.append(source[i])
            i += 1
    assert depth == 0
    return "".join(result)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--source", type=Path, required=True)
    p.add_argument("--workspace", type=Path, required=True)
    p.add_argument("--output-dir", type=Path, required=True)
    p.add_argument("--logs", type=Path, required=True)
    p.add_argument("--inventory-only", action="store_true")
    p.add_argument("--skip-build", action="store_true", help="Check axioms against an already completed build")
    args = p.parse_args()
    source, workspace, results, logs = [x.resolve() for x in (args.source, args.workspace, args.output_dir, args.logs)]
    for directory in (workspace, results, logs):
        directory.mkdir(parents=True, exist_ok=True)
    head = subprocess.check_output(["git", "-C", str(source), "rev-parse", "HEAD"], text=True).strip()
    assert head == COMMIT
    assert not subprocess.check_output(["git", "-C", str(source), "status", "--porcelain"], text=True).strip()
    assert (source / "lean/lean-toolchain").read_text().strip() == TOOLCHAIN
    manifest = json.loads((source / "lean/lake-manifest.json").read_text())
    assert next(x["rev"] for x in manifest["packages"] if x["name"] == "mathlib") == MATHLIB
    (workspace / "lean-toolchain").write_text(TOOLCHAIN + "\n")
    (workspace / "lakefile.toml").write_text(
        'name = "openai_audit"\nversion = "0.1.0"\n\n[[require]]\n'
        'name = "mathlib"\ngit = "https://github.com/leanprover-community/mathlib4.git"\n'
        f'rev = "{MATHLIB}"\n\n[[lean_lib]]\nname = "OAI"\n'
    )
    link = workspace / "OAI"
    if not link.exists():
        link.symlink_to(source / "lean/OAI", target_is_directory=True)
    assert link.resolve() == source / "lean/OAI"
    audit = "\n".join(f"import {target}" for target in TARGETS) + "\n"
    audit += "\n".join(f"#print axioms {theorem}" for theorem in TARGETS.values()) + "\n"
    (workspace / "Audit.lean").write_text(audit)
    inventory, scopes = {}, {}
    for target in TARGETS:
        todo, seen, external = [target], set(), set()
        while todo:
            module = todo.pop()
            if module in seen:
                continue
            seen.add(module)
            path = source / "lean" / (module.replace(".", "/") + ".lean")
            raw = path.read_text()
            code = strip_comments(raw)
            forbidden = re.findall(r"\b(?:sorry|sorryAx|admit|axiom|unsafe|implemented_by|native_decide)\b", code)
            assert not forbidden, (module, forbidden)
            inventory[module] = {"sha256": hashlib.sha256(path.read_bytes()).hexdigest(), "lines": len(raw.splitlines())}
            for line in code.splitlines():
                if re.match(r"^\s*(?:(?:public|private|meta)\s+)?import\b", line):
                    assert re.fullmatch(r"import\s+[\w.]+\s*", line), (module, line)
            for imported in re.findall(r"^import\s+([\w.]+)", code, re.MULTILINE):
                if imported.startswith("OAI."):
                    todo.append(imported)
                else:
                    external.add(imported.split(".")[0])
        assert external <= {"Mathlib", "Lean"}, external
        scopes[target] = {"local_files": len(seen), "lines": sum(inventory[m]["lines"] for m in seen), "external_roots": sorted(external)}
    # ARC definitions match the challenge verbatim; Tachikawa definitions
    # match after whitespace normalization. FDC has an extra variable binder
    # in its definition, checked by the audit's mathematical statement review.
    challenge = source / "lean/ComparatorChallenges"
    arc = (source / "lean/OAI/Algebra/AuslanderReiten/Statement.lean").read_text()
    arc_ch = (challenge / "AuslanderReiten.lean").read_text()
    extra = "namespace ArExplicit.Statement\nuniverse v\n\ntheorem main : FullStatement.{v} := by\n  sorry\n\nend ArExplicit.Statement\n\n"
    assert arc_ch.replace(extra, "") == arc
    norm = lambda s: " ".join(s.split())
    tc = (source / "lean/OAI/RingTheory/Tachikawa/Symmetry.lean").read_text()
    tc_ch = (challenge / "Tachikawa.lean").read_text()
    assert norm(tc.split("abbrev k :=", 1)[1].split("\nend", 1)[0]) == norm(tc_ch.split("abbrev k :=", 1)[1].split("\ntheorem main_theorem", 1)[0])
    report = {"source_commit": COMMIT, "toolchain": TOOLCHAIN, "mathlib_commit": MATHLIB,
              "targets": TARGETS, "dependency_scopes": scopes, "local_source_count": len(inventory),
              "source_token_scan": "pass (not a kernel check)",
              "challenge_match": {"ARC": "identical definitions", "TC2": "identical definitions ignoring whitespace", "FDC": "manual definition and theorem review"},
              "sources": dict(sorted(inventory.items()))}
    (results / "lean-source-inventory.json").write_text(json.dumps(report, indent=2) + "\n")
    print(json.dumps({k: v for k, v in report.items() if k != "sources"}, indent=2), flush=True)
    if args.inventory_only:
        return
    env = dict(os.environ, LEAN_NUM_THREADS="6")
    if not args.skip_build:
        with (logs / "lean-build.log").open("w") as stream:
            for command in (["lake", "update"], ["lake", "build", *TARGETS]):
                subprocess.run(command, cwd=workspace, env=env, stdout=stream, stderr=subprocess.STDOUT, check=True)
    run = subprocess.run(["lake", "env", "lean", "Audit.lean"], cwd=workspace, env=env, capture_output=True, text=True)
    output = run.stdout + run.stderr
    (logs / "lean-axioms.log").write_text(output)
    run.check_returncode()
    axioms = re.findall(r"'([^']+)' depends on axioms: \[([^]]*)\]", output, re.DOTALL)
    assert {name for name, _ in axioms} == set(TARGETS.values()), output
    allowed = {"propext", "Classical.choice", "Quot.sound"}
    for name, values in axioms:
        assert set(x.strip() for x in values.split(",") if x.strip()) <= allowed, (name, values)
    result = {"status": "pass", "checked_at": datetime.now(timezone.utc).isoformat(),
              "source_commit": COMMIT, "toolchain": TOOLCHAIN, "mathlib_commit": MATHLIB,
              "axioms": {name: [x.strip() for x in values.split(",") if x.strip()] for name, values in axioms},
              "audit_lean": audit, "method": "Lean compilation and transitive #print axioms; no Comparator or independent kernel implementation run"}
    (results / "lean-check.json").write_text(json.dumps(result, indent=2) + "\n")
    print(output)


if __name__ == "__main__":
    main()
