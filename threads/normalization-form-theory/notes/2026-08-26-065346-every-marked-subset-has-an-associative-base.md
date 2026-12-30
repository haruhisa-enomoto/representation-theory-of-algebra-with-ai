# Every marked subset has an associative base category

Date: 2026-08-26T06:53:46+09:00
Agent: codex
Status: proved/agent for construction, associativity, and ray recovery;
representation-finiteness of every resulting linearization remains open

## Proposition 172

Let `P` be the ray category of a basic finite-dimensional
representation-finite algebra.  Define `R(P)` to be the set of completed
order-two folded carriers for which, in the intrinsic notation

```text
U=beta u' delta=r²,       delta beta=0,
```

the inserted seam ray satisfies

```text
delta r beta≠0.                                           (172.1)
```

For every subset `Y⊆R(P)`, there is an associative uniserial base category
`P_Y` with the same objects and morphisms as `P`, whose only changed local
law is

```text
delta beta = delta r beta                               (172.2)
```

at the sites in `Y`.  Its associated ray category is `P`.  Distinct folded
carriers are vertex-disjoint, so every subset is compatible at the level of
base-category construction.

This proposition does not yet assert that `kP_Y` is representation-finite
for every `Y`; that is the remaining representation-type theorem.

## 1. Intrinsic exceptional sites

Claims 38 and 42 show that `(172.1)` is independent of representatives and
is exactly the critical folded condition.  Claim 35 makes distinct completed
folded carriers vertex-disjoint.  Thus `R(P)` is defined from the ray
category alone, without choosing a presentation of a form.

## 2. Local stem multiplication

At one marked carrier, keep the same ordered morphism sets as `P`.  Products
which do not cross the singular seam are the ray products.  If two
complementary cycle segments meet across the seam, replace their zero ray
product by the least nonzero product obtained by inserting a middle
endomorphism.  On an order-two fold that endomorphism is `r`, so the rule is
exactly `(172.2)` and all its nonzero left and right contexts.

This is the local stem multiplication.  Its associativity is elementary:
the principal two-sided ray ideal of a product is the product of the two
principal ray ideals, and taking the least generator of these linearly
ordered ideals is associative.  Concretely, the only new reduction inserts
one `r`; a second insertion gives `delta r² beta=0`, so the local table has no
unresolved triple overlap.

## 3. Mixed associativity is isolation

Define the multiplication of `P_Y` to be the local stem multiplication when
all three objects of a binary product lie on one member of `Y`, and the ray
multiplication otherwise.  Vertex-disjointness means that one product can
never be governed by two marked carriers.

Consider a triple product.  If both binary multiplications use the ray law,
associativity is that of `P`; if both use one stem law, it is Section 2.  In a
mixed case, one parenthesization inserts the loop `r` at a marked carrier and
the other meets a morphism with an outside endpoint.  There are four cases,
according as the outside morphism enters or leaves and occurs on the left or
right.  Claims 66 and 69 give exactly

```text
P(z,b)r=0,        rP(b,z)=0,
P(z,b)≠0 ⇒ P(x,z)=0,
P(b,z)≠0 ⇒ P(z,x)=0                              (172.3)
```

for every nonbase carrier point `x`.  Hence either both parenthesizations are
the same ordinary product or both are zero.  This proves all mixed
associativity cases.  No classical associativity theorem for marked forms is
being imported; `(172.3)` is the entire external input.

## 4. Ray recovery

The local change replaces a zero seam product by the already existing deeper
ray `delta r beta`.  It introduces no new vector-space line and identifies no
two old lines.  Rayification detects whether a product remains nonzero after
all middle radical insertions.  For the marked product `(172.2)`, the
uninset product is zero in the ray category and the inserted product is its
stem representative; rayification therefore restores the original zero ray
product.  Every other product is unchanged.  Thus

```text
ray(kP_Y)=P.                                             (172.4)
```

The same conclusion follows from the terminating seam rewrite of claim 63:
every path inserts loops until it is zero or reaches one stable `P`-ray, and
the marked seam never creates a new ray layer.

## Canonical implications

- `R(P)` is the intrinsic finite set of possible characteristic-two marks.
- Every subset `Y⊆R(P)` gives a well-defined associative marked form with ray
  category `P`; there is no additional overlap compatibility condition.
- To finish realization in Aim IIb, it remains only to prove
  representation-finiteness of every `kP_Y` when one representation-finite
  form with ray category `P` exists.
