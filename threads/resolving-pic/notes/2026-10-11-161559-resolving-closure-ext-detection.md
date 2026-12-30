# Ext detection and the resolving-closure branch of ARC

Date: 2026-10-11T16:15:59+09:00
Agent: gpt-6-astra, pi session 01a129be-7945-76ea-8579-3efbe83a5d23

Status: proved/agent. The constructing-agent arguments below have not been
independently audited or owner-checked. No novelty claim is made. Resolving
PIC and the general common Frobenius assertion remain open.

The owner authorized a proof campaign on resolving PIC, allowing any of its
established equivalent formulations. This note removes a conjectural
hypothesis from one previously conditional consequence. It is not a proof of
counting. It also identifies why this improvement does not exclude goodness
for every nonprojective self-orthogonal generator.

## Conventions and input

A is an Artin algebra, modules are finite left modules, and subcategories are
full, additive and summand-closed. Write res M for the smallest resolving
subcategory containing M; in particular it contains all projectives. Exact
structures are inherited. An extension-and-summand generator G of C means
that every object of C is a summand of a module with a finite filtration by
objects in add G. A uniform bound on filtration length is not required here.

The input is Auslander--Reiten's filtration theorem: a contravariantly finite
resolving C has such a finite G, namely the sum of minimal right
C-approximations of the simple modules. Proposition 3.8 of *Applications of
contravariantly finite subcategories*, Adv. Math. 86 (1991), 111--152,
DOI 10.1016/0001-8708(91)90037-8, is already source-matched in the
[original approximation note](../../homological-counterexample-structure/notes/2026-10-08-193856-resolving-approximations-and-injectives.md#finite-injective-cogenerators).

## A finite generator detects projective dimension

**Lemma.** Let C be resolving, let G be an extension-and-summand generator
of C, and let M belong to C. For every integer d >= 0,

```text
pd_A M <= d  iff  Ext_A^i(M,G)=0 for every i>d.                 (1)
```

**Proof.** The forward implication is immediate. For the reverse, the class
of N with Ext_A^i(M,N)=0 for all i>d is closed under extensions, finite sums
and summands, by the long exact Ext sequence. Thus it contains all of C.

All projective syzygies of M lie in C. In particular,
Ext_A^{d+1}(M,Omega^{d+1}M)=0. Dimension shifting in the first variable
identifies this group with Ext_A^1(Omega^d M,Omega^{d+1}M). Hence

```text
0 -> Omega^{d+1}M -> P_d -> Omega^d M -> 0
```

splits. It follows that Omega^d M is projective, and pd_A M <= d. QED.

The same proof works intrinsically in an exact category with enough
projectives. There is a dual assertion for injective dimension. In particular,
in such a finitely extension-generated category, pointwise eventual vanishing
Ext^{>>0}(M,N)=0 for every N already implies a uniform bound, by testing N=G.
This must not be used unless pointwise eventual vanishing is established.

## Generalized ARC for an approximation-finite resolving closure

**Theorem.** Suppose res M is contravariantly finite. For every r >= 0,

```text
Ext_A^i(M,M direct-sum A)=0 for all i>r  implies  pd_A M <= r.  (2)
```

In particular, ordinary ARC holds under contravariant finiteness of res M,
without resolving PIC or the common Frobenius assertion.

**Proof.** Put

```text
V = {N in mod A : Ext_A^i(M,N)=0 for all sufficiently large i}.
```

The bound in this definition may depend on N. The hypothesis puts A and M
in V. The long exact sequence in the second variable shows that V is closed
under extensions, summands and kernels of epimorphisms. For the last assertion,
if 0 -> K -> Y -> Z -> 0 is exact with Y,Z in V, use

```text
Ext_A^{i-1}(M,Z) -> Ext_A^i(M,K) -> Ext_A^i(M,Y).
```

Thus V is resolving and contains res M. Choose a finite extension-and-summand
generator G of res M. Since G belongs to V, (1) shows that pd_A M is finite.

To recover the stated bound r rather than an unspecified finite bound, recall
that a nonzero module of finite projective dimension d over an Artin algebra
satisfies Ext_A^d(M,A) != 0. Here is the needed elementary argument for d>0.
Choose a minimal projective resolution with final nonzero term P_d. The image
of P_d -> P_{d-1} lies in rad P_{d-1}. Consequently every map P_d -> A
factoring through P_{d-1} has image in rad A. A projection P_d -> Q onto an
indecomposable projective summand, followed by a split embedding Q -> A,
has image not contained in rad A. Its Ext class is therefore nonzero.
The hypothesis Ext_A^{>r}(M,A)=0 gives d<=r. The cases d=0 and M=0 are
immediate. QED.

**Consequences.**

- A nonprojective ARC witness M necessarily has res M not contravariantly
  finite. This conclusion is unconditional, unlike its original conditional
  presentation in this thread.
- For self-injective A, a self-orthogonal M with contravariantly finite res M
  is projective.
- If Ext_A^{>0}(DA,A)=0 and res(DA) is contravariantly finite, A is
  self-injective: apply (2) to DA, which is self-orthogonal because it is
  injective. Thus the res(DA) branch of restricted Tachikawa I is also
  unconditional.

These statements do not establish the corresponding conclusions with only
contravariant finiteness of ^perp(A direct-sum M), or of ^perp A.

## The exact category attached to a self-orthogonal generator

The following sharpens the obstruction in the ordinary ARC case.

**Proposition.** Let T be a finite self-orthogonal generator, meaning
A belongs to add T and Ext_A^{>0}(T,T)=0. Set C=res T. Then:

1. C is exactly the class of modules having a finite add T-coresolution;
   these coresolutions have all their cosyzygies in C.
2. C has projectives add A and injective cogenerator T. Every object has
   finite intrinsic injective dimension.
3. If M is a nonprojective summand of T, then for all n>=1,

```text
id_C(Omega_A^n M) = n.                                      (3)
```

Consequently C has unbounded finite injective dimensions and is not
contravariantly finite. Over a field it is not dualizing and does not have
weak kernels, by the established enough-injectives criterion.

**Proof of (1)--(2).** A self-orthogonal generator is Wakamatsu tilting by
the trivial add T-coresolution of A. Let X_T be its proper T-coresolution
category. It is resolving, contains T, and has injective cogenerator T.
These standard properties are explicitly stated in Enomoto,
*Maximal self-orthogonal modules and a new generalization of tilting modules*,
arXiv:2301.13498v2, source
`references/items/arxiv/2301.13498v2/source/arxiv-source.tex`, lines 391--449
(the source uses right modules; the assertion is side-neutral after reversal).

Inside X_T the finite-injective-dimension objects form a resolving
subcategory: they are closed under extensions, summands and kernels of
deflations by the long exact Ext sequence, and contain the projectives
because A belongs to add T. Hence they contain res T. Conversely, a finite
T-coresolution expresses its starting object by iterated kernels of
surjections between objects built from add T, so it belongs to res T.
Thus these two categories agree. This also puts all finite coresolution
cosyzygies in C. Every injective in C splits its inflation into add T, proving
that its injectives are exactly add T. Resolvingness gives proj C=proj A.

**Proof of (3).** First, M has infinite projective dimension. Otherwise the
last-Ext argument used above, together with Ext_A^{>0}(M,A)=0, would make M
projective. The first n steps of a projective resolution give a length-n
injective coresolution in C of Omega^n M, since its remaining terms are
projectives and M, all in add T. Hence id_C(Omega^n M)<=n.

The class of that projective-resolution segment is nonzero in
Ext_A^n(M,Omega^n M): by dimension shifting it is the class of
0 -> Omega^n M -> P_{n-1} -> Omega^{n-1} M -> 0, which cannot split since
pd_A M is infinite. Ambient Ext agrees with intrinsic Ext in C because C is
resolving. This proves the reverse inequality.

If C had a finite extension-and-summand generator G, its finite intrinsic
injective dimension would bound those of all objects of C. Equation (3)
excludes this. The approximation theorem therefore rules out contravariant
finiteness. For the field-based coherence conclusion, C has a finite
projective generator and enough injectives; claim 8 applies. QED.

The unbounded finite-dimension mechanism is parallel to the dual of the
finite-pd obstruction in claim 12. The present argument identifies its
canonical category explicitly and extracts the unconditional ARC consequence.

## Why this still does not prove the common Frobenius assertion

Suppose T is a nonprojective *good* Wakamatsu generator, and (C,V) is any
complete hereditary cotorsion pair with core add T. Then res T is contained
in C, but need not equal C. The preceding proposition only excludes
approximation finiteness of the smaller res T.

More precisely, let G be any finite extension-and-summand generator of C.
Then

```text
Ext_A^i(T,G) != 0 for arbitrarily large i,                    (4)
Ext_A^{>0}(G,T)=0.
```

The second assertion is relative injectivity of T. If (4) failed, (1) would
make T finite-pd; self-orthogonality and A in add T would then make T
projective, a contradiction. In contrast, Ext_A^{>>0}(T,N)=0 for each
N in res T by the resolving-class argument used in (2). Thus every such G
lies outside res T and has infinite intrinsic injective dimension in C.

In fact res T is exactly the finite-injective-dimension part of C: repeat
the proof of (1) inside C. Therefore a hypothetical nonprojective good
Wakamatsu generator requires its complete-pair realization to contain
infinite-injective-dimension objects, beyond the canonical finite-coresolution
category. Nothing proved here excludes them.

The missing Frobenius step is not finite generation itself. It is deriving
Ext_A^{>>0}(T,G)=0 from the available opposite-direction vanishing and the
complete-pair hypotheses. No such derivation is established. General PIC
also includes the noncomparable projective/injective case, so even a solution
of this Frobenius step would not by itself settle counting.

## Boundary of the initial almost-split approach

Almost-split sequences biject nonprojective and noninjective indecomposables,
but cancelling infinite sets does not compare their finite complements.
A proposed finite-mesh repair would be invalid if it asserted that all exact
Grothendieck relations are finite sums of almost-split relations.

There is a precise existing obstruction: Enomoto, *Relations for Grothendieck
groups and representation-finiteness*, arXiv:1806.07650v1, theorem labelled
`artinmain`, source lines 667--679, says for a contravariantly finite resolving
subcategory over an Artin algebra that AR=Ex, even after tensoring with Q,
is equivalent to finite representation type. The inspected statement has
exactly this scope. Approximation finiteness alone therefore does not supply
that proposed cancellation step. This rules out that particular repair,
not all possible almost-split arguments.

## Canonical implications

- Record the new owner-authorized full-resolution proof campaign, with PIC
  still open.
- Upgrade the res M branch of restricted ARC, and the res(DA) branch of
  restricted Tachikawa I, from conditional consequences to unconditional
  proved/agent results. Retain the perpendicular-category branches as
  conditional/open.
- Record generalized ARC under approximation finiteness of res M and the
  explicit finite-coresolution obstruction. Do not infer that a nonprojective
  self-orthogonal generator cannot be good: goodness may use a larger C.
