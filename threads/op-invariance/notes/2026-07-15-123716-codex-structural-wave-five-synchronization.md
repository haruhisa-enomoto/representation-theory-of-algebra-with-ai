Date: 2026-07-15T12:37:16+09:00
Agent: codex
Type: synthesis
Campaign: universal-op-algebraically-closed
Strand: wave-five-coordination
Related strands: active-defect-exchange, weak-op-rank-free-full-hulls, cumulative-marked-activity, terminal-wall-charge

# Structural wave five synchronization

## Scope and outcome

This synchronization covers every durable package created after
`2026-07-15-113923-codex-structural-wave-four-synchronization.md` through the
present note.  Wave five followed the owner's clarification that an
OP-equivalent statement remains a live route when its formulation exposes new
tools.  That policy was productive: the wave did not prove graded OP or weak
OP, but it produced new categorical relay, closure-localization, bar-chain,
and Nakayama-boundary tools while sharply refuting several tempting shortcuts.

The four consolidated outcomes are:

1. an AR-middle theorem gives a genuine full-hull plateau relay on a broad
   two-complement subclass;
2. rank-forgetting gives a signed full-hull divergence and a common-core
   Mobius localization into paired image-closed intervals joined by a
   one-tilting bridge;
3. the actual Auslander bar differential kills the crossing relation multiple
   homologically, and endpointwise acyclic invariants cannot recover it;
4. canonical Nakayama reachability and a second-step boundary strip give local
   terminal relays, but the lollipop forces anchor-priority rather than a
   free-first or order-independent Morse reduction.

Every load-bearing proof and certificate received an independent audit.
Graded OP, weak OP, and a certified counterexample all remain open.

## O8: AR-middle relays and rank-free hull boundaries

For adjacent hereditary equal-hull coordinates

```text
R=T union {Z},       R'=T union {Y},
Q=tau^-Z,            L=tau^-Y,
C_T=add(Proj B union tau^-T),
```

assume `L=tau Q` and that the middle `E_Q` of the almost-split sequence ending
at `Q` belongs to `C_T`.  The map occurring in that almost-split sequence is
the minimal right `C_T`-approximation of `Q`: `Q` is not in `C_T`, so every
map from `C_T` is a non-retraction and factors through the right almost-split
map, while the map in an almost-split sequence is right minimal.  Its kernel
is exactly `L`.  Together with equal hull and hereditary endpoints this is a
genuine one-object plateau pivot.  The phrase in the primary note that “a
right almost split map is right minimal” must be read at this applied scope;
an arbitrary nonminimal right-almost-split map need not be right minimal.

The theorem explains both nontrivial lollipop fibers and all thirteen
nontrivial fixed-rank loop-with-two-exits fibers.  It supplies Gate B on this
AR-successor subclass, not hereditary Gate A, arbitrary Johnson connectivity,
or quotient completeness/(co)confluence.  Evidence:

```text
2026-07-15-120737-codex-ar-middle-two-complement-hull-relay.md
experiments/op-invariance/ar_middle_hull_relay_audit.py
data/op-invariance/ar_middle_hull_relay_audit.json
results/op-invariance/ar_middle_hull_relay_audit.md
```

Rank-free full hulls have an exact boundary law.  With

```text
U_Q=F-(Inj B),
U_S=tau(S-(Proj B)),
U_H=U_Q intersect U_S,
```

a Q boundary exists exactly when `U_Q subset U_S` and is then uniquely
`U_Q`; an S boundary exists exactly under the reverse inclusion and is
uniquely `U_S`.  If both exist, the grounds agree and the common top is a
single bi-boundary state.  Although the Boolean-interval argument first finds
an unrestricted candidate, boundary closure automatically gives a one-step
relative injective or projective (co)resolution, hence hereditary corner
amplitude.  Thus these are actual counted boundary states.

Rank span does not force boundary neutrality.  The exact crossing hull
`(8183,8127)` has hereditary states `2833` and `3857` in ranks five and six,
with

```text
U_Q=7953,       U_S=3865,       U_H=3857.
```

The grounds are incomparable, so its hereditary top is neither boundary
type.  Universal top heredity remains open; it has no failure in the exact
`12` records, `9` configurations, and `780` pipeline-counted rank-free hulls.
Evidence:

```text
2026-07-15-121342-codex-rank-free-hull-boundary-uniqueness-and-bi-top-refutation.md
2026-07-15-121815-codex-boundary-closure-implies-hereditary-scope-addendum.md
experiments/op-invariance/full_hull_top_boundary_discriminator.py
data/op-invariance/full_hull_top_boundary_discriminator.json
results/op-invariance/full_hull_top_boundary_discriminator.md
```

## Weak boundary OP: common coordinate cores and tilting intervals

On `2^Omega` define the fixed-wall closure operators

```text
c(R)=Fac(Inj B union R) intersect Omega,
d(R)=tau(Sub(Proj B union tau^-R)-Proj B).
```

For a realized rank-free hull `H=(cR,dR)`, the exact charge is

```text
delta(H)=1[cR subset dR]-1[dR subset cR].
```

The sum of these charges is `#Fix(c)-#Fix(d)`.  Let `j=c join d` and localize
fixed points at their least common fixed core `K=j(R)`.  If `a_Q(K),a_S(K)`
are the exact-core fiber counts and

```text
N_Q(K)=#{R in Fix(c): R subset K},
N_S(K)=#{R in Fix(d): R subset K},
```

then zeta/Mobius inversion on the common-core poset gives

```text
N_epsilon(K)=sum_(L subset K)a_epsilon(L).
```

Thus all exact-core balances are equivalent to all cumulative balances.  The
maximal-core member is weak Boundary OP on the faithful filters; the all-core
family is a sufficient strengthening, not a consequence of unrefined weak
equality and not a completed reduction to full weak OP for one algebra.

The cumulative terms have a new categorical interpretation:

```text
N_Q(K)=|[Fac(Inj B), I_K]_(ImCl(B))|,
N_S(K)=|[Sub(Proj B), P_K]_(ImCl(B))|.
```

Here `I_K=Inj B union K` and `P_K=Proj B union tau^-K` are distinct closed
walls of a hereditary relative exact structure, linked by the classical
one-tilting module `Hom_B(P_K,I_K)`.  This common coordinate core is not the
ordinary annihilator core of ledger rows 11/20: already in inward `A3`,
`K=1`, `I_K=57`, and `P_K=39`, while their ordinary biclosures differ as
recorded in the primary note.  The tool-bearing live gate is preservation or
comparison of these two truncated image-closed intervals under the tilting
bridge.

All `181` common cores in the exact `12`-record battery have balanced counts
and rank profiles.  One-step absorption on all `372+372` boundary fixed
states also verifies `cd=dc=j` on those complete Boolean grounds, but
universal coordinate-closure commutation is open.  Pointwise shortcuts fail:
the asymmetric Nakayama hull `(64,192)` has no swapped hull, and the raw cross
map has `d(64)=d(192)=192`.  Evidence:

```text
2026-07-15-122924-codex-rank-forgetting-divergence-common-core-and-tilting-intervals.md
experiments/op-invariance/full_hull_rank_forgetting_divergence.py
data/op-invariance/full_hull_rank_forgetting_divergence.json
results/op-invariance/full_hull_rank_forgetting_divergence.md
```

## O9: actual bar cancellation and the surviving chain-level gate

The normalized radical bar differential separates the A4 and crossing
discriminators.  In equioriented A4, `8->9->7` is the genuine line
`Ext^2(s_7,s_8)=k`, and the hybrid graded owner-dimension matrix has
determinant

```text
t^2(1+t^2)^2.
```

Its unique lowest-degree matching gives graded noncancellation.  This is not
a canonical ungraded `t=1` scalar determinant.

In crossing, with `alpha:8->11`, `beta:11->5`, and `gamma:5->7`, actual QPA
composition gives `beta alpha !=0` and `gamma beta=0`.  Hence

```text
d_3[alpha|beta|gamma]=[(beta alpha)|gamma]
```

is a unit pivot.  The complete `(8,7)` endpoint complex has ordered
differential

```text
[1 1]
[0 1]
```

from `B_3` to `B_2`, so it is acyclic with determinant and based torsion `1`
over `GF(2)`.  The other owner-9 endpoints `(3,7)` and `(4,7)` also have
nonzero acyclic chain groups; the owner homology row is zero, not the chain
row.

Auslander global dimension at most two exhausts positive endpoint bar
homology by `Ext^1+Ext^2`.  Adding all such homology still leaves the crossing
owner-9 row zero.  This refutes the endpointwise bar-homology owner-rank
proposal.  More generally, a finite acyclic vector-space complex is a direct
sum of unit pairs after arbitrary basis isomorphism, so every endpointwise
basis-isomorphism/unit-deletion invariant has its zero-complex value.  The
`q=1` no-go therefore covers stabilization-invariant determinant/rank zero
loci, not arbitrary raw minor sums or owner-coupled based/weighted torsion.
Unit elimination can create a Schur-complement differential on a coupled
complement, which is the precise surviving chain-level gate.  Evidence:

```text
2026-07-15-115737-codex-actual-bar-owner-differential-and-crossing-unit-cancellation.md
2026-07-15-120533-codex-full-positive-bar-homology-and-ungraded-scope-addendum.md
2026-07-15-120734-codex-auslander-bar-homology-truncation-scope-addendum.md
2026-07-15-123242-codex-o9-bar-orientation-endpoint-torsion-cross-audit.md
experiments/op-invariance/auslander_bar_owner_differential_probe.py
data/op-invariance/auslander_bar_owner_differential_probe.json
results/op-invariance/auslander_bar_owner_differential_probe.md
```

## O10: Nakayama reachability, handed relay, and priority correction

For every indecomposable projective `P=eA`,

```text
Hom_A(P,nu P)=(D(Ae))e=D(eAe) != 0.
```

Radical nilpotence in the representation-finite category turns a nonzero
radical layer into a directed AR path.  Thus the genuine Nakayama bijection
itself is a canonical projective-to-injective reachability perfect matching;
no Hall choice is needed once the actual module category is retained.

On the exact two-cycle Nakayama and lollipop controls, the corrected local
coordinate relay is

```text
rho=tau circ (tau union nu).
```

It gives the two Nakayama residual intervals and the lollipop boundary strip
`0->2->4`, with the reverse-handed inverse

```text
rho^-1=(tau union nu)^-1 circ tau^-1.
```

The loop-with-two-exits control has no relay anchor and both shores contract
completely, independently of the compatible free-wall choice.

The lollipop imposes a load-bearing correction.  Coordinate `0` freely pairs

```text
114<->115,       119<->118,       123<->122.
```

Therefore free-first contraction erases the advertised relay.  The certified
algorithm is anchor-priority: reserve the unique raw anchor and its unique
valid relay endpoints, then contract free pairs on the complement.  The
retained interval map is valid under this priority but is not order-independent.
Universal anchor/Morse precedence, multiple or overlapping anchors, and the
multiplicity-aware branching boundary operator remain open.  Evidence:

```text
2026-07-15-115739-codex-nakayama-second-step-boundary-relay.md
2026-07-15-120054-codex-canonical-nakayama-reachability-and-handed-inverse.md
2026-07-15-121553-codex-o10-anchor-priority-correction-and-independent-audit.md
experiments/op-invariance/terminal_nakayama_boundary_relay.py
data/op-invariance/terminal_nakayama_boundary_relay.json
results/op-invariance/terminal_nakayama_boundary_relay.md
```

## Consolidation decisions

- Admit the AR-middle relay, rank-free boundary law, boundary-closure heredity
  lemma, abstract divergence/Mobius theorem, image-closed interval
  identification, Nakayama reachability, and endpointwise acyclic-collapse
  lemma as `proved/agent`.
- Admit the exact control results only at `verified-computationally` in their
  stated scopes.  The fixed crossing and lollipop witnesses refute only the
  named shortcut mechanisms, not OP or weak OP.
- Supersede O9's “actual differential unconstructed” status: the endpoint
  homology construction is now constructed and refuted on crossing.  Retain
  only owner-coupled based-chain/Schur-complement data as the bar route.
- Supersede O10's free-first wording with anchor-priority.  Preserve the local
  interval relay and canonical reachability theorem at their audited scopes.
- Keep universal hereditary Gate A, non-AR relative syzygies, common-core
  interval balance, coordinate-closure commutation, owner-coupled bar torsion,
  branching terminal transport, weak OP, and graded OP open.

The universal-top-heredity observation, complete fixed control tables, and
minor duplicate-pipeline counts remain note/artifact detail rather than
separate durable ledger rows.

## Proposed ledger changes

1. Extend durable row 32 by the AR-middle sufficient relay theorem and its
   exact lollipop/loop scope; retain the two universal categorical gates.
2. Add a new durable package for rank-free boundary uniqueness and the
   divergence/common-core/image-closed-interval theorem, including the
   crossing, hull-swap, and cross-map no-gos.
3. Replace row 69's open actual-rank gate by the audited bar-homology
   refutation and endpointwise acyclic-collapse boundary; retain only
   owner-coupled based-chain data as live.
4. Extend row 70 by canonical Nakayama reachability and the local relays,
   corrected to anchor-priority with explicit overlap/confluence and branching
   gates.
5. Refresh O8--O10, add the weak common-core interval opportunity, update the
   adversarial checklist, and advance the ledger/index synchronization anchor
   to this note.
