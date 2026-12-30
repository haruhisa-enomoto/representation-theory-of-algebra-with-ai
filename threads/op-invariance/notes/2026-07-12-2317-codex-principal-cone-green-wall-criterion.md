Date: 2026-07-12 23:17 JST
Agent: codex
Type: proof

# Fixed principal-cone criterion for the two old-wall conditions

## 0. Outcome

The factor-ladder condition can be linearized using one **fixed ambient**
mesh matrix.  This is sharper than merely observing that the two factor
Green matrices transpose: it removes the deletion-dependent zero-middle
wall convention from the final oracle.

Let `A` be a basic representation-finite finite-dimensional algebra over an
algebraically closed field, let `V = ind A`, and use right modules.  In the
basis `V`, write

```text
Phi = 1 - Theta+ + Tau+
```

for the ambient plus mesh matrix (columns are the vectors `phi+ X`).  Put

```text
h_X = dim_k X,
alpha = Phi^T h = 1_P,       beta = Phi h = 1_I.                 (0.1)
```

Here `P,I` are the original indecomposable projective and injective walls.
The last equalities follow from exactness of the ambient almost-split
sequences; at a projective the defect is `dim top P = 1`, and dually at an
injective it is `dim soc I = 1`.  Over a non-split field the same statement
uses positive wall weights, which does not change any support test below.

For `D subset V`, let `M_D = Phi[D,D]`, and regard strict inequalities as
coordinatewise.  Then:

> **Theorem PC (principal-cone old-wall criterion).**  Put
> `K = V minus D`.  With the empty-set inequalities understood vacuously,
>
> ```text
> K is quotient-closed
> iff M_D is nonsingular and M_D^(-T) alpha_D > 0;                (PC-Q)
>
> K is submodule-closed
> iff M_D is nonsingular and M_D^(-1) beta_D > 0.                 (PC-S)
> ```

Thus graded OP is exactly the assertion that, for every `d`, the number of
`d`-element principal coordinate cones of `Phi^T` containing `alpha_D` in
their relative interiors equals the analogous number for `Phi` and
`beta_D`.

This remains an equivalent-strength global target, not a proof of OP.  Its
advantage over the factor Green formulation is that `Phi`, `alpha`, and
`beta` are fixed once and for all.

## 1. Sources used

The relevant statements are all in the TeX/OCR sources already audited in
the campaign.

- Factor categories are tau-categories:
  `references/items/arxiv/math0307392v1/source/TAU4new.tex`, lines 400--405,
  and the precise restriction/zero-middle rule in
  `references/derived/text/iyama-tau-categories-ii.txt`, lines 395--436.
- A tau-category with a positive right additive function is strict:
  `TAU4new.tex`, lines 451--470 (Theorem XBA, `(3) iff (4)`).
- In an artinian strict tau-category, every right additive function is the
  unique nonnegative combination of the projective Hom-length functions:
  `TAU4new.tex`, lines 882--896 (Theorem XDC(1)).
- The factor-Hom/direct-sum trace identity and the uniform ladder coverage
  law were independently proved/audited in
  `2026-07-12-1718-codex-factor-hom-correction-and-ladder-law-audit.md`.

Artinianness of the factor here is automatic, not an extra hypothesis:
`Cbar_D = (mod A)/[add K]` has the finite object generator `direct-sum D`,
and its endomorphism ring is a finite-dimensional quotient of a
finite-dimensional `k`-space.

## 2. Proof of (PC-Q)

Let `Cbar_D = (mod A)/[add K]`.  There is only one discrepancy between the
principal ambient matrix `M_D` and the actual plus mesh matrix `Phi_bar_D`:
if

```text
x, tau x are in D,              theta+ x has no summand in D,              (2.1)
```

then the restriction theorem makes `x` a factor-projective with zero middle,
so the actual factor column is `e_x`, whereas the ambient principal column
still contains `e_x + e_(tau x)`.

First assume `K` is quotient-closed.  The direct-sum-safe trace identity gives

```text
H_K(w) = w/t_K(w)  isomorphic to  Cbar_D(A,w).
```

Quotient-closedness says that this space is nonzero for every `w in D`.
Set

```text
y_w = dim_k Cbar_D(A,w) > 0.                                    (2.2)
```

Evaluating the factor tau-sequence at `A` gives

```text
Phi_bar_D^T y = alpha_D.                                        (2.3)
```

Indeed, the simple functor at `x` evaluates nontrivially on `A` exactly when
`x` is an original deleted projective; since `A` is basic and `k` is
algebraically closed, that evaluation has dimension one.

Condition (2.1) cannot occur: the factor ladder of `x` is `x,0,0,...`, so it
never reaches an original deleted projective (and `x` itself is not an
original projective).  By the ladder coverage law this contradicts
quotient-closedness.  Hence `Phi_bar_D = M_D`.

The vector `y` is a positive right additive function on the finite factor
tau-category.  Theorem XBA makes the factor strict, and Theorem XDC(1) makes
its mesh operator invertible.  Therefore

```text
y = M_D^(-T) alpha_D > 0,
```

which proves the forward implication.

Conversely, assume `M_D` is nonsingular and

```text
y := M_D^(-T) alpha_D > 0.                                      (2.4)
```

Condition (2.1) is again impossible: its `x`-coordinate in
`M_D^T y = alpha_D` would read

```text
y_x + y_(tau x) = 0
```

(or `2 y_x = 0` when `tau x = x`), because `x` is not an original
projective.  Thus `M_D = Phi_bar_D`, and (2.4) is a positive right additive
function on the factor tau-category whose defect coefficients vanish at
every newly created factor-projective.

By Theorem XBA the factor is strict.  Theorem XDC(1) then gives the exact
decomposition

```text
y_w = sum_(p in P intersect D) alpha_p *
      length_(Cbar_D(p,p)) Cbar_D(p,w).                          (2.5)
```

All summands are nonnegative, and `y_w > 0`; hence every `w in D` is hit by
some original deleted projective `p`.  The factor-Hom identity (equivalently,
the ladder coverage law) says precisely that `K` is quotient-closed.  This
proves (PC-Q).  Applying the argument to the opposite category proves
(PC-S).

This last step also closes a possible boundary gap: the proof does not infer
right rejectivity merely from the numerical support of an arbitrary additive
function.  Strictness plus Iyama's exact Hom-length decomposition (2.5)
recovers the actual old-projective Hom coverage.

## 3. Coxeter form of the missing matrix axiom

Theorem PC invites a pure principal-matrix proof, but very strong generic
matrix hypotheses are insufficient (section 4).  The representation-theoretic
structure can be packaged by

```text
C = Phi^(-T) Phi.                                                (3.1)
```

For every nonprojective `x`, mesh admissibility says that row `tau x` of
`Phi` is the transpose of column `x`.  Hence

```text
C e_x = e_(tau x)                       (x not in P).             (3.2)
```

For each projective `p`, let `nu p` be its corresponding injective.  The
standard duality

```text
Hom_A(p,X) is dual to Hom_A(X,nu p)
```

says that row `p` of `G = Phi^(-1)` equals column `nu p`.  Therefore

```text
C^(-T) e_p = Phi Phi^(-T) e_p = e_(nu p)       (p in P),         (3.3)
beta = C^(-T) alpha.                                             (3.4)
```

Equations (3.2)--(3.3), together with the mesh sign pattern
`Phi = 1-Theta+Tau` and `G >= 0`, are the sharply isolated extra structure.
A viable global linear route is now:

> prove the principal-cone profile identity (PC-Q) = (PC-S) for matrices
> satisfying the AR mesh/Coxeter axioms (3.2)--(3.3).

This is still OP-strength for module-realizable AR matrices, so it must not
be recorded as a solved reduction.  It does, however, state exactly what a
principal-pivot, oriented-matroid, or toppling proof has to use.

## 4. A sharp obstruction to a generic Green-matrix proof

Consider

```text
      [ 1  0  0  0 ]                    [ 1  0  0  0 ]
Phi = [ 1  1 -1 -1 ],       Phi^(-1) =  [ 0  1  1  1 ].          (4.1)
      [ 0  0  1  0 ]                    [ 0  0  1  0 ]
      [-1  0  0  1 ]                    [ 1  0  0  1 ]
```

Take `h=(1,1,1,1)^T`.  Then

```text
alpha = Phi^T h = (1,1,0,0)^T,
beta  = Phi h   = (1,0,1,0)^T.                                  (4.2)
```

This example has all of the tempting soft hypotheses:

- `Phi^(-1)` is a nonnegative integral matrix;
- every principal minor of `Phi` is `1` (so every principal block is
  nonsingular and `Phi` is principally unimodular/P);
- `h` is positive;
- `alpha,beta` are nonnegative `0/1` wall vectors with equal support size.

Nevertheless the principal-cone profiles are

```text
Q: (1,2,2,2,1),             S: (1,2,3,1,1).                     (4.3)
```

A hand-checkable list of the nonempty good principal sets is

```text
Q: {0},{1}; {1,2},{1,3}; {0,1,3},{1,2,3}; {0,1,2,3},
S: {0},{2}; {0,2},{0,3},{1,2}; {0,2,3};       {0,1,2,3}.
```

The matrix is not an AR mesh matrix.  For example, if the support of
`alpha` were the projective wall, column `0` would be a projective column
but has the positive off-diagonal entry `Phi_(1,0)=1`, impossible for a
column `e_p-theta^+p`.  Equivalently, columns at nonprojectives of
`Phi^(-T)Phi` are not the unit vectors required by (3.2).

Thus transpose symmetry of factor Green matrices, positivity, integrality,
principal unimodularity, and balanced wall sizes do not prove OP.  Any
successful linear/toppling argument must genuinely exploit the mesh/Coxeter
dynamics (or an equally strong representation-theoretic substitute).

## 5. Toppling interpretation

The criterion also gives a precise form of the Iyama rejection/toppling
analogy.  Solving

```text
M_D^T y = alpha_D,                 y > 0
```

is the simultaneous principal toppling which cancels the old-projective
configuration on `D`.  For a quotient-closed `K`, `y_w` is the dimension of
the quotient `w/t_K(w)`, so `0 < y_w <= h_w`.  Writing `u=h-y` (and extending
`y` by zero on `K`) gives

```text
0 <= u <= h,
K = {x : u_x=h_x},
(Phi^T u)_x=0 whenever u_x<h_x.                                  (5.1)
```

The S-side is the transpose system with `Phi`.  Hence OP asks for equality
of the face-interior solution counts of two adjoint bounded toppling
systems.  The counterexample above shows that adjointness alone is not
enough; (3.2)--(3.3) are the likely source of a state-dependent
Nakayama-characteristic pivot.

## Proposed ledger changes

None without owner instruction.  If the owner records this route, Theorem PC
is `proved/agent`; the AR-matrix principal-cone identity in section 3 remains
explicitly open and equivalent-strength.  Section 4 should be recorded only
as an obstruction to generic matrix proofs, not as a counterexample to OP or
to translation-quiver reversal.
