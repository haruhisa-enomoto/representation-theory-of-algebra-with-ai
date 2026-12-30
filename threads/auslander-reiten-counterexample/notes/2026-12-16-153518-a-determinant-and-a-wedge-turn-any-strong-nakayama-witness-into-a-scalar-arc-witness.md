# A determinant and a wedge turn any Strong Nakayama witness into a scalar ARC witness

Date: 2026-12-16T15:35:18+09:00
Agent: OpenAI Codex
Status: proved/agent. No independent audit or owner check.

Let k be a field, A any finite-dimensional k-algebra and N any nonzero finite right module. Write grade for the first i≥0 with Extⁱ(N,A)≠0, with ∞ allowed. The following construction does not require a computation of any Ext group.

**Theorem.** One can form a finite-dimensional k-algebra Δ and a one-dimensional injective simple S, with

    RHom_Δ(S,S) ≃ k,                  grade_Δ S ≥ grade_A N + 1.            (1)

In particular **every Strong Nakayama witness** (nonzero N of infinite grade) supplies, over the same field, a one-dimensional Type II Auslander–Reiten witness. The construction uses only the input algebra and module. It works in all characteristics, for nonsplit algebras and with no restrictions on End(N) or on positive self-extensions.

In the [implication map](../../homological-implications/MAP.md) this gives a witness transfer in the direction from failure of SNC to failure of GNC and ARC. Its new content relative to the map is the construction for **arbitrary modules**. For the universal assertions over each fixed field one gets ARC ⇒ SNC. Combined with SNC ⇒ GNC and the [Auslander–Reiten equivalence](../../homological-implications/CLAIMS.md#4-universal-gnc--arc-equivalence), this identifies their universal strengths constructively. This makes no converse assertion at a fixed algebra. A fixed-field universal statement can already be false. The construction transports a specified failure, independently of any known failure of the target statement.

The two operations are as follows.

* Use the determinant of the underlying space of N as one vertex of a module, while preserving the initial vanishing of its regular Ext. The ambient algebra changes to a divided power algebra of matrices. This is the point at which taking sign invariants by averaging would be inadequate in positive characteristic.
* Apply the [wedge of two copies of the full derived endomorphism algebra](2026-12-16-153307-the-two-axes-are-a-wedge-of-arbitrary-derived-endomorphism-algebras.md). It requires only an idempotent evaluating the module at a line. It cancels all self-extensions and preserves the initial grade range. The final source raises that range by one.

## 1. The algebra of matrices and its modules

Fix d≥1. For a vector space V write Γᵈ V=(V^{⊗d})^{𝔖_d}. Form the k-linear category with the finite projective right A-modules as objects and maps

    Hom_d(P,Q)=Γᵈ Hom_A(P,Q).

Composition is componentwise in the tensor powers, extended bilinearly. The identity is the d-fold tensor of the identity. Use contravariant k-linear functors and evaluate at H=A^d. The resulting modules are right modules over

    R=Γᵈ End_A(H)=Γᵈ Mat_d(A).

Write B_T(P)=Γᵈ Hom_A(P,T) for any finite T, with action by precomposition in the tensor powers. For T projective this is representable in the given category. In particular B_H(H)=R.

Every representable is a summand of a finite sum of copies of B_H. Indeed it suffices by retraction to take the representing module free, of rank r. Decompose Γᵈ of the sum of r copies of Hom_A(P,A) by the number of positions using each summand. A component with counts i₁,…,i_r is the tensor of their divided powers. Projection to one ordered block is inverted by summing over distinct placements. This needs no denominators. It is natural for precomposition by invariant tensors since these preserve the pattern of output summands and commute with shuffles. Only d of the indices can be used, so each such component occurs already in B_H. It follows in particular that for finite projectives T,Q

    B_T(H) is projective,       Hom_R(B_T(H), B_Q(H)) = Γᵈ Hom_A(T,Q).     (2)

For the second identity one can apply ordinary Yoneda at H and pass to retracts. The arguments will use (2) only with Q=H.

## 2. Preservation of grade by divided powers

For any T of grade ≥g we have

    grade_R B_T(H) ≥ g.                                                    (3)

Take an augmented simplicial projective resolution P_•→T, for instance the usual bar resolution with P_n=T⊗A^{⊗n}⊗A. Its augmented complex is split over k, and all terms are finite projectives over A. Apply B_{(−)}(H) levelwise. Ordinary maps of A-modules act by their d-fold tensors. The simplicial identities thus still hold. The result is a projective resolution of B_T(H) on passing to alternating face chains. In fact Hom_A(H,P_•)→Hom_A(H,T) is a simplicial homotopy equivalence of vector spaces. This follows directly by the extra degeneracy of the bar over k, since H is free. Applying Γᵈ preserves simplicial homotopies. Although it need not preserve sums of maps, the homotopy identities use only composites and equalities of maps. Exactness may be tested on vector spaces.

Applying Hom_R(−,R) gives by (2) the alternating cochains of

    Γᵈ Hom_A(P_•,H).                                                       (4)

The cosimplicial vector space inside Γᵈ has normalized cohomology Ext*_A(T,H), vanishing in degrees <g. Therefore it is cosimplicially homotopy equivalent to one **zero in cosimplicial degrees <g**. To recall the argument, split its normalized cochain complex into a contractible part and its graded cohomology and denormalize. For g=∞ use the zero complex. The denormalization in degree n uses only degrees ≤n. A homotopy on normalized chains gives a simplicial homotopy, and dually for cosimplicial vector spaces. Indeed after degreewise duality, represent the chain homotopy by a map on the tensor with normalized chains of the interval. Precompose with Alexander–Whitney from the normalization of the simplicial cylinder. This has the prescribed restrictions at both ends and corresponds to a simplicial map by [Dold–Kan](https://stacks.math.columbia.edu/tag/019G). Dualize its homotopy identities. All spaces here are finite in each degree.

As in the simplicial case, Γᵈ preserves cosimplicial homotopies, and Γᵈ(0)=0. This proves the required vanishing for (4), hence (3). In particular the proof uses no exactness of taking invariants under a finite group.

## 3. The determinant

For every T the functor

    P ↦ Λᵈ Hom_A(P,T)

has an exact resolution of length d−1 with terms direct summands of B_{T^j} for 1≤j≤d, allowing finite sums. Here are the details including compatibility with the algebra in §1.

With V=Hom_A(P,T) take the complex

    0 → Γᵈ V → ⊕_{i₁+i₂=d} Γ^{i₁}V⊗Γ^{i₂}V → ⋯
      → V^{⊗d} → Λᵈ V → 0,                                                (5)

where all parts are positive and the arrows before the last one split one part in all possible ways with alternating signs. Each term before the exterior power is the space of invariants under the corresponding consecutive block subgroups, summed over the compositions. Every splitting is the inclusion for a smaller subgroup. Thus the maps commute with precomposition by **arbitrary invariant tensors**, which commute with all the permutations. The component for j blocks is a summand of B_{T^j} by the same count decomposition as in §1. The last cokernel is the indicated exterior power. The last relations kill tensors with an adjacent square and their polarizations, also in characteristic two.

This is the divided-power resolution of the exterior power, as in [Krause, Koszul, Ringel, and Serre duality for strict polynomial functors](https://arxiv.org/abs/1203.0311v4), local `references/items/arxiv/1203.0311v4/source/CM3620.tex`, lemma `le:resol` lines 1156–1188. Directly, take the internal weight d component of the dual reduced bar complex for the symmetric algebra on V^∨. Its terms and arrows are exactly (5) before the cokernel. The ordinary Koszul resolution computes cohomology concentrated at cochain degree d in this weight, with value Λᵈ V.

Apply (3) to T^j and use summands and the resolution (5) at H. A finite resolution by modules of grade ≥g implies the same grade bound on its cokernel. This follows by successive long exact sequences starting at the left. Hence

    M=Λᵈ Hom_A(H,N)                  satisfies grade_R M ≥ grade_A N.     (6)

Now choose d=dimₖ N. With p the projection of H onto its first free summand, e=p^{⊗d} is an idempotent of R. Its image on M is Λᵈ N, a line. More generally one can start with any idempotent p₀ in A such that d=dimₖ Np₀>0 and project the first summand further to p₀A. Then Me=Λᵈ(Np₀). Thus d can be the smallest nonzero dimension at a vertex. The choice d=1 simply uses the original algebra and module.

Applying the [wedge transfer](2026-12-16-153307-the-two-axes-are-a-wedge-of-arbitrary-derived-endomorphism-algebras.md#1-the-transfer) to (R,M,e) proves (1), including all finite ranges and infinite grade. For example if dim A=a, dim N=n and d=n, the input sizes for that formula are

    dim R=binom(ad²+d−1,d),       dim M=binom(nd,d),
    dim Re=binom(ad+d−1,d).

The last equality follows by applying Γᵈ to the split projection onto the first column. The construction need not be economical when d is large. It is a reduction of hypotheses.

## 4. Scalar extension and scope

There is a relative version. Let k be any commutative nonzero ring, A and N finite projective over k, and Np₀ of constant positive rank d. Use the same formulas, including exterior and divided powers on finite projectives. Then the input and output of the entire construction commute with arbitrary base change. The output Δ is finite projective over k with augmentation line S and RHom_Δ(S,S)≃k. On each field fibre (1) holds with the grade on that fibre.

Indeed the count decomposition over finite projectives can be checked locally on free modules or directly by ordering the tensor positions. The exterior resolution works by localization, and the divided powers commute with scalar extension by the orbit-sum basis for free modules and retractions. All summands in (2) are unchanged under base change. The last wedge construction uses only finite projective duals, evaluation at split idempotents and tensor products. In particular the choice of a basis of the determinant is unnecessary.

If the premise grade_A N≥g holds at every residue field of a maximal ideal, the conclusion on regular Ext in degrees <g+1 holds over k and after every base change. Indeed the relative bar cochains Hom_Δ(P_•,Δ) are bounded below with finite projective k-terms and give these complexes over all residue fields. Starting at their bottom, fibrewise injectivity of the differential gives a split injection with finite projective cokernel by the local minor criterion. Repeat on the cokernel through the indicated range. This also explains the required split acyclicity in the infinite case. Over ℤ one gets finite free output. Nonperfectness in the infinite case follows by perfect biduality as in the wedge proof.

The assertion is not being extended to all input modules over arbitrary Artin bases. In that setting exact complexes used before applying divided powers need not split on the base. The fixed-field assertion includes every finite field.
