# Affine defining relations close P1214 orbit 10

Date: 2026-07-29T19:52:06+09:00

Agent: codex

Status: proved/agent (family criterion); verified-computationally (`GF(2)`
P1214 homogeneous orbit 10)

## Outcome

The exact filtered-family relation-socle criterion does not require the
selected defining relation to be tail-independent. Keeping the defining
relation itself as an affine row template closes homogeneous orbit 10 of

```text
D31-S046-(4,2)-P1214
```

before enumerating its `2^24` raw tails or its `131,072` terminal-flat tails.
The former implementation missed the family only because it discarded every
relation carrying a filtered tail.

## Affine family criterion

Let `x` range over a polynomial filtered-tail chart. Suppose the exact ideal
family through degree `L-1` has a degree-upper-triangular unit-pivot chart.
Its residual entries cut out the flat locus. Construct

```text
W_x=RI_x+I_xR
```

through degree `L` and a second unit-pivot chart. Suppose its residual entries
vanish on the ideal-flat locus, so this chart spans `W_x` there.

Let one defining relation be the affine vector

```text
r(x)=r_0+sum_s x_s r_s.
```

Reduce the full affine vector, not just `r_0`, modulo the `W` chart. If one
residual coordinate is the constant polynomial one, then

```text
r(x) notin W_x
```

at every flat specialization. Next form every right or left
arrow-annihilation channel of the same affine relation and reduce those
affine channel vectors modulo the ideal chart. If the ideal-flatness
equations force all resulting coordinate polynomials to vanish, Claim 41
gives a nonzero relation-socle block at every flat specialization.

In the rank-two finite-global-dimension setting, Claim 43 forbids even one
simple summand in a second syzygy. Hence the entire raw family satisfies the
exact disjunction

```text
profile mismatch or infinite global dimension.
```

This is a direct constant-rank corollary of Claim 41's general pointwise rank
formula. It is completion-safe: failure to find such a relation says nothing
mathematical and falls through to the exact tail census.

## Exact orbit-10 calculation

Number the 24 Boolean tail coordinates `x_0,...,x_23`. The exact flatness
locus is

```text
x_1=x_5=x_9=x_10=x_14=x_15=x_23=0,
```

so it has `2^17=131,072` points. The ideal chart has `3,758` row templates
and rank `1,577`. The `RI+IR` chart through degree seven has `13,506` row
templates, homogeneous rank `4,637`, and exactly the same seven residual
equations. Thus its rank is constant on the flat locus.

The unique degree-three start-zero defining relation is

```text
c(x)
 =(start,degree,bits) (0,3,2048)
 +x_22 (0,5,4398046511104)
 +x_23 (0,5,1099511627776).
```

Its residue modulo the `RI+IR` chart has a coordinate identically equal to
one. On the right it has eight annihilation channels. Seven reduce
identically to zero modulo the ideal chart; the sole nonzero residue is

```text
x_23
```

at one quotient coordinate. Since `x_23=0` is an exact flatness equation,
every flat specialization has the right relation-socle block

```text
syzygy simple 0  ->  summand simple 1
```

of rank one.

There is also a rank-independent minimality check. In the 32-dimensional
degree-three start-zero block, the 32 nonzero constant/effect projections of
all `RI+IR` rows span rank 26. The coordinate functional `2048` annihilates
that span and takes value one on `c(x)`; its degree-five tail terms lie
outside this block. Thus `c(x)` is nonzero modulo `RI+IR` even without using
the constant-rank transfer.

## Independent specialized checks

The exact full relation-socle algorithm was run at two flat tails:

```text
x=0,
x=2^22.
```

Both return the right `0->1` block with recurrence rank one. Their witnesses
are respectively

```text
(0,3,2048)
```

and

```text
(0,3,2048)+(0,5,4398046511104),
```

which confirms that the affine relation, endpoint conventions, and Loewy
cutoff are assembled correctly.

## Implementation and verification

The maintained implementation is
[`filtered_family.py`](../../../lib/cartan_rank_two/filtered_family.py). Its
candidate schema now records the leading components and slot-indexed affine
tail components separately; the generic relation-socle certificate therefore
does not misreport the leading term alone as the specialized relation.

The one-off verifier reconstructs both polynomial charts, checks their exact
equations and ranks, verifies the independent leading-block functional,
regenerates the maintained family certificate, and performs the two
specialized full checks:

```text
uv run python \
  experiments/cartan-determinant-counterexample/verify_p1214_affine_relation_family.py \
  --output data/cartan-determinant-counterexample/p1214-affine-relation-family.json
```

The successful run used Python `3.12.11`, Z3 `5.0.0`, exact binary linear
algebra in `lib.cartan_rank_two`, and no QPA call. The human-readable
computation record is
[`p1214-affine-relation-family.md`](../../../results/cartan-determinant-counterexample/p1214-affine-relation-family.md).

## Further exact route

The affine single-relation test is strictly cheaper than the general
variable-rank formula and should run first. If no affine defining relation is
uniformly minimal and annihilated, the next exact continuation remains Claim
41's block formula or its Boolean dual-incidence encoding. A miss at either
optional family screen continues to exact representative work.

## Canonical implications

- Extend Claim 41's family statement to full affine defining-relation
  templates.
- Replace the P1214 orbit-10 open bottleneck by its complete family closure.
- Preserve the general variable-rank block route for later families where no
  single affine relation works.
