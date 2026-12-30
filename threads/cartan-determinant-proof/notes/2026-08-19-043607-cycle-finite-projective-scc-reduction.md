# Cycle-finite projective SCCs reduce to standard mesh corners

Date: 2026-08-19T04:36:07+09:00

Agent: codex; theorem and literature boundary supplied by internal agent
`ar_deformation_route`, audited by lead codex

## Status

The projective-SCC theorem is proved/agent over an algebraically closed
field.  The cycle-finite structure statements below are proved/literature at
the cited scopes.  The theorem complements rather than replaces Claim 53:
Claim 53's explicit induced-cycle hypothesis remains valid, while the present
theorem is the safe way to exploit cycle-finiteness when coarse
AR-component edges need not compose through the same projective.

## The individual-projective Hom graph

Let `A` be split basic and let `P_1,...,P_n` be its indecomposable
projectives.  Define `G_P(A)` on these individual projectives by

```text
i -> j       if i!=j and Hom_A(P_i,P_j)!=0.             (1)
```

Reversing every edge under the opposite module convention does not change
the strongly connected components (SCCs).

## Theorem

Let `A` be a finite-dimensional cycle-finite algebra of finite global
dimension over an algebraically closed field.  Assume that every SCC of
`G_P(A)` with at least two vertices is contained in one full standard
Auslander--Reiten component, standard in the mesh-category sense.  Then

```text
det C(A)=1.                                              (2)
```

It is enough to assume standardness for the AR components which actually
contain nontrivial projective SCCs.

### Proof

Topologically order the SCCs of `G_P(A)`.  The corresponding ordering of
primitive idempotents makes `A` and `C(A)` block triangular.  For an SCC
`S`, put

```text
B_S=e_S A e_S.                                          (3)
```

The ordinary-quiver vertex set `S` is convex.  Indeed, an arrow path with
endpoints in `S` gives an edge-by-edge path in `G_P(A)`; every intermediate
vertex is reachable from one endpoint and returns through the remainder of
the path and an SCC return path, so it belongs to `S`.  The convex-corner
theorem used in Claim 53 therefore gives

```text
gldim B_S<infinity.                                     (4)
```

Suppose `S` is nontrivial.  Any edge `0!=f:P_i->P_j` in `S` lies on a cycle
of nonzero nonisomorphisms, using an SCC return path.  Cycle-finiteness says
that `f` has finite radical depth.  Its nonzero class in some
`rad^r/rad^(r+1)` has a nonzero irreducible-path term, so `P_i` and `P_j`
belong to the same AR component.  Applying this along a connected spanning
subgraph puts all projectives of `S` in one AR component.

By hypothesis that component is full mesh-standard.  Restriction to the
finite vertex set `S`, retaining paths through omitted component vertices,
gives a positive mesh-length grading

```text
B_S=direct-sum_(d>=0)(B_S)_d,        (B_S)_0=k^|S|.     (5)
```

Mesh relations are homogeneous of length two.  Finite-dimensionality makes
the positive-degree ideal nilpotent and therefore equal to `rad B_S`.
Wilson--Saorin's graded Cartan theorem and (4) yield

```text
det C(B_S)=1.                                           (6)
```

If `S` is a singleton, (4) gives a one-simple finite-global-dimension
algebra.  Its positive one-by-one Cartan matrix is unimodular, hence is
`[1]`.  Multiplying the diagonal block determinants proves (2).

## Why the graph must use individual projectives

Claim 53 uses the coarser graph whose vertices are projective-containing AR
components.  Its theorem remains correct under its explicit hypothesis that
each SCC is a singleton or an **induced directed cycle** after parallel edges
are suppressed.  In such a cyclic block, a nonzero composable product of two
cross-component maps either returns to its starting standard component and
vanishes in its internal infinite radical, or creates a forbidden shortcut
edge.  Thus its cross ideal is square-zero.

What one may not infer is that cycle-finiteness makes this coarse component
graph acyclic.  Consecutive coarse edges can use different projectives and
need not concatenate to a module cycle.  The individual graph (1) is what
makes the cycle-finite argument legitimate.

## Finite cyclic components

Malicki--de la Pena--Skowronski prove that the faithful algebra of a finite
cycle-finite cyclic component is generalized double tilted and that the
component is the finite core of its unique almost-acyclic connecting
component.  The support is a convex corner.  Their theorem supplies only a
**generalized-standard** connecting component, not a full mesh-standard one;
generalized double tilted algebras may have finite or infinite global
dimension.

Therefore the theorem above settles such a support whenever the connecting
component containing its nontrivial projective SCC is mesh-standard.  The
exact finite-cyclic residue is a nontrivial projective SCC inside the finite
core of a generalized-standard connecting component not known to be
standard.  The tilted quotient algebras on the two sides overlap and do not
give a Cartan-factorization or recollement that removes this residue.

## Infinite cyclic components

For an infinite cycle-finite cyclic component, the finite-cycles structure
theorem gives disjoint coherent cofinite pieces with generalized-multicoil
faithful algebras and a finite remainder with representation-finite support.
Generalized multicoil enlargements are triangular.  Hence a nontrivial
projective SCC cannot lie wholly inside one coherent multicoil piece, and one
wholly inside the finite remainder is covered by Claim 52.  Any unresolved
SCC must straddle the finite noncoherent interface between these pieces and
the remainder.  The checked theorem does not identify the whole support with
one triangular multicoil algebra, so this interface case is not removed.

Thus the remaining cycle-finite obstruction is sharply localized to:

1. a nonstandard finite core of a generalized double tilted support; or
2. a projective SCC crossing the noncoherent boundary of the infinite
   generalized-multicoil decomposition.

## Scope guards and sources

- Malicki--de la Pena--Skowronski, *Finite cycles of indecomposable
  modules*, arXiv:1306.0929v1: cycles and cycle-finiteness at source lines
  101--133; infinite-component decomposition at lines 269--279;
  generalized-double-tilted theorem at lines 331--337; convex support at
  lines 343--350.
- Malicki--Skowronski, *The structure and homological properties of
  generalized standard Auslander--Reiten components*, arXiv:1802.02773v1,
  source lines 209--228 and 1622--1650, for the distinction between standard
  and generalized standard and the generalized-double-tilted scope.
- Assem--Bustamante--Le Meur, *Coverings of Laura Algebras: The Standard
  Case*, arXiv:0808.1251, treats standardness of the connecting component as
  an additional hypothesis.
- The triangular generalized-multicoil statement is cited immediately before
  Theorem 4.7 on printed page 17 of the public chapter *Cycle-finite module
  categories*, from Malicki--Skowronski, Corollary B.
- The convex-corner, mesh-grading, and Wilson--Saorin inputs are those already
  audited in Claims 52--53.

The cyclic Nakayama/Auslander algebra of `k[epsilon]/(epsilon^2)` is a useful
guard: it is representation-finite, cycle-finite, and of global dimension
two; its two projectives form a nontrivial Hom-SCC, and one cross round trip
is a nonzero socle path.  Thus finite global dimension plus cycle-finiteness
forces neither an acyclic projective graph nor a return-free cut.  Standard
SCC provenance is the operative positive hypothesis.

Dependencies: cartan-determinant-proof:52,
cartan-determinant-proof:53, and the cited cycle-finite structure theorems.

## Canonical implications

- Add the projective-SCC theorem as a new durable claim.
- Keep Claim 53, but define its chordless cyclic SCC as induced and avoid any
  claim that cycle-finiteness makes the coarse component graph acyclic.
- Record the two localized cycle-finite residues above as the exact AR route
  boundary.
