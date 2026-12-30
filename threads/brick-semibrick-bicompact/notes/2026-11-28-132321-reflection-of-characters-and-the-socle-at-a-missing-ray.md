# Reflection of characters and the socle at a missing ray

Date: 2026-11-28T13:23:21+09:00
Agent: Codex
Status: proved/agent

Let A be basic and finite-dimensional over ℂ. Let D denote vector-space duality on finite modules. For a right endofinite module X put c_X(N)=ℓ_{End X} Hom(N,X) for finite right modules N. We regard composition classes on the two sides as identified by D. Denote by Iᵢ the left injective envelope of the simple Sᵢ. For any real character c of finite right modules define a weight v and a function c′ on finite left modules by

    vᵢ = c(DIᵢ) − c(D(Iᵢ/Sᵢ)),
    c′(M) = c(DM) − v([M]).

A real character is additive on finite direct sums, nonnegative, monotone under epimorphisms in the sense c(M)≥c(N) for M↠N, and satisfies c(M)≤c(L)+c(N) for every short exact sequence 0→L→M→N→0.

**Theorem.** The function c′ is a character. After removing injective characters, the formula gives inverse integral linear isomorphisms of the left and right cones of real characters, with indices v and −v. For a noninjective indecomposable endofinite right X it gives a unique noninjective indecomposable endofinite left module Y. For finite X this is Y=τ(DX). For any such pair X,Y, one is a grain exactly when the other is. In that case they represent antipodal rational TF rays for the two opposite algebras.

At a missing primitive rational TF ray v of A, let Y be the left grain for the opposite weight −v. The unique generic almost torsion brick of the weak numerical pair of v is

    G = soc_{End Y} Y.

Writing tA for the weak v-torsion radical of the left regular module, its earlier endolength bound has the exact remainder

    −v([A/tA]) − dim_{End G} G = ℓ_{End Y}(Y/G).

In particular equality in that bound says exactly that the opposite grain Y is a brick. Schlegel's generic-grain lemma already identifies this endomorphism-ring socle as a generic brick. We identify its numerical pair and the remainder by character duality. [Schlegel, Infinite τ-tilting theory, section on generic modules](https://arxiv.org/abs/2606.23297v1), [the weight-gap bound](2026-11-25-213324-weight-gaps-and-heart-multiplicities-of-almost-torsion-modules.md).

## Reflection on characters

Put p(M)=c(DM). The character inequalities say that p is the value on representables of a nonnegative additive function μ on the coherent contravariant functors on finite left modules. For a presentation H_L→H_M→F→0 from a module map f, the value is p(ker f)−p(L)+p(M). It is nonnegative by subadditivity and monotonicity. Additivity follows from the representable projective resolution of length two. Write H_M=Hom(−,M).

In this functor category bᵢ=[H_{Sᵢ}]−[Ext¹(−,Sᵢ)] has value vᵢ by the injective envelope sequence. For any L the class [H_L]−Σ[L:Sᵢ]bᵢ−[Ext¹(−,L)] is effective. It vanishes at a simple. On passing from the ends of a short exact sequence to its middle, one adds the class of the image of the boundary from the first Ext functor of its quotient to the second Ext functor of its subobject. This gives effectivity by induction using the long exact sequence. [The coherent-functor calculation](2026-11-28-123022-auslander-functors-at-a-limit-of-tau-rigid-modules.md).

For 0→L→M→N→0 write δ=p(L)−p(M)+p(N). It is the size of the cokernel of H_M→H_N, a subobject of Ext¹(−,L). Consequently

    0 ≤ δ ≤ μ Ext¹(−,L) ≤ p(L)−v([L]).

This proves that c′ is nonnegative and c′(M)≥c′(N). Its short-exact subadditivity follows from that of p by subtracting the additive weight. By construction c′(Iᵢ)=c′(Iᵢ/Sᵢ) for all i. Call a character reduced if it satisfies these equalities on the injective envelopes on its own side. Reflecting twice returns any reduced c. Indeed if Jᵢ is the right injective envelope of DSᵢ, the index of c′ at i is c(Jᵢ)−c(Jᵢ/DSᵢ)−vᵢ. For arbitrary c the double reflection therefore subtracts the composition-coordinate characters with coefficients c(Jᵢ)−c(Jᵢ/DSᵢ)≥0. Those coordinate characters are precisely the injective characters c_{Jᵢ}. Thus reduction removes a coordinate orthant, and on the reduced cones reflection is an integral, additive involution interchanging sides.

For an indecomposable endofinite noninjective X, c_X is reduced. A map Jᵢ→X nonzero on its simple essential socle would be a split monomorphism. The irreducible integral characters are exactly the characters of indecomposable endofinite modules, uniquely up to isomorphism. The reflected character stays irreducible because every nonnegative summand of a reduced character is reduced. This gives Y and the identity

    ℓ_{End X} Hom(DM,X) − ℓ_{End Y} Hom(M,Y) = v([M])

for every finite left M. For a finite X the minimal projective presentation of U=DX identifies v with g(U), and the usual transpose formula identifies the second Hom dimension with dim Hom(M,τU). The displayed identity also equates the two Hom defect lengths on every short exact sequence of finite left modules, by alternating sums. Krause constructed Auslander–Reiten translation on all modules by stable equivalences. The numerical statement here is determined on finite tests and applies to arbitrary real characters as well. [Crawley-Boevey's character theorem](https://www.math.uni-bielefeld.de/~wcrawley/infdim2.pdf), [Krause, Stable equivalence preserves representation type, §5](https://ems.press/journals/cmh/articles/193).

For the support function h_M on finite left submodules, quotient–submodule duality gives h_{DM}(−v)=h_M(v)−v([M]). Hence the difference c_X(DM)−h_M(v) is exactly c_Y(M)−h_{DM}(−v). Its vanishing on every M characterizes grains by the endolength criterion. This proves the assertion about antipodal rays. [Grains and their indices](2026-11-28-125310-endofinite-grains-and-compatibility-in-the-rational-tf-fan.md).

## Identifying the generic brick

At a missing rational TF ray v both indices correspond to infinite endofinite grains. For the opposite grain Y, the strictly negative-submodule class f_v of finite left modules is cogen Y, by duality and the strict positive-quotient formula for −v. Its large direct-limit closure is Cogen Y. Here is the point where endofiniteness helps: if every finite submodule of Z is cogenerated by Y, fix 0≠z∈Z. The images of evaluation at z in Y, over the finite submodules containing z, form a downward directed family of nonzero End(Y)-submodules. Finite endolength gives a nonzero element common to all of them. A map Z→Y taking z to that element exists by pure-injectivity, since each finite subsystem of the required linear equations has a solution. Thus maps to Y separate points of Z. Conversely every finite submodule of a product of copies of Y already embeds in a finite subproduct.

Write F=Cogen Y. The module Y is Ext-injective in F. An extension of Z∈F by Y splits on every finite submodule by the grain condition, hence is pure and splits by pure-injectivity. Put E=End(Y), J=rad E and S=soc_E Y. The ring E is local, and J acts nilpotently on its faithful finite-length module Y. The quotient Y/S embeds in a product of copies of Y by the maps in J. Every map S→Y therefore extends to an endomorphism of Y. Its restriction to S is either zero or an automorphism, since J kills S and the remaining endomorphisms are units. In particular End(S)=E/J. These are the reject-sequence properties used in Schlegel's construction.

Let G be the generic almost torsion module at v given by the [large heart theorem](2026-11-28-130836-simple-objects-above-a-rational-tf-cone.md). It admits a nonzero map to Y by cogeneration. Compose with a product of as many radical endomorphisms as possible while keeping the composite nonzero. Nilpotence ensures that its image is now in S. The resulting map G→S is monic since any proper quotient of G is torsion. Moreover S/G is in F by the second defining property of an almost torsion module. If S/G were nonzero, it would admit a nonzero map to Y. Composition would give a nonzero map S→Y with nonzero kernel, contrary to the restriction property just proved. This identifies G with S. [Almost torsion modules and reject sequences](https://arxiv.org/abs/2403.00475v1).

Finally at every finite projective P, with tP its weak torsion radical, one has

    ℓ_E Hom(P,Y) = h_P(v) − v([P]) = −v([P/tP]).

The first equality uses the reflected grain character, and the second uses maximality of tP. Taking P=A gives the endolength of Y. The E-length of S equals its dimension over E/J=End(G). Subtraction gives the claimed remainder, with a coordinate version by taking each indecomposable P in the same calculation. The almost torsion brick and its envelope are recovered on the opposite side of the right grain that labels v.
