Date: 2026-07-13 08:35 JST
Agent: codex
Type: correction

# Independent audit of the bottom-rank-five `v=3,m=4` loop boundary

## Verdict

I independently reconstructed the structural arguments in
`2026-07-13-0825-codex-bottom-rank5-v3m4-loop-boundary.md`.  The arrow-ideal
reduction, the proof that `T` is an arrow ideal, the loop-square-zero lemma,
and the two-live-path representation-infinite certificate are correct.

The computational conclusion also survives, but the original verifier needed
one real mechanical correction.  Its S-side joint-map builder put all basis
maps in `Hom(y,z)` into the same coordinate block instead of giving each map
an independent copy of `z`.  I repaired that stacking, added full iterative
closure cross-checks and fixed expected-output assertions, and reran the exact
command.  The four direct and four opposite tuples are unchanged:

```text
all-dead fork:       (indecs, core Q, core S, f5 Q, f5 S)=(11,4,4,6,6),
one-live fork:                                      =(17,4,4,4,4),
through-tail:                                       =(17,4,4,4,4),
merge:                                              =(15,4,4,5,5).
```

Thus the corrected artifacts certify exactly the stated `GF(2)` scope.  They
do not supply a field-free residual calculation, an exhaustion of the
`v=3,m=4` gate, or the universal bottom-rank-five theorem.

There is also one harmless wording repair in the source note: for a loop
`x:i->i`, one should say that `xB` is **contained in the proper submodule**
`P_iJ` of `P_i`, not necessarily that `xB` is a proper submodule of `P_iJ`.
Only the former statement is used.

## 1. Arrow ideals and the radical of `T`

Let `J=rad B`.  First, a basic representation-finite algebra over an
algebraically closed field has at most one Gabriel arrow with any fixed
ordered endpoints.  If the corresponding component of `J/J^2` had
dimension at least two, a quotient supported on those endpoints would have
a projective line of pairwise nonisomorphic nonsplit length-two extensions.
For equal endpoints this is the analogous two-loop radical-square-zero
quotient.  A quotient of a representation-finite algebra is
representation-finite, giving a contradiction.

For a Gabriel arrow `alpha:i->j`, right multiplication gives

```text
alpha B / alpha J = k alpha isomorphic to S_j.            (1.1)
```

Indeed `alpha J` is contained in `J^2`, whereas `alpha` is nonzero modulo
`J^2`.  Hence `alpha B` has simple top, is indecomposable, and is a
torsionless module.  Under the hypothesis

```text
ind Sub(proj B)={P_1,P_2,P_3,T},                          (1.2)
```

this proves `alpha B` is either `P_j` or `T`.  If it is `P_j`, the inclusion
`alpha B` in `P_iJ` gives

```text
length P_j < length P_i.                                 (1.3)
```

Finally `rad T` is a submodule of a projective and hence torsionless.  Every
indecomposable summand is therefore one of the four objects in (1.2).  A
summand isomorphic to `T` would imply

```text
length T <= length(rad T) < length T,
```

so every summand is projective.  This independently proves `rad T` is
projective.

## 2. Why `T` must occur as an arrow ideal

Assume every Gabriel-arrow ideal is projective.  The strict length descent
(1.3) rules out an oriented cycle, so the Gabriel quiver is acyclic.  It also
has no multiple arrows by Section 1.

In an acyclic quiver on three vertices, every path of length at least two has
length exactly two and uses the unique remaining vertex.  Thus there is at
most one path of length at least two with fixed endpoints.  An admissible
relation can be decomposed by its endpoint idempotents; since there are no
parallel long paths to cancel, any nonzero relation would kill a length-two
path `alpha beta`.

But projectivity of `alpha B` makes the multiplication map

```text
P_j=e_jB -> alpha B,       u |-> alpha u
```

an isomorphism: it is a surjection between indecomposable projectives with
the same simple top.  It therefore cannot kill the nonzero path beginning
with `beta`.  Hence the admissible ideal is zero and `B=kQ`.

Connectedness leaves two underlying simple graphs.  For `A_3`, the path
algebra is hereditary, so all torsionless modules are projective and the
core has size three, not four.  For the triangle, the hereditary path algebra
has affine underlying graph and is representation-infinite.  Both are
contradictions.  Therefore some arrow ideal is `T`; in particular `top T`
is simple.  Since isomorphic modules have the same simple top, every
nonprojective arrow ideal has the same target vertex.

## 3. Loops and the square-zero conclusion

Let `x:i->i` be a loop.  Since

```text
xB is contained in P_iJ,       P_iJ is properly contained in P_i,
```

we have `length(xB)<length(P_i)`.  On the other hand `top(xB)=S_i`, so if
`xB` were projective it would be `P_i`, a contradiction.  Thus

```text
xB=T.                                                     (3.1)
```

A loop at another vertex would also generate `T` but would give it a
different simple top, so there is at most one loop vertex.

Suppose `x^2` were nonzero.  The same calculation as (1.1) shows that
`x^2B` is an indecomposable torsionless module with top `S_i`.  It is a
proper submodule of `xB`, so it is not isomorphic to `T`.  It is not
projective either: its simple top would force it to be `P_i`, whereas

```text
length P_i > length(xB) > length(x^2B).
```

It would therefore be a fifth indecomposable torsionless module, contrary to
(1.2).  Hence `x^2=0`.

## 4. The two-live-path family

For the pure fork with arrows

```text
x:0->0,       a:0->1,       b:0->2,
```

the only length-two paths are `x^2,xa,xb`.  Section 3 kills `x^2`.  If both
`xa` and `xb` survive, endpoint decomposition of the admissible ideal rules
out a relation between them, so the algebra has exactly the relation
`x^2=0`.

For `lambda in k`, take the left representation

```text
V_0=k^2=<u,v>,       V_1=V_2=k,
x(v)=u, x(u)=0,
a(u)=1, a(v)=0,
b(u)=1, b(v)=lambda.                                    (4.1)
```

Both `xa` and `xb` act nontrivially.  An endomorphism at vertex zero which
commutes with `x` has matrix

```text
[ c d ]
[ 0 c ].
```

The `a` equation forces `d=0` and the scalar at vertex one to be `c`; the
`b` equation forces the scalar at vertex two to be `c`.  Thus the
endomorphism ring is `k`, so (4.1) is indecomposable.  For an isomorphism
from the parameter `lambda` to the parameter `mu`, the same equations give
`d=0`, `c!=0`, and

```text
c lambda = c mu.
```

Therefore `lambda=mu`.  An algebraically closed field is infinite, so these
are infinitely many pairwise nonisomorphic indecomposables.  A
representation-finite pure fork can consequently have at most one live
loop-exit path.

## 5. Corrected direct-sum-safe computation

The QPA oracle emits a basis of every `Hom(X,Y)` as image rows over `GF(2)`.
The Q core is computed by

```text
y in K_Q  iff  sum_(I injective) im Hom(I,y) = y,         (5.1)
```

and the S core by

```text
y in K_S  iff  intersection_(P projective, f:y->P) ker f=0.  (5.2)
```

For (5.2), the rows of every basis map `y->P` must occupy a separate copy of
the target coordinate space.  The original `stacked_rows` advanced its
column offset only after all maps to a fixed target, so their entries were
combined in one block.  The corrected code advances the offset after each
map.  It also now checks:

1. every emitted Hom block has the expected row divisibility;
2. metadata and the three projective/injective boundary objects are present;
3. (5.1) and (5.2) agree with full iterative Q/S closure from the respective
   boundary seeds;
4. each trace/joint-kernel singleton test agrees with full iterative closure;
5. the exact `(indecs,core Q,core S,f5 Q,f5 S)` tuple is the expected one for
   both the direct presentation and its opposite; and
6. the two opposite-duality cross-equalities hold.

I reran

```bash
bash tools/uv-run python experiments/op-invariance/bottom_rank5_v3m4_loop_residual_control.py
```

to exit code zero.  The regenerated paired files are

```text
data/op-invariance/bottom_rank5_v3m4_loop_residual_control.json
results/op-invariance/bottom_rank5_v3m4_loop_residual_control.md.
```

The JSON records all core and addable indices.  In each of the eight runs the
S core has three projectives and one nonprojective torsionless module.  The
asserted direct/opposite tuples are precisely those displayed in the verdict.
Since traces and joint kernels encode maps from or to arbitrary finite direct
sums, this is not the forbidden single-module quotient/submodule test.

## 6. Scope guard

The source note is careful about its logical endpoint:

- Section 0 says the gate has not been classified into the proved OP classes.
- Section 5 labels the residual equalities as `GF(2)` computations and denies
  a field-free conclusion.
- Section 6 separately lists presentation exhaustion and field-free fringe
  calculations as missing.
- Its final paragraph explicitly says the universal bottom-rank-five theorem
  remains open.

The phrase “complete loop-with-two-exits boundary” concerns only the pure
three-arrow fork: zero live paths is radical-square-zero, one is the named
residual up to exchanging exits, and two is representation-infinite.  It is
not an exhaustion of all three-vertex presentations.  No rank-five theorem
is implicit in the note.

## Proposed ledger changes

None without owner instruction.  Preserve the structural lemmas as
independently reproved and the computational claims as verified over `GF(2)`
after the joint-map stacking correction and expected-output hardening.  Keep
the universal bottom-rank-five coefficient and the `v=3,m=4` exhaustion open.
