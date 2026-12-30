# Variable-rank relation-socle incidence and the P1214 fixed dual

Date: 2026-07-29T19:19:13+09:00

Agent: codex

Status: proved/agent (variable-rank theorem and fixed-dual corollary);
verified-computationally (`GF(2)` P1214 homogeneous orbit 9)

## Outcome

Constancy of

```text
W_x = RI_x + I_xR
```

is not needed to detect a minimal-relation socle block in a filtered family.
There is an exact variable-rank formula for the entire block. A particularly
cheap corollary uses one fixed dual functional to prove that a chosen relation
stays nonzero modulo every `W_x`.

The fixed-dual corollary closes homogeneous orbit 9 of

```text
D31-S046-(4,2)-P1214
```

before enumerating its `2^24` raw tails. This is the orbit on which the live
exact runner had reached a `65,536`-representative census. The closure is
profile-mismatch or infinite global dimension; it does not by itself close
the whole P1214 profile.

## Exact variable-rank block theorem

Fix an endpoint block and one module side at one specialization `x`. Work in
the truncated path space through the Loewy cutoff. Let

```text
S_x : E -> Z,       im S_x = W_x,
T_x : U -> Z,
```

where the columns of `T_x`, together with `im S_x`, span the relevant
minimal-relation quotient. Let `L_x` be the arrow-annihilation channel map
modulo `I_x`, and put

```text
B_x = L_x S_x,       A_x = L_x T_x.
```

Define

```text
K_D(x) = {u in U : T_x u in im S_x},
K_A(x) = {u in U : A_x u in im B_x}.
```

Then `K_D(x) subseteq K_A(x)`, and the relation-socle space in this block is
canonically

```text
K_A(x)/K_D(x).
```

In particular, its dimension is

```text
delta(x)
 = rank[S_x T_x] - rank S_x
   - rank[B_x A_x] + rank B_x.                 (1)
```

Thus a nonzero relation-socle block exists exactly when `delta(x)>0`; every
rank in (1) may vary with `x`.

Indeed, the image of `T_x` in `Z/im S_x` has dimension
`rank[S_x T_x]-rank S_x`. Its image under the induced channel map into
`H/im B_x` has dimension `rank[B_x A_x]-rank B_x`. The kernel of this
induced map consists exactly of nonzero minimal-relation classes admitting
an arrow-annihilated representative. Subtracting the dimensions proves (1).

Equivalently, a block exists exactly when there are `u,mu,y` such that

```text
A_x u + B_x mu = 0,
y S_x = 0,
y T_x u = 1.                                  (2)
```

The first equation permits a radical-multiple adjustment of the defining
representative. The last two say that its adjusted class is nonzero modulo
`W_x`. This dual formulation is characteristic-free.

## Fixed coefficient-dual corollary

Suppose the rows spanning `W_x` form an affine family

```text
w_a(x) = w_(a,0) + sum_s x_s w_(a,s).
```

Let `r` be a fixed defining relation. If one linear functional `lambda`
satisfies

```text
lambda(w_(a,s)) = 0       for every a,s,
lambda(r) != 0,
```

then `r` is nonzero modulo `W_x` for every specialization, regardless of
`rank W_x`. After scaling, take `lambda(r)=1`. If the exact ideal-flatness
equations also force every arrow-annihilation channel of `r` into `I_x`,
then Claim 41 gives the corresponding simple summand in a second syzygy at
every flat specialization.

For the rank-two finite-global-dimension setting, Claim 43 forbids even one
such summand. Therefore the complete raw family is profile-mismatched or has
infinite global dimension. The binary implementation searches for `lambda`
in one endpoint-and-degree block by testing whether `r` lies outside the
coefficient span of all constant and tail-effect rows of `W_x`.

## Exact P1214 orbit-9 certificate

Use left-to-right path multiplication and number the 24 Boolean tail
coordinates `x_0,...,x_23`. The terminal-flat locus is the 16-dimensional
linear space

```text
x_1=x_2=x_6=x_9=x_10=x_13=x_14=0,
x_3+x_22=0.
```

It has exactly `65,536` points. The affine ideal chart has `3,759` rows and
rank `1,577`.

The radical-multiple family through degree seven has `13,512` rows and
homogeneous rank `4,636`. Its rank equations are the eight flatness equations
and the additional equation

```text
x_23=0.
```

Thus the flat tail `x=2^23` gives

```text
rank W_0       = 4636,
rank W_(2^23)  = 4637.
```

This is an explicit reason the former global constant-rank gate misses the
family. The degree-six relation selected by the naive rank transfer also
becomes zero modulo `W_(2^23)`, so simply deleting that gate would be
unsound.

Instead take the fixed degree-four start-1 relation

```text
r = (0,0,1,3)_1,
```

encoded by the component `(start,degree,bits)=(1,4,128)`. In the
64-dimensional degree-four start-1 block, the `82` nonzero constant/effect
vectors of all `W_x` rows span a 59-dimensional space. The coordinate
functional

```text
lambda = 128
```

annihilates that span and satisfies `lambda(r)=1`. The four right
annihilation channels of `r` reduce identically to zero in the universal
ideal chart. Hence `[r]` is a nonzero right self-socle class for every flat
tail.

The maintained certificate therefore closes all `2^24=16,777,216` raw
assignments before the flat-tail census. The exact disjunction is:

```text
the tail does not realize the prescribed radical profile,
or its algebra has infinite global dimension.
```

## Verification and implementation

The maintained implementation is
[`filtered_family.py`](../../../lib/cartan_rank_two/filtered_family.py). Its
P1214 regression reconstructs the exact orbit, forbids entry into the tail
census, and re-audits the compact closure.

The one-off verifier reconstructs the flatness and radical-multiple charts,
checks the rank-varying flat tail, verifies the fixed functional against
every coefficient row, and regenerates the maintained certificate:

```text
uv run python \
  experiments/cartan-determinant-counterexample/verify_p1214_fixed_dual_family.py \
  --output data/cartan-determinant-counterexample/p1214-fixed-dual-family.json
```

The successful run used Python `3.12.11`, Z3 `5.0.0`, exact binary linear
algebra in `lib.cartan_rank_two`, and no QPA call.

## Further exact route

Formula (1) gives the full family criterion even when no fixed functional
works. Over a Boolean flat locus, a bad tail has `delta(x)=0` in every
endpoint/module-side block. One exact SAT formulation enumerates the nonzero
vectors in the small relation spaces `U`, not the tail cube, and uses the two
alternatives

```text
T_x u in im S_x,
A_x u notin im B_x.
```

Orbit 9 has only `254` such nonzero relation vectors across both module sides.
The fixed dual already closes it, so this larger exact construction is left
for later families such as P1214 orbit 10.

## Canonical implications

- Extend Claim 41 by the exact variable-rank dimension formula and its fixed
  coefficient-dual family corollary.
- Insert the fixed-dual candidate gate into the filtered-family screen.
- Record P1214 orbit 9 as a complete binary full-family closure, without
  advancing the certified dimension-30 frontier or claiming the whole P1214
  profile closed.
