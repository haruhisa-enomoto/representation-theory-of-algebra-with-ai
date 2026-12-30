Date: 2026-07-13 14:07 JST
Agent: codex
Type: proof

# The crossing transfer is rectangular `LM/ML`, and no local bilinear pairing exists

## 0. Outcome

The six-state crossing calculation has a clean Eulerian interpretation, but it
is not a Green/Nakayama bilinear duality on one interface.

For an arm pointing into the central vertex write `I`, and for an arm pointing
out write `O`.  The six quotient-closed states of the oriented `A_2` interface
split according to membership of the central simple.  The two sector dimensions
are

```text
dim V_I^0=dim V_I^1=3,       dim V_O^0=2, dim V_O^1=4.       (0.1)
```

Every clean `A_3` transfer `A_XY` preserves this bit and hence is a rectangular
map `V_Y^s -> V_X^s` after restriction to a sector.  For the genuine crossing
word `IOOI`, put

```text
L_s=A_IO A_OO: V_O^s -> V_I^s,
M_s=A_OI A_II: V_I^s -> V_O^s.                              (0.2)
```

Then its quotient contraction and the totally reversed contraction are

```text
Z(IOOI)=sum_s q^s tr_(V_I^s)(L_s M_s),
Z(OIIO)=sum_s q^s tr_(V_O^s)(M_s L_s).                      (0.3)
```

Thus the exact OP equality for the four-arm cell is the rectangular identity
`tr(LM)=tr(ML)`.  It neither needs nor admits an invertible gauge.  Expanding
the left side gives the actual nonpalindromic profile

```text
[1,5,14,30,51,71,83,82,69,49,29,14,5,1].                  (0.4)
```

This is the `LM/ML` form suggested by the Euler/Green campaign.  It is also an
exact explanation of why the rank mismatch of the incoming and outgoing turn
channels is harmless inside this one cyclic contraction.

There is, however, a sharp negative result.  Let `A_II` and `A_OO` be the
canonical weighted incoming-turn and outgoing-turn matrices.  Over `Q(q)`,

```text
A_II^T B = B A_OO                                             (0.5)
```

has only the zero solution `B=0`.  This rules out even a *degenerate* fixed
bilinear form or intertwiner making the two turn channels adjoint.  The proof is
the explicit nonzero characteristic-polynomial resultant in Section 4.  It
strengthens the known rank `6` versus `3` obstruction and agrees with the
hereditary `A_3` Green-star face `Q=1,S=0`: transpose/Jacobi data do not orient
individual zeros.

The useful continuation is therefore precise.  At adjacent crossings one should
retain the full repeated `A_3/A_2` boundary, build two generally rectangular
half-transfer maps from Iyama ladders or Horn channels, and try to identify the
two global contractions as `tr(LM)` and `tr(ML)`.  A linewise pairing is
impossible; a square-level rectangular factorization is not ruled out by the
known ranks `18` versus `8`.

## 1. Six interface states and central sectors

For an oriented arrow `t -> h`, order the quotient-closed `A_2` states as

```text
0=empty, H={S_h}, T={S_t}, TM={S_t,M}, TH={S_t,S_h},
THM={S_t,S_h,M}.                                             (1.1)
```

The only condition is `M in E => S_t in E`; it is the direct-sum-safe
quotient closure system of `kA_2`.  If the arrow is an incoming arm, the
central vertex is its head, while for an outgoing arm it is its tail.  Hence

```text
c_I(E)=1_(H in E),             c_O(E)=1_(T in E),            (1.2)
V_X^s=span{e_E:c_X(E)=s}.
```

The state lists immediately give `(0.1)`.  Notice that reversal exchanges
spaces whose individual sectors need not have the same dimension.  This is
already a warning against a sectorwise invertible Nakayama operator.

Let `K_XY(E,F)` be the internal long-module enumerator of the clean `A_3`
thread joining an arm of type `X` to one of type `Y`; the five modules on the
two `A_2` boundaries have been removed from its degree.  Put

```text
W_X=diag_E q^(|E|-c_X(E)),        A_XY=W_X K_XY.             (1.3)
```

The exponent in `W_X` counts the noncentral members of the overlap once.  This
is the canonical transfer normalization in
`2026-07-12-0820-codex-six-state-message-obstruction.md`.  Compatibility of
the two occurrences of the middle simple gives

```text
A_XY(V_Y^s) subset V_X^s.                                    (1.4)
```

Categorical duality reverses every arrow.  If a local thread is also read from
the other endpoint, its raw boundary tensor is transposed and its arm word
changes from `XY` to `bar(Y)bar(X)`, where `bar(I)=O` and `bar(O)=I`.  This is
the legitimate transpose statement.  It does not say that the quotient-state
matrix `A_XY` is conjugate or adjoint to its reversed quotient-state matrix.

## 2. A rectangular cyclic-trace lemma

The following elementary form is the exact finite mechanism.

> **Lemma 2.1 (sectorwise cyclic trace).**  Let `X_1,...,X_r` be arm types and
> let `T_i:V_(X_(i+1))^s -> V_(X_i)^s`, with cyclic indices.  Then the trace
> of `T_1...T_r` is invariant under cyclic rotation of the factors, even when
> the spaces have different dimensions.

Indeed, one rotation is `tr_U(LM)=tr_V(ML)` for maps `L:V->U`, `M:U->V`.
In bases, both traces are `sum_(i,j)L_(i,j)M_(j,i)`.  Iteration proves the
lemma.  No inverse and no bilinear form occurs.

Exact maximal-string gluing gives, for a cyclic arm word
`w=X_1...X_r`,

```text
Z(w)=sum_(s=0,1) q^s tr_(V_(X_1)^s)
       (A_(X_1X_2) A_(X_2X_3) ... A_(X_rX_1)).             (2.1)
```

The factor `q^s` counts the common central simple once.  Formula `(1.4)`
makes every displayed trace an honest endomorphism trace on one sector.

For a four-arm algebra with two incoming and two outgoing arrows, the
complemented word `bar(w)` is a cyclic rotation of `w`.  Up to rotation the
only binary necklaces are `IIOO` and `IOIO`, and complementing rotates each.
Lemma 2.1 therefore proves

```text
Z(w)=Z(bar(w))                                                (2.2)
```

for every balanced clean four-arm cell.  In the crossing convention
`w=IOOI`, the complemented word is `OIIO`, a two-step rotation.  Splitting
the four factors after two steps gives exactly `(0.2)--(0.3)`.

This explains both strengths and limitations of the result.  The proof sees
the full nonpalindromic polynomial `(0.4)`, so it is not secretly using rank
palindromy.  But every balanced isolated four-arm word is self-opposite up to
cyclic relabelling.  Thus `(2.2)` is the exact local laboratory identity, not
a proof for a genuinely chiral network of adjacent crossings.

For comparison, direct expansion of `(2.1)` on all sixteen four-letter arm
words shows that equality with the complemented word holds for precisely the
six balanced words.  For example,

```text
Z(IIIO)-Z(OOOI)
 =-q^3(1+q)^2
   (2q^7+4q^6+6q^5+6q^4+7q^3+4q^2+3q+1),                  (2.3)
```

so there is no orientation-free four-factor trace theorem once the central
gentle `2-in/2-out` hypothesis is removed.

## 3. Why this is the appropriate Iyama-ladder shadow

Iyama's invertible-ladder theorem pairs the radical layers of a right ladder
with the reversed layers of a left ladder.  At that object/module level the
transpose operation is genuine.  Passing to quotient-closed boundary states
performs two nonlinear operations:

```text
positive-part / wall acceptance, then summation of the long-module channel.
                                                                    (3.1)
```

The sink and source turns show that `(3.1)` destroys local invertibility.  It
is therefore unsafe to interpret a Nakayama pair of objects as a permutation
or nondegenerate pairing of the six closed-state basis vectors.

The rectangular trace construction uses less and survives.  Keep the two
half-ladders as maps between their boundary sectors, compose them in the two
orders, and only then take the trace.  This is formally the same `LM/ML`
operation that underlies the audited Euler projection identities, but here it
is applied to the exact Boolean boundary transfer rather than to a signed
first moment.  In particular, it does not demand pointwise matching of
accepted faces.

## 4. No nonzero local bilinear intertwiner

For a self-contained certificate, in the state order `(1.1)` the unweighted
incoming and outgoing turn matrices are

```text
K_II =
[1 0 1   1   0   0]
[0 1 0   0   1   1]
[1 0 1+q 1+q 0   0]
[1 0 1+q q   0   0]
[0 1 0   0   1+q 1+q]
[0 1 0   0   1+q q],

K_OO =
[1 1 0 0   0 0]
[1 1 0 0   0 0]
[0 0 1 1   1 1]
[0 0 1 1+q 1 1+q]
[0 0 1 1   1 1]
[0 0 1 1+q 1 1+q].                                         (4.1)
```

Define `A_II,A_OO` from `(1.3)`.  Their characteristic polynomials are

```text
chi_II(lambda)=f(lambda)^2,

f(lambda)=lambda^3-(q^3+q^2+q+1)lambda^2-q^4 lambda+q^4,

chi_OO(lambda)=lambda^3(lambda-q-1)
 [lambda^2-(q^3+2q^2+2q+1)lambda+q^2(q+1)^2].              (4.2)
```

Their resultant is

```text
Res(chi_II,chi_OO)
 =q^40(2q+1)^2(q^2+q+1)^2
  (2q^7+6q^6+8q^5+8q^4+10q^3+9q^2+5q+1)^2,               (4.3)
```

which is nonzero in `Q(q)` (and for every positive real specialization of
`q`).  The standard Sylvester criterion now proves the claim: a nonzero
solution of

```text
A_II^T B=B A_OO                                             (4.4)
```

would give a common eigenvalue of `A_II^T` and `A_OO` over an algebraic
closure.  Equation `(4.3)` says there is none, so `B=0`.

This is stronger than the determinant/rank obstruction.  It excludes a
singular Euler form, an incidence pairing, or any other fixed bilinear
intertwiner on the scalar six-state spaces.  The same calculation before the
boundary weights also has nonzero resultant

```text
q^8(5q+4)^2(10q^2+15q+24)^2,                                (4.5)
```

so the conclusion is not an artifact of normalization.

The hereditary `A_3` Green-star obstruction is the face-level version of the
same warning: there is a real face with transposed border minors `Q=1,S=0`
although every surrounding principal minor is `1`.  Neither `(4.3)` nor the
rectangular trace lemma tries to turn that zero into a pointwise reciprocal
zero.  In `(0.3)` a one-sided local contribution may travel through a
different intermediate boundary state before the cyclic sum is taken.

## 5. The next finite square target

For two adjacent crossings, the six-state interface has already summed out a
length-two boundary string needed by the neighboring Horn rule.  The honest
row and column state spaces are fiber products of full `A_3` closed-state
spaces over their repeated common `A_2` restriction:

```text
B_row={(U_0,U_1): U_0|A2=U_1|A2},
B_col={(V_0,V_1): V_0|A2=V_1|A2}.                            (5.1)
```

Forbidden-cover and forced-boundary channels must remain unsummed.  A useful
finite theorem would construct, sector by sector,

```text
L_s:B_col^s -> B_row^s,        M_s:B_row^s -> B_col^s       (5.2)
```

from the four central `A_4` cells and prove that the Q and reversed square
contractions are respectively

```text
tr_(B_row^s)(L_sM_s),          tr_(B_col^s)(M_sL_s).        (5.3)
```

Then equality would be formal, while the maps could be noninvertible and the
two spaces could have different dimensions.  This is compatible with, rather
than contradicted by, the exact single-line ranks `18` and `8`.

Equation `(5.3)` is a proposed sharply finite target, not a proved adjacent-
crossing theorem.  Merely asserting such a factorization for every maximal-
string network would be target-strength.  Iyama's recursion and invertible-
ladder diagrams are plausible tools for constructing the two maps before the
Boolean channels in `(3.1)` are summed.

## Proposed ledger changes

None without owner instruction.  If later recorded, the sectorwise rectangular
trace formulation `(0.1)--(0.3)` is a conceptual proof of the already known
balanced four-arm transfer, not a new class theorem.  Record `(4.2)--(4.5)` as
a proved obstruction: there is no nonzero bilinear adjoint/intertwiner between
the canonical scalar incoming- and outgoing-turn transfers.  Keep the repeated-
boundary square factorization `(5.1)--(5.3)` explicitly open.
