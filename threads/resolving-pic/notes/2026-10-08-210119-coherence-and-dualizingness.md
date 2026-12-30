# Coherence versus dualizingness in exact categories

Date: 2026-10-08T21:01:19+09:00
Agent: /root

The owner asked whether weak kernels and weak cokernels characterize a
dualizing exact category. The general answer is negative, but the answer is
affirmative in the thread's setting when both finite exact generators are
assumed. The deductions below have status proved/agent, using the cited
literature criterion. They are not independently audited or owner-checked;
no novelty claim is made.

## Definitions and the general criterion

Let E be a skeletally small Hom-finite idempotent-complete k-linear additive
category over a field k. In this note, **coherent on both sides** means that
E has weak kernels and weak cokernels. Equivalently, fp(E) and fp(E^op),
the categories of finitely presented contravariant and covariant functors,
are abelian with their pointwise exact structures.

An exact structure on E does not enter these two additive-category notions.
Let D denote pointwise k-duality. The standard criterion is:

```text
E is dualizing
iff E has weak kernels and weak cokernels,
and D E(-,X), D E(X,-) are finitely presented for every X in E.
```

This is the lemma labelled `le:dual` in Henning Krause, *Morphisms determined
by objects in triangulated categories*, arXiv:1110.5625v1,
`references/items/arxiv/1110.5625v1/source/arxiv-source.tex`, lines 401–433.
The preceding lemma identifies weak kernels with abelianness of fp(E).
Source: https://arxiv.org/abs/1110.5625v1.

For sufficiency, dualize a presentation by representables. This expresses
the dual functor as a kernel of a map between dual representables. Their
finite presentation and abelianness on the other side keep this kernel
finitely presented. Apply the same argument in both directions.

## A Hom-finite abelian counterexample to the unrestricted converse

Let E consist of finite-dimensional nilpotent k[t]-modules, with the ordinary
abelian exact structure. It is skeletally small, Hom-finite, idempotent-complete
and abelian, so it has actual kernels and cokernels.

Write S=k[t]/(t) and consider the covariant functor

```text
H = D Hom_E(-,S).
```

We show that H is not finitely generated. For any G in E choose N≥1 with
t^N G=0, and put M=k[t]/(t^(N+1)). Every map f:G→M has image in tM:
the subspace annihilated by t^N in M is exactly tM. Consequently every
map M→S vanishes on the image of f. Thus Hom_E(f,S)=0, and H(f)=0.

By Yoneda, a natural transformation Hom_E(G,-)→H has, at M, image spanned
by the values H(f)(x), with f:G→M and x the corresponding element of H(G).
All these values are zero, whereas H(M)≅k. Thus no such natural
transformation can be an epimorphism. Finite sums of representables are
again represented by a finite direct sum G, so H is not finitely generated.

The representable Hom_E(-,S) is finitely presented, but its dual H is not.
Therefore E is not dualizing. This gives an analytic counterexample over
every field; no computation or certificate under data/ was used.

The example has no nonzero projective objects or injective objects. For
example, k[t]/(t^n) has a nonsplit epimorphism onto it from k[t]/(t^(n+1)),
and a nonsplit embedding into k[t]/(t^(n+1)); the structure theorem reduces
the general object to finite sums of these modules. In particular this
example does not have the finite generators assumed in the next theorem.

## With both finite exact generators, coherence is sufficient

**Theorem.** Suppose E additionally carries an exact structure with a finite
exact projective generator P and a finite exact injective cogenerator I.
Then E is dualizing if and only if E has weak kernels and weak cokernels.

An exact generator means every object admits a deflation from add P with
kernel in E; the injective cogenerator uses inflations into add I with
cokernel in E. Merely having ordinary module epimorphisms or monomorphisms
does not replace these hypotheses.

**Proof.** The forward implication is standard. For the converse we show
that both families of dual representables in the criterion are already
finitely presented, independently of coherence.

Put A=End_E(P)^op. The exact Morita embedding
F=Hom_E(P,-):E→mod A is fully faithful. Fix X in E. Naturality and the
finite-dimensional tensor–Hom identity give

```text
D Hom_E(-,X) ≅ D Hom_A(F(-),F(X))
             ≅ D(F(X)) ⊗_A F(-).
```

Choose a finite presentation A_A^m→A_A^n→D(F(X))→0 of right A-modules.
Tensoring yields a presentation of covariant functors

```text
Hom_E(P^m,-) → Hom_E(P^n,-) → D Hom_E(-,X) → 0.
```

Thus D Hom_E(-,X) is finitely presented. Apply the same argument to E^op,
using its projective generator I. It shows that D Hom_E(X,-) is finitely
presented as a contravariant functor. Coherence on both sides now gives
dualizingness by the standard criterion. QED.

The first half of this proof uses P alone; the second uses I. No claim is
made here that coherence plus P alone supplies a finite injective
cogenerator. The general counterexample above does not decide that sharper
one-generator question.

## Consequence for the counting framework

The dualizing exact-category formulation of resolving PIC can equivalently
be written as follows, universally over the fixed field k:

> Every skeletally small Hom-finite idempotent-complete k-linear exact
> category with weak kernels and weak cokernels, a finite exact projective
> generator P and a finite exact injective cogenerator I, satisfies |P|=|I|.

For categories with both generators, the following conditions coincide:

- dualizingness;
- weak kernels and weak cokernels;
- contravariant finiteness of the resolving Morita image;
- functorial finiteness of that image;
- uniform finite extension generation inside E.

The last three are the existing intrinsic characterization. Hence an exact
category with both finite generators and unequal counts would, conditional
on resolving PIC, have to lack weak kernels or weak cokernels. This is a
conditional obstruction, not an assertion that a particular rank-defective
Wakamatsu category has already been checked for those properties.

The exact Morita input is Enomoto, *Classifying exact categories via
Wakamatsu tilting*, arXiv:1610.07589v3, Proposition `preresol`, matched in
the [previous intrinsic note](2026-10-08-201702-dualizing-exact-equivalences.md).
The tensor argument specializes the same elementary presentation mechanism
used in that note. Local catalog lookup found Krause's precise criterion;
focused web searches checked its context. This is a direct theorem and
counterexample, not a literature-priority assessment.

## Canonical implications

Strengthen the intrinsic characterization with the two-sided coherence
criterion when a finite exact injective cogenerator is assumed. Add the
resulting equivalent counting formulation to the framework, while retaining
the counterexample and the one-generator boundary in this proof note.
