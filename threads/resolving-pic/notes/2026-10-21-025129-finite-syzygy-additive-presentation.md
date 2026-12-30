# A finite additive presentation of exact K_0 from syzygy types

Date: 2026-10-21T02:51:29+09:00
Agent: /root/tensor_goodness; integrated by /root
Status: `proved/agent`.
Not independently audited or owner-checked. No novelty claim.
Scope of the presentation theorem: arbitrary Artin algebras.

## The presentation theorem

Let C be a resolving subcategory of mod A, where A is an Artin algebra.
Suppose E is a full additive subcategory of C such that:

1. E=add G for a finite A-module G.
2. E contains every projective A-module.
3. ΩE is contained in E.
4. Every M in C has some syzygy Ω^n M in E.

Let H(E) be the free abelian group on the indecomposable isomorphism
classes of E, modulo all relations

```text
[Y]=[X]+[Z]
```

coming from ambient short exact sequences 0->X->Y->Z->0 whose three
terms belong to E. Split exact relations are already incorporated by
the indecomposable basis. No exact-category structure on E is assumed.

Then inclusion induces an isomorphism

```text
H(E) -> K_0(C).                                          (1)
```

In particular, K_0(C) is determined by a finite list of module types
and the ambient exact-sequence relations among their finite sums.
This does not provide a finite bound on the sizes of the sums needed
to generate the relation lattice.

### Projective Euler indices

For M in C choose n with Ω^n M in E and write the first n terms of
its minimal projective resolution as

```text
0 -> Ω^n M -> P_(n-1) -> ... -> P_0 -> M -> 0.
```

Define

```text
ind_E(M)=sum_(j=0)^(n-1) (-1)^j[P_j]
         +(-1)^n[Ω^n M] in H(E).                        (2)
```

For n=0 this means [M]. The choice of how far to continue the resolution
does not matter. Once a syzygy is in E, every later syzygy is in E,
and its projective-cover sequence has all three terms in E. Its
relation is precisely the one identifying two consecutive choices
of (2). Minimal projective resolutions are unique up to isomorphism.

We will also use (2) for a possibly nonminimal finite projective
resolution whose last kernel belongs to E. Its value agrees with
the minimal one. To see this directly, at each stage a projective
epimorphism to a finite module splits into its projective cover and
a redundant projective summand. Inductively, if Q_j are the minimal
projective terms, the nonminimal terms have the form

```text
P_j = Q_j direct-sum R_(j-1) direct-sum R_j,
```

with projective R_j and R_(-1)=0; the final kernel is
Ω^n M direct-sum R_(n-1). All redundant summands cancel in the
alternating sum. This also shows that the final kernel of any such
projective resolution is the corresponding minimal syzygy plus a
projective summand.

### Additivity

Consider an exact sequence 0->X->Y->Z->0 in C. Choose n large enough
that Ω^n X, Ω^n Y, Ω^n Z all belong to E. This is possible because
E is Ω-closed.

Apply the horseshoe construction to projective resolutions of X
and Z. Its projective terms resolving Y are the direct sums of the
terms for X and Z. At degree n there is an exact sequence

```text
0 -> Ω^n X -> K -> Ω^n Z -> 0.                           (3)
```

The preceding nonminimal-resolution argument gives

```text
K is isomorphic to Ω^n Y direct-sum P
```

for a projective A-module P. Thus K belongs to E, even though E need
not be extension closed. All three terms of (3) belong to E, so its
relation is one of the defining relations of H(E). Comparing the
alternating sums proves

```text
ind_E(Y)=ind_E(X)+ind_E(Z).
```

Consequently ind_E induces a homomorphism K_0(C)->H(E).
It is inverse to (1): on E-objects use n=0, and on arbitrary
C-objects use their finite projective-resolution relation in K_0(C).
This proves the theorem.

## Application to uniform finite syzygy type

Suppose that, for some integer n>=0 and finite module M,

```text
Ω^n C is contained in add M.
```

Let G_0 be the direct sum of one representative for each
indecomposable actually occurring as a summand of some Ω^n X,
X in C. This is a finite list, and every one of its objects belongs
to C.

If U is one of these summands, then ΩU is a summand of Ω^(n+1)X.
Since ΩX belongs to C, this is a summand of Ω^n(ΩX), so every
indecomposable summand of ΩU occurs in G_0. Therefore

```text
E=add(A direct-sum G_0)
```

satisfies all the presentation theorem's hypotheses.

Thus the theorem applies to every resolving C of finite syzygy type.
When C is contravariantly finite, it combines with the existing
Hom-pairing theorem to identify H(E) as a free group of rank
(s(A)+|T|)/2, where add T is the injective core. Determining that
rank from the finite exact-relation lattice is still the counting
problem; the presentation alone does not force it to be s(A).

## Why the finite additive category is not automatically exact

Let k be any field and take

```text
A=k[x,y]/(x,y)^2,       S=A/(x,y),       C=mod A.
```

Every first syzygy is semisimple, so E=add(A direct-sum S) is a
finite Ω-closed additive subcategory satisfying the theorem.

There is an ambient exact sequence with all terms in E:

```text
0 -> S^2 -> A -> S -> 0,                                 (4)
```

where S^2 is identified with the radical kx direct-sum ky of A.
Push out its inflation along the projection

```text
S^2 -> S,       x |-> 1,       y |-> 0.
```

The ambient pushout sequence is

```text
0 -> S -> A/(y) -> S -> 0.                               (5)
```

The middle module has length two and x acts nontrivially. It is
neither a sum of copies of S nor a sum involving A, so it does not
belong to E.

More explicitly, the family of ambient short exact sequences whose
terms lie in E cannot satisfy Quillen's pushout axiom. That axiom
applied to (4) would produce a conflation 0->S->Y'->S->0 in the
same family. Its middle object must have length two, hence Y'=S^2,
since the indecomposables of E have lengths one and three. But every
map A->S^2 kills x, so it cannot form the required commuting square
with the displayed projection and an injective map S->S^2.
Thus no such exact pushout exists within E.

This identifies an actual exactness axiom that fails. The finite
presentation theorem does not turn E into a finite-type exact
category to which finite-type PIC can be applied.

## Nor does finite syzygy type force a finite resolving tail

For the same algebra, ΩS is isomorphic to S^2, hence Ω^n S is
isomorphic to S^(2^n). If a resolving subcategory D absorbs some
syzygy of every object of mod A, it must contain S by summand
closure. Extension closure and ordinary composition series then
force D=mod A.

When k is infinite, mod A is representation-infinite: the
two-dimensional modules with a basis u,v and actions

```text
xu=v,   yu=λv,   xv=yv=0
```

are indecomposable and pairwise nonisomorphic as λ varies in k.
Indecomposability follows because each is a nonsplit extension of
S by S; an isomorphism must preserve the radical kv and the scalar
ratio λ. Consequently no finite-type resolving subcategory D can
serve as an absorbing tail in this example.

This complements [the periodic-cover obstruction](2026-10-21-025129-periodic-cover-obstruction-to-wide-tails.md):
finite syzygy type guarantees neither a wide absorbing tail nor a
finite-type resolving absorbing tail. Both examples satisfy PIC.

## What the finite relation approach still needs

The relation group has a finite-rank free ambient group, but the
available hypotheses do not yet determine the rank of its exact
relation lattice. Core self-orthogonality makes Hom(-,T) additive
on these relations, and the complete pair supplies the already known
perfect pairing and exact-rank formula. Those observations alone
have not yielded an additional inequality.

In particular it is invalid to infer independence of core classes
from Hom dimensions or self-orthogonality alone. For C=proj A,
the core is A and is self-orthogonal, while its Hom matrix may be a
singular Cartan matrix. The finite syzygy hypothesis holds there
with ΩC=0. A rank proof must account for the projective and core
relations together.

Local literature reconnaissance found the classical ultimately-closed
argument for self-orthogonal generators, and the existing
representation-finite Wakamatsu counting argument. Neither has been
used here as a theorem covering general syzygy-finite good modules.
The generator requirement is not automatic for a good core, and
finite syzygy type does not imply that its projective dimension is
finite. No such implication or general summand bound is asserted.

The finite presentation theorem and the two elementary algebra
examples are constructing-agent arguments, not independently audited.

## Canonical implications

Claim 27 records the finite additive presentation independently of
the wide-basis theorem. Finite syzygy type does not supply a finite
exact or resolving tail, and the rank of the relation lattice remains
the missing input for this approach to counting.
