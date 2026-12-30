Date: 2026-07-15T17:12:51+09:00
Agent: codex
Type: proof
Campaign: universal-op-algebraically-closed
Strand: terminal-wall-charge
Related strands: factor-ladders, signed-morse-matching, cyclic-Nakayama-controls

# Mandatory bypass frames give terminal toggles exactly after two factor-ladder gates

## Outcome

There is a proof-level sufficient criterion behind the unique Kupisch
terminal toggles.  It is neither the tautology "a toggle works when it
preserves terminality" nor a consequence of the bare mesh shape.

The criterion separates three independent pieces.

1. A **mandatory bypass frame**

   ```text
          x
        /   \
       a     b
        \   /
          z

   equivalently  a -> x -> b  and  a -> z -> b
   ```

   with `x` having no other incident arrows, controls the predecessor zone
   and the sink-SCC condensation.
2. **Old-death invariance** says that adjoining `x` changes no old
   factor-ladder death.
3. **Frame-shadowing** says that if the new vertex `x` dies, then the frame
   predecessor `a` was already dead.

Under these hypotheses, toggling `x` is a fixed-point-free sign-reversing
involution on terminal wall packets.  The proof is an exact zone/SCC
argument plus the two stated positive factor-ladder conditions.  It applies
to arbitrary finite terminating marked translation quivers at this scope;
exact translation incidence is how the displayed bypass arises from an AR
mesh, not a substitute for either ladder condition.

For cyclic Nakayama Kupisch `(2,3,4,3)`, the Q frame

```text
11 -> (7+10) -> 9
```

and the reversed/S frame

```text
11 -> (4+3) -> 0
```

satisfy the criterion.  A targeted exact audit checks the ladder conditions
not merely on the `16/14` terminal bases but on all `100/104` full-zone wall
bases containing the corresponding frame.  This explains the existing
Q:`7` and S:`4` contractions by one intrinsic theorem.  The theorem is
general; this verification of its hypotheses is a named finite-certificate
statement, not a universal Nakayama theorem.

The sharp first obstruction occurs already in the actual self-injective
Nakayama algebra `kC3/J^3`.  Its terminal packet `459` contains the bare mesh

```text
6 -> (2+3) -> 8,
```

but toggling the projective middle leg `2` changes `Dead={8}` to
`Dead=empty`.  Thus exact translation incidence and Nakayama seriality do
not force ladder-neutrality.  The intersection of all terminal packets in
that control is only `{6,7,8}`, so choosing the nonprojective middle leg
instead does not supply a globally mandatory complementary leg.

No universal cyclic terminal-charge theorem, weak OP theorem, or graded OP
theorem is claimed.

## 1. Intrinsic setup and the two ladder gates

Let `Gamma` be a finite loop-free marked translation quiver whose positive
factor ladders terminate.  Write

```text
P = V - dom(tau)
```

for the old projective wall.  For a packet `C` and `w in C`, its positive
factor ladder is

```text
L_0^C(w)=w,
L_1^C(w)=theta_C w,
L_(r+1)^C(w)
  = (theta_C L_r^C(w) - tau_C L_(r-1)^C(w))_+.           (1.1)
```

Here the translate term is retained exactly under the usual factor rule:
the internal middle is nonzero and the translate belongs to `C`.  A
nonprojective `w` is **dead** when no layer of (1.1) meets `P intersect C`.
Let `Dead(C)` be the set of such vertices.

The predecessor zone is

```text
Z(C)=C union {y : y->c for some c in C}.                  (1.2)
```

The independently rechecked sink-SCC formula says that `C` is a terminal
wall packet precisely when

```text
Z(C)=V,
C intersect P != empty,
every sink SCC of Gamma[C] meets Dead(C),
every member of Dead(C) lies in a sink SCC.               (1.3)
```

Its charge is

```text
epsilon(C)=(-1)^(|C|+s(C)),                               (1.4)
```

where `s(C)` is the number of sink SCCs.  I independently rechecked the
input used here: a cone cover must meet every sink SCC, while any dead
vertex in a nonsink SCC produces a free Boolean factor `1-1`; hence (1.3)
and (1.4) follow exactly as in
`2026-07-15-091402-codex-terminal-wall-charge-sink-scc-collapse-and-a3-internal-cancellation.md`.

### Definition 1.1 (bypass frame)

Four distinct vertices `(a,x,z,b)` form a bypass frame when

```text
a -> x -> b,                 a -> z -> b,                 (1.5)
```

and the only arrows incident with `x` are `a->x` and `x->b`.
We call it a **nonwall bypass frame** when `x notin P`.

In the valuation-one exact-AR situation, a standard source of (1.5) is

```text
tau b=a,          theta b=x+z,
theta x=a,        b is the only irreducible successor of x. (1.6)
```

Exact translation incidence at `b` turns the two incoming middle summands
`x,z -> b` into `a -> x,z`.  The theorem below uses the intrinsic graph
conditions (1.5), so extra exact-AR hypotheses are not hidden in its proof.

For a fixed nonwall frame, let its full-zone wall base slice be

```text
F_x={C subset V-{x} : {a,z,b} subset C,
                         Z(C)=V,
                         C intersect P != empty}.          (1.7)
```

The frame is **ladder-neutral on `F_x`** when every `C in F_x` satisfies

```text
Dead(C union {x}) intersect C = Dead(C).                  (OD)
```

This is old-death invariance.  It is stated entirely in the positive
factor-ladder/old-wall language (1.1), before any SCC or terminal test.

The frame is **death-shadowed on `F_x`** when

```text
x in Dead(C union {x})  implies  a in Dead(C)              (FS)
```

for every `C in F_x`.  Thus a possible new dead leg is supported by the
old death of the frame predecessor.  Conditions `(OD)` and `(FS)` are
strictly stronger than checking a list of already known terminal pairs:
they may be tested on the entire structural slice (1.7), including
nonterminal packets.  They also do not mention charge, sink count, or
terminality.

## 2. Bypass graph lemma

### Lemma 2.1

Let `(a,x,z,b)` be a bypass frame and let `C subset V-{x}` contain
`{a,z,b}`.  Then

```text
Z(C union {x})=Z(C).                                      (2.1)
```

Moreover the old-to-old reachability relation is identical in
`Gamma[C]` and `Gamma[C union {x}]`.  Their sink SCCs are in canonical
bijection and have the same cardinality.

### Proof

The vertex `x` already belongs to `Z(C)` because `x->b` and `b in C`.
The only predecessor of `x` is `a`, which already belongs to `C`.  Hence
adjoining `x` adds nothing to the zone, proving (2.1).

Any path between old vertices which uses `x` must contain the consecutive
segment

```text
a -> x -> b.
```

Replacing it by the old path `a->z->b` gives a path entirely in `C`.
Thus adjoining `x` creates no new reachability relation among old vertices;
the reverse inclusion is automatic.

There are now two cases.  If `b` reaches `a` in `Gamma[C]`, then
`a,z,b` lie in one old SCC and adjoining `x` inserts `x` into that SCC.
If `b` does not reach `a`, the new vertex `x` is a singleton SCC; it is not
a sink because `x->b`.  In either case the old condensation and all its sink
vertices are unchanged, except that one old SCC may acquire the internal
vertex `x`.  This proves the final assertion.  QED

## 3. Mandatory-frame terminal-toggle theorem

### Theorem 3.1

Let `(a,x,z,b)` be a nonwall bypass frame.  Assume `(OD)` and `(FS)` on
the slice `F_x`.  Then for every `C in F_x`,

```text
C is terminal  iff  C union {x} is terminal,              (3.1)
```

and, when these conditions hold,

```text
s(C union {x})=s(C),
epsilon(C union {x})=-epsilon(C).                         (3.2)
```

Consequently, if every terminal wall packet contains the fixed frame
`{a,z,b}`, the coordinate toggle

```text
T |-> T triangle {x}                                     (3.3)
```

is a fixed-point-free sign-reversing involution of the complete terminal
wall family.

### Proof

By Lemma 2.1 the two packets have the same zone and canonically corresponding
sink SCCs.  Because `x notin P`, they also have the same nonempty-wall
condition.  It remains only to check the death support in (1.3).

Suppose first that `C` is terminal.  By `(OD)`, every old sink SCC keeps an
old dead vertex and every old dead vertex remains in its corresponding sink.
If `x` is not dead, this finishes the argument.  If `x` is dead, `(FS)` says
that `a` is dead in `C`.  Terminality of `C` puts `a` in a sink SCC `K`.
Since `a->z->b` and `K` is a sink, both `z` and `b` must lie in `K`; hence
`b` reaches `a`.  Lemma 2.1 therefore inserts `x` into this same sink SCC.
The only new dead vertex is consequently supported in a sink, so
`C union {x}` is terminal.

Conversely suppose `C union {x}` is terminal.  By `(OD)`, all its old dead
vertices are exactly `Dead(C)` and lie in the corresponding old sink SCCs.
Consider a sink SCC of `Gamma[C]`.  Its corresponding enlarged sink has a
dead vertex.  If that witness is old, it remains a witness in `C`.  If the
only chosen witness is `x`, then `(FS)` supplies the old dead vertex `a`.
Indeed `x` cannot be its own sink SCC because it has the arrow `x->b`; hence
it lies in the enlarged SCC containing `a,z,b`.  Thus every old sink has an
old dead witness, and every old death is in a sink.  The packet `C` is
terminal.

Lemma 2.1 gives the sink-count equality in (3.2), while adjoining `x`
changes packet size by one.  Formula (1.4) therefore changes sign.  This
proves (3.1)--(3.3).  QED

### Corollary 3.2 (integral edge primitive)

Orient the coordinate edge `[C;x]` from `C` to `C union {x}`.  If the frame
is mandatory on the complete terminal family, then

```text
h_x=-sum_(terminal C, x notin C) epsilon(C)[C;x]           (3.4)
```

satisfies

```text
partial h_x=sum_(terminal T)epsilon(T)[T].                 (3.5)
```

Thus the criterion produces a disjoint integral cubical contraction, not
only vanishing total augmentation.  If `x` is the unique coordinate passing
the criterion, the primitive is canonical at the coordinate interface.

## 4. Exact Kupisch application: theorem-level criterion, finite-certificate hypotheses

The targeted verifier is

```text
experiments/op-invariance/terminal_mesh_frame_ladder_neutrality.py
data/op-invariance/terminal_mesh_frame_ladder_neutrality.json
results/op-invariance/terminal_mesh_frame_ladder_neutrality.md
```

run by

```text
uv run python experiments/op-invariance/terminal_mesh_frame_ladder_neutrality.py
```

It independently recomputes the positive-part ladders from the exact AR
meshes stored in the frozen Kupisch and `kC3/J^3` certificates.  It does not
enumerate any new algebra.

On Q, take

```text
(a,x,z,b)=(11,7,10,9).
```

The exact mesh has `tau(9)=11`, `theta(9)=7+10`, and the only arrows incident
with `7` are `11->7->9`.  Coordinate `7` is nonprojective.  Every one of the
32 terminal packets contains `{11,10,9}`.  On the complete slice (1.7),

```text
100 bases tested,
100 satisfy (OD),
100 satisfy (FS).                                         (4.1)
```

The terminal subfamily consists of 16 pairs from Theorem 3.1.

On the reversed/S shore, take

```text
(a,x,z,b)=(11,4,3,0).
```

Here `tau^op(0)=11`, `theta^op(0)=4+3`, and the only arrows incident with
`4` are `11->4->0`.  Coordinate `4` is not on the reverse projective wall.
Every one of the 28 terminal packets contains `{11,3,0}`, and

```text
104 bases tested,
104 satisfy (OD),
104 satisfy (FS).                                         (4.2)
```

The terminal subfamily consists of 14 pairs.  In the 16 Q pairs and 14 S
pairs, old deaths agree exactly.  The optional coordinate dies in six pairs
on each shore; in all twelve cases `a=11` was already dead, which is the
concrete `(FS)` mechanism.  The completed translation relation
`hat_tau(7)=4` aligns the two frame coordinates but is not needed to prove
either same-shore contraction.

Theorem 3.1 is an unbounded mathematical statement.  Equations (4.1)--(4.2)
are exact finite computations for this one twelve-object algebra.  They do
not prove that Nakayama seriality, exact translation incidence, or arbitrary
AR mesh frames imply `(OD)` or `(FS)`.

## 5. Sharp bare-mesh obstruction in `kC3/J^3`

Use the canonical labels

```text
0,1,2 = P_0,P_1,P_2,
3,4,5 = S_0,S_1,S_2,
6,7,8 = L_0,L_1,L_2.
```

The exact valuation-one AR mesh at `b=8` is

```text
tau(8)=6,
theta(8)=2+3,
6 -> (2+3) -> 8.                                         (5.1)
```

Consider

```text
C=459={0,1,3,6,7,8}.                                     (5.2)
```

Its induced arrows form the directed six-cycle

```text
7 -> 0 -> 6 -> 3 -> 8 -> 1 -> 7.                         (5.3)
```

The three omitted vertices are still in the predecessor zone through

```text
2->8,       4->6,       5->7,
```

so `Z(C)=V`, and `C` meets the projective wall in `0,1`.  The only dying
factor ladder is

```text
8, 3, (6-6)_+ = 0-vector.                                (5.4)
```

The ladders at `3,6,7` reach the projectives `0,0,1`, respectively.  Hence

```text
Dead(C)={8}.                                              (5.5)
```

The induced graph has one sink SCC, namely all of `C`, so (1.3) makes `C`
terminal with charge `-1`.

Now toggle the other middle leg `x=2`:

```text
C^+=463=C union {2}.
```

The first factor-ladder layer at `8` becomes

```text
theta_(C^+)8=2+3,                                        (5.6)
```

which already contains the projective `2`.  Every other old ladder was
already alive, so

```text
Dead(C^+)=empty.                                         (5.7)
```

Thus `C^+` is not terminal and `(OD)` fails:

```text
Dead(C^+) intersect C = empty != {8}=Dead(C).             (5.8)
```

This is an actual representation-finite self-injective Nakayama control,
not a malformed synthetic translation quiver.  It proves that the bare
two-summand mesh, exact translation incidence, and seriality do not force
ladder-neutrality.  The theorem also deliberately requires its optional
coordinate to be nonprojective; (5.6) shows why that boundary is natural.
Even if one relaxed the nonwall clause because `C` has other projectives,
the independent ladder gate still fails.

Choosing the nonprojective leg instead does not create a global theorem on
this control.  The exact intersection of all its terminal packets is only

```text
{6,7,8}.                                                  (5.9)
```

For each of the three meshes, neither complementary middle summand belongs
to (5.9).  Thus Nakayama seriality supplies local diamonds but not a globally
mandatory bypass frame.

The first remaining structural strengthening would be to prove `(OD)` and
`(FS)` from a genuinely stronger categorical condition—for example a
nonprojective boundary leg together with a factor-Hom ideal comparison—or to
find an actual AR-cyclic counterexample even under those strengthened local
hypotheses.  The present theorem makes that question precise without
assuming the desired terminal toggle.

## 6. Status and adversarial audit

- **Proved/agent:** Lemma 2.1, Theorem 3.1, and Corollary 3.2 at the stated
  finite terminating marked-translation-quiver scope.
- **Verified computationally:** the Kupisch Q/S hypotheses on exactly the
  `100/104` full-zone wall frame bases and the resulting `16/14` terminal
  pairs, using the named exact certificate.
- **Refuted:** a bare two-summand exact Nakayama mesh forces
  ladder-neutrality; mask `459 -> 463` in `kC3/J^3` is the minimal named
  obstruction inside the current cyclic control set.
- The terminal sink-SCC characterization used in the proof was independently
  rechecked as described in Section 1.  The Kupisch AR labels, reverse wall,
  and factor-ladder recurrence were independently reconstructed from the
  stored exact mesh rather than inferred from the prior global-toggle note.
- The theorem does not assert that every terminal family has a mandatory
  frame, that seriality forces `(OD)/(FS)`, or that a scalar same-shore
  contraction upgrades to weak or graded OP.
- The field-independent theorem is combinatorial.  The two named split
  Nakayama meshes and their integer factor ladders are field-independent;
  the frozen source reconstruction was run over `GF(2)`.

## Proposed ledger changes

1. Add to row 70 the mandatory bypass-frame terminal-toggle theorem: a
   nonwall degree-two bypass leg, old-death invariance `(OD)`, and
   frame-shadowing `(FS)` give a sign-reversing terminal involution and an
   integral edge primitive.
2. Record the exact scope distinction for Kupisch `(2,3,4,3)`: the theorem is
   general, while its hypotheses are verified on the named Q/S frame slices
   of `100/104` bases, yielding the existing `16/14` terminal edge pairs.
3. Record the sharp `kC3/J^3` boundary: terminal `459` contains the bare mesh
   `6->(2+3)->8`, but toggling projective `2` gives `Dead empty`; seriality and
   exact incidence therefore force neither `(OD)` nor a global mandatory
   complementary leg.
4. Refine O10's mechanism question to proving `(OD)/(FS)` from a stronger
   factor-Hom/AR boundary hypothesis, or finding the first actual AR-cyclic
   sector with no mandatory bypass/global coordinate after anchors.  Do not
   treat a two-summand mesh by itself as ladder-neutral.
5. Add an adversarial warning: a mandatory-looking mesh diamond controls
   zone and SCCs but not factor-ladder death; projective middle legs can
   revive a terminal death in the first ladder layer.
