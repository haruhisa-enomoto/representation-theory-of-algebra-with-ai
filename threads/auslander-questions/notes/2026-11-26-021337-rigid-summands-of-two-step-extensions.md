# Rigid summands of two-step extensions

Date: 2026-11-26T02:13:37+09:00
Agent: Codex /root
Status: proved/agent

Let A be a finite-dimensional algebra over any field. Use finite right modules. Let R be a full additive summand-closed subcategory with Ext¹_A(R,R)=0. Given finite modules U and V, take a left R-approximation U→P and a right R-approximation Q→V. Write add P for the summands of finite sums of P.

**Theorem.** If X∈R is a direct summand of the middle term of a short exact sequence

    0 → U' → M → V' → 0,       U'∈add U,  V'∈add V,

then X∈add(P⊕Q). These two approximations suffice for every such sequence, with arbitrary and independent multiplicities at its ends.

Choose a split inclusion i:X→M and a retraction r:M→X. Write u:U'→M and p:M→V' for the maps of the sequence. By the approximations there are factorizations

    ru = b a,      U' ─a→ P' ─b→ X,       P'∈add P,
    pi = d c,       X ─c→ Q' ─d→ V',      Q'∈add Q.

Form B=M×_{V'}Q'. It is an extension of Q' by U'. The pushout along a splits because Ext¹(Q',P')=0, so there is a map s:B→P' restricting to a on U'. Let π:B→M be the projection. The map rπ−bs vanishes on U' and hence factors through B→Q'. Composing with (i,c):X→B expresses 1_X as a sum of a map through P' and a map through Q'. This gives the asserted summand. In this proof Ext¹(Q,P)=0 would already suffice.

In particular, if R is functorially finite and every object of R is a summand of such a middle term for one fixed U,V, then R=add(P⊕Q). Every algebra whose module category has extension dimension at most one therefore satisfies AUS-036, by applying the theorem to each of the two functorially finite rigid relative families. The hypothesis can also hold on R alone. The definition of extension dimension is in Zheng–Ma–Huang, [*The Extension Dimension of Abelian Categories*](https://arxiv.org/abs/1902.09176v1), source arxiv-source.tex, lines 303–337.

## One cone in the bounded derived category

For T in D=Dᵇ(mod A), write ⟨T⟩₂ for the direct summands of middle terms of triangles U'→M→V'→U'[1] with U',V' in the additive closure of all shifts of T. This is Rouquier's convention for one cone. For every fixed T, the stalk modules in R∩⟨T⟩₂ belong to add E for a single finite E∈R if R is functorially finite. No global-dimension hypothesis is needed.

First fix two complexes U,V, allowing only finite sums and their summands at the two ends. They have a left and a right R-approximation, respectively, in D. Indeed, take a bounded-above projective representative P• of U with finite terms. Every chain map P•→X to a stalk factors through the quotient map P•→coker(P⁻¹→P⁰) in degree zero. This gives factorization in D and the cokernel has a left R-approximation in modules. Dually a bounded-below injective representative J• of V gives a factorization of every map X→V through the finite module ker(J⁰→J¹) and a right R-approximation of this kernel.

The two-approximation argument works for triangles. Keep the notation ru=ba, pi=dc above and complete b:P'→X to a triangle P'→X→C→P'[1]. Write δ:X→C. From δru=0 one gets δr=hp for some h:V'→C. Thus δ=hdc. Since Hom_D(Q',P'[1])=0, hd lifts along δ to a map e:Q'→X. Then δ(1_X−ec)=0, so 1_X−ec factors through b. Again X∈add(P⊕Q), for the two approximation objects.

It remains to bound the shifts of T that matter for stalk summands. Assume T≠0 and bound its cohomology degrees by [a,b], with w=b−a. Enlarge the ends by split triangles if necessary so they are sums of shifts of T. Use the interval [a−j,b−j] for the summand T[j].

1. Remove from U' the summands with upper bound <0. For their sum U₋, quotienting the triangle by U₋ gives a triangle with ends U'/U₋ and V', and a triangle U₋→M→M₁→U₋[1]. Here U'/U₋ denotes the direct complement. A retraction M→X factors through M₁ because Hom_D(U₋,X)=0. Thus X is a summand of M₁. Dually remove from V' the summands with lower bound >0. The split inclusion of X lifts to the new middle since Hom_D(X,V₊)=0. Both triangle constructions follow by taking the cone of the corresponding inclusion or projection, or by the octahedral axiom.
2. The surviving U' has lower bound ≥−w, and the surviving V' has upper bound ≤w. For every remaining summand H of U' with lower bound ≥w+2, one has Hom_D(V',H[1])=0. For every summand L of V' with upper bound ≤−w−2, one has Hom_D(L,U'[1])=0. The connecting map V'→U'[1] therefore splits these terms off the triangle. Their contributions to a retraction onto X are zero since Hom_D(X,H)=0 and Hom_D(L,X)=0.

The shifts left at either end have indices in [a−w−1,b+w+1]. Apply the fixed-end argument to the sum of these finitely many shifts. In particular if D has Rouquier dimension at most one then every functorially finite rigid R has finite type. More generally it suffices that its stalk modules lie in ⟨T⟩₂ for one T. Rouquier's definition is in [*Dimensions of triangulated categories*](https://arxiv.org/abs/math/0310134v3), source arxiv-source.tex, near lines 852–867.

## The obstruction at the third layer

Suppose R is functorially finite. Apart from finitely many indecomposables X∈R one has a right almost split epimorphism p_X:E_X→X and a left almost split monomorphism a_X:X→F_X inside R. Indeed, composing ambient almost split maps with approximations gives internal almost split maps (use the radical inclusion or the quotient by the socle at ordinary projectives or injectives). A left R-approximation of A gives an ordinary generator of R, so every indecomposable outside its summands receives a nonsplit epimorphism in R. A right approximation of DA supplies the dual argument. Put K_X=ker p_X and L_X=coker a_X.

The two short exact sequences splice to a **nonzero** class

    c_X ∈ Ext²_A(L_X,K_X).

Indeed Ext¹_A(−,K_X)|R is Hom_R(−,X)/rad_R(−,X), by the long exact sequence for p_X and rigidity. The class of p_X at X is the residue of 1_X. Restriction from F_X along a_X is zero on this functor because a_X is radical. The connecting map into Ext²_A(L_X,K_X) therefore takes the residue of 1_X to a nonzero class. This works over arbitrary residue division algebras.

These classes also explain the difference between two and three fixed layers. Let X be a summand of a module M with filtration whose successive factors, bottom to top, are U', V', W', from add U, add V, add W. For X outside the summands of a left R-approximation of U and a right R-approximation of W, every map U'→X lifts through p_X and every map X→W' factors through a_X. In D write δ:X→K_X[1] and ε:L_X[−1]→X for the two extension maps. Then c_X, written as δε:L_X[−1]→K_X[1], factors through V'.

To see this, write M₁=U' and M₂/M₁=V'. For the retraction r:M→X, δr kills M₁ and factors through M/M₁. For the inclusion i:X→M, the composite of iε with M→W' is zero and iε factors through M₂. In δriε these two factorizations meet in the natural map M₂→M/M₁, which factors through V'. For two layers the corresponding map is zero. For three layers it gives a product through Ext¹_A(L_X,V') and Ext¹_A(V',K_X); pairwise rigidity of R only concerns degree one between its own members.

In the [three-layer reduction](2026-09-12-083529-three-layer-reduction-with-all-but-one-projective-and-injective.md) the radical filtration has the three ordinary simples as fixed layer types on the embedded modules. Both the extension dimension of the module category and the Rouquier dimension of D are at most two for this algebra. For D, filter a bounded complex termwise by the radical powers; each quotient is a bounded complex of semisimple modules and splits into shifts of simples. Either dimension would thus have to be **exactly two** in a reduced counterexample. Moreover for fixed T all but finitely many members of any infinite R must avoid ⟨T⟩₂. Excluding the possible nonzero products through the middle simple, or realizing them in an actual infinite rigid approximation category, remains open.

The proofs are constructing-agent results. No numerical calculation or data file is used.
