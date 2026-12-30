# ENO-004: resolving realization and finite-generation obstructions

Date: 2026-10-08T23:02:44+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked

The owner selected ENO-004 for a directed attack, using construction ideas
without reusing OpenAI's algebras. This note gives a sufficient construction
criterion and positive boundaries. It does not settle unrestricted ENO-004.
No new durable thread or full-resolution campaign is started.

Work with finite left modules over an Artin algebra A. All subcategories
are full, additive and summand-closed; exact structures are inherited.
For a collection G, res G denotes the smallest resolving subcategory
containing it, including proj A. Perpendiculars use all positive Ext degrees.

## 1. A closure lemma

Let E be extension- and summand-closed and let J be an additive,
summand-closed collection of relative injectives in E. The objects X
admitting an exact sequence

    0 -> X -> J_X -> X' -> 0,  J_X in J, X' in E,

form an extension- and summand-closed subcategory of E. There is no
finite-generation assumption on J; every J_X is a finite module.

For extension closure, push out 0->X->Y->Z->0 along X->J_X.
The resulting extension of Z by J_X splits. Compose the resulting
embedding Y->J_X direct_sum Z with the embedding of Z into J_Z.
Its cokernel is an extension of X' and Z', hence is in E.
For summand closure, if X direct_sum Z embeds in J with cokernel C,
the cokernel of X->J is an extension of C by Z and is in E.

We also use the standard explicit description

    res G = add Filt{A, Omega^n G : G in G, n>=0}.          (1)

Here Filt allows finite filtrations and add allows finite sums and summands.
The right side is closed under syzygies by the horseshoe construction.
For an epimorphism X->Y between its objects, pull back a projective
epimorphism P->Y. Its kernel K satisfies
0->Omega Y->K direct_sum P->X->0. Extension and summand closure put
K in the right side, proving (1).

## 2. A self-orthogonal family automatically supplies enough injectives

**Theorem.** Suppose W is an additive summand-closed subcategory of
mod A containing A and satisfying Ext_A^{>0}(W,W)=0. Then

    E=res W
    Proj(E)=proj A,
    Inj(E)=W,

and E has enough injectives. Consequently E has a finite injective
cogenerator if and only if W has finitely many indecomposable types.

**Proof.** The resolving category ^perp W contains W and the projectives,
so E is contained in ^perp W. Hence every member of W is injective in E.
Each W in W has its identity as an injective embedding. For n>=1,
the projective-cover sequence

    0 -> Omega^n W -> P -> Omega^(n-1) W -> 0

is an injective embedding in E because P belongs to W. Apply the closure
lemma and (1): every object of E embeds in a member of W with cokernel
in E. If an object is injective in E, that embedding splits, placing it
in W. Projectivity is detected by splitting a projective cover in the
resolving category. Finally Krull--Schmidt identifies finite cogeneration
with a finite additive generator of W. QED.

In particular it suffices to find one algebra A and pairwise
nonisomorphic indecomposable nonprojectives M_1,M_2,... satisfying

    Ext_A^r(M_i,M_j)=0,  Ext_A^r(M_i,A)=0
    for every i,j and r>0.                               (2)

Take W=add({A} union {M_i}). Enough injectives is then automatic,
with no approximation-finiteness or additional coresolution construction.
For selfinjective A the second condition in (2) is automatic. Thus,
at fixed selfinjective A, an infinite all-degree self-orthogonal family
exists if and only if some resolving subcategory with enough injectives
has infinitely many indecomposable injectives. The reverse uses dimension
shifting in a resolving category to show its injectives are mutually
orthogonal in every positive ambient degree.

This is a sufficient route to the general target, not a reduction of
all ENO-004 counterexamples to selfinjective algebras.

The source antecedent is Enomoto, *Classifying exact categories via
Wakamatsu tilting*, arXiv:1610.07589v3, local source
`references/items/arxiv/1610.07589v3/source/arxiv-source.tex`, lines
633--707, Definition `xxxww` and Proposition `xxww`. It constructs the
larger category X_W of modules with proper W-coresolutions. The proof
above specifies the smaller resolving closure and its exact injectives.
No novelty claim is made.

## 3. Finite resolving generation cannot produce a counterexample

**Theorem.** If E=res G for one finite A-module G and E has enough
relative injectives, then E has a finite injective cogenerator.

**Proof.** Choose sequences

    0 -> A -> I_A -> C_A -> 0,
    0 -> G -> I_G -> C_G -> 0

inside E, with I_A,I_G injective there. Set I=I_A direct_sum I_G.
Every finite projective P embeds in a finite sum of I_A with cokernel
in E: restrict the embedding of A^r to a projective summand P; the
cokernel is an extension of C_A^r by the complementary projective.
For n>=1, compose Omega^n G->P with such an embedding of P.
Its cokernel is an extension of the cokernel of P->I_A^r by
Omega^(n-1)G, hence belongs to E. Thus A,G and all positive syzygies
of G admit injective embeddings into add I. The closure lemma and
(1) give the result. QED.

More generally, after fixing an embedding A->I_A as above, every
syzygy of an object of E embeds in add I_A with cokernel in E.
Consequently every relative injective which is such a syzygy belongs
to add I_A. Infinitely many relative injectives must occur outside
this finite list; they cannot be obtained merely by taking more syzygies.

## 4. The functorially finite subquestion is affirmative

In the original ENO-004 setting let E be extension- and summand-closed,
with a finite Ext-progenerator P and enough Ext-injectives. If E is
contravariantly finite in its ambient finite-module category, it has a
finite Ext-injective cogenerator. In particular the functorially finite
subquestion has an affirmative answer, over Artin algebras.

Indeed right E-approximations of ambient kernels supply weak kernels in E.
The exact Morita embedding Hom(P,-) identifies E with a resolving
subcategory X over End(P)^op and transports weak kernels and enough
injectives. The approximation lemma in
[resolving-pic's enough-injectives note](../../resolving-pic/notes/2026-10-08-211549-enough-injectives-and-weak-kernels.md)
makes X contravariantly finite. The finite-cogenerator construction in
[the resolving-approximation note](../../homological-counterexample-structure/notes/2026-10-08-193856-resolving-approximations-and-injectives.md)
then applies and transports back to E. These are existing agent arguments;
this deduction does not claim a fresh independent audit of them.

## 5. Constraints on the infinite-family route

Over a selfinjective algebra two distinct syzygy shifts of one nonzero
stable object cannot belong to an all-degree self-orthogonal family.
For a>b,

    Ext_A^(a-b)(Omega^b M,Omega^a M)
      = stableEnd_A(Omega^a M) != 0.

Thus the family must meet infinitely many syzygy orbits. Over an
algebraically closed field its dimensions must also be unbounded: a rigid
module has an open orbit in its module variety, and finitely many
irreducible components give finitely many rigid orbits per dimension vector.

If modules T_i satisfy Hom(T_i,T_j)=delta_ij k, have finite projective
dimension, and are mutually self-orthogonal in all positive degrees,
there can be at most s(A) of them. For any finite subfamily, pair their
projective-resolution classes in K_0(proj A) with the T_j by the Euler
pairing. Its matrix is the identity, making those classes independent
in the rank-s(A) group. This argument does not assume finite global
dimension of A. A uniform construction retaining this Hom pattern must
therefore give infinite projective dimension to all but finitely many outputs.

The existing 21-dimensional rigid-semibrick family fails (2) in degree
two, and the Xi family fails already in ordinary Ext-one (indeed in
every positive degree). Their known statements are used here without
re-auditing their proofs. An Ext-one or singular-category construction
alone is insufficient.

## Canonical implications

ENO-004 remains open in general. Record its affirmative approximation
subquestion, the finite-resolving-generation theorem, and the explicit
family-to-category construction. The owner's active directed attack is
to construct an infinite family satisfying (2), using a new ordinary
algebra rather than the OpenAI source algebras. The separate
[four-vertex construction](2026-10-08-230244-four-vertex-sl2-ext-family.md)
supplies uniform input but still has a third self-extension.
