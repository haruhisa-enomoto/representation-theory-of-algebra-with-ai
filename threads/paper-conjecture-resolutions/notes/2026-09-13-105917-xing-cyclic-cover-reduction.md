# Xing's derived-closure conjecture: cyclic descent and its remaining gap

Date: 2026-09-13T10:59:17+09:00
Agent: /root

## Mandate and target

The owner released the symplectic target as too geometric and requested the
next conjecture in representation theory proper. The selected target is
Bohan Xing, *Two-term tilting complexes of biserial fractional Brauer graph
algebras*, arXiv:2605.27738v1, formally labelled Conjecture 1.3:

> If a basic algebra is derived equivalent to a biserial fractional Brauer
> graph algebra, it is itself a biserial fractional Brauer graph algebra.

The source is `Tilting-FMS-260527.tex`, lines 452–458; the standing field
convention is algebraically closed, with no characteristic exclusion
(line 473). These are finite-dimensional self-injective special biserial
algebras, with specified scalar-free path relations, not arbitrary algebras
attached to a geometric variety. The full conjecture includes both admissible
and non-admissible fractional Brauer graphs. The owner authorizes theoretical
proofs, literature, exact computation, and eligible pivots; existing exclusions
remain in force. Success requires an agent proof or substantive certified
refutation of this full statement. A durable obstruction also permits handoff.
No manuscript editing is allocated.

The source already proves the tilting-discrete case and closure along its
irreducible tilting mutations (lines 2948–2953). Searching only such mutations
would remain within a class already known to satisfy the conjecture.

## Outcome

The full conjecture remains **open**. The result proved below, at
**proved/agent**, removes mutation-connectedness from the *descent step* for
admissible algebras. Every derived target in that subclass has a free cyclic
Nakayama action whose orbit algebra is an ordinary Brauer graph algebra.
This is a necessary structural reduction, not a proof of derived closure.

A second result exhibits a 12-dimensional self-injective algebra with just
such a free cyclic Nakayama action and Brauer graph orbit algebra that is
not even stably biserial. Thus ascending from the orbit algebra alone is
invalid. Derived targets have the additional stably-biserial constraint;
that constraint cannot be discarded. No counterexample to Xing is asserted.

## Descent theorem

Let k be algebraically closed. Let A be a connected admissible biserial
fractional Brauer graph algebra. Let S be the twisting functor associated to
its specified Nakayama automorphism (invert the automorphism if required by
the right-module convention). It is a Serre functor on K^b(proj A), and can be
chosen strictly periodic, `S^r=Id`, where r is the order of that automorphism.
Admissibility means that the cyclic action is free on the primitive
idempotents; all Nakayama permutation cycles have length r. Let R be the
basic orbit algebra, which is the reduced ordinary Brauer graph algebra.

**Theorem.** For every basic algebra B derived equivalent to A, B admits a
Nakayama automorphism g of order r which acts freely on a complete set of
primitive orthogonal idempotents. Its basic orbit algebra `B/<g>` is derived
equivalent to R and is therefore a Brauer graph algebra. This statement holds
also when the characteristic divides r.

Here an orbit algebra is the algebra of the orbit category on one
representative of each primitive-projective orbit. It is not the invariant
subalgebra and not a quotient by an ideal of B.

### Proof

Choose a basic tilting complex T over A with `End(T) ≅ B`. Derived invariance
of self-injectivity implies that B is self-injective. Intertwining of Serre
functors gives `S(T) ≅ T`. Moreover, Xi–Zhang's conjugacy theorem for Nakayama
permutations implies that S acts on the indecomposable summands of T with
all orbits of length exactly r.

Choose one complex T_i in each orbit and replace T by the isomorphic complex

```text
T* = direct_sum_i direct_sum_(j=0)^(r−1) S^j T_i.
```

One may work with bounded projective representatives and with S defined by
literal twisting, so `S^r=Id` on complexes and maps. The displayed sum has a
canonical cyclic reindexing isomorphism `theta:T*→S(T*)`. Its r-fold cyclic
composite is the identity. Conjugating the action of S on endomorphisms by
theta gives an automorphism of End(T*) of order r; it rotates the primitive
idempotents freely.

This automorphism or its inverse is a Nakayama automorphism. Indeed, let
`tr:Hom(T*,S(T*))→k` be the Serre trace. The functional
`lambda(a)=tr(theta a)` is Frobenius, since the Serre pairing is perfect and
theta is invertible. Serre trace naturality identifies its Nakayama
automorphism with the indicated conjugated S-action (up to inversion
according to the multiplication convention). Inverting the cyclic generator
does not change its orbit algebra. Write g for the Nakayama choice.

Let F be push-down from the projective category of A to that of R, extended
termwise to bounded complexes. The covering identity is

```text
Hom_K(R)(F X,F Y[m]) ≅ direct_sum_(j=0)^(r−1) Hom_K(A)(X,S^j Y[m]).
```

To check it here, first decompose maps between pushed-down projectives by
their cyclic degree. Differentials have degree zero, so the decomposition
commutes with the differential of the Hom complex. Passing to degree-zero
cohomology gives the displayed formula, including the quotient by homotopies.
This is a finite direct-sum decomposition; no averaging or division by r
is involved.

Put `U=direct_sum_i F T_i`. For m≠0, every summand on the right vanishes by
tilting of T*, so U has no shifted self-extensions. Since A belongs to
thick(T*), F(A) belongs to thick(U). The object F(A) contains every
indecomposable projective R-module. Thus U generates K^b(proj R), and U is
a tilting complex.

For completeness, U is basic. In the full endomorphism algebra of T*, maps
between distinct indecomposable summands lie in its radical. In the orbit
endomorphism algebra the sum of these components, together with the radicals
of the degree-zero local endomorphism rings, is a nilpotent ideal: products
lift to products in the radical of End(T*), and twisting preserves this
radical. The quotient is one copy of k for each chosen T_i. Consequently
these F T_i remain indecomposable and pairwise non-isomorphic.

The covering identity respects composition. It therefore identifies
`End_R(U)` with the basic orbit algebra `B/<g>`. Since U is tilting, this
algebra is derived equivalent to R. Antipov–Zvonareva's closure theorem for
ordinary Brauer graph algebras now proves the conclusion. This argument has
no characteristic restriction. ∎

When A is not a radical-square-zero Nakayama algebra, a further necessary
condition is that B is stably biserial: derived equivalence of self-injective
algebras induces stable equivalence, to which Antipov–Zvonareva's theorem
applies. The radical-square-zero Nakayama cases are already in the source's
tilting-discrete range.

## Why the converse covering shortcut fails

The following construction works over every field of characteristic different
from two. Set

```text
R = k<x,y>/(xy,yx,x³−y³).
```

It is the Brauer graph algebra of a single edge whose two endpoints both have
multiplicity three. Its basis is `1,x,y,x²,y²,z`, with `z=x³=y³`.
Give R a Z/2 grading via the involution `x↦−y, y↦−x`. Equivalently, set
`u=x−y` of degree zero and `v=x+y` of degree one. Then

```text
R ≅ k<u,v>/(uv−vu,u²−v²,u³),
```

with homogeneous socle `k u²v` in degree one. The inverse substitution is
`x=(v+u)/2`, `y=(v−u)/2`.

Its grading cover B has vertices 0,1, loops `u_i:i→i`, arrows
`v_i:i→i+1` (indices modulo two), and relations

```text
u_i² = v_i v_(i+1),
u_i v_i = v_i u_(i+1),
u_i³ = 0,                 i=0,1.
```

Paths are multiplied in traversal order and modules are right modules. Each
projective e_i B has the six-element basis

```text
e_i, u_i, v_i, u_i², u_i v_i, u_i² v_i.
```

All paths of length four vanish. The last basis vector spans its socle, which
is the simple at i+1. The linear functional equal to one on each `u_i²v_i`
and zero on the other basis vectors is Frobenius: the products on successive
radical degrees give nondegenerate pairings, namely between e_i and the
opposite-ended socle, between u_i and u_i v_i, and between v_i and
u_(i+1)². Its Nakayama automorphism is the deck shift `i↦i+1` on vertices
and arrows. Alternatively, this follows directly from commutativity of R
and the degree-one support of its symmetric trace. Thus B is self-injective,
and this Nakayama automorphism has order two and acts freely on vertices.
Its orbit algebra is R.

Nevertheless B is not stably biserial. In every admissible presentation,
there is one loop and one crossing arrow at each vertex, because each of the
corresponding radical/radical-square spaces is one-dimensional. Both products
`u_i²` and `u_i v_i` are nonzero modulo radical cubed: each has a nonzero
extension to length three. Since the socle equals radical cubed, the arrow
u_i has two continuations surviving modulo the socle. Replacing arrows by
nonzero scalar multiples plus radical-square terms cannot change this fact
modulo radical cubed. It violates condition (b) in the definition of stably
biserial algebras, so no alternative presentation repairs it.

The [QPA certificate](../../../results/paper-conjecture-resolutions/xing-cover-2026-09-13.md)
checks dimension, injectivity of the projectives, their socles and radical
layers, and the two surviving continuations over Q, GF(3), and GF(5). The
argument above supplies the unrestricted characteristic-≠2 assertion.

## Exact remaining gap

The descent theorem produces a cyclic grading on the Brauer graph algebra
`B/<g>`, but it does not produce a homogeneous presentation by the standard
Brauer graph arrows and path relations. Such a presentation would allow the
relations to be lifted and compared with fractional Brauer graph relations.
The example shows that an arbitrary cyclic grading with homogeneous socle in
generator degree need not have this property, even though its cover is
self-injective with the required free Nakayama permutation.

For actual derived targets the cover is also stably biserial. It remains to
prove that this extra condition forces the required homogeneous normal form,
or to find a derived target for which it fails. This is a concrete unresolved
algebraic step, not a consequence of the ordinary Brauer graph closure theorem.
The non-admissible case adds stabilizers of order two and is not covered by
the descent theorem as stated. Neither admissibility nor a restriction on
characteristic may silently replace the full conjecture's scope.

## Sources and selection audit

The local catalog and the owning thread's settled index, ledger, claims and
notes were checked before selection. The only prior exact-target entry was
the September 5 shortlist. The September 13 forward-citation query completed
on both providers: Semantic Scholar returned Xing's invariants paper,
arXiv:2604.06557v2, and OpenAlex returned zero works. That follow-up still
calls closure conjectural (`ad-FMS-der-260530.tex`, line 230), and its proof
at line 821 assumes both algebras are already admissible fractional Brauer
graph algebras. It does not establish the normal form missing here. Public
searches found no full settlement; provider completeness is not exhaustive
literature coverage.

Load-bearing sources checked in versioned TeX:

- Xing, arXiv:2605.27738v1, `Tilting-FMS-260527.tex`: definition and relations
  550–612; self-injectivity and the explicit Nakayama automorphism 620–628;
  uniform half-edge orbit lengths 648–653; admissible reduction 1080–1089;
  existing tilting-discrete closure 2948–2953.
- Xi–Zhang, *Self-injective algebras under derived equivalences*,
  arXiv:2310.04012v3, `arxiv-source.tex`: conjugate Nakayama permutations
  328–330; intertwining of derived Nakayama functors 337–340;
  derived invariance of self-injectivity 445–453.
- Antipov–Zvonareva, *Brauer graph algebras are closed under derived
  equivalence*, arXiv:1908.09645v3, `arxiv-source.tex`, 123–125,
  Corollary `CorClosed`.
- Antipov–Zvonareva, *On stably biserial algebras and the Auslander–Reiten
  conjecture for special biserial algebras*, arXiv:1711.05021v1,
  `stab.tex`: definition 117–130; stable-closure theorem 1237–1241.

## Canonical implications

Record the admissible descent theorem and the failure of the unrestricted
covering shortcut at proved/agent. Keep Xing's full Conjecture 1.3 open and
outside the settled-conjecture index. The symplectic target is released by
owner direction; its earlier correction is retained. The present handoff is
a structural reduction with a certified obstruction, not a conjecture
resolution.
