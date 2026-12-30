# Symmetry from one kernel over the socle quotient

Date: 2026-12-23T12:52:03+09:00
Agent: Codex
Status: proved/agent

## The test for ARS P11

Let A be the selfinjective Artin algebra in [P11](../QUESTIONS.md#p11-stable-equivalence-to-a-symmetric-algebra). Work blockwise on its basic algebra. Write D=Hom_R(−,E) for the ordinary duality over the commutative Artin base R, with E the minimal injective cogenerator. Symmetric means A≅DA as bimodules. Morita equivalence preserves this condition by the duality on the category of projectives, or by passing the bimodule isomorphism to a full corner and back. Set J=rad A, H=soc A, S=A/J. Write [U,V] for the R-span of the commutators of elements in U and V.

In a block of Loewy length at least three put B=A/H. Compute the single kernel

    W = ker( Hom_B(DB,B) → Hom_st(DB,B) ).

Here Hom_st is in the stable category of A. Equivalently take the target Hom space between the images in the given symmetric partner and use the induced map. Thus W is data of the socle quotient and its comparison with the stable category.

1. Seek a map g in W satisfying

       t(g(s)) = s(g(t))     for every s,t∈DB,         (1)
       im g = rad B.                                  (2)

2. For each such candidate the pairing on J given by

       (x,y) ↦ (g⁻¹(ȳ))(x̄)

   uses any preimage in DB of ȳ∈rad B. It descends by multiplication to a functional on J². Require that functional to kill

       (J² ∩ [A,A]) / [J,J]                            (3)

   in J²/[J,J].

Then A is symmetric if and only if some candidate passes. Over a field with separable semisimple quotient the second step is empty. The remaining criterion uses only B, its dual and W. It is linear symmetry of a tensor with a full-image condition. In particular if a stable equivalence is compatible on this one Hom kernel with an isomorphism of the basic socle quotients, symmetry passes in this setting. No lift on the remaining modules is required.

The [transport theorem](2026-12-23-125203-the-first-radical-layer-of-the-nakayama-automorphism.md) gives substantially more for arbitrary additive equivalences over perfect fields. Even when compatibility of the kernels is unknown, a generator satisfies part of (1) automatically. This proves symmetry for entire classes of algebras.

The smaller blocks have the following tests.

* Semisimple blocks are symmetric. On a division component take a functional nonzero on its quotient by commutators, using the reduced trace to its center and duality there.
* For J²=0 and J≠0 the test is an S-bimodule isomorphism J→DS whose associated functional on J kills J∩[A,A]. The functional is evaluation at 1. With separable residue over a field, J≅DS suffices. This requires one vertex in a connected basic block. Over an algebraically closed field the exceptional blocks are precisely the radical-square-zero cycles with at least two vertices. For instance the cycle on two vertices has stable category the same as two copies of that of the dual numbers. The node blocks are a genuine exception to unrestricted preservation, even over an algebraically closed field.

## Details

A basic selfinjective Artin algebra is Frobenius in the sense A≅DA on the left, since both sides contain the same indecomposable injectives once. A functional λ:A→E giving this isomorphism via x↦λ(−x) has no nonzero left ideal in its kernel. The corresponding pairing is nondegenerate on both sides. It defines the Nakayama automorphism ν by λ(ab)=λ(bν(a)). Both socles agree with the annihilator of J, using the pairing and ν(J)=J. The same two-sided annihilator identity holds for J².

In a nonsemisimple block every indecomposable projective has simple essential socle. If one has length two, the top i and socle j give the only arrow out of i and the only arrow into j in the convention for projective layers, with both multiplicities one. Indeed the same module is the injective hull of j. The Nakayama permutation is induced by an algebra automorphism, carries i to j or inversely according to convention, and preserves the lengths. The entire cycle is a block. Thus in longer blocks H⊂J². Over a split field, the length-two cyclic description and the products forced to be zero give the path algebra modulo paths of length two. More generally each indecomposable nonprojective in such a block is simple. A projective presentation has semisimple kernel in the radical of the cover, and submodules there are carried to coordinate submodules by automorphisms of the cover, since the maps on socles of projectives lift by injectivity. This proves the asserted example and explains the lack of information in its stable category.

For J²=0, a trace on A restricts to an S-central functional on J. Nondegeneracy means precisely that J→DS, x↦(s↦λ(sx)), is an isomorphism. Conversely the functional in the test extends to a trace on A by injectivity of E, using A/[A,A]. It is nondegenerate since the socle is J. In the separable case a Wedderburn section makes the remaining obstruction [S,J], killed by S-centrality.

Now assume H⊂J². Under any Frobenius isomorphism the submodule J corresponds to DB, since J is the annihilator of H. Thus DB is projective-free. Every g in W lifts to a map r:DB→A by projectivity of the module through which g factors. Its image lies in J, since surjecting onto any projective top would split off the corresponding projective. Condition (2) forces r onto J by Nakayama's lemma, hence r is an isomorphism to J. Define λ(x)=r⁻¹(x)(1) for x∈J and extend to A by injectivity of E. Then

    r⁻¹(x)(b̄) = λ(bx)     for b∈A, x∈J.

This is a Frobenius functional because its kernel contains no nonzero left ideal of J and the socle is essential. Conversely any Frobenius functional gives such a g by inverting this identification and projecting to B.

It follows that (1) is precisely λ([J,J])=0 and the pairing in the test is λ(xy). Different preimages of ȳ differ in r⁻¹(H), which kills rad B. In particular λ on J² is determined by g. The assertion about (3) is now exact. If the test passes, the functional on J² extends across A/[A,A] and is still nondegenerate because H⊂J². A symmetrizing form gives a passing candidate in the reverse direction.

Over a field with separable quotient choose a Wedderburn section of S and an S-bimodule complement of J² in J. The identity

    [a,xy] = [ax,y] + [ya,x]

gives [A,J²]⊂[J,J]. Commutators of S with itself or with the chosen complement stay in those two respective summands. Hence J²∩[A,A]=[J,J], proving the simplification.

## A linear version over separable residue

The full-image requirement can be checked in the space of symmetric solutions without any search for a generic element over a finite field. In a connected longer block ask whether the image of that space under postcomposition B→A/J² is nonzero. We prove any solution surviving there has full image.

Fix one Frobenius functional λ and its identification r:DB→J. For each g projectively trivial choose a lift to J. Relative to r it is an endomorphism of the left module J. This extends into A by injectivity, hence is right multiplication by u∈A. Thus

    g(λ(−x)) = xu mod H.

The symmetry equation is λ(xuy)=λ(yux) for all x,y∈J. In particular it applies when y∈ann(J²). This equation gives

    ν(x) ν(u) ≡ u x  mod J²    for x∈J

by moving the factors to the other side of λ and pairing with y.

The projected map is nonzero exactly when ū acts nontrivially on the right of J/J². In the product of vertex division rings, mark the vertices where ū is nonzero. For x nonzero on an arrow component e_j(J/J²)e_i, the left side is ν(xu) and is nonzero exactly when i is marked. The right side is nonzero exactly when j is marked. Thus a nonempty marking covers the block. In this case u is a unit and g has the required image. This argument for the full-image condition itself works over the Artin base.
