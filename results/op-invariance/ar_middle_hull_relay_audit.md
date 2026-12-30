# AR-middle equal-hull relay audit

Date: 2026-07-15T12:42:04+09:00

Command: `uv run python experiments/op-invariance/ar_middle_hull_relay_audit.py`

Conventions: A is a basic finite-dimensional representation-finite k-algebra and all modules are right modules; n=|ind A|. A subset C is quotient-closed when ind Fac(add C)=C, using quotients of direct sums, not merely of individual members; submodule closure is dual. R_Q(A;q)=sum_(C in L_Q)q^|C| and R_S(A)=R_Q(A^op). In this certificate k=GF(2), module indices and masks are zero-based, Omega=ind B-Inj B, and P_R=add(Proj B union tau^-R).

Scope: targeted use of the two cited certified source artifacts, followed by
fresh hull and approximation calculations only on the named controls. This is
not a census, an arbitrary-field transport, or an OP/weak-OP proof.

## Hull fibers

| control | hereditary states | full hull classes | nontrivial classes | max fiber |
|---|---:|---:|---:|---:|
| asymmetric_nakayama | 11 | 11 | 0 | 1 |
| commutative_diamond | 70 | 70 | 0 | 1 |
| targeted_a3_line | 7 | 7 | 0 | 1 |
| targeted_a3_fork | 8 | 8 | 0 | 1 |
| targeted_lollipop | 16 | 14 | 2 | 2 |
| loop_two_exits | 133 | 120 | 13 | 2 |

The first four controls have singleton hereditary hull fibers. The lollipop
has its two known fibers. The loop-with-two-exits control has exactly thirteen
nontrivial fibers; every one has two adjacent Johnson vertices.

## Relative-syzygy certificate

On all fifteen nontrivial fibers there is a unique orientation
`R=T union {Z} -> R'=T union {Y}` with
`L=tau^-Y=tau(tau^-Z)`. The AR middle for `Q=tau^-Z` lies in the common wall
`add(Proj B union tau^-T)`. Fresh QPA approximations give unique new basic
kernel support `{L}` in every row. Thus the AR-middle theorem applies to all
of these actual fibers.

The two lollipop rows are the known `97->49` and `99->51` relays. The loop
rows are:

| source | target | coordinate swap | Q->L | AR middle | new kernel support |
|---:|---:|---|---|---|---|
| 832 | 896 | 6->7 | 10->6 | [0] | [6] |
| 834 | 898 | 6->7 | 10->6 | [0] | [6] |
| 836 | 900 | 6->7 | 10->6 | [0] | [6] |
| 838 | 902 | 6->7 | 10->6 | [0] | [6] |
| 1095 | 1159 | 6->7 | 10->6 | [0] | [6] |
| 1349 | 1413 | 6->7 | 10->6 | [0] | [6] |
| 1351 | 1415 | 6->7 | 10->6 | [0] | [6] |
| 1603 | 1667 | 6->7 | 10->6 | [0] | [6] |
| 1607 | 1671 | 6->7 | 10->6 | [0] | [6] |
| 1857 | 1921 | 6->7 | 10->6 | [0] | [6] |
| 1859 | 1923 | 6->7 | 10->6 | [0] | [6] |
| 1861 | 1925 | 6->7 | 10->6 | [0] | [6] |
| 1863 | 1927 | 6->7 | 10->6 | [0] | [6] |

The loop rows all use the same mesh `0 -> 10` with kernel `6`, while spectator
coordinates vary. Their thirteen-fiber uniformity is a consequence of the
common projective middle, not a claim that every Johnson adjacency is legal.

## Source integrity

- `data/op-invariance/long_approximation_pivot_audit.json`: `38f883d16c3a578d3259d951514512a678dddb3db2ea93ae2d65e80fac55ffd0`
- `data/op-invariance/active_defect_corner_exchange_probe.json`: `b42150396d3568e56745a113eb36a9c8794205c5d196383464e5aa05a16c8f37`
