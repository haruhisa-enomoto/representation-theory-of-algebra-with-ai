# Endpoint ports reduce representative freedom to binary sandwiches

Date: 2026-08-27T01:09:04+09:00
Agent: codex

Application guard: the endpoint transport and the derivative of an
individual path substitution proved here remain valid.  The moving-ideal
audit of Claim 10 shows that these pathwise columns have not yet been proved
to constitute the global legal normalization gauge.

## Result

Let `A` be as in Claim 1 and write products from left to right.  Every
nonzero morphism layer `U(b)` is controlled by at least one endpoint
truncated-polynomial corner.  An endpoint which controls it is called a
**port** of `b`; if both endpoints control, `b` is **bitransit**.

Endpoint changes propagate along their ports.  On a path, every minimal
interval on which the changes cannot all be moved to the outside has the
form

```text
one-way edge -- bitransit chain -- oppositely one-way edge. (0.1)
```

After contracting the bitransit chain, all representative dependence on
that interval is one expression

```text
μ u ν                                                    (0.2)
```

with `u` a unit of one truncated-polynomial corner.  Ramification exponents
multiply under transport; a nonzero closed transport returning to the same
radical layer is therefore unramified.  At one correction layer, distinct
ports give ordinary unit incidences, while a port repeated `q` times gives
the integer coefficient `q` in the Fox derivative.

This is an elementary transport theorem.  It does not say that every closed
port walk occurs in the projective correction complex, nor does it exclude
one; those are the remaining carrier obligations.

## 1. Effective endpoint algebra and ports

Fix `0≠b:x→y`.  Let

```text
T=End_A(x)⊗_k End_A(y)^op
```

act on `b` by the two endpoint actions, and let

```text
C_b=T/Ann_T(b).
```

Evaluation identifies the regular `C_b`-module with `U(b)`.  The proof of
Claim 1 applies verbatim to this cyclic submodule: its submodules are still
linearly ordered, so

```text
C_b≅k[t]/(t^ℓ).                                           (1.1)
```

The images in `C_b` of the two endpoint radical parameters generate its
maximal ideal.  At least one has nonzero image modulo `(t²)`; that image
alone generates `C_b`.  Hence at least one of

```text
U(b)=End_A(x)b,             U(b)=b End_A(y)               (1.2)
```

holds.  The corresponding endpoint is a port.  If both hold, `b` is
bitransit.

By `(1.1)`, every other representative of the ray of `b` is a unit multiple
at any chosen port.  Thus each port contains all representative freedom for
that ray; there is no higher-dimensional unit parameter hidden in the
bimodule.

## 2. Transport maps and ramification

Suppose, for definiteness, that the target endpoint controls `b`, so
`U(b)=b End_A(y)`.  Let

```text
L_b={c∈End_A(y):bc=0}.
```

For each `a∈End_A(x)`, the element `ab` belongs to `U(b)`, so there is a
unique residue class `θ_b(a)` in `End_A(y)/L_b` with

```text
ab=bθ_b(a).                                               (2.1)
```

Associativity makes `θ_b` a unital algebra homomorphism.  It is onto exactly
when the source endpoint also controls `b`; in that case it identifies the
two effective endpoint quotients.  Thus bitransit edges transport units
isomorphically in either direction.

Write the effective source and target corners as truncated polynomial
rings with radical parameters `r,s`.  Every nonzero radical image has a
unique leading form

```text
θ_b(r)=s^q v(s),             q≥1, v(0)≠0.                 (2.2)
```

Call `q` its ramification exponent.  The map is onto exactly when `q=1`.
For consecutive nonzero transports, substitution of leading terms shows
that the exponents multiply:

```text
r↦s^q v(s),       s↦t^p w(t)
        gives     r↦t^(pq)·(a unit),                      (2.3)
```

unless truncation makes the composite zero.  Consequently, a nonzero closed
transport which returns to its starting radical layer has product exponent
one.  Every positive factor in that product is therefore one, so every edge
on such a closed transport is bitransit.

## 3. Unit flow on a path

For each path edge, orient one port arrow toward a controlling endpoint; a
bitransit edge may be oriented either way.  Replacing the edge by another
representative of its ray inserts a unit at a chosen port.  Formula `(2.1)`
transports a unit through any adjacent edge which points away from the
current internal vertex.  Repeating this operation moves the unit to an
outer endpoint unless two one-way port arrows point inward at some internal
vertex.

This gives a purely finite word calculation.  Mark a one-way edge pointing
forward by `F`, one pointing backward by `B`, and a bitransit edge by `D`.
A subpath has an unavoidable inward sink exactly when an `F` occurs before a
`B`.  An inclusion-minimal such interval is

```text
F D⋯D B.                                                  (3.1)
```

Indeed, anything before the last initial `F` or after the first terminal `B`
can be deleted, and an intervening one-way edge would produce a shorter
trapped interval.  Transport all units on the `D`-chain to one chosen
internal vertex.  The isomorphisms of Section 2 combine them into one unit
`u`.  The two boundary morphisms then give exactly the binary sandwich
`μuν` in `(0.2)`.

If a path has no interval `(3.1)`, every inserted unit reaches an outside
endpoint.  Outside units do not change zero versus nonzero and do not change
the final ray.  Thus all representative-dependent path behaviour is
localized at binary sandwiches.

## 4. Correction coefficients

At one triangular correction layer, replace an arrow value `a_α` by
`a_α+h_α`.  Expanding a path gives the Fox formula already identified in
Claim 10:

```text
∂_h(α₁⋯α_m)
 =Σ_i a_{α₁}⋯a_{α_{i-1}}h_{α_i}
        a_{α_{i+1}}⋯a_{α_m}.                              (4.1)
```

After port transport and projection to a one-dimensional endpoint layer,
each distinct occurrence contributes one ordinary nonzero field gain.  If
the same port occurs `q` times in one contracted word, the corresponding
terms in `(4.1)` are literally equal and add.  For a corner parameter this
is the familiar calculation

```text
(r+c r^(d+1))^q
 =r^q+q c r^(q+d)       modulo later correction layers.   (4.2)
```

Thus characteristic-dependent integers arise only from repeated ports.
Ordinary distinct-port components are gain-incidence systems.  On a tree,
choose one root port and propagate its value uniquely along the edge
isomorphisms; all equations are solved.  A closed walk is the first possible
ordinary compatibility obstruction.

## Relation to the hard step

Claims 8 and 9 suggest the desired next dichotomy, but do not yet prove it:

```text
closed distinct-port correction walk
    ⇒ protected alternating occurrence
    ⇒ representation-infinite,

repeated minimal port
    ⇒ order-two fold.
```

The first implication must be established on the actual rows and columns of
Claim 10; an abstract port walk may not be silently identified with a legal
projective correction circuit.  The second must prove both exponent two and
the exact local nilpotence window before Claim 5 can be applied.

## Canonical implications

- Every pathwise representative problem contracts to binary sandwiches.
- All closed nonzero endpoint transport is bitransit and unramified.
- Tree-shaped distinct-port systems normalize by root propagation.
- Repeated ports are the only source of integer coefficients such as `2`.
