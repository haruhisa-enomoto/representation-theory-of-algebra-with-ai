# Collective coordinate-closure absorption discriminator

Date: 2026-07-15T13:43:19+09:00
Command: `uv run python experiments/op-invariance/coordinate_closure_collective_absorption.py`
Conventions: right modules over GF(2); zero-based module masks; quotient closure uses traces from direct sums and submodule closure uses joint-kernel rejects; Omega=ind B-Inj B; c(R)=Fac(Inj B union R) intersect Omega; d(R)=tau(Sub(Proj B union tau^-R) minus Proj B).
Scope: the shared 23-algebra representation-finite GF(2) oracle battery plus the reversed lollipop; this is a fixed mechanism battery, not a census or a universal proof.

## Outcome

Every tested faithful `c`-fixed state satisfies `c(d(R))=d(R)`, and every tested faithful `d`-fixed state satisfies `d(c(R))=c(R)`. Thus `cd=dc` survives all `13404` fixed-state checks across all 24 configurations.

The stronger singleton induction fails sharply. It is generally false that each individual member newly supplied by the opposite closure may be adjoined while retaining the original fixed-point property. The opposite closure must add its whole collective direct-sum/joint-kernel package.

For the forward lollipop, the first Q-side witness is:

```text
starting Q wall: 60 = [2, 3, 4, 5]
collective d-coordinate: 113 = [0, 4, 5, 6]
adjoin only coordinate 0
singleton Q hull: 125 = [0, 2, 3, 4, 5, 6]
```

So a proof of universal cross absorption cannot induct on an arbitrary ordering of new coordinates. It needs a simultaneous matrix lemma, a block filtration whose entire layer is added at once, or an equivalent categorical saturation mechanism. This does not weaken the closure reformulation: it identifies the precise extra structure that the reformulation must expose.

## Exact checks

| case | n | faithful fixed Q/S | absorption failures Q/S | singleton failures/checks Q | singleton failures/checks S |
|---|---:|---:|---:|---:|---:|
| `A3_zigzag` | 6 | 8/8 | 0/0 | 0/0 | 0/0 |
| `D4_hereditary` | 12 | 104/104 | 0/0 | 0/44 | 0/44 |
| `comm_square` | 11 | 24/24 | 0/0 | 4/38 | 4/38 |
| `lollipop_r3` | 7 | 6/6 | 0/0 | 2/6 | 2/6 |
| `loop_two_exits` | 11 | 52/52 | 0/0 | 0/32 | 0/32 |
| `star_tail` | 14 | 104/104 | 0/0 | 0/84 | 0/84 |
| `bowtie` | 11 | 6/6 | 0/0 | 3/8 | 3/8 |
| `string_cycle_beta_delta` | 11 | 36/36 | 0/0 | 0/29 | 0/29 |
| `Auslander_kx3` | 21 | 81/81 | 0/0 | 128/240 | 128/240 |
| `A4_linear` | 10 | 24/24 | 0/0 | 2/14 | 2/14 |
| `A5_linear` | 15 | 120/120 | 0/0 | 40/156 | 40/156 |
| `A4_zigzag` | 10 | 44/44 | 0/0 | 0/8 | 0/8 |
| `nak_A4_rad2` | 7 | 2/2 | 0/0 | 0/1 | 0/1 |
| `D5_hereditary` | 20 | 1176/1176 | 0/0 | 632/2852 | 662/2852 |
| `crossing` | 13 | 24/24 | 0/0 | 12/56 | 12/56 |
| `res7_k2` | 6 | 1/1 | 0/0 | 0/0 | 0/0 |
| `nak_A5_rad3` | 12 | 6/6 | 0/0 | 2/9 | 2/9 |
| `comm_square_tail` | 18 | 192/192 | 0/0 | 142/510 | 142/510 |
| `crossing_tail` | 18 | 120/120 | 0/0 | 88/336 | 84/336 |
| `sb_cycle_pendant` | 10 | 6/6 | 0/0 | 2/6 | 2/6 |
| `comm_square_tail2` | 27 | 1920/1920 | 0/0 | 4144/9480 | 4144/9480 |
| `grid_2x3` | 29 | 1920/1920 | 0/0 | 6664/13440 | 6664/13440 |
| `crossing_two_tails` | 24 | 720/720 | 0/0 | 780/2592 | 756/2592 |
| `lollipop_r3_op` | 7 | 6/6 | 0/0 | 2/6 | 2/6 |

## Source integrity

- `lib/python/subcat/faithful_closure.py`: `4aef643ab92615ed92c0a673bfb74313390ac2a2fe9a348814b62e2f927ed4d9`
- `lib/python/subcat/faithful_oracle.py`: `95972f182eb358872b50c44eaa37725b8df66638ee248513ed8c569d25e4d9c7`
