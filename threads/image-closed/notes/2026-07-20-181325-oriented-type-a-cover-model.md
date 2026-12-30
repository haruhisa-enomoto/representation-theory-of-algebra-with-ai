Date: 2026-07-20T18:13:25+09:00
Agent: codex
Type: theorem
Strand: orientation-sensitive Dynkin models / O5

# The oriented-overlap model for image closure in type A

Let `Q` be an arbitrary orientation of the path on vertices `1,...,n`, over
an arbitrary field, and write `M_I=M[a,b]` for the thin interval
representation supported on `I=[a,b]`.  This note gives an explicit
orientation-sensitive rule for `q`, `s`, and `h=q meet s` on interval
collections.

## 1. Admissible oriented overlaps

For `I=[c,d]` and `J=[a,b]`, write `I => J` when `I intersect J` is
nonempty and the following boundary conditions hold:

- if `c<a`, the edge `a-1--a` is oriented `a -> a-1`; if `a<c`, the edge
  `c-1--c` is oriented `c-1 -> c`;
- if `d>b`, the edge `b--b+1` is oriented `b -> b+1`; if `b>d`, the edge
  `d--d+1` is oriented `d+1 -> d`.

Conditions whose endpoints agree are omitted.

**Lemma A-Hom (oriented-overlap Hom rule).**

    Hom_Q(M_I,M_J) != 0  iff  I => J.                            (1)

When nonzero, this Hom-space is one-dimensional and every nonzero map has
image `M_(I intersect J)`.

Proof. A morphism has scalar components on the common support. Since the
overlap is connected, commutativity makes all its nonzero components the
same scalar. At each boundary of the overlap, one of the two representations
vanishes on the adjacent vertex. In the four possible left/right mismatches,
commutativity either holds automatically or forces the common scalar to
zero; the non-forcing orientations are exactly the four displayed boundary
conditions. Conversely those conditions make the constant-scalar map on
the overlap, zero elsewhere, a morphism. Its image is the overlap interval.

## 2. Source and sink covers

Let `src(J)` and `snk(J)` be the sources and sinks of the oriented subpath
on `J`. Thus

    top M_J = direct_sum_(x in src(J)) S_x,
    soc M_J = direct_sum_(y in snk(J)) S_y.

For a collection `C` of intervals:

- `C` **q-covers** `J` if, for every `x in src(J)`, some `I in C` satisfies
  `I => J` and contains `x`;
- `C` **s-covers** `J` if, for every `y in snk(J)`, some `I in C` satisfies
  `J => I` and contains `y`.

**Theorem A-OC (oriented-cover closure rule).** For every interval `J`,

    M_J in Gen C    iff C q-covers J,
    M_J in Cogen C  iff C s-covers J,
    M_J in icl(C)   iff C both q-covers and s-covers J.           (2)

Proof. By Lemma A-Hom, the trace of `C` in `M_J` is the subrepresentation
whose support is the union of the admissible overlaps `I intersect J`, for
`I in C` with `I => J`. A subrepresentation of `M_J` is all of `M_J` iff
its support contains every source of the induced oriented path: stability
along arrows then propagates from those sources to every vertex. This is the
q-clause.

Dually, take the joint evaluation map from `M_J` to the direct sum of all
targets `M_I`, `I in C`. Its kernel is zero iff it meets `soc M_J`
trivially, since every nonzero submodule contains a simple submodule. On the
sink summand `S_y`, the joint map is nonzero precisely when some admissible
map `M_J -> M_I` has `y in I`. This is exactly the s-cover condition.
Intersecting the two clauses gives the h-clause.

**Circuit corollary.** The q-stems rooted at `J` are precisely the
inclusion-minimal interval families whose admissible overlaps cover
`src(J)`. The s-stems are the analogous minimal covers of `snk(J)` in the
opposite Hom direction. The h-stems are the inclusion-minimal unions of one
cover of each kind. Thus all rooted circuits of `L_I(kQ)` reduce to finite
set-cover problems on the sources and sinks of intervals.

**Closed-family corollary.** A collection `C` represents an image-closed
subcategory iff it contains every interval which it both q-covers and
s-covers.

## 3. Equioriented specialization and flip locality

If every arrow points right, then

    [c,d] => [a,b]  iff  a <= c <= b <= d.                       (3)

The interval `[a,b]` has source `a` and sink `b`. Hence `C` q-covers it iff
`C` contains `[a,d]` for some `d>=b`, while `C` s-covers it iff `C`
contains `[c,b]` for some `c<=a`. These two intervals intersect in `[a,b]`.
Consequently (2) reduces exactly to closure of interval families under
nonempty intersections.

If one arrow `p--p+1` is flipped, (1) changes only for overlaps having that
edge as a support boundary. The source and sink sets change only for
intervals containing the edge, and only at `p,p+1`. Formula (2) therefore
gives an explicit local source/sink-flip rule without recomputing Gen and
Cogen from all module maps.

## Canonical implications

- The type-A part of O5 is resolved for every orientation and every field.
- The remaining combinatorial-model problem is a D-type analogue and the
  structural exploitation of the local flip rule.
