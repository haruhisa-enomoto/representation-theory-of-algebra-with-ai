# Cofinal quotient families have no finite-algebra approximation realization

Date: 2026-09-12T06:39:45+09:00
Agent: /root
Status: proved/agent for the realization obstruction; the infinite
cluster-tilting family used in the application is an identified
literature input

The infinite cluster-tilting categories of
Buan–Iyama–Reiten–Scott supply actual infinite rigid approximation
categories in a finite-length module category over a completed
preprojective algebra. The obstruction below proves that their
categories of successive regular quotients cannot have a full
contravariantly finite realization over any finite-dimensional
algebra. It does not merely rule out the thirty-dimensional
embedding from the [wide-closure example](2026-09-12-062925-wide-closure-of-a-rigid-finite-category-can-lose-approximations.md).

All categories and functors are k-linear and additive. Target
algebras A are finite-dimensional over k. Modules over A may
be taken on either side. The quotient construction below uses
left modules over an auxiliary, possibly infinite-dimensional
unital k-algebra B. Write D=Hom_k(−,k).

## Finite objects that detect morphisms

For an additive category C, an object G detects morphisms by
maps from G if the functor Hom_C(G,−) is faithful. Dually Q
detects morphisms by maps to Q if Hom_C(−,Q) is faithful.
These are statements about all morphisms, not just about
nonzero objects having a nonzero map.

**Lemma.** Let C be a full additive subcategory of mod A.

1. If C is covariantly finite, it has a finite object G such
   that Hom_C(G,−) is faithful.
2. If C is contravariantly finite, it has a finite object Q
   such that Hom_C(−,Q) is faithful.

**Proof.** Take a left C-approximation A→G. Every X∈C is an
ordinary quotient of a finite sum of copies of G, since any
epimorphism A^n→X factors through G^n. A map X→Y vanishing
after composition with every G→X therefore vanishes.

Dually, take a right C-approximation Q→DA. Every Y∈C embeds
in Q^n by factoring an embedding Y→(DA)^n. A map X→Y
annihilated by every Y→Q must consequently be zero. ∎

The conclusions are intrinsic to C and are preserved by
equivalence. In particular, they are necessary for the existence
of a fully faithful functor from an abstract category to mod A
whose full image has the indicated approximation property.

Here is a second intrinsic consequence. The categorical centre
Z(C) is the k-algebra of natural transformations from the identity
functor of C to itself. Its elements are families of endomorphisms
η_X commuting with every morphism in C.

**Corollary.** Under either approximation hypothesis, Z(C) is
finite-dimensional. More precisely, evaluation at G or Q from
the lemma injects Z(C) into End_A(G) or End_A(Q), respectively.
If a central natural transformation is nilpotent on every
individual object, one common power is zero on all objects.

**Proof.** If η_G=0, naturality gives η_X f=fη_G=0 for every
f:G→X; faithfulness forces η_X=0. The argument at Q is dual.
Apply this also to a power of η which vanishes on G or Q. ∎

Neither lemma uses extension closure or rigidity.

## The obstruction for regular quotients

Let

```text
B ⊋ T₁ ⊋ T₂ ⊋ T₃ ⊋ ⋯
```

be an infinite strictly descending chain of two-sided ideals
with B/T_m finite-dimensional over k. Set

```text
M_m = {}_B(B/T_m),
R = add{M_m : m≥1}.
```

We do not assume that B is finite-dimensional or that R is
rigid in this general assertion.

**Theorem.** No Q∈R makes Hom_R(−,Q) faithful. Consequently,
for no finite-dimensional k-algebra A is there a fully faithful
additive functor R→mod A whose full image, or additive summand
closure of that image, is contravariantly finite.

**Proof.** Fix Q∈R. Since Q is a summand of a finite sum of
the M_i, some T_m annihilates Q. Choose n>m and
x∈T_m whose image in B/T_n is nonzero. Right multiplication
by x defines a nonzero endomorphism of the left regular quotient,

```text
h_x : M_n → M_n,    b+T_n ↦ bx+T_n.
```

For any B-linear g:M_n→Q, put q=g(1+T_n). Then

```text
(g h_x)(b+T_n)=bxq=0,
```

since x∈T_m and T_m Q=0. Thus Hom_R(−,Q) annihilates h_x
and is not faithful.

The preceding lemma now excludes a full contravariantly finite
realization. R is idempotent complete, so a fully faithful
additive functor already has a summand-closed essential image:
an idempotent on an image object lifts and splits in R.
The extra summand-closure wording therefore changes nothing. ∎

The proof gives more than failure to detect a nonzero object.
All maps from M_n to Q kill the same nonzero endomorphism h_x.
Indeed, whenever T_mQ=0 and n≥m, the canonical quotient
M_n→M_m induces an isomorphism

```text
Hom_B(M_m,Q) ≅ Hom_B(M_n,Q).
```

Thus the contravariant Hom functor with any fixed finite Q
eventually identifies these regular quotients.

## The checked infinite rigid family

Let k be algebraically closed, Q₀ a finite connected acyclic
quiver whose underlying graph is not Dynkin, and B the arrow-adic
completion of its preprojective algebra. For a vertex i let
I_i=B(1−e_i)B. Choose an infinite reduced word
s_{i₁}s_{i₂}⋯ in the associated Coxeter group in which each vertex
occurs infinitely often, and put

```text
T_m=I_{i₁}I_{i₂}⋯I_{i_m},   M_m=B/T_m.
```

Buan–Iyama–Reiten–Scott prove that the ideals T_m are cofinite
tilting ideals, that the chain is strict, and that

```text
R=add{M_m : m≥1}
```

is a cluster-tilting subcategory of fl B. In particular it is
rigid and functorially finite in the category of finite-length
B-modules. Taking a repeating Coxeter word gives the required
infinite reduced word for every such non-Dynkin quiver.

The theorem above excludes any full contravariantly finite
realization of this R over any finite-dimensional algebra.
The ambient category in the literature statement is essential:
fl B has no finite injective cogenerator of the kind used in
the first lemma. It cannot simply be replaced by mod A while
retaining those approximation properties.

For source precision, the assertions used are in Aslak Bakke
Buan, Osamu Iyama, Idun Reiten and Jeanne Scott,
*Cluster structures for 2-Calabi–Yau categories and unipotent
groups*, [arXiv:math/0701557v3](https://arxiv.org/abs/math/0701557v3),
published in Compositio Mathematica 145 (2009), 1035–1079,
DOI [10.1112/S0010437X09003960](https://doi.org/10.1112/S0010437X09003960).
The versioned source is local at
`references/items/arxiv/math-0701557v3/source/arxiv-source.tex`.

- Lines 313–314 specify left modules.
- Lines 1722–1730 give the algebraically closed field, non-Dynkin
  quiver and completion hypotheses.
- Lines 1979–1989, theorem `teoII1.6`, give cofinite tilting
  ideals from products of the I_i.
- Lines 2279–2299, lemma `lemII2.1`, give the pairwise ambient
  Ext¹ vanishing for the successive quotients.
- Lines 2552–2592, theorem `teoII2.7` and its proof, give both
  approximation properties and the cluster-tilting assertion
  in fl B. Lines 2594–2610 summarize the finite and infinite
  constructions.
- Lines 2708–2730, lemma `lemII3.1`, give strictness for a
  repeating Coxeter word.

These are literature statements at their exact scope. The
finite-algebra realization obstruction is the agent argument
above, not a statement attributed to that paper.

## A central obstruction on the two-arrow example

For the completed preprojective algebra of the two-arrow
Kronecker quiver, use the presentation from the wide-closure
note:

```text
a,b:1→2,   c,d:2→1,   ac+bd=0,   ca+db=0.
```

Paths multiply in travel order. The element

```text
z=ac+ca
```

is central. Commutation with a,c is immediate. For the other
two arrows, use

```text
(ac)b = −bdb = b(ca),
(ca)d = −dbd = d(ac).
```

It also commutes with the vertex idempotents. The quotient to
the completed path algebra of the two-cycle given by
a↦p, b↦−p, c↦q, d↦q sends z to pq+qp. Hence the powers
of z are linearly independent, over any characteristic.

Take the alternating word s₁s₂s₁s₂⋯. With J the arrow ideal,

```text
J^m ⊆ T_m,       T_{2r}=(I₁I₂)^r ⊆ J^r,
```

because J⊆I_i and I₁I₂⊆I₁∩I₂=J. Thus ∩_m T_m=0, while
z acts nilpotently on each M_m. Its actions give an injective
map k[z]→Z(R): an element acting as zero on all regular
quotients lies in every T_m and is zero.

Consequently this two-arrow family has an infinite-dimensional
categorical centre. It admits neither a full covariantly finite
nor a full contravariantly finite realization over a
finite-dimensional algebra. The same conclusion holds for the
right-module version obtained by duality.

This proves that altering the full embedding in Claim 47
cannot repair the failed approximation hypotheses for this
particular infinite cluster-tilting family.

## Canonical implications

The Buan–Iyama–Reiten–Scott construction supplies an actual
infinite rigid approximation category over an infinite-dimensional
completed algebra. Its abstract category of successive regular
quotients has no finite object detecting morphisms by maps into
that object, so no full contravariantly finite realization over
any finite-dimensional algebra is possible. The two-arrow case
also fails the covariant realization condition by its centre.

This rules out the full-embedding approach for this entire
class of candidate families. It does not exclude nonfull
constructions, or prove finiteness for arbitrary rigid
functorially finite subcategories of finite modules.
AUS-036 remains unresolved and the full-resolution goal remains
active. No numerical computation or data artifact is used.

