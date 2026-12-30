# The residual inside Orlov's actual construction

Date: 2026-10-24T02:28:24+09:00
Agent: /root/geometric_orientation (constructing arguments); /root (integration)
Status: source-matched construction; proved/agent deductions and illustrative
example below, not independently audited or owner-checked. Separate follow-up
to [the relative Todd analysis](2026-10-24-022824-geometric-positivity-and-relative-todd-obstruction.md);
no previous proof was independently audited.

## 1. Construction and checked source locators

Use an algebraically closed field k and a split basic finite-dimensional
algebra A of finite global dimension. Orlov's first step is entirely
algebraic. If `J=rad A` and `J^ell=0`, form

`M=direct_sum_(1<=p<=ell) A/J^p`,
`Gamma=End_A(M)`.

We use right A-modules, as in the source. Remove repeated indecomposable
summands of M to make Gamma basic; this is a Morita replacement and preserves
the construction. Choose the resulting idempotent e corresponding to the
summand A. Then `e Gamma e=A`, and `P=e Gamma=Hom_A(M,A)`.

Checked sources:

- `references/items/arxiv/1402.7364v5/source/arxiv-source.tex`, lines
  2599–2640: Auslander algebra construction, finite global dimension, and
  the semisimple-layer semiorthogonal decomposition of Perf(Gamma).
- The same source, lines 2642–2726: objects `P_p=Hom(M,A/J^p)` and
  `K_p=Cone(P_p->P_(p-1))[-1]`, whose semisimple pieces give a full exceptional
  collection over k.
- Lines 2729–2742: embedding `F=- tensor_A^L P` and right adjoint
  `R=Hom_Gamma(P,-)`; finite global dimension of A makes the image admissible.
- Lines 2917–2931: a dg category with full exceptional collection can be
  realized on a tower of projective bundles, with the realizing exceptional
  collection contained as a subcollection in a full exceptional collection
  of the variety.
- `references/items/arxiv/1907.08162v2/source/arxiv-source.tex`, lines
  1418–1464, 1584–1603, and 1814–1858: the dg generalization first passes to
  the same Auslander construction, then geometrically realizes its full
  semi-exceptional collection. The ordinary algebra case is the one above.

Thus the finite-length module structure is already used in the radical
quotients and their semisimple layers. The geometry realizes Gamma; it does
not eliminate the residual category of A inside Gamma.

## 2. Exact residual and bounded heart

Let

`C_alg=ker(R: D^b(mod Gamma)->D^b(mod A))`.

Since P is projective as a right Gamma-module, R is the exact functor
`N |-> Ne` on module hearts, applied termwise to complexes. The assumptions
that Gamma and A have finite global dimension identify these bounded derived
categories with their perfect categories. The embedding F is fully faithful,
and its right orthogonal is C_alg. Consequently C_alg is an admissible smooth
proper category.

Moreover,

`N^bullet in C_alg iff H^q(N^bullet)e=0 for every q`.

Therefore C_alg is closed under the standard cohomological truncations in
`D^b(mod Gamma)`. The induced t-structure is bounded, and its heart is exactly

`mod B`, where `B=Gamma/Gamma e Gamma`.

This heart is a finite-length category. Its simple objects are the simple
Gamma-modules at the primitive idempotents outside e. No finite-global-
dimension claim for B, and no equivalence `C_alg=D^b(mod B)`, follows from
this argument. The bounded-heart assertion itself only needs finite-
dimensional Gamma and the exact idempotent restriction on its bounded derived
category; the additional finite-global-dimension hypotheses ensure the
admissible smooth/perfect realization used here.

## 3. The residual Euler matrix is a complementary inverse block

Let I index the primitive projectives comprising P and let J be the
complementary index set. Use one consistent right-module convention for all
Cartan matrices: rows are simples, columns their projective covers. Then

`E_Gamma=C_Gamma^{-T}`.

The bounded-heart identification supplies a Z-basis of `K_0(C_alg)` consisting
of the simple Gamma-modules indexed by J. Since C_alg is full,

`E_(C_alg)=(C_Gamma^{-T})[J,J]`.

This is an equality of Euler matrices, not just determinants. The Cartan
matrix of `e Gamma e=A` is `C_Gamma[I,I]`, since composition multiplicities
over the split basic algebra are the corresponding corner dimensions.
Orlov's full exceptional collection implies `det C_Gamma=1`. Jacobi's
complementary principal-minor identity now gives

`det E_(C_alg)`
` = det C_Gamma[I,I] / det C_Gamma`
` = det C_A`.

There is no permutation sign in the principal-minor identity. Switching to
the repository's left-module Cartan convention transposes the Cartan matrix
of A and leaves the displayed determinant unchanged.

Thus the unresolved sign is present before geometry as a specific principal
minor of the inverse Euler/Cartan lattice. The inherited finite-length heart
does not alter it.

## 4. Failure of derived realization for the actual Auslander heart

Take A to be the radical-square-zero line algebra

`1 -> 2 -> 3`, with the length-two path zero,

and take right modules. Its indecomposable projectives have composition
series `P1=(S1,S2)`, `P2=(S2,S3)`, and `P3=S3`. Its global dimension is two:
the projective resolutions of S1 and S2 have lengths two and one.
The basic version of `A/J direct_sum A` is

`M=P1 direct_sum P2 direct_sum P3 direct_sum S1 direct_sum S2`.

It is exactly the M in Orlov's construction, after removing the repeated S3.
Let `Gamma=End_A(M)` and let e correspond to `P1 direct_sum P2 direct_sum P3`.

Here `B=Gamma/Gamma e Gamma=k x k`. Indeed B is the stable endomorphism
algebra of `S1 direct_sum S2`, modulo maps factoring through A-projectives.
There are no maps between these two distinct simples; their identity maps
cannot factor through a projective since neither simple is projective.

Write `Q_X=Hom_A(M,X)` for the indecomposable projective Gamma-module indexed
by X, and T_X for its simple top. The short exact sequence

`0 -> S2 -> P1 -> S1 -> 0`

gives the exact projective resolution

`0 -> Q_(S2) -> Q_(P1) -> Q_(S1) -> T_(S1) -> 0`.

For completeness, Hom(M,-) gives exactness through the first three terms.
The cokernel is T_(S1): among the listed indecomposable summands of M, all
nonisomorphisms into S1 factor through the displayed quotient P1->S1.
Both nonzero resolution differentials are radical maps, so the resolution
is minimal. Applying Hom_Gamma(-,T_(S2)) gives

`Ext_Gamma^2(T_(S1),T_(S2))=k`.

Both T_(S1) and T_(S2) are killed by e and hence belong to C_alg. Fullness
therefore gives

`Hom_(C_alg)(T_(S1), T_(S2)[2])=k`.

But the inherited heart is `mod(k x k)`, whose derived category has no such
positive-degree Ext between its simples. Thus the natural derived
realization of this inherited heart cannot be an equivalence with C_alg.
This example has positive Cartan determinant throughout; it illustrates the
precise bounded-heart inference failure, not a CDC counterexample.

## 5. What the geometric choice can and cannot change

Choose the stronger exceptional-collection realization of Gamma on the
projective-bundle tower X from Orlov's theorem above. The geometric residual
to Perf(Gamma) has determinant one: both the ambient category and Perf(Gamma)
have full exceptional collections. In fact the extendable-subcollection
construction gives this residual a full exceptional collection, after the
usual mutations of the omitted objects.

The residual to the composite embedding of Perf(A) into Perf(X) therefore
has a semiorthogonal decomposition whose components are the image of C_alg
and that geometric residual (with the appropriate ordering). Its determinant
is

`det E_(C_alg) * 1 = det C_A`.

Changing twists, projective-bundle ranks, or the embedding of Perf(Gamma) can
change the Chow realization, but the embedded C_alg remains the same
category and retains the matrix above. These choices add a complement with
independently known positive determinant around the already unresolved
algebraic complement.

The module heart does not enter the standard geometric heart through an
asserted t-exact embedding: F is derived tensoring with P, not an asserted
exact functor on all A-modules. The exact functor in the construction is the
oppositely directed idempotent restriction R. Replacing this observation by
the existence of the transported finite-length heart merely restores the
heart already discussed, including its higher-Ext obstruction.

If some new choice of realization could force the Todd or Lefschetz criterion
from the preceding note, it would orient this same algebraic
residual. Nothing in the inspected source construction supplies that
compatibility. The route therefore stops precisely at the matrix in section
3; there is no further source-provided positive factor to extract.

No new computation or data/ output is used.

## Canonical implications

The geometric route reduces to positivity of the specific Auslander residual,
whose Euler matrix and determinant are identified above. Its finite-length
heart alone does not supply a derived equivalence with an ordinary quotient
algebra. Preserve this exact obstruction with the renewed active proof routes;
it is not a field-wide CDC proof.
