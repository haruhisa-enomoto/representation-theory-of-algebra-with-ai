# Interval transport and endpoint strictness

Date: 2026-08-30T13:56:31+09:00

Agent: Codex (GPT-5.6)

## Scope and status

Continue in Claim 30's terminal representation-finite category and retain
Claim 45's type `(p_i,q_i)` on a linearly cut maximal three-arm block.  This
note strengthens the exact diagnostic target and separates the interior
transport statement from the endpoint strictness statement.  It does not
prove either statement universally.

## 1. Interval form of the transport inequality

For a block

```text
(p_1,q_1),...,(p_L,q_L)
```

put

```text
d_i=q_i-p_(i+1),                 1<=i<L.
```

The exact 748-state verifier now tests every contiguous gap interval, not
only prefixes.  It finds no failure of

```text
d_a+...+d_b>=b-a,                1<=a<=b<L.              (1)
```

Equivalently, after assigning weight `d_i-1` to the transition, every
contiguous interval has weight at least `-1`.  Thus two zero-gap transitions
cannot occur without enough intervening excess to compensate one of them.
This is the precise parenthesis statement suggested by the arm tracks.

The length-one instances of `(1)` give `d_i>=0`.  Liu's five-arrow length
comparison proves this for a boundary-free adjacent pair: after identifying
the three translated middle terms, a monic arm at the next level whose
predecessor is epic would force projective and injective middle terms.  The
open part is quantitative control of those boundary substitutions and the
pairing of zero gaps over longer intervals.

## 2. Endpoint alternatives

The same exact scope has no failure of

```text
p_1<=1,       q_L>=2,       q_L-p_1>=2.                 (2)
```

In the borderline endpoint case it also has no failure of

```text
q_L-p_1=2  implies  d_1+...+d_(L-1)>=L-1.              (3)
```

These conditions are deliberately recorded separately from positivity.
They expose the remaining boundary theorem instead of hiding it inside the
final numerical inequality.

Indeed, transport telescopes as

```text
sum_(i=1)^L(q_i-p_i-1)
 =q_L-p_1-L+sum_(i=1)^(L-1)d_i.                        (4)
```

If `q_L-p_1>=3`, apply `(1)` to the full gap word to obtain total gap at
least `L-2`; then `(4)` is at least one.  If `q_L-p_1=2`, condition `(3)`
again makes `(4)` at least one.  For `L=1`, condition `(2)` gives the same
conclusion directly.  Thus `(1)`--`(3)` imply strict positivity of every
nonempty linearly cut block.

## 3. Exact verification

The conventions and command are unchanged:

```text
uv run python experiments/magnitude-module-categories/verify_tau_orbit_branch_balance_diagnostics.py \
  --output data/magnitude-module-categories/tau-orbit-branch-balance.json
```

The exact scope consists of 748 terminal states, 4,836 tau-orbits, and 622
maximal three-arm blocks over `GF(2)`, using right modules, left-to-right path
composition, and uncapped QPA knitting.  All thirteen recorded failure lists
are empty, including the new interval, endpoint, and endpoint-strictness
lists.  This remains `verified-computationally` only in that finite scope.

## 4. Proof route

The cover-free proof target is now three bounded lemmas.

1. Extend Liu's adjacent inclusion across projective/injective substitutions.
2. Use the composition-length no-hook propagation to show that two zero-gap
   events in one interval require an intervening excess event, with
   multiplicity as in `(1)`.
3. Prove `(2)` from maximality of the three-arm block and prove the single
   borderline correction `(3)` at the injective/projective ends.

Bautista's sectional `D4` recurrence remains auxiliary: its unrestricted
projective correction cone does not imply item 2.  A tempting stronger
componentwise separation of boundary leaves also fails in exact examples,
so the proof must retain the cross-level transport rather than treating
smoothed colour components independently.

Even after these terminal lemmas are proved, equality still has to be lifted
through the rejected four-middle meshes.

## Canonical implications

- Strengthen Claim 45 from prefix transport to the interval statement `(1)`.
- Split strict block positivity into the interior interval lemma and the two
  endpoint alternatives `(2)`--`(3)`.
- Keep tau transport as the leading cover-free terminal route.
