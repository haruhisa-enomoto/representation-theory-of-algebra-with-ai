# Every self-orthogonal Gorenstein-projective generator recreates the matched stratum

Date: 2026-09-10T16:06:28+09:00
Agent: /root/fresh_arc_route
Status: proved/agent; full proof independently checked by /root and /root/fresh_gsc_route
Scope: finite-dimensional algebras and finite modules over an arbitrary field

## 1. Statement and actions

Let Gamma be a nonzero basic d-Auslander--Gorenstein algebra. Thus its two regular injective dimensions equal d, and its minimal left regular injective resolution satisfies

    pd_Gamma I^q(Gamma)<=q                 for every q>=0.

Let N be a basic self-orthogonal Gorenstein-projective generator of Gamma-mod. Normalize the actual direct sum as N=Gamma direct_sum M, with M having no projective summand. Set

    B=End_Gamma(N),       A=B^op,
    H=Hom_Gamma(N,-):Gamma-mod -> A-mod.

The B multiplication is ordinary composition. An element b^op of A acts on h in H(X) by h composed with b. Let p in B project onto the displayed Gamma summand, and let e=p in A.

Then A satisfies the full Auslander condition. Its canonical finite-pd left injective sum and its two finite supports are

    T_A=H(D Gamma)=D(eA),
    e={labels of the Gamma-projective summands of N},
    f={labels i with id_A(Af_i)<infinity}=e,
    pd_A T_A=d.                                           (1)

Moreover

    eAe=Gamma,       {}_Gamma eA_A={}_Gamma N_A,            (2)

where n*b^op=b(n). These are the actual corner and its bimodule, not only Morita-equivalent substitutes.

Consequently every such pair (Gamma,N) produces precisely a matched configuration of HI126, with the same finite parameter d. If M is nonzero, both self-injective dimensions of A are infinite. If M=0, A is Gamma. Thus the additional full Auslander inequalities of the endomorphism algebra are automatic for the proposed residual generator; they cannot by themselves distinguish it from an arbitrary self-orthogonal Gorenstein-projective generator over an Auslander--Gorenstein algebra.

No nonprojective N satisfying these hypotheses is constructed here. The converse is not a resolution of ARC, AGC, or the matched case. In particular, universal AGC restricted to algebras with matching supports is equivalent, over the same field, to projectivity of every self-orthogonal Gorenstein-projective module over every Auslander--Gorenstein algebra: add the regular module to such a module to obtain the generator N, and remove repeated summands.

## 2. Projective coresolutions give the required injective-term bounds

Write G=G_0 for any finite Gorenstein-projective Gamma-module. A complete projective resolution supplies actual short exact sequences

    0 -> G_j -> P_j -> G_(j+1) -> 0       (j>=0),           (3)

with P_j finite projective and G_j Gorenstein-projective.

For a short exact sequence 0->X->P->Y->0, a comparison map from an injective resolution of P to one of Y lifts the epimorphism. Its shifted mapping cone gives an injective resolution of X whose degree-q term is

    I^q(P) direct_sum I^(q-1)(Y),

where I^(-1)(Y)=0. In particular, its first term is I^0(P). A minimal injective resolution of X is a degreewise summand of this resolution. Applying this repeatedly to (3), for each fixed q gives

    I^q(G) in add( direct_sum_(j=0)^q I^(q-j)(P_j) ).      (4)

Only q+1 short exact sequences are needed to obtain the displayed degree-q bound. No convergence of an infinite product totalization is involved.

Every P_j is a summand of a finite sum of copies of Gamma. The Auslander condition for Gamma therefore gives pd I^(q-j)(P_j)<=q-j. Equation (4) proves

    pd_Gamma I^q(G)<=q                  for every q>=0.    (5)

Apply this in particular to G=N. Notice that no injective-cogenerator condition on N was used.

## 3. The functor H on finite projective dimension and on injectives

Gorenstein-projectivity implies Ext_Gamma^{>0}(N,Gamma)=0. If X has finite projective dimension, dimension shifting in a finite projective resolution of the target gives

    Ext_Gamma^{>0}(N,X)=0.                               (6)

The same applies to all syzygies of X. Hence H carries a finite Gamma-projective resolution of X to an exact A-projective resolution: every Gamma-projective lies in add(N), and H restricts to the usual equivalence

    add(N) -> proj(A).

This induced resolution is minimal when the original one is minimal. A radical map between indecomposable Gamma-projective summands is still a radical map in add(N), since the relevant Hom spaces and endomorphism rings are unchanged. The equivalence H preserves this categorical radical, and it reflects nonzero terms. Thus

    pd_A H(X)=pd_Gamma X            if pd_Gamma X<infinity. (7)

For a finite Gamma-projective P, put J=nu_Gamma(P)=D Hom_Gamma(P,Gamma). There is a natural isomorphism

    H(J)=Hom_Gamma(N,D Hom_Gamma(P,Gamma))
        =D Hom_Gamma(P,N).                              (8)

The tensor--Hom identification in (8) uses that P is finite projective. Hom_Gamma(P,N) is a projective LEFT B-module, with B acting by postcomposition, because P belongs to add(N). Its k-dual is therefore an injective RIGHT B-module, equivalently an injective LEFT A-module. As P runs through the indecomposable Gamma-projectives, (8) runs through distinct indecomposable A-injectives. Their labels are exactly the corresponding projective summands of N.

All Gamma-injectives have finite projective dimension, since Gamma is Iwanaga--Gorenstein. Equations (7)--(8) show that every H(J) is both A-injective and of finite A-projective dimension.

## 4. The actual regular resolution of A satisfies the full condition

Apply H to the actual minimal injective resolution of N. Its augmentation becomes

    0 -> H(N)=A -> H(I^0(N)) -> H(I^1(N)) -> ... .          (9)

The equality H(N)=A is as left A-modules: the underlying right regular B-module is the left regular B^op-module. Self-orthogonality of N makes (9) exact in every positive degree. Equation (8) makes all its terms A-injective. Equations (5) and (7) give

    pd_A H(I^q(N))=pd_Gamma I^q(N)<=q.                    (10)

Passing from (9) to the minimal A-injective resolution removes degreewise summands, so it retains these bounds. This proves the full Auslander condition for A. We then use its standard left-right symmetry, as in the canonical HI94 and HI125 setup; no separate finite injective dimension of A is assumed.

There is a precise occurrence argument. Every H(J) from (8) is an A-injective of finite A-projective dimension, so HI94 places it in the actual minimal regular injective resolution of A. Conversely every term of that minimal resolution is a summand of a term in (9), hence is a sum of these H(J). Therefore their types are exactly the canonical finite-pd injective types of A.

In particular, occurrence before applying H is not being used to infer occurrence after minimalization. No minimality theorem for (9) is assumed.

## 5. The two supports, the corner, and the finite parameter

The labels identified in section 4 are exactly those selected by e=p. Summing (8) over the projective summands of Gamma gives

    T_A=H(D Gamma)=D Hom_Gamma(Gamma,N)=D(eA).             (11)

For each Gamma-projective P, apply H to a finite injective resolution of P. The resulting augmented complex is exact by Ext_Gamma^{>0}(N,P)=0, and consists of A-injectives by (8). Thus the A-projective H(P) has finite injective dimension. These H(P) are exactly the projectives with e-labels, so e is contained in f.

The canonical full-Auslander-condition theorem gives |e|=|f| through its actual classical tilting equivalence between the finite injective and finite projective supports. Applying that proved theorem now yields e=f. This is not a rank claim for an arbitrary presilting module.

Equation (7), applied to D Gamma, gives the exact finite parameter

    pd_A T_A=pd_Gamma D Gamma=d.                          (12)

For clarity, the corner actions in (2) are elementary. One has

    eAe=(pBp)^op=End_Gamma(Gamma)^op=Gamma.

The space eA is Bp=Hom_Gamma(Gamma,N), identified with N by evaluation at 1. The element a in Gamma corresponds in pBp to right multiplication by a on the Gamma summand. Multiplication in A reverses composition, so the resulting left corner action on N is n -> a n. Right multiplication by b^op in A becomes n -> b(n). Hence the bimodule identification is compatible with both given actions.

If N has a nonprojective summand, e is proper. Since e=f, at least one A-projective has infinite injective dimension, so id_left A is infinite. At least one A-injective has infinite projective dimension, so

    id_right A=pd_left-A DA=infinity.

If N is projective, basicness and the generator condition force N=Gamma, whence A=End_Gamma(Gamma)^op=Gamma. These conclusions establish the dichotomy stated in section 1 without asserting existence of the nonprojective branch.

## 6. Exact reconstruction of the matched case

HI126 starts with a basic full-Auslander-condition algebra A whose finite supports match, and produces the Auslander--Gorenstein algebra Gamma=eAe and the self-orthogonal Gorenstein-projective generator N=eA with End_Gamma(N)=A^op. Full faithfulness on add(A) makes N basic and excludes a Gamma-projective summand from its complement to eAe: either a repeated type or such a projective summand would lift to the corresponding forbidden decomposition of the basic regular A-module. Applying the construction above returns the original A and its canonical idempotent e. Conversely sections 1--5 show that every pair (Gamma,N) in our hypotheses yields a full-Auslander-condition algebra with exactly this corner and generator.

Thus the class of matched full-Auslander-condition configurations and the class of such self-orthogonal Gorenstein-projective generators have this actual endomorphism/corner correspondence. The unresolved statement is that the generator N must be projective. The extra Auslander condition on its endomorphism algebra supplies no additional premise, because it has just been derived from the generator hypotheses.

For d=0 this specializes to the familiar self-injective generator situation behind Morita--Tachikawa and the Nakayama conjecture. The argument above keeps positive d and does not add a cogenerator hypothesis.

## 7. Sources, dependencies, and audit scope

The local source catalog was checked before discovery using the Gorenstein, Auslander--Solberg, and Morita/Gorenstein queries. The proof of (4) is the injective-resolution convolution often attributed to Miyachi. A precise primary-source restatement is Chan--Iyama--Marczinzik, *Auslander-Reiten's Cohen-Macaulay algebras and contracted preprojective algebras*, arXiv:2409.05603v2, local `source/arxiv-source.tex`, lines 700--704 and 725--732. Its bibliography at line 2141 identifies Miyachi, *Injective resolutions of noetherian rings and cogenerators*, Proc. AMS 128 (2000), 2233--2242, Lemma 1.1. The degree-zero term in our direct proof is explicitly I^0(P_0). The current official arXiv record was checked at <https://arxiv.org/abs/2409.05603> and still lists v2.

The nearby self-injective setting is treated by Chen--Xi, *Homological theory of orthogonal modules*, arXiv:2208.14712v2; the local TeX title includes “self-orthogonal.” Its local `source/arxiv-source.tex`, lines 174--202 and 1757--1763, treats the self-injective generator and Morita--Tachikawa/Mueller context. The official record <https://arxiv.org/abs/2208.14712> lists v2 and the journal publication. These inspected passages are not claimed to state the full positive-d converse above.

Canonical proof inputs are HI94's exact finite-pd injective occurrence theorem and HI125's actual equality of the two support counts and HI126's canonical corner reconstruction. Their proof notes are `2026-09-09-192536-finite-injective-generators-and-projective-summand-cuts.md`, `2026-09-10-152237-the-finite-homological-core-and-its-two-regular-duals.md`, and `2026-09-10-154626-canonical-corner-symmetry-and-exact-homological-descent.md` in `threads/homological-implications/notes/`.

The lead and /root/fresh_gsc_route independently checked the complete proof, including the injective convolution, H on injectives and finite-pd targets, occurrence after minimalization, the actual corner actions, and both infinite-dimension conclusions. The basicness assertion in section 6 was checked separately. Publication novelty has not been certified. No algebra computation or data output is used.

## Canonical implications

HI claim 126 now includes the converse endomorphism construction. The
matched-support case imposes exactly the self-orthogonal
Gorenstein-projective generator problem over Auslander--Gorenstein
algebras; its endomorphism Auslander inequalities are automatic. No
projectivity theorem, counterexample, or new classical resolution is
concluded. The unmatched-support case remains separate.
