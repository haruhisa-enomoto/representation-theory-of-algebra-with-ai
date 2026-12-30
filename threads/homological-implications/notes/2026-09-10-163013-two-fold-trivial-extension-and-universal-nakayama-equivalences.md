# The two-fold trivial extension preserves full ARC witnesses

Date: 2026-09-10T16:30:13+09:00
Agent: /root/fresh_arc_route
Status: proved/agent; full proof independently audited by /root, /root/fresh_gsc_route, and /root/fresh_nakayama_route
Scope: nonzero finite-dimensional algebras over an arbitrary fixed field k, with finite LEFT modules

## 1. The ordinary finite-dimensional construction

For any finite-dimensional k-algebra Gamma put W=D Gamma, with its standard bimodule action

    (a phi b)(c)=phi(bca).

Define the ordinary algebra

    Lambda = [ Gamma    W   ]
             [   W    Gamma ],

where BOTH products between the two off-diagonal bimodules are zero. Explicitly,

    [a phi; psi b] [a' phi'; psi' b']
      = [aa', a phi'+phi b'; psi a'+b psi', bb'] .         (1)

Thus dim_k Lambda=4 dim_k Gamma. This is the usual two-fold trivial extension T_2(Gamma). Let e=diag(1,0) and f=diag(0,1). Then

    e Lambda e=Gamma,
    {}_Lambda Lambda e_Gamma = [Gamma; W].                (2)

For every finite left Gamma-module X define the ordinary induced module

    F X=Lambda e tensor_Gamma X=[X; W tensor_Gamma X].     (3)

The lower-left copy of W acts from X into W tensor X by tensor multiplication; the upper-right W acts by zero. Both statements follow from (1). Restriction gives eF X=X canonically for every X, without any Tor hypothesis.

The main theorem is:

If Ext_Gamma^i(X,Gamma)=0 for all i>0, then for every finite Y and every n>=0 there is a natural isomorphism

    Ext_Lambda^n(F X,F Y)=Ext_Gamma^n(X,Y).                (4)

The algebra Lambda is self-injective. The functor F reflects projectivity and preserves ordinary endomorphism rings, indecomposability, and stable Hom spaces. In particular any nonprojective full ARC witness over Gamma becomes an actual nonprojective self-orthogonal Lambda-module.

No grading, singularity-category realization, finiteness of pd X, Gorenstein-projectivity of X, finite self-injective dimension of Gamma, or field extension is assumed.

## 2. Explicit Frobenius form and Nakayama automorphism

Define a k-linear functional and an automorphism by

    lambda([a phi; psi b])=phi(1)+psi(1),
    sigma([a phi; psi b])=[b psi; phi a].                  (5)

The map sigma is an algebra automorphism and sigma^2=1, directly from (1). For x=[a phi;psi b] and y=[a' phi';psi' b'],

    lambda(xy)=phi'(a)+phi(b')+psi(a')+psi'(b)
              =lambda(y sigma(x)).                      (6)

The form (x,y)->lambda(xy) is nondegenerate. Its four blocks pair the top diagonal Gamma with the upper-right D Gamma, the upper-right D Gamma with the bottom diagonal Gamma, the lower-left D Gamma with the top diagonal Gamma, and the bottom diagonal Gamma with the lower-left D Gamma. Testing y with one nonzero block shows successively that each block of x is zero whenever lambda(xy)=0 for all y. The same holds on the other side, also by (6).

Consequently Lambda is a finite-dimensional Frobenius algebra, with Nakayama automorphism sigma under the convention (6). In particular both its regular modules are injective. The proof works in every characteristic and requires no splitness or basicness of Gamma.

## 3. Actual Tor vanishing and projective resolutions

Let P_bullet->X be a projective Gamma-resolution with finite terms. Termwise finite k-duality gives

    D(W tensor_Gamma P_bullet)=Hom_Gamma(P_bullet,Gamma).

Indeed the general identification is D(W tensor_Gamma P)=Hom_Gamma(P,DW), and the canonical double-dual identifies DW with the LEFT regular Gamma-module. Thus for i>0,

    D Tor_i^Gamma(W,X)=Ext_Gamma^i(X,Gamma).              (7)

Under the hypothesis of the theorem, (7) makes every positive Tor zero. Since Lambda e=Gamma direct_sum W as a RIGHT Gamma-module, it follows that

    ... -> F P_1 -> F P_0 -> F X -> 0                    (8)

is exact. Every F P_i is a finite Lambda-projective, because Lambda e is a Lambda-projective and P_i is a summand of a finite free Gamma-module. Hence (8) is an actual ordinary projective resolution of the ordinary module F X.

This is the entire exactness input. It is not inferred merely from a derived equivalence or from full faithfulness in degree zero.

## 4. All-degree adjunction and projectivity reflection

For every Gamma-module P and every Lambda-module Z, ordinary induction--restriction adjunction gives

    Hom_Lambda(Lambda e tensor_Gamma P,Z)
      =Hom_Gamma(P,eZ).                                  (9)

Apply (9) to each term of the actual resolution (8), with Z=F Y. The canonical equality eF Y=Y identifies the resulting cochain complex, including every differential, with Hom_Gamma(P_bullet,Y). Its cohomology proves (4). The target Y is unrestricted: only the source X was used in (7).

For n=0, (9) already applies with P=X and requires no regular-Ext vanishing. Therefore F is fully faithful on the whole ordinary module category. In particular

    End_Lambda(F X)=End_Gamma(X)                          (10)

as rings, and F preserves nonzero objects and indecomposability.

Projectivity is reflected without a flatness or minimality assumption. Choose any finite epimorphism Gamma^m->X. Right exactness of tensor gives an epimorphism (Lambda e)^m->F X. If F X is projective, this splits. Applying the exact restriction e yields a split epimorphism Gamma^m->X, so X is projective. Conversely projective X clearly induces to a projective F X. Hence

    F X is Lambda-projective iff X is Gamma-projective.  (11)

As a separate consistency check, a minimal resolution P_bullet in (8) remains minimal: rad Lambda=[rad Gamma W;W rad Gamma], and its e-corner is rad Gamma. Every radical differential between the Gamma-projectives thus remains radical between the corresponding Lambda-projectives. No extra nonzero homology or extra projective cancellation is hidden in (4).

For a self-orthogonal source X satisfying the regular-Ext hypothesis, the isomorphisms also respect Yoneda products. One may use the actual derived induction functor on thick(X), where its unit is an isomorphism by (7) and eF X=X, or apply ordinary F to the extension-closed regular-perpendicular subcategory. Thus all positive self-Ext vanish simultaneously after induction; this is not a finite-degree rigidity claim.

## 5. Stable maps and the unused projectives

For finite X,Y, decompose any finite Lambda-projective through summands of Lambda e and Lambda f.

Maps F X->Lambda e->F Y correspond under (9) to maps X->Gamma->Y. Taking finite sums and summands gives exactly the ideal of maps factoring through Gamma-projectives.

Every composite F X->Lambda f->F Y is zero. A map from F X to Lambda f is determined by its e-component, a Gamma-map X->e Lambda f=W. A map Lambda f->F Y is determined by an element y of fF Y=W tensor_Gamma Y. On the generators e tensor x of F X their composite is the action of the element of e Lambda f produced by x on y. This is zero because both off-diagonal products in (1) are zero; equivalently the upper-right W acts as zero on (3). Since F X is generated by those e-components, the whole composite vanishes.

It follows from ordinary full faithfulness that

    Hom_st-Lambda(F X,F Y)=Hom_st-Gamma(X,Y)              (12)

naturally, with the same composition. This assertion does not need the regular-Ext hypothesis. In particular a stable division endomorphism ring or a stable brick is preserved by this construction. No reduction from arbitrary stable endomorphism rings to division rings is claimed.

For Gorenstein-projective X the functor is exact on its Frobenius category, by (7), and preserves its projective objects. Equations (4) and (12) therefore give the corresponding fully faithful stable triangulated realization. The ordinary module calculation already proves the witness transport, so this additional formulation is not a substitute for it.

## 6. The classical consequence, with universal quantifiers retained

Fix any field k. Suppose Tachikawa II holds for every finite-dimensional self-injective k-algebra. Let Gamma be any finite-dimensional k-algebra and X a finite module with

    Ext_Gamma^{>0}(X,X direct_sum Gamma)=0.

Sections 2--4 send X to a self-orthogonal finite module over the self-injective k-algebra T_2(Gamma). The assumed Tachikawa II makes F X projective, and (11) makes X projective. Thus

    TC2_all(k) implies ARC_all(k).                       (13)

The reverse implication is immediate by applying ARC to a self-injective algebra, where regular positive Ext vanishes for every source. Hence universal TC2 and universal ARC are equivalent over the same fixed field. More precisely, TC2 for the single explicit T_2(Gamma) implies ARC for Gamma. This does not assert a fixed-algebra reverse implication between Gamma and T_2(Gamma).

The already recorded algebra-changing equivalence ARC_all(k)<=>GNC_all(k), together with GNC=>AGC=>NC and NC_all(k)=>TC2_all(k), consequently gives

    TC2_all(k) <=> ARC_all(k) <=> GNC_all(k)
      <=> AGC_all(k) <=> NC_all(k).                       (14)

Here each universal quantifier runs over finite-dimensional k-algebras. The known implication constructions stay in that class. No extension to all Artin base rings is asserted by the k-dual construction in this note. No SNC, FDC, or GSC equivalence is inferred.

TC1_all(k) follows as well: if Ext_Gamma^{>0}(D Gamma,Gamma)=0, the module X=D Gamma is injective and hence self-orthogonal. It is an ARC test module. Universal TC2 and (13) make it projective, so Gamma is self-injective. This is an implication from the still-open universal hypothesis, not a proof of TC1.

For the assigned matched case of HI126, start with its self-orthogonal GP generator N over the d-Auslander--Gorenstein Gamma. The finite self-injective algebra Lambda above removes the positive parameter d, while F preserves all self-Ext and projectivity. Adjoining the regular Lambda-module gives a self-orthogonal generator Lambda direct_sum F N. Its regular summand is injective as well as projective. Thus the reduction to dimension zero is an actual finite-dimensional module construction. It does not solve that dimension-zero problem.

## 7. Primary antecedents and the new-implication boundary

The local catalog was checked first with Gorenstein-projective, Tate duality, trivial extension, singularity/self-injective, and Tachikawa queries. The exact ordinary algebra (1) is standard: Chan--Darpo--Iyama--Marczinzik, *Periodic trivial extension algebras and fractionally Calabi--Yau algebras*, arXiv:2012.11927v4, local `references/items/arxiv/2012.11927v4/source/arxiv-source.tex`, lines 438--466, defines T_r(Gamma), its block matrix for r>=2, and its self-injectivity with cyclic Nakayama automorphism. The official page <https://arxiv.org/abs/2012.11927> was checked and still lists v4. The argument in section 2 independently proves the required r=2 statement over arbitrary k.

The current conventional implication panel was checked in Chen--Xi, *Homological theory of orthogonal modules*, arXiv:2208.14712v2, local source lines 160--181: it states NC_all iff TC1_all and TC2_all, and the self-injective generator interpretation. It does not in that passage assert (13). The exact fixed-field scope for ARC/GNC is stated explicitly by Christensen--Holm, *Algebras that satisfy Auslander's condition on vanishing of cohomology*, arXiv:0801.0401v2, local `references/items/arxiv/0801.0401v2/source/ac.tex`, lines 1580--1624, especially the paragraph at 1607--1614: GNC holds for all k-algebras if and only if the self-orthogonal-generator formulation does; adjoining the regular module gives the ordinary ARC formulation. This is a parameterwise statement over the same k, not an inference merely from restricting an all-Artin-algebra equivalence to a subclass. The lead and this agent independently read that precise paragraph.

The same Christensen--Holm source, `ac.tex` lines 1660--1710, records the previous universal Nakayama--Tachikawa equivalence and its explicit fixed-algebra warning. The existing canonical dependencies used in (14) are HI4 for the ARC/GNC relation with the preceding precise field scope, HI7 for GNC=>AGC, HI24 for AGC=>NC, and the preceding Christensen--Holm Nakayama--Tachikawa statement for NC_all(k)=>TC2_all(k). The endomorphism-algebra constructions in the last implication preserve k. No finitistic-dimension premise or HI55 implication is used. These source-matched implications are combined only after the explicit proof of (13).

Targeted public searches for the two-fold trivial extension with Tachikawa and for a universal TC2=>ARC or NC=>GNC reduction did not locate a checked antecedent for (13). Several search results concern the different Auslander--Reiten conjecture on the number of nonprojective simples under stable equivalence; they do not support the self-Ext statement here. No novelty certification is claimed from these negative searches. Formula (13) is recorded as an independently audited agent proof.

The lead and both companion agents independently audited the complete
proof, including the multiplication, nondegenerate Frobenius form,
Tor duality and its module side, the actual induced projective resolution,
all-degree ordinary adjunction, projectivity reflection, stable maps,
and every universal quantifier. The same-field source passages were
checked separately. An additional agent, /root/twofold_fresh_audit,
received only the algebra lemma and checked the Frobenius form,
fully faithful induction, projectivity reflection, and the all-degree
Ext isomorphism from first principles. No algebra computation or data
output is used.

## Canonical implications

HI27 now gives the explicit self-injective transport and the resulting
fixed-field universal equivalence of TC2, ARC, GNC, AGC and NC. It also
retains their implication to TC1. The explicit implication furnished
by the construction is TC2(T_2(Gamma))=>ARC(Gamma); the equivalence chain
has universal quantifiers and does not identify the fixed-algebra
conjectures. HI126's residual generator can therefore be placed over
an actual finite-dimensional self-injective algebra while preserving
its positive self-Ext and nonprojectivity.

No nonprojective self-orthogonal module has been constructed or excluded
by this transport. The full classical goal remains active, and the
classical resolution count remains one.
