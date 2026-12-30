# Projective covers and purity of representation functors

Date: 2026-11-28T06:38:50+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Let A and B be finite-dimensional algebras over any field k, and F:mod B→Mod A an exact k-linear functor. A short exact sequence of A-modules is pure if applying Hom_A(T,−) preserves exactness for each finite T. Write J for the Jacobson radical of B and use left modules.

**Proposition.** F takes every short exact sequence to a pure exact sequence if and only if F(B)→F(B/J) is a pure epimorphism. Equivalently, for each finite T the functor Hom_A(T,F−) is a direct sum of functors Hom_B(Pᵢ,−) represented by indecomposable projectives. When these conditions hold, the same conclusion applies to C(F−) for every k-linear vector-space-valued functor C exact on pure short exact sequences, in particular every coherent functor on Mod A.

**Proof.** Write πᵢ:Pᵢ→Sᵢ for the projective covers of the nonisomorphic simples. The regular module and its top make B→B/J a sum of copies of the πᵢ with positive multiplicities. For a k-linear left exact H:mod B→Vectₖ, suppose each H(πᵢ) is onto. Choose a left basis of H(Sᵢ) over Dᵢ=End_B(Sᵢ) and lift each basis vector to H(Pᵢ). An element of H(Pᵢ) defines a natural map Hom_B(Pᵢ,−)→H by Yoneda. Taking the sum over all the lifts gives an isomorphism on simples, since Hom_B(Pᵢ,Sᵢ)=Dᵢπᵢ and Hom_B(Pᵢ,Sⱼ)=0 for j≠i. The domain is exact. Induction on composition length, applying the two functors to a short exact sequence with simple quotient, proves that the map is an isomorphism everywhere. In particular H is exact. This argument allows infinite bases.

Apply the calculation to H=Hom_A(T,F−), which is left exact. Purity of the displayed regular-module epimorphism supplies all the lifts and therefore makes every F-image sequence pure. The converse follows by testing that one sequence. Once images of sequences are pure, C(F−) is exact and the same Yoneda calculation applies to it. If F extends to all B-modules and preserves filtered colimits, it also takes all short exact sequences of arbitrary modules to pure sequences. A short exact sequence is the filtered union of its restrictions to the finite submodules of its middle term, and finite T commute with these colimits under Hom.

## The factorization through injectives and projectives

Suppose F satisfies the proposition and is fully faithful. Let X,Y be finite B-modules. If Fg, for g:X→Y, factors through a pure-injective A-module, then g factors through an injective B-module. Choose X↪I with I finite injective and extend the first factor along the pure monomorphism FX↪FI. Its composite into FY comes from a map I→Y by fullness. Faithfulness gives the factorization of g. Dually, factorization through a pure-projective in the target gives a factorization through a projective in the source. If the intermediate module M is both, choose a finite projective epimorphism P→Y as well. The two maps for the factorization of Fg extend and lift to give

    FX → FI → M → FP → FY.

Fullness on FI→FP and faithfulness give a factorization X→I→P→Y in mod B. In particular an object with pure-injective image is injective in the source, and an object with pure-projective image is projective. Apply the assertions to its identity. These arguments extend to arbitrary source modules when the extended F is fully faithful and takes all exact sequences to pure sequences.

For the two-arrow Kronecker algebra there are no maps from injectives to preprojectives, or from preinjectives to projectives, as follows from the Kronecker Hom spaces. A finite A-module is both pure-injective and pure-projective. Thus every map in the finite Kronecker category whose image factors through a finite A-module is zero. Even factorization through an arbitrary pure-injective forces a map with preprojective target to vanish. There is no nonzero finite Kronecker module that is both projective and injective, so every nonzero finite Kronecker module has infinite-dimensional image under such a full F.

For a functor full only on the preprojectives, the nonsplit mesh 0→Pₙ→Pₙ₊₁²→Pₙ₊₂→0 still has nonsplit image, since a retraction would come from the source. The image sequence is pure, so FPₙ cannot be pure-injective, for every n≥0. In particular no nonzero forward morphism Pᵢ→Pⱼ has finite-rank image under F, even with i=0. Such a morphism is monic in mod B and F is exact. The same conclusion holds after any additive functor preserving pure exact sequences if the composite remains full and faithful on the preprojectives. The composite is exact on the whole source since the first functor sends exact sequences to pure ones.

## What a finite test sees in a pure Kronecker extension

Let F be the usual Kronecker extension functor associated to two classes ξ₀,ξ₁ in Ext¹_A(H₁,H₂). For X=(V,W;α,β) it gives the extension of H₁⊗V by H₂⊗W defined by ξ₀⊗α+ξ₁⊗β. The canonical sequence for the source projective of vector (1,2) corresponds to (ξ₀,ξ₁) in Ext¹(H₁,H₂²). Its image is pure if and only if both classes are pure. Indeed maps from finite modules to H₁ lift exactly when their pullbacks of both classes vanish. The projective at the sink is simple. These are all the projective cover tests in the proposition.

If both classes are pure, each coherent vector-space-valued functor C therefore has a natural isomorphism in the finite Kronecker module X

    C(FX) ≅ (C(H₁)⊗ₖV) ⊕ (C(H₂)⊗ₖW).

The multiplicities come from evaluating on the two simples and the functors represented by their projective covers are the vertex evaluations. The splitting is a choice for each C.

One can retain morphisms between a collection of finite tests. For a finite T let Qᵢ be its trace in Hᵢ, the sum of the images of all T→Hᵢ. Suppose Q₁ is finite, equivalently dim Hom(T,H₁)<∞. There is a natural A-module isomorphism in X

    tr_T(FX) ≅ (Q₁⊗ₖV) ⊕ (Q₂⊗ₖW).

To obtain compatible splittings, lift Q₁↪H₁ once to an A-map s:Q₁→F(P₁) along the pure epimorphism at the source projective P₁. A vector v∈V specifies a Kronecker map mᵥ:P₁→X. The maps F(mᵥ)s assemble to a natural A-map Q₁⊗V→FX lifting the inclusion in H₁⊗V. Its image belongs to the trace since T generates Q₁ and all scalar multiples and sums of maps can be used. The image intersects H₂⊗W trivially. Given a map T→FX, its projection lands in Q₁⊗V. Subtract its lift along the natural A-map just constructed. The difference has image in Q₂⊗W, and all of this latter submodule lies in the trace. This proves the formula, with no bound on Q₂. Applying Hom_A(T′,−) gives a splitting natural in both X and T′∈add T, since all such maps into FX land in the trace. A finite collection of test modules can be treated by taking its direct sum.

In the [fully faithful construction from two pure extensions](2026-11-27-054913-purity-detects-splitting-after-taking-ultraproducts-of-extension-pencils.md), the traces in FPₙ are therefore Q₁ⁿ⊕Q₂ⁿ⁺¹ for every such T. If the positive-index terms of this functor are kept and a finite T is proposed as a new first term, fullness requires dim Hom(T,FPₙ)=n+1 for all n≥1. The vertex formula forces dim Hom(T,H₁)=0 and dim Hom(T,H₂)=1. All its traces are n+1 copies of the image of the unique map T→H₂ up to scalar. This rules out the varying quotients in the [first-preprojective criterion](2026-11-28-063322-the-trace-of-the-first-kronecker-preprojective.md) for every such replacement.

The standard two-extension functor on all Kronecker modules preserves filtered colimits, as is seen from the two vertex tensor factors and their natural short exact sequence. If fully faithful there, it sends the ordinary Kronecker generic module to a module which is neither pure-injective nor pure-projective. The source module is indecomposable and infinite-dimensional, hence neither injective nor projective over the Kronecker algebra. The factorization assertions apply to its identity. This explains why the endomorphism field of that particular image can be k(t) while its endolength is infinite. The existence of another fully faithful preprojective copy with a finite-rank map for every brick-infinite algebra remains open.
