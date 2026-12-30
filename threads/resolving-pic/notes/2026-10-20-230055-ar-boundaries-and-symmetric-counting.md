# AR boundaries, symmetric counting, and the distinction from dualizingness

Date: 2026-10-20T23:00:55+09:00
Agent: /root

Status: proved/agent for the arguments below; not independently audited or
owner-checked. General resolving PIC and counting under the AR-only
hypothesis remain open. No novelty claim is made.

## Scope and conventions

The owner requested on 2026-10-20, after discussing counting with AR
conflations: "Okay attack using AR conflations and AR theories".

We work over an arbitrary field k with finite-dimensional algebras and finite
left modules. Subcategories are full, additive, isomorphism-closed and
summand-closed, with inherited exact structures. Intrinsic exact categories
are skeletally small, Hom-finite, k-linear and idempotent complete.
Generators and cogenerators are exact: their covers and envelopes are
deflations and inflations. Counts refer to indecomposable isomorphism types.

Having AR conflations means existence ending at every indecomposable
nonprojective and starting at every indecomposable noninjective. It does
not require a right almost-split morphism to a projective or a left
almost-split morphism from an injective. Those additional boundary
morphisms are central below.

## Boundary morphisms characterize dualizingness

**Theorem.** Let E have a finite exact projective generator P and enough
injectives. Then the following are equivalent:

1. E is a dualizing k-variety.
2. Every indecomposable summand of basic P admits a right almost-split
   morphism in E.

If a finite exact injective cogenerator I is also fixed, these conditions
are equivalent to every indecomposable summand of basic I admitting a
left almost-split morphism. No AR-conflation assumption is needed.

**Proof.** Set A=End_E(P)^op. The exact Morita embedding identifies E
with a resolving C in mod A. This preserves the relevant morphisms, and
the summands of P become all indecomposable ambient projectives.

For an indecomposable projective Q, a morphism X→Q is not a retraction
if and only if its image lies in rad Q: an epimorphism to Q splits, and
every proper submodule of Q lies in its unique maximal submodule.
Consequently, a right almost-split map C_Q→Q is exactly the composite
of a right C-approximation C_Q→rad Q with the inclusion rad Q→Q.
Right minimality can be imposed but is not required for this equivalence.
For rad Q=0 the zero map has the required property.

Thus (2) supplies a right C-approximation of each rad Q. Since C has
enough injectives, the
[syzygy descent lemma](2026-10-08-211549-enough-injectives-and-weak-kernels.md#the-approximation-lemma)
transfers a right approximation of ΩN to one of N. Apply it to each
simple top Q/rad Q. Every simple A-module therefore has a right
C-approximation. The resolving approximation theorem of Auslander–Reiten
then gives contravariant finiteness of C. The
[intrinsic criterion](2026-10-08-201702-dualizing-exact-equivalences.md)
gives (1).

Conversely, dualizingness gives contravariant finiteness of the Morita
image C. Approximate rad Q and compose with its inclusion, as above.
The dual statement follows by applying this argument to E^op. QED.

In particular, under the generator hypotheses, the difference between
dualizingness and the existence of AR conflations can be located at the
finitely many projective or injective boundary objects. This is stronger
than simply observing that the stable categories are dualizing.

## Resolving categories over symmetric algebras

Write Ω for minimal ambient syzygy, and Ω^(-1) for minimal cosyzygy.
Over a self-injective algebra these induce inverse equivalences of the
stable module category. Let ν=D Hom_A(-,A) be the Nakayama equivalence.
The ambient AR translation satisfies τ=Ω²ν.

**Theorem.** Let A be self-injective and C resolving, and suppose
ν(C)⊆C. If C has AR conflations in both directions, then C is
Frobenius with projective-injectives exactly proj A.

In particular, for a symmetric A and a resolving C,

```text
C has AR conflations in both directions
iff C is closed under ambient cosyzygies
iff C is Frobenius with projective-injectives proj A.
```

No approximation-finiteness or finite-type assumption is used.

**Proof of the general implication.** The relative projectives of C are
exactly proj A: ambient projective covers have kernels in C, and split
whenever their targets are relatively projective.

For each nonprojective indecomposable Z in C, the ambient AR sequence

```text
0 → τ_A Z → B_Z → Z → 0
```

lies in C. Indeed τ_A Z=Ω²νZ belongs to C, and extension closure supplies
B_Z. Its almost-split properties remain valid on restriction to C.
Uniqueness therefore identifies every AR sequence in C ending at Z
with this ambient sequence.

Now take any nonprojective indecomposable X in C. Its minimal syzygy
ΩX is indecomposable and is not relatively injective, since

```text
0 → ΩX → Q_X → X → 0
```

is a nonsplit conflation in C. An AR sequence in C starting at ΩX
therefore exists; write its last term as Z. The preceding identification
gives, in the ambient stable category,

```text
ΩX ≅ τ_A Z ≅ Ω²νZ,    hence    Ω^(-1)X ≅ νZ.
```

Since νZ belongs to C and C contains projectives and is summand-closed,
the minimal cosyzygy Ω^(-1)X belongs to C. Stable isomorphism suffices
here: projective-free representatives over a self-injective Artin algebra
are isomorphic if they are stably isomorphic.

Thus C is also closed under cosyzygies. Ambient injective embeddings have
terms in proj A and cokernels in C. They supply enough relative injectives;
any relative injective splits off its ambient injective envelope and
hence is projective. This proves the Frobenius assertion.

For symmetric A, ν is naturally isomorphic to the identity. Conversely,
if C is closed under both syzygies and cosyzygies, then τ_A=Ω² and
τ_A^(-1)=Ω^(-2) preserve C. Ambient AR sequences in both directions
restrict to C. The equivalence with the specified Frobenius property
also follows from ambient injective embeddings, or from stable
cosyzygy uniqueness. QED.

The formula τ=Ω²ν can be obtained directly from DTr: apply the exact
equivalence ν to a minimal projective presentation of Z. The kernel
of νQ_1→νQ_0 is both DTr Z and the second syzygy of νZ.
This avoids any algebraic-closure assumption.

**Consequences.**

- Resolving PIC holds for every finite-dimensional symmetric algebra:
  a contravariantly finite resolving C is functorially finite and has
  AR sequences, so its relative injectives are exactly proj A.
- Using the existing core/good-Wakamatsu equivalence, every good
  Wakamatsu module over a symmetric algebra is a projective generator.
- Intrinsically, an E with AR conflations and an exact progenerator P
  is Frobenius whenever End_E(P) is symmetric. The dual statement holds
  when End_E(I) is symmetric.
- These assertions do not apply to every exact category embedded in
  modules over a symmetric algebra. The embedding must be resolving,
  or coresolving in the dual argument; the arbitrary embedding of the
  unrestricted counting counterexample does not have that property
  on its projective-generator side.

## The known symmetric witness misses a specific AR sequence

Let A be symmetric, and N a nonprojective indecomposable summand of a
self-orthogonal module M. Put G=A⊕M and E=G^perp. The
[recorded unrestricted counterexample construction](../../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md#counting-and-relative-category-consequences)
gives projectives add G and injectives add A in E.

**Proposition.** E has ambient left AR sequences at all its noninjective
indecomposables, but no right AR sequence ending at Ω^(-1)N.

**Proof.** E is coresolving, so Ω^(-2) preserves it. Since the ambient
inverse translation is Ω^(-2), ambient AR sequences starting in E
remain in E.

Set X=Ω^(-1)N. Dimension shifting puts X in E, and

```text
Ext_A^1(X,N) ≅ stable End_A(N) ≠ 0
```

shows that X is not relatively projective. If an AR sequence L→B→X
existed in E, it would be the ambient AR sequence starting at L, by
the preceding inheritance and uniqueness. Therefore
L≅Ω²X≅ΩN stably. But

```text
Ext_A^1(N,ΩN) ≅ stable End_A(N) ≠ 0,
```

so ΩN does not belong to E. Adding projective summands does not alter
this Ext obstruction. This is a contradiction. QED.

Thus the standard witness is excluded by an explicit missing almost-split
sequence, not merely by failure to verify an extra hypothesis.

## AR conflations do not force dualizingness even with P and I

Over any field let

```text
R = k[x,y]/(x²,y²),       M = R/(x),
C = add Filt{R,M}.
```

Here Filt means modules with a finite filtration whose factors are R or M;
there is no fixed bound on the filtration length. This is the category
already used in the
[tensor-product obstruction](2026-10-11-171536-tensor-power-rank-and-approximation-obstruction.md#an-explicit-failure-of-the-natural-tensor-category).
The new observation is its full AR theory and the absence of its boundary
almost-split maps.

The algebra R is symmetric: the coefficient-of-xy functional gives a
nondegenerate symmetric associative pairing. The sequence

```text
0 → M --x→ R → M → 0
```

is exact, where the first map sends the class of r to xr. Thus M is
both a syzygy and a cosyzygy of itself. The horseshoe and dual horseshoe
constructions show that C is closed under both operations. Closure
passes to summands, using the stable syzygy and cosyzygy equivalences.
Hence C is resolving and coresolving, with P=I=R, and ambient AR
sequences restrict in both directions.

Nevertheless C is not contravariantly finite. For completeness, the
previous symbolic obstruction is as follows. Put B=k[y]/(y²). Both R
and M are free on restriction to B. Extensions and direct summands of
finite free B-modules remain free, so every object of C has even
k-dimension.

If an odd-dimensional R-module V had a right C-approximation, choose
a minimal one E_V→V. It is surjective because R belongs to C.
Wakamatsu's lemma puts its kernel K in C^perp_1. The periodic
projective resolution of M gives

```text
Ext_R^1(M,K) = ker(x:K→K)/xK = 0.
```

Consequently dim K=2 dim xK is even, while dim E_V is even. This
contradicts dim E_V=dim K+dim V. In particular, neither k nor rad R
has a right C-approximation. Dualizingness fails by the intrinsic
Morita-image criterion.

Moreover, a right almost-split morphism in C ending at R would give
a right C-approximation of rad R, by the boundary theorem. No such
morphism exists. Since R is commutative and D(M)≅M, vector-space
duality preserves C; it also follows that no left almost-split
morphism in C starts at R.

Thus C is Hom-finite and Krull–Schmidt, has finite exact P and I and
AR conflations, but is not dualizing. It satisfies |P|=|I|=1 and is
not a counterexample to counting. No numerical computation is used.

## Higher terms of the boundary resolutions

The boundary criterion gives the missing finite set of morphisms. Their
minimal weak kernels carry additional information.

**Theorem.** Let E be dualizing with finite exact generators P,I.
For each indecomposable projective Q its minimal sink resolution has form

```text
… → I_3 → I_2 → E_1 → Q,
```

where I_j belongs to add I for every j≥2. Dually, each indecomposable
injective J has a minimal source resolution

```text
J → E^1 → P^2 → P^3 → …,
```

with P^j in add P for every j≥2. The resolutions may terminate, but
no termination is asserted.

A sink resolution means that applying Hom_E(-,−) gives a minimal
projective resolution of the simple functor
S_Q=Hom_E(-,Q)/rad_E(-,Q), with Hom_E(-,Q) in degree zero.
Source resolutions use the covariant simple functor dually.

**Proof.** Use the Morita image C⊆mod A, and let
V=C^perp. The complete hereditary cotorsion pair (C,V) has core
C∩V=add I.

Take a minimal right C-approximation E_1→rad Q. It is surjective;
its kernel Y_1 belongs to V by Wakamatsu's lemma and dimension
shifting. Composition with rad Q→Q gives the minimal sink morphism.

For any Y in V, a minimal right C-approximation C_Y→Y is
surjective with kernel Y' in V. Since V is extension-closed,
C_Y also lies in V, hence C_Y lies in add I. Iterate this construction
starting with Y_1 to obtain

```text
… → I_3 → I_2 → Y_1 → 0.
```

All these short exact sequences stay exact after applying Hom_A(C,-),
because their kernels lie in V. Splice with
0→Y_1→E_1→rad Q→0 and rad Q→Q. The approximation maps are right
minimal; their composites with the successive kernel inclusions
remain right minimal. This gives the asserted minimal sink resolution.
Apply the argument to E^op for the source resolution. QED.

Iyama–Nakaoka–Palu prove in much greater extriangulated generality that
the second sink term is injective and the second source term projective.
Their cotilting result gives finite resolutions with all higher terms
of the indicated kind. The argument here uses completeness to retain
the tail property without finite cotilting dimension. It is a direct
adaptation of that approximation mechanism, not a claim of priority.

## What remains in the general counting attack

The symmetric proof depends on identifying relative AR sequences with
ambient ones and then using τ_A=Ω²ν to recover a missing cosyzygy.
For a general resolving C the ambient τ_A Z need not belong to C.
Consequently τ_C Z cannot simply be replaced by τ_A Z. Even for a
self-injective algebra, removing ν(C)⊆C requires a new argument.

For the general dualizing case, the boundary resolutions give genuine
links between the finite projective and injective classes. They do
not yet give a numerical equality: I_2 may be zero or decomposable,
so it is not a bijective assignment Q↦I_2, and the tails may be
infinite. In an ordinary module category all these second sink terms
are zero, since rad Q→Q is monic. Thus their multiplicity matrix
cannot be assumed invertible even in a basic positive example.

Taking alternating sums of the displayed infinite resolutions would
require a justified invariant and convergence or finite-support
statement; ordinary K_0 supplies neither. We have not established
such a comparison. This is the remaining obstruction of this route,
not a refutation of the general AR or dualizing counting assertions.

## Sources and provenance

- The exact Morita embedding, intrinsic dualizing criterion, complete
  hereditary pair and syzygy descent used above are recorded in
  resolving-pic:3,8 and their linked proofs. The simple-approximation
  criterion is Auslander–Reiten, *Applications of contravariantly
  finite subcategories*, Adv. Math. 86 (1991), Proposition 3.7.
  The existence of AR sequences in extension-closed functorially
  finite subcategories is Auslander–Smalø's theorem.
- Enomoto, *Classifications of exact structures and Cohen-Macaulay-finite
  algebras*, arXiv:1705.02163v4, Appendix A, theorem labelled
  `confldual`, local source lines 1702–1757, concerns dualizingness
  of the stable/costable categories. It does not assert dualizingness
  of E itself.
- Iyama–Nakaoka–Palu, *Auslander–Reiten theory in extriangulated
  categories*, arXiv:1805.03776v3,
  `references/items/arxiv/1805.03776v3/source/arxiv-source.tex`,
  lines 2117–2149 define sink/source resolutions and explain the
  resolutions supplied by exact AR sequences; lines 2151–2183
  give the second-term theorem; lines 2194–2240 give the cotilting
  higher-term result and its approximation proof.
- The R,M construction and its parity obstruction are from the
  October 11 tensor note linked above. The current additions are
  the AR inheritance, missing boundary maps, and its use to settle
  strictness under the finite P,I hypotheses.

Local catalog and source checks preceded focused public searches on
resolving subcategories, AR inheritance, symmetric algebras and good
Wakamatsu modules. No exact attribution for the symmetric implication
or boundary characterization was established; no exhaustive priority
search or new full-scope resolution is claimed.

## Canonical implications

Extend the intrinsic characterization with boundary almost-split maps.
Record the symmetric/Nakayama-stable positive theorem, the explicit
strictness example and the higher boundary resolutions. The standard
symmetric rank-defect construction now has a specific proved/agent
obstruction to right AR existence. Keep both general counting statements
open and preserve the broader Artin campaign scope.

No data/ files or computational artifacts were produced.
