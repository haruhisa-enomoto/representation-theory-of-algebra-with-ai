Date: 2026-07-15T13:03:05+09:00
Agent: codex
Type: synthesis
Strand: terminal wall-charge and Nakayama relay
Related strands: cyclic terminal reversal; signed Morse cancellation

# Linear branching-boundary Morse operator: first confluence and first nonunique residue

## Scope and outcome

This note carries out O10's first multiplicity-aware branching test on the
existing exact QPA-derived controls.  It does not use an accidental abstract
translation-quiver anti-isomorphism.

There are two complementary conclusions.

1. On reversed lollipop, the first actual two-exit projective boundary gives a
   linear four-term correction with a unique one-toggle matching.  Its support
   is disjoint from both the reserved handed interval and the ordinary
   same-shore complement.  An explicit chain map verifies anchor-priority local
   confluence.
2. On the next three-exit boundary, `loop_two_exits`, multiplicity collisions
   produce an exact signed three-cube.  Any fixed global coordinate contracts
   it to zero, but arbitrary greedy one-edge cancellation is not confluent:
   nine maximal matchings are complete and eight maximal matchings leave four
   distinct antipodal residual pairs.  Every failed matching has an exact
   alternating length-three gradient path whose boundary is its residue.

Thus the first multi-exit boundary is locally benign, while the next control
refutes **anchor priority alone plus arbitrary greedy complementary matching**
as a unique-residual rule.  The obstruction is to the literal normal form, not
to chain homology.  A viable generalization must select a globally coherent
coordinate or retain the induced gradient-path/Schur-complement differential.

This reformulation is not weaker than cyclic terminal reversal in universal
scope, but it exposes global-coordinate and algebraic-Morse tools unavailable
in the raw terminal statement, so it remains a potentially useful route rather
than a mere renaming.

## Actual multiplicity-aware operator

Use right-module conventions.  Let

```text
hat_tau = tau union nu
```

be the genuine total translation labeling; it is a bijection on each fixed
control.  If `P` is an original projective, the corresponding reverse-shore
wall vertex is `nu(P)`.  The actual projective boundary row records the
indecomposable radical summands

```text
rad P = direct sum_y y^{m(y,P)},
```

equivalently the actual irreducible arrows `y -> P`, with multiplicities.  For
a reverse packet `C` containing `nu(P)`, its raw inverse total-translation
image contains `P`.  Define linearly

```text
B_P(C) = sum_y m(y,P)
               [(hat_tau^{-1}(C) - {P}) union {y}].
```

Repeated set-union outputs are collected with their full signed incidence
multiplicity before any cancellation.  The coefficient of a source packet is
the terminal charge

```text
epsilon(C) = (-1)^(|C|+s(C)).
```

The kept/deleted conversion multiplies the whole current on both shores by the
same global factor `(-1)^n`.  Here `n=7` and `n=11`, so the factor is `-1` in
both controls.  It changes neither the matching graph nor the confluence
statements, but it is retained in the artifact.

The AR input is genuine: the tested branch vertices are certified arrows in
the exact QPA-derived AR control.  The subsequent Boolean packet-chain
calculation is an ambient correction complex; its intermediate masks are not
being asserted to be terminal closed subcategories.

## Reversed lollipop: exact two-exit chain map

Take original projective `P=1`.  Its boundary row is

```text
[-1, 1, 0, 0, 0, -1, 0],
```

so `rad P = 0 direct-sum 5`, both with multiplicity one, and `nu(P)=3`.
The reserved reverse source interval from the previous relay is

```text
123(-) -> 107(+).
```

Raw inverse total translation sends `107` to `122` and `123` to `126`.
Replacing the `P=1` coordinate by the two radical branches gives

```text
B(107) = [120] + [121],
B(123) = [124] + [125].
```

Hence the signed branch current is

```text
[120] + [121] - [124] - [125].                 (1)
```

Its opposite-sign Hamming-one graph has exactly two edges and exactly one
maximal matching:

```text
124(-) -> 120(+),
125(-) -> 121(+),
```

both toggling coordinate `2`.  The matching is complete.

There is also an exact augmented chain map.  Orient every edge from its
negative to its positive endpoint.  For the domain edge
`e = (123 -> 107)`, define

```text
F_0([107]) = [122] + [120] + [121],
F_0([123]) = [123] + [124] + [125],

F_1(e) = (123 -> 122) + (124 -> 120) + (125 -> 121).
```

Directly,

```text
partial F_1(e)
  = [122]+[120]+[121]-[123]-[124]-[125]
  = F_0([107]-[123])
  = F_0 partial(e).
```

The three relevant supports are pairwise disjoint:

```text
reserved handed interval:       {122,123},
branch correction:              {120,121,124,125},
ordinary Q-complement pairs:    {114,115,118,119}.
```

Consequently branch contraction and ordinary same-shore contraction commute
literally.  Either order leaves the same handed interval isomorphism
`123(-)->122(+)`.  This proves anchor-priority local confluence on the first
exact multi-exit boundary.

## Loop control: multiplicity collision cube

Now take original projective `P=0` in `loop_two_exits`.  The exact boundary row
is

```text
[1, -1, -1, 0, 0, 0, -1, 0, 0, 0, 0],
```

so

```text
rad P = 1 direct-sum 2 direct-sum 6,
nu(P) = 3.
```

Applying `B_P` to all eight reverse terminal packets gives `24` raw branch
incidences.  Because set union can insert a branch already present, these
incidences collide.  The eight surviving masks have raw incidence
multiplicities

```text
1, 1, 3, 3, 3, 3, 5, 5.
```

After signed aggregation every coefficient is again `+1` or `-1`, and the
current is

```text
-[1008] + [1010] + [1012] - [1014]
+[2032] - [2034] - [2036] + [2038].            (2)
```

These are the eight vertices of the cube with base mask `1008` and optional
coordinates `{1,2,10}`.  Signs alternate across every cube edge.  Therefore a
fixed global toggle along coordinate `1`, `2`, or `10` is a complete matching;
coordinates `1` and `2` are genuine projective-wall coordinates.  Every such
global rule has the same empty residual.

## Exact failure of arbitrary greedy confluence

The full opposite-sign Hamming-one graph of (2) has twelve edges.  Exhaustive
exact enumeration gives

```text
17 maximal matchings:
    9 of size 4, with empty residual;
    8 of size 3, with nonempty residual.
```

The eight incomplete matchings leave four distinct antipodal residual pairs.
For a concrete comparison, the global coordinate-`1` matching is

```text
(1008,1010), (1014,1012), (2034,2032), (2036,2038),
```

and leaves nothing.  In contrast,

```text
M = {(1008,1010), (1014,2038), (2036,2032)}
```

is maximal but leaves

```text
-[2034] + [1012].                              (3)
```

It is maximal because the two remaining masks differ in all three optional
coordinates and hence have no one-toggle edge.  This is already an exact
chain-level certificate that arbitrary greedy deletion has no unique residual.

The failure is not homological.  Relative to the same matching `M`, there is
the alternating path

```text
2034(-) -> 1010(+) -> 1008(-) -> 1012(+),
```

whose edge roles are respectively unmatched forward, matched reverse, and
unmatched forward.  In signed edge notation its one-chain is

```text
(2034 -> 1010) - (1008 -> 1010) + (1008 -> 1012),
```

and its boundary is exactly (3).  The artifact stores an analogous alternating
length-three certificate for each of the eight incomplete maximal matchings.
Thus a full algebraic Morse reduction can pass the cancellation through a
gradient path even though literal pair deletion gets stuck.

The previous loop relay has empty reserved residue, so there is no anchor here
that can choose among these complementary matchings.  Anchor reservation is
therefore necessary in lollipop but is not by itself a global matching rule.

## Reproduction and exact scope

Run

```bash
uv run python experiments/op-invariance/terminal_branching_boundary_morse.py
```

Artifacts:

- `experiments/op-invariance/terminal_branching_boundary_morse.py`
- `data/op-invariance/terminal_branching_boundary_morse.json`
- `results/op-invariance/terminal_branching_boundary_morse.md`

The JSON contains the source-artifact hashes, actual boundary rows and arrow
checks, every raw branch incidence, aggregated multiplicities, all maximal
matching counts, all global-coordinate matchings, the lollipop chain-map
identity, and all eight alternating gradient-path certificates.

This proves neither cyclic terminal wall-charge reversal nor a universal
branching-boundary operator theorem.  It proves the stated local chain map and
local confluence on the first two-exit actual control, and it refutes arbitrary
greedy unique-residual confluence on the next three-exit actual control.

## Proposed ledger changes

1. Extend row 70 with the multiplicity-aware operator
   `B_P(C)=sum_y m(y,P)[(hat_tau^{-1}C-{P}) union {y}]` on the fixed actual
   controls.  Record the reversed-lollipop two-exit chain map and pairwise
   disjoint-support confluence as `proved/agent`.
2. Record as `refuted` the stronger rule "reserve anchors, then greedily delete
   arbitrary available complementary one-toggle pairs": the loop three-exit
   cube has nine complete and eight incomplete maximal matchings, with four
   distinct residual pairs.  Qualify that every incomplete residue is killed by
   an exact alternating length-three gradient path.
3. Replace O10's immediate branching-multiplicity gap by the sharper target:
   construct a canonical globally coherent coordinate/gradient-path Morse rule
   compatible with anchors and prove its critical-pair confluence, especially
   when branch correction support overlaps a reserved interval.  Do not treat
   the present local result as cyclic reversal.
4. Add an adversarial warning: anchor priority does not select the complementary
   matching.  Empty global-coordinate residue can coexist with nonempty maximal
   greedy residues, so confluence claims must specify the matching discipline
   or retain Schur-complement differentials.
