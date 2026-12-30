# Finite exact subfunctors and the quiver of the source

Date: 2026-11-28T07:01:58+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Let B be a split basic finite-dimensional algebra over k. The following are equivalent.

1. The ordinary quiver of B has no oriented cycle.
2. For every finite-dimensional k-algebra A, every exact k-linear functor F:mod B→Mod A is a directed union of exact subfunctors taking finite-dimensional values.

All inclusions here are pointwise monomorphisms. In (2), any prescribed r vectors in F(B) belong to one such subfunctor F₀ with dim F₀(B)≤c(A,B)r. If the quiver has a cycle there is a nonzero exact functor with no nonzero finite-dimensional exact subfunctor, already for a truncated polynomial target.

## Subfunctors and finite observations

Use left modules. Put M=F(B), a left A, right B bimodule. Finite free presentations and right exactness identify F with M⊗_B− on mod B. Exactness makes M flat on the right, hence projective over the finite-dimensional algebra B. Indeed exactness on all modules follows by filtered colimits from finite modules. For a flat right module choose a direct sum of finite projectives mapping isomorphically to its semisimple top. Lift to an epimorphism onto the module using nilpotence of rad B. Its kernel has zero top by flatness, hence vanishes. This is the finite-presentation form of the [Eilenberg–Watts construction](https://faculty.nymana.wwu.edu/General%20Watts-final.pdf).

Write M=⊕ᵢ Vᵢ⊗ₖeᵢB as a right module. If the quiver is acyclic, order the primitive idempotents so eⱼBeᵢ is zero for j<i and eᵢBeᵢ=keᵢ. A acts by block triangular right B-endomorphisms. Its diagonal on Vᵢ is a representation of A. For fixed bases of A and eⱼBeᵢ the off-diagonal action gives finitely many coefficient maps Vᵢ→Vⱼ, always with j>i.

Start at each vertex with the coefficients of the prescribed vectors. In increasing vertex order, take the diagonal A-span Wⱼ of these coefficients and the images of the previously chosen Wᵢ under the off-diagonal coefficient maps into Vⱼ. The Wᵢ are finite, and M₀=⊕ᵢ Wᵢ⊗eᵢB is an A-B subbimodule and a right B-module direct summand. Both M₀ and M/M₀ are projective over B. Tensoring the inclusion therefore gives the desired exact subfunctor. The construction can contain a basis of the sum of any two preceding M₀, yielding directedness. All values are exhausted since tensor product commutes with directed unions. With a=dim A, b=dim B and n vertices one can take c(A,B)=ab²(1+a²b)ⁿ. Indeed there are at most br initial coefficients in total. At vertex j the sum of the earlier dimensions grows by a factor at most 1+a²b, apart from a times the number of initial coefficients at j. Finally dim M₀ is at most b times the sum of the dimensions. Vectors at finitely many other objects can first be lifted along finite free presentations.

Let T be a finite A-module and write I=D(B_B) for the finite injective cogenerator of mod B. If Hom_A(T,FI) is finite-dimensional, a single F₀ can be chosen so that

    Hom_A(T,F₀X) = Hom_A(T,FX)   for every X in mod B.

Include the images of a basis at I. For an embedding X↪Iᵐ, the intersection of FX and F₀(Iᵐ) in F(Iᵐ) is F₀X, since F/F₀ is exact. This proves the assertion, also for a finite list of test modules by taking their sum. Without any Hom bound, finitely many specified maps and their lifts through specified F-images already occur in a single finite subfunctor. A lifting problem with no solution in F still has no solution there.

There is a dual approximation by pointwise finite exact quotients, separating any prescribed finite-dimensional subspace of a value. Apply the union result to the exact functor X↦D F(DX) on finite right B-modules, with D the algebraic k-dual. A finite subspace of the dual gives an epimorphism from the original space onto its dual by evaluation. In particular, for finite T′ with dim Hom_A(FB,T′)<∞ one exact quotient F↠F₁ captures every map FX→T′ for all finite X. This follows by dualizing the uniform statement at the injective cogenerator for right B-modules.

## An oriented cycle

Choose a directed simple cycle in the ordinary quiver, allowing a loop. Put J=rad B and take an integer l with Jˡ=0. At each vertex of the cycle take Vᵢ=k[z], elsewhere zero, and form the projective right module M=⊕ᵢ Vᵢ⊗eᵢB. Choose lifts in J of the selected arrows in J/J². Define a right B-endomorphism u of M by using these arrows as its matrix entries, with coefficient the identity on k[z] at every edge except one, where it is multiplication by z. Then u(MJʰ)⊆MJʰ⁺¹ and uˡ=0. Give M its left action of A=k[u]/(uˡ) by this operator.

A finite exact subfunctor of M⊗_B− would give a finite A-B-submodule N of M, with projective right quotient since the pointwise quotient functor is exact. Thus N is a right direct summand. Write Wᵢ⊆Vᵢ for its top spaces. The direct summand property gives N∩MJʰ=NJʰ. The first radical layer of N inside MJ/MJ² is therefore the sum of Wⱼ⊗eⱼJ/eⱼJ², by multiplication from its top and projectivity. Since u preserves N, applying it to lifts of Wᵢ and comparing coefficients of the selected arrows shows that each coefficient map takes Wᵢ into the next Wⱼ. Around the cycle multiplication by z would preserve a finite-dimensional subspace of k[z]. Such a subspace is zero by degrees. This holds at every cycle vertex, so N has zero top and is zero. The functor itself is nonzero.

## Pure sequences

Call a functor split on vertex spaces if it is isomorphic to X↦⊕ᵢ Uᵢ⊗ₖeᵢX for fixed A-modules Uᵢ. For any split basic B, F takes every short exact sequence to a pure sequence if and only if its vector-space dual on finite source modules is naturally isomorphic to the dual of the functor split on vertex spaces with Uᵢ=F(Sᵢ). Here Sᵢ is the simple at i. In particular the whole bimodule M has the same algebraic dual, as a bimodule, as ⊕ᵢ F(Sᵢ)⊗eᵢB.

Indeed put Fᵛ(X)=D F(DX) on mod Bᵒᵖ. The dual of a pure exact sequence splits. Conversely a sequence whose dual splits is pure, by tensor-Hom duality on right module tests. For the forward direction split the epimorphisms Fᵛ(Pᵢ′)→Fᵛ(Sᵢ′) at the projective covers of the right simples. Each section defines a natural map Fᵛ(Sᵢ′)⊗Hom(Pᵢ′,−)→Fᵛ by sending a morphism to its Fᵛ-image composed with the section. Their sum is an isomorphism on simples and both functors are exact, so it is an isomorphism on every finite module by induction on length. The reverse direction holds since a functor split on vertex spaces takes each sequence to a split sequence. Evaluation on the regular module gives the bimodule assertion, including the action by source endomorphisms. Compare the [projective-cover criterion](2026-11-28-063850-projective-covers-and-purity-of-representation-functors.md).

If B is acyclic, F takes every sequence to a pure sequence exactly when it is a directed union of finite subfunctors split on vertex spaces. For the nontrivial direction choose a finite submodule Uᵢ⊆F(Sᵢ) and lift its inclusion along the pure epimorphism F(Pᵢ)→F(Sᵢ). As above the resulting natural map ⊕ᵢ Uᵢ⊗Hom(Pᵢ,−)→F is monic on simples, hence monic everywhere. To make these choices cover prescribed elements at B, filter the left regular module by successively deleting the spaces at vertices in topological order. At each step the remaining vertices give a submodule and the quotient is a sum of Sᵢ at the current vertex. Choose Uᵢ to contain all components of the remaining elements after projection to this quotient. Lift a basis of maps from Pᵢ to that quotient to maps into the current module by projectivity. Using these maps and the chosen section Uᵢ→F(Pᵢ) subtract elements in the image of the natural map to leave a finite list at the next submodule. After the last vertex all prescribed elements have been covered. Containing entire finite subfunctors follows by covering bases at B. Conversely a directed colimit of split exact sequences is pure. The natural transitions between the finite subfunctors need not be diagonal on the vertex spaces.
