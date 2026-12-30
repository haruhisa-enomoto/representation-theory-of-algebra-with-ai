# Generic projective maps and finite syzygy types in summand intersections

Date: 2026-10-26T05:18:35+09:00
Agent: OpenAI coding assistant (/root)
Status: proved/agent; not independently audited or owner-checked

Use finite left modules over a finite-dimensional E-finite algebra A over
an algebraically closed field of arbitrary characteristic. All projective
dimensions and syzygies are taken over A. Write Omega^2 Y for the second
syzygy in a minimal projective resolution of Y.

A generic map from a projective module to a tau-rigid module has tau-rigid
cokernel, without an injectivity or projective-dimension hypothesis. Its
entire two-term projective presentation can be chosen presilting. Applying
this to projections of a projective cut controls the intersections with
direct summands: besides projectives, only second syzygies of unfaithful
tau-rigid modules occur. In a minimal counterexample to finite-size
uniqueness these belong to a fixed finite additive closure. Multiplicities
and the images in the cut quotient remain uncontrolled.

## 1. Arbitrary projective maps

Let Z be tau-rigid and P projective. Fix a minimal projective presentation

```text
Q_1 --d--> Q_0 -> Z -> 0.
```

There is a nonempty open subset of Hom_A(P,Z) with the following property.
For each f in that subset, any lift u:P -> Q_0 gives a presilting complex

```text
D_f = [P direct-sum Q_1 --(u,d)--> Q_0],              (1)
```

concentrated in degrees -1 and 0. In particular Y=coker f is tau-rigid.

The arbitrary-presentation form of Claim 35 supplies an open dense orbit
of presilting differentials in

```text
Hom_A(P direct-sum Q_1,Q_0).
```

This is the statement proved before imposing injectivity in
[the presentation-dimension note](2026-10-17-103633-presentation-dimension-obstruction-without-injectivity.md#1-the-presentation-space-inequality).
Project this orbit onto Hom_A(Q_1,Q_0). A surjective linear projection
is open, so its image is nonempty open. Since Z is tau-rigid, d itself
has an open orbit in this latter presentation space. The two open sets
intersect. A change of bases in Q_1 and Q_0 sends the second block of a
point in the intersection to d; extend the domain change by the identity
on P. It follows that the fibre with second block d meets the presilting
orbit. Its intersection with that orbit is a nonempty open subset of
Hom_A(P,Q_0).

Projectivity of P makes Hom_A(P,Q_0) -> Hom_A(P,Z) surjective. If two
lifts of f differ by a map into im d, projectivity again expresses their
difference as d v for some v:P -> Q_1. A block transvection of
P direct-sum Q_1 changes (u,d) to (u+d v,d). Consequently the good
subset is saturated under the fibres of this projection. Its image is
nonempty open, and every lift of each map in that image is good.

The cokernel of a two-term presilting complex is tau-rigid, proving
the assertion. This argument does not require d or f to be injective.
It uses the full presentation-space consequence of E-finiteness, rather
than only the elementary injective-cut criterion of Claim 159.

## 2. Intersections of a projective cut with direct summands

Suppose

```text
0 -> P -> N -> V -> 0                                (2)
```

has P projective, N tau-rigid of projective dimension at most one,
and V tau-rigid. Then pd_A V<=1 as well. Fix a decomposition
N=U direct-sum Z. We may replace the injection in (2), retaining its
cokernel isomorphic to V, so that there are exact sequences

```text
0 -> R direct-sum Omega^2 Y -> U -> W -> 0,
0 -> W -> V -> Y -> 0,                               (3)
```

where Y is tau-rigid, R is projective and Hom_A(R,Y)=0. The same
injection may be chosen to give these conclusions simultaneously for
every summand in a fixed finite decomposition of N.

Indeed, the monomorphisms P -> N with cokernel isomorphic to V form a
nonempty open subset of Hom_A(P,N). Cokernels are algebraic families
on the monomorphism locus, and V has an open orbit because it is rigid.
The projection Hom_A(P,N) -> Hom_A(P,Z) is surjective. Intersect the
preceding open subset with the inverse image of the open subset in
Section 1. Write f=(f_U,f_Z) for a point in the intersection and

```text
K=ker f_Z,       Y=coker f_Z,       W=im(U -> V).
```

The restriction f_U identifies K with f(P) intersect U. Taking kernels
and cokernels of the projection onto Z gives

```text
0 -> K -> U -> W -> 0,
0 -> W -> V -> Y -> 0.                               (4)
```

Since pd_A Z<=1, its minimal presentation d:Q_1 -> Q_0 is injective.
Lift f_Z to u:P -> Q_0. The kernel of (u,d) is isomorphic to K:
its first component p satisfies f_Z(p)=0, and injectivity of d gives
a unique second component q with u(p)+d(q)=0.

Any projective presentation of Y is a direct sum of its minimal
presentation, contractible projective complexes, and a complex R[1]
for some projective R. To see this, first split off the redundant
degree-zero projectives using the projective cover of Y. The remaining
map onto the first syzygy splits, at its source, into the projective
cover of that syzygy and a projective summand which can be made zero
by a change of bases. It follows that

```text
K is isomorphic to Omega^2 Y direct-sum R.            (5)
```

Here (1) is presilting. Its summands R[1] and the minimal presentation
of Y therefore satisfy Hom_A(R,Y)=0. This proves (3). There are only
finitely many projections in any fixed decomposition, so the inverse
images of all their good open sets can be intersected at once.

If an ideal I annihilates V, it annihilates both W and Y in (3). If Y
is sincere, Hom_A(R,Y)=0 forces R=0. Projective dimension at most one
for Y is not asserted; in particular Omega^2 Y need not be projective.

## 3. The finite list in a minimal counterexample

Assume in addition that A is brick-discrete and every nonzero proper
quotient is brick-finite. Claim 59 bounds the dimensions of unfaithful
bricks, so there are finitely many such bricks. The
brick--tau-rigid correspondence used in Claim 159 then gives a finite
list G_1,...,G_t of all unfaithful indecomposable tau-rigid modules:
an unfaithful tau-rigid module has an unfaithful associated brick,
and that correspondence is injective on indecomposables. This uses
exactly the source statement and module-side conversion recorded in
[the original generic-cut note](2026-10-26-033642-generic-projective-cuts-and-finite-quotient-summands.md#2-finitely-many-tau-rigid-modules-fail-to-contain-the-regular-module).

Now suppose I!=0 and IV=0 in (2). Every Y from (3) belongs to add G.
Consequently every intersection f(P) intersect U belongs to the additive
closure of the fixed finite module

```text
A direct-sum Omega^2 G_1 direct-sum ... direct-sum Omega^2 G_t.   (6)
```

This applies to the bounded-codimension reduction of Claim 159. Thus
its projective kernel need not respect the decomposition of N, but
the resulting intersections have only finitely many indecomposable
types. Neither their multiplicities nor the types of the images W
are bounded here. In particular W is only a submodule of V; no
tau-rigidity assertion for W is being inferred from its inclusion.

## 4. An annihilator consequence and its limit

Let J=rad A and L=soc(A_A)={a in A : a J=0}, the right socle viewed
as a two-sided ideal. A minimal second syzygy embeds in J Q_1 for
a projective Q_1. Hence L Omega^2 Y=0. Quotienting the first sequence
in (3) by its embedded summand R gives

```text
0 -> Omega^2 Y -> U/R -> W -> 0,
(L I)(U/R)=0.                                         (7)
```

This becomes a proper-quotient reduction only if L I is nonzero.
For example I contained in J gives L I=0, so (7) alone supplies no
contradiction to faithfulness. Also R need not be a projective submodule
of maximum dimension in U. These facts prevent (3) from being an
automatic iteration of the maximal-cut theorem.

## Canonical implications

Add the arbitrary-projective-map theorem and the finite-intersection
statement as Claim 160. They supply a reusable mechanism beyond the
injective cuts and bounded-codimension reductions of Claim 159; neither
claim subsumes the other. Update the active route to use (6) in place
of an entirely uncontrolled summand intersection. The finite-size
uniqueness conjecture remains open. No computation, new literature
download, data output or manuscript edit is used here.
