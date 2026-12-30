# The intrinsic deletion term from Iyama's thin-peak tau category

Date: 2026-08-22T13:24:34+09:00
Agent: Codex (GPT-5)

## Purpose

This note replaces the Ringel--Vossieck length inequality in the directed
primitive-deletion proof by an Iyama tau-category argument.  No hammock
classification or hammock-to-poset theorem is used.  The only separate
boundary input is the elementary von Hohne estimate for a
representation-directed algebra; its quadratic-form proof does not use
hammock theory.

Let `A` be a basic representation-finite representation-directed algebra
over an algebraically closed field, let `S` be simple with projective cover
`P`, and put

```text
B=A/AeA,                    C=B-mod,
Q=(A-mod)/[C].
```

The nonzero indecomposables of `Q` are the indecomposable `A`-modules `X`
with

```text
d_X=[X:S]=dim Q(P,X)>0.
```

Write `theta`, `tau`, and

```text
phi=1-theta+tau
```

for the mesh operators of `Q`, and regard `d` as a column vector.

## 1. Iyama reconstructs the whole Hom function

The category `Q` is a finite strict tau-category.  Iyama's radical-layer
recurrence is

```text
theta_0 X=X,
theta_1 X=theta X,
theta_n X=(theta theta_(n-1)X-tau theta_(n-2)X)_+.
```

It constructs the projective covers of the radical layers of the
representable functor.  In particular, Iyama IV, Theorem 4.3, gives

```text
phi(sum_(n>=0) theta_n X)=X.
```

Thus, if `H_Q` is the matrix
`(dim Q(X,Y))_(X,Y)`, then

```text
H_Q=phi^(-1).                                           (1)
```

For the distinguished source `P` and sink `I=I(S)`, this gives

```text
phi^T d=e_P,                  phi d=e_I,
d_P=d_I=1.                                             (2)
```

Consequently, with `z=d-1`,

```text
1^T phi 1-1=z^T phi z.                                (3)
```

Indeed, the four terms in the expansion of the right side are
`1,1,1,1^T phi 1`.  Formula (3) is useful as an exact translation, but
ordinary positivity of the quadratic form is false and is not used below.

## 2. Thin peak tau-categories

We use the following tau-categorical lemma.

### Lemma (thin-peak Euler inequality)

Let `D` be a finite connected graded strict tau-category over an
algebraically closed field.  Assume:

1. its Auslander--Reiten quiver has a unique source `P` and a unique sink
   `I`;
2. `F=D(P,-)` is faithful and `d_X=dim F(X)` is positive on every
   indecomposable;
3. `d` is additive, with unit defects at `P` and `I`; and
4. `d_X=1` on every tau-projective and every tau-injective vertex.

Put `phi=1-theta+tau`.  Then

```text
1^T phi 1-1>=0,                                        (4)
```

and equality holds exactly when `d_X=1` for every indecomposable `X`.

The statement is intrinsic to `D`: by (1), both `phi` and `d` can be
recovered from its finite translation quiver.

### Proof: the mesh sweep

Let the grading levels be `D_0,...,D_L`, with `P` in `D_0` and `I` in
`D_L`, and let `G_j` be the bipartite multigraph of arrows from `D_j` to
`D_(j+1)`.

Every tau-projective vertex `X` other than `P` is a leaf on its entering
slice.  Indeed, additivity and `d_X=1` give

```text
1=d_X=sum_(Y->X) m(Y,X)d_Y,
```

so there is exactly one entering arrow, of multiplicity one, and its
source also has `d=1`.  Dually, every tau-injective vertex other than `I`
is a leaf on its leaving slice.

Now `G_0` is a tree: every vertex of `D_1` is tau-projective and is joined
once to `P`.  Suppose `G_(j-1)` is a tree.  Translation identifies each
non-tau-projective vertex of `D_(j+1)` with a non-tau-injective vertex of
`D_(j-1)` and identifies their incident arrows with `D_j`.  Therefore
`G_j` is obtained from `G_(j-1)` by

1. deleting its tau-injective leaves in `D_(j-1)`;
2. translating the remaining vertices and edges; and
3. adjoining the tau-projective leaves in `D_(j+1)`.

Deleting leaves from a tree and adjoining leaves preserves the tree
property (until the terminal singleton is reached).  Hence every `G_j` is
a tree.  If `v_j=|D_j|` and `a_j` is the number of its arrows, with
multiplicity, then

```text
a_j=v_j+v_(j+1)-1.
```

Writing `N,A_1,p` for the numbers of vertices, arrows, and tau-projective
vertices of `D`, summation gives

```text
A_1=2N-L-2.
```

There is one mesh for every non-tau-projective vertex, so

```text
1^T phi 1-1
 =N-A_1+(N-p)-1
 =L-(p-1).                                             (5)
```

### Proof: Iyama realization and the length bound

Let `M` be an additive generator of `D`.  Then
`D` is equivalent to `pr End(M)^op`.  Iyama IV, Theorem 3.4, applies
because `D` has the additive function `d` with the prescribed terminal
defect.  It realizes `D` as

```text
mod_sp Lambda,
```

the category of modules with projective socle for an artin algebra
`Lambda`.

The faithful functor `F=D(P,-)` and the unit values on tau-projectives make
the projective part of this realization an incidence category.  More
explicitly, if `Q_s,Q_t` are indecomposable tau-projectives, then

```text
Hom_D(Q_s,Q_t) -> Hom_k(F(Q_s),F(Q_t))=k
```

is injective.  Thus each such Hom space has dimension at most one.  A
composition of nonzero maps is nonzero because its image under `F` is a
composition of nonzero scalar maps, and directedness makes the resulting
relation antisymmetric.  Normalizing every nonzero map by its action under
`F` makes composition literal.  Hence the tau-projectives other than `P`
form a finite poset `T` of cardinality

```text
|T|=p-1,                                               (6)
```

and the realization above is the category of `T`-spaces

```text
(V;(V_t)_(t in T)),       V_s subset V_t when s<=t.
```

Here `F` is the total-space functor `X |-> V_X`, so `d_X=dim V_X`.
This is also obtained directly from the incidence algebra: modules with
socle the distinguished simple projective are exactly systems of
subspaces.

Choose a linear extension of `T`.  The one-dimensional `T`-spaces whose
supports grow one element at a time give `p` indecomposable objects and a
chain of `p-1` nonzero nonisomorphisms from `P` to `I`, with nonzero
composite.  Hence `rad^(p-1)(P,I)` is nonzero.  In the graded category every
irreducible path from `P` to `I` has length `L`, so `rad^(L+1)(P,I)=0`.
Therefore

```text
L>=p-1.                                                (7)
```

Together with (5), this proves (4).

If some indecomposable has `d_X>1`, then `T` has an antichain of three
elements.  Indeed, a poset of width at most two is the union of two chains,
and any two filtrations of a finite-dimensional vector space have a common
adapted basis; every `T`-space then splits into one-dimensional total-space
summands.

Choose a refinement which is a chain except for three consecutive
incomparable elements.  On that three-antichain there is the four-step
nonzero chain

```text
(k;0,0,0)
 -> (k;k,0,0)
 -> (k^2;ke_1,ke_2,k(e_1+e_2))
 -> (k;k,k,0)
 -> (k;k,k,k).                                        (8)
```

For the third map take `e_1 |-> 1`, `e_2 |-> -1`; this also works in
characteristic two.  Adding the other `|T|-3` elements one at a time gives
a chain from `P` to `I` of length `|T|+1` with nonzero composite.  Hence

```text
d not identically 1  implies  L>=p.                    (9)
```

Conversely, if `d` is identically one, every indecomposable `T`-space is
determined by its support.  A nonisomorphism on a path strictly changes
that support, so a path from the empty support to the full support has
length at most `|T|=p-1`.  Together with (7), this gives `L=p-1`.
Equations (5), (8), and (9) prove the equality assertion.  QED

## 3. Application to primitive deletion

For the factor category `Q=(A-mod)/[B-mod]`, faithfulness of `Q(P,-)` is
tautological: a map represents zero in `Q` exactly when `Hom_A(P,-)` kills
it.  Iyama's factor-category theorem supplies its strict tau structure,
and Theorem 4.3 supplies (1)--(2).

The remaining unit-boundary hypothesis is the von Hohne estimate

```text
|[tau X:S]-[X:S]|<=1                                  (10)
```

for an almost-split pair in a representation-directed algebra, together
with its projective and injective boundary version.  Its direct proof uses
only the weakly positive integral quadratic form: the two dimension
vectors are positive roots related by the Coxeter transformation, and
pairing with the projective root for `S` bounds the coordinate difference
in both directions.  Thus every projective or injective boundary vertex of
the support of `d` has value one.  The same mesh recurrence excludes a
strong hook, hence gives the grading used in the lemma.

It follows that the old intrinsic term is

```text
epsilon(Q)=1^T phi 1-1=(d-1)^T phi(d-1)>=0,             (11)
```

with equality exactly when every indecomposable containing `S` contains it
with multiplicity one.

The proof uses Iyama IV as follows:

- tau sequences and the factor-category construction: TeX lines 397--405;
- radical-layer recurrence: TeX lines 414--419;
- Nakayama recurrence: TeX lines 421--445;
- `mod_sp` realization: Theorem 3.4, TeX lines 707--736;
- inverse mesh/Hom reconstruction: Theorem 4.3, TeX lines 882--896;
- finite AR-quiver characterization: Theorem 4.4, TeX lines 898--960.

For comparison only, the non-hammock quadratic-form proof of (10) is also
printed in the appendix to Ringel--Vossieck, derivative lines 1409--1470.

## 4. Failed shorter quadratic shortcuts

The identity in (3) does **not** follow from positivity of `phi`.
The symmetric part of `phi` is indefinite already in small Dynkin examples,
and nonzero vectors in the nonnegative orthant can have quadratic value
zero.  Nor is the defect nonnegative level by level or tau-orbit by
tau-orbit: bipartite `E8` gives negative individual superlevel charges, and
bipartite `E6` gives a negative tau-orbit charge.

The mesh-sweep proof above isolates the missing structure correctly: it
uses the unit boundary leaves and the incidence realization, not a false
global positivity statement.  An exact diagnostic on 415 directed
primitive deletions (including bipartite `D6`--`D8` and `E6`--`E8`) found
no failure of (3), (5), the slice-tree property, or the equality criterion.
This computation is a control, not part of the proof.

## Canonical implications

- Replace the Ringel--Vossieck length inequality and its equality case in
  the directed primitive-deletion proof by (11).
- Keep the exact deletion identity
  `S(A)-S(B)=epsilon(Q)+c-r`.
- The remaining simplification target is `c>=r`: replace Scheuer's
  two-sided hammock-boundary argument by Iyama's essential rejection
  ladders and Nakayama recurrence.
