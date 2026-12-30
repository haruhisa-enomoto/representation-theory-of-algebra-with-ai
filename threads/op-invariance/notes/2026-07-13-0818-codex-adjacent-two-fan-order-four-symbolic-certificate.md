Date: 2026-07-13 08:18 JST
Agent: codex
Type: proof

# Exact symbolic certificate and independent audit of the adjacent two-fan identity

## Verdict

The delicate algebraic step `(4.6)` in
`2026-07-13-0815-codex-adjacent-two-fan-order-four-identity.md` passes an
exact formal certificate and an independent count-state audit.

The certificate is

```text
experiments/op-invariance/adjacent_twofan_order4_identity.py
data/op-invariance/adjacent_twofan_order4_identity.json
results/op-invariance/adjacent_twofan_order4_identity.md
```

Run it at repository root with

```bash
bash tools/uv-run python \
  experiments/op-invariance/adjacent_twofan_order4_identity.py
```

## 1. Formal six-count divisibility

The script reconstructs every term of equations `(3.2)`--`(4.2)` in the
proof note.  The counts

```text
h, lambda, mu, omega, c, d
```

remain symbolic.  More strongly, it replaces

```text
rho^h, rho^lambda, rho^mu, rho^c, rho^d
```

by five independent Laurent indeterminates.  Let `N` be the exact numerator
of

```text
F_Q(lambda,mu,omega;c,d)-F_Q(mu,lambda,omega;d,c).         (1.1)
```

Polynomial division in the variable `rho` gives

```text
N=(rho-1-t)K,                    remainder=0,              (1.2)
```

where `K` is a formal Laurent polynomial in the five independent power
symbols and an ordinary polynomial in the four nontrivial count variables.
Direct substitution also gives

```text
N|_(rho=1+t)=0.                                           (1.3)
```

The unreduced numerator has 1,671 symbolic operations and the exact quotient
has 526.  Thus `(1.2)` is not a finite-difference or interpolation check: it
is the formal algebra asserted in the proof.  Since `rho=1+t`, equations
`(1.2)`--`(1.3)` certify `(4.6)` and hence Theorem ATF.

## 2. Independent Boolean-clause comparison

The same script contains a second implementation which does not use the
moment classification.  It enumerates vertex subsets and evaluates the raw
Horn clauses `(1.7)`--`(1.11)` of the proof note.  It then compares the
resulting polynomial coefficient-by-coefficient with the closed moment
formula.

The recorded run passed all 344 cases:

```text
all ordered four-type rail assignments, 1<=h<=3,
all 0<=c,d<=1,                              336 cases;
eight hostile packets through 21 vertices,   8 cases.     (2.1)
```

In total it inspected `7,325,856` vertex subsets with multiplicity.  Every
coefficient agreed.  The exact mandatory profiles were

```text
D4:
[1,4,9,16,23,28,30,28,23,16,9,4,1];

16 vertices, deleted grading:
[1,5,14,32,63,110,179,274,389,
 497,547,495,350,182,64,13,1];

ST1, c=d=1:
[1,4,9,13,13,9,4,1].                                    (2.2)
```

The enumeration took `23.459403` seconds; the complete run, including the
formal certificate, took `24.487408` seconds.

## 3. Independent count-state audit

A separate campaign agent started from the aggregate multinomial state

```text
# rails of each wall type and each (x-selected,y-selected) occupancy       (3.1)
```

rather than from the proof's bulk-minus-flux decomposition.  That audit
matched equations `(3.2)`--`(4.2)` for every admissible

```text
(h,lambda,mu,omega),       h<=5,       c,d<=2,            (3.2)
```

namely 1,134 symbolic polynomial cases, with no mismatch.  It also
independently rederived the complete endpoint list:

```text
M: w=0,k=3,q=2;
A: w=2,k<=1,Y=W;
B: w=1,k=2,Y={W,one K},                                  (3.3)
```

and its successor pullbacks `M1/M2/A1/B1/B2`.  In particular it confirmed
that no `ell>=4` state loses a successor.

The three layers of evidence are logically separated:

1. the proof note derives the clauses and the symbolic sum;
2. the exact formal division proves the remaining algebraic cancellation;
3. the raw Horn and independent multinomial enumerators audit the derivation.

Theorem ATF is therefore safe to use at `proved/agent` level.  The broader
unmatched I-only/P-only boundary and general two-branch OP remain open.

## Proposed ledger changes

None without owner instruction.
