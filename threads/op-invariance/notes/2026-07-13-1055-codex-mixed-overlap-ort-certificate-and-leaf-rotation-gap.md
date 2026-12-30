Date: 2026-07-13 10:55 JST
Agent: codex
Type: computation

# Mixed-overlap one-step bilinear identity: exact ORT certificate through five vertices and the precise leaf-rotation gap

## Result

Let `H_omega` be an arbitrarily oriented type-A line on overlap vertices
`z_1,...,z_e`.  Let `W_R` and `W_L` be its two one-vertex hereditary line
extensions at `z_1`, with boundary arrows

```text
y -> z_1                    and                    z_1 -> w.
```

For a quotient-closed overlap state `E`, put

```text
G_R(E;q) = sum_(C in L_Q(W_R), C|H=E) q^(|C|-|E|),
G_L(E;q) = sum_(C in L_Q(W_L), C|H=E) q^(|C|-|E|).
```

The graded two-walk bilinear identity

```text
sum_E q^|E| G_R(E;q)G_L(E;q)
  = [e+2]!_q^2/[e+1]!_q                                  (BI_omega)
```

was checked exactly for **every orientation on `1 <= e <= 5` overlap
vertices** (31 oriented overlaps).  In particular, the first genuinely
mixed overlaps `RL` and `LR` at `e=3` both give

```text
[5]!_q[5]_q
 = 1 + 5q + 14q^2 + 29q^3 + 49q^4 + 70q^5 + 86q^6
   + 92q^7 + 86q^8 + 70q^9 + 49q^10 + 29q^11
   + 14q^12 + 5q^13 + q^14.                               (1.1)
```

This upgrades the previous `q=1` mixed-overlap controls to the full graded
identity on the stated finite scope.  It is an exact Weyl-group computation,
not a finite-field representation census.

Artifacts:

* `experiments/op-invariance/mixed_overlap_ort_bilinear_certificate.py`;
* `data/op-invariance/mixed_overlap_ort_bilinear_certificate.json`;
* `results/op-invariance/mixed_overlap_ort_bilinear_certificate.md`.

Exact command:

```text
bash tools/uv-run python experiments/op-invariance/mixed_overlap_ort_bilinear_certificate.py
```

The JSON records all profiles and, for `RL/LR`, the contraction separately
over each overlap rank.

## Why the calculation is exact

For a hereditary type-A line with `n` vertices, ORT Theorem 2.2 identifies
the quotient-closed subcategories with `W(A_n)=S_(n+1)`: the modules missing
from the category labelled by `u` are exactly the slots in the leftmost
reduced subword for `u` in `c^infinity`.  This is stated in the checked TeX
source

```text
references/items/papers/oppermann-reiten-thomas-quotient-closed-subcategories-of-quiver-representations/source/arxiv_2014-01-10.tex
```

at lines 469--500; the right-module/algebraically-closed-field conventions
are at lines 261--267 and 305ff.  Consequently

```text
|C_u| = binom(n+1,2) - ell(u).                              (2.1)
```

The script uses the shared exact implementation
`lib/python/subcat/ort_linear_a.py`.  For each `u in S_(e+2)` it computes the
kept interval roots, restricts to roots supported on `z_1,...,z_e`, and adds
the weight in (2.1), normalized by `|E|`.  Thus it constructs the two exact
fiber polynomials, not merely their total cardinalities.  The contraction is
then integer polynomial arithmetic.  The controls

```text
# states of H_omega = (e+1)!,
# categories of each extension = (e+2)!
```

hold in every row, and the target polynomial is computed independently as
the exact quotient `[e+2]!_q^2/[e+1]!_q`.

By the proved two-walk Gluing Lemma, the left side of `(BI_omega)` is exactly
the Q-profile of the string algebra obtained by gluing the two lines and
killing the turn `y -> z_1 -> w`.  Passing to the opposite complements every
letter of `omega` and exchanges the two boundary senses.  Since the certified
scope contains both `omega` and its complement, graded OP is therefore
verified computationally for all these one-step mixed-overlap algebras.  In
particular `RL` and `LR` give the first mixed-overlap cases beyond the uniform
theorem.

## The exact Coxeter lemma which would remove the bound

The calculation isolates a clean orientation-free statement.  Put

```text
W = W(A_(e+1)),      J = {s_2,...,s_(e+1)},
W_J = W(A_e),        s = s_1,
```

and let `d` be the Coxeter word of the oriented overlap (with indices shifted
by one).  Since `s` commutes with every letter of `d` except `s_2`, the two
compatible ambient Coxeter words are, up to commuting adjacent commuting
letters,

```text
c_R = d s,                       c_L = s d.                 (3.1)
```

For `u in W`, let `K_c(u)` be the set of **kept** `c`-sorting roots lying in
the parabolic root subsystem `Phi_J^+`.  Then `(BI_omega)` is precisely the
following leaf-rotation identity:

```text
sum_(u,v in W; K_(ds)(u)=K_(sd)(v))
 q^(2D-ell(u)-ell(v)-|K_(ds)(u)|)
   = P_W(q)^2/P_(W_J)(q),                                  (LR)
```

where `D=|Phi^+(A_(e+1))|`.  This is now checked for every Coxeter word `d`
of type `A_e` through `e=5`.

`(LR)` is strictly smaller than general OP: it is exactly the one-step,
two-walk arbitrary-overlap sector.  A proof should be sought as a
length-preserving identity for the two cyclically shifted sorting networks
`ds` and `sd`, or as a parabolic/double-coset factorization.  It is not safe
to assume pointwise fiber transport under an overlap reflection.  Already at
`e=3`, changing `RR` to `RL` changes the direct fiber multiset: every direct
fiber for `RR` is `[5]_q`, whereas `RL` has fibers such as
`1+q+q^2+2q^3+q^4`.  Only the contracted aggregate survives.

## Correctness and scope

* Direct sums are not approximated by single-module quotients: ORT enumerates
  the actual quotient-closed subcategories.
* The ORT complement grading is used explicitly in `(2.1)`.
* The two boundary orientations are `R+omega` and `L+omega`; passing to the
  opposite complements `omega`, so both sides are present in the sweep.
* The result is `verified-computationally` for exactly `e<=5`.  General `(LR)`
  remains open in this note.

## Proposed ledger changes

None without owner instruction.  If recorded, add the exact bounded result:
the graded one-step mixed-overlap bilinear identity is
`verified-computationally` for all 31 orientations on at most five overlap
vertices, with the first mixed `RL/LR` profile `(1.1)`; record `(LR)` as the
precise unbounded Coxeter leaf-rotation lemma, not as proved.
