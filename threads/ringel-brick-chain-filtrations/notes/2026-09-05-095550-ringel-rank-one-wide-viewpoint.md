# Brick chain filtrations through rank-one wide subcategories

Date: 2026-09-05T09:55:50+09:00
Agent: Codex (GPT-6)

## Owner direction

The owner wants theory development around Ringel's brick chain filtrations
and *The brick chain complexity of an artin algebra*, including the analogy
with composition series obtained by replacing rank-one Serre subcategories
with rank-one wide subcategories. Numerical bounds are part of the existing
theory, but do not define this program's scope. This checkpoint establishes
the structural starting point; it does not authorize manuscript revision.

## Source-checked starting point

Sources: Claus Michael Ringel, *Brick chain filtrations*,
arXiv:2411.18427v4, local `source/bricks5.tex`; and *The brick chain complexity
of an artin algebra*, arXiv:2606.27879v1, local `source/complexity.tex`.
The public arXiv version histories checked on this date agree with these
local versions.

- The first paper defines the factors as objects of `E(B) = Filt(B)`
  (lines 178--195), identifies filtration terms as torsion parts determined
  by the ordered brick type (Section 2.2), and describes rank-one transitions
  between neighboring torsion classes (Theorem 2.7 and Section 7.5).
- A complete brick chain gives every module a unique compatible filtration
  (Theorem 11.2, lines 1622--1655). This provides a precise starting point for
  uniqueness relative to a chosen ordering, as distinct from independence
  of that ordering.
- Section 10.4 (lines 1539--1582) proves that filtrations restrict to direct
  summands and that every brick chain filtration is induced from a torsional
  one after adding suitable bricks as summands. The complexity paper's
  Section 1.3 explicitly explains why all filtrations should be studied.
- The complexity paper's Section 1.2 (lines 125--164) distinguishes the
  structure of `E(B)` from its numerical shadows: relative Loewy length and
  the self-extension dimension of `B`. Understanding the full homogeneous
  category is explicitly part of Ringel's proposed direction.
- Section 5.2 (lines 546--560) describes two kinds of filtrations of regular
  Kronecker modules: their decomposition by regular brick types and a
  filtration by the two ambient simples. Section 6.3 proves that all
  filtrations in another family have the same length; Section 6.5 gives
  modules with two separated possible lengths. A general Jordan--Hölder
  assertion for brick types or filtration length is therefore unavailable.

These are source-checked statements at `proved/literature`, not new results.

## The categorical interpretation

Here a wide subcategory is full, replete, extension-closed, and closed under
ambient kernels and cokernels. Its rank is the number of isomorphism classes
of its intrinsic simple objects. All categories considered are subcategories
of finite-length modules over an Artin algebra.

The standard semibrick/wide correspondence identifies a brick `B` with the
rank-one wide category `E(B)`; see the first paper, Section 12.6, and its use
of `E(B)` as an exact abelian category in Lemma 9.7. Conversely, a rank-one
wide category with simple object `B` is `E(B)`: its objects have finite
intrinsic composition series, and extension closure gives the reverse
inclusion. The ambient length bounds the intrinsic length of any fixed
object, even when this category has infinitely many indecomposables.

Thus a brick chain filtration assigns successive nonzero factors to
rank-one wide categories `E(B_i)` with `Hom(B_i,B_j)=0` for `i<j`.
Each factor has its own ordinary composition theory inside `E(B_i)`.
The outer filtration compares different such categories. For an ambient
simple `S`, `E(S)` is Serre; for a general brick it need not be.

One must distinguish refinements inside `E(B)` from ambient refinements.
A nonsimple ambient brick `B` is simple inside `E(B)`, but it admits
additional ambient brick chain filtrations (first paper, Section 10.3).

## A useful relative comparison

The following elementary consequence is `proved/agent`; no novelty claim is
made. For a wide inclusion `W` into `mod A` and `M` in `W`, write `c_W(M)`
for the minimum brick chain filtration length computed inside `W`.

Every intrinsic brick is an ambient brick because `W` is full. For a brick
`B` in `W`, extension closure and exactness identify `Filt_W(B)` with
`Filt_A(B)`. Consequently every brick chain filtration in `W` is an ambient
one and

```text
c_A(M) <= c_W(M).
```

The inequality can be arbitrarily strict. Over an algebraically closed
field, let `A` be the Kronecker algebra and choose distinct regular simple
bricks `R_1,...,R_t`, with `t >= 2`. Set

```text
W = Filt(R_1,...,R_t),     M = R_1 direct-sum ... direct-sum R_t.
```

The `R_i` form a semibrick, so `W` is wide and its simples are the `R_i`.
The object `M` is semisimple and multiplicity-free in `W`. Any subquotient
of `M` is semisimple in `W`, and a nonzero such subquotient homogeneous of
one brick type must be a sum of copies of one `R_i`. Multiplicity-freeness
then forces every homogeneous factor to be one `R_i`. Thus `c_W(M)=t`.

In `mod A`, the socle filtration has two homogeneous factors of the two
ambient simple types, so `c_A(M)<=2`. It cannot have length one: every
direct summand of an object in `E(B)` again lies in `E(B)`, and uniqueness
of homogeneous type would then make all the distinct `R_i` isomorphic to
`B`. Hence `c_A(M)=2`. This is the relative-category interpretation of
Ringel's Section 5.2, not a new Kronecker classification.

Even existence of an ambient refinement of a homogeneous factor does not
ensure compatibility with the other factors: a refined brick need not
inherit the required cross-Hom vanishings. Local replacement rules need
to preserve those conditions explicitly.

## Directions opened by this viewpoint

- Determine the structure of `E(B)` and its intrinsic radical and socle
  filtrations, including when it has a projective generator and can be
  modeled by a finite-dimensional local algebra. Do not assume a finite
  projective generator for every rank-one wide category.
- Compare filtrations through changes of complete brick chain. Seek exact
  hypotheses for local replacements, common refinements, or invariants
  preserved by such replacements. Rank-two wide subcategories are a
  candidate setting to test, not an established universal mechanism.
- Study dependence on the ambient wide category: which embeddings preserve
  filtrations, and which permit alternative decompositions through bricks
  outside the smaller category? The relative comparison above gives an
  explicit starting example.

## Canonical implications

The Ringel strand now has an owner-directed structural scope centered on
rank-one wide factors, their assembly, and comparison of filtrations.
The original field finiteness theorem and quantitative claims retain their
existing scope and status. No new conjecture is declared resolved.
