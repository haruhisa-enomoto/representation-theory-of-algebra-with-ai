# Certificate (C8) on the rad-cube-zero stratum

Date: 2026-08-01
Thread: gorenstein-symmetry-proof (stratum P-69, claim 77)
Status: verified-computationally, closed scope; 135 orbit
representatives, 12 new proofs of `id(_AA) = ∞`, 0 contradictions

## What was computed

P-68 closed the `rad³ = 0` stratum on `C2L`, `K2R`, `L2A` over `GF(2)`
by a bounded two-sided search and left `131` of its `135` orbit
representatives undecided: neither side terminated. Certificate (C8)
(claim 75(c)) decides one of those sides outright whenever the cosyzygy
sequence of `A_A` repeats a nonzero module — a repeat PROVES
`id(_AA) = ∞`, which removes the presentation from the candidate class
instead of leaving it in the residue.

Same case list as P-68 by construction: the script imports the P-68
enumeration and the P-68 walk. Step budget 10, walk cap 400; the
bounded `id(_AA)` test is run alongside as a cross-check.

## Exact scope

| quiver | orbits | terminated | repeat | cap | budget |
| --- | --- | --- | --- | --- | --- |
| `C2L` | 40 | 2 | 5 | 16 | 17 |
| `K2R` | 10 | 2 | 3 | 1 | 4 |
| `L2A` | 85 | 0 | 4 | 70 | 11 |
| total | **135** | **4** | **12** | 87 | 32 |

Runtime 769 s.

## Outcome

- **12 new decisions.** (C8) proves `id(_AA) = ∞` for 12 of the 131
  presentations P-68 left undecided, so the undecided residue drops
  from `131` to `119` (87 `cap`, 32 `budget`). 8 of the 12 have a
  monomial ideal, 4 do not.
- **Cross-check, exact.** The 4 `terminated` verdicts are exactly the 4
  presentations P-68 decided, and the walk lengths `0, 2, 2, 2` agree
  with the bounded test values `id(_AA) = 0, 2, 2, 2`. No presentation
  had a repeat together with a finite bounded-test value, so the
  certificate and the search never disagree.
- **Same firing signature as P-68.** Every repeat occurs at step 2, 3
  or 4. The certificate is cheap when it works and never works late.
- **The residue is the predicted shape.** The 87 `cap` rows reach
  cosyzygy dimensions up to `1728` inside 10 steps, which is what
  claim 75(d) requires of a counterexample.

## Honest limits

- `cap` and `budget` are not decisions. 119 of 135 orbits remain
  undecided on both sides; the stratum is closed for the
  counterexample SHAPE (P-68: zero), not for the value of `id`.
- `GF(2)` only, and the P-68 symmetry reduction is by linear changes of
  generators only. Both limits are inherited unchanged from P-68.

## Reproduce

```text
uv run python experiments/gorenstein-symmetry-proof/p69-c8-on-the-rad3-stratum.py \
  --quivers C2L,K2R,L2A --steps 10 --walk-cap 400 --bound 10 --dimension-cap 400 \
  --out data/gorenstein-symmetry-proof/p69-c8-on-rad3-gf2.json
```

Engine: the Rust QPA port through its Python binding (`qpa-rust`).
