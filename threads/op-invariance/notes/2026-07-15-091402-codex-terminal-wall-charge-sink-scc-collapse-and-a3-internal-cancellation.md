Date: 2026-07-15T09:14:02+09:00
Agent: codex
Type: proof
Campaign: universal-op-algebraically-closed
Strand: terminal-wall-charge
Related strands: lethal-configurations, exact-euler-characteristics, antimatroid-tutte, translation-quiver-realizability

# The terminal wall charge has a sink-SCC formula, and inward A3 forces internal rather than cross-shore cancellation

## 0. Outcome

The `q=-1` terminal-charge formulation from
`2026-07-15-082848-codex-ownership-incidence-involution-and-terminal-minus-one-charge.md`
admits a complete first simplification.

For a killed packet `C`, let `Dead(C)` be its Theorem-L dead vertices and
let `s(C)` be the number of sink strongly connected components of the
induced digraph `Gamma[C]`.  Then the cone-cover coefficient is always
`0`, `+1`, or `-1`.  More precisely,

```text
mu(C) != 0
iff
  every sink SCC of Gamma[C] contains a dead vertex,
  and no dead vertex lies in a nonsink SCC;                 (0.1)

mu(C)=(-1)^s(C) in that event.                              (0.2)
```

Thus the remaining wall charge has the explicit signed-set form

```text
chi_wall(Gamma)
 = sum_C (-1)^(|C|+s(C)),                                  (0.3)
```

where `C` ranges over the wall-containing packets with full predecessor
zone and satisfying (0.1).  The inner alternating sum over dead-cone covers
has disappeared completely.

This is genuine leverage, but not yet a proof of charge invariance.  The
mandatory inward-A3 control shows why the next operation cannot be a
termwise reversal pairing: on one orientation there are no terminal wall
terms, while on the reversed orientation there are eight.  The eight terms
cancel internally in four pairs under one projective toggle.  A universal
proof must therefore perform a same-shore sign-reversing Morse cancellation
before comparing critical packets across reversal, or use larger signed
packets from the outset.

There is also a grading correction to the parent note.  Theorem M is naturally
written for the **deleted-size** polynomial.  For the repository's kept-size
ladder profile the exact formula has a global factor `(-1)^n` at `q=-1`.
This does not change the equivalence of the two wall charges under reversal,
but it changes the absolute displayed identity.

Finally, `R_Q(A;-1)` is the evaluation `f(G_Q;-1,0)` of the Gordon--McMahon
greedoid Tutte polynomial of the complement antimatroid.  Their standard
activity expansion specializes to the same raw alternating feasible-set sum;
it supplies a useful standard coordinate and deletion--contraction context,
but no automatic cancellation or Q/S duality.

No universal terminal-charge balance, native minus-one identity, weak OP, or
graded OP is proved here.

## 1. Precise hypotheses and a rigorous cone-locality repair

Let `Gamma` be a finite marked translation quiver with partial injective
translation `tau`, projective wall

```text
P=V-domain(tau),
```

and exact translation incidence

```text
mult(y -> x)=mult(tau x -> y)                               (1.1)
```

whenever `tau x` is defined.  On a packet `D`, use the factor-mesh convention
of Theorem L: `theta_D x` is the internal incoming middle, and `tau_D x`
is retained exactly when `tau x` lies in `D` and `theta_D x` is nonzero.
For actual AR quivers of representation-finite algebras, all factor ladders
terminate because the additive ideal factor is an artinian tau-category.

The old proof of cone locality in
`2026-07-12-1757-claude-kill-structure-and-j2-theorem.md` contained a stated
caveat about a possible translate outside the ancestor cone.  Exact
translation incidence removes that caveat.

### Lemma 1.1 (factor ladders are ancestor-cone local)

For `t in D`, put

```text
C=cone_D(t)={x in D : x has a directed path to t inside D}.
```

Then the factor ladder of `t` computed in `D` agrees term by term with the
factor ladder computed in `C`.  In particular,

```text
t is dead in D iff t is dead in C.                          (1.2)
```

### Proof

If `x in C` and `y -> x` with `y in D`, then

```text
y -> x -> ... -> t,
```

so `y in C`.  Hence the internal incoming middle of every member of `C` is
the same in `C` and `D`.

The only possible issue is a translate subtraction.  Suppose `tau_D x` is
defined for `x in C`.  Then `theta_D x` is nonzero, so choose an internal
arrow `y -> x`.  By (1.1) there is an arrow

```text
tau x -> y.
```

Consequently

```text
tau x -> y -> x -> ... -> t,
```

and therefore `tau x in C`.  Thus the factor translate is also retained in
`C`, with the same multiplicity.  The positive-part ladder recursion now
agrees by induction.  Its support lies in `C`, so it reaches a projective of
`D` exactly when it reaches a projective of `C`.  This proves (1.2).  QED

This proof uses the full translation-incidence axiom.  It cannot be imported
to the malformed 122-record ladder corpus corrected in
`2026-07-15-085054-codex-mandatory-rank-purity-audit-and-corpus-correction.md`.

Together with the elementary observation that adjoining a set disjoint from
the predecessor zone creates no new path into an old cone, Lemma 1.1 supplies
the exact locality hypothesis used in Theorem M.

## 2. The deleted/kept grading correction

Let

```text
F_Gamma(x)=sum_(D ladder-covered) x^|D|                     (2.1)
```

be the deleted-size polynomial.  Theorem M is the identity

```text
F_Gamma(x)
 =(1+x)^n
  +sum_C mu(C)x^|C|(1+x)^(n-|zone(C)|),                    (2.2)
```

where

```text
zone(C)=C union N^-(C)
```

and `N^-(C)` consists of the one-step predecessors of `C`.

The repository ladder profile is graded by the kept size:

```text
LP_Gamma(q)
 =sum_(D ladder-covered)q^(n-|D|)
 =q^n F_Gamma(q^(-1)).                                     (2.3)
```

For `n>0`, evaluating (2.2)--(2.3) at `q=-1` gives

```text
LP_Gamma(-1)
 =(-1)^n sum_({C:zone(C)=V})mu(C)(-1)^|C|.                 (2.4)
```

Thus Section 7 of the parent note should use `F_Gamma`, not the kept-size
`LP_Gamma`, in its displayed polynomial expansion; its absolute equation at
`-1` needs the factor `(-1)^n`.  Since reversal preserves `n`, the final
equivalence is unchanged.  The proved wall-free pairing gives equal
wall-free full-zone charges, so

```text
LP_Gamma(-1)=LP_(Gamma^op)(-1)
iff chi_wall(Gamma)=chi_wall(Gamma^op),                     (2.5)
```

with

```text
chi_wall(Gamma)
 =sum_({C:zone(C)=V, C intersect P nonempty})
    mu(C)(-1)^|C|.                                         (2.6)
```

The zero-vertex convention is separate and irrelevant for nonzero module
categories.

## 3. Complete sink-SCC evaluation of `mu`

The next theorem is purely finite-digraph combinatorics once `Dead(C)` has
been computed.

### Theorem 3.1 (sink-SCC formula)

Let `C` be nonempty.  Let `K_1,...,K_s` be the sink SCCs of the condensation
DAG of `Gamma[C]`.  Then (0.1)--(0.2) hold.

### Proof

For `t in Dead(C)`, its cone is the union of the SCCs which can reach the SCC
of `t`.  A set `T subset Dead(C)` has

```text
union_(t in T) cone_C(t)=C                                  (3.1)
```

if and only if `T` meets every sink SCC.  Necessity holds because a sink SCC
cannot reach a different component.  Conversely, every component of a finite
condensation DAG reaches a sink component, and strong connectivity lets it
reach any chosen dead vertex in that sink.

The defining alternating sum therefore factors.  In each sink component the
chosen subset of its dead vertices must be nonempty and contributes

```text
sum_(empty != U subset Dead(C) intersect K_i)(-1)^|U|=-1,   (3.2)
```

provided the intersection is nonempty.  Every dead vertex in a nonsink
component is unconstrained and contributes a factor

```text
1-1=0.                                                      (3.3)
```

Hence the sum is nonzero exactly under (0.1), and then it is the product of
the `s` factors in (3.2), namely `(-1)^s`.  QED

This proves, at the full terminating translation-quiver scope, the earlier
observation that every lethal coefficient belongs to `{+1,-1}`.  The
wall-free theorem is the special case where every vertex is dead: then (0.1)
forces every SCC to be a sink, equivalently no arrows occur in the
condensation.

Combining Theorem 3.1 with (2.6) proves the advertised terminal formula (0.3).
The remaining data of a term are now exactly:

1. full one-step predecessor zone;
2. contact with the projective wall;
3. the location of factor-ladder death relative to the sink SCCs;
4. the parity `|C|+s(C)`.

No cone-cover subset `T` remains to be transported.

## 4. Inward A3: eight terms cancel on one shore and none exist on the other

The permanent targeted verifier is

```text
experiments/op-invariance/terminal_wall_charge_scc_probe.py
data/op-invariance/terminal_wall_charge_scc_probe.json
results/op-invariance/terminal_wall_charge_scc_probe.md
```

run by

```text
uv run python experiments/op-invariance/terminal_wall_charge_scc_probe.py
```

It checks every packet only on the hand A2 mesh and the stored exact inward-A3
AR mesh, on both orientations.  On all four displayed sides, the defining
cone-cover sum agrees with Theorem 3.1 on every packet, and (2.4) agrees with
the directly enumerated kept-size profile.

For inward A3, the Q orientation has no wall-containing full-zone lethal
configuration.  On the reversed/S orientation, use

```text
arrows:
3->4, 5->4, 4->0, 4->2, 0->1, 2->1,

tau(2)=3, tau(1)=4, tau(0)=5,
P={3,4,5}.                                                   (4.1)
```

There are exactly eight terminal wall terms.  Every one has

```text
Dead(C)={1},       sinkSCC(C)={{1}},       mu(C)=-1.         (4.2)
```

They form the four sign-reversing pairs

```text
{0,1,4}       <-> {0,1,3,4},
{1,2,4}       <-> {1,2,3,4},
{0,1,4,5}     <-> {0,1,3,4,5},
{1,2,4,5}     <-> {1,2,3,4,5}.                              (4.3)
```

The involution toggles the single projective vertex `3`.  It preserves
full-zone lethality and `mu=-1`, while reversing `(-1)^|C|`.  Hence the S
wall charge is zero.  The Q wall charge is also zero, but because its term
set is empty.

This is a decisive mechanism test.  Even on a hereditary algebra there can
be no bijection between terminal wall configurations on the two shores: their
cardinalities are `0` and `8`.  Equal charge arises only after same-shore
signed cancellation.  A viable global construction should therefore be a
discrete Morse matching/packet cancellation on each terminal complex,
followed by reversal only on the unmatched critical packets.  A direct
wall-to-wall `tau` transport of every terminal lethal configuration is
refuted.

## 5. Standard antimatroid coordinate and its exact limitation

Let `L_Q(A)` be the quotient-closed convex geometry on `E=ind A`, and let

```text
F_Q={E-C : C in L_Q(A)}
```

be its complement antimatroid.  Gordon and McMahon define the greedoid
polynomial

```text
f(G;t,z)=sum_(S subset E)t^(r(G)-r(S))z^(|S|-r(S));          (5.1)
```

see Gary Gordon and Elizabeth McMahon, *Interval Partitions and Activities
for the Greedoid Tutte Polynomial*, Adv. Appl. Math. 18 (1997), 33--49,
local extraction
`references/derived/text/gordon-mcmahon-interval-partitions.txt:194--215`.

For an antimatroid, `|S|=r(S)` exactly when `S` is feasible.  Since
`r(G)=|E|`, (5.1) gives the exact identification

```text
f(F_Q;-1,0)
 =sum_(F in F_Q)(-1)^(|E|-|F|)
 =sum_(C in L_Q(A))(-1)^|C|
 =R_Q(A;-1).                                                (5.2)
```

Their Theorem 3.1 gives the computation-tree activity expansion

```text
f(G;t,z)
 =sum_(F feasible)t^(r(G)-|F|)(z+1)^|ext_T(F)|,             (5.3)
```

at local extraction lines `1202--1284`; for antimatroids the activity set is
independent of the computation tree, as noted at lines `1317--1328`.

At `(t,z)=(-1,0)`, however, every activity factor in (5.3) is `1`.  Thus
(5.3) specializes to the same alternating sum (5.2); it does not select free
convex sets, produce a sign-reversing matching, or compare the Q and S
antimatroids.  This explains precisely what the standard antimatroid theory
does and does not contribute here.  It gives a recognized Tutte evaluation
and deletion--contraction machinery, but the needed reversal-compatible Morse
matching remains new representation-theoretic/combinatorial input.

This conclusion is compatible with the mandatory-cell activity failures in
the current campaign: those overlapping cells are not the Gordon--McMahon
computation-tree intervals, and neither family supplies the missing Q/S
duality automatically.

## 6. Status and next exact gap

- Lemma 1.1, the grading correction (2.3)--(2.4), Theorem 3.1, and the
  sink-SCC terminal formula (0.3) are `proved/agent`.
- The inward-A3 `0`-versus-`8` terminal-term obstruction and its four internal
  toggle pairs are certified by the paired permanent artifact; the displayed
  split hereditary mesh makes the mechanism field-independent.
- The antimatroid identification (5.2) is an immediate specialization of the
  source-checked Gordon--McMahon definition; their activity expansion is
  source-checked in the exact convention above.
- The malformed 122-record corpus is not used as translation-quiver evidence.
- Universal same-shore Morse cancellation, classification of its critical
  terminal packets, reversal invariance of the critical charge, native
  relative minus-one equality, weak OP, and graded OP remain open.

The next exact lemma should be formulated as follows: construct a canonical
same-shore matching on the set in (0.3), using a first toggleable vertex along
a full `tau`-characteristic or a local implication-cover pivot, and prove that
its unmatched packets admit a reversal pairing.  Any proposal must reproduce
the vertex-`3` cancellation (4.3) before it is tested on D4 or cyclic controls.

## Proposed ledger changes

- Correct the terminal-charge grading: Theorem M's displayed expansion is for
  deleted-size `F_Gamma`; the kept-size profile satisfies
  `LP_Gamma(-1)=(-1)^n` times the full-zone charge.  The wall-charge equality
  under reversal remains equivalent to scalar `q=-1` OP.
- Add the rigorous ancestor-cone locality proof using exact translation
  incidence; this closes the translate-outside-the-cone caveat in the old
  proof and excludes use of the malformed 122-record corpus.
- Add `proved/agent`: for every packet, `mu(C)` is nonzero exactly when all
  dead vertices lie in sink SCCs and every sink SCC contains one; then
  `mu(C)=(-1)^s`.  Consequently every lethal coefficient is `+1` or `-1`,
  and the terminal wall charge is the explicit sum (0.3).
- Record the inward-A3 mechanism obstruction: terminal wall term counts are
  Q/S `0/8`, while the eight S terms cancel in four pairs by toggling vertex
  `3`.  Direct termwise reversal pairing is impossible; same-shore signed
  cancellation must precede any critical-packet comparison.
- Record the source-checked coordinate
  `R_Q(A;-1)=f(F_Q;-1,0)` for the complement antimatroid.  Gordon--McMahon's
  standard activity expansion specializes to the raw alternating sum and
  supplies no automatic Q/S duality.
