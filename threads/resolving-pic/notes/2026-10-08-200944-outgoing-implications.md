# Outgoing implications of resolving PIC

Date: 2026-10-08T20:09:44+09:00
Agent: /root

Status: proved/agent implication theorems, not independently audited or
owner-checked. Resolving PIC is an assumption, not a theorem established
here. No novelty or strictness claim is made.

The owner requested natural consequences, beyond the equivalent good
Wakamatsu rank formulation. The following consequences retain explicit
approximation hypotheses. They do not initiate separate conjecture campaigns.

## Conventions

A is an Artin algebra; modules are finite left modules. Write s(A) for the
number of simple types and |U| for the number of nonisomorphic indecomposable
summands. Define ^perp U by Ext_A^{>0}(X,U)=0. Let res U be the smallest
full additive summand-closed resolving subcategory containing U, hence also
containing every projective. Self-orthogonality means Ext_A^{>0}(U,U)=0.
Exact structures are inherited.

## Boundedness with resolving approximations

**Proposition.** Assume resolving PIC for A. If U is self-orthogonal and
there is a contravariantly finite resolving X with U in X subseteq ^perp U,
then |U|≤s(A). In particular this holds if either res U or ^perp U is
contravariantly finite.

**Proof.** U is relatively injective in X. Write Inj(X)=add I using
resolving-pic:2. PIC gives |I|=s(A), and add U subseteq add I gives the
bound. For the special cases, ^perp U is resolving and contains U, so
res U subseteq ^perp U. Either chosen category satisfies the hypothesis.
QED.

There is an unconditional completion in this proof: U belongs to add I
where I is good Wakamatsu tilting, by the complete cotorsion pair
(X,X^perp) and resolving-pic:3. PIC supplies the rank bound, not the
existence of this completion. The two approximation conditions are
alternatives; no implication between their finiteness assertions is used.

## Auslander–Reiten and Tachikawa restrictions

**Corollary.** Assume resolving PIC for A. If
Ext_A^{>0}(M,M⊕A)=0 and either res M or ^perp(A⊕M) is contravariantly
finite, then M is projective.

**Proof.** U=A⊕M is self-orthogonal, and res U=res M. The preceding
bound gives |A⊕M|≤s(A). A already contains all s(A) projective types,
so every summand of M is projective. QED.

This is an approximation restriction of homological ARC, not unrestricted
ARC. Contrapositively, assuming resolving PIC, a nonprojective ARC witness
forces both res M and ^perp(A⊕M) to fail contravariant finiteness, hence
also functorial finiteness.

If A is self-injective, Ext_A^{>0}(M,A)=0 is automatic and
^perp(A⊕M)=^perp M. Thus the same argument gives a Tachikawa II restriction:
self-orthogonal M with res M or ^perp M contravariantly finite is projective.

## Frobenius categories and weak Gorensteinness

**Proposition.** Assume resolving PIC for A. A contravariantly finite
resolving X is Frobenius if Proj(X) and Inj(X) are comparable by inclusion.
In particular, if X subseteq ^perp A, then X is Frobenius with
projective-injectives proj A, and X subseteq Gproj A.

**Proof.** Both classes have s(A) indecomposable types and are additive and
summand-closed, so either inclusion is equality. Enough projectives and
injectives then give the Frobenius property.

If X subseteq ^perp A, every ambient projective is relatively injective,
so this case applies. For M in X, splice an ambient projective resolution
(whose syzygies stay in X) to successive relative injective embeddings
into proj A (whose cokernels stay in X). The doubly infinite complex is
exact, and all its cycles belong to ^perp A. Applying Hom_A(-,A) remains
exact. It is therefore a totally acyclic complex of finite projectives
with M as a cycle, proving M is Gorenstein-projective. QED.

Taking X=^perp A gives a natural algebra-level consequence:

> If the semi-Gorenstein-projective modules are contravariantly finite,
> then A is left weakly Gorenstein.

Semi-Gorenstein-projective means Ext_A^{>0}(M,A)=0; left weakly Gorenstein
means ^perp A=Gproj A. The inclusion Gproj A subseteq ^perp A always
holds, so the proposition gives equality.

Under the same approximation hypothesis, A also satisfies the left
Nunke/strong Nakayama assertion: Ext_A^i(M,A)=0 for every i≥0 implies M=0.
Indeed M is then Gorenstein-projective, hence embeds into a finite
projective. Hom_A(M,A)=0 rules out any nonzero map to a finite projective,
forcing M=0.

This does not assert finite self-injective dimension or left-right symmetry.
Contravariant finiteness of Gproj A alone is not the hypothesis: ^perp A
can be strictly larger. For a general Frobenius X above, X need not equal
Gproj A; equality was obtained specifically when X=^perp A.

## Summand rigidity and restricted maximality

Assume resolving PIC for A. If U,V are good Wakamatsu tilting and
add U subseteq add V, then add U=add V, since both have exactly s(A)
types. Thus the good modules form an antichain under proper additive
inclusion. This is rigidity inside the good class, not maximal
self-orthogonality against arbitrary modules.

If T is good, T⊕M is self-orthogonal, and either res(T⊕M) or ^perp(T⊕M)
is contravariantly finite, the boundedness proposition gives
|T⊕M|≤s(A)=|T|. Hence M belongs to add T. This is an approximation
restriction of maximal self-orthogonality.

Two extreme consequences are concrete: a good Wakamatsu tilting generator
is projective, and a good Wakamatsu tilting projective module is a generator.
Both follow because s(A) projective types exhaust the permitted count.
In the latter case its endomorphism algebra is Morita equivalent to A.
This does not prove that finite-pd good Wakamatsu modules are tilting:
the numerical equality does not itself supply a finite coresolution.

## Literature and scope

The unrestricted Boundedness, PIC, maximal self-orthogonal and ARC statements
are recorded in Haruhisa Enomoto, *Maximal self-orthogonal modules and a new
generalization of tilting modules*, https://arxiv.org/abs/2301.13498v2,
local `references/items/arxiv/2301.13498v2/source/arxiv-source.tex`,
TeX lines 992–1018. The source uses right modules; here the left-module
versions are used. Credit is for the named conjectures, not for the present
approximation-restricted implication package. Historical openness language
in that source is not used as a present status claim.

Ringel–Zhang, *Gorenstein-projective and semi-Gorenstein-projective modules*,
https://arxiv.org/abs/1808.01809v4, local
`references/items/arxiv/1808.01809v4/source/arxiv-source.tex`, lines 119–158,
supplies the complete-resolution definition and weak Gorenstein terminology.
The argument above constructs the complete resolution directly.

Catalog lookup preceded focused public searches about these approximation
restrictions. No exact general settlement was identified in that bounded
search. No exhaustive forward-citation audit or claim of open-problem
priority is made. These are conditional consequences, not claims that every
displayed restriction is a newly proposed or previously unresolved conjecture.

No implication to unrestricted ARC, Boundedness, WTC, Gorenstein symmetry
or the general stable-equivalence counting conjecture is established here.
The last is an incoming implication in the previous note, not an outgoing one.

## Canonical implications

Add the boundedness and Frobenius implication mechanisms to this thread's
catalog, and record their ARC/Tachikawa, weak Gorenstein, Nunke and summand
rigidity consequences in its theory map with their approximation hypotheses.
Resolving PIC remains unresolved.
