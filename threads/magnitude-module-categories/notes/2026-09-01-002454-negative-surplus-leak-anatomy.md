# Negative-surplus leak anatomy: the anchoredness law at (3,3) and (0,0)

Date: 2026-09-01T00:24:54+09:00

Agent: Claude (Fable 5)

## Scope and status

Exact per-column anatomy of every leaking type `(3,3)` and `(0,0)`
mesh in incidence 6 and the seven-point stratum (the only families
with such leaks), sharpening residue `(A)` of Claim 91's audit into
a concrete local law.  `verified-computationally` in the stated
scope; Section 3b's proposition is `proved/agent`; the law is the
new proof target.

SCOPE CORRECTION recorded here: the Dynkin families contain 3,744
three-middle meshes (1,280 in D4-D8, 2,464 in E6-E8, all
orientations) that the collision census's "6,234" figure did not
include.  The full evidence base has 9,978 three-middle meshes.  The
Dynkin chunks have zero leaks, zero sibling pairs, zero unanchored
columns, no type `(1,2)` mesh at all, and the earlier collision runs
report zero collision witnesses there, so every law and census
conclusion extends unchanged; only totals needed restating.

## 1. The witness table

For each leaking `(3,3)` mesh the probe reports, per upper column:
(charge length, attached-mesh alpha, monochromatic?, occurrence
minimal?, order size); dually per lower column at `(0,0)`.  All ten
witnesses (4 + 4 in poset7, 1 + 1 in incidence 6; no other family
has them) share one shape:

```text
leaking column:      (1, 2, True,  True,  1)
other two columns:   (1, 1, False, False, 3..6)   [one case length 2]
```

Read: the leaking charge is simple, occurs exactly ONCE as a charge
of its polarity (singleton order, so minimality is automatic), and
its attached mesh is two-middle monochromatic.  The other two
columns' charges are almost always simple TOO, but ANCHORED: their
attached meshes are one-middle, and the arm occurrence sits strictly
above the anchor minimum in an order of size three to six.

## 2. The anchoredness law (full-population, verified)

A follow-up profile over EVERY type `(3,3)` and `(0,0)` mesh (not
just leaking ones) counts columns whose charge is simple with a
monochromatic attached mesh:

```text
family         (0,0) meshes: 0/1 unanchored   (3,3) meshes: 0/1
incidence 5    4 / 0                           4 / 0
incidence 6    155 / 1                         155 / 1
s5             10 / 0                          10 / 0
relation       11 / 0                          2 / 0
poset7         97 / 4                          97 / 4
Dynkin D4-D8   57 / 0                          57 / 0
Dynkin E6-E8   75 / 0                          75 / 0
total          409 / 5                         400 / 5
```

No negative-surplus mesh anywhere has two unanchored columns, and a
column is unanchored exactly when it leaks.  This is strictly
stronger than what residue `(A)` needs (at most two).  The contrast
with type `(2,3)` is real: the two-leak witnesses `incidence_6_75`
mesh 22 and `incidence_7_262` mesh 27 are `(2,3)` meshes with TWO
unanchored simple upper cokernels — the law is specific to the full
type `(3,3)`, not a general bound on unanchored charges per mesh.
A cautionary case: in the `D4` subspace orientation the `(3,3)` mesh
`0 -> S_0 -> P_1+P_2+P_3 -> X -> 0` has three simple upper cokernels
`S_k`, yet all three are ANCHORED — each mesh ending at `S_k` is
one-middle through the big injective — so simplicity alone never
threatened the law there.

## 3. What three leaks would force (proved fragments)

Unconditionally, at a `(3,3)` mesh with all three upper cokernels
simple: `length(B_k) = length(A) + 1`, `length(X) = 2 length(A) + 3`,
the middles pairwise intersect trivially in `X`, each pair sums to a
maximal submodule with `X/(B_i + B_j) ~ U_l`, and each lower cokernel
`c_l = X/B_l` is an extension `0 -> A' -> c_l -> U_i + U_j -> 0` with
`A' ~ A`, hence nonsimple of length `length(A) + 2` and anchored by
Claim 31 (three distinct spawned one-middle meshes; distinctness by
Claim 72's single-maximum count).  So a triple-leak `(3,3)` mesh
would keep exactly its three lower ports on three distinct leaf
components — degree three, one short of the Hall demand.  The dual
holds at `(0,0)`.

## 3b. Projective leak rigidity (proved)

**Proposition.**  Let the port at a monic upper arm `a: A -> B` of a
three-middle mesh leak with charge `U = coker(a)`, and suppose `B` is
projective.  Then `A = rad B` (so `B = P(U)` with indecomposable
radical `A = tau X`), and the occurrence's order is a singleton.

*Proof.*  The right almost split map into a projective is the radical
inclusion, so the irreducible monomorphism `a` identifies `A` with a
direct summand of `rad B`; since `U = B/A` is simple, `A` has
colength one and equals `rad B`, which is therefore indecomposable,
and `top B = U`.  By Claim 87 the projective-source occurrence
`(a, q)` is the FAR extremum of `U`'s order and under the leak
anatomy it is also the minimum, so the order has one element.  ∎

Dually an injective-source lower epic leak has `B = I(L)`, `X = B/L`
for the simple socle summand `L`, and a singleton order.  All ten
negative-surplus leak witnesses are of this projective/injective
form (`extremum source projective` at `(3,3)`, `injective` at
`(0,0)`), which is exactly why their orders are singletons.  A
triple-leak `(3,3)` mesh with projective middles would force three
distinct indecomposable projectives with common radical `A`,
`P(X) = B_1 + B_2 + B_3`, and `Omega X ~ tau X ~ A`; the `D4`
configuration realizes the common-radical shape but anchors every
top, so the missing step is exactly why unanchoredness cannot happen
twice over one radical.

## Canonical implications

- Residue `(A)` refines to: prove that a `(3,3)` mesh cannot have
  three (in scope: even two) simple unanchored upper cokernels with
  minimal occurrences.  The anchoredness of the OTHER columns, not
  the absence of simplicity, is what blocks leaks in practice.
- The singleton orders at leaking columns suggest the right local
  statement couples unanchoredness with unique occurrence; a proof
  attempt should ask why a second occurrence of the leaked charge is
  impossible rather than why a second leak is.
