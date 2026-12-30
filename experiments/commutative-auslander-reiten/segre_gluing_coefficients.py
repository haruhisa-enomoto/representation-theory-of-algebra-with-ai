"""Run the exact Macaulay2 certificate and preserve its native output."""

from datetime import datetime, timezone
import json
from pathlib import Path
import subprocess
import sys


def main() -> None:
    root = Path(__file__).resolve().parents[2]
    program = Path(__file__).with_suffix(".m2").resolve()
    version = subprocess.run(
        ["M2", "--version"], check=True, capture_output=True, text=True
    ).stdout.strip()
    run = subprocess.run(
        ["M2", "--script", str(program)],
        cwd=root,
        capture_output=True,
        text=True,
        check=False,
    )
    if run.returncode:
        sys.stderr.write(run.stdout + run.stderr)
        run.check_returncode()
    facts: dict[str, object] = {}
    for line in run.stdout.splitlines():
        if not line.startswith("CERT "):
            continue
        key, value = line[5:].split("=", 1)
        try:
            facts[key] = json.loads(value)
        except json.JSONDecodeError:
            facts[key] = value
    if facts.get("all_assertions_passed") is not True:
        raise RuntimeError("Native certificate did not reach its final assertion")
    destination = root / "data/commutative-auslander-reiten"
    destination.mkdir(parents=True, exist_ok=True)
    output = destination / "segre-gluing-coefficients.json"
    output.write_text(
        json.dumps(
            {
                "timestamp_utc": datetime.now(timezone.utc).isoformat(),
                "agent": "/root",
                "backend": "Macaulay2",
                "version": version,
                "field": "QQ",
                "program": str(program.relative_to(root)),
                "scope": "Exact finitely presented graded modules; positive-dimensional rings",
                "facts": facts,
            },
            indent=2,
        )
        + "\n"
    )
    log = destination / "segre-gluing-coefficients.log"
    log.write_text(run.stdout + run.stderr)
    print(f"Macaulay2 {version}: all assertions passed")
    print(output.relative_to(root))
    print(log.relative_to(root))


if __name__ == "__main__":
    main()
