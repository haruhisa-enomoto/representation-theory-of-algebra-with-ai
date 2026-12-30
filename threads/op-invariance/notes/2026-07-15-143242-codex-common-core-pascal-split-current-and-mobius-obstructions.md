Date: 2026-07-15T14:32:42+09:00
Agent: codex
Type: theory
Strand: weak-op-rank-free-full-hulls
Campaign: universal-op-algebraically-closed
Related strands: common-core-tilting, signed-incidence, convex-geometry

# Common-core Pascal split current and Mobius obstructions

## Outcome and status hierarchy

The common-core formulation has a genuinely conserved multivariate quantity,
and its loss of information is controlled by an exact signed Pascal complex.
For every exact common core `K`:

1. the Q and S closure-generator cells are two Boolean-cell partitions of the
   same raw fiber of the common closure `j=cd=dc`;
2. after forgetting coordinate labels, their type-vector difference has a
   unique expansion in elementary Pascal split relations;
3. the rank-`s` exact-fiber defect is exactly minus the horizontal charge in
   row `s+1` of that Pascal current.

Items 1--3 are proved below. They do **not** prove OP. Vanishing of every
horizontal charge is precisely the ranked common-core target, and vanishing of
the total current charge is precisely its weak, ungraded form. This is a
target-strength formulation with extra local structure, not a completed
reduction: it replaces aggregate interval equality by the problem of closing
an explicit, uniquely determined signed current one rank row at a time.

The current was independently recomputed from the QPA oracle on the shared
23-algebra GF(2) mechanism battery plus the reversed lollipop. All `684` exact
cores passed the Boolean-cell identity and defect formula; `35` currents were
nonzero, and all `35` had zero row and total charges. This is fixed-scope
computational evidence only. Ten of those currents have mixed-sign horizontal
strip potentials, so the exposed local flow is genuinely signed rather than a
hidden monotone matching.

## 1. The exact double Boolean partition

Let `E=Omega` be the relative coordinate ground, and let `c,d:2^E -> 2^E` be
the quotient and pulled-back submodule closures. The synchronized common-core
package proves that both are finite convex geometries and

```text
j := cd = dc = c join d.
```

For a `c`-closed set `A`, put

```text
ex_c(A) = {x in A : A-{x} is c-closed}.
```

The unique-basis theorem for a finite convex geometry gives the exact closure
fiber

```text
{R subset E : cR=A} = [ex_c(A),A].                 (1.1)
```

Indeed, every generator of `A` contains every extreme point, while the
extreme points generate `A`. Thus `cR=A` holds exactly when
`ex_c(A) subset R subset A`. The analogous statement holds for `d`.

For a common `j`-closed core `K`, define the exact closed-cell fibers

```text
A_Q(K) = {A : cA=A and dA=K},
A_S(K) = {B : dB=B and cB=K}.
```

If `jR=K` and `A=cR`, then `dA=dcR=jR=K`; conversely, if
`A in A_Q(K)` and `cR=A`, then `jR=dcR=dA=K`. Applying (1.1), and dually,
therefore gives the two disjoint partitions

```text
j^(-1)(K)
  = disjoint union_(A in A_Q(K)) [ex_c(A),A]
  = disjoint union_(B in A_S(K)) [ex_d(B),B].       (1.2)
```

Writing `z^R=product_(x in R) z_x`, equation (1.2) is equivalently the
multivariate conservation law

```text
sum_A z^ex_c(A) product_(x in A-ex_c(A)) (1+z_x)
  = sum_(R:jR=K) z^R
  = sum_B z^ex_d(B) product_(x in B-ex_d(B)) (1+z_x).       (1.3)
```

This is stronger than an equality after setting all coordinate variables
equal, but the loop/D4 control below shows that even the full middle term does
not determine the numbers of cells in the two partitions.

## 2. The Pascal kernel and unique split current

Fix `N=|K|`. Let `C_N` be the free abelian group on symbols `[r,e]` with
`0 <= e <= r <= N`, recording cell top rank `r` and extreme rank `e`. Define

```text
Phi([r,e]) = q^e (1+q)^(r-e) in Z[q]_(degree <= N).
```

For `0 <= e < r <= N`, set

```text
rho_(r,e) = [r,e] - [r-1,e] - [r,e+1].             (2.1)
```

Then

```text
0 -> direct_sum_(e<r) Z rho_(r,e) -> C_N --Phi--> Z[q]_(<=N) -> 0    (2.2)
```

is exact. First, each `rho_(r,e)` lies in the kernel by Pascal's identity.
Order basis symbols by the nullity `r-e`. Each relation has unique leading
term `[r,e]`, while its other two terms have nullity one smaller, so the
relations are independent. Modulo them, repeated Pascal reduction sends every
symbol to an integral combination of the diagonal symbols `[s,s]`; these map
to the independent basis `q^s`. This proves both exactness and uniqueness.

Let `T_Q(K),T_S(K) in C_N` be the Q/S cell-type vectors from (1.2), and put
`Delta_K=T_Q(K)-T_S(K)`. Setting every `z_x=q` in (1.3) gives
`Phi(Delta_K)=0`. Hence (2.2) defines a unique integral Pascal split current

```text
Delta_K = partial x_K := sum_(e<r) x_K(r,e) rho_(r,e).       (2.3)
```

Coefficient comparison gives the triangular recurrence

```text
x_K(r,e) = Delta_K(r,e) + x_K(r+1,e) + x_K(r,e-1),          (2.4)
```

with terms outside the Pascal triangle zero. Thus the current is canonical
and directly computable from the two handed cell partitions.

## 3. Exact defect formula and the target-strength boundary

Let

```text
delta_s(K) = # {A in A_Q(K): |A|=s}
             - # {B in A_S(K): |B|=s}.
```

Within a fixed row `r`, each relation (2.1) contributes `+1-1=0` to the
number of top-rank-`r` cells. The only contribution to rank `s` from the row
above is the term `-[s,e]`. Therefore

```text
delta_s(K) = -sum_(e=0)^s x_K(s+1,e).                       (3.1)
```

Consequently:

- ranked exact-core balance is equivalent to zero horizontal charge in every
  row of `x_K`;
- weak exact-core balance is equivalent to `sum_(r,e)x_K(r,e)=0`;
- by zeta/Mobius inversion on the common-core poset, these are respectively
  equivalent to the ranked and weak cumulative interval balances
  `N_Q(K)=N_S(K)` used in O12.

The last equivalences are status warnings. Universal row neutrality is the
graded O12 target itself; universal total neutrality is weak O12. What (2.3)
adds is a unique local carrier for the defect. If a row is neutral, define

```text
h_K(r,e)=sum_(i=0)^e x_K(r,i).
```

Then `x_K(r,e)=h_K(r,e)-h_K(r,e-1)` and the row is a signed sum of adjacent
differences `rho_(r,e)-rho_(r,e+1)`. A future proof can therefore aim at local
strip cancellation rather than an inclusion-preserving Q/S bijection. This is
a genuinely tool-bearing OP-equivalent context, but its required neutrality
still needs an independent algebraic mechanism.

## 4. Controls and expanded computation

The detailed inherited `12`-record/`181`-core source has exactly three
nonzero currents, all row-neutral:

```text
D4, core 3855:
  x(5,1)=1, x(5,3)=-1,
  x(6,2)=3, x(6,3)=-1, x(6,4)=-2,
  x(7,3)=2, x(7,4)=-1, x(7,5)=-1.

loop_two_exits, core 1991:
  x(6,1)=1, x(6,3)=-1,
  x(7,2)=2, x(7,3)=-1, x(7,4)=-1.

star_tail, core 15901:
  x(6,1)=1, x(6,3)=-1,
  x(7,2)=3, x(7,3)=-1, x(7,4)=-2,
  x(8,3)=2, x(8,4)=-1, x(8,5)=-1.
```

Crossing has zero current at both exact cores. At the loop maximal exact core,
the nonzero horizontal potential is

```text
h(6,1)=1, h(6,2)=1, h(7,2)=2, h(7,3)=1,
```

so the equal exact rank profile `1,3,3,1` is certified by adjacent signed
Pascal strips even though the cumulative interval posets differ.

The permanent script additionally recomputes closures rather than consuming
the other session's exact-fiber output. On the shared `23` GF(2) algebras plus
the reversed lollipop it found:

```text
algebras                                      24
exact common cores                           684
nonzero Pascal currents                       35
row-charge failures                            0
total-charge failures                          0
mixed-sign horizontal strip potentials        10
```

The first small mixed-sign witness is hereditary D5 at core `519186`, where

```text
h(5,2)=1,
h(6,1)=-1, h(6,3)=1,
h(7,2)=-2,
h(8,3)=-1.
```

No global reversal of Q and S makes this potential nonnegative. Thus the
Pascal formulation exposes local incidence structure, but does not hide a
universal positive adjacent-strip transport.

## 5. Killer controls for stronger shortcuts

### 5.1 Abstract commutation and convexity do not conserve charge

Let `E={0,1}`, let `c` be the identity closure, and let `d` have closed masks
`0,2,3`, equivalently the implication `0 => 1`. These are commuting convex
closures. At the top core,

```text
T_Q=[1,1]+[2,2],       T_S=[2,1],
Delta=-rho_(2,1),      x(2,1)=-1.
```

The row charge is `-1`, and the exact cell counts are `2/1`. Hence (1.3),
commutation, and convexity alone cannot prove either form of O12.

### 5.2 Ordinary interval Mobius data already differ on the loop

For the loop maximal cumulative intervals, the rank-bigraded sums of the
internal incidence Mobius functions first differ at rank pair `(2,5)`:

```text
Q: -19,        S: -18.
```

Their Hasse-cover counts are `132/127`. Thus the successful Pascal current is
not equality of the two ordinary interval incidence algebras.

### 5.3 Common representatives do not match the exact cells

Join a Q and S exact cell when their Boolean intervals share a raw subset. At
the loop maximal exact core this bipartite graph has maximum matching size
only `5` for `8/8` cells. The two Q cells with tops `1984,1986` have only the
single S neighbor with top `1991`, a Hall defect of one. The rank-preserving
matching has size `4`, and the alternating singleton-contact matrix is the
zero matrix. A proof must move whole split relations rather than pair cells or
raw generators pointwise.

### 5.4 Even the full common raw fiber does not determine cell counts

The lower Boolean Mobius transform of the loop maximal raw fiber is

```text
{0}: +1,       {8,9,10}: +1,       {0,8,9,10}: -1.
```

After the coordinate relabeling

```text
0->0, 1->1, 2->2, 6->3, 7->8, 8->9, 9->10, 10->11,
```

this is exactly the hereditary-D4 maximal raw transform

```text
{0}: +1,       {9,10,11}: +1,      {0,9,10,11}: -1.
```

The Boolean transform is invertible, so the full labeled raw fibers agree
under that relabeling. Nevertheless their exact Q/S cell counts are `8/8` for
the loop and `16/16` for D4, with different Pascal currents. Therefore the
genuinely conserved middle term of (1.3) cannot by itself recover interval
counts; the handed partitions are essential.

## 6. Ringel pointer: exact relevance and limit

Ringel's torsionless-module theorem gives the stable duality
`L(Lambda)/P(Lambda) -> L(Lambda^op)/P(Lambda^op)` and, after duality, a
torsionless/co-torsionless comparison with `D eta = Sigma tau`; in the finite
scope it also gives equality of the numbers of indecomposable torsionless and
co-torsionless modules. The checked local source is
`references/items/papers/ringel-torsionless-modules/source/torsionless.txt`,
lines `14--31` and `238--258`.

This does not identify the common-core intervals. Under relative Yoneda, the
upper wall becomes projective and is killed by Ringel's stable quotient. No
checked statement says that the duality preserves the finite image-closed
support sector defining the truncated interval, and Ringel explicitly warns
that the projective and stable nonprojective bijections do not combine
categorically. The theorem motivates reading Pascal splits as projective-wall
bookkeeping, but supplies no row-charge conservation law.

## 7. Adversarial audit

- **Correct theorem level.** Only the double Boolean partition, multivariate
  identity, Pascal exact sequence, canonical recurrence, and defect formula
  are `proved/agent` here. The `684`-core neutrality statement is
  `verified-computationally` in its exact fixed scope. Universal neutrality is
  open and explicitly target-strength.
- **Why the equivalent formulation remains active.** The current is unique,
  computable, row-local, and admits an adjacent-strip potential exactly when a
  rank row balances. These are new coordinates and local tools, not a bare
  renaming. No progress claim is made from equivalence alone.
- **Direct sums.** The QPA recomputation uses trace closure from direct sums
  and joint-kernel reject closure, not single-object quotient/submodule tests.
- **Handedness.** Q uses quotient closure relative to injectives. S is pulled
  back from submodule closure relative to projectives along `tau`; all masks
  are in the common `Omega` coordinate system.
- **Exact versus cumulative.** The Pascal current is defined on exact fibers.
  Passage to cumulative truncated intervals uses the already proved
  zeta/Mobius equivalence and is not silently identified with an exact fiber.
- **Field scope.** The finite-convex-geometry theorem is formal, and the
  algebraic commutation input was proved over arbitrary fields in the cited
  full-colon addendum. The expanded computation itself is only over GF(2).
- **No pointwise transport.** Loop Hall defects, internal-Mobius mismatch,
  mixed-sign D5 potentials, and the loop/D4 raw-fiber comparison separately
  rule out four tempting stronger shortcuts.
- **Literature scope.** The Ringel statement was checked only for the precise
  stable torsionless conclusion above; no literature status is claimed for a
  common-core interval theorem.

## 8. Permanent evidence

- Script:
  `experiments/op-invariance/common_core_pascal_incidence_current.py`
- Data:
  `data/op-invariance/common_core_pascal_incidence_current.json`
- Summary:
  `results/op-invariance/common_core_pascal_incidence_current.md`
- Exact command:

```bash
uv run python experiments/op-invariance/common_core_pascal_incidence_current.py
```

The final run completed on `2026-07-15T14:32:23+09:00`; Python byte-compilation
also passed. Script/data/summary SHA-256 digests at handoff were respectively
`5ac8aa37e698cfd87b84849fd5f017b3293b85750452677c9fcb8ac10a6dd2d8`,
`dea02bb4a97a8c45772d7412e0a9b746eb41dce00e86f9a686ad7dc029617bc9`, and
`11994e6a3ecf05fa91b4358d2011dd469ab10b5b13f062304e6089df287d07b8`.

## Proposed ledger changes

1. Extend row 71/O12 with the `proved/agent` exact common-core double Boolean
   partition, multivariate raw-fiber conservation law, Pascal-kernel exact
   sequence, canonical split current, and row-charge defect formula.
2. Mark universal row neutrality as graded target-strength and total neutrality
   as weak target-strength, both open; retain the route because its unique
   row-local current and strip potential expose new tools.
3. Add `verified-computationally`: direct QPA recomputation on 24 GF(2)
   configurations/684 exact cores, 35 nonzero currents, zero row/total charge
   failures; ten potentials have mixed sign.
4. Record the obstructions to ordinary interval Mobius equality, raw-cell Hall
   matching, positive strip transport, and determination from the common raw
   fiber alone.
