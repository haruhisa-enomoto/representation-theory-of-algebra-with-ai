Date: 2026-07-13 10:26 JST
Agent: codex
Type: proof

# Terminal-projective marked type-A identity, arbitrary internal arm senses; the all-L two-walk Q formula and the honest opposite-side residue

## Summary

The proposed marked hereditary-line identity is true, in the load-bearing
interpretation that the terminal attachment arrow points **into** `z_1` and
only the internal senses of the exterior arm vary.  In fact the multivariate
strengthening holds:

```text
sum_(C in L_Q(H)) q^|C| product_(j:F_j in C) beta_j
 = [e+k+1]!_q/[e+1]!_q
     product_(j=1)^e ([j]_q + q^j beta_j).                    (TML)
```

The proof is a parabolic decomposition of the exact ORT sorting-word
dictionary.  It shows pointwise, not merely after summation, that the marked
slot vector is independent of the internal exterior-arm orientation.

Coefficientwise beta-universality pairs (TML) with the graded inverse-gate
lemma.  Hence the quotient profile of the all-L two-walk algebra has the
factorial nerve formula for arbitrary internal orientations on **both**
exterior arms.

This does not yet prove OP for that enlarged family.  The opposite has its
uniform overlap pointing away from the old junction.  The genuinely mirrored
projective-chain version of (TML) is true, but the opposite-side fiber is not
a function of those projective-chain marks.  A small exact witness is given
below.  Thus the remaining theorem is a specific all-R bilinear identity,
not an isomorphism or a formal consequence of beta-universality.

## 1. Setup and theorem

Let `H=kQ` be hereditary of type `A_{k+e}` over an algebraically closed
field, with vertices in path order

```text
y_k, ..., y_1, z_1, ..., z_e.
```

The arrows internal to the `y` arm are arbitrary.  The terminal arrow and
overlap are fixed as

```text
y_1 -> z_1 <- z_2 <- ... <- z_e.                             (1.1)
```

For `1<=j<=e`, let

```text
F_j = [z_1,...,z_j].
```

These are precisely the indecomposable projectives at `z_j`.  Put
`N=k+e+1`, so the Weyl group is `W=S_N`, and put
`D=binom(N,2)=|ind H|`.

> **Terminal marked-line theorem.**  Identity (TML) holds for every
> `k,e>=1` and every internal orientation of the `y` arm.  In particular,
> on setting all `beta_j=beta`,
>
> ```text
> Z(beta)=sum_C q^|C| beta^(#(C intersect {F_1,...,F_e}))
>   = [e+k+1]!_q/[e+1]!_q
>       product_(j=1)^e([j]_q+q^j beta).
> ```

## 2. ORT slots and the terminal parabolic

The exact ORT convention is the complement convention: the missing
indecomposables of `C_w` are the positions in the leftmost reduced subword
of `c^infinity` for `w`, and

```text
|C_w| = D-ell(w).                                             (2.1)
```

See the local TeX source
`references/items/papers/iyama...` nowhere: the relevant source is
`references/items/papers/oppermann-reiten-thomas-quotient-closed-subcategories-of-quiver-representations/source/arxiv_2014-01-10.tex`,
lines 270--288 (missing-module word and grading by its length) and
454--504 (leftmost subword construction and Theorem 2.2).  Thus a marked
module is kept exactly when its ORT slot is skipped.

Let

```text
J={s_(k+1),...,s_(k+e)}.
```

Because (1.1) points into the terminal sink chain, a compatible sink-first
Coxeter word can be chosen as

```text
c = (s_(k+1) s_(k+2) ... s_(k+e)) b =: a b,                 (2.2)
```

where `b` is an arbitrary compatible Coxeter word for the `y` arm.  Indeed,
`s_(k+1)` must precede `s_k`, while the remaining terminal generators
commute past all upstream generators.  The first occurrence of
`s_(k+j)` is the projective `P_(z_j)=F_j`.  Consequently

```text
F_j in C_w
  iff the j-th letter of the initial block a is skipped
      by the left-descent scan for w.                         (2.3)
```

Every `w in W` has the unique left-parabolic decomposition

```text
w=u x,  u in W_J isomorphic to S_(e+1),  x in ^J W,
ell(w)=ell(u)+ell(x),                                         (2.4)
```

where `x` has no left descent in `J`.  During the initial scan `a`, every
remainder has the form `u' x`; length additivity gives

```text
ell(s u' x)<ell(u' x) iff ell(su')<ell(u')  (s in J).
```

Therefore the complete marked keep/skip vector in (2.3) depends only on
`u`, and not on `x` or on the upstream word `b`.  This proves the promised
pointwise orientation independence.

## 3. The record statistic and insertion product

Relabel `W_J` as `S_(e+1)`, with `a=s_1...s_e`.  For `u in S_(e+1)`, set

```text
p_i = position of the value i in u.
```

The left-descent scan successively compares `p_j` with `p_(j+1)`, swapping
when they are in decreasing order.  After the first `j-1` comparisons, the
entry carried at the `j`-th place is `max(p_1,...,p_j)`.  Hence

```text
the first s_j is skipped
  iff p_(j+1)>max(p_1,...,p_j),                               (3.1)
```

i.e. `j+1` is a new rightmost positional record among the values
`1,...,j+1`.

Build a permutation by inserting the new maximum `j+1` into a permutation
of `1,...,j`.  If `r` old entries lie to its left (`0<=r<=j`), then:

* the increment of the **complement** inversion number is `r`;
* (3.1) is true exactly at the rightmost insertion `r=j`; and
* all previous record indicators are unchanged.

Thus the insertion factor at stage `j` is

```text
1+q+...+q^(j-1) + q^j beta_j = [j]_q+q^j beta_j.             (3.2)
```

Writing `D_J=binom(e+1,2)`, we obtain

```text
sum_(u in W_J) q^(D_J-ell(u)) product_(j:F_j kept) beta_j
 = product_(j=1)^e([j]_q+q^j beta_j).                        (3.3)
```

The complementary-length polynomial of the minimal left-coset
representatives equals their usual Poincare polynomial (the finite
parabolic quotient has a longest element), so

```text
sum_(x in ^J W) q^(D-D_J-ell(x))
 = P_W(q)/P_(W_J)(q)
 = [e+k+1]!_q/[e+1]!_q.                                     (3.4)
```

Multiplying (3.3) and (3.4), using (2.1) and (2.4), proves (TML).  This
also audits the grading: the ORT word counts the missing set, so both the
parabolic and coset factors must use complementary length before their
palindromies are invoked.

## 4. Scope guard: the attachment arrow is load-bearing

If "arbitrary arm signs" is interpreted to include reversing the terminal
attachment arrow, the displayed claim is false at the smallest possible
case `k=e=1`.  For the reversed line `z_1 -> y_1`, marking `F_1=S_(z_1)`,
direct enumeration gives

```text
1 + q + q beta + 2q^2 beta + q^3 beta,
```

whereas the proposed product is

```text
[3]_q(1+q beta)
 = 1+q+q^2 + q beta+q^2 beta+q^3 beta.
```

Thus (TML) permits every **internal** exterior-arm sense, while retaining
the entry arrow `y_1->z_1`.

## 5. Consequence: arbitrary senses on both exterior arms, Q side

Let `A` be the two-walk string algebra obtained from the all-L overlap

```text
z_e -> ... -> z_1
```

by attaching an arbitrary internally oriented arm of length `k` with final
arrow `y_1->z_1`, an arbitrary internally oriented arm of length `m` with
first arrow `z_1->w_1`, and imposing the dead turn
`(y_1->z_1->w_1)=0`.  Let `U` be the entering maximal line and `V` the
leaving maximal line.

For an overlap state `E`, use normalized restriction fibers

```text
G_U(E;q)=sum_(C|overlap=E) q^(|C|-|E|),
```

and similarly for `V`.  Put

```text
sigma(E)={j:F_j in E}.
```

The graded inverse-gate lemma says

```text
G_V(E;q)=h_V(sigma(E);q)                                     (5.1)
```

for some function `h_V`, for every internal orientation of the leaving
arm.  This is the graded version of Lemma INV in
`2026-07-13-0345-claude-farsource-allL-k1-bilinear-proved.md`: a crossing
through `z_j` requires precisely the full overlap quotient gate `F_j`
(and hence its overlap quotients), while every remaining quotient boundary
and peak-stem rule lies in the exterior/crossing part.  Fixing `sigma`
therefore fixes the entire residual closure system; inserting `q` merely
grades its selected exterior elements.

Identity (TML), coefficientwise in the independent `beta_j`, says

```text
sum_(E:sigma(E)=S) q^|E| G_U(E;q)
 = K sum_(E:sigma(E)=S) q^|E|,                               (5.2)
K=[e+k+1]!_q/[e+1]!_q,
```

for every `S subseteq {1,...,e}`.  Pair (5.2) with the arbitrary function
`h_V(S;q)` from (5.1).  The Gluing Lemma then gives

```text
R_Q(A;q)
 = sum_E q^|E|G_U(E)G_V(E)
 = K sum_E q^|E|G_V(E)
 = [e+k+1]!_q [e+m+1]!_q/[e+1]!_q.                          (5.3)
```

The last equality is ORT for the hereditary line `V`, and is independent
of all its internal senses.  Thus (5.3) is a genuinely enlarged, fully
graded **Q-side** sector of the two-walk nerve formula.

## 6. Mirrored endpoint theorem and why it does not yet prove OP

There is a genuine mirrored form of (TML).  If the uniform overlap points
away from the junction,

```text
z_1 -> z_2 -> ... -> z_e,
```

and the exterior boundary arrow still enters `z_1`, order the overlap
projectives by support length

```text
H_j=[z_(e-j+1),...,z_e]  (1<=j<=e).
```

The sink-first Coxeter word begins with
`s_(z_e),s_(z_(e-1)),...,s_(z_1)`.  The same parabolic record proof, or
literal reflection of the line and its Coxeter graph, gives

```text
sum_C q^|C| product_(j:H_j in C) gamma_j
 = [e+k+1]!_q/[e+1]!_q
     product_(j=1)^e([j]_q+q^j gamma_j).                     (6.1)
```

This is the correct mirrored endpoint identity.  However it does not pair
with the leaving-arm fiber of the opposite algebra: that fiber is not
determined by the `H_j` indicators.

Here is a small exact obstruction.  Take `e=3`, a leaving exterior arm of
length two with its internal arrow directed toward its endpoint, and the
all-R overlap.  In overlap interval coordinates `(a,b)` on
`z_1,z_2,z_3`, the two quotient-closed states

```text
E_1={(0,0),(0,1),(1,1),(1,2),(2,2)},
E_2={(0,0),      (1,1),(1,2),(2,2)}
```

have the same projective-chain mask

```text
(H_3,H_2,H_1)=(false,true,true),
```

but their normalized leaving-arm fiber polynomials are respectively

```text
1+3q+6q^2+8q^3+8q^4+6q^5+3q^6+q^7,
1+3q+5q^2+5q^3+3q^4+q^5.
```

Conversely, the leaving fiber is controlled by the junction-prefix chain
`[z_1,...,z_j]`, but the entering-line polynomial marked by that chain is
not the scalar multiple in (TML).  Already for `e=2,k=1` with
`y_1->z_1->z_2`, its beta polynomial differs from the proposed product
(for example the coefficient of `q^2 beta` is `2`, whereas the product
gives `3`).

Therefore (5.3) alone cannot be applied to `A^op`.  No new OP class is yet
proved.  The precise remaining identity is the **all-R two-fiber bilinear
identity** coupling the entering fiber's projective/prefix boundary data to
the leaving fiber's prefix-gate data.  It is strictly stronger than either
one marked marginal, but much narrower than arbitrary string PV.

## Significance

The result proves the first arbitrary-internal-orientation extension of the
graded all-L interface mechanism and replaces the empirical
"extension-sense wash" by an exact ORT/parabolic theorem.  It enlarges the
proved Q-side nerve sector beyond the in-degree-one/opposite controls.
Because the all-R bilinear residue remains, string PV and general OP remain
open, and this note should not be recorded as a two-walk OP class theorem.

## Proposed ledger changes

None without owner instruction.  If later recorded:

* add (TML), including its multivariate and grading statements, as
  `proved/agent` support for row 24;
* record (5.3) as a Q-side factorial nerve theorem for all-L overlap and
  arbitrary internal senses on both exterior arms;
* keep OP for that enlarged family, row 24 in full, and string PV open;
* list the all-R two-fiber bilinear identity from Section 6 as the exact
  next local obstruction.
