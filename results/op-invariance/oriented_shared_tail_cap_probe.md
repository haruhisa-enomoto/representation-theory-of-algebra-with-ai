# Oriented shared-tail cap probe

Date: 2026-07-13

Command:

```text
bash tools/uv-run python experiments/op-invariance/oriented_shared_tail_cap_probe.py
```

Conventions: finite-dimensional right modules; quotient closure is
`Fac(add C)`, including quotients of arbitrary finite direct sums; grading is
`q^{|C|}`. The exact line contractions use the algebraically closed type-A
ORT model.

## Tensor tested

Let

```text
H=x_r--...--x_1--2->v->w,
C_+=(v,w,5,y_1,...,y_s),
C_-=(v,w,4),
```

with fixed arrows `4->w->5` and zero composite. For exposed quotient states
`E_+` and `E_-`, the normalized cap entry is

```text
sum q^(|C_+^full union C_-^full|-|E_+ union E_-|),
```

over pairs of hereditary-line ORT states which restrict to `E_+,E_-` and
agree on every interval of the common stem `H`.

The complete tensor, not only its total contraction, is identical for every
tail orientation in the following exact scope:

| `(r,s)` | words | fixed-attachment words | boundary pairs | cap categories |
|---|---:|---:|---:|---:|
| `(2,0)` | 4 | 2 | 96 | 35,280 |
| `(3,0)` | 8 | 4 | 96 | 322,560 |
| `(2,1)` | 4 | 2 | 480 | 282,240 |

This is finite evidence, not an all-length orientation-independence theorem.

## Pointwise wash obstruction

The same-Weyl-label terminal full-fiber wash does not compose through the
shared stem. Start with `x2->x1->2` and change it to the A3 source zigzag
`x2<-x1->2`. For the two stored `S_7` labels

```text
(3,4,1,2,5,6,7),       (3,2,1,4,5,6,7),
```

the old line states agree on the whole common stem. The same-label washes
preserve both exposed right-boundary states and both ranks, but the two new
common-stem states differ by exactly `S_x2`. Thus washing the two hereditary
lines separately and then gluing is invalid already at the A3 zigzag.

The doubled pure common-root `121=212` operator passes on all 36 relative
input pairs. Its first naive mixed branch analogue `DAD=ADA` fails on six
pairs. The missing all-length statement is therefore an aggregate cap/Gram
addition identity, not a pointwise terminal-wash congruence.
