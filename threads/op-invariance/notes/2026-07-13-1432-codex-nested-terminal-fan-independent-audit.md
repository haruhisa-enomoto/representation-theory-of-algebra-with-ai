Date: 2026-07-13 14:32 JST
Agent: codex
Type: proof

# Independent audit of the nested terminal-fan theorem

## Verdict

The theorem in
`2026-07-13-1418-codex-nested-terminal-fan-theorem.md` passes an independent
audit in its stated strict-nesting scope.  Over an algebraically closed
field, let the maximal hereditary lines be

```text
W_0,W_1,...,W_s
```

with terminal tails

```text
H_s subset ... subset H_2 subset H_1.
```

At the outer junction the two exterior arrows are
`y_0 -> z_1 -> y_1` and their composite is zero.  At every strictly inner
junction `p_i`, the old-trunk cut and new attachment are

```text
y_i -> z_(p_i) -> z_(p_i-1)
```

and this composite is zero.  All other line orientations are arbitrary.
Then

```text
R_Q(A;q)=R_S(A;q)
 = product_(j=0)^s [|W_j|+1]!_q
   / product_(i=1)^s [|H_i|+1]!_q.                         (0.1)
```

The new point beyond the vertex-disjoint terminal-chain theorem is sound:
after passage to the opposite, a later nested branch is not invisible merely
because it is disjoint from the current overlap.  Instead its overlap quotient
is a visible interval `[p,j]`, and this supplies the stronger continuation
gate needed for the reverse peel.

The formula for `s=1` is the already proved arbitrary two-walk theorem.  The
displayed reverse induction in the proof note should be read for `s>=2`; its
literal final phrase “leaving `W_s`” is not the correct bookkeeping when
`s=1`, but that harmless edge case is settled separately by the two-walk
base case.  I found no theorem-level gap.

## 1. Maximal strings and representation-finiteness

At an inner branch, the relation kills both the turn from the new arm into
the old trunk and its inverse string word.  The two surviving turns are the
old-trunk--terminal-tail continuation and the new-arm--terminal-tail
continuation.  Consequently a string using the new arm must run into `H_i`
and cannot recombine with an older exterior arm.  The same check at the outer
junction leaves precisely `W_0` and `W_1`.

Induction from the outer branch to the terminal end therefore gives exactly
the maximal strings `W_0,...,W_s`.  Strictness of the indices
`1=p_1<p_2<...<p_s` is load-bearing: equal attachment positions would create
a different higher-valence local algebra and are not claimed.  The underlying
graph is a tree, so no reduced string can be a band.  The algebra is a
representation-finite string algebra and every indecomposable lies on one of
the displayed hereditary lines.  At every peel `U/H_i`, the residual algebra
`B` consequently satisfies

```text
ind A=ind U union ind B,
ind U intersection ind B=ind H_i.                          (1.1)
```

This is exactly what fails for opposite-end intersecting overlaps: the
recombined fourth string invalidates `(1.1)` before any gate argument can be
attempted.

## 2. Direct-sum-safe gluing

For a peel as in `(1.1)`, every map between a line interval and a residual
interval has vertexwise image supported on `H_i`.  Its indecomposable image
summands are therefore hereditary `H_i` intervals.  If quotient-closed line
and residual systems agree on `H_i`, replace each cross component in an
epimorphism from an arbitrary finite direct sum by its overlap image.  Every
image summand is a quotient of its source, hence belongs to the common
overlap system.  Generation of a line target then reduces to the line system,
and generation of a residual target reduces to the residual system.  Thus

```text
L_Q(A)=L_Q(U) times_(L_Q(H_i)) L_Q(B)                      (2.1)
```

with quotients of direct sums fully included.  Triple and higher intersections
among the nested tails cause no overcount: they remain inside the literal
overlap state at each successive fiber product.

## 3. Audit of the generalized continuation gate

Write the current overlap as `z_1,...,z_e` from the gluing boundary toward
its terminal end and put

```text
D_eta={[a,b]:a>1 and z_a -> z_(a-1)},
B_eta=ind H-D_eta.                                        (3.1)
```

The abstract criterion in the proof note is correct.  If

```text
Hom(D_eta,X)=0                                             (3.2)
```

for every exterior indecomposable `X`, and every `X->H` factors through a
quotient `X ->> Q_X` with `Q_X in add(B_eta)`, then overlap states agreeing
on `B_eta` have exactly the same continuation subsets.  Indeed, presence of
all indecomposable summands of `Q_X` is a simultaneous necessary condition
for closure.  Once those summands are present, all traces to overlap targets
factor through the already closed overlap state.  For an exterior target,
`(3.2)` removes the whole `D_eta` trace and the remaining sources are
literally identical.  This targetwise trace argument is direct-sum safe.

For the forward peel on `A`, every residual line meeting `H_i` crosses its
single boundary edge.  Its exterior interval has the canonical overlap
quotient `[1,j]`, always in `B_eta`; the outgoing left cut of a module in
`D_eta` kills every map to such a crossing interval.  Hence the criterion
applies to the whole residual fan, even if that fan branches farther away.

For the reverse peel on `A^op`, consider a later branch based at the relative
position `p`.  Its first two relevant arrows are

```text
z_(p-1) -> z_p -> exterior.                               (3.3)
```

An exterior crossing interval `X` has `H`-part `[p,j]`.  Killing its exterior
arm gives a quotient

```text
X ->> [p,j],                                              (3.4)
```

through which every map `X->H` factors.  The first arrow in `(3.3)` makes
`[p,j]` a `B_eta` interval.  The Hom-zero assertion has an exhaustive local
check.  For `M=[a,b] in D_eta`:

* if `a>p` and the supports meet, the outgoing left cut of `M` kills the
  component at `z_a`;
* if `a<p` and the supports meet, the arrow `z_(p-1)->z_p` kills the first
  component on `X`;
* `a=p` is impossible for a member of `D_eta`, because that cut has the
  visible orientation in `(3.3)`;
* otherwise the supports are disjoint.

Identity maps on the connected common support propagate the resulting zero.
Pure exterior intervals have zero maps to and from the overlap where needed,
so they may use `Q_X=0`.  Thus both hypotheses of the continuation criterion
hold simultaneously for arbitrarily many later nested arms and for arbitrary
orientations away from the fixed cuts.

## 4. SDL, both peel orders, and grading

After washing the internal orientation of an entering exterior arm while
fixing its overlap and boundary edge, the audited AR-heap source-deletion
lemma gives, for the line state `F_w` and terminal parabolic state `E_u`,

```text
F_w symmetric-difference E_u subset D_eta.               (SDL)
```

Repeated deletion handles an arm of arbitrary length: internal entering-arm
cuts have the nonchanging heap order, so no additional mutable overlap row is
created.  Combining `(SDL)` with Section 3 makes the complete continuation
functional constant on the parabolic fiber.  ORT complement grading and the
length-additive parabolic decomposition therefore give the exact marked peel

```text
R_Q(A;q)=([|U|+1]!_q/[|H|+1]!_q) R_Q(B;q).                (4.1)
```

On `A`, peel

```text
W_s/H_s, W_(s-1)/H_(s-1), ..., W_2/H_2,
```

and finish with the two-walk base `W_0,W_1` over `H_1`.  This uses the
common-boundary version of the gate.  On `A^op`, for `s>=2`, peel

```text
W_1^op/H_1, W_0^op/H_2, W_2^op/H_3, ...,
W_(s-1)^op/H_s,
```

leaving `W_s^op`.  The later arms at every stage satisfy the visible-core
check `(3.3)--(3.4)`.  Multiplication of `(4.1)` in either order produces
every line numerator and every overlap denominator exactly once, proving
`(0.1)`.  The terminal full-fiber wash preserves the literal overlap state
and rank label by label, so arbitrary internal arm orientations do not alter
the argument.  All ORT input remains within algebraically closed Dynkin type
`A`; this is the correct field scope.

## 5. Independent controls

I reran

```text
bash tools/uv-run python \
  experiments/op-invariance/nested_terminal_fan_certificate.py
```

and reproduced all 49 exact ORT contractions and all three QPA
Fac/Sub/Fac(op) controls, including the four-line case with 27
indecomposables and 86,400 closed sets.  The script's conventions and output
pair are consistent.  As an additional non-proof scratch check, I contracted
72 four-line fans with three strict nested attachments, all compatible mixed
spine orientations through five vertices, arbitrary second arm arrows, and
both the original and opposite line orientations; every contraction matched
`(0.1)`.  The proof above, not either bounded computation, certifies the
unbounded theorem.

The proof note's Section 8 still says “two” QPA controls before its postscript;
the paired artifact and postscript correctly record the present total of
three.  This is only stale exposition.

## Proposed ledger changes

None without owner instruction.  If the nested terminal-fan theorem is later
recorded, this independent audit supports `proved/agent`; cite the 14:18 proof,
the repaired SDL proof chain, and the paired certificate.  Keep arbitrary
uncrossed nerves and the repeated crossing square open.
