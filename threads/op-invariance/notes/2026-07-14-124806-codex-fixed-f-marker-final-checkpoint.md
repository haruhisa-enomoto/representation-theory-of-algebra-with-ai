Date: 2026-07-14T12:48:06+09:00
Agent: codex
Type: synthesis
Campaign: universal corank five
Strand: occurrence-current conservation
Related strands: fixed-bounce current; global occurrence-to-five-set assembly

# Final marker checkpoint: the role map survives, one-word reversal does not close it

## 1. Corrected result retained

Read
`2026-07-14-124249-codex-fixed-f-marker-wall-switch-obstruction.md`
through the E-column correction
`2026-07-14-124422-codex-fixed-f-marker-e-row-correction.md`.
The surviving proved local statements are exactly these.

For a strict projective marker `z` and partner word

```text
q_s=[z->x_s],       tau x_s=x_(s+1),
```

at an ordinary P-rooted fixed bounce with `a=x_i,v=x_(i-1)`, one has

```text
V=[v->z]=q_(i-2),
R_v=[z->v]=q_(i-1),
U=[z->a]=q_i,                                      (1.1)
```

and `q` has no adjacent ones.  The five strict states and corrected E
possibilities are

```text
000: M,             E optional;
001: M + wall switch, E=0;
010: R_v repair,      E=0;
100: M cap V,         E optional;
101: M cap V + wall switch, E=0.                    (1.2)
```

Their raw contact-word transitions are

```text
000 -> 000 or 001,
001 -> 010,
010 -> 100 or 101,
100 -> 000 or 001,
101 -> 010.                                          (1.3)
```

In rows `001,101`, deleting `P` exposes the second ordinary F face rooted
at `z`.  A projective subdivider in the suspended display has the same
face and is therefore lifted F, not a primitive `F_sus` birth.  The triple
marker overlap `M cap E cap V` is necessarily the `100` row.

Equations (1.1)--(1.3) are a role map for the raw partner-window contact
word.  Intermediate windows in (1.3) need not themselves be ordinary
P-rooted F cores.  They do not constitute a closed fixed-F transition
complex or a signed-zero law.

## 2. Audit of the tempting one-word reversal balance

There is a tempting but incorrect shortcut: reversal exchanges the local
patterns `001` and `100` and fixes `101`, while a cyclic isolated-one word
has equally many `001` and `100` patterns.  This ignores the condition that
the distinguished P wall must itself be at an F occurrence.

Let

```text
f_i=[P->x_i],       q_i=[P_z->x_i],                  (2.1)
```

for two projective wall chains of lengths `m` and `n`.  On every
nonconstant contributing component both words have isolated ones.  A Q
P-rooted F occurrence lies at `f_i=1`; its projective marker exposes the
second `P_z`-rooted F face exactly when

```text
q_i=1.                                                (2.2)
```

Thus the Q wall-switch multiplicity for the ordered wall pair is

```text
sum_i f_i q_i.                                        (2.3)
```

For the aligned S P-wall occurrence put `j=i-m+1`.  If

```text
r_s=[x_s->I_z],
```

satellite-wall transport gives

```text
r_s=q_(s+n-1).                                        (2.4)
```

The second S fixed-bounce face uses the active contact `r_j=1` (and its
next bit is automatically zero).  Hence its multiplicity is

```text
sum_i f_i q_(i+n-m).                                  (2.5)
```

There is no isolated-word identity equating (2.3) and (2.5).  For example,
the formal cyclic words

```text
f=q=(1,0,0,0,0),       n-m=1                         (2.6)
```

give values one and zero.  This is not an actual-AR counterexample: (2.6)
only disproves the proposed combinatorial deduction from isolatedness.
The equality `#001=#100` is unweighted, whereas (2.3)--(2.5) carry the
second wall word `f` and the relative wall-length shift.

## 3. Exact stopping point

No single-wall closure is claimed.  The marker boundary changes the
distinguished F wall, and its multiplicity depends on two contact words and
their relative wall length.  The next correct local object is therefore an
ordered wall-pair component carrying at least

```text
(f,q,m,n),       the transposition P <-> P_z,
E/V/R_v labels,  two-F occurrence multiplicity.       (3.1)
```

A future proof may show that actual AR geometry imposes more relations than
the formal words in (2.6), but no such theorem is currently available.  The
bounded scans in the 12:42 note found no wall-switch occurrence and remain
diagnostic only.

Accordingly, the corrected marker automaton and wall-switch theorem are
preserved as progress; the guessed one-wall cube, fixed-F signed-zero law,
and universal corank-five conclusion are explicitly not asserted.

## Proposed ledger changes

- Preserve only the corrected role map (1.1)--(1.3), the second-F
  wall-switch theorem, and the projective `F_sus` degeneration.
- Record the weighted obstruction (2.3)--(2.5): unweighted cyclic pattern
  reversal does not balance the marker multiplicity for unequal wall
  lengths.
- Make the ordered two-wall transposition component the next fixed-F local
  object; do not reassert a one-wall cube or fixed-F signed-zero law.
