# Collision anatomy: consecutive collisions are sibling-forced

Date: 2026-08-31T23:27:22+09:00

Agent: Claude (Fable 5)

## Scope and status

Partial progress on `(L3)` of the endgame map.  Two statements are
proved; the residual configurations are named exactly.

SUPERSEDED IN PART (same day): the degree audit below relies on Claim
90's single-leak-per-polarity bound, which was refuted later this
session, and Proposition 2's `p <= 1` is upgraded to `p = 0`.  The
corrected audit and residues are in
[`2026-08-31-234141-two-leak-refutation-sibling-rigidity.md`](2026-08-31-234141-two-leak-refutation-sibling-rigidity.md).
Proposition 1 (consecutive collisions are siblings) stands.

**Proposition 1 (consecutive collisions are siblings).**  Two ports of
a three-middle mesh `M` lie on consecutive strips of a forest path if
and only if a nonlocal cover registered at `M` joins two same-charge
same-polarity arms of `M` (a sibling pair): the far sibling's strip
then hops onto one of `M`'s own opposite-polarity escape ports.

*Proof.*  Consecutive strips on a path are the far strip of a cover
and the selected escape strip, and the escape node is a port of the
registering mesh (Claims 74--75, Claim 80's construction).  So two
consecutive ports of `M` force the cover to be registered at `M`,
i.e. its near occurrence is an arm of `M` at the critical role, and
the far occurrence has the same charge; being a port of `M` as well,
the far occurrence sits at another arm of `M` with the same charge
and polarity — a sibling pair.  Conversely a sibling cover's escape
lands on an opposite-polarity port of `M` by Claim 74.  ∎

**Proposition 2 (sibling meshes have positive surplus).**  A mesh
with a monic lower sibling pair has `p <= 1` and `q >= 2`, hence
surplus `s = q - p - 1 >= 0`, with `s = 0` only for type `(1,2)`;
moreover the monic upper arm of a type `(1,2)` or `(1,3)` sibling
mesh sits at the index paired with the nearer sibling.  Dually for
epic upper sibling pairs.

*Proof.*  Claim 74 applied to the sibling cover concludes that both
complementary escape uppers are epic, so at most the upper arm paired
with the nearer sibling is monic: `p <= 1` with the stated position.
The sibling pair itself gives two monic lower arms: `q >= 2`.  ∎

## Degree audit under Claims 89/90

With at most one leak per polarity (Claim 90) and Proposition 2, a
sibling collision costs one unit of mesh degree on two non-leakable
ports (a critical-side sibling and an opposite-polarity escape port).
The distinct-leaf-component count of a sibling mesh is at least

```text
type (0,2), (0,3):  6 - 1 (lower-epic leak) - 1 (collision) >= 4
type (1,3):         6 - 1 (upper-monic leak) - 1 (collision) >= 4
type (1,2):         6 - 2 (both leaks)       - 1 (collision) >= 3.
```

So the only configuration still below the Hall degree is a type
`(1,2)` mesh carrying simultaneously a sibling pair, an upper monic
leak, and a lower epic leak.  In that configuration Claim 56 with the
sibling indices places `B_l` (the source of the would-be lower epic
leak) inside the shared sibling cokernel with quotient the would-be
upper leak charge:

```text
0 -> B_l -> c -> U -> 0,
```

a lever for excluding the co-occurrence.  Long-range collisions
(ports of `M` on one path at strip distance at least two) are
unobserved and remain unexcluded; they are the other residue of
`(L3)`.

## Canonical implications

- `(L3)` reduces to: (a) exclude the type-`(1,2)`
  sibling-plus-two-leaks co-occurrence; (b) exclude long-range
  collisions, or absorb them into the Hall slack.
- The census's two collisions (both mixed meshes, `s5`) conform to
  Propositions 1--2.
