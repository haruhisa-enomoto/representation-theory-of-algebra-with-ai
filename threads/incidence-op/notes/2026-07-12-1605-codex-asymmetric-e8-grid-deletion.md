Date: 2026-07-12 16:05 JST
Agent: codex
Type: computation

# A certified asymmetric seven-point E8-grid deletion still satisfies graded OP

## Outcome

A targeted hard-refutation specimen outside the completed six-point census
passes graded OP exactly.  Let

```text
P = ([2] x [4]) minus {(0,2)}.
```

This poset is not self-dual: it has one minimal element and two maximal
elements.  Its generated incidence presentation has seven vertices, eight
Hasse arrows, and five path-equality relations (including consequences of a
minimal relation basis).

Over `GF(2)`, QPA AR knitting finds 47 indecomposables.  Exact FAC/SUB Horn
enumeration, including generation by arbitrary finite direct sums, gives

```text
1,059,840 closed states
```

and verifies coefficientwise

```text
R_Q(I(P);q) = R_S(I(P);q) = R_Q(I(P)^op;q).                 (0.1)
```

The common polynomial is not palindromic.  Therefore (0.1) is not explained
by a rank-reversing involution inside either one of the two closure lattices.
No OP or weak-OP counterexample is obtained.

## 1. Field-independent finite-type certificate

The finite-type claim is not inferred from termination of QPA.  Order the
eight points of the parent product poset row by row:

```text
(0,0),(0,1),(0,2),(0,3),(1,0),(1,1),(1,2),(1,3).
```

For the symmetric Tits Gram matrix `G`, normalized by
`q(x)=x^T G x/2`, the verifier obtains the leading principal minors

```text
2, 3, 4, 5, 6, 4, 2, 1.                                   (1.1)
```

Sylvester's criterion makes `G` positive definite; it is an even unimodular
rank-eight lattice, hence the `E8` lattice.  The parent grid is crown-free,
so the finite-type criterion in
`2026-07-12-1250-codex-finite-type-structure.md` certifies its incidence
algebra as representation finite over the algebraically closed campaign
field.  Loupias subtraction preserves finite type when one passes to an
induced subposet.  Thus the seven-point deletion is certified independently
of the module enumeration (and, through Loupias's theorem, over every field).

## 2. Exact profile

The common coefficient vector in increasing degree is

```text
[1, 7, 29, 91, 237, 537, 1090, 2022, 3476, 5596, 8506, 12287,
 16955, 22446, 28610, 35214, 41957, 48495, 54471, 59546, 63430,
 65907, 66851, 66234, 64126, 60685, 56140, 50770, 44879, 38769,
 32717, 26958, 21673, 16984, 12956, 9604, 6902, 4794, 3205,
 2051, 1247, 713, 378, 182, 77, 27, 7, 1].                  (2.1)
```

For example, coefficients in degrees 22 and 25 are `66851` and `60685`, so
the vector is visibly non-palindromic.  The triple equality in (0.1) was
checked by three independent closure runs: FAC and SUB for the displayed
presentation, and FAC after reversing every arrow and every relation path.

## 3. Durable certificate

The paired artifacts are

```text
experiments/incidence-op/asymmetric_e8_grid_deletion_certificate.py
data/incidence-op/asymmetric_e8_grid_deletion_certificate.json
results/incidence-op/asymmetric_e8_grid_deletion_certificate.md
```

Run at repository root with

```text
bash tools/uv-run python \
  experiments/incidence-op/asymmetric_e8_grid_deletion_certificate.py
```

The script constructs the Hasse quiver and every saturated-path equality
directly from the product order, checks (1.1) by exact Bareiss determinants,
and aborts unless the three profiles agree, there are 47 indecomposables, and
the state count is 1,059,840.

## Interpretation

This was selected as a refutation specimen, not as an enlarged census.  It
simultaneously has:

- a field-independent finite-type certificate;
- seven points and 47 indecomposables, beyond the inherited completed scope;
- a genuinely asymmetric poset;
- several commutative intervals and collective trace rules; and
- a non-palindromic rank polynomial.

Its positive outcome makes accidental self-oppositeness and internal rank
reversal implausible explanations.  It does not prove Incidence OP and does
not alter the campaign completion status.

## Proposed ledger changes

- Add `verified-computationally` for this fixed `GF(2)` specimen: 47
  indecomposables, 1,059,840 states, and coefficientwise triple equality
  (0.1), citing the paired artifacts.
- Add `proved/agent` for its finite-type certificate: the parent `[2]x[4]`
  Tits Gram has leading minors (1.1), and Loupias subtraction certifies the
  induced deletion.
- Record that the common profile is non-palindromic; do not extrapolate to a
  seven-point census or to the full incidence class.
