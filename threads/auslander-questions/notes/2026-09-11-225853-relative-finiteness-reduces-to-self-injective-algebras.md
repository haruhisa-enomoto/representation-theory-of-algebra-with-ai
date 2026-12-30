# Relative finiteness reduces to self-injective algebras

Date: 2026-09-11T22:58:53+09:00
Agent: /root

Evidence: proved/agent. This is an equivalent-strength reduction
of AUS-036 over each field, not a resolution. It preserves the
relative families that can be lost by the preceding Hom-image
construction.

Follow-up: the [symmetric reduction](2026-09-12-012813-symmetric-three-simple-reduction-preserves-relative-families.md)
now strengthens the restricted target and is the current evidence
for Claim 33. The two-fold construction proved here remains valid.

Let A be a nonzero finite-dimensional algebra over any field k,
write D=Hom_k(−,k), and use finite right modules. Let
C⊆mod A be full, additive, summand-closed, extension-closed
and functorially finite. Let P(C) and I(C) denote its relative
Ext¹-projectives and Ext¹-injectives.

## The finite self-injective algebra

Set B=T₂(A), with formal block form

```
B = [ A   DA ]
    [ DA   A ].
```

The diagonal acts by the usual A–A bimodule structure on DA;
products of two off-diagonal entries are zero. Equivalently,
B is the square-zero extension of A×A by the bimodule with DA
in the two off-diagonal positions. Thus dim_k B=4 dim_k A.

Write an element as (a₀,a₁,f,g), with f in position (0,1)
and g in position (1,0). Multiplication is

```
(a₀,a₁,f,g)(b₀,b₁,h,l)
  = (a₀b₀, a₁b₁, a₀h+fb₁, a₁l+gb₀).
```

The functional λ:B→k given by λ(a₀,a₁,f,g)=f(1)+g(1)
is Frobenius. Indeed,

```
λ((a₀,a₁,f,g)(b₀,b₁,h,l))
  = h(a₀)+f(b₁)+l(a₁)+g(b₀),
```

which is a nondegenerate pairing: each of the four components
pairs perfectly with a separate component of the other factor.
Associativity of the pairing follows from associativity of B.
Hence B is a finite-dimensional self-injective algebra. More
precisely, the block-swap automorphism

```
κ(a₀,a₁,f,g)=(a₁,a₀,g,f)
```

satisfies λ(xy)=λ(yκ(x)) and κ²=1. Thus the reduction even
lands in Frobenius algebras admitting a Nakayama automorphism
whose square is the identity. This argument uses no field
restriction or homological dimension assumption on A.

Let e₀,e₁ be the two diagonal identity idempotents. Projection
onto the first diagonal entry is an algebra epimorphism
π:B→A with kernel

```
J=B e₁ B,       J²=J.
```

Here J denotes this idempotent ideal, not the Jacobson radical.
Let E:mod A→mod B be inflation along π.

## Inflation preserves the inherited extension theory

The functor E is exact and fully faithful. Its image consists
of the modules annihilated by J, equivalently those supported
only in block 0.

This image is extension-closed. For an exact sequence
0→EX→M→EY→0 one has MJ⊆EX and therefore MJ²=0.
Since J²=J, it follows that MJ=0. Thus M=EZ for an
A-module Z, and the sequence comes from mod A. Consequently
inflation gives natural isomorphisms

```
Ext¹_A(X,Y) ≅ Ext¹_B(EX,EY).
```

In particular E(C) is extension-closed. This argument is the
reason for using two blocks: it supplies an idempotent quotient
ideal, so no extra first extensions appear between inflated
modules.

Inflation also preserves both approximation properties. Its
left and right adjoints are

```
L(M)=M/MJ,       R(M)={m∈M : mJ=0},
```

viewed as A-modules. A left C-approximation L(M)→C_M,
composed with M→E L(M), is a left E(C)-approximation of M.
A right C-approximation C^M→R(M), composed with the inclusion
E R(M)→M, is a right E(C)-approximation. Both modules L(M)
and R(M) are finite. No exactness of these adjoints is needed.

## Adjoin the ordinary projectives without changing the old families

Define

```
C̃ = add(E(C) ∪ proj B).
```

**Theorem.** C̃ is extension-closed and functorially finite,
contains every ordinary projective and injective B-module, and

```
P(C̃) = add(E(P(C)) ∪ proj B),
I(C̃) = add(E(I(C)) ∪ proj B).
```

**Proof.** Since B is self-injective, every mixed Ext¹ involving
an ordinary projective B-module is zero, in either variable.
An extension between EX⊕P and EY⊕Q is therefore represented
by an extension between EX and EY together with split projective
summands. Its middle term lies in C̃. Krull–Schmidt implies
that every object in the indicated additive closure has such a
decomposition, so C̃ is extension-closed.

The category proj B=add B is functorially finite. Direct sums
of an E(C)-approximation and an add B-approximation give the
corresponding C̃-approximations; split summands introduce no
further condition. Thus C̃ is functorially finite.

For X∈C, the Ext¹ isomorphism above and the vanishing of
mixed Ext¹ give

```
Ext¹_B(EX,C̃)=0  iff  Ext¹_A(X,C)=0,
Ext¹_B(C̃,EX)=0  iff  Ext¹_A(C,X)=0.
```

Every ordinary projective of B is both relatively projective
and relatively injective in C̃. These observations prove the
two formulas. ∎

The union of indecomposable families in each formula is disjoint.
Indeed, for a primitive idempotent p of A, the projective p₀B
has components pA and pDA in the two blocks, and p₁B has
the same two nonzero types in the opposite order. Here
pDA≅D(Ap) is nonzero. These exhaust the indecomposable
projectives up to isomorphism. None is supported in block 0.
Inflation preserves indecomposability and isomorphism classes.

If A has s isomorphism classes of simple modules, B has 2s.
Thus the two relative counts for C̃ are respectively the counts
for C plus 2s, with the same conclusion for finiteness when an
original family is infinite. The argument covers nonsplit A.

It follows that, over any fixed field k, the full AUS-036
assertion is equivalent to its restriction to subcategories
containing proj B over finite-dimensional self-injective B.
It is enough even to use the algebras T₂(A) constructed above.
Each individual relative-finiteness assertion is preserved and
reflected separately.

## What becomes available in the stable category

Let B̲-mod denote the stable module category, obtained by
factoring out morphisms through ordinary projectives. Its
suspension Σ is inverse syzygy. The image of C̃ there is
functorially finite and extension-closed, and ordinary
projectives disappear. Its relative projectives are the objects
Q satisfying Hom(Q,ΣX)=0 for all X in that image; relative
injectives are defined dually.

In this construction the stable image of E is fully faithful
even on ordinary Hom spaces. To see this, any map EX→p₀B
is zero: its block-0 image lies in pA and must annihilate every
element of DA, which forces that image to be zero by the
nondegenerate evaluation pairing. Every map p₁B→EY is zero
because EY is supported in block 0. Hence every morphism
EX→EY factoring through a projective B-module is zero, and

```
Hom_B̲(EX,EY) = Hom_B(EX,EY) = Hom_A(X,Y).
```

Moreover Hom_B̲(EX,ΣEY)=Ext¹_A(X,Y). Thus this stable
realization preserves the additive category and its first
extension groups. Ordinary approximations descend to stable
approximations, and the extension-closure assertion follows
from the short-exact-sequence construction of stable triangles.

These facts permit a stable-category attack on the full question.
They do not assert closure under Σ or syzygies: such closure
would be an additional hypothesis and cannot be inferred by
adjoining the ambient projectives.

## Source comparison and scope

The algebra T₂(A) and its diagonal inflation are standard.
A checked primary source is Erik Darpö and Osamu Iyama,
*d-Representation-finite self-injective algebras*, Adv. Math.
362 (2020), 106932, DOI 10.1016/j.aim.2019.106932,
[arXiv:1702.01866v3](https://arxiv.org/abs/1702.01866v3).
The local source `references/items/arxiv/1702.01866v3/source/arxiv-source.tex`,
lines 826–844, gives the n-fold matrix construction, states
self-injectivity, and identifies the embedding from projection
onto the first diagonal entry. The Frobenius calculation and
the precise AUS-036 transport assertions are proved above;
no higher cluster-tilting or representation-finiteness theorem
from that paper is being applied.

## Canonical implications

The self-injective, projective-containing case has the full
strength of AUS-036 over each field. This is a valid transfer
of all hypotheses and of both relative families, unlike the
automatic Hom-image extension transfer refuted in the preceding
note. It supplies no proof that the retained nonordinary
relative projectives or injectives are finite. No computation
or data output was produced.
