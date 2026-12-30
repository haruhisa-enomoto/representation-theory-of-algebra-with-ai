Date: 2026-07-15T11:57:39+09:00
Agent: codex
Type: proof
Campaign: universal-op-algebraically-closed
Strand: terminal-wall-charge
Related strands: signed-morse-matching, marked-boundary-relay, translation-quiver-realizability

# Nakayama total translation acquires a canonical second-step boundary relay

## Outcome

This note constructs the requested signed relay on the exact two-cycle
Nakayama and reversed-lollipop controls.  It is not a fitted permutation and
is not the already-refuted raw total-translation rule.

Complete the partial AR translation by the genuine module-theoretic Nakayama
bijection

```text
hat_tau = tau union nu : ind A -> ind A.                    (0.1)
```

For a positive terminal anchor `C+` whose raw image
`D+=hat_tau(C+)` is a positive terminal packet on the reversed shore, suppose
an adjacent negative packet `C-` differs from `C+` in the coordinate `x`.
The successful relay is

```text
rho(x)=tau(hat_tau(x)),
D-=D+ symmetric_difference {rho(x)}.                       (0.2)
```

On the exact controls, require additionally that `D-` be negative terminal.
This condition selects one and only one adjacent negative packet at every
positive anchor.  Before applying (0.2), terminal pairs supported on a free
projective-wall coordinate are contracted on their own shore.

The resulting rows are

```text
nak2c3:          53(-) -> 61(+),  x=3,  hat_tau(x)=2, rho(x)=3,
                   maps to 53(-) -> 61(+);

nak2c3:          58(-) -> 62(+),  x=2,  hat_tau(x)=3, rho(x)=2,
                   maps to 58(-) -> 62(+);

lollipop_dual:  123(-) -> 122(+), x=0,  hat_tau(x)=2, rho(x)=4,
                   maps to 123(-) -> 107(+).                (0.3)
```

The raw negative images are respectively `57`, `54`, and `111`, none of
which is terminal.  Thus (0.2) is a genuine repair rather than a restatement
of raw total translation.

There is also a local chain-level statement.  Opposite-sign terminal-toggle
pairs are elementary Morse intervals.  Contracting the internal intervals
and applying (0.2) gives an isomorphism of the residual interval complexes:
two intervals on the Nakayama control and one on lollipop.  The
loop-with-two-exits killer has no positive raw anchor at all, but both of its
terminal families contract completely by free wall coordinates, so its
reduced map is zero.

This is a proved local mechanism and an exact three-control certificate.  It
does not prove arbitrary cyclic charge reversal, weak OP, or OP.  The
universal problem is now sharply located at branching boundary relays and the
existence of compatible same-shore contractions.

## 1. Signed terminal-toggle contraction

Let `F` be a finite family of terminal packets with charge

```text
epsilon(C)=(-1)^(|C|+s(C)) in {+1,-1}.                      (1.1)
```

Its terminal adjacency graph joins packets differing in one vertex.  Write
`[C-,C+]` for an edge oriented from a negative packet to a positive packet,
so

```text
partial[C-,C+]=[C+]-[C-].                                  (1.2)
```

### Lemma 1.1 (terminal matching current lemma)

Let `M` be any vertex-disjoint matching of negative to positive packets in
the terminal adjacency graph, and let `Crit(M)` be the unmatched packets.
Then the signed terminal current satisfies

```text
sum_(C in F) epsilon(C)[C]
 = partial sum_((C-,C+) in M)[C-,C+]
   + sum_(C in Crit(M))epsilon(C)[C].                       (1.3)
```

If toggling one coordinate `p` is a fixed-point-free involution of a subfamily
and preserves the parity of the sink-SCC count, its toggle pairs give such a
matching.  In particular that whole subfamily has zero charge.

**Proof.**  Each matched pair contributes exactly
`[C+]-[C-]=partial[C-,C+]`; summing gives (1.3).  For a coordinate toggle,
the packet sizes have opposite parity, and the assumed sink-SCC parity makes
the charges opposite.  QED.

This identity is the degree-zero form of an elementary chain homotopy.  On
one matched interval retract both endpoints to `C+` and put

```text
H(C-)=-[C-,C+],   H(C+)=0.
```

Then `partial H=id-pi` on vertices.  Direct sums give the homotopy for a
matching.  No higher cubical face is being silently asserted.

### Lemma 1.2 (relay of residual intervals)

Suppose internal matchings on two shores leave disjoint residual pairs
`(C_j^-,C_j^+)` and `(D_j^-,D_j^+)`, and suppose (0.2) gives a bijection of
those pairs.  The maps

```text
f_0(C_j^epsilon)=D_j^epsilon,
f_1([C_j^-,C_j^+])=[D_j^-,D_j^+]                           (1.4)
```

form a chain isomorphism of the residual interval complexes.

**Proof.**  Both differentials are `positive minus negative`, so
`partial f_1=f_0 partial` on every interval.  Bijectivity is componentwise.
QED.

Lemmas 1.1--1.2 are useful beyond these controls, but their hypotheses are
not yet proved for arbitrary actual AR quivers.

## 2. The two-cycle Nakayama control

The exact terminal families on both shores are

```text
negative: 53={0,2,4,5}, 58={1,3,4,5},
positive: 61={0,2,3,4,5}, 62={1,2,3,4,5}.                  (2.1)
```

The genuine fixed-algebra Nakayama bijection fixes projective-injectives
`0,1`.  Thus

```text
hat_tau=(2 3)(4 5),                                        (2.2)
```

with `0,1` fixed.  The positive anchors are fixed as packets:
`hat_tau(61)=61` and `hat_tau(62)=62`.  The two source edges differ in
coordinates `3` and `2`.  Formula (0.2) advances the raw coordinates once
around the internal tau two-cycle:

```text
3 -> hat_tau(3)=2 -> tau(2)=3,
2 -> hat_tau(2)=3 -> tau(3)=2.                             (2.3)
```

This gives the first two rows of (0.3).  There are no internal packets left
to contract, so Lemma 1.2 gives a two-interval chain isomorphism.

This construction is separate from accidental translation-quiver symmetry.
There are exactly two TQ anti-isomorphisms to the reverse,

```text
(4 5),                 (0 1)(2 3),                         (2.4)
```

where the second display suppresses the fixed vertices.  The canonical total
translation (2.2) is neither one.  Its relayed action happens to agree with
the first anti-isomorphism on these four masks because every mask contains
both `4` and `5`; that coincidence is not the definition or proof of the
relay.

The wall reachability graph has two perfect matchings.  Its distance matrix
from projectives `0,1` to injectives `0,1` is

```text
       0  1
0:     0  2
1:     2  0.                                               (2.5)
```

Here the canonical Nakayama matching is the unique distance-minimizer.  All
four projective-top/injective-socle defects are one.

## 3. The lollipop boundary strip

The Q terminal current is

```text
-[114]+[115]+[118]-[119]+[122]-[123].                      (3.1)
```

After reserving the unique positive raw anchor `122`, toggle the projective
wall coordinate `0` on the remaining four packets:

```text
114(-) <-> 115(+),
119(-) <-> 118(+).                                         (3.2)
```

Lemma 1.1 contracts (3.2).  The Q residue is the interval
`123(-)->122(+)`.  The S terminal family is already the single interval

```text
123(-) -> 107(+).                                          (3.3)
```

The genuine Nakayama wall bijection is

```text
nu(0)=2,  nu(1)=3.                                         (3.4)
```

The total translation sends `122` to `107`, but sends `123` to the
nonterminal packet `111`.  Their source difference is `x=0`; hence the raw
image coordinate is `nu(0)=2`.  Now `2` is an injective wall vertex with the
unique outgoing irreducible arrow

```text
2 -> 4,      tau(2)=4.                                     (3.5)
```

The strict injective-socle identity is exactly

```text
ell(2)-ell(4)=2-1=ell(soc 2)=1.                            (3.6)
```

After reversal, `2` is projective, `4->2` is its unique incoming boundary
arrow, and the same equality is the strict projective-top identity.  Thus
`2->4` is a genuine two-sided boundary strip, not a chosen permutation.
Formula (0.2) replaces the failed raw toggle at `2` by the boundary toggle at
`4`:

```text
107 symmetric_difference {4}=123.                         (3.7)
```

Lemma 1.2 now maps (3.2)'s residual complement
`123(-)->122(+)` to (3.3).  This is the promised
Nakayama-plus-boundary-relay chain map.

The wall Hall theorem is necessary but not canonical enough on its own.  The
directed distance matrix from projectives `0,1` to injectives `2,3` is

```text
       2  3
0:     3  2
1:     2  1.                                               (3.8)
```

Both perfect matchings have total distance four, and all four strict boundary
defects are one.  Hence reachability, shortest total distance, and top/socle
defect weights do not select (3.4).  The genuine module Nakayama bijection is
essential additional data.  An exact permutation audit finds no TQ
anti-isomorphism for lollipop, so (3.7) cannot be attributed to accidental
opposite symmetry.

## 4. The loop-with-two-exits killer

The rule (0.1)--(0.2) and the internal contraction step were fixed using only
the first two controls before testing `loop_two_exits`.

This control has Q/S terminal counts `192/8`.  None of the eight raw
total-translation hits preserves charge, so there is no positive relay anchor
and (0.2) produces no row.  This does not leave a residue:

```text
Q: either projective 1 or projective 2 freely toggles all 192 terms;
S: either projective 4 or projective 5 freely toggles all 8 terms.           (4.1)
```

The Nakayama-compatible free choices are `1->4` and `2->5`.  Each choice gives
a complete matching under Lemma 1.1.  Therefore both residual currents are
zero and the reduced chain map is the unique zero map.  No label-dependent
choice between the two contractions is asserted; their common reduced result
is choice-independent.

The reachability graph is complete bipartite on its three projective and three
injective walls.  All six perfect matchings have the same total directed
distance `11`, and all six strict boundary defects are one.  This strengthens
the lollipop warning: Hall and boundary-length data certify the permissible
wall geometry but do not recover the canonical Nakayama labeling.

## 5. Exact certificate

The permanent command is

```text
uv run python experiments/op-invariance/terminal_nakayama_boundary_relay.py
```

with paired artifacts

```text
data/op-invariance/terminal_nakayama_boundary_relay.json,
results/op-invariance/terminal_nakayama_boundary_relay.md.
```

It reads the independently audited exact terminal-control artifact, records
its SHA-256 digest, and checks:

1. all strict top/socle defects and every directed wall distance;
2. every Hall matching and whether the canonical Nakayama map is among them;
3. the positive raw anchors, every adjacent negative candidate, and uniqueness
   of (0.2);
4. the exact free-wall toggle contractions and residual currents;
5. the two Nakayama and zero lollipop TQ anti-isomorphisms;
6. the loop killer only after the rule is defined.

The exact relay counts are `2,1,0`; the residual mask families are

```text
nak2c3:         [53,58,61,62] -> [53,58,61,62],
lollipop_dual:  [122,123]      -> [107,123],
loop_two_exits: []             -> [].                       (5.1)
```

## 6. Exact remaining gap

This wave proves a local relay mechanism, not cyclic reversal.  Four
independent universal gates remain.

1. A general terminal family need not have a free projective-wall coordinate,
   and no global matching of all nonanchor terms is proved.
2. The reachability Hall theorem supplies at least one wall matching, but even
   strict boundary defects do not select the module Nakayama matching.  A
   fixed-algebra proof must retain `nu` or construct a choice-independent sum.
3. At a branching injective boundary, the exact identity decomposes
   `I/soc I` into several irreducible targets with multiplicity.  Formula
   (0.2) then suggests a linear combination of packet toggles, not one vertex;
   its signs and terminality are unproved.
4. A positive raw anchor can have zero, several, or overlapping valid
   second-step relays in an untested quiver.  The control-level uniqueness
   argument does not exclude those phenomena.

The next unbounded lemma should therefore be a **linear boundary-strip
Morse lemma**: replace a raw injective-wall coordinate by the full
`I/soc I` middle, prove that nonterminal summands contract in same-shore
pairs, and show that the resulting residual map is independent of the Hall
matching.  This uses the new context exposed by the terminal formulation and
is not merely a renaming of OP.

## Status

- `proved/agent`: Lemmas 1.1--1.2 and the explicit Nakayama/lollipop residual
  chain maps, conditional only on the displayed exact terminal families.
- `verified-computationally`: the complete anchor/candidate, Hall-distance,
  strict-boundary, anti-isomorphism, free-toggle, and loop-killer assertions
  at the three stated controls.
- `open`: the linear branching-boundary relay, universal same-shore Morse
  contraction, arbitrary cyclic terminal wall-charge reversal, weak OP, and
  graded OP.

## Proposed ledger changes

1. Extend row 70/O10 by the canonical control-level formula
   `rho=tau circ (tau union nu)`: after free wall-toggle contraction it gives
   two residual interval relays on `nak2c3` and the genuine boundary strip
   `123->122` to `123->107` on lollipop.
2. Record the terminal matching current lemma and residual-interval chain-map
   lemma as `proved/agent`, without promoting their unproved universal
   hypotheses.
3. Record that Hall reachability plus strict boundary defects does not select
   the Nakayama labeling: lollipop has two tied matchings and loop has six;
   the genuine fixed-algebra `nu` is additional data.
4. Record that `loop_two_exits` does not refute the corrected rule: it has no
   relay anchor and contracts completely on both shores.  Keep arbitrary
   cyclic signed transport open at the branching-boundary linear-relay gate.
