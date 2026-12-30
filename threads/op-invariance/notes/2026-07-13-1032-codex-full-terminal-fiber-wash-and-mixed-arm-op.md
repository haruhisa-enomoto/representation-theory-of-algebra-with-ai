Date: 2026-07-13 10:32 JST
Agent: codex
Type: correction

# Full terminal-fiber orientation wash and graded OP for the uniform-overlap two-walk class

## Mandatory correction and final verdict

This note strengthens and corrects the stopping point of
`2026-07-13-1026-codex-terminal-projective-marked-line-and-one-sided-nerve.md`.
That note correctly proves the terminal marked-line identity and the Q-side
all-L formula, and correctly refutes a *naive* mirrored gate argument.  Its
conclusion that no OP class follows is superseded here.

The stronger invariant is the **entire restriction to the terminal overlap**,
not either marked gate chain.  Under the same ORT Weyl label `w`, changing
arbitrarily the internal orientation of an exterior type-A arm leaves

```text
C_w intersect ind(overlap)
```

pointwise unchanged, while `|C_w|=D-ell(w)` is unchanged.  Consequently every
graded overlap fiber polynomial is independent of the internal arm senses.
This holds for either attachment sense and either uniform overlap direction.

Applying the wash independently to the two maximal lines of `A` and to the
two maximal lines of `A^op` reduces both sides to the already audited
equioriented reference algebra and its opposite.  Therefore the arbitrary
mixed-arm, uniform-overlap two-walk family satisfies graded OP.

## 1. Terminal full-fiber wash theorem

Let `Q` and `Q'` be two orientations of the type-A path on the same vertices.
Let `J` be a terminal connected subpath (so it has a unique neighboring
vertex `b` outside `J`, unless `J` is the whole path).  Assume that `Q` and
`Q'` agree on every edge of `J` and on the boundary edge `b--J`; only edges
strictly beyond `b` may change orientation.

Index the ORT quotient-closed subcategories for both orientations by the same
Weyl group `W=S_(n+1)` and write them `C_w(Q)` and `C_w(Q')`.

> **Terminal full-fiber wash theorem.**  For every `w in W`,
>
> ```text
> C_w(Q) intersect ind(kQ|J)
>   = C_w(Q') intersect ind(kQ'|J),                           (1.1)
> ```
>
> under the common interval-support labeling of the indecomposables on `J`.
> Also `|C_w(Q)|=|C_w(Q')|=binom(n+1,2)-ell(w)`.  Hence for every
> quotient-closed overlap state `E`, the normalized restriction fibers satisfy
>
> ```text
> sum_(C in L_Q(kQ), C intersect J=E) q^(|C|-|E|)
>  =sum_(C' in L_Q(kQ'), C' intersect J=E) q^(|C'|-|E|).      (1.2)
> ```

The theorem is over an algebraically closed field, matching the checked ORT
source scope.

## 2. Proof from the common preprojective ideal

The exact ORT source statements are in
`references/items/papers/oppermann-reiten-thomas-quotient-closed-subcategories-of-quiver-representations/source/arxiv_2014-01-10.tex`:

* lines 469--500 give the leftmost-word bijection and the complement
  convention;
* lines 502--520 define the preprojective algebra, the orientation-independent
  ideals `I_i=Pi(1-e_i)Pi`, `I_w`, and `C(I_w)`; and
* lines 523--527 (Theorem 2.3 in that source) identify the ORT category with
  the indecomposable `kQ`-summands of `I_w`.

The preprojective algebra of a Dynkin graph is independent of the chosen
orientation: reversing one chosen arrow exchanges it with its doubled reverse
(and changes one sign in the preprojective relation when necessary).  This
is an idempotent-preserving isomorphism.  Since `Q,Q'` agree on `J` and its
boundary edge, choose the identification to be the identity on all doubled
arrows of the enlarged terminal path

```text
J^+ = J union {b}.
```

It preserves every `I_i`, hence the common ideal `I_w`.  Therefore the two
restricted representations

```text
(I_w restricted to kQ) restricted to J^+,
(I_w restricted to kQ') restricted to J^+
```

are literally identical representations of the same oriented type-A path
`J^+`.

It remains only to check that this local restriction detects global summands
supported in `J`.  Every indecomposable representation of an oriented type-A
path is an interval.  Restricting a global interval to the connected subpath
`J^+` gives either zero or the interval on its support intersection.  Moreover:

```text
a summand of the restriction to J^+ avoids b
 iff it comes from a global interval summand supported entirely in J.       (2.1)
```

Indeed, a global interval meeting both `J` and the exterior must contain the
unique boundary vertex `b`, by connectedness of its support.  Conversely an
interval supported in `J` restricts to itself and avoids `b`.  Krull--Schmidt
uniqueness applied to the identical `J^+` representations now shows that the
multiplicity, hence the presence, of every interval supported in `J` is the
same in the two restrictions of `I_w`.  ORT Theorem 2.3 gives (1.1).

Finally ORT removes exactly `ell(w)` indecomposables, so the total sizes agree.
Pairing the same `w` on both sides is therefore rank-preserving and preserves
the overlap state; summing over the labels with a fixed state proves (1.2).

This proof also explains why the wash is stronger than the marked marginal
of the preceding note.  It applies simultaneously to all
`e(e+1)/2` overlap intervals, for all four choices of attachment direction
and uniform-overlap direction, as long as those local arrows remain fixed.

## 3. Graded OP class theorem

Fix `k,e,m>=1`.  Let the overlap be

```text
z_e -> ... -> z_2 -> z_1.
```

Attach a path on `y_k,...,y_1` with **arbitrary internal orientations** and
terminal arrow

```text
a:y_1 -> z_1,
```

and a path on `w_1,...,w_m` with **arbitrary internal orientations** and
initial arrow

```text
c:z_1 -> w_1.
```

Let

```text
A=A(k,e,m;epsilon,delta)=kQ/(ac),                             (3.1)
```

with no other relations.  It is a representation-finite string algebra:
the underlying graph is a tree, the dead turn leaves exactly the two finite
maximal strings `y--z` and `z--w`, and there is no band.

> **Uniform-overlap mixed-arm theorem.**  Over an algebraically closed field,
> every algebra (3.1) satisfies
>
> ```text
> R_Q(A;q)=R_S(A;q)
>  =[e+k+1]!_q [e+m+1]!_q/[e+1]!_q.                          (3.2)
> ```

### Proof

The proved two-walk Gluing Lemma expresses `L_Q(A)` as the fiber product of
the quotient-closed systems of its two hereditary maximal lines over the
common overlap.  Apply (1.2) to the `y--z` line, keeping its boundary arrow
`y_1->z_1` fixed, and separately to the `z--w` line, keeping
`z_1->w_1` fixed.  We may replace all internal arm arrows by the equioriented
reference without changing either graded overlap fiber.  Hence

```text
R_Q(A;q)=R_Q(A_(k,e,m);q),                                   (3.3)
```

where `A_(k,e,m)` is the equioriented algebra audited in
`2026-07-13-1001-codex-graded-two-walk-scope-audit-and-socle-repair.md`.
The beta-universal transfer, independently rechecked there, gives

```text
R_Q(A_(k,e,m);q)
 =[e+k+1]!_q[e+m+1]!_q/[e+1]!_q.                            (3.4)
```

Now pass to `A^op`.  Its overlap uniformly points away from the old junction,
its two attachment arrows reverse, and every internal arm orientation
reverses.  Apply (1.2) again, line by line, **with these local overlap and
boundary orientations held fixed**.  This replaces the internal arrows by
the equioriented reference `A_(k,e,m)^op`, not by `A_(m,e,k)` and not by the
false mirrored gate factorization of the preceding note.  Thus

```text
R_Q(A^op;q)=R_Q(A_(k,e,m)^op;q)=R_S(A_(k,e,m);q).             (3.5)
```

The S-side socle-embedding-poset calculation in the 10:01 audit proves

```text
R_S(A_(k,e,m);q)
 =[e+k+1]!_q[e+m+1]!_q/[e+1]!_q.                            (3.6)
```

Equations (3.3)--(3.6), together with
`R_S(A)=R_Q(A^op)`, prove (3.2).  This explicitly audits the opposite side
and uses no isomorphism between `A_(k,e,m)^op` and a member of the original
displayed orientation family.  Direct sums are already built into the
Gluing Lemma and the equioriented peak-stem transfer.

## 4. Why this is genuinely new coverage

The class contains algebras for which neither `A` nor `A^op` has indegree at
most one.  For example, take an internal `y` pattern

```text
y_3 <- y_2 -> y_1 -> z_1.
```

The original algebra has indegree two at the junction `z_1`; its opposite
has indegree two at `y_2`.  Thus ledger row 3 does not cover either side.
For `e>=3` the maximal strings overlap in more than the single arrow allowed
by the shared-arrow theorem, and the surviving composite
`z_2->z_1->w_1` excludes the branch-separated hypothesis.  Hence (3.2)
is a new unbounded graded-OP class inside the row-24/string-PV frontier, not
merely a new proof of the in-degree-one theorem.

It still does not prove arbitrary string PV: mixed-sense overlaps, three or
more maximal strings, self-overlaps, and crossing tensors remain open.  The
next two-walk target is now a genuinely mixed-sense overlap rather than an
arbitrary exterior arm.

## 5. Relation to the preceding marked theorem

The multivariate terminal marked identity (TML) remains useful: it gives a
short direct proof of the all-L Q formula and a beta-universal interface
eigenvector.  The full-fiber wash is what transports the result through the
opposite.  The all-R gate counterexample in the preceding note is also
unchanged: it refutes only the attempted one-marked-marginal proof, not the
pointwise full-fiber transport proved here.

## Proposed ledger changes

None without owner instruction.  If the owner later records this progress:

* record the terminal full-fiber wash theorem and the mixed-arm class theorem
  (3.2) as `proved/agent`, citing the ORT TeX lines above, the 10:01 mandatory
  opposite-isomorphism correction/S-side repair, the 10:26 marked theorem,
  and this note;
* describe the new class exactly: uniform overlap, arbitrary internal
  orientations on both exterior arms, fixed opposite-sense attachment arrows,
  and the single dead-turn relation;
* keep general row 24 and string PV open, with mixed-sense overlap as the next
  local frontier.
