# Intrinsic recognition of Auslander–Dlab–Ringel algebras

Date: 2026-09-07T20:39:18+09:00
Agent: codex
Status: proved/agent; authoring-agent proof audit, not owner-checked

## Question and criterion

AUS-058 asks for an abstract characterization, up to Morita equivalence, of
the algebras `End_A(⊕_{j=1}^L A/J(A)^j)^op`, where A is an Artin algebra
of Loewy length L. The source is Maurice Auslander, *Representation theory
of Artin algebras I*, Communications in Algebra 1 (1974), 177–268,
DOI [10.1080/00927877408548230](https://doi.org/10.1080/00927877408548230),
the paragraph after **Theorem** 10.3, retyped PDF p. 41. The former dossier
called this a proposition; the source calls it a theorem.

Here is a finite intrinsic criterion for every Artin algebra. It uses the
first two Hom/Ext groups from its simples, followed by corner modules and
their composition lengths. It does not require a choice of a
quasi-hereditary order or a search over possible original algebras.

Replace the nonzero input algebra B by a basic Morita equivalent algebra.
Choose pairwise orthogonal primitive idempotents `e_1,...,e_N`, with
`1=Σ e_v`, and let `S_v=top(B e_v)` be its simple left modules. Set

```text
E = {v : Hom_B(S_v,B) ≠ 0 or Ext¹_B(S_v,B) ≠ 0},
e = Σ_{v∈E} e_v,                  A = eBe,
J = rad A,                       M_v = eB e_v.
```

The corner A is basic. Its indecomposable projectives are `A e_i`,
`i∈E`; put `l_i=LL(A e_i)`, where LL denotes Loewy length. All lengths
`ell_A` below are composition lengths as left A-modules.

**Theorem.** B is an ADR algebra up to Morita equivalence if and only if
the following three conditions hold:

1. For every v, `top_A M_v` is simple. Write it as `top_A(A e_{i(v)})`.
2. With `j_v=LL(M_v)`, one has
   `ell_A M_v = ell_A(A e_{i(v)}/J^{j_v}e_{i(v)})` for every v.
3. `N = Σ_{i∈E} l_i`.

On a positive instance the original algebra is Morita equivalent to the
displayed corner A. Thus the test also reconstructs it. Uniqueness of
this recovered Morita class is already implicit in Auslander's minimal
Wedderburn correspondence; it is not asserted as a new discovery.

The theorem is an intrinsic recognition answer to AUS-058 in full Artin
scope. Over a field, condition 2 can instead compare vector-space
dimensions. Once a split basic bound-quiver presentation is given, all
steps are finite linear algebra, radical computations, and projective
resolution computations through Ext¹. No algebraic closure or
characteristic restriction is needed for the criterion. An algorithm
on an arbitrary abstractly specified field requires effective field and
presentation data; no computability assertion about inaccessible
coefficients is intended.

## The canonical corner

We first prove the part of the Wedderburn correspondence needed here.
Let `0→B→I⁰→I¹` begin a minimal injective resolution of the left regular
module. Essentiality of the two injective envelopes implies that applying
Hom from a simple module to this resolution gives zero differentials.
Consequently E is exactly the set of simple types in `soc(I⁰⊕I¹)`.

Let D be the standard duality for finite modules over the commutative
Artin base. Both I⁰ and I¹ belong to `add D(eB)`. The exact functor
`F=e(-):mod B→mod A` has right adjoint `H=Hom_A(eB,-)` and unit

```text
eta_X : X → Hom_A(eB,eX),       eta_X(x)(u)=ux.
```

The unit is an isomorphism on `D(eB)`: identify
`eD(eB)=D(eBe)=DA`, and use `Hom_A(eB,DA)=D(eB)`.
It is therefore an isomorphism on I⁰ and I¹. Applying the left exact
functor HF to `0→B→I⁰→I¹` and taking kernels proves that eta_B is an
isomorphism. In particular right multiplication gives a ring isomorphism

```text
B ≅ End_A(eB)^op.                                      (1)
```

This also shows that the `M_v=eB e_v` are nonzero, indecomposable and
pairwise nonisomorphic: their endomorphisms and mutual Hom groups agree
with those of the pairwise nonisomorphic projectives `B e_v`.
The module eB contains A as a direct summand.

For comparison, the exact classical locators are Auslander's Proposition
9.3(a), retyped p. 38, and Proposition 9.4, pp. 38–39. The argument above
supplies a direct proof of the double-centralizer assertion used here.

## Why this corner recovers an ADR base

We prove a slightly broader fact. Suppose A₀ is a basic Artin algebra
and G is a basic finite module containing A₀ and all its simple modules
as direct summands. Put `B=End_{A₀}(G)^op`, and let f be the idempotent
corresponding to the summand A₀. Thus

```text
fBf ≅ A₀,           fB ≅ G,           B ≅ End_{A₀}(fB)^op.
```

We claim that the canonical e above is f, after choosing the primitive
idempotents compatibly with these summands.

First, any B-module X with fX=0 satisfies
`Hom_B(X,B)=Ext¹_B(X,B)=0`. The Hom assertion follows from adjunction.
For the Ext assertion, an extension `0→B→Y→X→0` becomes an isomorphism
`fB→fY`. Its inverse, followed through the right adjunction and the unit
isomorphism at B, gives a retraction Y→B. Thus the extension splits.
In particular every simple supported outside f has both groups zero,
so `e≤f`.

If a primitive summand of f were omitted by e, choose the corresponding
simple A₀-module T. By hypothesis T is a summand of G; let p_T denote
its idempotent in B. Restriction gives

```text
eB p_T ≅ Hom_{A₀}(P',T)=0,
```

where P' is the sum of the remaining indecomposable A₀-projectives
selected by e. This contradicts the nonvanishing of every column eB p_T
proved from (1). Hence e=f and the canonical corner recovers A₀.

For the ADR generator use

```text
G = ⊕_i ⊕_{j=1}^{LL(P_i)} P_i/J(A₀)^j P_i,
```

with one representative P_i of each indecomposable projective type.
These summands are pairwise nonisomorphic: the top identifies i, and
the Loewy length identifies j. They are exactly the distinct summands
of `⊕_{j=1}^L A₀/J(A₀)^j`. G contains both A₀ and all simple modules.
The preceding result proves the required recovery. It is compatible
with Auslander's Theorem 10.3(d), retyped p. 40.

Morita reduction causes no change: an exact equivalence preserves
indecomposable projectives, module radicals, radical quotients and
additive closures. Thus the ADR construction respects Morita equivalence
of its input.

## Proof of the recognition theorem

Necessity follows from the recovered ADR generator just displayed.
Every column is one of the radical quotients, its top is simple, and
the number of columns is `Σ_i l_i`.

Conversely, suppose conditions 1–3 hold. A projective cover of M_v
has domain `A e_{i(v)}`. Since `J^{j_v}M_v=0`, it induces an epimorphism

```text
A e_{i(v)}/J^{j_v}e_{i(v)} → M_v.
```

Condition 2 makes this an isomorphism: an epimorphism between two finite
length modules of equal length has zero kernel. It also follows that
`1≤j_v≤l_{i(v)}`. Distinct columns cannot give the same pair `(i(v),j_v)`,
by their pairwise nonisomorphism from (1). Condition 3 therefore makes
this injection into the finite set `{(i,j):i∈E,1≤j≤l_i}` a bijection.
Thus eB is the basic ADR generator for A. Equation (1) now proves that
B is its opposite endomorphism algebra. QED.

Notice the role of each check. Having a simple top only makes M_v a
quotient of the appropriate truncated projective. Equal length forces
that quotient to be the entire truncated projective. The final count
forces every required truncation to occur.

## Analytic checks

For `A₀=k[t]/(t²)`, the algebra `B=End_{A₀}(k⊕A₀)^op` has dimension
five. The recovered corner is A₀, and the two columns are k and A₀.
Their Loewy lengths and dimensions are respectively `(1,1)` and `(2,2)`;
the count is `2=LL(A₀)`.

A nonsemisimple hereditary Artin algebra cannot pass the test. Every
simple has nonzero Hom or Ext¹ into the regular module, so e=1. For
completeness, if a nonprojective simple had both groups zero, dualizing
its finite projective resolution `0→P₁→P₀→S→0` by Hom(-,B) would
give an isomorphism `P₀*→P₁*`; dualizing back on finite projectives
would make `P₁→P₀` an isomorphism, a contradiction. With e=1 the
columns are just the projectives, while condition 3 requires all of
their Loewy lengths to be one. Thus B would be semisimple. This agrees
with Conde's hereditary-line non-ADR examples below.

The length check is necessary even when the tops and count look correct.
Let `A₀=k<x,y>/(all words of length three)`, let S be its simple module,
and let N be the two-dimensional cyclic module on which x is one
nilpotent Jordan block and y is zero. Take `G=A₀⊕S⊕N`. The canonical
corner of `End_{A₀}(G)^op` is A₀ by the recovery lemma. All three
columns have simple top, their Loewy lengths are 3,1,2, and the count
is correct. But `dim N=2<3=dim(A₀/J²)`, so this algebra is not ADR.
This is an all-field analytic example, not a computational certificate.
No numerical computation supports the theorem.

## Literature assessment and evidence limits

The canonical recovery mechanism is classical. The finite test here
adds the simple-top, length and coverage conditions to recognize exactly
the radical-layer generators. No publication-novelty claim is made.

- Auslander, DOI above: the question after Theorem 10.3 and the
  Wedderburn results have the full Artin-algebra scope used here.
  Retyped PDF pp. 31 and 41 were visually checked; pp. 38–40 and the
  corresponding prepared text were read for the correspondence.
- Teresa Conde, *The quasihereditary structure of the
  Auslander–Dlab–Ringel algebra*, Journal of Algebra 460 (2016), 181–202,
  [arXiv:1506.07923v2](https://arxiv.org/abs/1506.07923v2),
  `QH_Struc_EndG.tex` lines 138–177 matches the basic ADR generator and
  opposite-ring convention. Lines 371–390 explicitly give a larger
  axiomatic class and hereditary-line examples outside ADR. These
  axioms alone are not the recognition criterion above.
- Kevin Coulembier, *Ringel duality and Auslander–Dlab–Ringel algebras*,
  Journal of Pure and Applied Algebra 222 (2018), 3831–3848,
  [arXiv:1710.08019v2](https://arxiv.org/abs/1710.08019v2),
  `arxiv-source.tex` lines 160–213 describes a broader construction by
  systems of ideals and Ringel duality, rather than this test.

The same-day original-source forward-citation file
`data/auslander-questions/citations/representation-theory-of-artin-algebras-i.json`
correctly identifies the 1974 DOI: OpenAlex completed 211 records,
merged to 210; Semantic Scholar returned HTTP 429. Its relevant titles
were screened. The additional report
`data/auslander-questions/adr-recognition/conde-citations.json` completes
both providers, 16 and 11 records respectively, merged to 14 works.
Their titles and the relevant later abstracts were screened; not every
citing paper was read. The 2025 tilting/quasi-hereditary-structure paper
and the later filtration and Ringel-duality works do not advertise a
resolution of this recognition question. This is a targeted selection
audit, not exhaustive novelty certification.

## Canonical implications

Record AUS-058 as answered by the intrinsic finite recognition criterion
at proved/agent in full Artin scope, with the canonical recovery credited
to Auslander. This is union allocation 32 and resolution 26: fourteen
positive and twelve negative results. AUS-056 is a separate
literature-based correction and contributes neither allocation nor
resolution. No manuscript is changed.
