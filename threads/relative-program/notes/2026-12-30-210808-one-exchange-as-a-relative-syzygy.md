# What one exchange does to the missing summand

Date: 2026-12-30T21:08:08+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## 1. The arrows and the two approximation sequences

Let C be an essentially small, idempotent complete extriangulated
category, Hom-finite over a commutative Artinian ring with bilinear
extensions. A vertex means a full additive family closed under
isomorphisms and summands, with n indecomposable types. We write
families as lists of types, leaving additive closure implicit. For
modules all sequences below are short exact, with the two zeros
suppressed.

In the [graph of hereditary subcategories](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md)
one draws A → B if the following two kinds of conflations exist.

    y → a₀ → a₁       for each y in B, with a₀,a₁ in A,
    b₁ → b₀ → x       for each x in A, with b₁,b₀ in B.

In either kind all maps from the first term to A must extend
across the first arrow and all maps from B to the last term
must lift through the last arrow. Thus the first map in the
first row is a left A-approximation, and the last map in the
second row is a right B-approximation.

Count these rows at indecomposable arguments, after minimizing
the respective approximations. Drop the split rows and count
isomorphic rows only once. This is the count suggested by
the display of the graph. Without these conventions a direct
sum can package several rows into one. For a given argument
the minimal row is unique up to isomorphism. Indeed the
corresponding approximation is unique and determines its
conflation. Removing a redundant summand of an approximation
just removes a split summand of the row.

Put r = |A ∖ B| = |B ∖ A|. If d counts these rows, then

    r ≤ d ≤ 2r,          d = 1   ⇔   r = 1.

Indeed the minimal row splits exactly on shared types, and
the r rows from the first list have distinct first terms.
For r = 1 the two lists give the same row by the mutation
rule below. These statements need no assumption about a
closed vertex anywhere in the component.

## 2. Fix n−1 summands

Fix R of size n−1 and write Aₓ for R together with one more
indecomposable x. Draw only arrows changing that last summand.
The following rule applies in arbitrary representation type.

**Mutation rule.** For x,y outside R the nonidentity arrow
Aₓ → Aᵧ is equivalent to a conflation

    y ─i→ r ─p→ x,                  r in R,                       (1)

where i is a left R-approximation and p a right R-approximation,
together with the vanishing

    (C/[R])(y,x) = 0.                                             (2)

Here [R] consists of the maps factoring through R. Both
approximations are automatically minimal. Equivalently take a
minimal right R-approximation of x, require it to be a deflation,
and on its first term test left approximation and (2). In that
test the first term must be indecomposable and outside R. There
is at most one successor and at most one predecessor for that
fixed R. In particular the graph with R fixed consists of
directed chains and directed cycles, allowing isolated vertices
and infinite chains. Opposites reverse it.

Indeed the [one-summand calculation](2026-12-30-161238-a-hereditary-category-is-determined-by-its-two-boundaries.md#4-detecting-a-missing-subobject-by-exchanging-one-summand)
gives (1) with all the required tests for Aₓ and Aᵧ. The one
extra test beyond approximation by R, on either side, says that
all maps y → x factor through r. This is (2), since a map
factoring through R factors through i as well as p. Conversely
(1) and (2) give the two rows simultaneously, and identities
supply the shared summands. Nonminimality on one side would
split a nonzero summand of R off y or x, which is impossible.
Condition (2) itself rules out x ≅ y.

This gives a relative syzygy description without a choice of
coordinates. Retain conflations exact under both Hom(R,−) and
Hom(−,R), meaning surjectivity at the last place of each Hom
sequence. These form the intersection of the pullback and
pushforward substructures, so R is projective-injective there.
Whenever (1) exists, y is the syzygy of x given by this
projective deflation, and x the corresponding cosyzygy.
There is no assertion that R supplies deflations onto all of C.
Condition (2) selects the allowed steps of this partial operation.

In fact for every z the extension class δ of (1) induces

    (C/[R])(z,x) ≅ E'(z,y),          (C/[R])(y,z) ≅ E'(x,z),

where E' denotes the retained extensions. Apply the two Hom
sequences in the retained structure and use the approximations
to identify the two images. In particular (2) is equivalent to
rigidity of y there, and also to rigidity of x there. The
quotient endomorphism rings of x and y are isomorphic. The
isomorphism matches f on x with g on y by f*δ = g_*δ, where
the star after a map denotes pullback. The displays give
existence and uniqueness modulo [R], and commutation of the
two actions gives multiplicativity.

If only one type is omitted in finite type, an arrow from the
family missing y to the family missing x has x = τ⁻¹y by the
[one-omission theorem](2026-12-30-163321-omitting-one-indecomposable-gives-the-auslander-reiten-chains.md).
Here y is added and x is removed. With more omissions the
middle term is specified by R rather than the entire ambient
category.

## 3. Three small examples over any field

Use interval notation for right modules on 1 → 2 → 3. Thus
13 has dimension (1,1,1). The intervals are the six
indecomposables, and Hom([i,j],[p,q]) is one-dimensional if
p ≤ i ≤ q ≤ j and zero otherwise, by the arrow squares.

**A component without either closure.** At size two take

    {1,13}   →   {23,13}.

The exchange row is 23 → 13 → 1, by the Hom rule. The first
family consists of injectives and hence admits no incoming
exchange. The last consists of projectives and admits no
outgoing exchange. The common summand 13 is projective-injective.
In fact it cannot be removed in any outgoing arrow from either
family, since a deflation onto it splits. Every incoming arrow has it in its source as well,
since an inflation out of it splits. Thus every incident nonidentity arrow changes just
one summand and the mutation rule gives the entire component.
The source misses the quotient 12 of 13, and the sink misses
the subobject 3 of 13. The two other closure failures also
follow from the nonsplit exchange.

**The counts d and r can differ.** There is an arrow

    {1,2,12,13}   →   {1,3,23,13}.

Its three distinct minimal rows are

    3  → 13     → 12,
    23 → 13 ⊕ 2 → 12,
    3  → 23     → 2.

The middle row uses the inclusion and quotient from 23,
followed by the difference of the maps to 12. The Hom rule
checks the extension and lifting tests in all three rows.
The first two are the left approximations at 3 and 23. The
first and last are the right approximations at 12 and 2.
Thus r = 2 and d = 3. There is an intermediate vertex
{1,2,23,13}, obtained by the middle row and followed by the
last row.

**A cycle of single exchanges.** Take the oriented cycle
on m ≥ 2 vertices with all length-two paths zero. The
indecomposables are the simples Sᵢ and the length-two
projectives Pᵢ, also injective. Indeed at each vertex split
the kernel of the outgoing map into the preceding image and
a complement, then choose a complement to the kernel. The
last summand maps isomorphically onto the next image.
At size 2m−1 the vertices omitting Sᵢ form a directed m-cycle,
since Sᵢ₊₁ → Pᵢ → Sᵢ is almost split (indices modulo m).
This is already a cycle for the graph restricted to single
exchanges. Neither closed family occurs on it.

## Canonical implications

The local rule identifies the single exchanges with rigid relative
syzygy steps after fixing the other summands. Counting minimal rows
detects them exactly. The existence of abstract sources and sinks
alone cannot detect the two closures, even in linear type A₃.
