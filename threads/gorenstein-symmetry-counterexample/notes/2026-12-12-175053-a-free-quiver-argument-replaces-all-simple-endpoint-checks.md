# A free quiver argument replaces all simple endpoint checks

Date: 2026-12-12T17:50:53+09:00
Agent: Codex
Status: proved/agent. Independent audit deferred. Owner check pending.

There is a shorter route to the [degree-three transfer](2026-12-12-162238-from-assignments-on-relations-to-a-two-term-comparison-in-degree-three.md) for the [expanding matrix construction](2026-12-12-163510-a-fully-faithful-endofunctor-with-proper-image-on-the-derived-category-of-a-smooth-connective-algebra.md). It applies equally to the [two-length variant](2026-12-12-174028-two-lengths-of-equations-store-the-coefficient-matrices-directly.md). It eliminates the check that partial assignments compute ordinary Ext² at simple pairs, and the step changing the lifts on redundant projectives. The comparison can be the literal one throughout.

## The criterion

Keep the transfer notation. Write C for the **free** path algebra of the quiver and A for its quotient by all the displayed relations. Split the list of relations into two parts, structural equations and tests, and let A′ be the quotient by the structural equations alone. Assume the chosen substitution on ordinary arrows has the following properties.

* On arbitrary free quiver representations it gives an exact fully faithful functor F′ from finite C-modules to finite A′-modules inducing isomorphisms on first extensions.
* In free path coordinates the structural equations evaluate identically to zero. The tests evaluate to arrays of the old listed relations. Use those same arrays on formal relation symbols, with zero for the structural equations. Assume that the resulting operation on raw assignments at A,DA is injective, before imposing any identities and before dividing by variations.
* The image under F′ of a representation satisfies the tests exactly when the old representation satisfies the relations. Assume the normalized pullback condition 2 of the [transfer](2026-12-12-162238-from-assignments-on-relations-to-a-two-term-comparison-in-degree-three.md#a-hypothesis-on-assignments) for a subbimodule J₀ of identities.

Then the splitting and the conclusion of the transfer hold with this very substitution on the relation symbols. In the second hypothesis one may use arrays of path multiples provided the free differential identity and the stated injectivity hold.

## Proof

Restriction gives the required full embedding F on A with extension-closed image. Indeed an extension in A is an extension in A′, hence comes from a C-module by the first hypothesis. The tests force that module to be an A-module.

First ignore **all** identities among relations. The map on raw assignments is still injective after dividing by variations. To see this, suppose a substituted assignment is the variation given by off-diagonal entries of the new arrows. The variation vanishes on the structural equations. Thus these entries define an extension over A′ between the two substituted modules. By the first hypothesis the extension comes from a variation of the old free arrows up to a change of vertex splittings. Changing the splittings contributes zero to every relation value, since the two fixed representations satisfy all relations. Differentiating the substitution shows that the given substituted assignment equals the substitution of the old variation. Raw injectivity proves the assertion.

Apply this at X=A, Y=DA. The spaces modulo variations with no identities are the vector-space duals of the degree-two kernels V,V′ of Q and ΓQ, by the injective cogenerator argument of the transfer. The pullback is dual to m:V′→V. Hence m is onto. Since M:ΓQ→Q is an isomorphism on homology in degrees zero and one, its mapping cone is a length-three complex of projectives exact except at its **highest** homological degree. Splitting from the bottom up proves that U=ker m is projective with counts

    Tᵗ E₁ T − E₁,               E₁ = counts(Q₀−Q₁+Q₂).

To split m itself, observe that the inclusion U→ΓQ₂ is split. In fact this is the highest-cycle inclusion in the same cone, since Q₃=0. In particular the restriction to V′ is split.

Put K(J)=image(ΓJ→V′). Condition 2 gives m⁻¹(J₀)⊂K(J₀), exactly as in the transfer. Set Jₙ₊₁=m K(Jₙ). The sequence is increasing by surjectivity of m, and every K(Jₙ) contains ker m. Thus m⁻¹(Jₙ₊₁)=K(Jₙ). At stabilization this gives

    V′ ≃ U ⊕ V,              K(J) = U ⊕ J,

with m the projection. This is the required input for the [two-term calculation](2026-12-12-162840-a-source-a-terminal-vertex-and-the-two-term-comparison-for-extra-arrows.md). No adjustment of m is needed.

## Which equations are tests

In the [single presentation](2026-12-12-170353-reading-the-gorenstein-symmetry-construction-over-the-two-element-field.md#the-single-ordinary-presentation-to-use), use as tests precisely the equations **inside the line** testing the old relations. These are Q_I G_I=0 and the internal versions of all the outside equations, with the replacements in the two-length version if used. Everything else, including the actual outside equations, the definitions of the G_J, all constant laws and the path definitions, is structural.

Keep every prescribed numerical matrix fixed when dropping the tests. On a free old representation all structural equations hold exactly as written. The original description of the image by outside spaces of the given matrix form and isomorphisms of incoming columns works word for word: after identifying these spaces, the structural equations leave precisely one arbitrary map at each old arrow. The Gₐ read all tags, including the tags of the tests' coefficient operators themselves. The rows, column and scalar letters read all outside arrows. All other letters are uniquely determined. The same coordinate identifications recover morphisms. This image is extension closed by the [outside matrix calculation](2026-12-12-163510-a-fully-faithful-endofunctor-with-proper-image-on-the-derived-category-of-a-smooth-connective-algebra.md#the-heart-and-the-assignments) and the preservation of column isomorphisms under extensions. Therefore F′ has the first property.

Every listed old relation symbol is individually visible in a row, a column, a matrix entry or an identity block of the substituted tests. This remains true for repeated or even identically zero relations, since their formal symbols have separate coordinates. Only one copy of a test is needed to see the entry. Thus the second property holds. The third is exactly the reading of the representation and of the normalized assignment. In particular the entire [simple endpoint calculation](2026-12-12-163510-a-fully-faithful-endofunctor-with-proper-image-on-the-derived-category-of-a-smooth-connective-algebra.md#simple-endpoints) may be omitted in the Gorenstein symmetry proof.
