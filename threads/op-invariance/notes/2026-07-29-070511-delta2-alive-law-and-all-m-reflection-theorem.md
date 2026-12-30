# Delta={2,m-1}: the alive law and all-m reflection theorem

Date: 2026-07-29T07:05:11+09:00
Agent: Codex
Type: proof
Strand: Problem B
Campaign: universal OP resolution

Depends on:

- `2026-07-28-115042-tube-delta2-alive-law-transfer-theorem.md`
- `2026-07-29-065409-delta2-exact-characteristic-zero-trace-reversal.md`

Computational regression artifact:

- `experiments/op-invariance/tube_delta2_alive_law_transfer.py`

## Result

For every allowed tube with internal difference class

```text
Delta={2,m-1}
```

and every door set `S`, the exact ladder-good generating polynomial is
invariant under `S -> -S`.  Equivalently, Problem B holds for this entire
single-difference family, for every cycle length and every door set.

The proof closes the two remaining parts of the earlier conditional package:

1. the run-based alive law is proved for the exact clipped ladder, including
   two walls, clean crossings, feedback around the cycle, and the full-cycle
   case;
2. the 38-state expression

   ```text
   tr prod M - tr prod B - tr prod C + [S nonempty] x^m
   ```

   is proved to count the alive configurations exactly.

Exact characteristic-zero reversal of all three traces was proved in the
preceding note.

## 1. Exact recurrence

Write the cycle vertices as `Z/m`, with `tau(i)=i-1`.  For a fixed
`T subseteq Z/m`, the incoming internal neighbors of `i in T` are

```text
i-2, i+1
```

when they belong to `T`.  If `V_r` is the multiplicity vector at ladder
layer `r`, then, until a door is hit,

```text
V_0=e_z,
V_1=Theta V_0,
V_r=(Theta V_(r-1)-Sigma V_(r-2))_+.
```

Here `Theta` sums the two incoming branches, `Sigma e_i=e_(i-1)` when
the exact `tauhat` guard is present, and `(_)_{+}` clips coordinatewise
at zero.  A vertex `e` is a real entry precisely when `e-1 in S`; the
ladder is alive exactly when some `V_r` contains a real entry.

## 2. The two-wall interval formula

First let `T` be one linear interval `I=[p,q]`.  The singleton interval is
immediate, so assume `p<q`; then `Sigma` is simply the truncated shift
`e_i -> e_(i-1)`.

For a source `z in [p,q]`, set

```text
a=floor((z-p)/2),   epsilon=(z-p) mod 2,   b=q-z,

ell_r = z-2r                         for r<=a,
        p+epsilon+(r-a)              for r>=a,

h_r   = z+r                          for r<=b,
        q-2(r-b)                     for r>=b.
```

Then the exact ladder layers are

```text
V_r = sum e_j
      over ell_r <= j <= h_r and j == z+r (mod 3),
```

with `V_r=0` when `ell_r>h_r`.  Every displayed coefficient is one, and
the clip is inactive.

### Proof

The formulas for `r=0,1` follow directly from the two truncated branches.
Assume the formula at the two preceding layers.  Both branches of `Theta`
have residue `z+r modulo 3`.  Away from an endpoint, the down branch of
one progression term and the up branch of its neighbor produce two copies;
`Sigma V_(r-2)` removes exactly one.  Thus every interior term has
coefficient one.

At the lower endpoint there are two possibilities:

- while `ell-delta` stays in the interval, the new lower endpoint moves by
  `-2`;
- once that branch crosses `p`, it is absent and the surviving up branch
  moves the endpoint by `+1`.

At the upper endpoint the dual alternatives move it first by `+1` and,
after the up branch crosses `q`, by `-2`.  These are exactly the four
pieces in the definitions of `ell_r,h_r`.  At either bounce the missing
boundary branch replaces, rather than duplicates, the endpoint, so no
negative coefficient occurs.  Once `ell_r>h_r`, the lower edge is moving
up and the upper edge down, and all later layers remain zero.  This proves
the formula by induction.

### Touched sets

Taking the union of the displayed progressions gives:

```text
z=q:  {q,q-2,q-4,...} intersect [p,q];

z<q:  (p,q] together with p iff z-p is even.
```

In particular, the bottom `p` is touched exactly once, at layer
`(z-p)/2`, when `z-p` is even.

Consequently a real entry at the bottom covers exactly the sources at even
distance from the bottom.  A real entry `e>p` covers every source except
possibly the top; it covers the top exactly when `q-e` is even.  This is
the local coverage clause of the alive law.

## 3. Clean feed across a width-one hole

Let `[p,q]` be a run and let `[p',q']` be the preceding run in the
decreasing direction.  Propagation can cross from the first run to the
second only when their intervening hole has width one:

```text
q'=p-2,   with p-1 notin T.
```

When the interval wave touches `p`, its next `Theta` step contributes
`e_(p-2)=e_q'`.  Its `tauhat` shadow would land at `p-1`, the missing
vertex, so this contribution is not cancelled.  Thus the crossing seeds
the exact top-source ladder in the preceding run.  A gap of width at least
two has no crossing branch.

The response to a top seed on an interval is especially simple.  It is the
pure descender

```text
e_q, e_(q-2), e_(q-4), ...
```

from the interval formula.

- If the run length is odd, it reaches `p`, crosses the next width-one
  hole if present, and has no negative echo inside the run.
- If the run length is even, it ends at `p+1`; after the following zero
  layer its only possible pre-clip echo is `-e_p`, which is clipped.

This also controls feedback.  Starting from `z<q`, any returned top packet
has no negative contribution above `p`; hence it cannot erase a still
unseen vertex of the original interval wave.  The original bottom, when
present, was touched before the first packet left the run, so a later
bottom echo cannot erase that first crossing.  Starting from `z=q`, a
return is possible only after the original pure descender has completed;
if returns continue, every circuit repeats the same top-source touched
sets.  Thus feedback can change multiplicities but cannot change which
vertices are ever touched.

It follows that, for a proper subset `T`, the exact touched set is obtained
as follows:

1. take the isolated-run touched set of the source;
2. if it contains the run bottom and the preceding gap has width one, add
   the isolated top-source touched set of the preceding run;
3. repeat, stopping when a bottom is not touched, a gap is wider, or a run
   is revisited.

Before the first revisit the components occupy distinct runs, so the claim
is exact by the clean-crossing calculation.  After a revisit, the only
possible additions are repetitions of already listed top-source sets.
This proves the claimed global touched-set description despite possible
coefficient merges and clipped death echoes.

## 4. Least-fixed-point alive law

Decompose a proper nonempty `T` into maximal cyclic runs
`R_i=[p_i,q_i]`, and let

```text
E_i={e in R_i : e-1 in S}
```

be its real entries.  Let `R_(i-1)` be the preceding run.  The touched-set
description gives the exact Boolean recursion

```text
Alive(z)
  iff LocalEntry_i(z)
      or (
        the preceding gap has width one
        and z-p_i is even
        and Alive(q_(i-1))
      ).
```

Here `LocalEntry_i(z)` is exactly the interval coverage from Section 2.
The second term says that an alive preceding top acts as a virtual entry
at the current bottom.

On a cyclic chain of feeds these equations may have more than one abstract
fixed point.  Actual aliveness means that a finite dependency chain reaches
a real entry, so it is the **least** fixed point.  Starting with no alive
vertices and repeatedly adding the local coverage of real and already
activated virtual entries computes precisely this least fixed point.  This
is the function `law_dead` in the recorded artifact and proves its run,
feed, parity, union, and grounding clauses.

For all vertices of a run to be alive, the recursion is equivalently:

1. the top is covered by a real entry of matching parity or by a
   same-parity feed;
2. if the run has length greater than one, some real entry lies above the
   bottom;
3. at least one top-coverage dependency in each feed cycle is grounded by
   a real entry.

These are the three per-run conditions compiled by the transfer machine.

## 5. The full cycle

If `T=Z/m`, there are no walls.  Let `pi:Z -> Z/m` be reduction modulo
`m`.  The free-line wave pushes down to

```text
V_r = pi_* (sum_(k=0)^r e_(z+r-3k)).
```

Push-down commutes with `Theta` and `Sigma`; the displayed coefficients
are nonnegative, so the clip remains inactive.  The `k=0` particle visits
`z,z+1,...,z+m-1`, hence every cycle vertex.  Therefore the full cycle is
alive exactly when `S` is nonempty.  If `S` is empty, no door can be hit,
whether or not the ladder eventually repeats.

The empty `T` is vacuously deletable.

## 6. Exactness of the 38-state trace formula

For a proper occupancy word, the `M` automaton has a unique cyclic state
trajectory once a hole is chosen.  Its bits record:

```text
E       a real entry strictly above the run bottom has appeared,
pe,po   real entries of the two parities relative to the bottom,
fv      the preceding gap has width one,
pi      parity of the current run top,
l2      run length is at least two.
```

At a run end its transition test is exactly:

```text
(some real entry or feed exists)
and (E or not l2)
and (top parity is covered by pe/fv or po).
```

Thus `tr prod M` counts the proper occupancy words satisfying the local
top and higher-entry conditions, together with two types of cyclic fake
paths.

For a proper word, the `B` subsystem exists exactly when every gap has
width one and every run passes its top condition only through the feed:
`pi=0` and `pe=0`.  These are precisely the ungrounded feed cycles excluded
by the least-fixed-point semantics.  The `C` subsystem has no transition
through a hole, so it contributes no proper-word path.

For the full occupancy word, `fv` is invariant because no run boundary is
seen.  Its `M` paths split disjointly into the artificial `fv=1` paths
counted by `B` and the artificial `fv=0` paths counted by `C`; subtraction
removes all of them.  The correction `[S nonempty]x^m` restores the genuine
full-cycle configuration from Section 5.  For the empty word, the unique
`H(>=2)` loop in `M` contributes one and neither correction contributes.

Therefore, for every binary door word, the exact ladder-good polynomial is

```text
tr prod M - tr prod B - tr prod C + [S nonempty]x^m.
```

This is a combinatorial proof of the formula, not an extrapolation from the
recorded `m<=9` regression.

## 7. Reflection

Door reflection `S -> -S` reverses the shifted binary door word up to a
cyclic rotation.  Traces ignore the rotation.  The exact
characteristic-zero theorem in
`2026-07-29-065409-delta2-exact-characteristic-zero-trace-reversal.md`
proves reversal invariance of each `M`, `B`, and `C` trace over `Z[x]`.
The full-cycle correction is visibly reflection invariant.  Hence the
exact ladder-good polynomial is reflection invariant for every `m,S`.

## Canonical implications

- Claim 32 upgrades from a conditional package to a proved/agent all-`m`
  theorem for the complete family `Delta={2,m-1}`.
- In Problem B, the first genuinely killing single-difference class is
  closed exactly; the remaining open scope consists of the other allowed
  difference classes and their unions.
- The correct reusable mechanism is: two-wall progression calculus, clean
  feed with least-fixed-point grounding, exact cyclic correction sectors,
  and trace-quotient reversal.
