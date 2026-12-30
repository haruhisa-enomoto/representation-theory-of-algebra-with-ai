# Shelling rank guards and composition-factor capacity

Date: 2026-08-21T22:47:49+09:00
Agent: Codex (GPT-5)

## Outcome

The right-approximation factor in the Fac-cover curvature has a direct exact
meaning.  If `C=R union {X}` is a quotient-closed cover and `Y_X -> X` is the
minimal right `R`-approximation, then

```text
q_X=1-|Y_X|_oplus.
```

Consequently `q_X<=0` supplies a short exact composition-vector relation and
deleting `X` cannot lower the span of the remaining composition vectors.
Only a cover with `q_X=1` can lose a `K_0(A)` direction.

The tempting strengthening that every zero-curvature cover preserves this
span is false: zero-curvature rank drops occur abundantly and have precisely
`(q_X,p_X)=(1,0)`.  Nor is full rank of the positive-curvature composition
vectors automatic for a nonnegative shelling.  An exact nonnegative shelling
of `D5_quot_1` has positive support of rank four although `rank(A)=5`.

What survives all current diagnostics is a weaker and numerically exact
target.  Give a positive-curvature object `X` capacity
`c_X=q_Xp_X` and join it to every simple occurring in `[X]`.  Every selected
nonnegative shelling in the 75-algebra corpus admits a capacitated matching of
all simples, including the five cases where matching through the standard
label vectors fails.  The deliberately rank-deficient `D5_quot_1` shelling
also admits this composition-factor matching.  Such a matching immediately
gives `chi(mod A)=sum_X c_X>=rank(A)` and therefore isolates the correct
rank-transport statement to seek together with existence of a nonnegative
shelling.

## 1. The exact right-approximation factor

Use Claim 18's notation.  Since `R` is quotient-closed, it is right rejective
in `C`.  Let

```text
f_X:Y_X -> X
```

be the minimal right `R`-approximation.  Cosemisimplicity of the one-object
quotient makes `f_X` monic.  If `y_X` is the vector of indecomposable
multiplicities of `Y_X`, the approximation property gives

```text
H_R y_X=h_RX.
```

Thus Claim 18's left curvature coordinate is

```text
q_X=1-1_R^T H_R^(-1)h_RX
   =1-1_R^T y_X
   =1-|Y_X|_oplus.                                      (1.1)
```

In particular `q_X` is an integer at most one.  If `q_X<=0`, then `Y_X` is
nonzero.  Its cokernel `Z_X` is a proper quotient of `X`; quotient closure and
length imply that every indecomposable summand of `Z_X` belongs to `R`.
Therefore

```text
0 -> Y_X -> X -> Z_X -> 0,
[X]=[Y_X]+[Z_X] in K_0(A),                              (1.2)
```

and `[X]` lies in the span of the composition vectors of `R`.  Hence

```text
rank span[C]-rank span[R] can be nonzero only if q_X=1.  (1.3)
```

There is no analogous one-step conclusion from `p_X=0`: `p_X` is the signed
Euler sum of a generally longer left resolution, not the number of summands
of a monic approximation.

## 2. False local rank strengthening

It was natural to hope that `q_Xp_X=0` would imply `[X] in span[R]`.  An
exhaustive traversal of all quotient-closed subcategories and all their
extreme covers refutes this in three controls:

```text
case                       closed sets   zero-curvature rank drops
D5_quot_1                         576                            256
onepoint_D4_S1                   1920                            280
reject_insert_three_arm          4800                            656
```

Every such rank drop is forced by (1.3) to have `q_X=1`, and zero curvature
then gives `p_X=0`.  A smallest displayed `D5_quot_1` instance is the closed
set on AR vertices `(5,6,7,8)`: removing vertex `8`, whose composition vector
is `(1,0,0,1,0)`, lowers rank by one while `(q_8,p_8)=(1,0)`.

The same phenomenon occurs along an otherwise nonnegative complete shelling,
so it is not removable by imposing local sign coherence.  In the selected
`D5_quot_1` shelling, vertices `3,6,7,8` all have zero curvature and each
causes a one-step rank drop.  Earlier positive-curvature objects transport
the missing directions nonlocally.

## 3. Full-rank positive support is not invariant

The first nonnegative shelling returned in every one of the 75 corpus cases
had full-rank positive-curvature composition vectors.  This suggested an
automatic spanning theorem, but an exhaustive adversarial search through
nonnegative shellings of `D5_quot_1` found

```text
order = [3,4,0,1,2,10,12,11,13,6,7,8,5,9],
curvatures = [0,1,2,0,0,0,0,1,0,0,0,0,1,1].
```

The five positive objects and their capacities/composition vectors are

```text
4   1   (0,0,0,0,1)
0   2   (1,1,1,1,0)
11  1   (1,1,1,0,0)
5   1   (1,0,0,0,0)
9   1   (0,0,0,1,0).
```

Their row rank is only four.  Thus a proof should not demand that the
positive objects span `K_0(A)` or that their vectors contain a basis.

## 4. The surviving Hall-capacity target

For a nonnegative full shelling, form a bipartite graph whose left vertices
are the simples and whose right vertex `X` has `c_X=q_Xp_X` identical slots.
Join a simple `S` to all slots of `X` when `[X:S]>0`.  A matching of every
simple gives

```text
rank(A)<=sum_X c_X=chi(mod A).                          (4.1)
```

Equivalently, Hall's condition is

```text
sum_{X: supp(X) intersects T} c_X >= |T|               (4.2)
```

for every set `T` of simples.

This matching succeeded for the first nonnegative shelling in all 75 GF(2)
QPA controls.  By contrast, the more rigid matching using supports of the
standard-label vectors `s^S=U^T e_(P(S))` failed in exactly

```text
D5_quot_1, D6_quot_01, D6_quot_11, E6_quot_11,
onepoint_D4_S0.
```

The rank-deficient shelling in Section 3 still satisfies (4.2): the
capacity-two object `0` receives simples two and three, while vertices
`4,11,5,9` receive the remaining labels.  Composition-factor capacity is
therefore strictly more robust than either standard-support matching or
linear independence.

This remains finite diagnostic evidence, not a claim that (4.2) follows from
sign coherence alone.  The exact live theorem is the joint existence of a
Fac-shelling with nonnegative curvature and Hall capacity (4.2).  Adjacent
extreme exchanges from Claim 18 can alter both curvature allocation and
composition support, so the two conditions should be constructed together.

## 5. Two further blocked shortcuts

The direct surplus pairings

```text
(1-d)^T H^(-1)1,              1^T H^(-1)(1-d)
```

also telescope along Fac-shellings, but exhaustive searches found no shelling
with all their local increments nonnegative in either `onepoint_D4_S1` or
`reject_insert_three_arm`.  Thus one cannot prove the surplus directly by
changing one unit weight to `1-d`; the two unit-curvature coordinates and
rank-label transport are essential.

The exploratory program is

```text
.research-scratch/magnitude-module-categories/factor-curvature-pairing.py
```

with `--fac-closed-audit`, `--fac-span-counterexample`, `--fac-census`, and
the two surplus objectives.  The repository QPA preflight passed at port
commit `d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`; actual module categories
were knitted without a cap over `GF(2)`.  Python was 3.12.11 and SymPy was
1.14.0.  These scratch computations are discriminating diagnostics only.

## Canonical implications

- Add (1.1)--(1.3) as the exact right-approximation/rank guard for every
  Fac-cover.
- Replace positive-support spanning and standard-label matching by the weaker
  composition-factor Hall-capacity target.
- Record that zero-curvature rank preservation and direct surplus-positive
  shellings are false, so they are not retried after compaction.
