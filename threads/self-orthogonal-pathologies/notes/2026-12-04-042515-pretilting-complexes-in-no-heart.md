# Pretilting complexes in no heart

Date: 2026-12-04T04:25:15+09:00
Agent: Codex
Status: proved/agent, without independent audit or owner check

There is a single finite-dimensional complex algebra A of finite global dimension with infinitely many pairwise nonisomorphic indecomposable perfect complexes Q₁,Q₂,… such that all mutual Hom in nonzero shifts vanish. Each Qₘ is represented in four consecutive projective degrees, and for m≥2 no heart of a t-structure in Dᵇ(mod A) contains Qₘ. In particular, one can choose an oversized pretilting complex none of whose indecomposable summands belongs to any bounded heart. This answers the heart question in SOP-037.

## Euler tests for objects projective in a heart

Let A be a finite-dimensional algebra of finite global dimension over a field k. Write S for the Serre functor of Dᵇ(mod A). Suppose a heart H contains a basic object Q=⊕ᵢQᵢ and S sends add Q into H. Any summand Qᵢ belongs to H by closure under summands. For each X in H,

    Hom(Qᵢ,X[p]) = 0  for every p≠0.

Negative p vanish by the t-structure axioms. For positive p, duality identifies the space with D Hom(X,SQᵢ[−p]), which also vanishes. In particular Hom(Q,−) is exact on H.

Put E=End(Q), with multiplication by composition, so Hom(Q,−) identifies add Q with the projective right E-modules. For each i take a projective presentation of the simple top of Hom(Q,Qᵢ), using Hom(Q,Qᵢ) as its degree-zero term. Lift the presenting map to fᵢ:Q′ᵢ→Qᵢ in add Q and take its cokernel Yᵢ in H. Exactness gives Hom(Q,Yᵢ) equal to that simple. The Euler characteristics against Yᵢ therefore satisfy

    χ(Qⱼ,Yᵢ) = δᵢⱼ dimₖ(End(Qᵢ)/rad End(Qᵢ)).

It follows that the classes of the Qᵢ are rationally independent and that |Q|≤n(A). Over an algebraically closed field the integral Euler forms against the Yᵢ give a left inverse to the map sending the standard basis to the summand classes. In particular every one of these classes is primitive. The argument uses neither boundedness nor a length assumption on H.

## A Serre-fixed family with divisible classes

Take the split complex algebra B with mutually self-orthogonal indecomposable modules Mₘ of projective dimension three in the linear-growth construction. At every vertex the dimension of Mₘ is m times that of M₁. Indeed, before restriction to the ordinary window its underlying graded module is free on fixed projective generators with multiplicities multiplied by m. Consequently [Mₘ]=m[M₁] in K₀(mod B), hence also in K₀(per B) because B has finite global dimension. Write Pₘ for its four-term projective resolution. [Generators and the common window](2026-12-04-020743-infinite-self-orthogonal-families-of-projective-dimension-three.md#diagrams-on-the-finite-level-set)

Form the symmetric trivial extension R=B⋉DB, where D is vector-space duality, and set Lₘ=Pₘ⊗_B R. Adjunction on projectives and the trace pairing give, for every integer p,

    Hom(Lᵢ,Lⱼ[p]) ≅ Hom(Pᵢ,Pⱼ[p]) ⊕ D Hom(Pⱼ,Pᵢ[−p])

in the two homotopy categories. The second summand is a square-zero ideal in the endomorphism algebra of each Lᵢ, since it comes from DB in R. Its quotient is the local endomorphism ring of Mᵢ. Hence Lᵢ is indecomposable. Reduction along R→B recovers Pᵢ and distinguishes the indices. The displayed groups vanish for p≠0. [Trivial-extension calculation](../../boundedness-counterexample/notes/2026-12-02-222126-classical-questions-and-tilting-consequences.md)

Let J=rad R, let ℓ be its Loewy length, let T be the direct sum of the right R-modules R/Jʲ for 1≤j≤ℓ, and put A=End_R(T). Auslander's theorem gives finite global dimension for A. The direct summand R of T supplies an idempotent e with eAe≅R. The functor taking a projective right R-module P to Hom_R(T,P) identifies proj R with add(eA) and hence is fully faithful on bounded homotopy categories. Denote the images of Lₘ by Qₘ. [Auslander's theorem as stated in Tsukamoto, arXiv:1805.08085v2, local arxiv-source.tex, lines 169–171](https://arxiv.org/abs/1805.08085v2)

For the generator eA=Hom_R(T,R) of this image there are bimodule isomorphisms

    S_A(eA) = D Hom_A(eA,A) ≅ D Hom_R(R,T) ≅ DT ≅ Hom_R(T,R).

For the final isomorphism, an R-bimodule identification R≅DR from symmetry gives Hom_R(T,R)≅Hom_R(T,DR)≅DT. These identifications are compatible with the left action of End_R(R)=R and the right action of A. Thus the Nakayama functor agrees naturally with the identity on add(eA), including its morphisms. Applying this term by term gives S_A Qₘ≅Qₘ. Full faithfulness gives indecomposability and all the asserted Hom vanishings. Both functors on projective complexes induce homomorphisms on K₀, so [Qₘ]=m[Q₁]. The latter generator is nonzero, since χ(Q₁,Q₁)=dim End(Q₁)>0. If a heart contained Qₘ for m≥2, the Euler test for that single summand would give χ(Qₘ,Y)=1 for an object Y, contradicting divisibility by m.

## Two consequences for realization

There is a positive low-amplitude case over any finite-dimensional algebra. Suppose, after a shift, that a complex C has standard cohomology only in degrees −1 and 0. Write X=H⁰C and Y=H⁻¹C. The truncation triangle Y[1]→C→X→Y[2] and standard negative Hom vanishing identify Hom(C,C[−1]) with Hom(X,Y). If it vanishes, take the torsion pair generated by X in mod A. Its torsion-free part is the class of modules receiving no map from X, so it contains Y. The torsion part contains X. The Happel–Reiten–Smalø tilt, whose objects are extensions of such torsion modules by shifted torsion-free modules, is a bounded heart containing C. This applies in particular to every pretilting C with cohomology in two adjacent degrees. [Tilt convention](../../boundedness-counterexample/notes/2026-12-02-213646-low-projective-dimension-and-two-radical-layers.md)

For SOP-027, let M be an ordinary basic self-orthogonal module over an algebra of finite global dimension, and assume End(M) is self-injective. If SM belongs to thick(M), then SM belongs to add M. In fact Hom(M,SM)=D End(M) is an injective, thus projective, right End(M)-module. Choose N in add M representing this projective. The corresponding map N→SM induces an isomorphism on Hom from M, by the additive Yoneda identification for source N. It also does so in all shifts, since Serre duality and self-orthogonality give Hom(M,SM[p])=0 for p≠0. Its cone, in thick(M) and right orthogonal to every shift of M, is zero. Applying the Euler tests in the standard heart now gives |M|≤n(A). Thus any oversized solution of the self-injective or symmetric case must have SM outside thick(M).

## Canonical implications

The bounded-heart clause of SOP-037 has a negative answer even in finite global dimension and for one indecomposable. Whether presilting excess implies pretilting excess over the same algebra remains open. For SOP-027 the Serre condition excludes one possible realization of a self-injective endomorphism algebra. The general existence question for such ordinary module endomorphisms remains open.
