"""Verify the fixed commutative-algebra certificate in the Booth construction.

This invokes Singular's local standard-basis implementation over Q. Python
only validates/serializes the fixed inputs and orchestrates the maintained CAS.
It does not implement a finite-dimensional algebra or a module engine.

The certificate concerns two 2x2 matrix products, the 49-dimensional Jacobian
algebra, and one Hessian-image nonmembership. The transcendental-parameter and
dg-category conclusions are supplied by the accompanying mathematical proof.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import platform
import shutil
import subprocess
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]
DEFAULT_CERTIFICATE = ROOT / "data/homological-implications/booth-marked-periodicity/certificate.json"
SINGULAR_SOURCE = r"""ring r=0,(x,y),ds;
poly f=x^8+y^8+x^5*y^4+x^3*y^6;
poly a=x^7+x^4*y^4+x^2*y^6;
poly b=y^7;
matrix phi[2][2]=x,y,-b,a;
matrix psi[2][2]=a,-y,b,x;
matrix eye[2][2]=1,0,0,1;
print("BOOTH|factorization_left|"+string(phi*psi==f*eye));
print("BOOTH|factorization_right|"+string(psi*phi==f*eye));
ideal J=diff(f,x),diff(f,y);
ideal GJ=std(J);
print("BOOTH|milnor_length|"+string(vdim(GJ)));
ideal m=x,y;
print("BOOTH|m13_zero|"+string(size(reduce(m^13,GJ))==0));
print("BOOTH|euler_relation|"+string(x*J[1]+y*J[2]-8*f-(x^5*y^4+x^3*y^6)==0));
matrix H=jacob(J);
module K=H;
K=K+J*freemodule(2);
module GK=std(K);
vector v=[f,0];
vector normal=reduce(v,GK);
print("BOOTH|hessian_cokernel_length|"+string(vdim(GK)));
module augmented=K+v;
print("BOOTH|augmented_cokernel_length|"+string(vdim(std(augmented))));
print("BOOTH|normal_first|"+string(normal[1]));
print("BOOTH|normal_second|"+string(normal[2]));
print("BOOTH|hessian_nonmembership|"+string(normal!=0));
quit;
"""

FIXED_INPUT = {
    "field": "Q",
    "ring": "Q[x,y] localized at (x,y); equivalently its completion for these finite-length quotients",
    "order": "ds (local degree reverse lexicographic)",
    "variables": ["x", "y"],
    "f_terms": [[1, 8, 0], [1, 0, 8], [1, 5, 4], [1, 3, 6]],
    "phi": [["x", "y"], ["-y^7", "x^7+x^4*y^4+x^2*y^6"]],
    "psi": [["x^7+x^4*y^4+x^2*y^6", "-y"], ["y^7", "x"]],
    "jacobian_ideal": ["diff(f,x)", "diff(f,y)"],
    "hessian_map": "Hess(f): B^2 -> B^2, acting on columns, B=Q[[x,y]]/(f_x,f_y)",
    "target_vector": ["f", "0"],
}

EXPECTED = {
    "factorization_left": "1",
    "factorization_right": "1",
    "milnor_length": "49",
    "m13_zero": "1",
    "euler_relation": "1",
    "hessian_cokernel_length": "72",
    "augmented_cokernel_length": "71",
    "normal_first": "-1/32x3y6",
    "normal_second": "3/80x4y5",
    "hessian_nonmembership": "1",
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise RuntimeError(message)


def run_singular() -> tuple[dict[str, str], str, str]:
    executable = shutil.which("Singular")
    require(executable is not None, "Singular executable is required")
    version_run = subprocess.run(
        [executable, "--version"], text=True, capture_output=True, check=True
    )
    version = version_run.stdout.splitlines()[0]
    run = subprocess.run(
        [executable, "-q"], input=SINGULAR_SOURCE, text=True,
        capture_output=True, check=True,
    )
    require(not run.stderr.strip(), f"Singular reported stderr: {run.stderr}")
    values: dict[str, str] = {}
    for line in run.stdout.splitlines():
        require(line.startswith("BOOTH|"), f"Unexpected Singular output: {line}")
        _, name, value = line.split("|", 2)
        require(name not in values, f"Duplicate invariant: {name}")
        values[name] = value
    require(values == EXPECTED, f"Fixed algebra invariants differ: {values}")
    return values, version, run.stdout


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--certificate", type=Path, default=DEFAULT_CERTIFICATE)
    parser.add_argument("--write-certificate", action="store_true")
    args = parser.parse_args()
    source_hash = hashlib.sha256(SINGULAR_SOURCE.encode()).hexdigest()

    if not args.write_certificate:
        certificate = json.loads(args.certificate.read_text())
        require(certificate["schema"] == 1, "Unknown certificate schema")
        require(certificate["input"] == FIXED_INPUT, "Certificate has different inputs")
        require(certificate["singular_source_sha256"] == source_hash,
                "Certificate names different Singular commands")
        require(certificate["invariants"] == EXPECTED,
                "Certificate has different claimed invariants")

    values, version, transcript = run_singular()
    if args.write_certificate:
        certificate = {
            "schema": 1,
            "scope": "Fixed rational matrix-factorization and local Jacobian/Hessian calculation; no generic-parameter or categorical computation",
            "input": FIXED_INPUT,
            "invariants": values,
            "backend": {"singular": version, "python": platform.python_version()},
            "singular_source_sha256": source_hash,
            "singular_transcript": transcript,
            "singular_transcript_sha256": hashlib.sha256(transcript.encode()).hexdigest(),
        }
        args.certificate.parent.mkdir(parents=True, exist_ok=True)
        args.certificate.write_text(json.dumps(certificate, indent=2, sort_keys=True) + "\n")
    else:
        require(values == certificate["invariants"], "Computed invariants do not match certificate")
        require(hashlib.sha256(certificate["singular_transcript"].encode()).hexdigest()
                == certificate["singular_transcript_sha256"], "Saved transcript hash differs")

    print(json.dumps({
        "status": "pass", "checks": len(EXPECTED),
        "certificate": str(args.certificate.relative_to(ROOT)),
        "backend": version,
        "milnor_length": 49, "hessian_cokernel_length": 72,
        "augmented_cokernel_length": 71,
    }, indent=2))


if __name__ == "__main__":
    main()
