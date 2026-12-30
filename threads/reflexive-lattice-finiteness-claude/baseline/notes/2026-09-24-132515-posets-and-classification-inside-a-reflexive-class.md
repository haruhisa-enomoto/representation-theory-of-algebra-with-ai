# Representatives inside a fixed reflexive-equivalence class

Date: 2026-09-24T13:25:15+09:00
Agent: /root
Status: proved/agent; synthesis with a new module-category classification and explicit finiteness obstruction

## Scope and conventions

The owner asks for the poset and classification of representatives inside
one fixed reflexive-equivalence class, and explicitly confirms this scope.
The general setting is essentially small additive idempotent-complete
categories, with additive Ab-valued modules. In the Hom-finite setting all
categories and equivalences are k-linear over a field k.

Write Ψ(C)=ref_fp C, with F*(c)=Hom_Mod C(F,C(−,c)). Membership requires
finite presentation of F and F*, and invertibility of evaluation F→F**.
For a ring A, Ψ(proj A)≃ref_fp A. Yoneda gives Ψ²(C)≃Ψ(C); when C
is Hom-finite, its completion is again Hom-finite and Krull–Schmidt.

The completion, restriction, and common-enlargement inputs are in
[the categorical enlargement note](2026-09-13-222231-categorical-enlargements-and-failure-of-minima.md)
and [the additive-domain extension](2026-09-23-215946-ring-extension-and-failure-of-least-representatives.md).
This note does not assert a classification of every possible poset shape.

## The poset requires compatible embeddings

Fix E=Ψ(C₀). Define P(E) to consist of full replete additive summand-closed
subcategories C⊆E for which restricted Yoneda

    H_C:E→Ψ(C),       X↦E(−,X)|C

is an equivalence. Order them by inclusion. Equivalently, take the image
of a representative C under Yoneda followed by a chosen equivalence Ψ(C)≃E.

**Proposition.** P(E) has greatest element E and every nonempty finite join,
with C∨D=add(C∪D).

Yoneda idempotence puts E in P(E). The common-enlargement theorem puts
add(C∪D) in P(E), and it is the least subcategory containing both.
Thus E is also the only maximal element. This gives no general assertion
about arbitrary joins or intersection closure.

The locations in E are part of this poset description. Abstract category
equivalence identifies C and D exactly when some autoequivalence of E
carries C to D. One direction is restriction; conversely C≃D induces an
equivalence of their reflexive completions, which can be composed with
the chosen identifications with E. Thus abstract representatives form
the orbit set P(E)/Aut(E). Use P(E) itself for inclusion assertions.
Transport of Ψ along equivalences suffices; functoriality on arbitrary
additive functors is not needed.

## Exact classification in a class containing a finite-dimensional algebra

Let E≃ref A for a finite-dimensional k-algebra A. Choose its canonical
basic minimum D, identify E=ref D, and put

    I=ind E,       K=ind(proj D),

where ind denotes indecomposable isomorphism classes. The
[categorical leastness theorem](2026-09-23-211850-least-categorical-representatives-and-algebra-minima.md)
forces proj D⊆C for every C∈P(E), including infinite C.

**Finite representatives.** The subposet with finitely many indecomposables
is exactly

    P_alg(E) ≅ {T⊆I : K⊆T and T is finite}
             ≅ {finite subsets of I\K}.

Necessity follows from leastness. Conversely a finite T containing K is
obtained by finitely adjoining objects to proj D. For T=K∪S its basic
algebra is End_D(D⊕⊕_{X∈S}X). Consequently P_alg(E) is a distributive
lattice with finite union and intersection, bottom K, and a top exactly
when I is finite. If |I|=n and |K|=r are finite, every representative is
finite and

    P(E) ≅ [K,I] ≅ 2^(I\K).

This counts 2^(n−r) compatible subcategories. Algebra Morita classes are
their Aut(E)-orbits, equivalently Out_k(D)-orbits, by the
[symmetry theorem](2026-09-13-194110-symmetries-realizations-and-next-questions.md).
For infinite I the same orbit statement classifies the finite representatives.
This parametrization does not itself make the classification of ref D
modules tractable.

**All categorical representatives.** For T⊆I containing K put C_T=add T.
The exact additional condition is

    E(−,X)|C_T and E(X,−)|C_T are finitely presented
    for every X∈E.                                      (1)

Precisely the T satisfying (1) give P(E), by the restriction theorem
for proj D⊆C_T⊆E. Equivalently each X has diagrams

    C₁→C₀→X,       X→C⁰→C¹,       Cᵢ,Cⁱ∈C_T,

which give exact sequences ending in zero after testing with E(T,−) and
E(−,T), respectively, for every T∈C_T. No exact structure on E is assumed.
The infinite representatives are not automatically all subsets containing K;
the example below gives a concrete obstruction.

## Classification when the completion is a module category

Let B be finite-dimensional and E=mod B. A full replete additive
summand-closed subcategory C is functorially finite if every X has a
right approximation C₀→X and a left approximation X→C⁰. A right
approximation means every map C→X from C∈C factors through it;
the left condition is dual.

**Theorem.**

    C∈P(mod B)
      ⇔ C contains proj B and inj B, and C is functorially finite.

In particular the least representative is add(B⊕DB), D=Hom_k(−,k).
Its endomorphism algebra is the canonical minimum in this class.

**Necessity.** Under E≃Ψ(C), a finite presentation of the functor
corresponding to X supplies a right approximation C₀→X. Presenting its
conjugate supplies a left approximation. The first presentation makes
C₀→X a categorical cokernel in Ψ(C), hence in the abelian category
E=mod B, so it is surjective. For projective X it splits, forcing X∈C.
On the opposite side the dual presentation gives a categorical kernel
X→C⁰, hence an injection, which splits for injective X. Thus C contains
both projectives and injectives.

**Sufficiency.** Since B∈C, restricted contravariant Yoneda H is fully
faithful. Since DB∈C, its covariant counterpart K_X=Hom_B(X,−)|C is
fully faithful as well. These facts identify H_X*=K_X and K_X*=H_X,
compatibly with evaluation.

A right approximation q:C₀→X is surjective because C contains the
projectives. Choose a right approximation C₁→ker q. This gives

    C(−,C₁)→C(−,C₀)→H_X→0.

Dually, a left approximation is injective since C contains the injectives,
and approximating its cokernel gives a finite presentation of K_X. Hence
H_X∈Ψ(C).

Finally, dualizing a finite presentation of F* for F∈Ψ(C) gives

    0→F→C(−,C⁰)→C(−,C¹).

The last map comes from C⁰→C¹. Its kernel X exists in mod B, and
left exactness of Hom identifies F with H_X, proving essential surjectivity.

This is a direct proof. The finite-generator case agrees with the
Morita–Tachikawa reflexive equivalence
Hom_B(G,−):mod B≃ref End_B(G) for a generator-cogenerator G, checked
in Hanihara, *Reflexive modules and Auslander-type conditions*,
[arXiv:2412.19625v2](https://arxiv.org/abs/2412.19625v2), local
`references/items/arxiv/2412.19625v2/source/reflexive.tex`, lines 747–777,
especially the proposition labelled `mt`. No publication-novelty claim is made.

## An explicit Kronecker finiteness obstruction

Let k be infinite and B the path algebra of the two-arrow quiver a,b:1→2.
Use right modules as representations with maps from vertex 1 to vertex 2.
The indecomposable projectives and injectives are

    P₀=(0,k),       P₁=(k,k²),  a(v)=(v,0), b(v)=(0,v),
    I₀=(k,0),       I₁=(k²,k),  a(u,v)=u, b(u,v)=v.

Put G=P₀⊕P₁⊕I₀⊕I₁. For λ∈k let S_λ=(k,k), a=1, b=λ, and define

    U=add({G}∪{S_λ:λ∈k}).

Then U contains the least representative add G but is not contravariantly
finite, so its inclusion is not a representative of E=mod B. To see this,
take W=(k³,k²), with a(u,v,w)=(u,v) and b(u,v,w)=(v,w).
The arrow equations give

    Hom(S_λ,P₀)=Hom(S_λ,P₁)=0,
    Hom(I₀,W)=Hom(I₁,W)=0,
    Hom(S_λ,S_μ)=0 for λ≠μ,
    Hom(S_λ,W)≠0 for every λ.

A nonzero map in the last line has components 1↦(1,λ,λ²) and
1↦(1,λ). For Hom(I₁,W), let u,v be the first-component columns and w
the second component. The equations a(u)=w, b(u)=0, a(v)=0, b(v)=w
force u=(c,0,0), v=(0,0,d), and (c,0)=(0,d), hence zero. For I₀,
ker a∩ker b=0. The other vanishings follow directly from the two arrow
equations. These are symbolic checks, not a computational census.

Any U₀∈U is a summand of a finite sum of G and finitely many S_μ.
Choose λ outside that finite set. For any q:U₀→W every composite
S_λ→U₀→W is zero: maps through projective or other regular summands
vanish on the first leg, and those through injectives vanish on the second.
Yet Hom(S_λ,W)≠0. Thus q is not a right approximation.

For each finite F⊆k, however,

    U_F=add({G}∪{S_λ:λ∈F})

has a finite additive generator and is functorially finite by Hom-finiteness.
It belongs to P(E). Their directed union is U, which does not. Therefore
P(E) need not be upward closed among subcategories containing its least
member, and directed unions need not remain representatives. This proves
failure of the union formula for infinite joins; it does not decide whether
this family has an abstract supremum inside P(E).

## A second exact description: the class of a normal domain

Let R be a complete Noetherian normal local domain and E=ref R. Then

    P(E) = {nonzero full replete additive summand-closed C⊆E
            having weak kernels and weak cokernels}.     (2)

Indeed, the [normal-domain theorem](2026-09-23-223726-dimension-and-minima-over-complete-local-domains.md)
says add M is a representative for every nonzero M∈ref R. Its endomorphism
ring is finite over R. The maximum E has kernels and cokernels: module
kernels and reflexive hulls of module cokernels. Thus E is coherent, and
coherence descends to every representative, proving necessity in (2).
Conversely any nonzero C in (2) contains some nonzero M. Apply the
coherent-intermediate theorem to add M⊆C⊆ref R. This proves sufficiency.
In fact (2) requires neither completeness nor locality; those assumptions
give the Krull–Schmidt description that follows.

Writing I=ind(ref R), the finite representatives are exactly

    {nonempty finite subsets of I},

because every nonzero finite sum of reflexive modules already gives a
representative. The minimal members are all singletons, and every
representative contains one. A least member exists exactly when I has
one element, equivalently R is regular of dimension at most two, as
proved in the normal-domain note. If ref R has finite type with n
indecomposables, the entire poset is the Boolean lattice on n labels
with its empty subset removed. For n>1 it has n minimal members and
no least member. Abstract-equivalence orbits still need to be taken
to count distinct ring Morita classes.

The normal-domain input and duality convention were rechecked in
Iyama–Reiten, *Fomin-Zelevinsky mutation and tilting modules over Calabi-Yau
algebras*, arXiv:math/0605136v3, local `source/arxiv-source.tex`, lines
624–663, Proposition 2.4(2)(i),(3). The symmetric endomorphism-algebra
assertion identifies regular-algebra duality with R-duality here.

## The lower end: established cases and limits

| Completion or domain | Lower-end behavior |
| --- | --- |
| E≃ref A for finite-dimensional A | Finite least representative proj D; finite representatives classified above. |
| Infinite orthogonal semisimple category | E itself is its only compatible representative, hence an infinite least representative. |
| Finite-dimensional nilpotent k[t]-modules | P(E) is exactly the unbounded subsets of positive integers; no minimal element. |
| E=ref R for complete normal local R | Minimal members are exactly add M for indecomposable M; the finite-representative poset is all nonempty finite subsets. |
| The surface-order class of A₂ and A₃ | Distinct minimal representatives and no least one, in the broader R-linear setting. |

The second and third cases are in
[the categorical leastness note](2026-09-23-211850-least-categorical-representatives-and-algebra-minima.md).
For the third, S corresponds to add{k[t]/(t^s):s∈S}. Deleting any
element preserves unboundedness. The top is all positive integers.
Disjoint unbounded sets have no common lower representative, so this
particular poset is not a lattice.

The surface-order row uses
[the isolated surface orders](2026-09-24-083012-isolated-order-singularities-and-nonunique-minima.md).
These are Hom-finite over R, not over k; this does not establish the
same phenomenon in the field-Hom-finite domain. Minimality also holds
among general compatible categorical representatives, because a subcategory
of either finite projective category again has finite additive type and
is a corner-algebra representative.

Formally, P(E) has a least member exactly when the intersection of all
members is itself a representative. This is an equivalent-strength test,
not a general existence theorem. Compulsory simple Hom/Ext¹ support lies
in that intersection, but its sufficiency needs the additional hypotheses
already recorded. These examples also do not rule out other configurations,
such as a unique minimal member which is not least. A classification of all
possible P(E) remains unestablished.

## Canonical implications

Claim 40 records the poset and orbit formulation. Claim 81 records the
finite-subset description and the extra presentation condition for infinite
representatives. Claim 85 gains the coherent-subcategory classification for
normal-domain completions. New claim 94 records the module-category
classification and Kronecker obstruction. New deductions retain proved/agent status.
No manuscript is edited and no publication-priority status is asserted.
