# Boundedness controls relative injectives without a cogenerator

Date: 2026-09-17T14:19:51+09:00
Agent: /root
Status: proved/agent; proof checked by the constructing agent, not independently audited
Scope: finite right modules over Artin algebras over each fixed commutative artinian base R; in particular finite-dimensional algebras over each fixed field

## 1. A stronger consequence of BC than finite-count PIC

For a finite module M, let |M| denote the number of indecomposable
summand types. BC(A) asserts |M|<=|A| for every self-orthogonal
right A-module M, where |A| is the number of simple A-module types.

Let E be a full additive subcategory of mod-A closed under extensions
and summands, with its inherited exact structure. Write I(E) for its
Ext-injectives: J in E belongs to I(E) when Ext_A^1(E,J)=0.
An Ext-progenerator P means that the Ext-projectives are add(P) and
every X in E has an exact sequence 0->X'->P_0->X->0 with X' in E
and P_0 in add(P). Enough Ext-injectives means that every X in E
embeds in some J in I(E) with cokernel in E; it does not assume
that I(E) has a finite additive generator.

**Theorem.** Put Gamma=End_A(P). If BC(Gamma) holds, then

    number of indecomposable types in I(E) <= |P|.          (1)

No hypothesis of enough Ext-injectives is needed for (1). If E does
have enough Ext-injectives, it consequently has a finite Ext-injective
cogenerator I. Under universal BC one moreover has |I|=|P|.

Thus universal BC implies the affirmative answer, including the rank
equality, to the finite-cogenerator variant of PIC on the owner's
[question page](https://haruhisa-enomoto.github.io/questions/#self-orthogonal-modules-and-wakamatsu-tilting-modules).
No functorial-finiteness assumption is needed. This is a conditional
implication, not an unconditional solution of that question.

At universal scope over each fixed base, the resulting chain is

    BC
      => enough Ext-injectives plus an Ext-progenerator P
         always yield a finite Ext-injective cogenerator I with |I|=|P|
      => PIC
      => C.

The middle line denotes an assertion about every such subcategory over
every algebra, not a hypothesis on every module category at once.
It is equivalent to the conjunction of ordinary universal PIC and the
universal finite-cogenerator existence assertion (ENO-004). Neither its
reverse to BC nor PIC alone implying that existence assertion is proved.

There is also an exact converse formulation: **universal BC is equivalent
to (1) for every E with an Ext-progenerator**. It suffices to require (1)
for resolving subcategories, or just for E=^perp T with T self-orthogonal.
This formulation does not assume enough Ext-injectives.

## 2. The ordinary-module transfer

The functor

    F=Hom_A(P,-): E -> mod-Gamma

uses right Gamma-modules, with the action given by precomposition.
The Morita embedding theorem for exact categories gives full faithfulness,
exactness, and

    Ext_Gamma^i(FX,FY) = Ext_E^i(X,Y),   i>=0.             (2)

For clarity, (2) compares with intrinsic exact-category Ext. For a general
extension-closed E it does not compare higher ambient Ext_A with Ext_Gamma.
This distinction is essential because P need not be self-orthogonal
as an A-module.

Here is a direct verification of the part needed. Repeatedly taking
deflations from add(P) gives an E-projective resolution of X. Applying
F gives an ordinary projective Gamma-resolution of FX. Two terms of
that resolution establish full faithfulness by the usual presentation
argument; termwise full faithfulness then identifies its Hom complex
with the complex computing Ext_E(X,Y). All modules are finite over R.
No finite bound on the length of the resolution is used.

If J is injective in E, the functor Hom_E(-,J) is exact on conflations.
It follows that Ext_E^i(X,J)=0 for every X in E and every i>0.
For any finite list J_1,...,J_m of pairwise nonisomorphic indecomposable
Ext-injectives, put J=J_1 direct_sum ... direct_sum J_m. Equation (2)
then shows that FJ is an ordinary self-orthogonal Gamma-module.

Full faithfulness identifies endomorphism rings and reflects isomorphisms.
Since the ambient categories are Krull--Schmidt, the modules FJ_a are
indecomposable and pairwise nonisomorphic. Also F induces an equivalence
add(P) -> proj-Gamma. Therefore

    |FJ|=m,                 |Gamma|=|P|.                   (3)

Under BC(Gamma), (3) gives m<=|P|. If I(E) had more than |P| types,
one could select |P|+1 of them and contradict this bound. This proves
(1), including its finiteness assertion. Conversely any such finite
list of |P|+1 Ext-injectives is an explicit BC witness over End_A(P).
The argument requires no infinite direct sum in a finite-module category.

## 3. Enough injectives now gives a cogenerator and equality

Assume E has enough Ext-injectives. By (1), choose one representative
of each indecomposable Ext-injective type and form their finite sum I.
Then I(E)=add(I), and enough Ext-injectives makes I an Ext-injective
cogenerator. We already have |I|<=|P|.

For the reverse inequality, apply the dual argument using this finite I.
Put Delta=End_A(I). The exact contravariant embedding

    H=Hom_A(-,I): E -> Delta-mod

preserves intrinsic Ext with reversed arguments. The module H(P) is
self-orthogonal because P is projective in E, and |H(P)|=|P| whereas
|Delta|=|I|. BC for left Delta-modules therefore gives |P|<=|I|.
Universal BC includes Delta^op, so the reverse inequality is available
over the same base and |P|=|I| follows.

Equivalently, F(I) is a Wakamatsu tilting Gamma-module. Its
self-orthogonality is (2); applying F to an E-injective coresolution
of P supplies a proper add(FI)-coresolution of Gamma. Properness follows
from the injectivity of I in E and full faithfulness. Universal PIC,
already implied by BC, then gives the same equality. This also shows
why the intermediate universal assertion implies ordinary PIC: it
includes every E for which both finite generators already exist.

## 4. Recovering all of BC from the one-sided bound

Suppose (1) holds for all resolving subcategories of finite-module
categories. Given any finite self-orthogonal right A-module T, set

    E=^perp T={X : Ext_A^i(X,T)=0 for all i>0}.

This is resolving, has Ext-progenerator A, and contains T. Moreover
T is Ext-injective in E by definition. Applying (1) gives

    |T| <= number of indecomposable Ext-injectives in E <= |A|,

which is BC(A). The same proof works if the bound is assumed only for
these particular perpendicular categories. Together with Section 2
this proves all the stated universal equivalences.

For resolving E these equivalences hold already at fixed A. Indeed,
its Ext-progenerator is A, so Section 2 applies with End_A(A)=A.
Alternatively, closure under syzygies gives Ext_A^i(E,J)=0 for every
J in I(E) and i>0 by dimension shifting; hence finite sums of its
Ext-injectives are self-orthogonal as A-modules. Thus BC(A) is equivalent
to the bound |A| for relative injective types in every resolving E,
or just in every ^perp T with T self-orthogonal. The endomorphism-algebra
change is needed for the more general extension-closed formulation.

The count bound, rather than the mere existence of finitely many
injective types, is needed in this converse. Nor can one replace its
hypothesis by the finite-cogenerator variant of PIC: ^perp T need not
have enough Ext-injectives. That is the precise obstruction to using
the present argument to prove PIC=>BC.

## 5. Relation to the current implication search

This adds a universal implication to the existence part of the
owner's PIC variant, beyond the existing equality statement for two
already finite generators. It also gives a reusable finite witness
test: |P|+1 relative injectives violate ordinary BC over End(P).

It establishes no new reverse between C, PIC and BC. In particular,
the finite-pd and pd<=2 PIC implications from C remain open. The
finite-pd completion result of claim 173 does not supply enough
Ext-injectives in ^perp T for an arbitrary self-orthogonal T, so it
cannot remove the gap in Section 4.

The claim concerns one already finite projective side. It does not
settle finiteness of both relative families for arbitrary functorially
finite extension-closed subcategories when neither side has a known
finite generator. Those questions retain their separate ownership.

## 6. Source checks and novelty scope

The local catalog was checked before public discovery. These exact
primary passages were read in versioned source:

- Haruhisa Enomoto, *Classifying exact categories via Wakamatsu tilting*,
  [arXiv:1610.07589v3](https://arxiv.org/abs/1610.07589v3),
  `references/items/arxiv/1610.07589v3/source/arxiv-source.tex`,
  lines 287--318 (Morita embedding, full faithfulness and all-degree
  Ext preservation, proposition labelled `ff`), 419--448 (resolving
  image for idempotent-complete categories), and 708--724 (Wakamatsu
  tilting subcategory obtained from all injectives). The arXiv page
  confirms the exact version and author identity.
- Haruhisa Enomoto, *Maximal self-orthogonal modules and a new
  generalization of tilting modules*, arXiv:2301.13498v2,
  `references/items/arxiv/2301.13498v2/source/arxiv-source.tex`,
  lines 353--365 (Ext-progenerator and injective-cogenerator conventions),
  1021--1032 (PIC's exact-category equivalence), and 1062--1082
  (BC=>PIC via the two endomorphism sides).
- The author's [question page](https://haruhisa-enomoto.github.io/questions/),
  checked during this session, explicitly distinguishes having enough
  Ext-injectives from having a finite Ext-injective cogenerator and asks
  for the latter and the rank equality. Its optional functorial-finiteness
  hypothesis is not used in the conditional theorem here.

These are formal deductions from the checked Morita embedding and
boundedness, rather than a new embedding theorem. No exact source for
the entire displayed implication package was identified in the focused
search, but publication novelty has not been established. The underlying
finiteness conjecture is not resolved, and no numerical computation or
data output is involved.

## Canonical implications

Extend claim 19 with the BC-equivalent bound on relative injectives and
the implication to the finite-cogenerator version of PIC. Add the
intermediate universal assertion to the map and link the proof from
the ledger. ENO-004 remains open; its status record gains this conditional
answer by reference to the owning homological-implications claim. No new
thread, campaign, manuscript edit, or unconditional resolution is created.
