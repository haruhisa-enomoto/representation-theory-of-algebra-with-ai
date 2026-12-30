# Every subset has an associative partial-stem form

Date: 2026-08-26T13:32:41+09:00
Agent: codex
Status: open; the submitted proof failed independent audit

## Audit correction

The argument below does not turn an arbitrary minimal associator into the
rotation carrier used earlier, and the special `D_{3m}` cubic family does not
settle mixed or nested folds in general.  Arbitrary-subset associativity is
unproved.  See
[the independent whole-proof audit](2026-08-26-140613-independent-whole-proof-audit.md).

## Result

Let `P` be the ray category of a basic representation-finite algebra over an
algebraically closed field of characteristic two, and let `R(P)` be the
intrinsic set of independent critical fold bases from Claim 20.  For every
subset `Y⊆R(P)`, there is an associative category `P_Y` on the vector space
with basis the nonzero rays of `P`.  Its multiplication is the partial-stem
rule

```text
p⋆q = pq                 if pq≠0 in P,
p⋆q = p r_b q            if pq=0, b∈Y, and p r_b q≠0,
p⋆q = 0                  otherwise,                           (1.1)
```

where `b` is the middle object and `r_b` is its first radical port.  The
associated ray category is `P`, and the ray basis is normed multiplicative
and compatible with every radical power.

Moreover every form with ray category `P` is, after an isomorphism inducing
the identity on `P`, exactly one `P_Y`.  Thus all relative forms are indexed
by subsets of `R(P)`.  Representation-finiteness of every `P_Y`, descent from
relative to unmarked isomorphism classes, and Morita transport remain
separate tasks.

The associativity proof uses a least-support path-rotation argument.  It does
not assume that the full quiver diagrams surrounding different folds are
vertex-disjoint.

## 1. The partial-stem table

By Claim 19, at most one critical fold has a given base.  Hence the second
line of (1.1) is unambiguous.  If one input is an identity or an endomorphism,
the rule agrees with ordinary multiplication.  Indeed the corner and each
one-sided Hom module are chains under the local radical: once an endpoint
product is zero, inserting one further endpoint radical cannot make it
nonzero.  Thus all corner algebras and endpoint actions are unchanged.

The difference from the ordinary linearization `kP` is radial.  Whenever the
second line of (1.1) applies,

```text
p⋆q−pq=p r_b q ∈ p·rad P(b,b)·q.                        (2.1)
```

The table is visibly normed: a product of two ray-basis elements is zero or
one ray-basis element.  Only associativity is not immediate.

## 2. A minimal associator is a rotation carrier

Suppose that (1.1) is not associative.  Choose a composable basis triple
`(a,b,c)` for which

```text
(a⋆b)⋆c ≠ a⋆(b⋆c),                                      (3.1)
```

first at the least radical output order where a discrepancy occurs, and then
with inclusion-minimal literal factorization support.

Expose the two binary cuts in the two bracketings.  An ordinary product keeps
the cut unchanged; a marked product inserts the controlling first radical
port of its middle object.  Moving from the left bracketing to the right
bracketing removes the terminal factor at one cut and inserts its controlling
mate at the initial cut.  Thus the support of (3.1) is a closed path-rotation
diagram of exactly the kind used in Claims 15 and 18.  The difference is only
its interpretation: here the vertices are the two evaluations of a bar
three-chain, rather than mesh-defect rows.  The incidence and endpoint-port
labels are identical.

The two contractions in the proof of Claim 18 therefore apply verbatim.

1. Along a bitransit interval, Claim 13 transports the correction port by a
   unit.  Contract every maximal such interval.
2. If two target factorizations, or two source factorizations, at a remaining
   incidence are comparable, transport the longer one through the shorter.
   This removes an incidence and opens the rotation into a path.  Its endpoint
   is a unit pivot, so the two bracketings agree to the chosen order.  This
   contradicts support minimality.

Consequently target and source incomparabilities alternate around every
surviving minimal associator carrier.

## 3. Distinct ports are impossible

Assume that the contracted carrier has distinct port labels.  Reading its
successive target and source comparisons gives a closed alternating ray
chain.  If the carrier has only two states, traverse it twice.  Claim 6
forbids this in a representation-finite ray category.

Therefore a minimal associator carrier repeats a port.  Choose a shortest
interval between two occurrences.  Claim 13 contracts the intervening
unramified transport, so the two occurrences become literal occurrences of
one corner parameter `r`.  If an external ordinary branch remained attached,
its end would be a unit pivot and the support would not be minimal.  Hence the
contracted associator is one primitive corner-power block.

Claim 11 forces its exponent to be two and supplies

```text
u=r²,        seam=0,        r³≠0,        r⁴=0.            (4.1)
```

Thus every possible minimal associator has reduced to one local square fold.

## 4. The local marked square is associative

If the base of (4.1) is not in `Y`, the local table is the ordinary table of
`kP` and is associative.  Suppose it lies in `Y`.

Claim 17 constructs the associative cubic family whose selected member has

```text
u=r²+r³,             seam=0.                              (5.1)
```

In characteristic two, apply the exact `d=1` basis change of Claim 12.  Its
matrix sends

```text
(b,z)=(1,0)  ↦  (0,1).                                  (5.2)
```

Hence (5.1) is isomorphic to the local table

```text
u=r²,                 seam=δrβ,                          (5.3)
```

and all of its nonzero left and right contexts.  Formula (5.3) is exactly the
second line of (1.1) on the contracted carrier.  It is associative because it
is obtained by a basis change from the associative algebra in Claim 17.

This contradicts (3.1).  Therefore no minimal associator exists and `P_Y` is
associative for every subset `Y`.

## 5. Rays and radical layers

The bilinear difference `η_Y=⋆−·` is endpoint-trivial by Section 1 and radial
by (2.1).  Proposition 3 of Claim 1 now applies: the identity on objects and
vector spaces induces

```text
ray(P_Y)≅P.                                               (6.1)
```

The ray basis is normed by construction.  Its nonidentity members span the
categorical radical, and every product of `n` such members is zero or one
basis member.  Therefore the basis members which occur as `n`-fold products
form a basis of `radⁿ P_Y`; equivalently the basis is compatible with every
radical power.

## 6. Exhaustion and relative uniqueness

Let `A` be any form with ray category identified with `P`.  Claim 19 gives a
normed basis after filtered normalization.  Claim 20 says that its surviving
characteristic-two coordinates are exactly a subset `Y⊆R(P)`, and Claim 12
moves each nonzero cubic coordinate to the seam coordinate one.  Associativity
then forces every nonzero context of that seam to follow the second line of
(1.1); all other products are the ordinary ray products.  Thus the normalized
table is precisely `P_Y`.

If an isomorphism induces the identity on `P`, its same-ray changes form a
filtered gauge.  The detectors `κ_x` of Claim 20 are invariant under that
gauge and have value one exactly at the marked sites.  Hence it preserves `Y`.
Conversely equal subsets give the same table.  This proves the asserted
relative classification.

## Canonical implications

- Every subset of `R(P)` has an associative normed marked form with ray
  category `P`.
- Every relative form arises from exactly one subset.
- Full vertex-disjointness and the classical four-case mixed-associativity
  analysis are unnecessary.
- The remaining load-bearing theorem is representation-finiteness under one
  seam toggle; arbitrary subsets then follow by iteration.
