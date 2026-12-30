Date: 2026-07-15T15:02:24+09:00
Agent: codex
Type: counterexample
Campaign: universal-op-algebraically-closed
Strand: terminal-wall-charge
Related strands: cubical-branching, fixed-face-ownership, signed-Morse-cancellation

# Hereditary alternating A5 has genuine multi-fixed terminal cells with zero branch owners

## Outcome

An actual representation-finite module category does have maximal alternating
terminal cells with two projective wall coordinates fixed in the base.  The
first mechanism-guided witness is the reverse shore of the split hereditary
algebra

```text
A=k(1->2<-3->4<-5).
```

Its exact fifteen-object AR mesh has 80 terminal terms and six maximal
alternating cells.  Every one fixes projectives `6,8` and varies the three
graph-source projectives `5,7,9`.  The projective boundary is

```text
5 -> 6 <- 7 -> 8 <- 9.                                  (0.1)
```

The fixed coordinates are genuine.  Removing `6` from any cell base loses
`5` from the full terminal zone, while removing `8` loses `9`.  Thus they are
two independent private-zone locks, not wall coordinates which become fixed
only on upper faces.  This refutes a universal exclusion of multi-fixed
maximal cells.

The witness nevertheless has a complete allocation solution.  The fixed
reverse-wall coordinates are

```text
6=nu(P_3),       8=nu(P_1),
rad_A(P_3)=0,    rad_A(P_1)=0.                            (0.2)
```

After inverse total translation, the actual owner projectives are therefore
the simple projectives `P_3,P_1`, and both branch operators are identically
zero.  Any allocation between the two owners gives the same result, with no
Cech correction.  Independently, coordinate `5` is a global source-toggle
direction and contracts the terminal current before any branching.  The
reverse-wall arrows in (0.1) are boundary incidence in `A^op`; they must not
be misread as the branch rows of the original owner projectives.

There are no reserved anchors.  The cubical union of the six cells has

```text
(beta_0,beta_1)=(3,0),
component augmentations=(0,0,0).
```

Hence the exact relative `H_0/H_1` gates pass.  This is not an OP or weak-OP
counterexample.  What it buys beyond an existence test is an exact
classification of why this first multi-fixed sector is harmless: both true
owner rows vanish and an independent source primitive exists.  Section 4
also proves a separate general radical-direction absorption lemma, but the A5
witness does not use a nonempty instance of that lemma.  The genuinely
unresolved terminal sector is now narrower: every available fixed owner must
have a nonzero branch surviving the directions, and anchors or terminal
restrictions must obstruct the source primitive.

## 1. Structural necessary conditions for a multi-fixed cell

Let `Gamma` be a finite exact translation-incidence quiver, let `B` be a
killed packet, and use the terminal definitions from
`2026-07-15-091402-codex-terminal-wall-charge-sink-scc-collapse-and-a3-internal-cancellation.md`.
Write

```text
Z(B)=B union {x: x->b for some b in B}
```

for its one-step zone, `Dead(B)` for its positive-part factor-ladder deaths,
and `s(B)` for the number of sink SCCs in `Gamma[B]`.  The sink-SCC theorem
says that `B` has nonzero terminal coefficient precisely when

1. `Z(B)=V`;
2. every sink SCC meets `Dead(B)`; and
3. every dead vertex lies in a sink SCC.

Its signed charge is

```text
a(B)=(-1)^(|B|+s(B)).                                    (1.1)
```

Consider a maximal alternating cell

```text
e=[S;D],       B_T=S union T,       T subset D.          (1.2)
```

### Lemma 1.1 (terminal-cell criterion)

The cell (1.2) is alternating with base sign `a(S)` if and only if every
`B_T` satisfies the three terminal conditions and

```text
s(B_T)=s(S) mod 2                                        (1.3)
```

for every `T subset D`.

### Proof

By (1.1), terminality and (1.3) give

```text
a(B_T)=(-1)^(|S|+|T|+s(S))=a(S)(-1)^|T|.
```

Conversely, equality with the alternating cell sign forces every coefficient
to be nonzero and forces (1.3).  QED.

Now let `P` be a projective wall coordinate fixed in `S`.  The cell could be
extended downward in `P` exactly if every lower packet

```text
B_T^-= (S-{P}) union T                                  (1.4)
```

were terminal and had sink parity equal to the corresponding upper packet
`B_T^+=S union T`.  Maximality therefore gives the following exact
obstruction trichotomy.

### Lemma 1.2 (fixed-wall deletion witness)

For every fixed projective `P in S`, some `T subset D` has at least one of:

1. `Z(B_T^- ) != V`;
2. the sink/dead terminal condition fails for `B_T^-`; or
3. `B_T^-` is terminal but `s(B_T^-)-s(B_T^+)` is odd.

In the first case the lost private zone is exactly

```text
Priv_P(B_T^+)
 =({P} union Pred(P))-Z(B_T^-).                          (1.5)
```

### Proof

If none of the three failures occurred for any `T`, then (1.1) would give
`a(B_T^-)=-a(B_T^+)` for all `T`.  The interval
`[S-{P};D union {P}]` would be a strictly larger alternating cell,
contradicting maximality.  Formula (1.5) follows from

```text
Z(B_T^+)=Z(B_T^-) union {P} union Pred(P).
```

QED.

This criterion separates genuine fixed ownership from the varying-face case
in `2026-07-15-142236-codex-terminal-fixed-face-allocation-and-anchor-topology.md`.
It also gives a mechanism-guided search: look for several nonsource
projectives carrying simultaneous private-zone locks or sink-parity locks.

## 2. Why the alternating A5 boundary is the first natural private-zone sector

In the acyclic nonempty-mesh tier, the source-projective toggle theorem says
that every graph source `p` is projective, points only to projectives, and
globally toggles the terminal family while preserving its sink/dead data.
One immediate consequence was not previously stated explicitly.

### Proposition 2.1 (all graph sources are directions in a wall cell)

In that tier, every graph source belongs to the direction set of every
maximal alternating terminal cell whose base meets the projective wall.  In
particular this holds for every multi-fixed cell.

### Proof

Because the base already meets the wall, every vertex of `[S;D]` is a
terminal wall packet, so the source-projective toggle theorem applies to its
entire vertex set.  If a graph source `p` were fixed to zero or one, that
global sign-reversing toggle would extend the cell in the `p` coordinate.
This contradicts maximality.  QED.

Thus a fixed projective must be a nonsource projective.  If its deletion
witness is a private graph source, that source is necessarily a direction and
has an arrow to the fixed projective.  Two independent private-source locks
in one connected projective boundary naturally require

```text
p_0 -> P_1 <- p_1 -> P_2 <- p_2,                        (2.1)
```

with the `p_i` free and `P_1,P_2` fixed.  This is precisely the reversed
projective wall (0.1) of alternating hereditary `A5`.  It is a new sector
beyond the seven controls, selected by Lemma 1.2 and Proposition 2.1 rather
than by an undirected census extension.

## 3. Exact hereditary A5 certificate

The permanent verifier is

```text
experiments/op-invariance/terminal_multifixed_a5_allocation.py
data/op-invariance/terminal_multifixed_a5_allocation.json
results/op-invariance/terminal_multifixed_a5_allocation.md
```

run by

```text
uv run python experiments/op-invariance/terminal_multifixed_a5_allocation.py
```

It reads the existing exact QPA mesh certificate for `A5_zigzag`, checks
translation incidence on both orientations, recomputes the factor ladder and
sink-SCC condition on all `2^15` packets of the reverse shore, and then
extracts maximal alternating intervals.

The exact output is:

```text
projective wall:       {5,6,7,8,9}
graph sources:         {5,7,9}
terminal terms:        80
maximal cells:         6
fixed walls/cell:      {6,8}
varying walls/cell:    {5,7,9}.
```

The completed total translation on the original shore is

```text
nu(P_0)=9, nu(P_1)=8, nu(P_2)=7, nu(P_3)=6, nu(P_4)=5.
```

Thus fixed reverse-wall coordinates `6,8` map under inverse total translation
to owner projectives `P_3,P_1`.  The verifier checks the mapped base and
direction mask of every cell before applying the original projective boundary
rows.

The six `(base,top,direction mask,base sign)` rows are

```text
(14683,32763,18080,-1)
(15694,16367,  673,-1)
(15694,32750,17056,-1)
(27978,28650,  672,+1)
(31054,31742,  688,-1)
(31054,32750, 1696,-1).                                 (3.1)
```

At every base, deletion of `6` has private zone `{5}` and deletion of `8`
has private zone `{9}`.  Hence Lemma 1.2 is witnessed by its first, purely
boundary-theoretic clause on both fixed coordinates.

The source computation is over `GF(2)`, but the witness is the split path
algebra of a Dynkin `A5` quiver.  Its indecomposables, valuation-one AR mesh,
and the calculation above are the usual field-independent interval-module
data.  In particular the same multi-fixed cell exists over an algebraically
closed field.

## 4. Radical-direction absorption

For a cell `e=[S;D]` with base sign `epsilon`, write its alternating zero-chain
as

```text
z_e=epsilon sum_(T subset D)(-1)^|T|[S union T].         (4.1)
```

On the upper projective face, the local branch operator is

```text
K_P=sum_y m(y,P)u_y d_P,                                (4.2)
```

where `y` runs over the indecomposable radical summands of `P` with their AR
multiplicities.

### Theorem 4.1 (radical-direction absorption)

If `P in S` and every radical branch `y` of `P` belongs to `D`, then

```text
K_P(z_e)=0.                                              (4.3)
```

The normalized image of the top-dimensional cell is also zero.

### Proof

Fix a branch `y in D`.  Pair every subset `T subset D` not containing `y`
with `T union {y}`.  After applying `d_P` and then `u_y`, the two vertices have
the same image, while their coefficients in (4.1) are opposite.  Thus the
entire `m(y,P)u_y d_P` summand vanishes.  Summing over branches proves (4.3),
with no restriction on multiplicities.

On the normalized top cell, each `u_y` has `y` as a direction and is therefore
a normalized degeneracy.  QED.

Theorem 4.1 is an independently useful general lemma, but its nonempty
radical-direction mechanism is not what resolves the A5 witness.  For (3.1),
inverse total translation sends fixed wall `6` to `P_3` and fixed wall `8` to
`P_1`.  Equation (0.2) gives directly from (4.2)

```text
K_(P_3)(z_e)=K_(P_1)(z_e)=0.                            (4.4)
```

for all six cells because both sums in (4.2) are empty.  Hence selecting wall
owner `6=nu(P_3)`, wall owner `8=nu(P_1)`, both with any Cech coefficient, or
neither after source contraction produces the same zero branch current.  This
is a strict equality, stronger than the ambient equal-augmentation homotopy
of the overlapping-order theorem.  The arrows `5->6<-7->8<-9` in the reverse
projective wall establish private-zone locking only; they are not substituted
for the original branch rows in (4.2).

The theorem is useful beyond this witness.  It gives an immediately checkable
support condition under which a target-strength terminal reformulation
removes rather than renames the allocation problem.  Future O10 searches can
discard a candidate owner whenever

```text
supp(rad P) subset D,                                   (4.5)
```

including empty support.  A genuine allocation conflict requires every
available fixed owner to fail (4.5).

## 5. Source primitive and exact relative topology

Every cell direction set in (3.1) contains coordinate `5`.  The source-toggle
primitive is the signed edge-chain

```text
h_5(e)=-epsilon sum_(T subset D-{5})
                  (-1)^|T|[S union T;5],                (5.1)
```

and direct cubical boundary gives

```text
partial h_5(e)=z_e.                                     (5.2)
```

Thus the terminal current contracts before a primary fixed owner has to be
chosen.  There are no reserved Nakayama anchors in this acyclic source-toggle
sector.

The union of all faces of the six maximal cells has exact chain data

```text
(C_0,C_1,C_2,C_3,C_4,C_5)=(80,184,164,70,14,1),
(rank d_1,...,rank d_5)=(77,107,57,13,1).
```

Consequently

```text
(beta_0,beta_1)=(3,0).
```

The three components have 32, 40, and 8 vertices, and their current
augmentations are all zero.  This proves the relative `H_0` condition
componentwise.  The vanishing of `H_1` proves path-choice coherence inside
the complete allowed terminal cubical support.  Formula (5.1) already gives a
canonical primitive, so no hidden anchor choice is being suppressed.

## 6. Exact status and next discriminator

Proved at general finite cubical scope:

1. Lemma 1.1, the terminal-cell sink-parity criterion;
2. Lemma 1.2, the fixed-wall deletion-obstruction trichotomy and private-zone
   formula;
3. Proposition 2.1, every graph source is a direction in every maximal wall
   cell under the existing acyclic source-toggle hypotheses; and
4. Theorem 4.1, radical-direction absorption for arbitrary multiplicities.

Certified in an actual module category:

1. hereditary alternating `A5` has six genuine two-fixed-wall cells;
2. both private-zone locks are exact;
3. inverse total translation identifies the owners as the simple original
   projectives `P_3,P_1`, so both owner branch currents vanish strictly; and
4. the full allowed support passes relative `H_0/H_1`.

Refuted: the possible universal statement that actual maximal terminal cells
have at most one fixed projective wall.

Still open: a multi-fixed cell for which every fixed owner fails (4.5),
especially in the cyclic or anchor-bearing sector; terminal augmented
realization there; the critical Nakayama relay; cyclic terminal wall-charge
reversal; weak OP; and OP.

## Proposed ledger changes

1. Extend row 70 with the actual hereditary alternating-`A5` multi-fixed
   witness and mark universal one-fixed-wall cubulation as refuted.
2. Add radical-direction absorption as `proved/agent`: a fixed owner whose
   entire radical support is free in the cell has zero alternating branch
   current, with arbitrary AR multiplicities.
3. Record the handed exact A5 allocation/topology solution: walls
   `6=nu(P_3),8=nu(P_1)` map to simple original owner projectives, both fixed
   branch images are zero, and there is a global source-coordinate primitive,
   no anchors, union `(beta_0,beta_1)=(3,0)`, and component charges
   `(0,0,0)`.
4. Narrow O10's first unresolved discriminator to an actual multi-fixed cell
   for which every fixed owner has a non-direction radical branch, together
   with an anchor/terminal restriction which blocks the source primitive.
   Keep cyclic reversal, weak OP, and OP open.
