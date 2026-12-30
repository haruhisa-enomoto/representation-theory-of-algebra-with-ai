Date: 2026-07-13 01:55 JST
Agent: codex
Type: proof

# Extreme faithful coefficients and the one-inverse Green deletion test

## 0. Outcome

This FL1 attack produced one new scoped theorem and one exact Iyama--Green
local formula.

> **Extreme faithful-coefficient theorem.**  Let `A` be a
> representation-finite algebra over an algebraically closed field and put
> `n=|ind A|`.  Then
>
> ```text
> [q^k]F_Q(A;q)=[q^k]F_S(A;q)
> ```
>
> for every `k<=3` and every `k>=n-3` (within `0<=k<=n`).

This is a coefficientwise localization consequence of the already audited
bottom-rank `0,1,2,3` and top-corank `0,1,2,3` theorems for ordinary OP.
It does not assume the full faithful identity.

Let

```text
K_Q=ind Fac(injectives),       K_S=ind Sub(projectives),
m=|K_Q|=|K_S|,                r=n-m.
```

Ringel supplies the middle equality.  Since FL1 sits in absolute rank
`k=m+1`, the theorem gives the following genuinely general class result:

> **Small-core/small-defect FL1.**  FL1 holds for every such `A` satisfying
>
> ```text
> m<=2       or       r<=4.                                  (0.1)
> ```

The case `r=0` is the trivial self-injective endpoint; for `1<=r<=4`,
`m+1=n-r+1>=n-3`.  Thus (0.1) turns the formerly computational FL1 checks
for the A3 fork, the three-outsider lollipop, and the four-outsider bowtie
into theorem-level consequences over the algebraically closed field.  It
does not reach hereditary D4 (`r=8`) or the Auslander algebra of
`k[x]/(x^3)` (`r=14`).

The second result specializes the ambient Iyama principal-cone criterion to
one step above an arbitrary closed core.  It computes every one-point
extension from a single Green inverse by `2x2` minors.  The natural
pointwise Green/Nakayama label nevertheless fails on A3, D4, and the
lollipop, so this does not furnish the missing Ringel bijection.

## 1. Coefficientwise localization

For an algebra `B`, write

```text
r_Q(B,k)=[q^k]R_Q(B;q),       f_Q(B,k)=[q^k]F_Q(B;q),
```

and similarly on the S side.  The audited annihilator decomposition says

```text
R_Q(B;q)=sum_J F_Q(B/J;q),
R_S(B;q)=sum_J F_S(B/J;q),                              (1.1)
```

where each closed subcategory occurs once, in the summand indexed by its
annihilator.  The exact reconstruction is in
`threads/result-audit/notes/2026-07-11-1408-q3-localization-faithful-audit.md`,
especially its equation (3).  Quotients of a representation-finite algebra
remain representation-finite.

### Lemma 1 (localization one coefficient at a time)

Fix an integer `k`.  If

```text
r_Q(B,k)=r_S(B,k)                                      (1.2)
```

for every quotient `B` of `A`, then

```text
f_Q(B,k)=f_S(B,k)                                      (1.3)
```

for every quotient `B` of `A`, in particular for `A`.

### Proof

Induct over proper quotients (equivalently over their strictly decreasing
dimensions).  Taking the `q^k` coefficient of (1.1) gives

```text
f_Q(B,k)=r_Q(B,k)-sum_(0 != J) f_Q(B/J,k).              (1.4)
```

The proper-quotient terms agree by induction and the first terms agree by
(1.2), proving (1.3).  This is strictly coefficientwise: it does not import
the unknown middle coefficients or the full faithful identity.  ∎

### Proof of the extreme theorem

If `k<=3`, (1.2) for every quotient is exactly the existing bottom-rank
theorem.

Now suppose `k>=n(A)-3` and let `B` be a quotient.  Inflation identifies
`ind B` with a proper subset of `ind A` unless `B=A`, so `n(B)<=n(A)`.  If
`n(B)<k`, both coefficients in (1.2) vanish.  Otherwise

```text
0 <= n(B)-k <= n(A)-k <= 3,
```

so (1.2) is one of the existing top-corank `0,1,2,3` identities for `B`.
Lemma 1 proves the assertion.  ∎

The only non-elementary dependency is the owner-recorded, independently
audited corank-3 theorem in the OP ledger, row 29; ranks/coranks at most two
and bottom ranks through three were already audited in row 10.  Thus this
note should inherit their `proved/agent` and algebraically-closed field
scope rather than be advertised as an arbitrary-field statement.

## 2. One Green inverse controls every one-point extension

Let `E=ind A`, let

```text
Phi=1-Theta^++Tau^+,
alpha=1_(old projectives),       beta=1_(old injectives)
```

be the ambient AR Euler data, in the conventions of
`2026-07-12-2322-codex-ambient-euler-principal-cone-criterion.md` and its
proof correction `2026-07-12-2321-codex-principal-cone-proof-correction.md`.

First let `K=E-D` be quotient-closed.  Put

```text
M=Phi[D,D],           G=M^(-1),
u^T=alpha_D^T G.                                           (2.1)
```

The principal-cone theorem and strict factor Green formula give

```text
G>=0,                 u>0.                                (2.2)
```

For `x in D`, let `D_x=D-{x}`.

### Proposition 2 (Q Green deletion minors)

For every `x in D`, `Phi[D_x,D_x]` is nonsingular, and

```text
K union {x} is quotient-closed
iff G_xx u_j-u_x G_xj > 0 for every j in D-{x}.          (Q-delete)
```

Dually, if `K=E-D` is submodule-closed, put

```text
G=Phi[D,D]^(-1),       v=G beta_D>0.
```

Then

```text
K union {x} is submodule-closed
iff G_xx v_j-G_jx v_x > 0 for every j in D-{x}.          (S-delete)
```

### Proof

Order the coordinates as `(x,D_x)` and write

```text
M = [ a   b^T ] ,        G=M^(-1),
    [ c    N  ]
```

where `N=Phi[D_x,D_x]`.  Since `G` is the actual Hom/Green matrix of the
strict factor category, `G_xx>0`: the identity of `x` cannot factor through
`add K`, since that would make `x` a summand of an object of `add K`.
Jacobi's complementary-minor identity gives

```text
det N = det M * G_xx != 0.                               (2.3)
```

From `u^T M=alpha_D^T`, the `D_x` coordinates give

```text
alpha_(D_x)^T N^(-1)=u_(D_x)^T+u_x b^T N^(-1).
```

The block-inverse formula says

```text
b^T N^(-1)=-G_(x,D_x)/G_xx,
```

hence the new old-projective coverage vector is

```text
u_j^(x)=u_j-u_x G_xj/G_xx.                               (2.4)
```

The principal-cone criterion makes its strict positivity equivalent to
quotient closure, yielding `(Q-delete)`.  Solving `Mv=beta_D` instead gives

```text
v_j^(x)=v_j-G_jx v_x/G_xx,                               (2.5)
```

and proves `(S-delete)`.  ∎

At the faithful Q core, `D=X_Q=E-K_Q` and

```text
u_x=dim_k (x/Tr_I(x)),
```

the canonical Ringel/AR defect.  The S vector is the joint-kernel dual.
Thus FL1 can be computed from one faithful-core Green inverse: it counts
the rows satisfying `(Q-delete)` and the columns satisfying `(S-delete)`.
This is an exact use of Iyama's factor Green machinery, including all
direct-sum traces, and not a single-module quotient test.

## 3. Hostile test of the natural point label

The obvious Ringel-flavored refinement labels an outsider by

```text
(G_xx, wall defect at x,
 number of nonpositive deletion margins,
 minimum deletion margin, addability).                   (3.1)
```

If strongly exact/torsionless duality transported the local Green deletion
data pointwise, the multisets of (3.1) would agree.  The fixed experiment

```text
experiments/faithful-coefficient/faithful_green_deletion_probe.py
data/faithful-coefficient/faithful_green_deletion_probe.json
results/faithful-coefficient/faithful_green_deletion_probe.md
```

reconstructs the ambient mesh and both canonical faithful cores directly
from QPA, uses exact rational inverses, and compares `(Q-delete)/(S-delete)`
with the full trace/joint-kernel closure oracle.  Command:

```text
bash tools/uv-run python experiments/faithful-coefficient/faithful_green_deletion_probe.py
```

All 64 outsider-side deletion predictions pass on the mandatory controls
over `GF(2)`:

| algebra | `n,m` | `f_Q^1/f_S^1` | point-signature multiset |
|---|---:|---:|---|
| A3 fork | `6,3` | `3/3` | different |
| hereditary D4 | `12,4` | `7/7` | different |
| lollipop | `7,4` | `2/2` | different |
| bowtie | `11,7` | `1/1` | same |
| Auslander `k[x]/x^3` | `21,7` | `2/2` | same |

The failures are already sharp:

- A3 has Q wall defects `(2,1,2)` but S wall defects `(1,3,1)`, although
  all six outsiders are addable on their respective sides.
- D4's unique Q killer has four nonpositive margins and minimum `-3`, while
  the unique S killer has three and minimum `-2`.
- The lollipop's Q defect vector is `(1,1,1)`, whereas the S vector is
  `(1,2,2)`; the singleton killer is displaced.

Thus even the exact Schur-complement label is not transported by a
pointwise Ringel/Nakayama matching.  Bowtie and the Auslander control happen
to pass (3.1), but cannot repair the earlier counterexamples.  This agrees
with Ringel's own warning that the projective and nonprojective pieces of
his torsionless correspondence do not combine functorially, and with the
existing D4 strongly-exact trace-family obstruction.

## 4. Campaign consequence

Ringel's theorem is used at exactly the resolution it supports: it fixes the
common minimal faithful rank `m`, hence the common outsider number `r`.
Iyama's Green machinery then gives the exact one-coordinate inequalities,
but their natural labels are chiral.  Therefore a general FL1 proof still
requires an aggregate cancellation of the row and column failures, not an
objectwise defect/characteristic map.

The extreme faithful-coefficient theorem is a genuine partial settlement,
not an equivalent-strength reformulation.  The remaining unconstrained FL1
range is

```text
m>=3 and r>=5,
```

apart from algebras already covered by full-OP class theorems.  Hereditary
D4 and Auslander `k[x]/x^3` remain useful hostile controls in this range.

## Proposed ledger changes

If the owner records this as progress:

1. Add the extreme faithful-coefficient theorem as `proved/agent`, explicitly
   dependent on the audited bottom-rank and corank-3 OP theorems: faithful
   Q/S coefficients agree in absolute ranks `k<=3` and `k>=n-3`.
2. Add the corollary that FL1 holds whenever `m<=2` or `n-m<=4`, over an
   algebraically closed field.
3. Add Proposition 2 as the exact one-inverse faithful Green deletion test.
4. Record the Green point-signature refinement as refuted over `GF(2)` by
   A3, D4, and the lollipop, with the paired experiment/data/results above.
   This refutes the pointwise label, not FL1 or an aggregate Ringel index.
