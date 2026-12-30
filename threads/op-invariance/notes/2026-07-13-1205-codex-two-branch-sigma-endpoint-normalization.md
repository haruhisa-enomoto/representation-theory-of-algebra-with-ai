Date: 2026-07-13 12:05 JST
Agent: codex
Type: proof

# Sigma normalization closes the nonwall endpoints of the A5 adjacent core

## 0. Outcome

The endpoint gap isolated in
`2026-07-13-1135-codex-one-through-factorization-independent-audit-and-endpoint-gap.md`
does close after **global normalized** sigma-string assembly.  It does not
close by multiplying the wall-ended packet by the local ratio of two root
polynomials.

The relevant observation is coefficientwise.  If the central source `a` is
not projective, full coverage forces every first-fan arm to be projective.
Consequently the Q packet clauses are independent of the selection of `a`:
in the wall-completed tensor, `a` is literally a free factor `r=1+t`.
Removing that factor and simultaneously removing `a` from the central
projective-wall count leaves the **normalized** tensor unchanged.  The dual
statement holds at a noninjective terminal endpoint `z` on the S side.

All vertices added beyond such a peeled endpoint lie on ordinary singleton
sigma strings.  Their positive rooted-star factors pair with the reverse
string, and `|P|=|I|` balances the remaining degree-zero roots.  This is the
same root-multiset argument used in the one-branch theorem, but the proof
below checks that an endpoint incident with either of the two branching
meshes is decoupled before applying it.

The argument also absorbs longer singleton strings beyond the nominal
projective tails and injective successors of the rail arms.  Therefore, in
the finite acyclic exact multiplicity-free exactly-two-branch setting with
full Q/S coverage and A5:

```text
h=1:  the complete boundary is covered by the 08:22 factorization
      plus sigma normalization;

h=3:  the stub-free adjacent packet is covered by ATF
      plus sigma normalization.                           (0.1)
```

Together with the A5 pruning theorem, this closes the **adjacent serial
two-branch algebraic gate** in that TQ scope.  It does not settle reciprocal,
wall-sharing, separated, cyclic, valued, multiple-arrow, or more-than-two-
branching configurations, and hence is not a general OP theorem.

## 1. A normalized completion lemma

Put `r=1+t`.  Consider a finite acyclic exact multiplicity-free marked
translation quiver.  Let `K` contain all nonsingleton meshes and all local
vertices whose selections occur in their factor-ladder clauses.  Temporarily
terminate every sigma string leaving `K` at the first boundary occurrence,
placing that occurrence on the appropriate old wall.  Call the resulting
formal packet `K^wc`.

Suppose:

1. the wall-completed local tensors satisfy

   ```text
   F_Q^wc=F_S^wc;                                        (1.1)
   ```

2. `K^wc` has `w` central Q-wall roots and `w` central S-wall roots;
3. every boundary root which is not a genuine wall in the full TQ is a free
   coordinate on the side on which it was promoted, so its removal divides
   that local tensor by `r`;
4. outside the reduced packet all meshes are nonempty singletons.

Let `e_Q` be the number of promoted Q-wall coordinates which must be peeled,
and `e_S` the dual number.  Define the actual central tensors by

```text
C_Q=F_Q^wc/r^(e_Q),            C_S=F_S^wc/r^(e_S),       (1.2)
```

and their genuine central wall counts by

```text
p_0=w-e_Q,                     i_0=w-e_S.                 (1.3)
```

Then `(1.1)` gives the normalized identity

```text
C_Q/r^(p_0)=F_Q^wc/r^w
             =F_S^wc/r^w=C_S/r^(i_0).                   (1.4)
```

This small cancellation is the load-bearing point.  The potentially
nonpolynomial ratio between an isolated root-star factor and `r` never
occurs in the proof.

It remains to reattach the ordinary strings.  For an arrow copy `u->v` with
nonprojective target, put

```text
sigma(u->v)=tau(v)->u.                                   (1.5)
```

Exactness makes `sigma` a partial bijection on arrow copies and acyclicity
makes every orbit a finite string.  Because every mesh outside `K` is a
singleton, selecting an ordinary projective root with `d` eligible leaves
has the rooted-star factor

```text
A_d(t)=1+t r^d.                                          (1.6)
```

Following the sigma strings pairs every positive Q root with a reverse
positive S root having the same `d`.  A PI root is paired with itself at the
wall; a projective-noninjective root has only the singleton continuation,
and its reverse endpoint is the corresponding injective root.  Thus the
positive factors have a common product `M(t)`.  If `h` is their number, all
other external roots have degree zero and contribute `r`.  Hence

```text
F_Q=M r^(|P|-p_0-h) C_Q,
F_S=M r^(|I|-i_0-h) C_S.                                (1.7)
```

The partial translation is a bijection between the nonprojective and
noninjective vertices, so

```text
|P|=|I|.                                                  (1.8)
```

Equations `(1.4)`, `(1.7)`, and `(1.8)` prove `F_Q=F_S`.

This proves the normalized completion lemma.  Notice that the local positive
root factors need not be equal before normalization; only their complete
sigma-root multiset and the wall-count balance enter.

## 2. Why an extreme central endpoint is peelable

Let the adjacent branches end at `b,z`, with

```text
tau(b)=a,                  tau(z)=b.                      (2.1)
```

Write the first fan as `pred(b)` and the second as `pred(z)`.  Full coverage
and the singleton-mesh hypothesis give the boundary implications

```text
pred(b)-P nonempty  => a in P,
pred(z)-I nonempty  => z in I.                           (2.2)
```

For completeness, if `x in pred(b)-P` while `a` were nonprojective, the
meshes at `x` and `a` would be singletons and the full Q ladder would end in
`tau(x)-tau(x)=0`; the second implication is dual.

Suppose now that `a notin P`.  By `(2.2)`, every first-fan arm is projective.
The exact Q branch predicate is therefore simply

```text
b selected  => some selected first-fan arm is projective, (2.3)
```

and every distinguished retest is obtained by deleting its corresponding
projective arm.  Neither `(2.3)` nor any later adjacent-fan coefficient
contains the selection bit of `a`: the nonlinear `a` channel has zero
nonprojective-arm count.  Thus in the wall-completed Q tensor the promoted
coordinate `a` is genuinely independent and contributes exactly `r`.
It satisfies condition 3 of the completion lemma.

There is no hidden coupling from the first external hook.  Since the mesh at
`a` is a nonempty singleton, write

```text
tau(a)=q,                  pred(a)={p},
q -> p -> a.                                                (2.4)
```

Full Q coverage makes `p` projective.  On reversal the mesh translated by
`a` is again the singleton with middle vertex `p`; after `a` has been peeled
on the Q side, this hook is an ordinary sigma-string occurrence.  Any further
continuation has only singleton meshes and is handled by the root factors in
`(1.6)`.  The arrows from `a` into the first fan end at projective arms, so
they do not carry this sigma string back into a nonlinear mesh.  This proves
the required decoupling at the central left endpoint.

Dually, if `z notin I`, every second-fan arm is injective.  On the S side
the promoted `z` coordinate is free and can be divided out, and its external
continuation is an ordinary singleton sigma string.  This proves peelability
at the right endpoint.

The same argument applies to a nominal projective tail attached to a
nonprojective inner arm if the displayed tail vertex is not yet an old
projective: that vertex occurs only as the free Q wall coordinate of its
ordinary string.  Dually it applies past a nominal injective successor which
is not yet an old injective.  Therefore the lemma absorbs arbitrary finite
singleton extensions, not just one hook.

## 3. Equal central wall counts

For the full adjacent wall-completed packet, let `h` be the matched-rail
count and let `c,v,d,u` denote the unmatched PI/I-only/PI/P-only counts as in
the 08:22 note.  Each matched inner rail supplies exactly one Q-wall root:
either the inner arm itself or its nominal projective tail.  Each matched
outer rail supplies exactly one S-wall root: either the outer arm or its
nominal injective successor.  The one-sided unmatched arms supply one root
on each corresponding side, and PI arms supply the same root on both sides.
Including `a` and `z`, the two central wall counts are therefore equal:

```text
w=1+h+c+v+d+u.                                           (3.1)
```

Peeling a nonwall occurrence removes both its free factor `r` and one unit
from the wall count on that side, exactly as in `(1.2)`--`(1.3)`.  Hence no
new packet-specific algebra is required once the wall-ended profile identity
is known.

## 4. Application to the A5 residue

### 4.1 One through rail

For `h=1`, the wall-ended identity was proved in the 08:22 note and
independently in the 11:35 note:

```text
F_Q^wc=r(1+tr)B_alpha(c,v)B_beta(d,u),                    (4.1)
```

which is invariant under

```text
(alpha,c,v) <-> (beta,d,u).                              (4.2)
```

If `a` or `z` is nonwall, implications `(2.2)` put the packet in precisely
the free-coordinate sector proved peelable in Section 2.  Any longer arm
tail is ordinary as well.  The normalized completion lemma therefore
extends `(4.1)` to the complete one-through adjacent TQ.

As the smallest control, one left hook `q->p->a` replaces the promoted free
coordinate by the paired singleton root data.  Formula `(1.7)`, not a local
division, gives the common multiplier

```text
1+t+t^2=1+tr.                                             (4.3)
```

Iterated left and right hooks give one such ordinary factor per hook.  This
agrees with the exact ladder profiles checked separately for hook lengths
through two on both sides, but no bounded check is used here.

### 4.2 Three through rails

The A5 pruning theorem says that `h=3` has no unmatched arms.  The
wall-completed packet is a specialization of the adjacent two-fan theorem,
so its Q/S profiles agree for every matched-rail wall pattern.  If `a` is
nonprojective, all three inner arms are projective by `(2.2)` and `a` is the
free Q coordinate of Section 2.  If `z` is noninjective, all three outer arms
are injective and `z` is the dual free S coordinate.  The completion lemma
therefore absorbs either or both external endpoint strings.  In particular,
the central source/sink-tail variants are not a new h=3 algebraic identity.

Combining the `h=1` and `h=3` conclusions with
`2026-07-13-0820-codex-a5-adjacent-two-branch-pruning.md` proves `(0.1)`.

## 5. Scope discipline

This theorem uses all of the following:

```text
finite and acyclic,
exact and multiplicity-free,
only the two displayed branching meshes,
every other nonprojective mesh nonempty singleton,
full Q/S coverage,
A5 only for the numerical reduction h in {1,3}.           (5.1)
```

The normalized completion lemma itself does not use A5; it extends any
wall-completed packet identity satisfying its free-boundary hypothesis.
What A5 supplies here is exactly the reduction of the adjacent actual-AR
frontier to the already proved `h=1` and `h=3` wall-ended tensors.

No assertion is made for the other reduced two-branch topologies or for a
general AR quiver.  In particular, closing the adjacent gate does not close
the overall OP campaign.

## Proposed ledger changes

None without owner instruction.  The sigma endpoint-normalization lemma and
the A5 adjacent two-branch TQ theorem are `proved/agent`; general two-branch
OP and general OP remain open.
