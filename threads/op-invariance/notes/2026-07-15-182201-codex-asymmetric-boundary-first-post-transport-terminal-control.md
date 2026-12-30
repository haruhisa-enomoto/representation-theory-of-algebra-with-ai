Date: 2026-07-15T18:22:01+09:00
Agent: codex
Type: computation
Campaign: universal-op-algebraically-closed
Strand: terminal-wall-charge
Related strands: mandatory-bypass-frame, canonical-nakayama-relay, exact-op-profiles

# Asymmetric boundary truncation gives the first exact post-global/post-transport terminal control

## Question and scope

Wave nine left a sharp search gate: an actual next terminal control should have
an AR-cyclic exact translation quiver, a nonempty terminal wall on both shores,
no global sign-reversing coordinate, and no already certified special transport
after the canonical anchors are reserved.  I first audited the established
exact corpus mechanism-first, then tested one chiral boundary truncation chosen
to break the last colored transport symmetry.  This is a directed candidate
test over `GF(2)`, not an algebra census or a universal terminal theorem.

The permanent verifier/data/result package is

```text
experiments/op-invariance/terminal_asymmetric_boundary_truncation.py
data/op-invariance/terminal_asymmetric_boundary_truncation.json
results/op-invariance/terminal_asymmetric_boundary_truncation.md
```

and runs as

```text
uv run python experiments/op-invariance/terminal_asymmetric_boundary_truncation.py
```

It recomputes the complete QPA module and AR certificates, exhausts all killed
packets on both shores, and recomputes the exact Fac/Sub/opposite-Fac profiles.

## Existing exact-corpus boundary

Reading the five AR-cyclic meshes from
`ladder_law_full_verification_v1.json` and independently rebuilding their
wall-terminal families gives:

| control | Q/S terms | Q/S charge | global Q/S coordinates | colored TQ anti-isomorphisms | exclusion |
|---|---:|---:|---|---:|---|
| `lollipop_dual` | 6/2 | 0/0 | `[0]` / `[4]` | 0 | both shores contract globally |
| `kx4` | 0/0 | 0/0 | `[]` / `[]` | 1 | empty sector |
| `kx5` | 0/0 | 0/0 | `[]` / `[]` | 1 | empty sector |
| `nak2c3` | 4/4 | 0/0 | `[]` / `[]` | 2 | the two exact colored transports remain |
| `loop_two_exits` | 192/8 | 0/0 | `[1,2]` / `[4,5,6]` | 0 | both shores contract globally |

Thus none of the established nonempty cyclic controls reaches the combined
post-global/post-special-transport gate.  This refines rather than replaces the
canonical relay certificate: the lollipop global pair overlaps its prioritized
relay, while the two Nakayama transports are the exact special mechanism on
`nak2c3`.

## The asymmetric 19-module candidate

Take the bound quiver

```text
1 --a--> 2 --b--> 3,
1 <--A-- 2 <--B-- 3,

aA=0,                 BbB=0,                 Aa=bB.
```

It is a one-sided length-three boundary truncation of the 21-module Auslander
`k[x]/(x^3)` control.  The untruncated control has no global coordinate but one
colored TQ anti-isomorphism; the asymmetric relation was selected specifically
to destroy that symmetry.

QPA knitting terminates with exactly 19 indecomposables.  The data certificate
records every dimension, top, and socle vector, all projective/injective flags,
the split almost-split middle terms, projective radicals, tau, and every AR
arrow.  Both shores satisfy exact translation incidence.  The AR arrow graph is
cyclic and neither shore has a graph source.  Matching each projective simple
top to the unique injective with that simple socle derives

```text
nu = {0:3, 1:4, 2:1}.
```

This is genuine module Nakayama data, not a predecessor-label surrogate.

## Complete terminal audit

The conventions are the synchronized ones: Q uses `tau` from a nonprojective
mesh endpoint to its translate, S reverses every AR arrow and inverts `tau`, the
shore wall is the complement of `dom(tau)`, and a terminal packet has full
predecessor zone, wall contact, nonempty positive-part factor-ladder death, and
the exact death-supported sink-SCC condition.  Its sign is

```text
(-1)^(packet size + number of sink SCCs).
```

Exhausting all `2^19` packets gives

```text
                         Q                 S
terminal terms          3174              3160
positive/negative       1587/1587         1580/1580
total charge            0                 0
global coordinates      none              none
graph sources           none              none
```

There is no relation-colored TQ anti-isomorphism.  Completed translation maps
2865 of the 3174 Q terms to charge-preserving S terms, but misses the other 309
and is neither onto nor a terminal-family bijection.  Of 1587 positive Q terms,
1433 have positive raw S images.  Every such anchor has several valid canonical
second steps: respectively 4, 5, 6, or 7 choices, with multiplicities

```text
64, 73, 562, 734.
```

Hence there is no unique canonical second-step relay and no reserved endpoint;
the anchor-relative complement is the whole terminal family.  This is a useful
new failure mode: the relay obstruction is systematic ambiguity, not absence of
local repairs.

## Mandatory-frame residue versus arbitrary Hamming contraction

Each shore has exactly one mandatory-looking bypass frame:

```text
Q: (a,x,z,b)=(8,3,16,11),
S: (a,x,z,b)=(8,0,13,12).
```

On each shore exactly 1560 terminal sign edges are certified by its frame, and
all 1560 are disjointly matchable.  The frame slice leaves 27 masks of each sign
on Q and 20 masks of each sign on S.  Thus the proved bypass-frame mechanism
does not cover the candidate.

This is not, however, a noncontractible current.  The full Hamming-one sign
graphs have respectively 17625 and 17609 edges and perfect matchings of sizes
1587 and 1580.  The verifier classifies every selected edge by toggle coordinate
and by whether it is frame-certified.  After replacing salted tuple nodes by
sorted integer-mask nodes, two complete reruns in distinct Python processes
gave identical matching digests

```text
Q  8dab0c2292b656fd8b96998ed371b4952ce02a953a2cf572215fec739b49909e
S  a7a2321765ebf06356690e3972b40f574cf52922edc90f04c83615624242db63
```

and the same toggle histograms

```text
Q  {0:862,1:176,2:180,3:70,5:72,6:50,7:56,9:51,12:28,14:18,15:12,18:12}
S  {0:1554,1:2,2:2,3:8,5:12,7:2}.
```

Only 70 of the selected Q edges are certified by the Q frame, whereas 1554 of
the selected S edges are certified by the S frame.  These frequencies belong
to one reproducibly selected maximum matching, not to the matching graph as a
canonical invariant.  They are evidence for a possible shore-dependent
priority Morse rule, not yet such a rule.

The exact conclusion is therefore deliberately split:

1. this is the first nonempty control in the audited set which survives global
   coordinates, colored transport, completed-total transport, canonical anchor
   relays, and the named mandatory-frame slice;
2. it does not supply a genuinely noncontractible anchor-relative sector,
   because an arbitrary mask-dependent Hamming matching contracts both shores.

## Exact OP profile

Independent exact Horn calculations give the common Fac(A), Sub(A), and
Fac(Aop) profile

```text
[1,3,7,14,22,33,44,53,61,64,62,57,49,38,28,19,11,6,3,1],
```

of total size 576.  There is no graded OP or weak-OP mismatch on this candidate.

## The one directed extension and why it is retired

I also performed the single authorized chiral one-point extension of the
smallest charge-one control.  Starting from the preprojective-A3 quotient with
`BA=0`, add a vertex 4 and an arrow `d:1->4`, with the additional relation
`Ad=0`.  In full, the relations are

```text
aA=0,                  Bb=0,                  BA=0,
Ad=0,                  Aa=bB.
```

QPA knitting terminates with 16 indecomposables.  Its Q/S wall families have
224/50 terms and charge 0/0, and the asymmetric extension does remove all
colored TQ anti-isomorphisms.  But vertex 3 is a Q arrow-graph source and its
coordinate globally reverses all 224 Q terminal signs.  Both shores also have
perfect Hamming sign matchings.  The extension therefore destroys the desired
charge-one residue by reintroducing exactly the global-source mechanism, and is
retired rather than expanded into a family sweep.  This finite negative is
recorded here from the same QPA/terminal routines; no permanent separate output
is warranted.

## Boundary and next mechanism

The candidate sharpens the terminal search from “find an AR cycle without a
global coordinate” to a more discriminating target.  A next actual algebra
should either produce a Hall defect/nonzero component augmentation in its full
Hamming sign graph, or expose categorical data that canonically selects the
many mask-dependent nonframe edges seen here.  The extreme Q/S difference in
frame coverage and the 4-to-7-fold relay ambiguity are the concrete new tools;
neither is counted as a proof merely because the underlying statement is
OP-equivalent in strength.

No universal OP theorem, weak-OP theorem, or OP counterexample is claimed.

## Proposed ledger changes

1. Add the asymmetric 19-module truncation under row 70/O10 as the first exact
   nonempty post-global/post-colored-transport/post-anchor control in the
   audited corpus, with Q/S terminal sizes 3174/3160 and zero charge.
2. Record that its mandatory frames leave 27 masks of each sign on Q and 20 of
   each sign on S, while the complete Hamming sign graphs nevertheless have
   perfect matchings.  Do not call this a noncontractible sector.
3. Record the systematic relay ambiguity histogram and the strongly asymmetric
   frame coverage of one reproducible full matching as mechanism leverage, not
   as a canonical chain rule.
4. Refocus the actual-sector search on a Hall defect/component augmentation or
   on categorical data that naturalizes the nonframe Hamming edges.
5. Record the single chiral one-point extension as retired: it has 16
   indecomposables and no colored anti-isomorphism, but reintroduces global Q
   source coordinate 3 and zero charge.
