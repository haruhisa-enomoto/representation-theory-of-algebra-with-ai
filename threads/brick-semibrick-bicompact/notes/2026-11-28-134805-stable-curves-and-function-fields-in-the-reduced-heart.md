# Stable curves and function fields in the reduced heart

Date: 2026-11-28T13:48:05+09:00
Agent: Codex
Status: proved/agent

Let A be a finite-dimensional complex algebra and θ any real weight. Write t for the finite modules with nonnegative θ on all quotients, f for its right Hom perpendicular, and (T,F) for the induced pair in all modules. The small tilted heart H has ordinary cohomology in f in degree −1 and t in degree zero. Its large version is Ind(H). The category W of finite θ-semistables, in degree zero, is a Serre subcategory of H. Its simples are the θ-stable modules. Write L=H/W. The localization of Ind(H) by Ind(W) is Ind(L), and Ind(W) embeds in ordinary modules as the directed unions of finite semistable modules along inclusions in W. [Localization of the numerical heart](2026-11-28-130836-simple-objects-above-a-rational-tf-cone.md).

**Theorem.** The following conditions at θ are equivalent.

1. There are infinitely many pairwise nonisomorphic θ-stable modules of one composition vector.
2. The large heart has a simple G[1] with G of uncountable complex dimension.
3. Some G∈F of uncountable dimension has G/U∈T for a finite submodule U. Equivalently this G[1] is finitely generated in the large heart.
4. The endomorphism algebra of some object of the small category L contains ℂ(x) as a unital ℂ-subalgebra.
5. Some morphism space of L has uncountable complex dimension.

In condition 4, each integral curve of stable moduli at θ supplies its own function field inside such an endomorphism algebra. When these conditions hold, a relative neighborhood of θ in one rational hyperplane consists entirely of missing weights. At a rational weight there are just two possibilities for L: all Hom spaces are finite-dimensional, or the five conditions hold. Globally, E-finiteness over ℂ is equivalent to Hom-finiteness of L at every real θ.

## Removing the positive slopes

Fix a strictly positive additive length ℓ and finite U as in condition 3. Set P=G/U. For each s>0 the largest finite submodule Pₛ of P in the weak torsion class of θ−sℓ exists. Finite submodules in that class are closed under sums. For any such nonzero submodule N its finite preimage in G belongs to f, giving

    sℓ(N) ≤ θ(N) < −θ(U).

This bounds ordinary length and proves existence. These submodules increase as s decreases. Their union P₊ is the union of just the P₁/ₘ and has at most countable ordinary dimension.

Write t⁺ for the strict class of modules of positive θ on every nonzero quotient. Every finite t⁺-submodule of P is contained in Pₛ for some s>0, since it has only finitely many quotient vectors. Each Pₛ belongs to t⁺. Express P as a directed union of finite t-submodules N. Their t⁺-radicals rN are functorial and their union equals P₊: every Pₛ is contained in some N and then in rN. The modules N/rN are in W. In fact their quotients have nonnegative weight, and their submodules have nonpositive weight by the strict torsion pair. Taking filtered colimits gives

    P/P₊ = colim (N/rN) ∈ Ind(W).

The transition maps need not be monic. The exact inclusion of W in finite A-modules extends to a fully faithful, filtered-colimit-preserving inclusion on Ind-categories, since the objects of W are finitely presented over A.

The preimage U₊ of P₊ in G has at most countable dimension. Put Z=G/U₊. For every stable B, Hom(B,Z) embeds in Ext¹(B,U₊) and thus has at most countable dimension. If there are only countably many stable types, the successive socles of Z in Ind(W) are at most countable-dimensional: at each stage Zᵢ the same bound holds for Hom(B,Z/Zᵢ) by the ordinary exact sequence and the bound on Ext¹(B,Zᵢ) from a finite projective presentation. Each socle layer is a sum over the simple types with at most countable multiplicities, and the layers exhaust this locally finite-length object. This would make G countable-dimensional. Thus 3 implies uncountably many stable types, some of a common vector, proving 1. The same proof over any field bounds dim G by the maximum of ℵ₀ and the number of θ-stable types. For 2 implies 3, every quotient of an almost torsion G by a nonzero finite submodule belongs to T. [Finite generation of G[1] and the counting argument](2026-11-28-133723-uncountable-almost-torsion-modules-at-real-weights.md).

## The module of rational sections

Assume 1, with common vector d. Choose an integral weight giving the signs of θ on every vector 0≤e≤d. Indeed one can approximate θ by rationals in the common annihilator of the integral vectors where equality holds and then scale. In vector d the two (semi)stability tests agree. The stable open of King's projective moduli space thus has a positive-dimensional component. Choose an integral curve meeting the stable open and take the smooth projective normalization C of its closure. There is a vector bundle family E of A-modules on C with every fiber θ-semistable and with pairwise distinct stable fibers on a dense open. This uses descent of the generic representation by Tsen and semistable extension of lattices at the boundary. [Construction with bound relations](2026-11-28-115847-genus-and-normalization-of-king-moduli-outside-strictly-wild-type.md), [King, §§4–5](https://doi.org/10.1093/qmath/45.4.515), [Belmans et al., Proposition 5.6.2](https://msp.org/ant/2026/20-4/ant-v20-n4-p03-p.pdf).

Write K=ℂ(C), and view the generic fiber G as an ordinary A-module by restriction of scalars. It lies in F. Otherwise some fixed finite M∈t maps nontrivially to G, so the map spreads to nonzero maps to the general stable fibers. Each must be epic, since a proper nonzero submodule of a stable fiber has negative weight and an image of M has nonnegative weight. The map kills rM and hence factors through the semistable M/rM. Its possible stable quotients belong to a finite set of simple factors, contradicting the varying stable fibers.

After a high twist the vertex bundles of E have vanishing H¹ and are globally generated. Set U=H⁰(C,E)⊆G. For every effective divisor D, H⁰(E(D))/U is the space of sections of E(D)/E. Adding points one at a time filters this finite module by semistable fibers, hence it belongs to W. For D≤D′ the same assertion holds for the quotient between their section modules, by H¹(E(D))=0. This vanishing follows from that for E and the zero-dimensional quotient. Every rational section has a finite pole divisor. Thus G/U lies in Ind(W). Multiplication by K acts faithfully on G, and dim G is uncountable: K contains ℂ(x), with the linearly independent elements 1/(x−a) for a∈ℂ.

The inclusion U⊆G induces an epimorphism U[1]→G[1] with kernel G/U in the large heart. Hence G[1] is finitely generated and has a simple quotient, by taking a maximal proper subobject. The quotient is shifted, say J[1], since there are no maps from G[1] to a degree-zero module and each simple has one of the two degrees. Thus J∈F and Hom(G,J) is a nonzero right K-space by precomposition. Restriction to U is injective since G/U∈T. Therefore Hom(U,J), and hence J itself, has uncountable dimension. This proves 2. In the quotient by Ind(W), the same epimorphism identifies qG[1] with qU[1]. This object is nonzero since Ind(W) is in degree zero. Consequently K acts on the small object qU[1] by a unital embedding. This proves 4, and 4 implies 5 by the independent rational functions above.

## Counting maps in a Serre quotient

Let H₀ be any Hom-finite linear abelian category and W₀ a Serre subcategory of finite-length objects with at most countably many simple types. Every Hom in H₀/W₀ has at most countable dimension. Here is a construction of the denominators for fixed source X and target Y. Enumerate the simple types B₁,B₂,…, repeating if the list is finite. From X₀=X take Xₙ₊₁ to be the common kernel of a basis of maps from Xₙ to each of the first n+1 simple types. The quotient X/Xₙ lies in W₀. Dually start Y₀=0, and add to Yₙ the preimages of the sum of the images of bases of the maps from those simples to Y/Yₙ. Then Yₙ∈W₀. For W₀=0 the constant chains suffice.

For each X′⊆X with X/X′∈W₀ the first chain eventually lies in X′. Once a simple quotient of the image of Xₙ in X/X′ is on the list, the image must shrink at the next such step if it still surjects to that simple. Equivalently, descend along a fixed composition series of X/X′, allowing each simple its turn. Dually every W₀-subobject of Y is eventually contained in Yₙ. The Serre-quotient formula now expresses Hom(qX,qY) as a filtered colimit over the countably many pairs (n,m) of the finite-dimensional Hom(Xₙ,Y/Yₘ). This proves the bound. It applies to H here since H is inside the bounded derived category of finite modules over A. If 1 fails there are only countably many stable types since there are countably many vectors. Hence 5 implies 1.

When W has a finite-dimensional algebra as a module model, the same argument gives finite-dimensional Hom in L. For a projective generator P of W and any W-subobject B⊆Y, the length of B in W is at most dim Hom(P,B)≤dim Hom(P,Y). The dual bound uses an injective cogenerator I and dim Hom(X,I) on all W-quotients of X. Sums of W-subobjects and intersections of kernels of W-quotients therefore attain their extrema in H. The single resulting pair of denominators computes Hom(qX,qY). At a covered rational weight W has such a model by silting reduction; at a missing rational weight condition 1 holds by [the prescribed rational weight theorem](2026-11-28-133104-stable-families-at-the-prescribed-missing-weight.md). In E-finite type all wide categories have finite-dimensional module models by Claim 9, so this also proves the global Hom-finiteness criterion.

Finally, for the family in 1 the finitely many possible proper nonzero submodule vectors appearing in its members all have strictly negative θ-value. They stay negative in a relative neighborhood in dᗮ. All the same bricks remain stable there, which excludes membership in any silting face by reduction. For an irrational missing weight with W=0, L is simply the Hom-finite H, and every finitely generated shifted object is at most countable-dimensional. That case cannot be detected by a stable curve at the weight itself.
