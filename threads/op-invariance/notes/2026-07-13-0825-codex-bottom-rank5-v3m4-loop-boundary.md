Date: 2026-07-13 08:25 JST
Agent: codex
Type: handoff

# Bottom rank five at `v=3,m=4`: the arrow-ideal reduction and the loop boundary

## 0. Outcome

Let `B` be a connected basic representation-finite algebra over an
algebraically closed field, with three simple modules and exactly four
indecomposable torsionless modules.  Thus

```text
ind Sub(proj B) = {P_1,P_2,P_3,T}
```

for one nonprojective indecomposable `T`.

The arrow-ideal method gives a genuine reduction, but it does **not** yet
classify this gate into the previously proved OP classes.  What is proved
here is:

1. `T` necessarily has simple top and occurs as a Gabriel-arrow ideal;
   the possible ``glued radical with nonsimple top but no bad arrow'' cannot
   occur on three vertices.
2. Every projective arrow gives a strict projective-length descent, every
   nonprojective arrow ideal is `T`, and `rad T` is projective.
3. If the quiver is the loop with two exits, representation-finiteness forces
   the loop square to vanish and at most one loop-exit path to be live.  If
   both are live there is an explicit one-parameter family of indecomposables.
4. The all-dead loop fork is radical-square-zero, but the exactly-one-live
   loop fork is a real residual outside the currently proved local class
   theorems.  Two other one-live loop placements (through-tail and merge)
   occur as equally small residuals.
5. A permanent direct-sum-safe `GF(2)` control gives faithful rank-five
   counts `4=4`, `4=4`, and `5=5` on those three residuals (and `6=6` on the
   all-dead control), including their opposites.

The missing step is a field-free proof of those finite fringe calculations
and an exhaustion showing that every `v=3,m=4` algebra reduces to a known OP
class or to this residual list.  Consequently this note does **not** claim
the universal bottom-rank-five coefficient.

## 1. General arrow-ideal lemmas

Write `J=rad B`.  Representation-finiteness over an algebraically closed
field implies that there is at most one Gabriel arrow for every ordered pair
of vertices, loops included: two independent arrows would give the infinite
projective line of nonsplit length-two extensions.

For a Gabriel arrow `alpha:i->j`, the cyclic right ideal `alpha B` has simple
top `S_j`.  Indeed, `alpha` is nonzero modulo `J^2`, and
`alpha in alpha J` would give `alpha=alpha r` with `r in J`, hence
`alpha(1-r)=0` and `alpha=0`.  Thus `alpha B` is indecomposable and
torsionless.  Therefore

```text
alpha B is P_j or T.                                      (1.1)
```

If `alpha B=P_j`, its inclusion in `P_iJ` gives the strict inequality

```text
length P_j < length P_i.                                  (1.2)
```

In particular the graph formed by the projective arrows has no oriented
cycle.

Also,

```text
rad T is projective.                                      (1.3)
```

To see this, embed `T` in a projective and regard `rad T` as a torsionless
module.  Every indecomposable summand of `rad T` is one of
`P_1,P_2,P_3,T`.  A summand isomorphic to `T` is impossible because its
length would be at most `length(rad T)<length T`.  Hence all summands are
projective.

### `T` must itself be an arrow ideal

Suppose instead that every Gabriel-arrow ideal were projective.  Then (1.2)
would make the Gabriel quiver acyclic.  On three vertices, with no multiple
arrows, there cannot be two distinct paths of length at least two with the
same endpoints: such a path uses the unique third vertex.  Hence an
admissible relation cannot be a cancellation between different paths.
Nor can a monomial relation start with an arrow, because left multiplication
identifies its target projective with the arrow ideal.  Thus `B=kQ`.

If the underlying graph of `Q` is `A_3`, then `B` is hereditary and all
torsionless modules are projective, giving `m=v=3`.  If the underlying graph
is the triangle, `kQ` is hereditary of affine type and representation-
infinite.  Both contradict the hypotheses.  Therefore some arrow ideal is
`T`; in particular `top T` is simple.  All nonprojective arrow ideals have
the same target vertex, namely the vertex supporting `top T`.

This disposes of the nonsimple-top gluing fork which the bare statement
``every arrow ideal is `P_j` or `T`'' otherwise leaves open.

## 2. Loops

Let `x:i->i` be a loop.  The ideal `xB` cannot be projective: it is a proper
submodule of `P_iJ` with the same simple top as `P_i`, so an isomorphism to
`P_i` would contradict finite length.  Consequently

```text
xB=T,       top T=S_i.                                    (2.1)
```

There is no loop at another vertex, since its ideal would also be `T` but
would have a different simple top.

Moreover

```text
x^2=0.                                                    (2.2)
```

If `x^2` were nonzero, `x^2B` would again be a cyclic indecomposable
torsionless module with top `S_i`.  It is a proper submodule of `xB`, so it
is not `T`; it cannot be projective, since its projective cover is `P_i` and
`length P_i>length xB>length x^2B`.  This would be a fifth torsionless
indecomposable.

## 3. Complete loop-with-two-exits boundary

Consider the pure fork

```text
             a
          0 ---> 1
          |\
        x | \ b
          v  ---> 2
          0
```

where `1,2` are sinks.  By (2.2), `x^2=0`.  The only remaining paths of
length two are `xa` and `xb`.  Up to exchanging the two exits there are
three cases.

### 3.1 Both paths dead

If `xa=xb=0`, then `J^2=0`.  This is the familiar
`loop_two_exits` algebra.  Full OP follows from the radical-square-zero
theorem.

### 3.2 Exactly one path live

If, say,

```text
C_F = kQ/(x^2,xb),       xa != 0,                         (3.1)
```

then `xB=T` has radical `xaB=P_1`, and the torsionless core still has four
objects.  This is not the all-dead D4 local: the permanent computation below
finds 17 indecomposables and faithful singleton count `4=4` over `GF(2)`.
It is the first concrete residual left by the `v=3,m=4` classification.

### 3.3 Both paths live is representation-infinite

If both `xa` and `xb` are nonzero, the relations are exactly `x^2=0`.
For every `lambda in k`, define a left representation by

```text
V_0=k^2=<u,v>,       V_1=V_2=k,
x(v)=u, x(u)=0,
a(u)=1, a(v)=0,
b(u)=1, b(v)=lambda.                                    (3.2)
```

The relation `x^2=0` holds and both length-two paths act nontrivially.  A
linear endomorphism of `V_0` commuting with `x` has matrix

```text
[ c d ]
[ 0 c ].
```

Compatibility with `a` forces `d=0` and the scalar on `V_1` to be `c`;
compatibility with `b` forces the scalar on `V_2` to be `c`.  Hence the
endomorphism ring is `k`, so (3.2) is indecomposable.  The same equations for
an isomorphism between parameters `lambda` and `mu` force `lambda=mu`.
Since an algebraically closed field is infinite, this is an infinite family
of pairwise nonisomorphic indecomposables.  Thus a representation-finite
loop fork has at most one live exit.

This is the requested hostile check on the loop-with-two-exits control: the
all-dead fixture is not the only `m=4` possibility, but the next possibility
is unique up to exchanging exits, and a second live path crosses exactly
into infinite type.

## 4. Two further one-live loop residuals

The same arrow-ideal constraints leave at least two other three-arrow short
algebras, neither presently absorbed by a proved full-OP class theorem:

```text
C_T:  x:0->0, a:0->1, b:2->0,       relations x^2=xa=0;  (4.1)
C_M:  x:0->0, a:0->1, c:2->1,       relation  x^2=0.     (4.2)
```

For `C_T`, left multiplication by `b` identifies `P_0` with `bB`; the live
paths are `bx` and `ba`, while `T=xB=S_0`.  For `C_M`, the live path is
`xa`, and `xB` is the unique nonprojective torsionless module.  The
permanent computation finds respectively 17 and 15 indecomposables and
faithful singleton counts `4=4` and `5=5` over `GF(2)`.

These examples show why it is unsafe to identify the whole gate with the
single source-fork picture.  The location of the third arrow relative to the
loop changes the module count and the faithful fringe.

## 5. Permanent direct-sum control

Artifacts:

```text
experiments/op-invariance/bottom_rank5_v3m4_loop_residual_control.py
data/op-invariance/bottom_rank5_v3m4_loop_residual_control.json
results/op-invariance/bottom_rank5_v3m4_loop_residual_control.md
```

Exact command:

```bash
bash tools/uv-run python experiments/op-invariance/bottom_rank5_v3m4_loop_residual_control.py
```

The script works with right modules over `GF(2)`.  It computes `K_Q` by the
span of images of **all** maps from all injectives, and `K_S` by the joint
kernel of **all** maps to all projectives.  The singleton test then repeats
the full trace/joint-kernel calculation after adjoining one outsider.  It
does not replace direct sums by single-module factor or submodule tests.

| algebra | indecs | core Q/S | faithful rank 5 Q/S | opposite Q/S |
|---|---:|---:|---:|---:|
| all-dead fork | 11 | 4 / 4 | 6 / 6 | 6 / 6 |
| one-live fork `C_F` | 17 | 4 / 4 | 4 / 4 | 4 / 4 |
| through-tail `C_T` | 17 | 4 / 4 | 4 / 4 | 4 / 4 |
| merge `C_M` | 15 | 4 / 4 | 5 / 5 | 5 / 5 |

The JSON records the four torsionless modules, their dimension/top/socle
vectors, both cores, and both addable-index sets in every case and opposite.
This proves only the stated computational scope.  In particular, it is not
a field-free proof of the three residual equalities.

## 6. Exact remaining gate

To turn this into the `v=3,m=4` faithful rank-five theorem one still needs:

1. an exhaustion of nonloop presentations and loop presentations with
   additional arrows/binomial overlaps, proving that every representation-
   finite case lies in a previously proved OP class or reduces to a finite
   residual list containing (3.1), (4.1), and (4.2); and
2. a field-free, direct-sum-safe calculation of

```text
f_Q^5(C_F)=f_S^5(C_F)=4,
f_Q^5(C_T)=f_S^5(C_T)=4,
f_Q^5(C_M)=f_S^5(C_M)=5.                                (6.1)
```

A plausible next move for `C_F` is to quotient by the socle path `xa`, which
gives the all-dead radical-square-zero D4 local, and prove a marked
socle-insertion identity for the faithful fringe.  The computation shows
that this identity cannot be a uniform scalar rule: the three placements
have fringes `4,4,5`.

The universal bottom-rank-five theorem remains open.  If the bottom-rank-four
theorem survives its independent audit, strong annihilator induction makes
this a genuine next small-core gate, but nothing here assumes that audit has
passed.

## Proposed ledger changes

None without owner instruction.  Preserve this note as:

- a proved arrow-ideal reduction for the `v=3,m=4` gate;
- a proved representation-infinite certificate for the two-live loop fork;
- a `GF(2)` direct-sum-safe verification of faithful rank-five equality on
  the three named one-live loop residuals and their opposites; and
- an explicit warning that the residual list has not yet been proved
  exhaustive and (6.1) is not yet field-free.
