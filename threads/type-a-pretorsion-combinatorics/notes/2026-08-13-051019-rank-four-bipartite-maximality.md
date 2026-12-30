# Rank-four bipartite image-closure maximality

Date: 2026-08-13T05:10:19+09:00
Agent: codex
Type: campaign-resolution theorem with closed finite certificates
Strand: BIP-I
Campaign: rank-four bipartite maximality

## Summary

For every `n`, every field, and every orientation `Q` of `A_n`,

```text
[q^4]R_I(Q;q) <= [q^4]R_I(Q_bip;q).                (1)
```

Whenever this coefficient distinguishes orientations, equality holds exactly
for the two alternating bipartite orientations.

Equivalently, the rank-four non-image-closure defect `F_4` is minimized by the
bipartite orientations.  The proof is field-independent.  Its structural
steps are `proved/agent`; the finite kernel, cone, parity-polynomial, and
small-phase statements used by those steps are exact computational
certificates recorded in Claims 64--65 and 75--80 and below.

This resolves the approved rank-four bipartite-maximality campaign.  It does
not resolve coefficientwise bipartite maximality in all ranks `q^r`, nor the
sharp second-extremal conjecture from Claim 72.

## 1. Completing the degree-zero cap comparison

Fix Claim 74's minimal endpoint representatives
`alpha,gamma in {1,2}`.  For a binary interior word `w`, write

```text
E(w)=J_(alpha,gamma)(w)-J_(alpha,gamma)(cap_|w|),   (2)
```

where the equal-length cap has deviation phase lengths `(2,|w|-4,2)`.
Claims 76--80 prove that every positive-degree Newton coefficient of (2) is
nonnegative on every parity chamber.  It remains to prove the chamber
constant, where every phase length belongs to `{1,2}`.

Suppose two adjacent orientation letters of `w` are opposite, and let `w'`
delete them.  In the deviation word they have the same sign and hence lie in
one phase.  Splitting subsequence selections by whether this pair contributes
a nonempty subsequence gives

```text
E(w)-E(w')=G_1(w';G),                               (3)
```

the total Newton-degree-one cap gap with the deleted pair marked.  The pair
remains a compatible phase-length increment even when deleting it removes a
whole phase and merges its two neighbors.  Claim 80 makes (3) nonnegative
whenever `w'` has at least three deviation phases.

Repeated cancellation of adjacent opposite binary letters leaves a constant
orientation word.  If a proposed deletion would leave fewer than three
deviation phases, stop before it.  The stopping word has three or four phases,
so Claim 75 proves its cap gap nonnegative.  Otherwise the terminal constant
word has at least three letters.  A constant orientation word of length `h`
has minimal deviation phases `(1,1,...,1)`.

For `h=3,4`, Claim 75 again applies.  For `h>=5`, the exact degree-zero
certificate gives two degree-six Newton polynomials, according to the parity
of `h`, for each endpoint type.  All `42` coefficients are positive; their
minimum is `1450`.  For example, at endpoints `(1,1)` they are

```text
h=5+2m:
  5834,20202,37163,40535,26314,9447,1450;

h=6+2m:
  13308,35175,54863,52673,30866,10172,1450,        (4)
```

in the basis `binom(m,k)`.  The other endpoint types are recorded in the
certificate.  Thus every terminal word is nonnegative, and (3) proves the
degree-zero constant for arbitrary phase count.

Together with Claims 76--80, this proves

```text
J_(alpha,gamma)(w)
 >= J_(alpha,gamma)(cap_|w|) > 0                   (5)
```

whenever the interior has at least three deviation phases.  Strict positivity
of the cap is Claim 75's explicit positive formula.

## 2. Interiors with fewer than three phases

The symmetric cap argument begins at three interior phases.  The remaining
one- and two-phase cross families are finite parity-polynomial problems.  The
exact small-phase certificate computes every Newton coefficient in all
endpoint and parity chambers.  They are nonnegative, and their minimum
constants are

```text
interior phases 1:  51, 194, 531,
interior phases 2: 289, 856, 2067                  (6)
```

for endpoint types `(1,1)`, `(1,2)`, `(2,2)`.  Hence these crosses are
strictly positive in every length.  Reflection supplies `(2,1)`.

The empty-interior increment is the adjacent two-phase gap, which is strictly
positive by Claim 72.

## 3. Phase-interval Möbius inversion

Let `A_1,...,A_H` be the maximal deviation phases of an orientation word and
let

```text
D(i,j)=F_4(A_i...A_j)-F_4(Q_bip of the same length).
```

Claim 74's interval Möbius decomposition is

```text
D(1,H)=sum_(1<=i<j<=H) J(i,j),                      (7)
```

where `J(i,j)` is the two-sided endpoint cross.  Claim 74's localization and
endpoint-parity reduction identify the required cross inequalities with the
minimal endpoint families proved in Sections 1--2.

Every term in (7) is therefore nonnegative.  If `H>=2`, its adjacent terms
are Claim 72's strictly positive one-break gaps, so `D(1,H)>0`.  If `H=1`,
the orientation is bipartite and `D(1,1)=0`.  Hence

```text
F_4(Q)>=F_4(Q_bip),                                 (8)
```

strictly away from the two globally opposite bipartite words whenever the
rank-four coefficient is nonvacuous.  Since

```text
F_4(Q)=binom(n(n+1)/2,4)-[q^4]R_I(Q;q),             (9)
```

equations (8)--(9) prove (1) and its equality statement.

## Evidence

- Degree-zero parity certificate:
  [`rank_four_degree_zero_cap_v1.md`](../../../results/type-a-pretorsion-combinatorics/rank_four_degree_zero_cap_v1.md)
- Small-interior cross certificate:
  [`rank_four_small_phase_cross_v1.md`](../../../results/type-a-pretorsion-combinatorics/rank_four_small_phase_cross_v1.md)
- Machine-readable outputs:
  `rank_four_degree_zero_cap_v1.json`,
  `rank_four_small_phase_cross_v1.json`
- Verification programs:
  [`rank_four_degree_zero_cap.py`](../../../experiments/type-a-pretorsion-combinatorics/rank_four_degree_zero_cap.py),
  [`rank_four_small_phase_cross.py`](../../../experiments/type-a-pretorsion-combinatorics/rank_four_small_phase_cross.py)

## Canonical implications

- Complete Claim 76's arbitrary-phase cap comparison in degree zero and hence
  in every Newton degree.
- Prove the endpoint cross strictly positive for every interior word.
- Resolve rank-four `BIP-I` for every orientation of every `A_n` over every
  field, with the bipartite equality class.
- Mark the rank-four campaign complete while leaving the all-coefficient and
  sharp second-extremal questions open.
