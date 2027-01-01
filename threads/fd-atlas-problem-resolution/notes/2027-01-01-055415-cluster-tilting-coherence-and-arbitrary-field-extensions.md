# Cluster tilting, coherence and arbitrary field extensions

Date: 2027-01-01T05:54:15+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over a field F, n≥2
and C an n-cluster tilting subcategory of finite right
A-modules. For any field extension K/F write C_K for the
additive closure of the scalar extensions, including summands.

## The theorem

1. C_K is contravariantly finite iff it is covariantly finite.
   This holds iff C_K is right coherent, equivalently left
   coherent, as a k-linear category with k=K. Whether these
   conditions hold depends **only on the transcendence degree**
   of K/F.
2. For K/F separable, including arbitrary separable transcendental
   extensions, these conditions are also equivalent to C_K being
   n-cluster tilting.
3. For any K/F satisfying the conditions in 1, if A_K admits
   **any** n-cluster tilting subcategory then C_K is one. If
   it admits none, that failure persists under every field
   extension of K. There is a precise test below over finite
   extensions of a purely transcendental subfield.
4. In particular, for an algebraic extension the approximation
   requirement is automatic. The theorem and test of
   [the algebraic case for n=2](2027-01-01-052902-cluster-tilting-under-algebraic-scalar-extension-and-a-test-for-failure.md)
   hold for **all n≥2**, using ordinary rigidity in the test
   even when n>2.
5. If F has infinite transcendence degree over the prime field,
   the conditions in 1 hold at every K. They also hold for all
   K whenever they hold for any K of infinite transcendence
   degree over F.

By separable we mean that every finitely generated subextension
is separably generated. In particular every extension of a
perfect field is covered by 2.

Consequently, over every perfect field of infinite transcendence
degree, in particular ℂ, **all** n-cluster tilting subcategories
remain n-cluster tilting over every extension. In contrast, for
the examples in Claims 107 and 109 over their indicated base
fields every purely transcendental extension of positive degree
destroys both approximation properties. The resulting categories
are neither right nor left coherent. Over the base they are
dualizing, with finitely presented functors of projective
dimension at most n+1.

We do not claim here that different subcategories always
have the same approximation behavior at a transcendental
extension. In assertion 3 it is essential to distinguish the
hypothesis about C_K from the conclusion about A_K.

## An obstruction using n−1 consecutive boundaries

Let E/F be finite. Suppose Y is an A_E-module such that
T=Res Y satisfies

    Extⁱ_A(T,T)=0          (0<i<n),

and Y is not a summand of T_E. Then over **every** field
extension L/E, the module Y_L is not even a summand of a
module with an n-term resolution by individually rigid
modules. No compatibility among those terms is needed.
This statement does not require C.

Use K₀=Y, Uᵢ=(Res Kᵢ)_E, with exact sequences

    0 → Kᵢ₊₁ → Uᵢ → Kᵢ → 0,

the maps on the right being the counits. Each sequence
splits over A by the unit. All Res Kᵢ are in add T since
Res Uᵢ is a finite sum of copies of Res Kᵢ. Hence

    Extʲ_{A_E}(Y,Uᵢ)=0           (0<j<n)

by coinduction, which equals induction by the finite field
pairing even in the inseparable case.

Put b=n−1 and let δᵢ:Kᵢ→Kᵢ₊₁[1] be the boundaries.
The product

    Y → K₁[1] → … → K_b[b]                                      (1)

is nonzero. The first sequence is nonsplit by hypothesis,
and each subsequent connecting map on Ext out of Y is
injective by the preceding vanishing.

Pass to an algebraic closure Ω of L, where (1) remains
nonzero. Suppress the extension in the notation. Each
δᵢ kills every module map into Kᵢ from any rigid module.
Indeed all such maps lift through Uᵢ. Before extension
this holds for maps from any V_E with V a finite A-module,
by adjunction. After extension it follows by flatness and
the fact that every rigid A_Ω-module is a summand of some
V_Ω by [rigid descent and the local filtration](2027-01-01-052902-cluster-tilting-under-algebraic-scalar-extension-and-a-test-for-failure.md#restriction-kills-all-extensions).

If Y splits off M with a resolution

    0 → R_b → … → R₁ → R₀ → M → 0

by rigid terms, start (1) by projection from M. Since δ₀
kills the composite from R₀, its composite from M factors
through the first kernel shifted by one. The next boundary
kills the map from R₁ to that kernel followed by the induced
map to K₁. Continuing gives a factorization of the entire
product from M through R_b[b]. But the ordinary map from R_b
to K_b lifts to U_b. After precomposing by the inclusion of Y
this would factor (1) through U_b[b], impossible since
Extᵇ(Y,U_b)=0. This proves the obstruction.

Every module over an algebra with n-cluster tilting has
an n-term resolution by such terms. Take successive right
approximations, which are epimorphisms. The first kernel
has vanishing first Ext from the subcategory. Each step
adds one degree by dimension shifting, putting the kernel
after b steps in the subcategory.

## The algebraic case

For K/F algebraic the following test is necessary and
sufficient for C_K to be n-cluster tilting.

* For every finite intermediate E and every A_E-module Y
  with Res Y in C, the module Y is rigid. Equivalently Y
  is a summand of (Res Y)_E, or the counit splits.

Indeed the equivalence follows by the local filtration and
descent of a splitting in the linked algebraic note. If any
test fails, (1) excludes every n-cluster tilting subcategory
over every extension. If all hold, a module orthogonal on
either side in degrees 1 through n−1 descends to some such E
and stays orthogonal against extensions of C by flatness.
Adjunction gives Res Y∈C, and the test gives membership in
C_E. Rigidity in degrees 1 through n−1 is automatic by flatness.
Both approximation properties ascend over every algebraic
extension, and both reflect along arbitrary extensions by
[the approximation argument](../../auslander-questions/notes/2026-11-26-022134-fields-of-definition-for-rigid-approximation-categories.md#approximations-under-arbitrary-algebraic-extensions).
This proves 4. The same two sufficient conditions still
apply, separability of K/F or separability of all the
endomorphism division algebras in C, by the same first
extension calculation.

## Coherence and one approximation property

For an additive subcategory B with all projectives and
injectives, let H_X=Hom(−,X)|_B and H^X=Hom(X,−)|_B.
Use all linear additive functors on a skeleton, right for
contravariant and left for covariant. A finite projective
means a summand of a finite sum of representables.

Right coherence means that kernels between finite projectives
are finitely generated. For B closed under summands each such
kernel is H_X for the ordinary kernel X, and conversely every
H_X occurs by using an injective copresentation. Thus this
is precisely contravariant finiteness. The left version is
dual. In either case finite presentations on the given side
continue to resolutions by finite projectives, by taking
successive kernels.

For B=C over F we have both coherences and projective
dimension at most n+1 for finitely presented functors on both
sides. Indeed resolve a second syzygy H_X by the n-term
resolution of X from right approximations, which stays exact
under H. Use left approximations on the other side.
In particular, over C the pointwise dual of each representable
has a bounded resolution by finite projectives. To see finite
presentation directly take a projective presentation of X and
apply Hom(−,Y) then duality to present D H^X by representables
of injectives. For D H_X use an injective copresentation instead.
These dual-representable resolutions extend term by term to
C_K and to their summands, using flatness, finite-dimensional
Hom and extension by additivity to the idempotent completion.
Here and below a summand of an object with a bounded resolution
by finite projectives has one too. For instance split off
successive projective presentations of the two summands,
using Schanuel's lemma at each stage and the projective
dimension bound at the last kernel.

We first work over a **finitely generated purely transcendental**
extension K=F(t₁,…,t_d). Every right functor on C_K has flat
dimension at most n+1+d. Indeed over C every functor is a
filtered colimit of finitely presented ones, by taking finite
sets of generators and relations in a free presentation, so
has flat dimension ≤n+1. Flat dimension can be tested using
Tor against all left functors, computed with free resolutions
by sums of representables and the usual tensor product over
the category.

Equivalently work over the category with objects of C
and morphism spaces tensored with K. Adjoining finite sums
and splitting idempotents changes none of the functor
categories. Restrict a functor M to C and induce it back,
giving K⊗_F M. This preserves the flat dimension bound since
it is exact, takes representables to representables and
tensoring the induced resolution against a left functor agrees
with tensoring the old one against its restriction.

Resolve M by d+1 terms of this induced form using the Koszul
complex on the differences of the two actions of each tᵢ.
In fact K⊗_F K is a localization of K[x₁,…,x_d] in which
xᵢ−tᵢ is a regular sequence with quotient K. The Koszul
resolution of the diagonal stays exact on tensoring over the
second K with M, pointwise. This gives the stated bound.
Consequently, if C_K is right coherent, every finitely
presented right functor on C_K has a finite resolution by
finite projectives. The syzygy at the bound is flat and
finitely presented, hence projective.

For clarity, the last implication over a linear category can
also be seen from a finite presentation P₁→P₀→N. Write
Pᵛ for the left projective obtained by reversing the
representables by Yoneda. For any right functor V one has
V⊗Pᵛ=Hom(P,V). Put L=coker(P₀ᵛ→P₁ᵛ), and take
V=ker(P₀→N). The map P₁→V defines a class in V⊗L
whose image in P₀⊗L is zero. If N is flat, this class
vanishes. Thus the map extends along P₁→P₀, retracting
P₀ onto V.

Now suppose right coherence. For every finite X over A_K,
the functor D H^X on C_K has a finite presentation by the
same use of injectives as above. Resolve it by finitely
many finite projectives. Dualizing pointwise puts H^X in
a bounded exact coresolution by duals of representables.
Each of these has a finite resolution by finite projectives
from the base-field argument. Thus so does H^X. Indeed the
kernel of an epimorphism between two objects with such
resolutions has one by the mapping cone, splitting off
the surjective last differential to the projective in the
extra degree. Proceed from the last term of the coresolution.
In particular H^X is finitely generated. This proves left
coherence, and duality gives the converse.

## The perpendiculars over a rational function field

Still keeping d finite, suppose we have the equivalent
coherence properties. The two perpendiculars of C_K in
degrees 1 through n−1 are equal. Indeed by
[Iyama's higher translation and duality as recalled by
Iyama–Solberg](https://arxiv.org/abs/1608.04179v2),
arxiv-source.tex lines 850–881, translation τₙ identifies
the stable C with the costable C, and for V∈C we have

    Extⁱ(V_K,X) ≅ D Extⁿ⁻ⁱ(X,(τₙV)_K)           (0<i<n).

Here Extⁱ(V_K,A_K)=0 in these degrees by flatness, and
translation commutes with scalar extension up to injectives
by its construction using resolutions, transpose and duality.
This suffices for both inclusions since injective targets
and projective sources give zero.

Take X in this common perpendicular. Successive right C_K
approximations give an exact resolution with all kernels
in the perpendicular, as follows from right approximation
and dimension shifting. Applying H gives a projective
resolution of H_X.

The same resolution remains exact on applying Hom(−,H_V)
for each V∈C_K, by Yoneda and vanishing of first extensions
from the successive modules to V. Hence

    Extʲ(H_X,H_V)=0                         (j>0).

But H_X has a finite resolution by finite projectives,
since the first two steps give finite presentation.
Its last differential splits as a monomorphism by this
Ext vanishing with the last projective as target. Splitting
off successive terms proves H_X projective. Evaluation on
A_K now puts X in C_K. Thus C_K is n-cluster tilting.

## General fields

First drop the finiteness assumption for the rational
extension. A single approximation property descends to all
finite sets of variables, so C extends as n-cluster tilting
over each such field. Every finite module uses only finitely
many variables, so approximations extend from these fields
and membership in the perpendiculars can be tested there.
For example surjectivity on all maps out of base objects
extends by flatness and implies the approximation for all
summands. This also proves the same passage to a directed
union of arbitrary intermediate fields.

For general K take a transcendence basis B of K over F.
Each approximation property is equivalent to that over
F(B) by algebraic ascent and reflection, proving 1.
Under this hypothesis C_{F(B)} is n-cluster tilting.
Apply the algebraic test with base F(B) and each finite
intermediate field of K/F(B). This proves 3, with the
explicit test for existence. For K/F separable use instead
all finitely generated subextensions. By reflection each
has the approximation property. Each has a separating
basis, so passes the algebraic test over the corresponding
rational field. The union argument gives 2.

If the approximation properties hold at some infinite
transcendence degree, they hold over every rational field
on finitely many variables by reflection. Thus all fields
work. If F has infinite transcendence degree over its prime
field, first pass to its algebraic closure Ω for the two
approximation properties alone. By
[rigid descent and the embedding argument](../../auslander-questions/notes/2026-11-26-022134-fields-of-definition-for-rigid-approximation-categories.md#ascent-from-a-field-with-infinitely-many-transcendental-elements),
the rigid category C_Ω is extended from the algebraic closure
inside Ω of a finitely generated field of definition for A.
The extension to Ω has infinite transcendence degree, so its
approximations persist over every extension of Ω. Embed any
K/F into a common overfield with Ω and reflect. This gives 5.
It also gives the strengthening for an imperfect F of
infinite transcendence degree that if C extends as n-cluster
tilting to Ω, then it does over every K. Indeed it does over
the common overfield by the perfect case and reflects by
faithful base change.

## A boundedness test over a perfect field

For F perfect the following are equivalent.

* C extends as n-cluster tilting to some field of infinite
  transcendence degree over F.
* It does so over every field extension.
* For each d there is a finite list of objects of C such
  that every module of dimension d over an algebraic closure
  of F admits an n-term resolution using sums and summands
  of their scalar extensions.
* For each d a finite list as above supplies just the
  domains of right C-approximations over the algebraic
  closure. One can also use left approximations.

The first two are equivalent by the theorem. For the finite
list in the third, work over the algebraic closure and fix d.
The locus admitting an exact sequence with given terms from
the extended subcategory is constructible by writing matrices,
commutation, composition and rank conditions.

If all extensions work, generic points of all irreducible
closed sets have resolutions over their function fields.
After extending to these fields, any summands used are
already defined up to isomorphism over the algebraically
closed base, by indecomposability under extension and
Krull–Schmidt. The same terms thus work over a nonempty
open of each such set by clearing denominators. Noetherian
induction gives the desired finite list.

Such a resolution always supplies a right approximation
by dimension shifting and rigidity. Conversely, a finite
list with sum T suffices for all right approximations on a
dimension stratum iff for every V∈C the maps

    Hom(V,T) ⊗ Hom(T,X) → Hom(V,X)

are surjective throughout that stratum after scalar
extension. For each V separately this condition holds
over every extension of the algebraic closure if it holds
at all its rational points, since failure is constructible
by matrix ranks. Use the same T for all V. This gives
contravariant finiteness over a field of infinite
transcendence degree, proving the equivalence by 1 and 2.
The proof for left approximations is dual.

Over the algebraic closure there are just finitely many
rigid isomorphism classes in a bounded dimension, by open
orbits. Thus one may simply ask for a bound on the
dimensions of the indecomposable summands used, for each
fixed d. This test applies even when the perfect field is
countable.
