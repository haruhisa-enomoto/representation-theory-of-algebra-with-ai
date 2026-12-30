# One-socle factor correction and exact compensation

Date: 2026-08-22T03:18:51+09:00

Agent: Codex (GPT-5.6)

Correction: the provisional width inequality `C_w>=m_w` stated later in
this note is false.  A bipartite `E_8` one-arrow factor has
`(m_w,C_w,T_w,Delta_w)=(5,3,18,21)`.  The exact identities in §§1--2 remain
valid only after one further terminology/counting correction: the Schur term
can also contain ambient meshes lost on passage to the quotient.  In
particular, its description as exactly `c_w-r_w` and the corresponding
combinatorial formula for `T_w` are false for `k[x]/(x^2) -> k`.  The block
identity and Euler-pairing identities remain valid.  The full correction is
recorded in
[`2026-08-22-051652-one-socle-schur-boundary.md`](2026-08-22-051652-one-socle-schur-boundary.md),
and the earlier width correction is recorded in
[`2026-08-22-035737-width-split-refutation.md`](2026-08-22-035737-width-split-refutation.md).

## Scope

Let `A` be a basic representation-finite bound path algebra over an
algebraically closed field, let `0 != w in rad A` span a one-dimensional
two-sided ideal, and put

```text
B=A/(w),                 C=ind B,                 D=ind A \ ind B.
```

Write all Hom matrices with sources indexing rows and targets indexing
columns.  Let `H_A` and `H_B` be the Hom matrices of `A-mod` and `B-mod`,
`K_A=H_A^(-1)`, and

```text
K_D=(K_A)|_(D x D),      h=K_D^(-1).
```

The earlier quotient-factor calculation identifies `h` with the Hom matrix
of `Q=(A-mod)/[B-mod]` on `D`.  For `X in D` put

```text
R(X)=X_w={x in X : xw=0},          L(X)=X/Xw,
u_X=|R(X)|_oplus,                  v_X=|L(X)|_oplus,
rho_X=u_X-1,                       lambda_X=v_X-1,
d_X=dim_k Xw,
```

where `|-|_oplus` counts indecomposable summands with multiplicity.  The
one-socle drop is

```text
Delta_w=chi(A-mod)-chi(B-mod)=rho^T K_D lambda.                 (1)
```

This note records an exact second decomposition of `(1)`, obtained while
reconciling Claude's factor-category and shelling calculations with the
intrinsic finite-hammock route.  No covering category occurs.

## 1. The block correction

Let `U` and `V` be the nonnegative integral matrices whose `X`-columns are
the decomposition vectors in `ind B` of `R(X)` and `L(X)`, respectively.
Adjunction gives

```text
H_(C,D)=H_B U,                    H_(D,C)=V^T H_B.              (2)
```

Indeed, for `Z in ind B` and `X in D`,

```text
Hom_A(Z,X)=Hom_B(Z,RX),           Hom_A(X,Z)=Hom_B(LX,Z).
```

Taking the `C x C` block in the inverse of `H_A` and using `(2)` gives the
matrix identity

```text
(K_A)_(C,C)=K_B+U K_D V^T.                                      (3)
```

This is stronger than the scalar drop formula: it is the full change of the
mesh operator on the retained indecomposables.

Let `c_w` be the number of irreducible arrows of `Gamma_B` which are not
arrows of the full `C`-subquiver of `Gamma_A`, counted with multiplicity.
Let `r_w` be the number of almost-split meshes of `B-mod` which are not
inherited from `A-mod`.  An ambient irreducible between two `B`-modules stays
irreducible in `B-mod`, and an ambient almost-split sequence whose two end
terms are in `B-mod` has all three terms in `B-mod`.  Therefore the total
entry sum of `(K_A)_(C,C)-K_B` is exactly `c_w-r_w`.  Since the column sums of
`U` and `V` are `u` and `v`, `(3)` yields

```text
C_w:=c_w-r_w=u^T K_D v=(rho+1)^T K_D(lambda+1).                 (4)
```

Thus the new-arrow/new-mesh correction is the *full* standard--costandard
Euler pairing over the one-socle factor category; the already known drop
`(1)` is its reduced pairing.

## 2. Intrinsic term and exact compensation

Let

```text
N_D=|D|,
a_D=#(ambient AR arrows with both ends in D),
x_D=#(ambient AR arrows with exactly one end in D),
```

again with multiplicity.  Since `A` and `B` have the same rank,

```text
Delta_w=2N_D-a_D-x_D+c_w.
```

Consequently `(4)` gives the exact decomposition

```text
Delta_w=T_w+C_w,
T_w=2N_D-a_D-x_D+r_w.                                           (5)
```

Equivalently, putting `q=1^T K_D 1`, expansion of `(1)` and `(4)` gives

```text
T_w=q-u^T K_D 1-1^T K_D v.                                    (6)
```

The formula explains the global cancellation seen in the thin-poset
diagnostic.  New relative meshes contribute on the `B` side through `C_w`,
while the ports of the deleted hammock contribute through `T_w`; neither
piece is separately the deletion drop.

The functor `F_w(X)=Xw` has kernel ideal `[B-mod]`, so it is faithful on `Q`.
It is represented by `P_i` and corepresented by `I_j`.  Hence its positive
dimension vector satisfies

```text
K_D^T d=e_(P_i),                    K_D d=e_(I_j).               (7)
```

Thus `Q`, together with `d`, is a finite generalized hammock with a unique
source and sink and nondegenerate source--sink composition pairing.  Put

```text
m_w=max_(X in D) d_X.
```

The first computations below suggested the sharper intrinsic pair

```text
T_w >= -m_w,                       C_w >= m_w.                   (8)
```

This suggestion was subsequently refuted: `C_w>=m_w` fails for the
bipartite `E_8` example linked above.  Formulae `(1)`--`(7)` do not depend on
`(8)` and remain exact.

## 3. Closed diagnostics

The diagnostic

```text
uv run python .research-scratch/magnitude-module-categories/
  claude-layer-hammock/s5_factor_profile.py
```

uses the Python `qpa` binding over `GF(2)`, right-module conventions, AR
knitting with cap `400`, and the already closed S5 census.  It verifies `(5)`
in all 228 raw S5 records (217 after removing the S5 census's duplicate
presentations).  The earlier factor diagnostic supplies 134 records over the
48-algebra mixed corpus.  Both bounded corpora happened to satisfy `(8)`;
they do not support a general assertion after the `E_8` refutation.

For the S5 run the lower values by width are

```text
m_w             1      2      3
min T_w        -1     -2      2
min C_w         1      2      5.
```

The 134-record run has 131 thin records.  There `m_w=1`, `T_w=-1`, and
`C_w=Delta_w+1`.  Its three nonthin records have

```text
(m_w,Delta_w,C_w,T_w)=(2,2,2,0), (2,3,5,-2), (2,3,5,-2).
```

The S5 output includes widths up to three and drops up to ten.  The exact
identity holds in every record; `c_w<r_w` never occurs.

These are bounded computations and the extrapolation `(8)` is false.  The
original mixed run used the fields and presentations recorded by its source
census; the S5 run used `GF(2)`.  The session's QPA compatibility gate passed
with the Python binding backed by qpa-rust commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99` (the smoke computation uses
`GF(5)`).

## 4. Failed local strengthenings

When `d=1`, `Q` is the incidence category of a bounded poset.  In all 60
nontrivial thin records one has the boundary identity

```text
Delta_w
 = sum_(Z->X, Z in C, X in D) lambda_X
   - sum_(Y in D, Y relative-projective) lambda_Y,               (9)
```

and its dual using `rho`.  Threshold Hall dominance holds globally in all
60 records.  However:

- the interval attached to a single `B`-summand can have defect `-1`;
- sourcewise boundary dominance fails in 39 groups;
- the dual targetwise dominance fails in 33 groups.

The reason is categorical, not an ordering artifact.  Applying `L` to an
ambient source or almost-split sequence gives a generally nonminimal
relative sequence in `B-mod`.  Identity summands cancel through successive
relative sequences, so compensation propagates through the retained AR
quiver.  A proof cannot match an entry to a boundary arrow label by label or
source by source.

The tempting inequality `Delta_w` greater than or equal to the ordinary
Ringel--Vossieck hammock excess is also false in four S5 records.  The full
factor-category boundary data, rather than the composition hammock excess or
its width alone, are the surviving intrinsic data.

## 5. Corrected proof target

Put `a=u^T K_D 1`, `b=1^T K_D v`, and `q=1^T K_D 1`.  Formula `(6)` gives

```text
Delta_w=C_w+q-a-b.
```

The corrected diagnostics find `a=b=e`, `q>=e`, and `C_w>=e`; see the
correction note for their exact scope.  The live target is to interpret the
two charges as Nakayama-paired boundary counts and prove those two charge
bounds.  No assertion involving the hammock maximum `m_w` remains active.

## Canonical implications

- Add the block correction and exact compensation identities as a
  `proved/agent` claim.
- Replace the earlier open request for a structural description of
  `Gamma_B` by the boundary-charge problem in the correction note.
- Record the intervalwise and sourcewise thin-poset attacks as closed; a
  global rejection-ladder argument remains the viable version of this route.
