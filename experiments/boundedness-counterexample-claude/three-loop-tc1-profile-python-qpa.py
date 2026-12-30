#!/usr/bin/env python3
"""TC1 profile of the open 3-loop hosts: Ext^i(DΛ, Λ), i = 1..N.

Claim 20 Step 7: over a local J³ = 0 host, every boundedness
candidate U is a summand of Λ ⊕ DΛ, and U = Λ ⊕ DΛ (|U| = 2 > 1)
works iff Tachikawa's first condition FAILS: Ext^i(DΛ, Λ) = 0 for
all i > 0.  For a² < 4b hosts claim 20(ii) proves TC1 holds; the
open region is codim 1 and 2, where this scan measures the
low-degree profile directly.  Ext^{i+1}(DΛ, Λ) = Ext¹(Ω^i DΛ, Λ)
by dimension shift (minimal syzygies, i ≥ 1).

Any host with an all-zero profile through degree N is a prime
counterexample target; a nonzero entry in every profile closes the
Λ ⊕ DΛ route at honest scope (degrees ≤ N).
"""

from __future__ import annotations

import argparse
import importlib.util
import json
import sys
import time
from pathlib import Path

import qpa

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPOSITORY_ROOT))

_here = Path(__file__)
_spec = importlib.util.spec_from_file_location(
    "three_loop_hunt",
    _here.with_name("three-loop-subspace-local-hunt-python-qpa.py"))
_hunt = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_hunt)

CODIM1_FORMS = [0x001, 0x002, 0x00a, 0x00b, 0x00c, 0x013, 0x014,
                0x054, 0x056, 0x057, 0x062]


def independent_forms(span):
    forms = []
    rows_seen = []
    for v in sorted(span):
        cand = rows_seen + [[(v >> (8 - 3 * i - j)) & 1
                             for i in range(3) for j in range(3)]]
        if len(_hunt.kernel_basis_gf2(cand, 9)) == 9 - len(cand):
            rows_seen = cand
            forms.append(v)
    return forms


def tc1_profile(alg, degrees):
    """Profile up to the FIRST NONZERO degree (early exit: one
    nonzero Ext^i(DΛ, Λ) already proves TC1 for the host).  Only an
    all-zero-so-far host is pushed to the full degree cap; syzygies
    of DΛ grow ~2.6× per degree, so unconditional deep profiles are
    unaffordable."""
    projs = alg.indecomposable_projectives()
    injs = alg.indecomposable_injectives()
    assert len(projs) == 1 and len(injs) == 1
    P, I = projs[0], injs[0]
    if I.is_projective:
        return None                       # self-injective, protected
    profile = []
    X = I
    for i in range(1, degrees + 1):
        e = int(X.ext1(P).dimension)
        profile.append(e)
        if e:
            break
        if i < degrees:
            X = X.first_syzygy()
    return profile


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--classes-cache", type=Path, required=True)
    parser.add_argument("--degrees", type=int, default=6)
    parser.add_argument("--start", type=int, default=0)
    parser.add_argument("--end", type=int, default=None)
    parser.add_argument("--skip-codim1", action="store_true")
    parser.add_argument("--output", type=Path, default=None)
    args = parser.parse_args()

    started = time.perf_counter()

    def stamp():
        return f"[{round(time.perf_counter() - started, 1)}s]"

    results = []
    zero_hosts = []

    def handle(kind, label, forms):
        field, alg = _hunt.build_host(forms)
        prof = tc1_profile(alg, args.degrees)
        if prof is None:
            print(f"{kind} {label}: self-injective, TC1 vacuous "
                  f"{stamp()}", flush=True)
            results.append({"kind": kind, "label": label,
                            "status": "self-injective"})
            return
        first = next((i + 1 for i, e in enumerate(prof) if e), None)
        results.append({"kind": kind, "label": label,
                        "status": "measured", "profile": prof,
                        "first_nonzero": first})
        if first is None:
            zero_hosts.append(label)
            print(f"*** {kind} {label}: ALL-ZERO TC1 profile through "
                  f"degree {args.degrees} — Λ ⊕ DΛ COUNTEREXAMPLE "
                  f"CANDIDATE *** {stamp()}", flush=True)

    if not args.skip_codim1:
        for v in CODIM1_FORMS:
            handle("codim1", f"{v:03x}", [v])
        print(f"codim-1 done: {len(results)} hosts {stamp()}",
              flush=True)

    classes = [(tuple(c), s) for c, s in
               json.loads(args.classes_cache.read_text())]
    end = args.end if args.end is not None else len(classes)
    for index in range(args.start, end):
        span, _size = classes[index]
        label = "-".join(f"{v:03x}" for v in sorted(span))
        handle("codim2", label, independent_forms(span))
        if (index + 1) % 50 == 0:
            print(f"codim-2 progress {index + 1}/{end} {stamp()}",
                  flush=True)

    measured = [r for r in results if r["status"] == "measured"]
    firsts = {}
    for r in measured:
        firsts[r["first_nonzero"]] = firsts.get(r["first_nonzero"], 0) + 1
    print(f"TC1 PROFILE TOTALS: {len(measured)} measured, "
          f"first-nonzero census {firsts}, all-zero hosts "
          f"{zero_hosts or 'NONE'} {stamp()}", flush=True)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps({
            "scan": "3-loop TC1 profile Ext^i(DL, L), open hosts",
            "degrees": args.degrees,
            "first_nonzero_census": firsts,
            "all_zero_hosts": zero_hosts,
            "results": results,
            "seconds": round(time.perf_counter() - started, 1),
        }, indent=1))
        print(f"wrote {args.output}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
