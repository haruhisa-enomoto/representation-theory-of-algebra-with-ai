Date: 2026-07-13 14:18 JST
Agent: codex
Type: proof

# Nested terminal fans: an arbitrary-many-walk factorial theorem, and why opposite-end overlap creates the crossing core

## 0. Outcome

There are two essentially different ways in which the two terminal overlaps
inside a middle maximal line can meet.

1. If they come from opposite ends, their meeting does **not** produce a
   three-maximal-line algebra.  The two locally allowed turns concatenate
   through the common segment and create a fourth maximal string.  When the
   common segment is one vertex, this is exactly the five-vertex four-arm
   crossing algebra.  Consequently the three-line fiber product, and hence
   the naive iterated scalar peel, already fails at the indecomposable cover.
2. If the overlaps are nested at the same terminal end, the recombined turn
   contains the inner dead relation and is killed.  In this geometry a
   continuation-valued parabolic gate does compose.  It proves a factorial
   formula for an arbitrary number of nested branches, not only three.

The resulting class theorem is as follows.  Write

```text
P(n)=[n+1]!_q
```

for the type-A Poincare polynomial of a hereditary line on `n` vertices.

> **Nested terminal-fan theorem.**  Let `A` be the nested terminal-fan string
> algebra of Section 1, over an algebraically closed field.  If its maximal
> hereditary lines are
>
> ```text
> W_0,W_1,...,W_s
> ```
>
> and its strictly nested terminal overlap lines are
>
> ```text
> H_s subset ... subset H_2 subset H_1,
> ```
>
> then
>
> ```text
> R_Q(A;q)=R_S(A;q)
>   = product_(j=0)^s P(|W_j|) / product_(i=1)^s P(|H_i|).       (0.1)
> ```

The number of branches, all line lengths, the distances between consecutive
branch vertices, the orientations away from the mandatory dead-turn cuts,
and the internal orientations of the exterior arms are arbitrary.  Thus
`(0.1)` is an unbounded multi-walk sector of the uncrossed nerve formula.  It
strictly extends the vertex-disjoint terminal walk-chain theorem: here every
later overlap is contained in every earlier one.

The proof uses the already repaired source-deletion support mechanism, but a
new continuation criterion is needed.  An exterior string attached at a
later nested branch has overlap quotient `[p,j]`, not a boundary prefix.  The
dead-turn cut makes `[p,j]` an SDL-visible interval, which is exactly enough
to preserve the complete continuation subset.

## 1. The class and its maximal strings

Let `H_1` be an arbitrarily oriented path on

```text
z_1,z_2,...,z_e.
```

Choose

```text
1=p_1<p_2<...<p_s<=e,
H_i=z_(p_i)-z_(p_i+1)-...-z_e.                                (1.1)
```

At `z_1`, attach two disjoint paths whose boundary arrows are

```text
a_0:y_0 -> z_1,                    a_1:z_1 -> y_1,
```

and impose `a_0 a_1=0`.  Their internal orientations are arbitrary.
The corresponding two maximal lines are

```text
W_0=(the y_0 arm)+H_1,             W_1=(the y_1 arm)+H_1.       (1.2)
```

For every `2<=i<=s`, require the cut edge at the left end of `H_i`
to point out toward the old trunk,

```text
c_i:z_(p_i) -> z_(p_i-1),                                      (1.3)
```

attach a new path with boundary arrow

```text
a_i:y_i -> z_(p_i),                                            (1.4)
```

and impose the one dead turn

```text
a_i c_i=0.                                                     (1.5)
```

There are no other relations.  Put

```text
W_i=(the y_i arm)+H_i.                                        (1.6)
```

The underlying graph is a tree.  At the `i`-th inner branch, `(1.5)` kills
the turn from the new arm into the old trunk, while the new-arm--`H_i` turn
and old-trunk--`H_i` turn remain.  Therefore a string which uses the new arm
can continue only into `H_i`; it cannot recombine with any older exterior
arm.  Induction over the branch vertices shows that the complete list of
maximal strings is exactly `(1.2),(1.6)`.  A reduced walk on a tree cannot
form a band, so the string classification gives representation-finiteness
and

```text
ind A = union_(j=0)^s ind W_j.                                (1.7)
```

Pairwise intersections are the expected nested tails.  In particular, at
the peel which removes one line `U` along `H_i`, the remaining algebra `B`
satisfies

```text
ind A=ind U union ind B,             ind U intersect ind B=ind H_i. (1.8)
```

The class with all arrows and relations reversed is included in the theorem
as well: apply the proved assertion to `A^op` and use duality.  The proof
below actually computes both orientations directly, in opposite peel orders.

## 2. Direct-sum-safe gluing at a nested peel

For `(1.8)`, restriction and union give

```text
L_Q(A)=L_Q(U) times_(L_Q(H_i)) L_Q(B).                         (2.1)
```

Here is the direct-sum check.  Every cross map between an interval on `U`
and an interval on a residual maximal line has image supported on their
common path, hence in `H_i`; after Krull--Schmidt decomposition the image is
in `add(ind H_i)`.  If line and residual quotient-closed systems agree on
`H_i`, each such image summand is a quotient of the source, so it belongs to
the common overlap system.  Replacing every cross component of a joint
epimorphism by its overlap image reduces generation of a line target to the
line system, and generation of a residual target to the residual system.
This proves closure under quotients of arbitrary direct sums, not just under
single-source quotients.

For `E in L_Q(H_i)`, retain the literal continuation supports

```text
Sigma_B(E)={T subset ind B-ind H_i : E union T in L_Q(B)}.      (2.2)
```

Equation `(2.1)` says that the line state is tested against the complete
functional `Sigma_B`, not against a scalar marginal.

## 3. A general continuation gate criterion

Orient an overlap line `H` from its gluing boundary `z_1` toward its terminal
end, and write `[i,j]` for its interval modules.  As in the repaired
parabolic-gate proof, put

```text
D_eta={[i,j]:i>1 and the left-cut arrow is z_i -> z_(i-1)},
B_eta=ind H-D_eta.                                             (3.1)
```

Every boundary prefix `[1,j]` lies in `B_eta`.

> **Continuation gate criterion.**  Suppose `(2.1)` holds and:
>
> 1. `Hom(D_eta,X)=0` for every `X in ind B-ind H`;
> 2. for every such `X` there is a quotient
>
>    ```text
>    X ->> Q_X,          Q_X in add(B_eta),                      (3.2)
>    ```
>
>    through which every map from `X` to an object of `H` factors.
>
> Then, whenever `E,E' in L_Q(H)` agree on `B_eta`, one has literal
> equality
>
> ```text
> Sigma_B(E)=Sigma_B(E').                                      (CGI)
> ```

### Proof

Fix `T subset ind B-ind H`.  If `E union T` is quotient closed and `X in T`,
then every indecomposable summand of `Q_X` belongs to `E`.  By `(3.2)` and
agreement on `B_eta`, exactly the same necessary condition holds for `E'`.
If it fails, both unions fail to be closed.

Assume it holds for every `X in T`.  Every component from `add T` to an
overlap target factors through an object already in `add E` and in
`add E'`.  Thus all joint generation of overlap targets reduces to the
already quotient-closed systems `E` and `E'`.  For an exterior target, the
`D_eta` summands contribute zero trace by condition 1, while the traces from

```text
(E intersect B_eta) union T,
(E' intersect B_eta) union T
```

are identical.  Hence every exterior indecomposable is jointly generated on
one side exactly when it is generated on the other.  The two unions are
simultaneously quotient closed, proving `(CGI)`.  The proof is phrased in
components and traces, so arbitrary finite direct sums are included.  QED.

The old one-boundary gate is the case `Q_X=[1,j]` (or zero).  The point of
the criterion is that a later nested branch may instead have
`Q_X=[p,j]`, provided that interval is in `B_eta`.

## 4. Verification of the criterion on a nested fan

There are two configurations used in the two peel orders.

### 4.1 A residual fan leaving one terminal overlap

Suppose every residual maximal line which meets `H` leaves through the same
boundary edge.  A crossing interval `X` has intersection `[1,j]` with `H`,
and killing its exterior arm gives the canonical quotient

```text
X ->> [1,j].                                                   (4.1)
```

Every map `X->H` factors through `(4.1)`.  Since prefixes lie in `B_eta`,
condition 2 holds.  If `M=[i,j] in D_eta`, the morphism equation at the
outgoing left cut `z_i->z_(i-1)` kills every map `M->X`; hence condition 1
holds.  Branching farther from `H` does not enter either argument.  Thus the
ordinary gate-invisibility proof extends from one leaving line to an
arbitrary residual fan.

### 4.2 Later nested leaving arms

Now let an exterior interval `X` lie on a later branch attached at `z_p`,
and suppose its intersection with the current overlap is `[p,j]`.  Killing
the new exterior arm gives

```text
X ->> [p,j],                                                   (4.2)
```

and every map `X->H` factors through `(4.2)`.  In the orientation in which
this case is used, the attachment cut is

```text
z_(p-1) -> z_p.                                                (4.3)
```

Therefore `[p,j]` is not in `D_eta`, and `(4.2)` lies in `B_eta`.

It remains to check condition 1.  Let `M in D_eta`.  If the left end of `M`
is after `p`, its own outgoing cut kills `Hom(M,X)`.  If `M` begins before
`p` and reaches the support of `X`, the morphism equation across `(4.3)`
kills the first component on `X`; connectedness then kills the map.  The
case `M` begins at `p` cannot occur because `(4.3)` is a visible cut.  All
remaining supports are disjoint.  Hence `Hom(D_eta,X)=0`, and `(CGI)` holds
for all later nested arms simultaneously.

This is the higher-rank marked gate missing from the vertex-disjoint chain
proof.  It retains the actual quotient core `[p,j]`; it does not assert that
the continuation ignores the whole intersection.

## 5. Marked parabolic peel

Let `U` be a hereditary line obtained by attaching an entering exterior arm
to `H`.  Index `L_Q(U)` by `w in S_(|U|+1)`, let `u in S_(|H|+1)` be its
terminal parabolic pattern, and put

```text
F_w=C_w(U) intersect ind H,              E_u=C_u(H).             (5.1)
```

I independently rechecked the source-deletion proof used here.  In the
type-A AR heap, for an erased wire and a surviving root `B`, the other two
roots are `A,H=A+B`.  Their order is `A,H,B` precisely when the left cut of
`B` points toward the erased boundary, and `B,H,A` in the reverse direction.
Pseudoline deletion can change `B` only in the first order.  Thus

```text
F_w symmetric-difference E_u subset D_eta.                     (SDL)
```

This is the AR-heap argument of the 16:30--16:35 SDL notes, not the false
generic carrier composition corrected at 16:25.

By `(CGI)`, `(SDL)` gives

```text
Sigma_B(F_w)=Sigma_B(E_u).                                    (5.2)
```

The length-additive parabolic decomposition

```text
w=tilde(u)x
```

and the ORT complement grading now separate exactly as in the two-walk
theorem.  Summing `(2.2)` over `x` gives the marked peel

```text
R_Q(A;q)=P(|U|)/P(|H|) R_Q(B;q).                              (5.3)
```

No statewise equality `F_w=E_u` is claimed.

The exterior arm need not be equioriented.  I also rechecked the pointwise
terminal full-fiber wash used for this extension: identify the type-A
preprojective algebras for two orientations by an isomorphism which is the
identity on `H` and its boundary edge.  It preserves every ideal `I_w`; a
module supported on `H` is a summand of `I_w|Q` exactly when split maps to and
from it exist, and those morphism equations use only the fixed incident
arrows.  Thus the same Weyl label has the same literal restriction to `H`
and the same rank.  This transports `(5.3)` through arbitrary internal arm
orientations without changing the continuation functional.

All ORT use is in algebraically closed Dynkin type A.

## 6. Induction on the fan and the opposite algebra

On `A`, peel the nested entering leaves from the smallest overlap outward:

```text
W_s/H_s, W_(s-1)/H_(s-1), ..., W_2/H_2.                       (6.1)
```

At each step every residual line leaves the current terminal overlap through
one common boundary edge, so Section 4.1 applies.  The final residual is the
arbitrary two-walk algebra on `W_0,W_1` over `H_1`, whose repaired parabolic
gate theorem gives

```text
R_Q(A;q)
 = product_(j=0)^s P(|W_j|) / product_(i=1)^s P(|H_i|).         (6.2)
```

In `A^op`, the inner relations become

```text
z_(p_i-1) -> z_(p_i) -> y_i.                                  (6.3)
```

Peel in the opposite order.  First remove the entering outer base line over
`H_1`; then remove the remaining old line over `H_2`, followed by the prior
nested lines over `H_3,...,H_s`.  Every not-yet-removed inner arm is now a
leaving attachment.  Its quotient core is `[p,j]`, and `(6.3)` is exactly
the visible-cut condition `(4.3)`.  Section 4.2 therefore proves every
marked peel.  The factors are again precisely those in `(6.2)`, only in a
different order.  Hence

```text
R_Q(A^op;q)=R_Q(A;q).                                         (6.4)
```

Module duality gives `R_S(A;q)=R_Q(A^op;q)`, proving `(0.1)`.

## 7. Why opposite-end overlap is the crossing obstruction

Suppose instead that `H_12` and `H_23` are terminal subpaths at opposite
ends of the middle line and meet in `K`.  At the first branch, the turn from
the first exterior arm into `K` is part of `W_1` and is therefore allowed.
At the second branch, the turn from `K` into the third exterior arm is part
of `W_3` and is allowed.  Concatenating these two turns through `K` gives a
fourth maximal string `W_13`.  Killing it locally would also kill `W_1` or
`W_3`.

For `K` a single vertex the presentation is, after relabeling,

```text
1 -a-> 0 <-b- 2,             0 -c-> 3, 0 -d-> 4,
ad=bc=0.                                                        (7.1)
```

The three chosen lines contain only 12 indecomposables.  The recombined
fourth string contributes the thirteenth.  Their naive three-line ORT
contraction is

```text
[4]!_q^3/[3]!_q^2,                   total 384, degree 12,       (7.2)
```

whereas the actual crossing profile is

```text
[1,5,14,30,51,71,83,82,69,49,29,14,5,1],
total 504, degree 13.                                           (7.3)
```

Thus even when the common core lies in the SDL-visible rows, an image-core
argument cannot start: `ind A=ind W_1 union ind B` is false.  This is a
minimal counterexample to naive three-line composition, not to OP; `(7.1)`
is self-opposite up to the two-step arm rotation.  The exact four-factor
six-state contraction is already recorded in the gentle-OP 08:10/08:20
notes, and adjacent crossings require the repeated full-A3/A2 boundary of
the 08:40/08:50 notes.

## 8. Exact controls and new coverage

The paired certificate is

```text
experiments/op-invariance/nested_terminal_fan_certificate.py
data/op-invariance/nested_terminal_fan_certificate.json
results/op-invariance/nested_terminal_fan_certificate.md.
```

Exact command:

```text
bash tools/uv-run python experiments/op-invariance/nested_terminal_fan_certificate.py
```

It checks all 49 orientation-compatible full ORT contractions with
`2<=|H_1|<=5`, every nested terminal `H_2`, and one-vertex exterior arms.
Every profile equals the factorial ratio.  This is a control; the unbounded
proof is Sections 2--6.

Two first-principles QPA controls over `GF(2)` have respectively 17 and 24
indecomposables.  Fac, independent joint-kernel Sub, and Fac of the literal
opposite all match `(0.1)`.  The mixed 24-point control has profile

```text
[1,7,27,76,174,342,594,928,1320,1724,2079,2323,2410,
 2323,2079,1724,1320,928,594,342,174,76,27,7,1],                (8.1)
```

with total 21,600.  The algebra has indegree two, and its opposite also has
indegree two, so neither side is covered by the in-degree-at-most-one string
theorem.  Its underlying tree has two trivalent vertices, so this is not a
hereditary Dynkin control.  The class is therefore genuine new multi-walk OP
coverage, while remaining far short of arbitrary uncrossed nerves or the
four-arm crossing transfer.

## Adversarial checklist

- Direct sums: handled by the image replacement in Section 2 and the trace
  proof of `(CGI)`.
- ORT grading: the complement convention is used in the parabolic split.
- Opposite side: computed by an explicit reverse peel order, not by assuming
  the class is self-opposite.
- False carrier composition: not used; only the audited AR-heap `(SDL)` and
  module-theoretic continuation criterion enter.
- Triple intersection: pairwise `W_i` intersections and their common nested
  tails are retained literally.  The cancellation in `(0.1)` comes from the
  marked peel, not from formal inclusion-exclusion alone.
- Opposite-end meeting: explicitly separated and refuted as a three-line
  cover in Section 7.

## Proposed ledger changes

None without owner instruction.  If later recorded, add the nested
terminal-fan formula `(0.1)` as `proved/agent`, citing this note, the repaired
SDL audits, and the paired certificate.  Keep the full uncrossed nerve and
four-arm/repeated-crossing transfers open.  Record the opposite-end
recombination only as an obstruction to naive three-line composition, not as
an OP counterexample.

## Postscript: four-line control

After the proof note was written, the same fixed certificate was extended by
one hostile control with four maximal lines.  It has line sizes

```text
(5,5,4,3),
```

nested overlap sizes `(4,3,2)`, 27 indecomposables, and 86,400 closed sets.
Fac, independent Sub, and Fac of the literal opposite all match

```text
P(5)P(5)P(4)P(3)/(P(4)P(3)P(2)).
```

Thus the paired artifact now contains three QPA controls with 17, 24, and 27
indecomposables, in addition to the 49 ORT contractions.  This remains a
control rather than proof input.

## Proof audit addendum: long entering arms and the reverse order

For clarity, the arbitrary-length use of `(SDL)` in Section 5 is the repeated
one-wire statement, not an extrapolation.  After the terminal full-fiber wash,
write the entering arm as

```text
y_k -> ... -> y_1 -> z_1.
```

Delete its wires from `y_k` toward `y_1`.  Every cut internal to this arm and
its final attachment cut points toward the retained overlap.  The three-root
AR order is therefore the nonchanging `B,H,A` order on those cuts.  At every
stage the only mutable retained roots are the fixed outgoing-cut rows
`D_eta` inside `H`.  Standardizing after all `k` deletions gives exactly the
terminal parabolic component `u`; hence the one-wire support theorem composes
without adding a row.

The reverse peel order in `A^op` is, with the notation of Section 1,

```text
W_1^op/H_1,  W_0^op/H_2,  W_2^op/H_3, ...,
W_(s-1)^op/H_s,
```

leaving `W_s^op`.  At the step over `H_i`, every later branch `H_j`, `j>i`,
starts at a cut `z_(p_j-1)->z_(p_j)`.  Thus its quotient core `[p_j,b]` is
visible.  If `D=[a,b]` is an outgoing-cut row, then `a>p_j` is killed at the
cut of `D`, `a<p_j` is killed at the special visible cut, and `a=p_j` is
impossible.  This is the exact arbitrary-orientation Hom-zero check used in
Section 4.2.
