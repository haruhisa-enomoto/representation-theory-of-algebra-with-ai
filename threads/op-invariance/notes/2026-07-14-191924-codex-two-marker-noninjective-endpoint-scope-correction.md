Date: 2026-07-14T19:19:24+09:00
Agent: codex
Type: correction
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: primitive suspended hook; projective-marker current; rank-changing contact incidence

# The generic two-marker packet requires a noninjective terminal role

## 1. Correction

The generic statements in
`2026-07-14-183744-codex-hsus-two-marker-raw-seat-decomposition.md`
and
`2026-07-14-184746-codex-two-marker-remaining-rank-changing-residue.md`
were written for six distinct roles

```text
d -> p -> s -> q -> a -> x,
tau(s)=d,       tau(x)=q,
p,q Q-projective,       a Q-injective.
```

Their displayed hypotheses make `a` the unique Q-injective in the left
window `D={d,p,s,q,a}`, but they do not state that `x` is noninjective.
That omission matters.  If `x` is Q-injective, then it is an S-projective
root.  The asserted S-family on the marker window

```text
W={p,s,q,a,x}
```

is then not merely

```text
empty < a < aq < aqs < aqsp;
```

it acquires an additional root sector generated from `x`.  In particular,
the claims that `x` has S-color throughout that family and that the displayed
Q/S raw currents exhaust the marker window no longer follow.  Thus the two
generic theorems are too broad under their written hypotheses.

## 2. Repaired scope

Add the hypothesis

```text
x is Q-noninjective,
```

equivalently, `a` is the unique Q-injective role in the marker window `W` as
well as in the left primitive window.  Retain all the other strict hypotheses:
valuation one, distinct roles, the displayed induced chain and translates,
no extra contact/fold/collision, and a singly claimed six-role pushforward.

Under this repaired scope, `x` is not an S-projective root.  The Q and S
families displayed in the two notes are unchanged, so their exact identities
remain valid:

```text
-1/2[sqa;D]_S  pairs once with  +1/2[psq;W]_Q,

N_W+1/2[pqa;W]_Q = partial J_a,
N_W=-1/6([p]+[q]+[pq]),
```

and, after the central same-color `1/6` pairing and the unique S lift, the
remaining marker current is

```text
E_W=+1/6[qa;W]_Q^(x:L)-1/2[G;W]_S^(x:S),
G={p,s,q,a},
```

with augmentation `-1/3`.  It therefore still requires an external `+1/3`
contact/claimant packet.  The once-only conclusion remains restricted to the
singly claimed labelled class; multiple claims or extra contacts still
require a global claimant differential.

## 3. Concrete controls

The two `poset_n5_a` occurrences use

```text
(d,p,s,q,a,x)=(3,i,13,0,8,12),       i=1,2.
```

Their exact AR data have `12` noninjective.  Hence the concrete raw-current
tables, early primitive/marker cancellation, and rank-changing residue in the
18:37 and 18:47 notes remain valid.  This correction changes only the claimed
generic scope; it does not alter those two occurrences or any coefficient in
their displayed currents.

## Proposed ledger changes

- Record the clean two-marker cancellation and residue only with `x`
  Q-noninjective and the existing singly claimed valuation-one hypotheses.
- Do not promote the two generic statements under their original broader
  wording.
- Retain the concrete `poset_n5_a` instances and the external `+1/3` gate.
