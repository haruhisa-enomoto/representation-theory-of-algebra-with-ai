# The coupled cubic-child product bound through dimension eighteen

Date: 2026-07-29T11:32:38+09:00

Agent: codex, with proof development by `e9_rank53` and
`e9_rank44_independent`, `e11_residuals`, and `e12_rank73`; independent
audits by `audit_e9_rank53`, `e9_rank44`, `e11_independent`, and
`audit_d34_frontier`, with reciprocal audits of the defect descents by
`e11_residuals` and `e12_rank73`

Status: proved/agent; verified-computationally for the exact finite
rank/defect sieve

## Statement and conventions

Use the coupled-child notation

```text
A<=X tensor Y,       C<=Y tensor X,
A intersect tau(C)=0,
E<=(A tensor X) intersect (X tensor C),
F<=(C tensor Y) intersect (Y tensor A),
W0=(E tensor Y) intersect (X tensor F),
W1=(F tensor X) intersect (Y tensor E).
```

Put `e=dim E` and `f=dim F`. Boundary ranks and expansion defects are
recomputed after scalar extension to an algebraic closure.

The following characteristic-free statements hold.

1. If a line `k y<=Y` has

   ```text
   h=dim(E intersect (X tensor k y tensor X)),       2h>=e,
   ```

   then `dim W0+dim W1<=ef`.
2. If `e>=7`, one reduced boundary contraction space of `E` has upper rank
   three, and the opposing boundary has upper rank
   `r<=floor((e+1)/2)`, then `dim W0+dim W1<=ef`.
3. Suppose one reduced boundary has upper rank `a` and expansion defect at
   most `a`. Put `k=e-a`. If `k>=4` and the opposing upper rank is at most
   `k-1`, then `dim W0+dim W1<=ef`.
4. The same conclusion holds under any row of the following defect-descent
   ladder, where `delta` is the selected boundary's actual expansion defect
   and `b` is the opposing upper rank:

   | `delta` | `k=e-a` | opposing rank |
   |---:|---:|---:|
   | `<=a+1` | `>=5` | `b<=k-2` |
   | `<=a+2` | `>=7` | `b<=k-5` |
   | `<=a+3` | `>=8` | `b<=k-6` |
   | `<=a+4` | `>=10` | `b<=k-8` |

Consequently, over every field,

```text
min(e,f)<=18       implies       dim W0+dim W1<=ef.  (1)
```

## A majority common-middle slice

Put

```text
H=E intersect (X tensor k y tensor X),       h=dim H,
F_L=F intersect (k y tensor X tensor Y),     s=dim F_L,
F_R=F intersect (Y tensor X tensor k y),     t=dim F_R.
```

Transversality gives `F_L intersect F_R=0`. Indeed, a nonzero common tensor
would be `y tensor z tensor y`, with `y tensor z in C` and
`z tensor y in A`, contradicting `A intersect tau(C)=0`. Hence

```text
s+t<=f.                                                (2)
```

Quotient the second tensor position in `W0` by `k y`. The kernel is

```text
(H tensor Y) intersect (X tensor F_L)
```

and has dimension at most `hs`. The image lies in the adjacent-window
overlap of the images of `E` and `F`, whose dimensions are `e-h` and
`f-s`, so Claim 14 gives

```text
dim W0<=hs+(e-h)(f-s).                                (3)
```

Quotienting the symmetric third position in `W1` gives

```text
dim W1<=ht+(e-h)(f-t).                                (4)
```

If `2h>=e`, equations (2)--(4) yield

```text
dim W0+dim W1
 <=2(e-h)f+(2h-e)(s+t)
 <=2(e-h)f+(2h-e)f
 =ef.
```

This proves statement 1. It contains both the former common-middle
hyperplane estimate and the full common-middle theorem.

## Strengthening the upper-rank-three theorem

The proof through the semiprimitive reduction is the dimension-eight proof
with `r<=floor((e+1)/2)` in place of `r<=e/2`. The nonsemiprimitive branch
is unchanged: an `R(1,1)` hyperplane gives a compression of dimension
`e-2>r`, while a two-dimensional essential target would turn a rank-two
opposing evaluation into rank `e-1>r`; the remaining rank-one evaluation
family gives a common-middle hyperplane.

In the semiprimitive branch, Atkinson's upper-rank-three theorem first
reduces the selected boundary to a minimal three-dimensional target
`C0`, so

```text
E<=X tensor C0,       dim C0=3.
```

The last-factor evaluations form a reduced operator space

```text
R<=Hom(C0,Y)
```

of upper rank at most two. Upper rank at most one gives a fixed image line
and hence a common middle. Suppose the upper rank is two. If a rank-two
evaluation has kernel line `L<=C0`, the induced opposing contraction has
rank at most `r`, and therefore

```text
U_L=E intersect (X tensor L),       dim U_L>=e-r.     (5)
```

For two distinct kernel lines `L,L'`, the spaces `U_L,U_L'` are disjoint.
Writing `D=L+L'`,

```text
dim(E intersect (X tensor D))
 >=2(e-r)>=e-1.                                       (6)
```

Every member of the selected upper-rank-three boundary sends this
intersection into the two-plane `D`. It therefore contains a source
hyperplane on which the upper rank drops to at most two, contrary to
semiprimitivity. Thus all rank-two evaluations share one kernel line.
Zariski density then makes it a common kernel of `R`, contradicting
reduction. This proves statement 2.

## The asymmetric rank-slice theorem

Let `S` be the boundary of upper rank `a` and defect at most `a`. Choose a
rank-`a` member `s` and put

```text
K=ker s,       dim K=k=e-a.
```

For every `t in S`, the simultaneous contraction belonging to the
parameter plane of `s,t` has rank at most `a+2`. Hence

```text
rank(t restricted to K)
 =rank(s,t)-rank(s)<=2.                               (7)
```

The restricted operator space on `K` has zero common kernel. After target
reduction it is therefore a reduced upper-rank-two space with source
dimension `k>=4`. The primitive alternating case has source dimension
three and cannot occur. The reduced upper-rank-two classification leaves
two cases.

First, a hyperplane of `K` is sent into a fixed target line. Tensorially,

```text
H=P tensor k c,       dim H=k-1.
```

An opposing contraction nonzero on `c` already has rank `k-1` on `H`.
The hypothesis `b<=k-1` therefore either gives an immediate contradiction
or the balanced case `b=k-1`. In the balanced case the standard
coefficientwise local-linear-dependence argument gives two alternatives:
all of `E` lies in `H`, impossible because `H<E`, or all of `E` has one
common middle line. Statement 1 then applies.

Second, the restricted operator space has an essential target
`C0` of dimension at most two, so

```text
K<=X tensor C0.
```

An injective last-factor evaluation of `C0` would induce an opposing
contraction of rank `k>b` on `K`. Thus the one-dimensional target case is
impossible, and every evaluation of a two-dimensional `C0` has rank at
most one. The evaluation family has zero common kernel, so the rank-one
space dichotomy gives a fixed image line `k y`. Consequently

```text
K<=X tensor k y tensor X.
```

Let `H_y` be the full common-middle slice containing `K`, and put
`h=dim H_y>=k`. A rank-`a` contraction shows that the selected defect
`delta` is at least `a-1`. If `delta=a-1`, the minimal-defect theorem
already proves the product bound. Hence take `delta=a`. Boundary expansion
bounds one component, say `W0`, by `kf`. If `2h>=e`, statement 1 applies.
Otherwise its componentwise calculation gives

```text
dim W1<=h t+(e-h)(f-t)<=(e-h)f<=af.
```

Thus `dim W0+dim W1<=(k+a)f=ef`. This removes the former balance
hypothesis and proves statement 3.

## Maximal-kernel defect descent

The preceding restriction has a general exact form. Let a reduced boundary
have upper rank `a` and actual expansion defect `delta`, choose a maximal
map `s`, and put

```text
K=ker s,       n=dim K=e-a.
```

Let `R` be the family of restrictions to `K`, with its parameter kernel
removed. For an `m`-plane in the quotient parameter space, choose an
equal-dimensional lift `U` disjoint from that kernel. The parameter of `s`
is one further independent direction and

```text
rank(s,U)=a+rank(R_U).
```

Consequently

```text
delta_R<=delta-a+1,       upper-rank(R)<=delta-a+2.  (8)
```

The family `R` has zero common kernel and is the actual boundary family of
the compatible child `K`. Thus (8) may be iterated on maximal kernels.

For `delta<=a+1`, `n>=5`, and `b<=n-2`, statement 3 handles
`delta<=a`, so take `delta=a+1`. Equation (8) gives upper rank at most
three and defect at most two. Upper rank three is minimal-defect and gives
an `(n-2)`-compression; the balanced case puts all of `K` in one
common-middle slice. Upper rank two is classified: `R(1,1)` is too large
for the opposing rank, while the essential-target branch either has an
injective opposing evaluation or again puts all of `K` in one middle slice.
Upper rank at most one is an impossible full compression. Hence the
configuration is impossible or a common-middle slice has dimension at
least `n`. In the nonmajority case, the component bounds are

```text
dim W0<=f(n-1),       dim W1<=fa,
```

and their sum is strictly below `ef`.

The same finite descent gives the next three rows of statement 4. Only the
new equality `delta=a+q` must be considered at rung `q`; smaller defects
are covered by an earlier rung.

- For `q=2`, the first restricted boundary has defect at most three and
  upper rank at most four. Minimal-defect branches give compressions of
  dimensions `n-3` or `n-2`. The only nonminimal rank-three branch descends
  to an `(n-3)`-kernel of defect at most one, whose smallest compression is
  `n-4`. These exceed `b<=n-5`. The only viable rank-two branch puts all of
  `K` in one middle slice.
- For `q=3`, the first restricted boundary has defect at most four and
  upper rank at most five. The rank-five and lower minimal branches, and
  the twice-restricted rank-four branch, expose compressions of dimension
  at least `n-5>b`. The rank-three/defect-four branch applies the preceding
  structural descent inside `K` and supplies a common-middle
  `(n-3)`-kernel or is impossible. Rank two supplies all of `K`.
- For `q=4`, the first restricted boundary has defect at most five and
  upper rank at most six. The rank-six and rank-five branches have
  compressions of dimension at least `n-6>b`. At rank four, defect five
  invokes the first structural descent on an `(n-4)`-kernel. At rank three,
  defects four and five invoke respectively the first and second structural
  descents on an `(n-3)`-kernel. Every viable branch therefore supplies a
  common-middle slice of dimension at least `n-4`.

At rung `q`, the viable slice in the preceding list has dimension at least
`n-q`. If it is not a majority, boundary expansion and the one-sided
middle quotient give

```text
dim W0<=f(e-delta)=f(n-q),
dim W1<=f(e-(n-q))=f(a+q).
```

Their sum is `ef`. This proves every row of statement 4.

## Exact dimension-only frontier

Order the two boundary ranks as `r>=s`. A residual has `r,s>=3`, neither
defect is minimal, and the two defects sum to less than `e`; all other
integer types are already closed by the preceding theorems. Exact
enumeration gives the staged frontier:

| Criteria used | Last dimensions with no residual | First residual `(r,s;delta_r,delta_s)` |
|---|---|---|
| first descent | `11,12` | `e=13: (4,4;6,6)` |
| through second descent | `13,14` | `e=15: (4,4;7,7)` |
| through third descent | `15,16` | `e=17: (4,4;8,8)` |
| through fourth descent | `17,18` | `e=19: (4,4;9,9)` |

Together with the established result through dimension eight and the
rank-three and asymmetric arguments at dimensions nine and ten, this proves
(1). The deterministic verifier is
[`coupled_product_defect_descent_sieve.py`](../../../experiments/cartan-determinant-counterexample/coupled_product_defect_descent_sieve.py);
from the repository root its exact invocation is

```bash
uv run python \
  experiments/cartan-determinant-counterexample/coupled_product_defect_descent_sieve.py
```

It uses Python 3.12.11 and exact integer arithmetic only; no algebra or
module backend is involved.

The first obstruction to a naive fifth rung is structural, not numerical.
At the `e=19` residual, the allowed nested chain

```text
(upper rank, defect): (3,6) -> (3,4) -> (2,2)
```

forces only an `(n-6)`-dimensional middle slice, while defect `a+5` needs
dimension `n-5`. Here both `2h=e-1` and `delta+h=e-1`. Thus the fourth rung
does not justify a general induction or the dimension-nineteen case.

## Literature locators

- M. D. Atkinson, *Primitive spaces of matrices of bounded rank. II*,
  J. Austral. Math. Soc. Ser. A **34** (1983), 306--315; field-size
  hypothesis and upper-rank-three classification at
  `atkinson-primitive-spaces-bounded-rank-ii.txt`,
  lines 47--48 and 323--329.
- C. de Seguins Pazzis, *Primitive spaces of matrices with upper rank two
  over the field with two elements*, arXiv:1405.1575v3; definitions and
  reduced/nonprimitive split at source lines
  `165--235`.

## Canonical implications

- Strengthen Claim 52 from `min(dim E,dim F)<=8` to `<=18`.
- Replace the old common-middle and rank-three clauses by the majority-slice,
  strengthened rank-three, balance-free asymmetric rank-slice, and exact
  four-rung defect-descent theorems.
- Start the next dimension-only analysis at the recorded dimension-nineteen
  residual and the one-dimension loss in the displayed nested chain.
