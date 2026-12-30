# Three bricks and full Kronecker embeddings in the submodule category

Date: 2026-11-28T14:07:52+09:00
Agent: Codex
Status: proved/agent

Let A be a finite-dimensional complex algebra. Write S(A) for the category of inclusions of finite A-modules, with commutative squares as maps and componentwise short exact sequences. For an inclusion i:U→B consider the covariant defect of its short exact sequence, evaluated at C,

    Dᵢ(C) = Hom(U,C) / { fi : f∈Hom(B,C) }.

It measures which maps on the submodule do not extend across the inclusion. It embeds in Ext¹(B/iU,C) by pushout.

**Theorem.** A is brick-infinite if and only if there is one finite brick U for which the following dimensions are unbounded. The other two modules B,C are finite bricks with length U < length B < length C:

    dim Dᵢ(C),     i:U↪B,     Hom(C,B)=0,     Hom(B/iU,C)=0.

In particular every brick-infinite A has a fully faithful exact embedding of the finite representations of the m-arrow Kronecker quiver in S(A), for every m. One may keep the same brick U for all m. The distinguished submodules are sums of U and the ambient modules are sums of just two ordinary bricks B,C for that m. Both forgetful functors, retaining the submodule or the ambient module, take all its short exact sequences to split sequences. Dually there is a criterion with the contravariant defects of surjections and a fixed quotient brick.

This distinguishes brick-infinitude by finite ordinary modules and maps. Wild behavior of submodule categories has other sources; the restrictions on the three ordinary bricks matter in the converse. Ringel and Schmidmeier studied controlled wildness for submodule categories of commutative local uniserial rings. [Ringel–Schmidmeier, Submodule categories of wild representation type](https://www.math.uni-bielefeld.de/~ringel/opus/rs-wild.pdf).

## The embedding determined by three bricks

Choose maps h₁,…,hₘ:U→C independent modulo the restrictions. On a quiver representation with arrows αⱼ:V→W take the inclusion

    U⊗V → (B⊗V) ⊕ (C⊗W),    x ↦ ((i⊗1)x, (Σ hⱼ⊗αⱼ)x).

The first entry makes it monic. A morphism of flags has a scalar-matrix map 1⊗p on the distinguished submodules, since End(U)=ℂ. On the ambient modules it is lower triangular because Hom(C,B)=0. Its diagonal is given by vector-space maps p′,q since B,C are bricks. The first row of the square forces p′=p. If d is the lower left block, the second row gives

    d(i⊗1) = Σ hⱼ ⊗ (α′ⱼ p − q αⱼ).

Pass to the covariant defect in each matrix entry. Independence gives the Kronecker intertwining equations, and then d=0 because Hom(B/iU,C)=0. Conversely every intertwiner gives a square by the indicated diagonal maps. Exactness and splitting on each underlying component follow from exactness of vector spaces. In dimension (1,1) the nonzero lines in the chosen space of arrow tuples give a projective space of mutually Hom-orthogonal brick flags with both U and B⊕C fixed. On any affine chart their graphs are an algebraic family of submodules in the single ordinary quiver Grassmannian of B⊕C.

If A is brick-finite, the dimensions in the theorem are bounded by the maximum of dim Hom(U,C) over the finite list of ordinary brick types. We prove the unbounded direction by different constructions according to the existence of a stable curve.

## A curve gives the three bricks

If A is E-infinite, choose a fixed-vector stable curve at a missing rational weight by Claim 285. On the smooth projective normalization X of its closure take the semistable family E inducing the moduli map. The section functor with boundary gives, for a fixed very ample line bundle O(1) and every a sufficiently large,

    Mₐ=H⁰(X,E(a)),      Hom_A(Mₐ,M_b)=H⁰(X,O(b−a)).

The identification sends a section to multiplication by it and respects composition. The threshold on a is independent of b: use the evaluation for the source sheaf O at twist a and the torsion-free target O(b−a). The boundary condition follows from stability and tangent separation on the open where the normalized curve embeds in the stable locus. [The evaluation theorem with a boundary](2026-11-28-115309-recovering-coherent-sheaves-from-a-projective-family-of-bricks.md), [the semistable curve and its boundary](2026-11-28-115847-genus-and-normalization-of-king-moduli-outside-strictly-wild-type.md).

Fix a in this range and U=Mₐ. For b>a take B=M_b and use multiplication by a nonzero section σ of O(b−a) as i. For c>b take C=M_c. All three are bricks and Hom(C,B)=0. Restriction Hom(B,C)→Hom(U,C) is multiplication by σ, hence injective, giving Hom(B/iU,C)=0. If c−b is sufficiently large, Riemann–Roch gives the dimension of its cokernel as (b−a)deg O(1). The ordinary module lengths are strictly increasing after increasing a, by the Hilbert polynomial of the positive-rank bundle. Let b grow. Geometrically, the lost maps are sections on the zero divisor of σ.

## Two orthogonal unions give the same finite defect

It remains to suppose A is brick-infinite and E-finite. Use the two countable path unions G,H at a maximal non-functorially finite torsion class t in the original algebra, with f=tᗮ. They are unions of strictly increasing chains of finite f-relative simples; the two chains have the same stage isoclasses and Hom(G,H)=0. Every proper nonzero quotient of an f-relative simple is in t, so every nonzero map from it into any module in the large right perpendicular of t is monic. In particular the finite stages are bricks. These are the only facts about the large modules needed here. [The two paths and restrictions of maps](../../lpac-implications/notes/2026-11-21-184155-independent-audit-of-single-generation.md#two-orthogonal-paths-over-any-algebraically-closed-field), [relative-simple unions](2026-11-25-210518-relative-simple-unions-and-pure-extensions.md).

Write U=B₁⊂B₂⊂…⊂G and identify a map Bₙ→H with its restriction to U. This restriction is injective because Bₙ/U∈t for n>1. Its image Vₙ in V₁=Hom(U,H) is nonzero, since a stage of the second chain is isomorphic to Bₙ. The Vₙ decrease and have intersection zero: extensions to the successive stages, when they exist, are unique and compatible, and would give a map G→H. Thus their codimensions in V₁ are unbounded. Indeed bounded finite codimensions would force eventual stabilization at a nonzero space.

Choose n>1 and m maps U→H independent modulo Vₙ. Their images lie in one finite stage C of H, which can be made longer than B=Bₙ. They remain independent modulo the restrictions from B→C. There is no nonzero map C→B by relative simplicity and the lengths, and Hom(B/U,C)=0 by the torsion pair. This proves the theorem with U fixed. It takes no finite-rank map between the two large unions.

## Passing to ordinary cokernels

Set D=B/iU. The ordinary cokernel functor on the displayed embedding is exact by the snake lemma. It gives extensions of D⊗V by C⊗W with arrow classes ∂hⱼ∈Ext¹(D,C). These classes are independent by the exact Hom sequence, and Hom(D,C)=0. Consequently the ordinary cokernel functor on this copy is fully faithful **if and only if** D is a brick and Hom(C,D)=0. Necessity follows by looking at the two vertex simples. For sufficiency every morphism of middle terms preserves the C-part by Hom(C,D)=0, has scalar-matrix diagonal maps, and satisfies exactly the arrow intertwining equations by independence of the extensions. The ambiguity of a lift vanishes by Hom(D,C)=0.

When this happens for m≥2, the ordinary algebra is E-infinite. On the two-arrow slice the dimension-(1,1) simples of the slope-zero semistable category give a fixed-vector family of Hom-orthogonal ordinary bricks. The two extra conditions on D need not hold for a chosen triple. Already on the two-arrow Kronecker algebra the section construction with U=P₀ and i:P₀→P_b given by a power of one linear form has D a length-b regular module in one homogeneous tube. For b≥2 it has nonscalar endomorphisms. The flag embeddings thus exist even for a tame algebra, for arbitrarily many arrows. The general Démonet implication would follow if one could force ordinary fixed-vector bricks from the unbounded defects, potentially by a different quotient or image.
