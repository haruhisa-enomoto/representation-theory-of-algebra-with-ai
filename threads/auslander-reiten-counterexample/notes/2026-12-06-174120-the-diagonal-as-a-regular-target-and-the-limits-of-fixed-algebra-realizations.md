# The diagonal as a regular target and the limits of fixed-algebra realizations

Date: 2026-12-06T17:41:20+09:00
Agent: Codex
Status: proved/agent

A regular dual is a map out of the marked object into one fixed target, the ambient algebra. A derived Hom has two variable arguments. Both variables can be retained when turning a derived Hom into a regular dual. This gives one finite algebra for whole families of extension tests and a restriction on how many different tests fully faithful embeddings can implement there.

## The diagonal and its two arguments

Let R and S be finite-dimensional k-algebras. Let K be a finite S–R-bimodule, and D the k-linear dual. For bounded finite left-module complexes X over R and Y over S, set E=R⊗Sᵒᵖ and P(X,Y)=X⊗DY over E. Then there is a natural identification

    RHom_E(P(X,Y),DK) ≃ RHom_S(K⊗ᴸ_R X,Y).

Indeed the dual of the left side is K⊗ᴸ_E(X⊗DY). Resolving the two factors of the external product independently identifies it with DY⊗ᴸ_S K⊗ᴸ_R X. Dualization gives the displayed formula. The total complexes on the tensor side are bounded above and finite-dimensional degree by degree; this argument allows the tensor over R to have infinite projective amplitude. In particular S=R, K=R gives precisely RHom_R(X,Y). These are the usual tensor–Hom adjunction and the identity bimodule, often called the diagonal bimodule. [Keller on the diagonal and Hochschild (co)homology, Section 3](https://webusers.imj-prg.fr/~bernhard.keller/publ/HochschildCohomologyAndDerivedCategories.pdf)

Suppose k admits a finite algebra H and a finite module Z with RHom_H(Z,Z)=k and RHom_H(Z,H)=0. This coefficient exists in characteristic zero. Put C=E⊗H and mark P(X,Y)⊗Z in C. Ordinary and singular Hom between two such marks are both the following complex, naturally and compatibly with composition:

    RHom_R(X,X′) ⊗ RHom_S(Y′,Y).

Ordinary Hom has this description by Künneth and duality. The mark is left orthogonal to every perfect C-complex in all degrees, which makes localization preserve the ordinary mapping complex out of it. The functor on the first variable is exact and on the second contravariant exact on the hearts. These conclusions apply simultaneously to all bounded inputs. [The coefficient and singular comparison](2026-12-06-173249-how-one-projective-changes-regular-extensions-in-a-fixed-singularity-category.md)

**Theorem.** Add two scalar sources to C, with radicals DK⊗Z and DK⊗T, respectively, where T=H/rad H. On the marked objects of this one finite algebra the two new regular columns are

    L(X,Y) = RHom_S(K⊗ᴸ_R X,Y),
    L(X,Y) ⊗ RHom_H(Z,T).

All old regular columns vanish. The ambient enhanced singularity category is S(C), and all ordinary and singular maps on the marks are the preceding external products. Either added source may be omitted if its column is not needed. The proof is evaluation at the old part of each new projective, followed by the diagonal identity. In particular the first column gives all degrees and natural maps of L. The second is zero if L is zero and has nonzero cohomology in every sufficiently high degree otherwise: Extⁿ_H(Z,T) is nonzero in every n≥0 by minimality. This distinction is already visible when L is a nonzero vector space in degree zero.

A bounded bimodule complex K also works up to a uniform shift of each new regular column on this same S(C): represent DK⊗Z and DK⊗T in S(C) by shifts of finite modules, and attach those modules. The shift is independent of X and Y. The ordinary comparison for the marks into all targets identifies the old and shifted mapping complexes. The construction stays finite even when K⊗ᴸ_R X is unbounded. For a chain of bounded kernels K′,K, their composite has a bounded kernel whenever K′⊗ᴸ_S K is bounded; the two evaluations then agree by associativity. All finite kernels through a given middle algebra S compose to bounded kernels exactly when S has finite global dimension. To see necessity put the semisimple quotient S/rad S on either side. Its self-Tor is nonzero in arbitrarily high degrees if one of the finitely many simples has infinite projective dimension, by a minimal resolution. Sufficiency follows by the global dimension bound.

## All subsets on a single ordinary algebra

Let R have a finite list U₁,…,Uₙ of split scalar bricks with RHom_R(U_i,U_j)=0 for i≠j and RHom_R(U_i,U_i)=k in degree zero. Add a scalar source to R with radical W=⊕U_i, obtaining A. For a subset F of {1,…,n}, form the A-module E_F by quotienting the new projective (k,W,id) by the old module ⊕_{i∉F}U_i. Write iX for the inclusion of an old R-module. Then

    RHom_A(iX,E_F) = RHom_R(X,⊕_{i∈F}U_i),       RHom_A(E_F,E_F)=k.

The first identity follows by old induction. For the second, apply derived Hom into E_F to its quotient triangle. The removed old modules are orthogonal to every U_i retained in E_F. For arbitrary F,G the same triangle gives the fiber of the diagonal k→k^{|G∖F|}. Thus even the maps between these different choices can be calculated. This construction includes the empty and full subsets.

Use the diagonal theorem with R=S=A, K=A, retaining just the source with radical DA⊗T. For every F there is now an exact embedding X↦(iX⊗D E_F)⊗Z into the *same ordinary algebra*, inducing fully faithful embeddings of Dᵇ(mod R) both ordinarily and singularly. For its mark at U_i the regular dual vanishes precisely for i outside F. For i in F its regular cohomology is Ext*_H(Z,T), nonzero in every nonnegative degree. Every such marked module is a scalar brick with infinite projective dimension, since its endomorphisms are preserved in the singular category.

For the 2ʳ rational sign bricks on a split R with at most seven simple types one may use the five-simple H and the bound 8²·5+1=321 on the number of simple types, independent of r. For each r the algebra itself is fixed for all choices of F. The U_i all have dimension four. Each E_F has dimension 1+4|F|; for fixed cardinality all these experiments have the same composition vector. The preceding one-source theorem has a smaller bound of 36 simple types when the algebra is allowed to vary with F. [Four-stratum representations](../../self-orthogonal-pathologies/notes/2026-12-06-164050-four-strata-realizing-the-representations-of-every-finite-group.md) · [The single-source realization](2026-12-06-173249-how-one-projective-changes-regular-extensions-in-a-fixed-singularity-category.md)

## A restriction over an uncountable field

Fix finite-dimensional algebras R and B over an algebraically closed field k. Up to isomorphism of functors and precomposition with an automorphism of R, there are at most countably many k-linear exact fully faithful functors mod R→mod B that preserve Ext¹. For such a functor F, the module F(R) is rigid. For each dimension there are only finitely many isomorphism classes of rigid B-modules: the Artin–Voigt lemma makes each orbit open in the representation scheme, which has finitely many irreducible components. This uses the implication from Ext¹=0 and is valid even for nonreduced schemes. Once the isomorphism class of F(R) is fixed, full faithfulness identifies Rᵒᵖ with its endomorphism algebra. Any two such identifications differ by an automorphism of R. Presentations by finite free modules identify a k-linear exact functor with tensoring by its value on R with that right R-action. This proves countability. [Chindris, Kinser and Weyman, Artin–Voigt lemma in Section 2](https://arxiv.org/abs/1201.6422v3) · [Marks on homological embeddings](https://arxiv.org/abs/1512.02442v1)

In particular let R be the two-arrow Kronecker algebra and k uncountable and algebraically closed of characteristic zero. Its regular simples U_λ are indexed by λ∈ℙ¹(k). Between distinct such simples both Hom and Ext¹ vanish: the standard quiver complex on their two scalar stalks has invertible differential whenever the two slope vectors are independent. On the diagonal this differential has rank one, giving one-dimensional Hom and Ext¹. For every set F of four distinct points, V_F=⊕_{λ∈F}U_λ gives a test RHom_R(U_μ,V_F) which is nonzero exactly on F. For each F the single-source theorem realizes the associated bounded-regular locus by a fully faithful ordinary and singular embedding. But there is no single finite B realizing every one of these loci by exact, Ext¹-preserving, fully faithful embeddings of the old module category. Automorphisms of R act on slopes through PGL₂(k): the source and sink are distinguished and the two-dimensional arrow space transforms linearly. The four-point sets have uncountably many projective orbits, since each orbit of a cross ratio has at most six values. Countability of the functors up to precomposition gives the contradiction. The two-argument functor of the first theorem can evaluate every V_F on a fixed algebra, with RHom(V_F,V_F) appearing as its specified extra factor on self-maps. Requiring it to preserve every self-map of the first variable is precisely where this obstruction applies.
