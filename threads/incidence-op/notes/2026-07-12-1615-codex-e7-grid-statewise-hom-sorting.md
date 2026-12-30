Date: 2026-07-12 16:15 JST
Agent: codex
Type: computation

# The 47-object asymmetric incidence heart is statewise Hom-sorting

## Outcome

For the seven-point incidence algebra

```text
A=I_GF(2)(([2] x [4]) minus {(0,2)}),
```

the quotient-deletion antimatroid is exactly, state by state, Armstrong's
sorting antimatroid for a Hom-adapted `E7` word.

A fresh QPA run gives 47 indecomposables and 712 nonidentity ordered pairs
with nonzero Hom.  The deterministic lexicographically least linear
extension of this Hom order reconstructs the simple chamber

```text
(0,0,0,0,0,0,1),
(0,0,1,0,0,0,0),
(0,0,0,0,0,1,0),
(0,0,0,0,1,0,0),
(0,0,0,1,0,0,0),
(0,1,0,0,0,-1,-1),
(1,0,-1,0,-1,-1,-1)                                  (0.1)
```

in incidence coordinates, and the reduced word

```text
Omega=12345123645123645127364512345612345612346123163.      (0.2)
```

The inversion sequence of (0.2) is exactly the 47 QPA dimension vectors in
the Hom-forward order.

Independent exhaustive enumeration then gives

```text
quotient-deletion masks:                 1,059,840,
lex-leftmost reduced-subword supports:   1,059,840,
statewise symmetric difference:                  0.        (0.3)
```

The comparison uses the module label of each inversion position, not merely
rank or Weyl element.  Thus (0.3) verifies every trace--sorting circuit for
this fixed 47-object heart.  No OP or weak-OP counterexample is obtained.

This is still a fixed `GF(2)` certificate and not a proof of the circuit
lemma for all representation-finite incidence algebras.

## 1. Reconstruction of the heart-adapted chamber

The script emits every QPA dimension vector and every matrix row of every
Hom-basis element.  There are 759 nonzero Hom pairs including the 47
identities.  Directing each nonidentity pair from source to target gives a
DAG with 712 edges.  Kahn's algorithm with QPA index as tie-break gives the
Hom-forward module order

```text
6,2,5,4,3,21,17,20,1,19,14,31,16,33,18,35,28,42,32,0,43,34,
44,38,46,40,45,36,26,39,41,29,37,24,12,27,30,15,25,11,13,23,
9,22,8,10,7.                                               (1.1)
```

Indices in (1.1) are zero based.  Starting with the identity Weyl action,
let `beta_j` be the dimension vector at the next position and put

```text
alpha_(i_j)=w_(j-1)^(-1)(beta_j),
w_j=s_(beta_j) w_(j-1).                                    (1.2)
```

Exactly seven distinct roots occur on the right of (1.2), namely (0.1).
Their matrix in the incidence basis has determinant one and their Gram
matrix is an `E7` Cartan matrix of determinant two.  Recording their indices
gives (0.2).  Reapplying the prefix reflections to the letters of (0.2)
recovers the ordered dimension-vector list exactly, so reducedness and the
inversion labels are checked rather than assumed from the earlier aggregate
certificate.

This also shows why an arbitrary `E7` chamber is inadequate.  The
load-bearing input is the module Hom order; it selects the projective-adapted
simple chamber promised by the AIRT theorem.

## 2. Complete quotient trace system

For every source/target pair, the verifier takes the full span of all QPA Hom
images over `GF(2)`.  For a fixed target it uses the exact subspace dynamic
program from `subcat.nonsb_op_test` to find every inclusion-minimal set of
source isoclasses whose combined images span the target.  Thus collective
epimorphisms from arbitrary direct sums are retained.

The result has

```text
516 minimal FAC rules including 47 identity rules,
469 nontrivial FAC rules.                                  (2.1)
```

Starting from the full 47-object set, a selected object may be deleted
exactly when no rule targeting it has its premise left inside the selected
set.  Exhaustive safe deletion gives the first family in (0.3), with selected
rank profile equal to the independently generated profile in
`asymmetric_e8_grid_deletion_certificate.json`.

## 3. Complete sorting system

The root box certified in
`2026-07-12-1610-codex-e7-grid-bruhat-interval.md` is re-enumerated.  Relative
to the simple system (0.1), it splits into 63 positive and 63 negative roots.
The verifier represents a Weyl element by the signed positive-root indices
of the images of its seven simple roots.

Scanning the 47 letters of (0.2), it retains only length-increasing subword
steps.  If two reduced supports give the same Weyl element, it keeps the one
containing the earliest position at their first difference.  For equal-size
supports this is exactly the lexicographically leftmost increasing position
sequence.  The resulting one-support-per-element family is therefore
Armstrong's sorting family, not the set of all reduced subwords.

Finally, each QPA module index is sent to the unique position in (0.2) with
the same dimension vector, and selected FAC states are complemented to
deletion masks.  Membership is checked on discovery for all 1,059,840 FAC
states.  Counts agree and there is no mismatch, proving (0.3).

## 4. Durable certificate

The paired artifacts are

```text
experiments/incidence-op/e7_grid_hom_sorting_certificate.py
data/incidence-op/e7_grid_hom_sorting_certificate.json
results/incidence-op/e7_grid_hom_sorting_certificate.md
```

Run at repository root with

```text
bash tools/uv-run python \
  experiments/incidence-op/e7_grid_hom_sorting_certificate.py
```

The script imports only reusable QPA/Horn routines from `subcat`; it neither
imports another experiment nor trusts the preceding scratch calculation.  It
reruns QPA, rebuilds the Hom order and FAC rules, reconstructs the root word,
and independently enumerates both million-state families.  The JSON stores
the two source SHA-256 digests, presentation, all dimension vectors, Hom
order, simple system, word, rule counts, prefix state counts, and final
symmetric difference.

## Interpretation

This closes three possible finite-test loopholes at once.

1. The earlier Bruhat match was not only a coincidence of rank polynomials.
2. Collective trace premises of size greater than one are present among the
   469 nontrivial rules and are all recognized by sorting.
3. The mechanism survives a chiral, non-palindromic, 47-object incidence
   heart with more than one million states.

The exact full-class gap is therefore stable and sharply localized:

> prove that the AIRT Hom-adapted word of every representation-finite
> incidence heart has the same rooted circuits as its complete Hall trace
> closure.

The Cauchon/good-order and APR aggregate routes may prove that statement, but
(0.3) by itself is not an induction or a general theorem.

## Proposed ledger changes

- Add `verified-computationally` over `GF(2)` for the fixed seven-point
  algebra: the 1,059,840 quotient-deletion masks equal the 1,059,840 sorted
  supports statewise under the Hom-adapted `E7` word (0.2).
- Record the fresh scope: 47 indecomposables, 712 nonidentity Hom edges, 469
  nontrivial direct-sum FAC rules, and symmetric difference zero.
- Add the reconstructed simple chamber (0.1) and Hom order (1.1) as exact
  certificate data; distinguish them from an arbitrary inversion-set
  embedding.
- Keep Incidence OP and the full trace--sorting circuit lemma open.
