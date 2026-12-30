# A three-mesh phase potential for tau transport

Date: 2026-08-30T14:20:51+09:00

Agent: Codex (GPT-5.6)

## Scope and status

Continue with a linearly cut three-arm block from Claims 45--46.  This note
proves a finite-memory combinatorial criterion for the interval transport
inequality and records an exact fixed phase satisfying that criterion in the
current 748-state scope.  The criterion is `proved/agent`; the assertion that
all terminal Auslander--Reiten blocks satisfy its local hypotheses remains
open.

## 1. The binary potential criterion

Write `T_i=(p_i,q_i)` and

```text
d_i=q_i-p_(i+1).
```

For a triple state `s_i=(T_i,T_(i+1),T_(i+2))`, choose
`phi_i in {0,1}`.  Suppose that

```text
d_i>=0,                                                   (1)
d_i+d_(i+1)>=1+phi_i,                                    (2)
d_(i+2)>=1+phi_(i+1)-phi_i.                              (3)
```

Then every contiguous word `d_a,...,d_b` has sum at least `b-a`.
For a one-letter word this is `(1)`.  For at least two letters, use `(2)`
on the first two and sum `(3)` over the remaining shifts.  The phase terms
cancel, leaving

```text
sum_(i=a)^b d_i
 >=1+phi_a+(b-a-1)+phi_(b-1)-phi_a
 =b-a+phi_(b-1)
 >=b-a.
```

This proves Claim 46.  In particular, the unbounded parenthesis inequality
has been reduced to configurations of at most four adjacent meshes.

## 2. The fixed phase

Define `phi(T,T',T'')=1` precisely on the following 25 triples and set it to
zero on every other triple:

```text
(00,03,01)

(01,03,02) (01,03,03) (01,03,13) (01,13,02)

(02,02,02) (02,02,03) (02,03,03) (02,03,13)
(02,13,03) (02,13,13) (02,23,03)

(03,03,03) (03,03,13) (03,03,23)
(03,12,02) (03,12,03)
(03,13,03) (03,13,13) (03,13,23)

(12,02,03) (12,03,13)

(13,12,03) (13,13,13) (13,13,23).
```

Here `pq` abbreviates the type `(p,q)`.  The table is fixed in the durable
verifier; it is not fitted separately to each algebra.

On a four-mesh shift, `(3)` has a particularly small interpretation.  A new
gap zero must move phase `1 -> 0`; a new gap one may preserve phase or move
`1 -> 0`, but may not move `0 -> 1`; gaps at least two satisfy `(3)`
automatically.  Thus the phase records whether the current three-mesh window
has enough stored transport to absorb the next zero gap.

## 3. Exact certificate and minimal local scale

The durable verifier now records the distinct triple states and quadruple
shifts on every linearly cut block.  In the exact scope of Claim 45 there are

```text
three-mesh states       66
four-mesh shifts        87
phase-one states        25.
```

There is no failure of `(2)` or `(3)`.  Along with the already certified
adjacent inequality `(1)`, Claim 46 therefore reproduces the full interval
transport certificate.

The four-mesh scale is not an arbitrary enlargement.  Exact pair and
three-mesh windows can be concatenated to the synthetic type word

```text
00,01,03,23,33,
```

whose gap word is `(0,1,1,0)` and has total two instead of the required
three.  That full word does not occur: its incompatible overlap is first
detected by the four-mesh shifts.  Thus, within the present exact data,
three-mesh memory is insufficient and four meshes are the minimal successful
local scale.

The exact command and conventions remain

```text
uv run python experiments/magnitude-module-categories/verify_tau_orbit_branch_balance_diagnostics.py \
  --output data/magnitude-module-categories/tau-orbit-branch-balance.json
```

over `GF(2)`, with right modules, left-to-right path composition, and uncapped
QPA knitting.  The two new phase failure lists are empty.  This is
`verified-computationally` only in the stated finite scope.

## 4. New universal target

The interior theorem no longer needs an induction over an arbitrarily long
block.  It is enough to prove, for the fixed phase table above:

1. the adjacent inequality `(1)`, including projective/injective
   substitutions;
2. the three-mesh initialization inequality `(2)`; and
3. the four-mesh shift inequality `(3)`.

Liu's five-arrow length comparison supplies the boundary-free part of item
1.  Items 2--3 are now finite local sectional configurations and are the
natural place to apply Brenner's composition-length no-hook propagation or a
four-section refinement of Bautista's `D4` recurrence.  No covering or
finite-hammock theorem is involved in the reduction.

The endpoint alternatives and the equality lift through rejection remain
separate open tasks.

## Canonical implications

- Add the binary-potential criterion as Claim 46.
- Record the fixed 25-state phase certificate as Claim 47.
- Replace the unbounded interior parenthesis target by the adjacent,
  three-mesh, and four-mesh local inequalities `(1)`--`(3)`.
