Date: 2026-07-13 09:01 JST
Agent: codex
Type: correction

# Audit and repair of the at-most-two-branch OP assembly: the zero-through adjacent contact

## 0. Verdict

The class theorem in
`2026-07-13-0853-codex-at-most-two-branch-op-theorem.md` is correct after
adding one omitted boundary row to its proof.

The gap is in Sections 2 and 6 of that note.  If

```text
b_1=tau(b_2),                                               (0.1)
```

the adjacent-pruning theorem of the 08:20 note assumes that the number `h`
of matched through rails is positive.  The 08:53 assembly nevertheless
passes directly from that theorem to

```text
h=1 or h=3.                                                 (0.2)
```

It omits `h=0`.  This row is not vacuous, and it is not covered literally
by the disjoint-packet argument: the two fans share the nonwall vertex
`b_1=tau(b_2)` even though no sigma rail meets both fans.

The missing row has an exact normalized factorization.  On Q allocate the
common vertex to the first one-branch packet; on S allocate it to the second.
The other packet is independent of that selection bit because all its arms
already lie on the appropriate wall.  Thus the two normalized one-branch
tensors multiply, and the class theorem follows exactly as claimed.

All other rows of the 08:53 assembly pass the requested audit: after this
repair the reduced-core list is exhaustive, every packet receives the
hypotheses used in its proof, sigma completion has the required free
coordinates and equal wall counts, and the algebraically closed AR passage
supplies exact unvalued incidence, full coverage, CBHR, A5, and the stated
branch count.

## 1. Corrected reduced-core exhaustion

For two branching meshes, the four interaction rows in equation (2.2) of
the 08:53 note must be read with one additional degenerate contact:

```text
(i)    genuinely separated packets;
(ii)   common projective-injective wall roots;
(iii)  one reciprocal overlapping rail;
(iv)   one or more uniformly ordered serial rails;
(v)    zero-through adjacent contact:
       b_1=tau(b_2), but no sigma rail meets both fans.   (1.1)
```

Equivalently, row `(v)` may be called the `h=0` degeneration of the adjacent
serial topology, but it must not be passed to the `h>=1` A5 pruning theorem.

The reduced-core proof still excludes every other interaction.  Shared
arms are PI.  Reciprocal overlap cannot coexist with a shared arm or serial
rail by CBHR and acyclicity.  Nonzero serial rails have one uniform order.
If there is no shared arm, reciprocal overlap, or common sigma rail, the
packets are genuinely disjoint unless an endpoint is identified with the
next translation source; that last identification is exactly `(v)`.
Acyclicity excludes simultaneous contacts in both orders.  Hence `(1.1)` is
the corrected exhaustion.

## 2. Exact structure of the omitted row

Write

```text
b=b_1=tau(b_2),
a=tau(b),                 c=b_2,
N=pred(b),                M=pred(c).                      (2.1)
```

The matched-rail bijection in the 08:20 note is

```text
pred(c)-P  -> pred(b)-I,             y |-> tau(y).        (2.2)
```

Therefore `h=0` is exactly

```text
N subset I,                       M subset P.              (2.3)
```

Both sets have at least two elements because both displayed meshes branch.
The common vertex `b` is nonprojective because `tau(b)=a`, and
noninjective because `tau(c)=b`; it is not an inert wall variable.

Let `L_(j,Q),L_(j,S)` be the complete central tensors of the normalized
one-branch theorem for fan `j`, and let `q_(j,Q),q_(j,S)` be their central
wall counts.  That theorem proves coefficientwise

```text
L_(j,Q)/r^q_(j,Q)=L_(j,S)/r^q_(j,S),          j=1,2.      (2.4)
```

For fan 1, condition `N subset I` says that there are no P-only or neither
arms.  In one-branch notation its terminal flag is

```text
f_1=1_(b in I)=0,                    p_1=n_1=0.           (2.5)
```

For fan 2, condition `M subset P` says that there are no I-only or neither
arms.  Its source flag is

```text
e_2=1_(b in P)=0,                    i_2=n_2=0.           (2.6)
```

Thus `(2.5)`--`(2.6)` are precisely the boundary rows allowed by the
one-branch identity; no full-coverage hypothesis for an isolated packet is
being inserted.

## 3. Factorization with the common nonwall vertex counted once

On Q, the first packet contains the selection variable `b` as its branching
endpoint.  The second packet does not contain `b` in its central Q tensor,
because `e_2=0`.  This omission is exact, not formal: by `(2.3)` every arm
of the second fan is projective, so the branch test and every distinguished
successor retest reach a selected arm immediately and never inspect the
selection bit of its translation source `b`.

Consequently the Q central Boolean system is the product

```text
C_Q=L_(1,Q)L_(2,Q),                                      (3.1)
```

with the common vertex counted exactly once, in `L_(1,Q)`.

On S the roles reverse.  The first packet has `f_1=0`, so its central S
tensor does not contain `b`.  In the reversed second packet, the original
translation source `b` is its branching endpoint and is counted there.
Because every first-fan arm lies in the old injective wall, the first reverse
packet does not inspect that bit.  Hence

```text
C_S=L_(1,S)L_(2,S),                                      (3.2)
```

again with `b` counted exactly once.

There is no shared-wall correction: `b` is neither projective nor injective,
and acyclicity excludes a common arm in this adjacent zero-through row.
All central wall roots of the two packets are therefore disjoint.  After
the ordinary singleton sigma strings are removed, the complete polynomials
have the same form as the separated assembly,

```text
F_Q=K r^(|P|-q_(1,Q)-q_(2,Q)-k) C_Q,
F_S=K r^(|I|-q_(1,S)-q_(2,S)-k) C_S,                     (3.3)
```

where `K` is the common product of positive rooted-star factors and `k` its
number of roots.  Multiplying the two identities `(2.4)` and using

```text
|P|=|I|                                                   (3.4)
```

proves `F_Q=F_S`.  This closes the omitted `h=0` row without A5.

Arbitrary finite singleton continuations at the outer packet boundaries are
already included in `K` by the normalized one-branch sigma-string argument.
At the common vertex there is no further ordinary string to normalize:
incoming nonlinear data belong to fan 1, outgoing fan arrows of fan 2 have
projective targets on Q, and the reverse statement holds on S.

## 4. The omitted row is nonvacuous under all theorem hypotheses

Here is an exact eleven-vertex control.  Use

```text
p_i -> a -> x_i -> b -> y_j -> c -> s_j,       i,j in {1,2},

tau(x_i)=p_i,        tau(b)=a,
tau(c)=b,            tau(s_j)=y_j.                        (4.1)
```

Thus

```text
pred(b)={x_1,x_2} subset I,
pred(c)={y_1,y_2} subset P,                              (4.2)
```

and there is no matched through rail.  The arrows in `(4.1)` mean all
forced fan arrows for every `i,j`, not only paths with `i=j`.

It is finite, acyclic, exact, multiplicity-free, has no transitive triangle,
and has exactly the two displayed branching meshes.  The positive function

```text
f(p_i)=2,       f(a)=5,       f(x_i)=3,
f(b)=1,         f(y_j)=3,     f(c)=5,       f(s_j)=2      (4.3)
```

satisfies both mesh equalities and all strict wall inequalities:

```text
2+3=5,               5+1=3+3,
1+5=3+3,             3+2=5,
5>2+2,               3>1,
3>1,                 5>2+2.                              (4.4)
```

For the full Q ladder, each `x_i` reaches the projective `a`; the two
selected `x_i` cover `b`; each `y_j` is already projective; and a successor
`s_j` reaches the other selected `y` after its own translate cancels.  The
reverse statements prove full S coverage.  Hence the missing row cannot be
discarded as unrealizable by A5 or coverage.

## 5. Audit of the remaining assembly and AR passage

With Section 3 inserted between Sections 5 and 6 of the 08:53 proof, the
packet coverage is complete:

```text
separated/shared:       normalized one-branch product and affine PI coupling;
reciprocal:             A5 classification plus the symmetric 2x2 kernel;
remote serial:          full coverage gives the opposite wall cuts;
adjacent h=0:           the allocation factorization above;
adjacent h>=1:          A5 gives h=1 or h=3, followed by the proved packets.
```

The sigma-completion step is used only where its free-coordinate hypothesis
was checked: the adjacent and reciprocal wall-completed Boolean formulas
factor the promoted coordinates by `r`, and their central Q/S wall counts
agree.  The 12:20 correction removes any assumption that the first external
middle is already a wall.

For the algebra passage over an algebraically closed field, the AR quiver is
an exact unvalued translation quiver and the multiplicity-free hypothesis
identifies decomposable almost-split middles with branching meshes.  The
dimension function is mesh-additive.  At a projective `P`, the incoming
almost-split boundary is `rad P -> P`, so

```text
sum_(X->P) dim X=dim rad P<dim P;
```

dually the successors of an injective `I` sum to `dim(I/soc I)<dim I`.
Thus A5 is supplied.  Full coverage is the factor-ladder form of the empty
quotient- and submodule-closed subcategory.  CBHR excludes transitive
triangles for every representation-finite artin algebra.  Finally the
factor-ladder characterization is direct-sum safe, so reversal equality is
exactly graded OP.  Disconnected components multiply.

Therefore the corrected Two-branch TQ theorem and Two-branch AR theorem of
the 08:53 note pass the audit.  General OP remains open.

## Proposed ledger changes

None without owner instruction.  Always cite this correction with
`2026-07-13-0853-codex-at-most-two-branch-op-theorem.md`; the theorem remains
`proved/agent`, now with the `h=0` adjacent allocation included explicitly.
