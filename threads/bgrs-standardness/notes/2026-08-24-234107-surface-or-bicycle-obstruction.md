Date: 2026-08-24T23:41:07+09:00
Agent: codex
Type: theory

# A surface-or-bicycle model for the obstruction

## The integral gate complex

Use a normed multiplicative basis and filter the difference between its base
category and the ray category by radical depth.  At the first nonzero layer,
let

```text
C^1 --d--> C^2 --a--> C^3
```

be the finite normalized Hochschild--Mitchell gate: `C^1` consists of
elementary lowering coefficients `h(s)=s'`, `C^2` of product-defect slots, and
`C^3` of associativity slots.  Multiplicativity of the two base tables makes
all matrix entries integral.  The first-layer associativity equation gives
`a d=0`.

For a defect slot `(u,v;omega)`, the corresponding row of `d` is

```text
h(u)v + u h(v) - h(uv).                                  (1)
```

Ray cancellation makes each displayed face unique when it exists.  Thus the
transpose boundary of a basis element of `(C^2)^*` has at most three faces,
with coefficients `+1,+1,-1`.  If two faces are the same elementary
correction, their coefficients add to `+2`; this is a folded face.  Zero ray
products simply have no output face.

Over a field `k`, failure of a first-layer cocycle to lie in `im d` is dual to
a nonzero class in

```text
H_2((C^*)_k) = ker(d^*) / im(a^*).                        (2)
```

Consequently a support-minimal obstruction may be represented by a weighted
2-cycle whose tiles have at most three signed faces.  This is an exact dual
reformulation.  Preferred-factorization/Fox stabilization amounts to adding
or deleting contractible gate pairs and does not change (2).

## Topological unfolding lemma

The following elementary lemma applies to any integral triangular gate
complex, independently of ray categories.

### Lemma

Let `C_*` be an integral chain complex whose 2-generators have at most three
signed faces, each of coefficient `+1` or `-1`; repeated faces are allowed.
Then:

1. Every rational 2-cycle, after clearing denominators, is represented by a
   finite collection of oriented triangle sheets whose boundary edges are
   paired with opposite orientations.  Splitting singular vertices if
   necessary gives a finite collection of oriented surfaces mapping to the
   gate complex.  Over any characteristic-zero field, the cycle and homology
   spaces are obtained from their rational versions by scalar extension.
2. For a cycle over `F_p`, choose integer representatives of its coefficients
   and take that many signed copies of each triangle.  At every face, all
   oppositely oriented sheets can be paired.  The unpaired sheets occur in
   groups of exactly `p` with the same orientation.  Hence the result is a
   union of surfaces away from finitely many `p`-fold singular edges.  The
   statement over any field of characteristic `p` follows by scalar extension
   from `F_p`.
3. For `p=2`, a group of two same-oriented sheets may instead be paired by an
   orientation-reversing gluing.  It therefore produces an ordinary
   nonorientable surface rather than a branching edge.

### Proof

For a rational cycle, clear denominators.  The cycle condition says that, at
each face, the signed number of incident sheets is zero.  Pair positive with
negative occurrences.  Every sheet edge is then in one pair.  The resulting
triangle complex is a 2-dimensional pseudomanifold; separating the components
of each vertex link makes it a disjoint union of surfaces without changing its
map or chain.  Since the matrices are integral, kernels, images and homology
commute with extension from `Q` to a characteristic-zero field.

For an `F_p` cycle, the same signed incidence number is only known to be zero
modulo `p`.  After maximal opposite pairing, its absolute value is therefore a
multiple of `p`; partition the unpaired occurrences into groups of `p`.  Flat
scalar extension from `F_p` gives the assertion over every characteristic-`p`
field.  When `p=2`, identifying the two remaining edges reverses the local
orientation and gives the third assertion.

Evidence status: **proved/agent**.

## Why characteristic two is topologically distinguished

For a connected compact surface `S`, the top cohomology with constant field
coefficients is

```text
H^2(S;k) = 0                         if S has boundary,
H^2(S;k) = k                         if S is closed and orientable,
H^2(S;k) = k/2k                      if S is closed and nonorientable.
```

The last formula follows by transporting a local orientation once around an
orientation-reversing loop: the top generator is identified with its
negative.  Thus a nonorientable closed core contributes only in
characteristic two.  Similarly, the two-cell complex obtained by attaching a
disc to a circle by a degree-`q` map has top cohomology `k/qk`.  Its cellular
boundary is the one-by-one matrix `(q)`, the same winding coefficient as an
order-`q` bicycle.

These observations do not yet identify every labeled gate core with a surface
or a Moore cell.  They explain, without a contour list, why the only terminal
mechanisms expected in a representation-finite core are an orientation fold
and a power fold.

## Remaining labeled-surface theorem

It is enough to prove the following representation-theoretic assembly result.

> After contractible factorization gates are removed, every support-minimal
> homology class in the ray-lowering gate complex unfolds either to (i) an
> oriented labeled surface containing a factorization chord or a closed
> Jans--Roiter chain, (ii) a nonorientable surface obtained from order-two
> folds, or (iii) a `q`-fold singular edge whose labeled neighborhood contains
> an order-`q` bicycle or a fixed cleaving representation-infinite fork.

Case (i) is zero or impossible in a representation-finite ray category by the
existing chord/crown and no-closed-chain inputs.  Case (iii) is impossible for
`q>=3` by the higher-bicycle exclusion.  Case (ii) has no top obstruction when
`2` is invertible.  This would complete the characteristic-not-two theorem.

The unproved phrase is “the labeled neighborhood contains”: an abstract
`p`-fold singular edge need not be a bicycle without using the uniserial ray
labels.  The chord-or-thin transit lemma supplies the first local link
condition, but a global link/vertex assembly argument is still required.

## Literature comparison

Martinez-Villa and de la Pena, *Multiplicative Basis for Algebras Whose
Universal Cover Has No Oriented Cycles*, J. Algebra 87 (1984), 389--395,
construct an explicit chain complex and use freeness of the fundamental group
to normalize an almost multiplicative basis; see the local derivative
`references/derived/text/martinezvilla-pena-multiplicative-basis-universal-cover.txt`,
pp. 391--395.  Bretscher--Gabriel use the analogous simplicial complex for the
standard form.  Those arguments begin after the relevant cover is acyclic and
therefore do not prove ray standardness.  The gate complex above is the
relative complex which retains the singular zero-product faces omitted by
their scalar complex; precisely those faces carry the surface folds.

## Canonical implications

The preferred conceptual target is now a labeled surface-or-bicycle theorem,
not a classification of non-deep contour shapes.  The terminal algebraic
topology is proved.  What remains is to promote the chord-or-thin local lemma
to the link condition saying that every minimal labeled 2-cycle is a surface,
an order-two orientation fold, or a higher bicycle singularity.
