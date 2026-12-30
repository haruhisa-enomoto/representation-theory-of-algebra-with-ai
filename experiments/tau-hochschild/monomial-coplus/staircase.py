"""Basic-cycle-algebra (staircase) probe for the monomial tauHC theorem.

A basic cycle algebra: cyclic quiver with N vertices 0..N-1, arrows i -> i+1
mod N, and monomial relations given by arcs (origin phase a, length L >= 2),
forming an antichain.  Any nonempty relation set is admissible on a cycle.

Unwrapped to the line, relations become a periodic staircase of arcs
rho_1, rho_2, ... with strictly increasing origins AND ends (the antichain
condition on a line forces both).  The unique ambient path makes Bardzell's
greedy chain from a start arc deterministic:

  indices j_0 = i, j_1 = i+1 (valid iff o(rho_{i+1}) < e(rho_i)),
  and thereafter j_{m+1} = phi(j_{m-1}), valid iff
  o(rho_{phi(j_{m-1})}) < e(rho_{j_m}),
  where phi(h) = min{ l : o(rho_l) >= e(rho_h) }.

(The interleaving j_{m+1} = phi(j_{m-1}) is exactly the window rule
[t(r_{j-1}), t(r_j)) with minimal origin; the second step's strict window
(o(r_1), e(r_1)) gives j_1 = i + 1.)

pd S_x is infinite iff x = o(rho_i) mod N for some i whose chain is
infinite.  Ext^n(S_x, S_y) != 0 iff the chain from the lift of x ends at a
lift of y after n - 1 arcs (n >= 2).  The chain is eventually periodic, so
Ext-infinite targets = recurrent endpoint phases.

Peirce: a path from o(rho_i) to a lift E is relation-free iff E < e(rho_i)
(any arc from o(rho_i) reaching e(rho_i) contains rho_i; longer windings
contain it too).  So a co+ witness from x = o(rho_i) exists iff some
recurrent endpoint E of the chain from i has a lift with
o(rho_i) < E' < e(rho_i), i.e. its phase is an interior phase of rho_i.

This script searches all/random relation-phase sets on cycles of length N
for a case with an infinite chain but NO witness from any start: such a case
would be a tauHC counterexample (and would show the staircase lemma false).
It also reports skip statistics (recurrent steps with j_{m+1} > j_m + 1),
the hard case of the pending proof.
"""

from __future__ import annotations

import itertools
import json
import sys


def antichain_arcs(arcs: list[tuple[int, int]], N: int) -> bool:
    """arcs: (origin phase, length).  Antichain on the line <=> no lifted
    arc contains another; comparing arcs (a1,L1),(a2,L2): containment occurs
    iff for some shift k: a2 + kN >= a1 and a2 + kN + L2 <= a1 + L1."""
    for (a1, l1), (a2, l2) in itertools.permutations(arcs, 2):
        if l2 > l1:
            continue
        k0 = -(-(a1 - a2) // N)  # smallest k with a2 + kN >= a1
        if a2 + k0 * N + l2 <= a1 + l1:
            return False
    if len(set(a for a, _ in arcs)) != len(arcs):
        return False  # same origin: containment either way
    return True


class Staircase:
    def __init__(self, arcs: list[tuple[int, int]], N: int):
        self.N = N
        # sort by origin; P arcs per period
        self.base = sorted(arcs)
        self.P = len(self.base)

    def arc(self, index: int) -> tuple[int, int]:
        """Lifted arc: (origin, end) on the line, index in Z (0-based
        within period plus period shifts)."""
        k, r = divmod(index, self.P)
        a, l = self.base[r]
        return (a + k * self.N, a + k * self.N + l)

    def phi(self, h: int) -> int:
        """min l with o(rho_l) >= e(rho_h); exists by periodicity."""
        _, eh = self.arc(h)
        l = h + 1
        while self.arc(l)[0] < eh:
            l += 1
        return l

    def chain(self, i: int, max_steps: int = 4000):
        """Greedy chain from arc index i.  Returns (indices, infinite)."""
        o_i, e_i = self.arc(i)
        seq = [i]
        nxt = i + 1
        if self.arc(nxt)[0] >= e_i:
            return seq, False
        seq.append(nxt)
        while len(seq) < max_steps:
            cand = self.phi(seq[-2])
            if self.arc(cand)[0] >= self.arc(seq[-1])[1]:
                return seq, False
            seq.append(cand)
        return seq, True  # periodic detection below makes this exact

    def analyze(self):
        """Return dict with infinite-start phases, witnesses, skips."""
        out = {"infinite_starts": [], "witnessed": [], "skips": 0,
               "recurrent_steps": 0}
        for i in range(self.P):
            seq, infinite = self.chain(i)
            if not infinite:
                continue
            # detect the eventual period in (index mod P, gap) state space
            states = {}
            period = None
            for m in range(1, len(seq)):
                key = (seq[m - 1] % self.P, seq[m] - seq[m - 1])
                if key in states:
                    m0 = states[key]
                    period = (m0, m)
                    break
                states[key] = m
            assert period is not None, "no recurrence within horizon"
            m0, m1 = period
            recurrent = seq[m0 - 1 : m1]
            out["recurrent_steps"] += len(recurrent) - 1
            out["skips"] += sum(
                1
                for a, b in zip(recurrent, recurrent[1:])
                if b - a > 1
            )
            # recurrent endpoint phases
            rec_ends = {self.arc(j)[1] % self.N for j in recurrent}
            o_i, e_i = self.arc(i)
            interior = {(o_i + t) % self.N for t in range(1, e_i - o_i)}
            out["infinite_starts"].append(i)
            if rec_ends & interior:
                out["witnessed"].append(i)
        return out


def search_exhaustive(N: int, max_rels: int, max_len: int):
    stats = {"algebras": 0, "gldim_infinite": 0, "all_starts_witnessed": 0,
             "some_start_witnessed": 0, "skip_algebras": 0,
             "counterexamples": []}
    candidates = [(a, l) for a in range(N) for l in range(2, max_len + 1)]
    for size in range(1, max_rels + 1):
        for arcs in itertools.combinations(candidates, size):
            if not antichain_arcs(list(arcs), N):
                continue
            stats["algebras"] += 1
            st = Staircase(list(arcs), N)
            res = st.analyze()
            if not res["infinite_starts"]:
                continue
            stats["gldim_infinite"] += 1
            if res["skips"]:
                stats["skip_algebras"] += 1
            if res["witnessed"]:
                stats["some_start_witnessed"] += 1
            if set(res["witnessed"]) == set(res["infinite_starts"]):
                stats["all_starts_witnessed"] += 1
            if not res["witnessed"]:
                record = {"N": N, "arcs": list(arcs), "analysis": res}
                stats["counterexamples"].append(record)
                print("STAIRCASE COUNTEREXAMPLE:", json.dumps(record),
                      flush=True)
    return stats


def main() -> None:
    N = int(sys.argv[1]) if len(sys.argv) > 1 else 8
    max_rels = int(sys.argv[2]) if len(sys.argv) > 2 else 4
    max_len = int(sys.argv[3]) if len(sys.argv) > 3 else None
    if max_len is None:
        max_len = N + 2
    stats = search_exhaustive(N, max_rels, max_len)
    stats["counterexample_count"] = len(stats.pop("counterexamples"))
    print(json.dumps({"N": N, "max_rels": max_rels, "max_len": max_len,
                      **stats}, indent=2))


if __name__ == "__main__":
    main()
