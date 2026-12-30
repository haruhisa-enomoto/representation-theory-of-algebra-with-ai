# Wide closure of a rigid finite category can lose approximations

Date: 2026-09-12T06:29:25+09:00
Agent: /root
Status: proved/agent

All algebras and modules are over an arbitrary field k. Modules
are finite-dimensional right modules unless explicitly indicated;
paths multiply in travel order. A wide subcategory is full and
closed under kernels, cokernels and extensions. The wide closure
of a class is the smallest wide subcategory containing it.
Write D=Hom_k(−,k).

**Theorem.** There is a connected elementary algebra Λ of
dimension thirty, with six simple modules, radical cube zero
and global dimension two, and a rigid module T of dimension twelve
with two nonisomorphic indecomposable summands, such that the
wide closure of add T is neither covariantly nor contravariantly
finite in mod Λ.

In particular, finite type, rigidity and both approximation
properties of the original subcategory do not ensure either
approximation property for its wide closure. The example does
not refute AUS-036: add T has exactly two relative projectives
and two relative injectives.

## A necessary bound inside any wide subcategory

Let W⊆mod A be wide, and let C⊆W be full and additive.

Every object of W has finite length in W: a chain of W-subobjects
gives a chain of ordinary A-submodules, and a strict inclusion
strictly increases their finite k-dimension. Write λ_W(X) for
the Loewy length of X in this length category, equivalently the
least length of a filtration with semisimple W-factors.

**Lemma.** If C is covariantly finite in mod A and A→G is a left
C-approximation, then every X∈C is a quotient in W of G^n for
some finite n. Consequently λ_W(X)≤λ_W(G), and every simple
W-composition factor of X occurs in G. Dually, if C is
contravariantly finite and Q→DA is a right C-approximation,
every X∈C embeds in some Q^n in W. The analogous Loewy-length
and composition-factor bounds hold.

**Proof.** An ordinary epimorphism A^n→X factors through G^n.
The resulting G^n→X is epic as an A-map and hence in W, since
its endpoints are in W and W has the inherited exact structure.
Quotients and finite sums preserve the asserted bounds.
Dually, factor an ordinary monomorphism X→(DA)^n through Q^n;
the resulting map X→Q^n is monic. Subobjects preserve the same
bounds. ∎

In particular, a wide category of unbounded internal Loewy
length has no left approximation of A and no right approximation
of DA. The word “internal” matters: its objects can still have
uniformly bounded ordinary Loewy length over A.

## The auxiliary two-vertex algebra

Let Π be the path algebra of

```text
       a,b
   1  ⇉  2
      ⇇
       c,d
```

modulo

```text
ac+bd=0,     ca+db=0.
```

This algebra is allowed to be infinite-dimensional; it is only
an auxiliary presentation. Let J be its arrow ideal and let N
be the category of finite-dimensional Π-modules M with MJ^n=0
for some n. This is a length category whose simple objects S₁,S₂
are the vertex simples. Its Loewy filtration is M⊇MJ⊇MJ²⊇⋯.

The algebra H=Π/(c,d) is the four-dimensional two-arrow
Kronecker algebra. Its right regular module H belongs to N.
It has indecomposable summands

```text
P₁: k ⇉ k²,    a(1)=(1,0), b(1)=(0,1), c=d=0;
P₂=S₂: 0 ⇉ k,  with all arrow maps zero.
```

Thus End_Π(P₁)=End_Π(P₂)=k and H=P₁⊕P₂.

**Rigidity.** We prove Ext¹_Π(H,H)=0 directly. Forgetting c,d
turns any extension of H by H into an extension of right
H-modules. Since H is projective over H, choose an H-linear
splitting. In this splitting a,b act diagonally, while c,d
have only off-diagonal blocks

```text
u,v : H₂=k³ → H₁=k.
```

The relation ca+db=0 gives

```text
a u + b v = 0 : k³ → k³.
```

The maps a,b:k→k³ are injective with independent images.
Therefore u=v=0. The chosen splitting is Π-linear, proving
rigidity over every field.

The wide closure of H inside the finite-dimensional Π-modules
is exactly N. Indeed P₂=S₂ is already a summand of H, and the
cokernel of P₂²→P₁, given by the inclusions of the two radical
basis vectors, is S₁. Every member of N is an iterated extension
of S₁,S₂. Conversely, N is wide and contains H.

## A finite-dimensional ambient algebra

The vertices of Λ are (i,r), where i∈{1,2} and r∈{0,1,2}.
For r=0,1 take arrows

```text
tᵢʳ : (i,r) → (i,r+1);
aʳ,bʳ : (1,r) → (2,r+1);
cʳ,dʳ : (2,r) → (1,r+1).
```

For each x∈{a,b,c,d}, with source i and target j in the
two-vertex quiver, impose

```text
x⁰ tⱼ¹ = tᵢ⁰ x¹.
```

Also impose the two relations

```text
a⁰c¹+b⁰d¹=0,     c⁰a¹+d⁰b¹=0.
```

There are six vertices and twelve arrows. There are eighteen
length-two paths: five for each pair of equal endpoint vertex
labels and four for each pair of distinct labels. The four
commutation relations are linearly independent and use vertical
arrows. The other two relations have distinct endpoint pairs and
use no vertical arrows. Thus the six relations are independent,
and

```text
dim_k Λ = 6+12+(18−6) = 30.
```

All paths move to the next layer, so there are no length-three
paths. The algebra is connected, elementary and has radical
cube zero. Simples in layer two are projective; those in layer
one have projective dimension at most one. For a layer-zero
simple, the kernel of the arrow-generated projective cover of
the radical of its projective cover is supported in layer two,
so is projective. Hence gl.dim Λ≤2. The nonzero quadratic
relations give a nonzero such kernel in a minimal resolution,
so gl.dim Λ=2.

For a finite-dimensional Π-module M define F(M) by putting Mᵢ
at every vertex (i,r), the identity on every tᵢʳ, and the original
map x on both x⁰ and x¹. The relations make this a Λ-module.

**Lemma.** F is fully faithful and exact. Its essential image
consists of the Λ-modules whose four vertical maps tᵢʳ are
invertible, and this image is wide.

**Proof.** For a module with invertible vertical maps, identify
its three spaces at a fixed label i using those maps. The
commutation relations identify x⁰ and x¹, and the remaining
relations are precisely the two defining relations of Π. The
same identifications describe all morphisms, proving full
faithfulness and the image assertion. Exactness is vertexwise.
Kernels and cokernels of maps between objects with invertible
vertical maps again have invertible vertical maps; an extension
of two such objects does as well, by the short exact diagrams
at the vertices. This proves the wide assertion. ∎

In particular every Λ-extension between image objects comes
from a Π-extension, and

```text
Ext¹_Λ(FM,FN) ≅ Ext¹_Π(M,N).
```

Set T=F(H). Then dim T=3 dim H=12, its two indecomposable
summands have dimensions nine and three, and it is rigid.
The finite category C=add T is functorially finite in mod Λ:
the evaluation maps from finite sums of T, and their dual
versions, give both approximations. Its inherited exact
structure is split.

## The wide closure fails both approximation properties

The preceding image description and the calculation with
P₁,P₂ show that

```text
wide_Λ(C) = F(N) =: W.
```

Here F(N) is wide because nilpotence of J is preserved by
submodules, quotients and extensions of Π-modules. Conversely
C generates F(S₁),F(S₂) by summands and a cokernel, and these
generate all of F(N) by finite extensions.

The internal Loewy lengths in W are unbounded. For an explicit
verification, Π surjects onto the path algebra of the oriented
two-cycle by

```text
a ↦ p,   b ↦ −p,   c ↦ q,   d ↦ q,
```

where p:1→2 and q:2→1. Both relations vanish, including in
characteristic two. Thus J^(m−1)/J^m is nonzero for every m≥1:
a path of length m−1 maps to a nonzero two-cycle path modulo
paths of length m. The finite module Π/J^m consequently has
Loewy length exactly m in N, and F(Π/J^m) has Loewy length m
in W.

Applying the first lemma to C=W proves that W has no left
W-approximation of Λ and no right W-approximation of DΛ.
Hence W is neither covariantly nor contravariantly finite.

The original relative objects need not retain that status
either. The summand F(S₂) of T loses both relative projectivity
and relative injectivity in W. The two nonsplit length-two
Π-modules supported on c alone and on a alone give, respectively,

```text
0→S₁→E_c→S₂→0,     0→S₂→E_a→S₁→0.
```

All these modules are J-nilpotent, so their images are
conflations in W.

## Consequences for AUS-036

The [two-approximation argument imported from subcat-research](2026-09-11-221648-imported-ce-finiteness-and-two-approximation-method.md)
gives a finite P∈C with C⊆Cok P, where Cok P consists of
cokernels of maps between objects of add P.
Consequently wide(C)=wide(P).
Finite generation as a wide category therefore applies to the
AUS-036 hypotheses. It does not imply the approximation
properties required to use the CE theorem on that closure.

The example above refutes that proposed implication even when
the original C is rigid and has just two indecomposables. It
also separates a finite set of simple objects in the wide
category from a finite projective generator: W has two simples
but unbounded internal Loewy length.

The necessary Loewy bound remains useful for testing candidate
families inside other wide subcategories. No boundedness or
finite-type conclusion for an arbitrary functorially finite
rigid C is obtained from it.

## Canonical implications

Record the failure of both approximation properties under wide
closure at proved/agent. Neither this example nor its wide
closure is an AUS-036 counterexample. The full resolution goal
remains active and unresolved.

All algebra dimensions, rigidity and approximation failures
above are proved analytically; no finite computation or data
artifact is used.
