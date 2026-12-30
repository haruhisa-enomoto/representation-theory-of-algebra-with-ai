Date: 2026-07-13 02:52 JST
Agent: codex
Type: proof

# Independent audit of the AR q5 self-exit balance

## 0. Verdict

The proof in
`2026-07-13-0245-codex-ar-q5-self-exit-balance.md` passes an independent
audit.  In the valuation-one AR quiver of a representation-finite artin
algebra, for every chain `sigma`-orbit `O` of length at least five,

```text
x_Q(O)=M5_Q(O,O)=M5_S(O,O)=x_S(O).
```

The audit checked the proof against the literal `q5` fed-set definition in
`lib/python/subcat/op_packet.py`, not against a simplified candidate rule.
It also re-ran the permanent verifier.  This result closes only the diagonal
self-exit coordinate.  It does not establish the full ordered E1 tensor,
the replacement B4 assembly, or corank four.

## 1. Exhaustiveness of the parity-rail classification

Write

```text
E_j=y_(2j),             O_j=y_(2j+1).
```

For even `L=2m`, the odd rail is the complete nonperiodic component from
`O_0=y_1` to `O_(m-1)=y_(L-1)`.  The even rail cannot meet it: it contains
`m` consecutive translation steps, whereas the complete odd component has
only `m-1`.  Thus the even rail is a simple path segment or lies on a
cycle.  In the cyclic case, a source equal to the Q-wall middle
`u=E_(m-1)` occurs precisely at

```text
j=m-1-kp,       k>=1,       j>=1,
```

where `p` is the minimal period.  These are exactly the non-base candidate
arrows in the proof.  Period one would make `u` translation-fixed; the
wall arrow `P->u` would then rotate to `u->P`, contradicting the strict-wall
2-cycle lemma.  The other terminal own-orbit arrow targets the wall endpoint
and is excluded by definition.  Hence no even candidate is omitted.

For odd `L=2m+1`, the odd rail starts at an injective and the even rail ends
at a projective, so both are simple.  If they meet, indexing their common
nonperiodic component as

```text
O_j=v_j,             E_j=v_(c+j),             c>=1
```

shows that the only possible additional occurrence of the middle source is
`E_(m-1-c)=O_(m-1)`, and it supplies the candidate displayed in (2.10) of
the audited note exactly when `c<=m-2`.  The only possible additional
occurrence of the endpoint source is at `c=1`; its chain arrow targets the
old projective `E_m` and is excluded.  This proves the asserted common raw
counts.  Reversing the word preserves the even period in the even case and
the offset `c` in the odd case, so the S raw count is the same.

## 2. Literal audit of all fed-set exclusions

At the Q wall put

```text
P=y_(L-1),       u=y_(L-2),       b=y_(L-3).
```

The implementation retains satellites in

```text
(N^+(u) union N^+(b))
 minus (Proj union N^-(u) union N^-(b) union {b}),
```

and asserts that exactly one of `u->s`, `b->s` supplies the retained
satellite edge.

For every classified non-base arrow `u->s`, the rail indices make `u,s,b`
pairwise distinct, make `u,s` nonprojective, and make both nonfixed under
translation.  Therefore:

- `s->u` would give a 2-cycle with no fixed member, contradicting Lemma D;
- `s->b` would give the forbidden transitive triangle
  `u->s->b` with chord `u->b`;
- a simultaneous `b->s` would give the forbidden transitive triangle
  `u->b->s` with chord `u->s`.

Thus every non-base candidate survives both incoming-neighbour exclusions,
the endpoint/projective exclusions, and the unique-edge assertion.  The
same proof applies in the reversed quiver.

For the base edge

```text
b->s_Q,             s_Q=y_(L-4),             tau(s_Q)=u,
```

the rail classification again makes `s_Q,u,b` distinct and makes `s_Q`
nonprojective and nonfixed.  The arrow `s_Q->b` is ruled out by Lemma D,
and a simultaneous `u->s_Q` is ruled out by the transitive triangle
`u->b->s_Q`.  The sole remaining possible failure is the incoming arrow

```text
s_Q->u = tau(s_Q),
```

so the exact Q formula is

```text
x_Q=r-[y_(L-4)->y_(L-2)].
```

In the reversed quiver the base is `y_3->y_4`; after transposition its sole
suppression becomes the original arrow `y_2->y_4`.  Hence

```text
x_S=r-[y_2->y_4].
```

This checks the handedness and every subtraction appearing in the actual
implementation.

## 3. Equality of the two suppression indicators

For even `L`, both indicators are ascent arrows on the same even rail:

```text
E_(m-2)->E_(m-1),             E_1->E_2.
```

Two mesh rotations propagate an ascent to the next ascent, and the inverse
rotations propagate it backwards.  All intervening rail vertices exist, in
both the path and periodic cases, so the indicators agree.

For odd `L`, the chain is precisely an eligible directed edge from its
projective-ending even component to its injective-starting odd component in
the graph used by the active cross-isolation theorem.  The Q indicator is
activity of the target component, and the S indicator is activity of the
source component.  If either is active, active cross-isolation (including
its opposite-algebra half) forces this eligible edge to be a self-loop.
Ascent propagation on that common component then gives the other indicator.
Thus the two indicators agree in both directions.

The length and orientation hypotheses match the cited theorem exactly:
`L` is odd, `L>=5`, the even rail ends at a projective, and the odd rail
starts at an injective.  No abstract-translation-quiver strengthening is
used.

## 4. Computational control and dependency boundary

I re-ran

```text
bash tools/uv-run python \
  experiments/op-invariance/q5_self_exit_tq_counterexample.py
```

It passed all 23 eligible chain orbits in the fixed AR meshes and both
eligible orbits in the genuine packet counterexample mesh.  It also
reproduced the six-vertex pure-translation-quiver failure
`M5_Q=0`, `M5_S=1` and the positive-length obstruction
`ell(y_3)=0`.  The computation is a handedness/control check, not an input
to the proof.

The exact downstream status is conservative:

1. diagonal `x_Q=x_S` is proved;
2. the off-diagonal/external-flux rows needed for full ordered E1 are not
   proved by this argument;
3. periodic and nonperiodic `D5tau` sector balances do not by themselves
   certify the replacement B4 formula after the failure of Lemma X''';
4. therefore neither scalar W4/B4 balance nor corank four is promoted here.

## Proposed ledger changes

None without owner instruction.  If recorded, independently reprove the AR
q5 self-exit theorem from the 02:45 note and remove only that diagonal gate
from the open dependency list.  Keep ordered E1, the B4 replacement
assembly, and corank four open.
