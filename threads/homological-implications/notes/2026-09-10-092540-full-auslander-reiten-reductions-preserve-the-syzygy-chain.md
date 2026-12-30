# Full ARC reductions retaining the regular module

Date: 2026-09-10T09:25:40+09:00
Agent: /root/fresh_arc_route, with the silting-reduction route independently developed by /root
Status: proved/agent application of source-checked silting reduction; independently audited by /root and /root/fresh_nakayama_route. No publication-novelty claim.
Scope: every field and finite-dimensional algebra; no ARC resolution or reduction to stable bricks is asserted.

## 1. Statement

Let A be a finite-dimensional algebra over any field. Let M be an indecomposable nonprojective finite left A-module satisfying the full ARC condition

    Ext_A^i(M,M direct_sum A)=0 for every i>0.

Set T=thick_(Db(A-mod))(A direct_sum M). Suppose that N is a nonprojective finite left module in T which also satisfies

    Ext_A^i(N,N direct_sum A)=0 for every i>0.

Then:

1. N has only ONE nonprojective indecomposable summand type. Thus N=N0^r direct_sum P with r>=1, P projective, and N0 indecomposable nonprojective.
2. For some j>=0, either N0 is stably isomorphic to Omega^j M or M is stably isomorphic to Omega^j N0. Here all syzygies are ordinary minimal projective syzygies; their projective-free representatives may be used to obtain actual isomorphisms.
3. End_st(N0) is isomorphic as a k-algebra to End_st(M).
4. thick(A direct_sum N)=T.

Consequently, a finite procedure confined to T, even one allowed to use A and all projective modules, cannot turn a full ARC witness with nondivision stable endomorphism ring into a full ARC witness with division stable endomorphism ring. It cannot change that stable endomorphism ring at all after passing to the unique nonprojective indecomposable type.

The conclusion is conditional on an actual ordinary output N retaining the full ARC hypotheses. It does not say that every shift in the quotient below is represented by an ordinary ARC module.

## 2. Retaining A gives an almost-complete silting situation

Let G=A direct_sum M and Gamma=End_A(G), with ordinary composition. Evaluation makes G a left Gamma-module commuting with its left A-action. The tensor realization

    Kb(proj-Gamma) -> Db(A-mod),   P |-> P tensor_Gamma G

uses RIGHT Gamma-projectives. It is fully faithful: on the generator Gamma, its maps identify End(Gamma) with End_A(G), and all derived Hom of nonzero degree vanish on both sides. Ext in positive degree vanishes because of the full ARC condition and projectivity of A; negative Hom vanishes because G is an ordinary module. Two successive thick-closure arguments extend this to all perfect complexes. Its image is T. If e is the idempotent selecting A, e Gamma corresponds to A, and e Gamma e=End_A(A)=A^op.

Thus G is a silting object in T. This is a statement in the smaller category T, not an assertion that M is A-perfect or that G is a classical tilting A-module.

Apply Iyama--Yang silting reduction with P=add(A). Its hypotheses hold:

- P is functorially finite in the Hom-finite category T; finite bases of the relevant Hom spaces supply both approximations.
- For every fixed X in T, Hom(X,A[i]) and Hom(A,X[i]) vanish for i sufficiently large. This holds on G and passes through finite cones, shifts and summands, or equivalently follows from the bounded G-complex realization.

Define

    Z={X in T : Hom(X,A[i])=0=Hom(A,X[i]) for every i>0},
    U=T/thick(A),    rho:T->U.

The source theorem gives an additive equivalence Z/[add(A)] -> U, and for X,Y in Z it identifies

    Hom_U(rho X,rho Y)=Hom_T(X,Y)/[add(A)](X,Y),
    Hom_U(rho X,rho Y[i])=Hom_T(X,Y[i]) for every i>0.       (1)

The quotient is Hom-finite and Krull--Schmidt. Indeed Z is summand-closed in the Hom-finite Krull--Schmidt category T; its additive quotient removes precisely the indecomposable summands in add(A), and the endomorphism rings of the remaining indecomposables are nonzero local quotients. This also gives the required splitting of idempotents.

Both M and every ordinary ARC module N in T lie in Z. The object U0=rho(M) is nonzero, has local endomorphism algebra End_st(M), is presilting by (1), and generates U because A direct_sum M generates T. It is therefore an INDECOMPOSABLE silting object of U.

## 3. The indecomposable-silting lemma also covers presilting outputs

We use the following precise strengthening of the statement printed by Aihara--Iyama:

    In a Hom-finite Krull--Schmidt triangulated category with an
    indecomposable silting object U0, every nonzero presilting
    object V belongs to add(U0[s]) for one integer s.          (2)

Their proof needs no generation hypothesis on V. Here are the details needed for this extension. Since U0 generates and is presilting, Hom(U0,V[i]) is zero for sufficiently large i and is nonzero for at least one i when V!=0. Choose the LARGEST integer k for which it is nonzero, and replace V by V[k]. Then V belongs to the nonpositive aisle determined by U0 and Hom(U0,V)!=0.

The finite minimal approximation tower of Aihara--Iyama has triangles

    V_(i+1) -> U_i -> V_i -> V_(i+1)[1],  V_0=V,

with all U_i in add(U0), ending with V_l=U_l, and with each first map radical. Its first term U_0 and last term U_l can be chosen nonzero. Their no-common-summand lemma says that Hom(V,V[l])=0 would imply

    add(U_l) intersect add(U_0)=0.

For l>0, presilting of V supplies that vanishing, while indecomposability of U0 makes the displayed intersection nonzero. Thus l=0 and V lies in add(U0). Undo the shift to obtain (2).

The finite tower and the no-common-summand lemma apply to an arbitrary object in that aisle. No completion of V to a silting object is assumed. The printed proof says 'smallest' at the choice of k; the required and valid choice is largest, since only boundedness above of these Hom degrees is available. In particular this argument does not use a minimal semifree model for a dg algebra or a retract-classification assertion about such models.

## 4. Apply the reduction and lift the shift

By (1), rho(N) is presilting. It is nonzero unless N is projective: if its identity is zero, (1) says that id_N factors through add(A), making N a projective summand. Therefore (2) gives

    rho(N) ~= rho(M)[s]^r.                                 (3)

Each nonprojective indecomposable summand N_i of N remains indecomposable in U because its endomorphism algebra there is its nonzero local stable endomorphism algebra. Thus every rho(N_i) in (3) is isomorphic to rho(M)[s]. Formula (1) lifts these isomorphisms to stable isomorphisms between the ordinary modules N_i. Projective-free indecomposable finite modules which are stably isomorphic are isomorphic; equivalently stable isomorphism means isomorphism after adjoining projective summands, and Krull--Schmidt cancels those summands. This proves assertion 1, and (1) and (3) prove assertion 3.

Every positive minimal syzygy of an ARC module is again an ARC module. To check this directly for Omega L, use 0->Omega L->P->L->0. Source dimension shifting gives Ext^{>0}(Omega L,A)=0; the two dimension shifts, using Ext^{>0}(L,P)=0, give

    Ext_A^i(Omega L,Omega L)=Ext_A^i(L,L)=0,  i>0.

Such a minimal syzygy has no projective summand. If Q were a projective summand of Omega L, its projection would extend to P because Ext_A^1(L,Q)=0; this would split a nonzero kernel summand from the projective cover, contradicting minimality.

In U the projective syzygy triangle gives rho(Omega L)=rho(L)[-1]. If s<=0, (3) for N0 compares rho(N0) with rho(Omega^(-s)M). If s>0, applying s syzygies to N0 compares rho(Omega^s N0) with rho(M). All compared modules lie in Z, so (1) gives the asserted stable isomorphisms. Removing projectives yields actual isomorphisms. In particular these syzygies are indecomposable when they occur in this comparison. This proves assertion 2 without using an equivalence between the whole singularity category and stable semi-Gorenstein-projective modules.

Finally rho(N) is not only presilting but silting, since (3) generates U. Iyama--Yang's correspondence between silting subcategories containing add(A) and silting subcategories of U therefore makes A direct_sum N silting in T. This proves assertion 4, again only inside T.

## 5. The stable conclusion needs neither bricks nor symmetry

More generally, let C be any Hom-finite Krull--Schmidt triangulated category and let X be an indecomposable presilting object. It is an indecomposable silting object of thick_C(X). Applying section 3 there shows that every nonzero presilting object in thick_C(X) is X[s]^r for one shift and multiplicity.

In particular, for ANY finite-dimensional self-injective algebra A and indecomposable nonprojective self-orthogonal module X, every self-orthogonal object of thick_st(X) is a finite direct sum of one shift of X. No restriction on the local ring End_st(X), and no symmetry hypothesis, is required. For ordinary modules this statement is taken after removing projective summands. The earlier stable-brick Tate model is still needed for its much more detailed classification of ALL objects and the explicit two-degree calculation for its almost-split middle term; that model is not being extended to arbitrary local stable endomorphism rings here.

## 6. Exact source boundary and remaining gap

The local catalog was checked before reading these sources. The source ingredients are:

- Iyama--Yang, *Silting reduction and Calabi--Yau reduction of triangulated categories*, [arXiv:1408.2678v5](https://arxiv.org/abs/1408.2678v5), local `references/items/arxiv/1408.2678v5/source/arxiv-source.tex`: lines 610--637 give (P1), (P2), Z and the quotient equivalence; 724--732 state the degree-zero stable-Hom and positive-Hom identifications, with proof following; 874--908 give the presilting and silting correspondences. The almost-complete complement interpretation is also explicit at 920--943. The current (P1) is weaker than global functorial finiteness of add(A), which we have already verified.
- Aihara--Iyama, *Silting mutation in triangulated categories*, [arXiv:1009.3370v3](https://arxiv.org/abs/1009.3370v3), local `references/items/arxiv/1009.3370v3/source/arxiv-source.tex`: lines 733--760 give the finite minimal tower; 764--795 the no-common-summand lemma; 799--827 the indecomposable-silting theorem and its proof. The printed theorem classifies silting objects. Section 3 above explicitly checks its proof for presilting objects and corrects the extremal-degree choice (the word 'smallest' persists at line 806), rather than quoting a stronger statement without proof.

The previously local versions 1408.2678v3 and 1009.3370v2 were read first. The root then checked the official current versions and fetched their versioned sources; the load-bearing text in the current versions was independently reread before freezing this note. Their relevant content is unchanged except for the weaker (P1) in the newer Iyama--Yang version.

No new local-dg classification or publication novelty is claimed. This is the application of the existing reduction machinery to the full ordinary ARC condition, including the regular summand.

To obtain a stable-brick reduction from a non-brick ARC witness, an operation must therefore genuinely leave thick(A direct_sum M), or establish some additional global property that changes the problem. Passing to the kernel or cokernel of an endomorphism can leave this thick category: membership of its two-term cone does not imply membership of its individual cohomology modules. The natural projective repair stays inside the category and is analyzed separately in the scratch file
`.research-scratch/homological-implications/2026-09-10-negative-return/arc/nilpotent-stable-cuts-and-their-projective-repairs.md`; it produces an indecomposable semi-Gorenstein-projective module with an unavoidable first self-extension. No transfer of the full ARC hypotheses to a naked kernel or cokernel is proved.

## Canonical implications

[HI113](../CLAIMS.md) records the general presilting statement and the
full ordinary ARC application. The general categorical conclusion
also removes the former brick and symmetry restrictions from the
self-orthogonal-object part of [HI91](../CLAIMS.md). That claim retains
its independent Tate-algebra, interval-classification and almost-split
calculations. The
[ordinary-module intersection theorem](2026-09-10-090032-ordinary-modules-in-a-self-orthogonal-thick-subcategory.md)
also remains independent and is now recorded with HI113.

The result gives a precise limit to finite reductions of one witness,
even when projectives are included. It neither produces nor excludes
that witness and does not resolve ARC or Tachikawa II. The classical
goal remains active, with no resolution contributed by this note.
No computation data files were produced.

Independent exact-text audit:
`.research-scratch/homological-implications/2026-09-10-negative-return/nakayama/full-arc-finite-closure-independent-audit.md`.
