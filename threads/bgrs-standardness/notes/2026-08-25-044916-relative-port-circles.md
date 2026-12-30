Date: 2026-08-25T04:49:16+09:00
Agent: codex
Type: theory

# The wall problem is simultaneous primitivity of disjoint port circles

## The two correction edges of a critical pair form one circle

Fix a grade excess `Delta` and a critical pair

```text
alpha : x -> m,        beta : m -> y,        alpha beta=0.
```

Suppose its core wall row in the lower ray `omega` has both faces

```text
e_alpha=(alpha,alpha'),       alpha' beta=omega,
e_beta =(beta,beta'),         alpha beta'=omega.           (1)
```

The criticality argument gives the familiar transit orientation: `alpha`
prohibits cotransit and `beta` prohibits transit.  There is therefore a unique
local lower ray `tau` at `m` for which

```text
alpha'=alpha tau,             beta'=tau beta.              (2)
```

Neither correction edge has an outer marked face at the other endpoint.  For
example, if `alpha'` also had the form `sigma alpha`, then ray associativity
would give

```text
alpha' beta=(sigma alpha)beta=sigma(alpha beta)=0,
```

contrary to (1).  The dual argument treats `beta'`.  Thus the two marked
edges meet at the marked zero-simplex `(m,tau)` and have their other faces
missing.  Their signed sum is the boundary of the core wall cell.

Adjoin a private base vertex at the two missing faces.  This is only an
augmentation by a contractible vertex--edge pair and does not change the
positive complex.  The two port edges and the private vertex then form a
literal circle `B_i`, and the core wall is a disc attached along `B_i`.
Because distinct critical pairs share no arrow, the circles may be taken
edge-disjoint.  Giving each pair its private augmentation prevents the
artificial common basepoint from creating mixed cycles.

Evidence status: **proved/agent**, using the critical transit orientation,
ray associativity, and the core-wall matching theorem.

## Relative-spine criterion

Let `S` be the union of the saturated stable marked-cover components met by a
finite obstruction, before the core wall discs are attached, and put

```text
B = disjoint union_i B_i.                                  (3)
```

The directed-cover theorem gives

```text
H_n(S;Z)=0 for n>=2,             H_1(S;Z) free.            (4)
```

Equivalently, each connected component of `S` is a `K(F,1)` for a free
group: its universal cover is simply connected and acyclic, hence
contractible by Hurewicz and Whitehead.

The long exact sequence of `(S,B)` now gives

```text
H_2(S,B;Z) = ker[H_1(B;Z) -> H_1(S;Z)],                   (5)
```

and the only possible torsion in `H_1(S,B;Z)` is the torsion of

```text
coker[H_1(B;Z) -> H_1(S;Z)].                              (6)
```

All the remaining `H_n(S,B;Z)`, `n>=3`, vanish.  Since the cellular groups
are free abelian, the relative stable complex contracts integrally to a graph
while fixing `B` exactly when

```text
i_* : H_1(B;Z) -> H_1(S;Z)
```

is a pure monomorphism.  Indeed, under this condition the relative homology
is free and concentrated in degrees zero and one, so Smith splitting gives a
chain contraction relative to `B`.  Conversely a relative graph spine makes
`i_*` visibly a pure monomorphism.

After such a contraction, each wall disc has a port edge which occurs in no
other two-cell.  Collapse that disc across the free edge.  Consequently:

> The full first-layer correction complex has no degree-two obstruction if
> the disjoint port circles map as a pure homology sublattice of the stable
> marked cover.

Over `F_p`, a support-minimal obstruction is therefore exactly a nonzero
element of

```text
ker[H_1(B;F_p) -> H_1(S;F_p)].                             (7)
```

An odd-primary obstruction can arise either from an integral kernel or from
an integral injection with non-pure image.  This is the precise simultaneous
primitivity statement which the earlier Mayer--Vietoris argument lacked.

Evidence status: **proved/agent**, using (4) and the elementary long exact
sequence and Smith splitting of a finite free chain complex.

## Audit limitation: purity is stronger than the campaign needs

The criterion above kills the entire relative cohomology group.  It is a
strong sufficient statement, not an equivalent reformulation of the main
standardness assertion.  If `i_*` is non-pure, (7) produces a possible
mod-`p` cohomology class, but the particular associative class defined by the
multiplicative base may still pair trivially with it.

That particular class has extra structure.  Before the centered gauge is
applied, the normed multiplicative base agrees exactly with `kP` on every
stable product.  Its first defect is supported only on the singular wall
discs, with normalized coefficient one in the relevant lower basis ray.
Gauge centering changes the representative cocycle but not its cohomology
class.  Thus for a dual relative cycle `z`, the actual obstruction pairing can
be computed in the original coordinates as the signed sum of the wall
coefficients of `z`.

Consequently there are now two legitimate targets:

1. prove the strong port-circle purity theorem; or
2. prove only that this normalized wall-sum functional vanishes on every
   odd-primary kernel in (7).

The second target is strictly weaker and must not be replaced silently by the
first.  In particular, the Smith-`3` fixture remains a test for a purity
argument, while an argument using the actual wall coefficients must instead
show why its dual vector cannot pair nontrivially with the normalized wall
class in a realizable multiplicative base.

Evidence status: **proved/agent** for this logical correction and the
description of the original-coordinate cocycle.

## Why one context cylinder does not suffice

For one wall, the category of its left and right whiskering contexts has the
identity context as an extremal object and is contractible.  This proves that
one occurrence development is harmless before its marked faces are
identified with the stable complex.  It does not prove purity of the entire
map (3): different wall developments can meet the same stable correction
track, and their simultaneous image in the free group can be non-primitive.

The four-column Smith-`3` block is the smallest algebraic model.  In the
present language it models two port circles whose homology vectors span a
sublattice of index three.  Any proposed graph-of-spaces proof must exclude
that marked immersion; contractibility of the two source circles' context
cylinders separately does not exclude it.

## Directed reduction of a single port cycle

There is nevertheless a useful uniform reduction on the directed cover.
Take a simple cycle in the upper critical-arrow support and contract every
maximal consistently oriented run to its composite ray.  The runs alternate
between common sources and common targets.

- With at least three sources and three sinks, comparison saturation either
  supplies a chord or the run rays form a closed Jans--Roiter chain.
- With two sources and two sinks, the chordless residue is the bipartite
  affine four-square.  If it has no wrong-arm factorization it is cleaving;
  otherwise that factorization is the required comparison chord.
- With one source and one sink, the two run rays lie in the same uniserial
  Hom flag.  A strict comparison is a chord, so the only chordless residue is
  an equality of the two paths: a stable contour all of whose boundary arrows
  are ports.

Thus an unfolded *single* port cycle reduces without a contour list to a
comparison, a fixed representation-infinite source, or a fully ported stable
contour.  The last alternative, and especially mod-`p` combinations of
several such cycles, is exactly the still-open simultaneous-purity problem.

Evidence status: **proved/agent** for the stated reduction, using the
one-sided chord-or-crown and affine-square lemmas.  No claim is made here that
the fully ported contour has already been reduced to one power return.

## Canonical implications

- Use purity of the port-circle map `H_1(B)->H_1(S)` as a strong sufficient
  target, while retaining the weaker option of killing only the normalized
  wall-sum class actually supplied by the multiplicative base.
- A relative graph/spine proof is valid after, not before, this purity is
  established.
- The terminal local object to analyze is a fully ported stable contour or a
  mod-`p` combination of such contours.  A rank-one repeated port is the
  existing power fold; the genuinely new case has several port circles.
