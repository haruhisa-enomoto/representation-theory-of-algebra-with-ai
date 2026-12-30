# Eta ladders recover first Betti numbers

Date: 2026-08-21T16:36:52+09:00
Agent: Codex (GPT-5)

## Scope

Let `A` be a basic representation-finite bound path algebra over an
algebraically closed field, let `V=A/rad A`, and let `X` run over the
nonprojective indecomposable `A`-modules.  Write

```text
alpha(X)=number of indecomposable summands of the middle term of the
         almost-split sequence ending at X,
b_1(X)=dim_k Ext^1_A(X,V).
```

Equivalently, if `Omega X` is the kernel of a minimal projective cover, then
`b_1(X)` is the composition length of `top(Omega X)`, or the number of
indecomposable projective summands, with multiplicity, in the degree-one term
of a minimal projective resolution of `X`.

This note identifies `b_1` with total multiplicity in a canonical family of
Iyama eta ladders and obtains a third exact weighted form of the magnitude
surplus.

## The injective eta ladders

For each simple module `S`, let `I(S)` be its indecomposable injective
envelope.  If `I(S)` is nonsimple, its minimal left almost-split map is the
natural quotient

```text
I(S) -> I(S)/S.
```

Iyama IV proves that `(I(S),tau^-(S))` is a Nakayama pair.  Write its eta
layers as

```text
Y^S_0=theta^- I(S),
Y^S_1=theta^+Y^S_0-I(S),
Y^S_i=theta^+Y^S_(i-1)-tau^+Y^S_(i-2)  (i>=2).
```

There is an integer `n_S` such that every layer is a nonnegative formal sum
of nonprojective indecomposables,

```text
Y^S_(n_S)=tau^-(S),             Y^S_(n_S+1)=0.
```

If `I(S)=S` is simple injective, put all its layers equal to zero.  Define
the total eta coverage multiplicity

```text
W_X=sum_S sum_i [Y^S_i:X].                              (1)
```

## Functor interpretation

Let `S^{I(S)}` denote the covariant simple functor indexed by `I(S)`.  The
projective presentation induced by the left almost-split map and the exact
sequence

```text
0 -> S -> I(S) -> I(S)/S -> 0
```

give

```text
Tr(S^{I(S)})
  = Coker(Hom_A(-,I(S)) -> Hom_A(-,I(S)/S))
  ~= Ext^1_A(-,S).                                      (2)
```

Iyama's invertible-ladder theorem identifies the semisimple radical layer of
the left side of (2) in degree `i` with the simple functors indexed, with
multiplicity, by the summands of `Y^S_i`.  Hence the multiplicity of the
simple contravariant functor `S_X` in `Ext^1_A(-,S)` is

```text
sum_i [Y^S_i:X].                                        (3)
```

Evaluation at an indecomposable `X` is exact.  Because the field is
algebraically closed,

```text
S_Y(X)=0  for X not isomorphic to Y,
S_X(X)=k.
```

Therefore (1)--(3) give the exact identity

```text
W_X=dim_k Ext^1_A(X,V)=b_1(X).                          (4)
```

Applying `Hom_A(-,V)` to a minimal projective presentation of `X` also gives

```text
Ext^1_A(X,V) ~= Hom_A(Omega X,V),
```

because `Omega X` lies in the radical of its projective cover.  This proves
the stated first-Betti interpretation.  In particular,

```text
b_1(X)>=1                                               (5)
```

for every nonprojective indecomposable `X`.

## Telescoping curvature

Put `y_i=|Y^S_i|`, the total number of indecomposable summands with
multiplicity, and set `y_{-1}=1`, `y_{n_S+1}=0`.  The eta recurrence and the
fact that translation preserves total multiplicity give

```text
sum_X (2-alpha(X))[Y^S_i:X]
  =2y_i-y_(i-1)-y_(i+1).
```

Since `y_(n_S)=1`, summing over the ladder telescopes to

```text
sum_X (2-alpha(X)) sum_i[Y^S_i:X]
  =|theta^-I(S)|.
```

Summing over the simples gives

```text
sum_X (2-alpha(X))b_1(X)=ell,                           (6)
```

because the summands of the `theta^-I(S)` count the irreducible arrows
starting at injectives, and arrow translation identifies their total number
with `ell`, the number of irreducible arrows ending at projectives.

Subtracting (6) from the source formula

```text
chi(A-mod)-rank(A)=sum_X(2-alpha(X))-ell
```

proves the exact first-Betti reduction

```text
chi(A-mod)-rank(A)
  =sum_X (alpha(X)-2)(b_1(X)-1).                        (7)
```

After terminal Drozd--Kirichenko rejection, `alpha(X)<=3`, so (7) is

```text
sum_(alpha(X)=3)(b_1(X)-1)
  -sum_(alpha(X)=1)(b_1(X)-1).                          (8)
```

Thus the remaining terminal inequality says that excess syzygy generators
at three-middle meshes dominate those at one-middle meshes.

## A local positivity which does not yet settle the sign

For an almost-split sequence

```text
0 -> tau X -> E -> X -> 0,
```

the long exact sequence obtained by applying `Hom_A(-,V)` shows

```text
b_1(X)+b_1(tau X)-b_1(E)>=0.                            (9)
```

Indeed, this difference is the sum of the dimension of the cokernel of
`Hom_A(E,V)->Hom_A(tau X,V)` and the rank of the connecting map
`Ext^1_A(tau X,V)->Ext^2_A(X,V)`.

Equation (9) is rowwise mesh subadditivity.  It does not prove (7): the
functional in (7) is the adjoint boundary sum of the mesh operator.  In the
exact terminal example `D5_quot_0`, the superlevel contributions of
`b_1-1` are `-2,3,1`; the first level is negative although their total is the
surplus two.  Any proof must therefore match eta strands globally rather
than prove positivity layer by layer.

## Computational diagnostics

The eta recurrence was evaluated directly on every terminal branching state
in the existing 75-algebra QPA corpus and on the terminal rejection of Iyama
IV, Example XDE(3).  In all of them the coverage minimum on nonprojectives was
one and the telescoped expression in (6) was exact.  It was also checked on
the terminal fixed Bongartz--Gabriel examples available through QPA and on
the parameter families `BG3(r)` and `BG4(r)` for `1<=r<=20`; all checks had
the same outcome.  These computations are diagnostics only; (4)--(7) are
proved above without a finite census.

## Source locators

- Iyama IV, the eta definition and numerical Nakayama-pair criterion:
  `references/items/arxiv/math0307392v1/source/TAU4new.tex`, lines 422--445;
  the module-category Nakayama pair is proved at lines 702--705.
- Iyama II, Nakayama pairs and their radical layers:
  `references/derived/text/iyama-tau-categories-II.txt`, published pages
  455--457; the numerical eta criterion is on published pages 474--475.
- Iyama I, invertible ladders and radical layers:
  `references/derived/text/iyama-tau-categories-i.txt`, published pages
  310--313.
- Børve--Horiatakis--Kalck, the magnitude and middle-term formulas:
  `references/items/arxiv/2607.07555v1/source/magnitude.tex`, lines 201--207
  and 493--522.

## Canonical implications

- Record (4), (6), (7), and (9) as a proved claim.
- Replace the informal eta-coverage route by the first-Betti formulation
  (8).
- Retain the campaign as open: local Ext curvature and pointwise positivity
  of `b_1-1` do not supply the required adjoint global inequality.
