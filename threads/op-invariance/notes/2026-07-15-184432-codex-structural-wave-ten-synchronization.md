Date: 2026-07-15T18:44:32+09:00
Agent: codex
Type: synthesis
Campaign: universal-op-algebraically-closed
Strand: wave-ten-coordination
Related strands: terminal-wall-charge, restricted-representables, noninvertible-morita-context

# Structural wave ten synchronization: radical-top bypass gates, the first post-transport control, and quadratic channel labels

## Scope and outcome

This synchronization covers the complete post-wave-nine package

```text
2026-07-15-181459-codex-restricted-representable-radical-top-bypass-gates.md
2026-07-15-182201-codex-asymmetric-boundary-first-post-transport-terminal-control.md
2026-07-15-182644-codex-correction-ordered-hamming-matching-certificate.md
2026-07-15-183207-codex-unreduced-tensor-channel-and-quadratic-crossing-discriminator.md
```

and their named proof/computation artifacts.  The append-only correction is
the authority for the selected Hamming-matching digests and histograms in the
preceding terminal note.  The unrelated malformed untracked file
`2026-07-15-08480-chatgpt-independent_new_raw.md` remains excluded.

The owner's clarification about OP-equivalent formulations was load-bearing
in both successful strands.  Passing from factor ladders to restricted
representable tops produced a new sufficient theorem, while passing from
shadow counts to filtered operators isolated a quadratic branch term which is
invisible after ideal multiplication.  Neither equivalent formulation is
counted as completion merely because it restates the desired balance.

Three durable boundaries were reached.

1. The bypass-frame ladder gates now follow from two local radical-top
   inclusions.  They certify all `100/104` Kupisch frame bases, whereas the
   literal zero-map and monicity hypotheses miss many of them.
2. A nineteen-object asymmetric algebra is the first exact nonempty terminal
   control in the audited corpus to survive global toggles, colored transport,
   completed translation, canonical relays, and the mandatory-frame slice.
   Its full sign graphs nevertheless have perfect Hamming-one matchings, and
   its exact OP profile agrees.
3. The fixed-sandwich route now has an exhaustive crossing no-go for every
   coordinate word after multiplication and a first exact pre-multiplication
   discriminator.  Linear tensor channels have rank `18/19` on crossing; one
   quadratic joint fork label repairs the finite rank to `19/19`.  The repair
   is interpolation, not a canonical conservation differential.

No graded OP theorem, weak OP theorem, or certified counterexample is claimed.
The full-resolution campaign remains active.

## 1. Restricted-representable radical-top bypass theorem

For a base `C` and optional nonwall bypass leg `x`, put

```text
B = add(ind A-(C union {x})),       U=(mod A)/[B],
Ubar=U/[x],                         P=sum of the old projectives in C,
E=End_U(P)^op,                      M_y=U(P,y),
N_y=[x](P,y),                       J=rad E.
```

Let the surviving frame be

```text
a --(g_x,g_z)--> x+z --(v_x,v_z)--> b,
```

and assume every map from `x` to an old indecomposable factors through the
unique successor `v_x:x->b`.  The proved radical-top gates are

```text
v_x M_x subset J M_b,                              (RT-OD)
ker(g_x:M_a->M_x) subset J M_a.                    (RT-FS)
```

The first inclusion propagates through the unique successor:

```text
[x](P,w) subset J M_w                              (all old w).
```

Thus quotienting by `[x]` preserves the entire nonzero `E`-top of every old
restricted representable.  Nakayama gives

```text
M_w != 0  =>  Ubar(P,w)=M_w/N_w != 0,
```

which is old-death invariance `(OD)`.  If `M_x=0`, then the map
`M_a->M_x` is zero; `(RT-FS)` gives `M_a=JM_a`, hence `M_a=0`, which is
frame-shadowing `(FS)`.  The theorem therefore feeds directly into the
mandatory bypass-frame terminal-toggle theorem of wave nine.

This theorem is genuinely weaker than the first literal attempts.  On the
complete Kupisch `(2,3,4,3)` slices one has

```text
                                      Q              S
full-zone wall bases                100            104
literal v_x M_x=0                    72             76
component monicity M_a->M_x          82             92
(RT-OD)                              100            104
(RT-FS)                              100            104.
```

The equivalent top-escape condition

```text
N_w+J M_w != M_w
```

remains useful as a projective-cover formulation of `(OD)`, but is not itself
new progress.  The new content is the stronger one-boundary propagation
`(RT-OD) => N_w subset JM_w` and the radical-kernel FS certificate.

At the `kC3/J^3` mask `459`, outside the nonwall theorem scope, the old-wall
calculation sharply fails the OD gate:

```text
U(P_0,b)=[x](P_0,b)=k,              J M_b=0,
Ubar(P_0,b)=0.
```

Here the toggled `x=P_2` is exactly the projective cover of `b`.  The FS gate
still passes, so this remains an OD/top obstruction rather than a theorem
counterexample.  The coordinator independently rederived the categorical
proof and audited the factor-Hom handedness and the thin-uniserial radical
calculation.

Permanent evidence:

```text
experiments/op-invariance/factor_hom_bypass_top_gates.py
data/op-invariance/factor_hom_bypass_top_gates.json
results/op-invariance/factor_hom_bypass_top_gates.md
```

## 2. First exact post-global/post-transport terminal control

The mechanism-guided candidate is the bound quiver

```text
1 <-> 2 <-> 3,
aA=0,                    BbB=0,                    Aa=bB.
```

QPA knitting over `GF(2)` terminates with exactly nineteen indecomposables.
The certificate stores every dimension/top/socle vector, the complete split
AR mesh, all arrows and walls, and derives the genuine Nakayama completion
`nu={0:3,1:4,2:1}` from projective tops and injective socles.  Both shores
have cyclic exact translation incidence and no graph source.

The complete terminal audit gives

```text
                             Q                    S
terminal packets           3174                 3160
positive/negative          1587/1587            1580/1580
charge                        0                    0
global toggle                none                 none.
```

There is no colored translation-quiver anti-isomorphism.  Completed
translation hits only `2865/3174` Q packets.  Among `1433` positive raw
anchors, every canonical second step is ambiguous: there are `4,5,6,7`
choices with multiplicities `64,73,562,734`, and no unique relay.

Each shore has one mandatory bypass frame.  Its edges match `1560` sign pairs,
but leave `27` masks of each sign on Q and `20` of each sign on S.  The full
Hamming-one sign graphs have `17625/17609` edges and perfect matchings of
sizes `1587/1580`.  Thus the candidate is a genuine post-frame residual but
not a noncontractible current.  The final verifier uses an explicitly ordered
Hopcroft--Karp implementation; the append-only correction records its stable
digests and selected-coordinate diagnostics.  Those diagnostics are not
canonical invariants of the graph.

Exact Horn computations give the common Fac(A), Sub(A), and Fac(Aop) profile

```text
[1,3,7,14,22,33,44,53,61,64,62,57,49,38,28,19,11,6,3,1]
```

of total size `576`.  Hence the candidate is neither a graded nor a weak OP
counterexample.  A single directed chiral extension was also certified and
retired: it has sixteen indecomposables and no colored anti-isomorphism, but
reintroduces a global Q source toggle.

This changes the next terminal discriminator.  Merely removing global and
transport symmetries is no longer enough.  A next control must exhibit a Hall
defect/nonzero component augmentation in the full sign graph, or the proof
must canonically naturalize the mask-dependent nonframe edges seen here.

Permanent evidence:

```text
experiments/op-invariance/terminal_asymmetric_boundary_truncation.py
data/op-invariance/terminal_asymmetric_boundary_truncation.json
results/op-invariance/terminal_asymmetric_boundary_truncation.md
```

## 3. Unreduced tensor channels and the quadratic crossing gate

The exact stable-ideal arithmetic was promoted to
`lib/python/subcat/stable_ideal_channels.py`, with focused tests, and the
wave-nine fixed-sandwich verifier now imports it.  A full regression rerun
left the pre-refactor fixed-sandwich JSON and result byte-identical.

For a common core `K`, retain the one-sided channel arrangements

```text
P_x(A)=L_AJ_x,                    Q_y(B)=J_yR_B
```

before multiplying them together.  Their exact subspace profiles distinguish
every state on crossing `7961` (`20/20`), loop `1991` (`8/8`), and mixed D5
`519186` (`42/42`).

Deeper full sandwiches cannot recover the same information.  On crossing the
entire nonempty semigroup generated by the eight coordinate ideals stabilizes
at exactly `22` stable ideals, all with representatives of length at most two.
Including the empty-word identity, the complete profiles

```text
L_A M R_B                 (all semigroup M, all opposite states)
```

have only five Q and five S types, each in the recorded four-state groups.
This is an exhaustive semigroup closure, not a bounded word search.  No longer
coordinate word can repair crossing after terminal multiplication.

The first unreduced tensor operator retains the domains

```text
(L_AJ_x)(s,m) tensor (J_yR_B)(m,t)
```

with independent labelled coefficients and top-centers them in the relative
projector bases.  Its exact generic filtered ranks are

```text
loop 1991                7/7,
mixed D5 519186         41/41,
crossing 7961           18/19.
```

The sole crossing defect is at kept rank five.  Its Q and S relations are

```text
[6424]-[6920]-[7440]+[7936]=0,
[1561]-[3097]-[4633]+[6169]=0.
```

Every linear block-dimension feature is additive on these fork rectangles.
The first explicit discriminator is quadratic: on Q it records joint
occupation of prefix-channel `x=0` blocks `(3,0),(4,0)`, and on S joint
occupation of suffix-channel `x=8` blocks `(8,11),(8,12)`.  Each joint vector
pairs to `1` with the corresponding rectangle relation.  Their rank-one outer
product raises the rank-five block from `5` to `6`, giving total filtered rank
`19/19`; the modular determinant is `668213` and both inverse compositions
pass.  A separate worker independently rechecked the semigroup closure,
generic-rank argument, filtered centering, rectangle pairings, stable-ideal
arithmetic, and modular-to-rational inference.

This is exact finite-control interpolation, not a universal filtered operator.
The coefficients are independent representation labels and the fork blocks
were chosen after seeing crossing.  The remaining O12 lemma is to derive the
quadratic joint term, its sign, and its normalization functorially before
multiplication, for example from a determinant line or a two-branch bar
differential.

Permanent evidence:

```text
experiments/op-invariance/representation_labelled_tensor_channel_operator.py
data/op-invariance/representation_labelled_tensor_channel_operator.json
results/op-invariance/representation_labelled_tensor_channel_operator.md
lib/python/subcat/stable_ideal_channels.py
lib/python/subcat/test_stable_ideal_channels.py
```

## 4. Verification and consolidation decisions

The coordinator reran all three new permanent verifiers, the refactored
fixed-sandwich verifier, Python byte-compilation, JSON validation, the focused
library tests (`3/3`), and the maintained suite (`25/25`).  `git diff --check`
passed.  The selected Hamming matching and the channel operator received
separate adversarial audits; the restricted-representable theorem was
independently rederived by the coordinator.

The durable consolidation is:

- admit the radical-top bypass theorem as `proved/agent`, independently
  reproved, and retain its `100/104` Kupisch application as
  `verified-computationally`;
- admit the nineteen-object algebra as the first exact post-global/
  post-transport control in the audited corpus, but record its terminal
  contraction and exact OP equality rather than calling it a residue or
  counterexample;
- admit the crossing coordinate-word saturation as an exact no-go and the
  quadratic tensor discriminator as `verified-computationally` finite-control
  leverage, not as a canonical partial equivalence or OP proof;
- do not resume broader census work from either negative control;
- retain both tool-bearing equivalent formulations because they now expose
  specific independent next lemmas.

## Proposed ledger changes

1. Extend row 70/O10 by the restricted-representable radical-top theorem, its
   `100/104` certificate, and the nineteen-object post-transport control with
   perfect full Hamming matchings.
2. Refocus O10 on deriving the radical inclusions from static boundary data,
   naturalizing variable-coordinate Hamming edges, or finding an actual Hall
   defect/component augmentation after all known transports and frames.
3. Extend row 72/O12 by the exhaustive `22`-ideal crossing word no-go, the
   `7/7`, `41/41`, `18/19` unreduced tensor ranks, and the quadratic fork
   repair to `19/19` at finite-control scope.
4. Refocus O12 on a functorial determinant-line/two-branch bar differential
   producing the joint label before multiplication and proving universal
   partial-inverse normalization.
5. Add adversarial warnings that literal Hom annihilation is stronger than
   death preservation, arbitrary perfect Hamming matching is not a canonical
   Morse rule, deeper full sandwiches cannot recover one-sided crossing data,
   and finite interpolating inverses do not prove conservation.
6. Advance the ledger/index cutoff to this synchronization note while leaving
   the campaign active.
