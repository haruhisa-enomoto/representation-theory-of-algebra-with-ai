"""Re-verification script for the BDB-c refutation certificate.

Certificate: data/op-invariance/bdbc_connected_middleonly_v1.json — a
CONNECTED, loop-free, multiplicity-free translation quiver (n = 18)
satisfying P/I-coverage, CBHR no-transitive-triangles, and the 2-cycle
lemmas (axioms A0-A4 of experiments/op-invariance/
ladder_profile_translation_quivers.py), whose ladder profile and reversed
ladder profile AGREE at ranks <= 3 and coranks <= 5 yet DIFFER across the
middle (difference [0,0,0,0,1,7,22,41,50,41,22,7,1,0,0,0,0,0,0]).

Consequence (note 2026-07-13-0645-claude-bdbc-refuted-certificate.md): no
bounded-boundary "boundary determines bulk" principle holds for the
Theorem-L form of OP at mesh-axiom level, even for connected quivers; the
realizability input carried by the middle coefficients is structural.

Construction provenance: bridge the seed202 trial-2111 specimen to the
shifted reversal of the seed404 trial-4789 specimen by the single arrow
(9 -> 16); both components are committed in the seed data files, and this
script re-verifies everything from the certificate alone.

Run from repo root:
    uv run python experiments/op-invariance/bdbc_connected_middleonly_check.py
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(REPO_ROOT / "experiments" / "op-invariance"))
sys.path.insert(0, str(REPO_ROOT / "lib" / "python"))

from ladder_profile_translation_quivers import (axiom_check, ladder_profile,
                                                reverse_tq)


def main():
    cert = json.loads(
        (REPO_ROOT / "data" / "op-invariance" /
         "bdbc_connected_middleonly_v1.json").read_text())
    tq = {"n": cert["tq"]["n"],
          "arrows": [tuple(a) for a in cert["tq"]["arrows"]],
          "tau": {int(k): v for k, v in cert["tq"]["tau"].items()}}
    n = tq["n"]

    # connectivity via arrows
    adj = {v: set() for v in range(n)}
    for (s, t) in tq["arrows"]:
        adj[s].add(t)
        adj[t].add(s)
    seen = {0}
    stack = [0]
    while stack:
        v = stack.pop()
        for w in adj[v]:
            if w not in seen:
                seen.add(w)
                stack.append(w)
    assert len(seen) == n, "not connected"

    ax = axiom_check(tq)
    assert all(ax.values()), f"axioms fail: {ax}"

    lp, nt = ladder_profile(tq)
    lpr, nt2 = ladder_profile(reverse_tq(tq))
    assert nt == 0 and nt2 == 0, "ladder non-termination"
    assert lp == cert["LP"] and lpr == cert["LP_rev"], "profiles changed"
    diff = [x - y for x, y in zip(lp, lpr)]
    assert any(diff), "profiles equal?!"
    assert all(diff[k] == 0 for k in range(4)), "rank <= 3 nonzero"
    assert all(diff[n - c] == 0 for c in range(5)), "corank <= 4 nonzero"
    print("BDB-c refutation certificate VERIFIED:")
    print("  n =", n, " axioms:", ax)
    print("  diff =", diff)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
