# Minimal rotation carriers are repeated squares

Date: 2026-08-26T12:53:48+09:00
Agent: codex
Status: open; the submitted proof failed independent audit

## Audit correction

The argument below is preserved as a failed proof attempt.  It does not
construct a comparison from the AR-mesh derivative to the primitive-projective
zero-preserving correction complex, and its contraction/repeated-port
dichotomy is not proved in that latter complex.  It is not evidence for the
stated result.  See
[the independent whole-proof audit](2026-08-26-140613-independent-whole-proof-audit.md).

## Result

Let `A` be a basic finite-dimensional representation-finite algebra over an
algebraically closed field.  At one fixed radical correction order, impose
simultaneously the contour equalities and the requirement that every zero
product remain zero.  Every support-minimal nonzero class in the resulting
relative correction quotient is a repeated-square block.  More precisely,
after contracting bitransit endpoint transport, its support has one corner
parameter `r` occurring twice and the exact local data

```text
u=r²,             seam=0,             r³≠0,             r⁴=0.       (1.1)
```

Its correction matrix is the fold matrix of Claim 12.  There is no
support-minimal ordinary distinct-port obstruction.

Thus the carrier-classification part of the normalization theorem has a
two-line conceptual form:

```text
distinct ports  ⇒  closed alternating ray chain  ⇒  impossible;
repeated port   ⇒  primitive corner power         ⇒  square fold.
```

This statement classifies correction carriers.  It does not yet assert that
two different fold carriers are disjoint or that all correction orders have
already been assembled into one terminating normalization.

## 1. Put a port label on a rotation cycle

By contour exactness (Claim 8) and the relative exact sequence (Claim 7), a
failure after the unrestricted contour corrections have been made is a
minimal tie between collision rows and zero-product rows.  Choose a nonzero
class with inclusion-minimal literal support.

Claim 15 presents every possible mesh correction class by a balanced path
rotation cycle.  Its vertices are defect paths

```text
w:τX→X,
```

and an edge removes the last irreducible arrow of `w` and inserts its mesh
mate at the beginning.  Mesh consequences may kill such a cycle, but they do
not create any other support.  We choose a surviving cycle with minimal
support after those consequences are imposed.

Claim 13 assigns to every correction edge one controlling endpoint port.
Along a bitransit interval the port parameter transports by an isomorphism
of truncated-polynomial corner quotients.  We contract every maximal such
interval.  The remaining cyclic incidence diagram therefore has one port
label on each edge and one binary collision or zero row between consecutive
edges.

At a defect path, its two incidences have different meanings:

- deleting the final arrow compares two target factorizations;
- deleting the initial arrow compares two source factorizations.

After the next rotation these roles exchange.  Hence target and source
comparisons alternate as one goes around the cycle.

## 2. A distinct-port cycle is an alternating ray chain

Assume first that all port labels on the minimal cycle are distinct.  We
claim that the two target factorizations at every target-comparison vertex
are incomparable.  If, say, one factors through the other, the factorization
transports the endpoint unit from the longer incidence to the shorter one.
Subtracting the transported correction column removes that incidence.  The
cycle opens into a path.  Its new endpoint column occurs only once, hence is
a unit pivot by Claim 15, and propagation clears the whole path.  This
contradicts the choice of a nonzero support-minimal class.

The dual argument proves incomparability at every source-comparison vertex.
Reading the port rays and the intervening defect rays cyclically now gives

```text
ρ_i, σ_i, ρ_{i+1}
```

with `ρ_i,σ_i` incomparable under target factorization and
`σ_i,ρ_{i+1}` incomparable under source factorization.  This is exactly a
closed alternating ray chain in the sense of Claim 6.  If the rotation cycle
has only two states, traverse it twice to obtain the required closed chain of
length at least three.  Representation-finiteness forbids it.  Therefore a
surviving minimal rotation cycle cannot have all ports distinct.

Notice that the argument uses minimality only to turn comparability into a
contraction.  It does not assign artificial signs to the cycle and is
unchanged by arbitrary nonzero field gains.

## 3. The shortest repeated port is a power block

Choose two consecutive occurrences of the same port label with no repetition
in between.  Contract the intervening bitransit transport as in Claim 13.
Closed transport has ramification exponent one, so after a unit
renormalization the same corner parameter `r` arrives at the two ends.  The
two correction incidences are therefore not merely proportional distinct
variables: they are two literal occurrences of `r` in the same primitive
binary expression.

If the two occurrences belonged to two independently variable inputs, cut
the cycle between them.  The interior labels are distinct, and the argument
of Section 2 would again produce a forbidden closed alternating chain.
Thus support minimality forces a single corner-power comparison.  Equivalently,
the Fox derivative of Claim 13 is

```text
D(r^q)=q r^(q−1)D(r)                                  (3.1)
```

for the number `q>1` of literal occurrences of the repeated port.  This is
the repeated-power block, not an ordinary gain cycle.

The comparison is nondeep: deep contours were already made scalar by the
common zero-detecting lift of Claim 3.  It is essential by support
minimality.  The repeated-port theorem, Claim 11, therefore applies.  It
excludes every ramified two-object form and every exponent `q≥3`, leaving
only `q=2`; it also supplies the zero seam, nonzero cube, and zero fourth
power in (1.1).

Finally Claim 12 computes the exact two-coordinate gauge action

```text
(b,z) ↦ (b+d−2c, z+εd),
```

with `ε=1` precisely at a critical inserted seam.  Hence the carrier found
above is exactly the fold block used by filtered gauge elimination, with no
unclassified remainder.

## 4. Why mesh relations do not reopen the argument

The literal rotation graph was used only to find the support.  Passing to the
mesh category takes a quotient of its balanced-cycle lines (Claim 15).  If a
mesh consequence makes a chosen cycle zero, it is discarded before the
minimal choice.  If a factorization comparison contracts an edge, the same
column operation is valid modulo mesh consequences because representative
change respects the mesh ideal.  Thus Sections 2--3 apply to every class that
actually survives the mesh quotient, not merely to the free path graph.

The zero-product constraint is also preserved.  The relative exact sequence
places its entire effect in the boundary rows.  Opening a distinct-port cycle
creates a one-ended boundary column, which is exactly the unit pivot used in
Section 2.  At a repeated port the zero boundary is retained and becomes the
seam coordinate `z` in Claim 12.

## Canonical implications

- The ordinary closed-walk gap left by Claim 13 is closed: it would be a
  forbidden alternating ray chain.
- Every support-minimal relative correction failure is already one of the
  exact order-two blocks required by Claim 2.
- The global carrier problem is reduced to interactions among different fold
  blocks and to assembling the radical-order filtration; no bridge, diamond,
  or distinct-port carrier census remains.
