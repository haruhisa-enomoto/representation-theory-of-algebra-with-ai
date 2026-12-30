# Absolute Hochschild homology and a generator-independent obstruction

Date: 2026-09-09T21:39:38+09:00
Agent: /root/fresh_gsc_route; independent audit by /root/fresh_arc_route; lead audit and synthesis by /root
Status: proved/agent

## 1. The actual localization has a dg-algebra model

Use right A-modules. Let A be finite-dimensional over k, let
T=DA be right-perfect, and let ell:D(Mod-A)->T^perp be the
canonical localization. Write L=ell(A), with its canonical
A-bimodule structure and unit eta:A->L. Claims 102--104 provide
the derived tensor identities and the upper cohomology bound.

There is a dg A-algebra R such that, as A-bimodules,

    R ~= L,
    R tensor_A^L R ~= R,                               (1)

where the second map is multiplication. Moreover its absolute
Hochschild complex satisfies

    HH(R) ~= A tensor_(A^e)^L L.                       (2)

In particular HH(R) has no positive cohomological degrees. Here
HH of an ordinary algebra has its homological degree p placed
in cohomological degree -p. The assertion is not vanishing of
all positive homological Hochschild groups.

Here is a model construction retaining the action and the unit.
Choose an A-bimodule K-injective replacement I of L and a chain
representative eta:A->I. Such a replacement is also K-injective
as a right A-complex: extension from right A to A-bimodules is
exact over the field k, so restriction preserves K-injectivity.
Put

    R=End_right-A(I).

The left A-action on I gives a unital dg map A->R. Evaluation

    R -> I,              r |-> r(eta(1)),              (3)

is a map of R--A bimodules. In particular its right A-linearity
uses alpha(a)eta(1)=eta(a)=eta(1)a; its left R-linearity is
ordinary composition. It is also an A-bimodule map after
restriction along A->R.

Precomposition with eta identifies (3) with
RHom_A(I,I)->RHom_A(A,I). The cone of eta belongs to Loc(T)
and I is local, so this is a quasi-isomorphism. Thus (3)
establishes the first part of (1), with the original bimodule
action and unit.

The object I is a compact generator of the local category.
Indeed this category is closed under coproducts because T is
compact, and for local X we have

    Hom(I,X[q])=Hom(A,X[q])=H^q(X).

These groups commute with coproducts and jointly detect zero.
The compact-generator dg Morita equivalence is therefore
- tensor_R^L I:D(R)->T^perp. The quasi-isomorphism (3) makes
its composite with T^perp->D(A) the restriction functor along
A->R. Restriction is fully faithful, so its adjunction counit
at R is the multiplication isomorphism in (1). Thus this is
a homological epimorphism of dg algebras, not just an arbitrary
algebra structure on H*(L).

The compact-generator step can equally be checked by the usual
unit/counit argument: the unit is an isomorphism on the free
R-module by the definition of R; compactness lets one propagate
this through coproducts and triangles; the counit is then an
isomorphism on the local generator and hence on its localizing
subcategory. No perfection of L as an A-module is assumed.

## 2. Absolute-to-relative trace needs no bounded spectral sequence

For any dg homological epimorphism A->R over a field, derived
extension of the diagonal gives

    R^e tensor_(A^e)^L A ~= R tensor_A^L R ~= R

as R-bimodules. Associativity of derived tensor therefore yields

    R tensor_(R^e)^L R
       ~= R tensor_(R^e)^L (R^e tensor_(A^e)^L A)
       ~= R tensor_(A^e)^L A.                         (4)

Use the usual opposite-envelope convention on the rightmost
coefficient; equivalently write it as A tensor_(A^e)^L R.
Together with R~=L as A-bimodules this proves (2).

This argument takes place in the unbounded derived tensor
category, using K-flat replacements and associativity. It does
not require a convergence assertion for the bar spectral
sequence of R, which may have an unbounded complex model.
The bounded-above bar argument of claim 104 is applied only
after (2), to the original coefficient complex L.

## 3. The stronger proposed closing lemma is false

One might hope that positive cohomology of R forces positive
cohomology of HH(R), or that the latter's vanishing forces a
silting object after replacing the generator. Neither statement
holds even for a proper admissible localization of an ordinary
finite-global-dimension algebra over a finite field.

Precisely, there exist a finite field k, a finite-dimensional
split basic k-algebra B of finite global dimension, and a
nonzero admissible subcategory P of D^b(mod-B) such that

    K_0(P)=0,
    H^q HH(P)=0 for every q>0,
    P has no silting object.                          (5)

Every classical generator G of P consequently satisfies
Hom(G,G[q])!=0 for some q>0. This cannot be removed by shifting
summands, mutating the generator, or replacing it by another
classical generator. The obstruction concerns the category,
not a badly chosen collection of shifts.

The existence input is precisely the already proved GSC
claim 101, not a new phantom construction. It supplies B,
a non-full exceptional sequence of length 13, and its nonzero
admissible right perpendicular P with K_0(P)=0. Write E for
the subcategory generated by that exceptional sequence.
Projection of B gives a triangle

    Z -> B -> Y -> Z[1],

where Z belongs to E and Y belongs to P. Both are perfect,
Hom(Z,Y[q])=0 for every q, and Y is a classical generator
of P. To see the last assertion, apply the exact projection
to a finite construction of an arbitrary object from B.
In particular Y is nonzero, since otherwise P would be zero.

Hochschild homology splits across this triangle:

    HH(B) ~= HH(REnd_B(Z)) direct_sum HH(REnd_B(Y)).    (6)

Since B is an ordinary algebra, H^q HH(B)=0 for q>0.
The same holds for the second direct summand, which is HH(P).
No vanishing in negative cohomological degrees or in degree
zero is asserted.

The exact primary splitting result is Bernhard Keller,
*Invariance and localization for cyclic homology of DG
algebras*, Journal of Pure and Applied Algebra 123 (1998),
223--273, Section 2.8, Lemma, printed p237. Its hypotheses
are exactly a triangle P->B->Q of compact objects with
Hom(P,Q[q])=0 for every q. Its conclusion is a splitting of
mixed complexes and hence of Hochschild complexes. The
proof replaces the endomorphism dg algebra of P direct_sum Q
by its triangular subalgebra; the off-diagonal reverse Hom
complex is acyclic, and the two diagonal Hochschild complexes
split. I checked the local catalog first, read the existing
page-delimited derivative, and verified the lemma and proof
against the original source image.

Finally, a nonzero Hom-finite idempotent-complete category
with a silting object has Grothendieck group free on the
nonisomorphic indecomposable summands of a basic silting
object. Here K_0(P)=0, so P cannot have a silting object.
This is the Aihara--Iyama theorem already checked in the
Kalck source used by claim 101: arXiv:2304.08417v1, source
lines 340--355. If a classical generator had no positive
self-Hom it would itself be silting, giving the contradiction.

Choose a bounded complex of finite projective B-modules
representing Y. Its ordinary endomorphism dg algebra R_0
is finite-dimensional as a total graded vector space and
models REnd_B(Y). Thus the countertest already has a
finite-dimensional dg-algebra model. Passing to a minimal
A-infinity model does not change (5), its Hochschild complex,
or its category of perfect modules. Consequently a general
argument based on the full higher multiplications or on
positive-degree cyclic paths cannot establish the proposed
implication either. No formality assumption is being used.

The projection localization also has a dg homological
epimorphism model B->R as in Section 1, with finite total
cohomology and R tensor_B^L R=R. Its abstract derived
endomorphism algebra has the finite model R_0 just described;
no claim is needed that the chosen finite model itself
carries a strict B-algebra map without replacing it.

## 4. The actual DA boundary remains explicit

This is stronger than an example obtained just by replacing
an ordinary generator with a direct sum of different shifts:
the localized category has no silting generator at all.
It is also stronger than the previous observation that an
individual Ext bimodule can have zero Hochschild homology,
since it retains the entire dg algebra and all higher
multiplications.

It is nevertheless not a GSC counterexample. B has finite
global dimension. In particular the nonzero localization
bimodule R is a bounded finite complex on both sides and
is left-perfect. Derived regular duality on left-perfect
complexes is involutive, so

    RHom_left-B(R,B)!=0.

Equivalently, by finite k-duality,

    DB tensor_B^L R !=0.

Thus the actual canonical annihilation identities of claim
102 fail, as they must. The defining exceptional sequence
is not the canonical injective cogenerator DB.

For the actual GSC localization, (2) consumes the full dg
homological-epimorphism structure and identifies its own
Hochschild complex. It does not turn HH(R) in D^(<=0) into
R=0 or into a silting object. The countertest (5) shows that
neither conclusion follows from the trace condition even
after allowing arbitrary changes of generator. A successful
continuation must additionally use the canonical DA
annihilation and duality, not only the full multiplication
or the upper Hochschild bound.

No new general Hochschild conjecture or research target is
being proposed. This is a bounded test of a specific GSC
closing mechanism. No full classical conjecture is resolved.

## 5. Source and artifact record

Keller original:
`[local literature archive: ka/keller_b/invariance-and-localization-for-cyclic-homology-of-DG-algebras.pdf]`.
Existing derivative:
`references/derived/text/keller-invariance-localization-cyclic-dg.ocr.txt`,
page 15 of 51, printed p237.

New verified source image:
`references/derived/pages/keller-invariance-localization-cyclic-dg/invariance-and-localization-for-cyclic-homology-of-DG-algebras_p15.png`.
It was produced with the repository render helper and the
external catalog record was refreshed. No source original, computation engine, or data output was changed.

The finite-field existence and K_0 calculation are reused
from GSC claim 101 and its note dated 2026-09-09-185059.
The new conclusion about that example is the one-sided
Hochschild vanishing together with its obstruction to every
possible silting generator. No vanishing of all Hochschild
homology or publication novelty is asserted.

## Canonical implications

The homological-epimorphism model and absolute trace identity strengthen
GSC104. The Hochschild and silting properties strengthen GSC101, whose
[existence proof and exact primary sources](2026-09-09-185059-finite-field-k0-zero-complements-from-an-orthogonal-witness.md)
remain load-bearing. The [full canonical trace proof](2026-09-09-211643-the-canonical-hochschild-trace-in-every-dimension.md)
and [dual-annihilation proof](2026-09-09-200507-canonical-dual-annihilation-and-the-truncation-window.md)
provide the actual DA identities. No new allocation or classical
resolution is added.
