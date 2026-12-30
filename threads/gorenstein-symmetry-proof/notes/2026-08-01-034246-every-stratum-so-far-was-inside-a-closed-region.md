# Every stratum so far was inside a closed region; the edge is Loewy 4 and non-monomial

Date: 2026-08-01T03:42:46+09:00 (OS clock)
Thread: gorenstein-symmetry-proof, strata P-69, P-70, P-71
Status: §1 a scope audit against records this thread already holds;
§2 an honest accounting; §3-§4 a new stratum at the actual edge

## 1. Three closed regions, and what they cover

GSC holds for `A` as soon as `findim(A^op) < ∞` (claim 63(d)). The
excluded-class list is not new — it is in the sibling ledger
(`threads/gorenstein-symmetry-counterexample/LEDGER.md`, "Theory
position") and in the OVERLAP paragraph of claim 63 — but its
consequences for the strata this thread has been running were not drawn.

| region | why closed | source |
| --- | --- | --- |
| monomial ideal | `findim < ∞` | Green--Kirkman--Kuzmanovich, primary-audited in the sibling ledger |
| `rad³ = 0` | `findim < ∞` | Igusa--Todorov; sibling ledger records it as literature, not locally audited |
| local | `findim = 0`, so `id(_AA) < ∞` forces self-injective | claim 73(a),(b), proved here |
| `gldim < ∞`, representation-finite, syzygy-finite | `findim < ∞` | claims 59, 63(d) |

The `rad³ = 0` entry was corroborated by a web check on 2026-08-01: the
class of Igusa--Todorov algebras (introduced to prove the finitistic
dimension conjecture) is stated in the literature to contain algebras of
representation dimension `≤ 3`, algebras with radical cube zero,
monomial algebras and left serial algebras. Secondary corroboration
only; the primary source is still not held in `references/`.

Now compare with what this thread has searched.

- The P-56/P-66 stratum — used again by P-68's (C8) measurement and by
  P-70 — takes `I` = a subset of the degree-two paths together with all
  degree-`L` paths. Every generator is a PATH, so every one of the 140
  presentations is MONOMIAL. The whole stratum is inside the monomial
  region.
- The P-68/P-69 stratum takes `I = V + rad³`. Every one of the 400
  presentations, in all 135 orbits, has `rad³ = 0`. The whole stratum is
  inside the Igusa--Todorov region.

So no computation in P-56, P-66, P-68, P-69 or P-70 could have found a
counterexample, and none of them narrows the conjecture.

## 2. Honest accounting

What is lost: P-68 (858 s), P-69 (769 s) and P-70 (364 s) do not close
any region that was open. Claim 76(b) should be read as "no
counterexample shape in a region already known to have none", and the
same for claim 77.

What survives, and is worth keeping:

- **Independent checks of two literature exclusions.** 400 rad-cube-zero
  presentations and 140 monomial ones, zero counterexample shapes, zero
  (C9) refutations. The Igusa--Todorov entry is not locally audited, so
  a complete stratum agreeing with it is real evidence, not decoration.
- **Certificate calibration.** (C8) fires on 26/109 and 12/131 of the
  infinite-`id` presentations, always at step 2-4; (C9) is implemented
  and validated. Both are now available for the region that is open.
- **A process rule, sharpened.** Claim 69(d) says to check a proposed
  reduction against the catalogue before opening a stratum. The
  catalogue entry that would have stopped P-68 is in the SIBLING
  thread's ledger, not in this thread's CLAIMS.md. The check has to
  include that file, and the excluded-class list should be mirrored into
  this thread's certificate sheet.

## 3. The edge

A counterexample must have, over a finite field (claim 74(a)):

```text
≥ 2 simple modules            claim 73(b)
Loewy length ≥ 4              Igusa--Todorov, via claim 63(d)
a non-monomial ideal          Green--Kirkman--Kuzmanovich, via claim 63(d)
not left Kasch                claim 73(f)
infinite syzygy type          claim 59 (not syzygy-finite)
dim Σ^i(A_A) → ∞              claim 75(d)
dim Ω^j G → ∞ for a witness   claim 72(e)
```

The first three define the smallest region that is open: at least two
vertices, Loewy length exactly 4, ideal not monomial. That is the P-71
stratum.

Construction. Keep the P-68 quivers `C2L`, `K2R`, `L2A`, take
`I = V + rad⁴` with `V` a subspace of the degree-two span, and reduce by
the same linear change-of-generators group. Discard a representative if
its ideal is monomial (closed) or if `rad³` is already zero in the
quotient (a P-68 case). The reduction by linear substitutions is still
SOUND at Loewy 4 — it merges genuinely isomorphic presentations — but no
longer COMPLETE, since a substitution `arrow ↦ arrow + degree ≥ 2` can
now move the degree-two span modulo `rad⁴`. So the orbit count is an
upper bound for the number of distinct algebras, which is the safe
direction.

Certificate chain per algebra, cheapest first: left Kasch (claim 73(f),
one socle computation) → (C8) cosyzygy repeat (claim 75(c)) → bounded
`id` on both sides → (C9) biduality of `Ω^n S` (claim 58(4)) when
`id(_AA)` comes out finite.

## 4. Result

`C2L`, `K2R`, `L2A` over `GF(2)`, 135 orbit representatives, of which
`78` are monomial and, among the 57 that are not, `15` still have
`rad³ = 0` in the Loewy-4 quotient — both regions closed — leaving `42`
presentations in the open region. Every `K2R` representative is
monomial, so the new cases are 4 on `C2L` and 38 on `L2A`.

| verdict | count | proof? |
| --- | --- | --- |
| left Kasch, pruned | 2 | yes, claim 73(f) |
| `id(_AA) = ∞` by (C8) | 7 | yes, claim 75(c) |
| both `id` finite and equal, (C9) passed | 3 | yes for `id`; (C9) is layer one only |
| neither side resolved at bound 8 / cap 300 | 30 | no |
| **one side finite, the other not** | **0** | — |

Runtime 211 s. Record:
[`p71-loewy4-nonmonomial-gf2.md`](../../../results/gorenstein-symmetry-proof/p71-loewy4-nonmonomial-gf2.md).

The certificate chain decides 12 of the 42 with proofs, against 4 of 135
in P-68 — the chain is much more effective on the open region than the
bounded two-sided search was on the closed one, because Kasch and (C8)
produce decisions rather than residue.

## 5. What this does not do

It does not prove GSC, and it does not close Loewy 4: the 30 undecided
presentations are undecided, and the stratum covers three quivers over
one field. The next strata, in order of cost: raise the bound and cap on
those 30; add the remaining two-vertex quivers at Loewy 4; then `GF(4)`,
where claim 74(k) says the coefficient field must range over all finite
fields and the engine runs about two orders of magnitude slower.

## 6. Amendment, 2026-08-01T08:09 (claim 81)

The audit above was right about the mechanism and wrong about the edge.
A FOURTH closed region exists and was found the next hour: a quiver with
no oriented cycle through two distinct vertices gives a block-triangular
algebra with local diagonal blocks, hence `findim ≤ r - 1` on both sides
and GSC (theorem P81-1, claim 81(a)). `L2A` is such a quiver.

So 38 of the 42 presentations §4 calls the open region are closed a
priori, including all 30 that were undecided; the other 4 are `C2L` and
were decided. The P-71 stratum is fully resolved — and it, too, was
mostly inside a closed region, exactly the failure this note was written
to catch. The lesson repeats: the region table in §1 must be checked
against the QUIVER, not only the ideal, before a stratum is opened. The
table now has a fourth row, "no oriented cycle through two distinct
vertices — claim 81(a), proved here", and the real edge is the smallest
CYCLIC quivers: `C2` (`1 ⇄ 2`), `C2L`, `K2R`, `C3`.
