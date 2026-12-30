# One infinite brick determines a ring epimorphism and two semibricks

Date: 2026-12-22T09:11:38+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Use the [ring epimorphism](2026-12-22-090950-the-operator-algebra-at-an-infinite-label-and-its-finite-quotient.md)

    A → B=A/J_I ⊆ F

at a maximal interval I=[u,s] avoiding functorially finite
classes for a finite-dimensional E-finite algebra A over any
field. Throughout this note u,s,W=s∩u^⊥,f=s^⊥ refer to the
**original A**. Perpendiculars use finite modules unless
indicated otherwise. Write 𝒯=Gen u, ℱ=u^⊥ in Mod A, and
H=ℱ[1]∗𝒯 for the large tilted heart, with h its finitely
presented part. Let Σ be the family of infinite simple shifts
at u. Their common finite left Hom annihilator is s by
[the endpoint theorem](2026-12-22-020426-transport-of-infinite-bricks-across-a-maximal-wide-interval.md).

## The conclusions

* F is canonically the [operator algebra F_u](2026-12-22-023544-uniform-detection-and-algebras-of-operators-on-infinite-semibricks.md).
  Thus **one** G[1]∈Σ determines the ring epimorphism.
  Its opposite is the corresponding algebra at the lower
  endpoint D f of the opposite interval. These give a pair
  of infinite semibricks, one on each side of A.
* Restriction and shift give a fully faithful exact embedding

      F-Mod → H,           M ↦ M[1],

  closed under arbitrary subobjects, quotients, sums, products
  and filtered colimits in H. Its image is the **smallest**
  subcategory closed under subobjects, quotients, products
  and sums containing any one member of Σ. The infinite
  simple F-modules give exactly Σ. The finite simple F-modules
  give some of the W-simples shifted.
* The ordinary restriction image is definable and preserves
  and reflects purity. In particular it lies in the wide
  category β(ℱ) of modules whose every map into ℱ has
  cokernel in ℱ. Here we do not require the restriction
  image itself to be closed under ordinary extensions.
* For any finite A-module V, write P_u(V) for the pointed
  module of the operator algebra construction. Then

      P_u(V) = (F⊗_A V) / ⋂_{a:F⊗V→G} ker a                  (1)
             = (F⊗_A V) / ⋂_{b:F⊗V→F} ker b.

  The maps are F-linear. More generally the two intersections
  agree on **every finitely presented F-module** and for
  every G with G[1]∈Σ.

## Infinite simples

Use that every F-module restricts into ℱ and has no maps
to f, that F/B∈Gen u on the left and that

    (F/B)⊗_A s=0

by the opposite stage test. Thus in any F-module a B-submodule
in s is F-stable and the kernel of any map to an object
of ℱ is F-stable. Indeed use the action modulo the submodule
or kernel and the tensor and Hom tests, respectively. The
argument applies also to infinite submodules in Gen s by
unions or the same tensor test.

Take an infinite simple F-module G. It lies in the common
core

    D(I) = {Y : Hom_A(s,Y)=0=Hom_A(Y,u^⊥)}

by stability of finite s-submodules and of kernels of maps
to finite members of u^⊥. For 0≠x∈G we have G/Ax∈𝒯 by
the map from F/B. Thus G[1] is simple in H provided each
embedding into Z∈ℱ has cokernel in ℱ, by the usual
[almost torsion criterion](2026-12-22-005414-infinite-simple-objects-at-every-non-functorially-finite-pair.md).

To check this last condition, use a [separator θ](2026-12-22-063043-wide-intervals-and-multiplicities-of-simples-in-the-tilted-heart.md)
strictly positive on nonzero u and strictly negative on
nonzero f, with θ(W)=0. Every finite part of G is contained
in a finite submodule U with θ[U]>−ε for any ε>0. Indeed
G contains every negative label at s by the [common core
tests](2026-12-22-025519-two-sided-tests-and-orthogonality-in-common-cores.md). Choose one of absolute
weight <ε by [weight decay](2026-12-22-063236-relative-simples-at-both-ends-of-a-wide-coatom.md).
Enlarge it to U with quotient in u using the directed union
of finite torsion modules modulo the label.

If Z/G contains a nonzero finite T∈u, lift it to a finite
submodule L of Z with image T. Use ε=θ[T] and take U
containing L∩G. Then θ[L+U]=θ[T]+θ[U]>0, impossible
in ℱ. This proves simplicity. Every finite simple F-module
is W-simple by the stage theorem, and gives a simple
W[1] in H by the endpoint theorem.

Conversely take H₀[1]∈Σ. Map H₀ nontrivially to an
ultrapower of the G just used. Indeed fix 0≠x∈H₀ and
use the cofinal finite submodules V containing Ax with
V/Ax∈u. Each V∈f has a nonzero map to G by the common
core tests, necessarily nonzero on x. Take an ultrafilter
containing the tails and send each element to its coordinate
images, with zero on the indices where it is undefined.
The ultrapower is an F-module. Since H₀ is almost torsion,
this map is monic with cokernel in ℱ. Hence H₀ is F-stable
by the kernel test, and its F-action is unique. It must be
simple over F since F-quotients belong to ℱ. This proves
the bijection. Existence of G and faithfulness of every
infinite simple are part of the ring theorem.

## Subquotients in the heart

We extend the [argument at a strict cut](2026-12-12-235028-subobjects-quotients-and-two-lengths-in-the-tilted-heart.md).
The embedding is exact by the triangles of ordinary short
exact sequences. It preserves sums and filtered colimits
by finite type, products by the shifted product formula
of [Claim 255](2026-12-22-084755-countable-generators-and-products-in-the-wide-category-of-a-torsion-pair.md).
For X∈H write

    V(X) = H⁻¹(F⊗ᴸ_A X).

Since F⊗_A 𝒯=0 by the ℱ test on D(F_A), the complex has
cohomology in degrees ≤−1. Thus V is left adjoint to
the embedding by derived adjunction and truncation. For
X∈h this is a finitely presented F-module: take projective
terms finite through degree −2 and zero above degree zero.
After extension to F the last differential is split epic
and one can cancel its contractible part.

The unit X→V(X)[1] is epic. For X∈h, V(X)[1] is finitely
generated in H since F[1] is, being a quotient of B[1]
by F/B∈𝒯, B∈f. If the cokernel were nonzero it would
have a simple quotient. Such a simple is either from Σ or
a W-simple shifted. In the latter case any nonzero ordinary
map from V(X) to the W-simple has F-stable kernel. Its
image is a finite F-module in W by the restriction tests,
so equals the W-simple by wideness. In both cases the
simple lies in the embedding, contrary to adjunction since
the quotient kills the unit. This proves epicity on h,
and then on H by filtered colimits. The embedding is
therefore subobject closed: a monic into the image factors
through the unit, which must be invertible. Quotient closure
follows by exactness and fullness.

For every G[1]∈Σ the regular F-module embeds in a product
of copies of G by faithful evaluation. This is also a monic
of shifts since the ordinary cokernel is an F-module. The
minimality assertion now follows by free presentations.
The [description of β](2026-12-22-084755-countable-generators-and-products-in-the-wide-category-of-a-torsion-pair.md) gives its stated inclusion.
In particular even products of distinct types from Σ have
**only shifted subquotients**.

## Identification and purity

Use the evaluation on G to realize F inside the product,
with 1 the tuple of all elements of G. Modulo B its image
is torsion, and the remaining quotient is in ℱ. Thus this
is exactly the defining torsion radical construction of
F_u=P_u(A). Its multiplication agrees by the description
via right multiplications, or by evaluation at 1.

The restriction image consists of the Y∈ℱ such that for
each finite stage C_i, the map

    Hom_A(C_i,Y) → Hom_A(A,Y)

is bijective. Indeed maps extend using the action, uniquely
since C_i/B∈u. Conversely take the union of the extensions
at each value on 1. Precomposing the unique maps F→Y by
right multiplications gives an associative left F-action.
These are coherent vanishing tests, proving definability.
A pure sequence stays pure by taking filtered colimits
of split sequences. Conversely test with right F-modules
and use the tensor identification from ring epimorphy.
As in [Claim 178](2026-12-22-024345-regular-modules-and-pure-extensions-over-the-simple-target.md),
the restriction also preserves pure-injective envelopes
and pure Ext in all degrees, using linear equations and
full faithfulness.

## Pointed modules and arbitrary finite presentations

The unit on (V/τ_u V)[1] is the shifted canonical map to
(F⊗_A V)[1] by ordinary adjunction, with τ_u the torsion
radical. The corresponding quotient by all maps to G[1]
now gives (1), using subquotient closure. To compare the
two intersections for arbitrary finitely presented M over
F it suffices to show that every element detected by a
map to G is detected by a map to F. The other direction
uses faithfulness of G.

For every i the C_i-module obtained by restriction of G
is a union of finite submodules. It need not itself be a
sum of simples. Present M by a finite matrix over one
stage and represent the element by a row over that stage.
A map to G detecting the element is a tuple solving the
finite relations on which the row acts nontrivially. As
an ordinary A-module every finite submodule of G embeds
in a negative label of s by [the finite submodule theorem](2026-12-22-012045-varying-an-infinite-simple-with-its-finite-submodules-fixed.md).
Take the finite C_i-submodule of G generated by the tuple.
Over A it embeds into a negative label, hence into F: any sufficiently
late stage C_j has a simple submodule in N, since C_j∈f,
and these grow without bound by escape. Use the [embedding
between the lists](2026-12-22-090839-finite-algebras-acting-on-both-lists-at-a-maximal-interval.md). This A-embedding in F
is automatically C_i-linear by the defect test since F∈ℱ.
Thus the same finite system has a solution with the required
nonzero row in F as well.
This proves (1) and the more general assertion on M.
