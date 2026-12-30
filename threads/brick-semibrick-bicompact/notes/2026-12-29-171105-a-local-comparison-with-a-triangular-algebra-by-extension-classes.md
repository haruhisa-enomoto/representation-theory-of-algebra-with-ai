# An exact local comparison with a triangular algebra

Date: 2026-12-29T17:11:05+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

Work over an algebraically closed field with a finite-dimensional split algebra B. All ordinary modules in the construction are left modules. Write (t,f) for a torsion pair strictly separated by a real weight θ. Let (T,F) be a second torsion pair, and put

    A=t∩F,      D=f∩T.

Here D denotes a category, and k-duality is denoted by (−)*. In particular Hom(A,D)=Hom(D,A)=0. Write T X for the maximal T-submodule of X and F X for X/T X.

We assume a neighborhood of the ray θ with the following properties.

* Every covered weight g under consideration is represented by a two-term presilting R_g which is a projective resolution of M_g=H⁰R_g, and whose Nakayama image is an injective coresolution of N_g=H⁻¹νR_g shifted by one. Thus Ext¹(M_g,Y)=Hom(Y,N_g)* and Ext¹(Y,N_g)=Hom(M_g,Y)* naturally. We use actual classes at integral weights. For real weights in a face use the corresponding basic additive category.
* The intersections of the strict and weak positive torsion classes at g with F both equal A. The intersections of the strict and weak negative torsion-free classes with T both equal D.
* The ordinary classes of A and D together span the full composition space of rank n.

The minimum-model application is justified below. The letter h used as a second subscript is another weight in the neighborhood.

## Relative projectives and injectives

For each such g put

    P_g=F M_g,        I_g=T N_g.

These are a projective generator of A and an injective cogenerator of D for the inherited ordinary exact structures. For instance P_g belongs to A by the strict intersection property and quotient closure. Every map M_g→A₀ for A₀ in A factors uniquely through P_g. Applying Hom(−,A₀) to the projection and using Hom(T M_g,A₀)=0 gives Ext¹(P_g,A₀)=0. Take an epimorphic right add M_g-approximation of A₀. Its kernel belongs to the weak positive class at g, by applying Hom(M_g,−) and the two-term torsion formulas. The induced epimorphism from a power of P_g has kernel in the same weak class by quotient closure and in F by submodule closure. Thus the kernel belongs to A as required. The dual proof applies to I_g. For these arguments on a proper face the strict torsion and weak torsion classes are Fac M_g and {}^⊥N_g, respectively.

Choose basic additive generators P of all these projectives and I of the injectives. Their additive categories are independent of g by the splitting property. Put

    L=End(P),       R=End(I),       V=Ext¹(P,I)*.

Dualizing pullback and pushforward makes V an L–R-bimodule. Consider the triangular algebra

    Γ = [ L   V ]
        [ 0   R ].

Use right projectives over Γ, so a map from an I-projective to a P-projective is an element of the corresponding corner of V. Equivalently one may take the opposite algebra and use left modules. Projectives indexed by objects of add I and add P will be denoted by brackets.

## The matrix

For each g define λ_g in Ext¹(P_g,I_g)* as follows. Pull an extension back to M_g and push it to N_g, and pair the result in Ext¹(M_g,N_g) with the identity of M_g under the natural duality above. This defines the two-term projective complex

    Z_g = ( [I_g] ─λ_g→ [P_g] ).

It is additive under direct sum of the original presiltings, since the trace functional on a direct sum vanishes on off-diagonal blocks. There are natural isomorphisms

    Hom(Z_h,Z_g[1]) ≅ Hom(R_h,R_g[1]),                             (1)

and the natural map

    Hom(R_g,R_h) → Hom(Z_g,Z_h)                                    (2)

is surjective. All Hom of complexes here are modulo homotopy. In particular the local rigid objects give rigid matrices with the same compatibility tests and the same indecomposable summands up to the induced bijection.

## Proof of the first-extension formula

The dual of the left hand side of (1) consists of the extensions ξ in Ext¹(P_g,I_h) satisfying

    λ_g(v_*ξ)=0 for all v:I_h→I_g,
    λ_h(u^*ξ)=0 for all u:P_h→P_g.                                (3)

This is just the dual of quotienting the cross matrix space by composition with the two differentials. The first condition says that the pullback to M_g is split, since Hom(I_h,N_g)=Hom(I_h,I_g). The second says the pushforward to N_h is split since Hom(M_h,P_g)=Hom(P_h,P_g).

Use the ordinary exact rows

    0 → K_g → M_g → P_g → 0,        K_g=T M_g,
    0 → I_h → N_h → Q_h → 0,        Q_h=F N_h.

Every map M_g→N_h determines a map of these rows, by functoriality of the torsion pair. The pushout of the first row by the induced K_g→I_h is the pullback of the second by P_g→Q_h. The common class satisfies (3). Conversely each class in (3) arises this way by the connecting sequences and the equality of the pushout and pullback classes. If that class is zero, the map on K_g extends to M_g→I_h and that on P_g lifts to P_g→N_h. Both are zero by the strict intersection assumptions and the neighborhood signs. The remaining map factors P_g→I_h and is zero too. This identifies (3) with Hom(M_g,N_h), the dual of the right hand side of (1).

## Fullness on degree-zero morphisms

A map M_g→M_h induces u:P_g→P_h and a map N_g→N_h by the Nakayama functor, hence v:I_g→I_h. These maps commute with the matrices by naturality of the dualities defining λ. There are no nonzero homotopies between maps of these two-term Γ-complexes.

For surjectivity, the space of pairs to be tested is

    Hom(P_g,P_h) ⊕ Hom(I_g,I_h) = Hom(M_g,P_h) ⊕ Hom(I_g,N_h).

Under the natural dualities its dual is Ext¹(P_h,N_g) ⊕ Ext¹(M_h,I_g). The annihilator of the pairs coming from maps M_g→M_h consists, up to the sign on the second coordinate, of pairs of extension classes having equal images in Ext¹(M_h,N_g). The two arrows to that group are pullback from P_h and pushforward from I_g. This follows from the Serre pairing of R_g,R_h. The annihilator of the pairs commuting with the matrices consists, with the same sign convention, of pairs induced from Ext¹(P_h,I_g), by the trace definition of λ.

The two descriptions agree. For a pair α,β with equal images, project α to Ext¹(P_h,Q_g). Its pullback to M_h is zero by the equality. Since Hom(K_h,Q_g)=0, the pullback is injective here and α lifts to Ext¹(P_h,I_g). Subtract the pair given by a lift. The remaining β maps to zero in Ext¹(M_h,N_g), so it is a boundary of a map M_h→Q_g. This map factors through P_h, and the corresponding boundary on P_h corrects the lift without changing α. This proves (2).

## Summands and classes

These comparisons apply to arbitrary summands, since all vanishings used in them pass to summands. No nonzero summand X of R_g can be killed. Indeed if F H⁰X and T H⁻¹νX are both zero, evaluation of its projective class on each object of A and D is zero by the two-term formula and the signs. Its class would vanish by the spanning assumption, contrary to independence of presilting summands. The map on endomorphism rings of an indecomposable is therefore a nonzero quotient of a local algebra. Two indecomposables with isomorphic images were already isomorphic, by fullness and lifting inverse isomorphisms modulo the radicals. This works also across two different weights.

Write x_g,y_g for the multiplicity columns of P_g,I_g. Thus Z_g has class (x_g,−y_g) in the two blocks. Every basic summand of P and I occurs for every g. Evaluation gives

    g[A₀]=Σ_i (x_g)_i hom(P_i,A₀),
    −g[D₀]=Σ_j (y_g)_j hom(D₀,I_j)                               (4)

for A₀ in A and D₀ in D. Consequently g is recovered **linearly** from the new projective coordinates by choosing n independent tests. This does not yet assert that the converse map is linear when Γ has rank greater than n. For a full chamber, Z_g has exactly n indecomposable summands by (1) and (2). Its matrix lies in the open orbit under Aut P_g × Aut I_g, since (1) at h=g identifies the cokernel of the orbit tangent with zero.

## Application to a positive-side extreme ray

Take the minimum model of Claim 95 and a far primitive positive-side ray a as in the [support argument](2026-12-29-164622-attainment-at-real-weights-and-extreme-rays-with-one-sided-lists.md), with n−1 independent positive active classes. Let T be the strict positive torsion class at a, F the weak negative class. Let W be its semistable category. Then A=t∩W because t is quotient-closed and a≥0 on t. The opposite category D=f∩T contains a negative label U with all nonzero quotients of strictly positive a-weight as in the [support argument](2026-12-29-164622-attainment-at-real-weights-and-extreme-rays-with-one-sided-lists.md). Together with the active positive classes this gives the required spanning.

Call a covered nearby weight upper if its weak negative class is contained in f. Arbitrarily near integral upper approximants exist by the minimum model and strict coordinatewise comparison. All the assumptions above **except the equality on T** are automatic, as we now verify.

First M_g,N_g have the resolution properties by the regular signs in Claim 95. For all nearby g the weak positive class is in 𝒦, since every nonzero submodule of the fixed module defining 𝒦 still has negative g-weight. Also T⊂𝒦. Bricks of the weak positive class at g lying in F are orthogonal to U, since U has strictly negative g-weight on all nonzero submodules. Hence only finitely many such bricks occur. Each belongs to t for sufficiently nearby g by strict separation, applied to its finitely many nonzero quotient classes after stabilization of the finite test list. In particular its a-weight is nonnegative.

In fact every member X of the weak positive class at g lying in F belongs to W. Otherwise take the final HN quotient for a divided by any positive length and a stable quotient of that, still of negative slope. This is a brick in the same intersection, a contradiction. The whole of W is brick-finite by minimum-model reduction, since a is a covered nonzero weight near the cut and W⊂𝒦. The restricted torsion pair on W is obtained by ordinary torsion decomposition, because a on a torsion submodule is nonnegative and semistability forces equality. Thus a member of W outside t has a nonzero quotient in W∩f, and a further nonzero brick quotient in W∩f by taking a shortest such quotient. Indeed the image of a nonzero endomorphism is still in W∩f. This rules out such X for g sufficiently close, by the strict negativity on the fixed finite list. Conversely all of W∩t belongs to the strict positive class near θ. For this use a finite generator of the torsion class W∩t inside W by brick-finiteness and strict positivity on all its nonzero ordinary quotients. This proves the required equalities on F even for weights with no upper condition.

For the equality on T and upper weights one inclusion is immediate by definition. The converse would follow from a finite ordinary cogenerator of D. This implication is literal since all nonzero submodules of such a cogenerator would remain strictly negative for sufficiently nearby g. I do not have the cogenerator in general. Finiteness of the bricks of D alone does not directly give this. A torsion class intersected with a torsion-free class need not allow all objects to be filtered by bricks internal to the intersection.

These observations apply as well over the positive-total-slope stage of the [strict total slope argument](2026-12-29-164622-the-strict-total-slope-stage-at-a-vertex.md). The HN transfer at a gives agreement of T,F by restriction. The transfer near θ follows in turn from the strict individual signs of the genuine stage quotient and their implication of strict minimum total θ-slope by Claim 423. In particular the assertion that the intersections on F stabilize holds there too.

## What remains without the equality on T

The same formulas work with a varying category D_g. Put

    D_g = T ∩ {weakly g-negative objects}.

Here the only assumption on g needed for the equalities on F is sufficient proximity. For g in full chambers, I_g is an injective cogenerator of D_g. Every P_g is still a projective generator of the fixed A, and the positive coordinates in (4) are unchanged. For (1) and the fullness assertion (2) on an individual pair g,h we need only Hom(M_g,I_h)=0 and Hom(P_g,N_h)=0 for (1), and no such condition for (2). The first suffices when the torsion class at g is contained in the one at h, and the second holds automatically. One takes I to be an additive generator of the I-types actually used for the pair. Thus there are exact comparisons along the ordered direction, even without having chosen a common finite I for all nearby weights.

In the reverse direction the proof identifies the precise correction. The dual of Hom(Z_h,Z_g[1]) is

    Hom(M_g,N_h) / ( Hom(M_g,I_h) + Hom(P_g,N_h) ),

where the subspaces are included via the canonical inclusion and projection. Indeed (3) and the connecting-sequence proof require no vanishing to construct lifts. When the common extension class is zero, the same lift-and-subtract argument gives exactly these two subspaces as kernel, since Hom(P_g,I_h)=0 by the stabilization on F and the T,F pair at issue only when I_h lies in f. More directly any remaining factorization P_g→I_h is already in each displayed subspace, irrespective of that last vanishing. In the present application Hom(P_g,N_h)=0 always. A fixed U as above lies in all D_g for g sufficiently near θ, so (4) still recovers g from a fixed finite set of n evaluations if the I-types are taken together, and the indecomposable correspondence remains valid. In particular no summand is lost even when the reverse first-extension comparison has a correction.
