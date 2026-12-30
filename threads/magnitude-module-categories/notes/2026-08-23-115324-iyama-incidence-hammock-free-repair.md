# Iyama--incidence repair of the hammock-free magnitude proof

Date: 2026-08-23T11:53:24+09:00
Agent: Codex (GPT-5.6)

## Status

Proved/agent.

The concrete poset-space realization missing from the previous hammock-free
proof follows from Iyama's **minimal** realization together with an elementary
incidence-algebra argument.  It does not follow from the bare existential
statement of Iyama IV, Theorem 3.4, which was the citation gap recorded in
[`2026-08-23-111710-hammock-free-literature-gap.md`](2026-08-23-111710-hammock-free-literature-gap.md).

The same realization identifies the projective--injective Nakayama pairing
used at the deletion boundary.  Consequently the streamlined directed
deletion proof is independent of Ringel--Vossieck finite-hammock theory,
Scheuer's hammock sides, the hammock length inequality, and the
no-strong-hook theorem.

## 1. The primitive factor and its additive function

Let `A` be a basic representation-finite representation-directed algebra
over an algebraically closed field `k`, let `E` be simple with primitive
idempotent `e`, and put

```text
B=A/AeA,
D=(A-mod)/[B-mod],
P=P(E),                         F=D(P,-),
d_X=dim_k F(X)=[X:E].
```

The kernel of `Hom_A(P,-)` on morphisms consists exactly of the maps through
`B-mod`: a map killed by `Hom_A(P,-)` kills the trace of `P` in its source
and therefore factors through its maximal `B`-quotient.  Thus `F` is faithful
on `D`.

Iyama's factor theorem makes `D` a finite strict tau-category.  Its unique
source is `P` and its unique sink is `I(E)`, both understood in the factor.
The composition function is additive with unit defects at these two objects:

```text
phi^T d=e_P,                     phi d=e_I.
```

The von Höhne coordinate estimate gives `d=1` on every tau-projective and
every tau-injective boundary object.  This estimate is independent of the
finite-hammock classification; its quadratic proof first restricts to the
support of the relevant almost-split middle term, as recorded in the
literature-correction note.

In Iyama's notation, `d^+={P}=ind_0^+ D` and
`d^-={I}=ind_0^- D`.  Thus the additive-function condition in Iyama IV,
Theorem 3.4(5), and its opposite hold.  In particular, the diagonal
Nakayama map is a bijection

```text
ind_1^-(D)-ind_0^-(D)  ->  ind_1^+(D)-ind_0^+(D).       (1)
```

## 2. The tau-projective boundary is an incidence category

Let `R` and `S` be indecomposable tau-projectives of `D`.  Faithfulness of
`F` gives

```text
D(R,S) -> Hom_k(F(R),F(S)).                              (2)
```

The target has dimension one, so every boundary Hom space has dimension at
most one.  If `R->S` and `S->T` are nonzero, their images under `F` are
nonzero maps between one-dimensional vector spaces, so their composite is
nonzero.  Directedness excludes nonidentity cycles.  Hence the direct Hom
relation

```text
R <=_h S  iff  D(R,S) != 0                              (3)
```

is a partial order.  Normalize every nonzero boundary morphism by its scalar
under `F`; composition is then literal.  The full category of
tau-projectives is the `k`-linear incidence category of this poset.

Moreover `F(R)` is nonzero for every surviving object, so `P->R` is nonzero
for every tau-projective `R`.  Thus `P` is the least element for `<=_h`.
For the subspace convention, put the opposite order on the remaining
boundary objects:

```text
T={tau-projectives of D}-{P},
s<=t  iff  D(p_t,p_s) != 0.                              (3a)
```

If `p` is the number of tau-projectives, then `|T|=p-1`.

## 3. Recovering the exact Iyama realization

Let

```text
U=direct_sum_(R tau-projective) R.
```

Iyama IV, Section 2.2 constructs a minimal faithful realization, and Section
3.2(2) identifies the summands of its realizing object with the
tau-projectives and their images with all indecomposable projective modules
over the realizing algebra.  Thus, with the harmless opposite chosen for the
paper's right-module convention, the realization is

```text
G=D(U,-):D -> Fcal subset mod Lambda,
Lambda=End_D(U)^(op).                                    (4)
```

It remains to identify the essential image `Fcal`.  This point is implicit
in the short proof of Iyama IV, Theorem 3.4, but follows explicitly from the
preceding Section 3.2 diagram.

The additive/Nakayama hypothesis makes `Fcal` a faithful hereditary
torsionfree class.  Hence

```text
Fcal=Scal^perp
```

for the set `Scal` of simple `Lambda`-modules not belonging to `Fcal`.
Iyama IV, Section 3.2(3), identifies `d^+` with the indecomposable projective
`Lambda`-modules whose simple tops belong to `Fcal`.  Its formula is

```text
d^+=ind_0^+(D) union
 {R tau-projective, R notin ind_0^+(D) |
  nak^+(R) is not tau-injective}.
```

The bijection (1) makes the second set empty, so

```text
d^+=ind_0^+(D).                                         (5)
```

The last row of Iyama's Section 3.2(2) diagram identifies
`ind_0^+(D)` with the simple projective `Lambda`-modules.  It follows from
(5) that a simple `Lambda`-module belongs to `Fcal` exactly when it is
projective.  Therefore

```text
Fcal
 ={X | Hom_Lambda(S,X)=0 for every nonprojective simple S}
 ={X | soc X is projective}
 =mod_sp Lambda.                                         (6)
```

This identifies the functor in Theorem 3.4: it is the minimal realization
(4), not an unspecified abstract equivalence.

## 4. From the incidence algebra to `T`-spaces

By Section 2, the basic algebra Morita equivalent to `Lambda` is the
incidence algebra of the direct Hom-poset, equivalently the opposite
incidence algebra for the order (3a).  In the module coordinates of (4) the
distinguished vertex is the unique sink, and a module has spaces

```text
V_P,                              (V_t)_(t in T)
```

with compatible maps `V_t->V_P`.

Such a module has projective socle exactly when every map `V_t->V_P` is
injective.  Indeed, if one has nonzero kernel, the kernels form a nonzero
submodule supported away from the distinguished sink; a simple submodule of
it is nonprojective.  Conversely, if all maps to `V_P` are injective, a
simple submodule supported away from the sink would be killed by its map to
`V_P`, which is impossible.  Thus every simple socle summand is the simple
projective at the sink.

After identifying `V_t` with its image in `V=V_P`, the incidence relations
say precisely

```text
V_s subseteq V_t whenever s<=t.
```

A module morphism is uniquely determined by its map on `V` and is exactly a
linear map preserving all the subspaces.  Consequently

```text
mod_sp Lambda ~= T-Sp,                                   (7)
```

where `T-Sp` is the category of finite-dimensional `T`-spaces.

Under (4), the component at `t` is `D(p_t,X)`.  If
`u_t:P->p_t` is the normalized nonzero map, precomposition gives

```text
D(p_t,X) -> D(P,X)=F(X),              g |-> g u_t.       (8)
```

This map is injective: if `g u_t=0`, the transformation `F(g)` kills the
one-dimensional space `F(p_t)`, hence `F(g)=0`, and faithfulness gives
`g=0`.  Therefore the equivalence (7) sends `X` to the **concrete** object

```text
(F(X); F_t(X)),
F_t(X)=Im(D(p_t,X) -> F(X)).                              (9)
```

Equations (4)--(9) prove fullness and essential surjectivity of the functor
which the previous proof had merely attributed to Iyama IV, Theorem 3.4.

## 5. The incidence Nakayama pairing

The concrete realization also determines the boundary pairing needed for
new meshes, without importing the Ringel--Vossieck pairing.

In `T-Sp`, let `P` be the empty one-dimensional space and `I` the full
one-dimensional space.  For `t in T`, let `p_t` be the one-dimensional
space supported on the principal filter generated by `t`, and let `q_t` be
the one-dimensional space supported on the complement of the principal
ideal generated by `t`.  Directly from the definition of a morphism,

```text
D(P,X)=V,                         D(p_t,X)=V_t,
D(X,I)=D(V),                      D(X,q_t)=D(V/V_t).      (10)
```

Thus there is a natural exact sequence of functors

```text
0 -> D(p_t,-) -> D(P,-) -> D D(-,q_t) -> 0,             (11)
```

whose value at `X` is `0->V_t->V->V/V_t->0`.  Also

```text
D(P,-)=D D(-,I).
```

Hence (11) is the minimal injective resolution

```text
0 -> D(p_t,-) -> D D(-,I) -> D D(-,q_t) -> 0            (12)
```

of the indecomposable projective representable `D(p_t,-)`.  For completeness,
the first inclusion is essential: if a nonzero subfunctor contains
`0!=v in V_t` at an object `X`, choose a linear functional `X->I` nonzero on
`v`; naturality makes its value at `I` nonzero.  Thus every nonzero
subfunctor meets the common simple socle at `I`.  The last term in (12) is
the indecomposable injective corepresenting quotient evaluation.

In a diagonal Auslander realization, Iyama's degree-one correspondence in
Sections 3.2--3.4 assigns to a non-simple tau-projective the tau-injective
indexing the `I^1` term of its minimal injective resolution.  This is the
homological Nakayama bijection (1); equivalently, dualizing (12) and applying
the transpose criterion in Iyama IV, 1.4.2(3), gives

```text
nak^+(p_t)=q_t.                                           (13)
```

The point of displaying (11)--(12) is that (13) is obtained from Iyama's
degree-one construction rather than asserted from an abstract `mod_sp`
equivalence.

If the deleted simple `E` corresponds to the one-dimensional `T`-space
`(k;(E_t))`, then (10) and (13) give, for every paired boundary pair,

```text
Hom_D(p_t,E)=E_t,
Hom_D(E,q_t)=D(k/E_t),

Hom_D(p_t,E)!=0  iff  Hom_D(E,q_t)=0.                   (14)
```

Maps in (14) cannot factor through `B-mod`, so the same equivalence holds
for ambient `A`-module Hom spaces.

## 6. Intrinsic excess and equality

The realization (9) validates the existing Iyama refactor of the intrinsic
factor term.

The path grading of the standard directed mesh category descends to `D`.
Each map `u_t` in (8) is homogeneous, so each `F_t(X)` is a graded subspace
of `F(X)`.  By (7), the corresponding `T`-space splits as the direct sum of
its degree pieces.  An indecomposable is therefore concentrated in one
degree and every irreducible raises degree by one.

Let the levels be `0,...,L`, and let `p` be the number of tau-projectives.
The unit boundary values and translation recurrence make every adjacent
slice a tree.  The established mesh sweep gives

```text
epsilon(D)=1^T phi 1-1=L-(p-1).                          (15)
```

Since `|T|=p-1`, a reverse linear extension of `T` gives a nonzero chain of
`|T|` nonisomorphisms between one-dimensional `T`-spaces from empty to full
support.  Thus `L>=p-1` and `epsilon(D)>=0`.

If an indecomposable has total dimension greater than one, `T` has width at
least three: two chains give two filtrations, which have a common adapted
basis.  A consecutive three-antichain and the standard three-line object in
`k^2` give a nonzero chain of length `|T|+1`, so `L>=p`.  Conversely, if
every indecomposable has total dimension one, every nonisomorphism strictly
enlarges support, so `L<=|T|`.  Therefore

```text
epsilon(D)>=0,
epsilon(D)=0  iff  [X:E]=1 for every indecomposable X containing E.   (16)
```

This proves the intrinsic inequality and its equality case with no hammock
length theorem and no no-strong-hook theorem.

## 7. Boundary compensation

Let

```text
0 -> M -> U_0 -> N -> 0
```

be a new almost-split sequence in `B-mod`, with ambient markers

```text
p=tau_A^-(M),                    q=tau_A(N).
```

Iyama II, Lemma 6.3.1 and Remark 6.3.3, identify `(q,p)` as the Nakayama
pair produced by the rejective resolution.  Equations (13)--(14) therefore
give the complementary evaluations used in the streamlined proof.

Hoshino's torsion-radical argument says that applying the maximal
`B`-submodule functor to the ambient sink sequence already gives the minimal
relative sink sequence.  If `Hom_A(p,E)!=0`, then `Hom_A(E,q)=0` by (14).
For the unique ambient middle summand `Y` containing `E`, this gives
`Hom_A(E,Y)=0`.  With `R(Y)` the maximal `B`-submodule and
`T_Y=Y/R(Y)`, one has

```text
0 != Hom_A(E,T_Y) -> Ext_A^1(E,R(Y)).                   (17)
```

The connecting map is injective.  An indecomposable summand `Z` detected by
(17) supplies a new arrow into `N`, and Auslander--Reiten duality shows that
its projective marker again has nonzero Hom to `E`.  The dual construction
handles the other side.  Thus plus meshes choose incoming plus-labelled
arrows, minus meshes choose outgoing minus-labelled arrows, and the labels
make the choices disjoint.  Hence

```text
number of new arrows >= number of new meshes.            (18)
```

This is the existing Hoshino/`Ext^1` proof, now with its formerly unsupported
poset pairing supplied by (11)--(14).  It uses no Scheuer decomposition,
one-point-extension formula, or hammock-side theorem.

## 8. Dependency audit

The repaired directed proof now uses:

- standardness of representation-directed module categories;
- Iyama's strict factor category, minimal realization, diagonal
  `mod_sp` realization, and Nakayama/rejective machinery;
- the elementary incidence and `T`-space arguments above;
- the von Höhne coordinate estimate with its support-restricted quadratic
  proof;
- the mesh-matrix Schur complement and crossing cancellation already audited
  in the short-proof note; and
- Hoshino minimality plus the connecting map (17).

It does **not** use Ringel--Vossieck's finite-hammock realization, hammock
length inequality, no-strong-hook theorem, Scheuer's canonical sides, or a
one-point-extension almost-split formula.  The finite covering-average and
standard-form induction are unchanged; their occasional phrase
"composition support/hammock" is descriptive and carries no hammock-theory
dependency.  Equality uses (16), finite convex windows, and the
multiplicity-free biseriality criteria.

## Source locators

- Iyama IV, minimal realization: `TAU4new.tex` lines 474--500.
- Iyama IV, tau-projective boundary of the minimal realization and the
  `d^+` formula: lines 644--675.
- Iyama IV, Nakayama definition and transpose criterion: lines 422--445.
- Iyama IV, diagonal `mod_sp` theorem and proof: lines 707--736.
- Iyama IV, Hom reconstruction: lines 882--896.
- Iyama II, rejective resolution and its new Nakayama pair:
  `iyama-tau-categories-II.txt` lines 1590--1733.
- Hoshino's torsion-radical minimality:
  `hoshino-splitting-torsion-theories.txt` lines 231--332.

## Canonical implications

- The concrete-realization seam in the hammock-free proof is repaired by
  the Iyama--incidence bridge (2)--(9).
- The boundary projective--injective pairing is repaired by the explicit
  functor resolution (11)--(14).
- The directed primitive-deletion inequality and equality criterion now have
  a complete hammock-free proof at `proved/agent` status.
- Combined with the already recorded finite-local covering average and
  standard-form induction, Claim 21 again has a complete hammock-free proof
  at `proved/agent` status.
- The live manuscript has not been edited in this checkpoint; its old
  citation to Iyama IV, Theorem 3.4, remains insufficient until the argument
  above is integrated under separate paper-edit authority.
