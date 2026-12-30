# The minimal A-infinity orientation boundary

Date: 2026-07-23T23:11:44+09:00
Agent: codex; route audited by internal agent `ainfinity_orientation` and
lead codex
Status: mixed; exact statuses are stated below

Let `S=A/J=k^n` and give

```text
E = Ext_A^*(S,S)
```

its minimal strictly unital `A_infinity` structure. For a proper augmented
`A_infinity` algebra `F` over `S`, write

```text
X_F(i,j)=sum_p (-1)^p dim_k e_j H^p(F)e_i.
```

The source-backed reconstruction statements below are made over `k=C`, the
field in Segal's cited theorem. The integral Euler-matrix calculations
themselves are field-independent.

## Exact location of the Cartan sign

**Proved/agent.** Under the thread convention,

```text
X_E = C(A)^(-T)
```

up to the fixed harmless transpose arising from left/right modules. Hence

```text
det X_E = det C(A) in {+1,-1}.
```

The sign is the determinant-line orientation class of the transition between
the projective and simple `K_0` bases, an element of
`K_1(Z)={+1,-1}`. It is invariant under `A_infinity` quasi-equivalence and
derived Morita equivalence.

The higher products contain exactly the presentation information absent from
the ordinary Yoneda product. Segal reconstructs the completed algebra from
the duals of

```text
m_r:(Ext^1)^(tensor r) -> Ext^2
```

at
`references/items/arxiv/math-0702539v3/source/arxiv-source.tex`, lines
963--981 and 1051--1055. Here the radical is nilpotent, so completion returns
`A` itself. In the graded case, Lu--Palmieri--Wu--Zhang identify the same
higher products with the defining relations at
`references/items/arxiv/math-0606144v1/source/arxiv-source.tex`, lines
152--177.

Choose the left-module Koszul-dual convention in which the double dual of
`E` reconstructs `A`. For a smooth proper augmented `F` whose completed
Koszul dual

```text
F! = RHom_F(S,S)
```

is proper, the projective/simple dual-basis calculation gives

```text
X_(F!) = X_F^(-1)
```

up to the fixed side transpose. Equivalently, the right-module convention
gives `X_(F!)=X_F^(-T)` and reconstructs `A^op`. In either convention Koszul
duality preserves the unknown determinant sign rather than fixing it. For
the `E` above, `E!` reconstructs `A` in the chosen convention.
Consequently, the assertion

> Every finite-dimensional minimal positive smooth `A_infinity` algebra with
> degree-zero part `S`, whose completed Koszul dual is finite-dimensional and
> cohomologically concentrated in degree zero, has `det X=1`

is equivalent, under the standard bar-completeness hypotheses, to the Cartan
determinant conjecture. It is a precise reformulation, not a reduction.

## Formality is a genuine positive class

**Proved/agent over `C`.** If the minimal `A_infinity` Yoneda algebra `E` is
strictly unital, `S`-augmented, and `S`-linearly formal, then
`det C(A)=1`.

Indeed, use a minimal model in which every `m_r` for `r>=3` vanishes.
Segal's reconstruction quoted above then presents the radical completion of
`A` as the completed tensor algebra on `Ext^1(S,S)^*` modulo the homogeneous
quadratic relations dual to

```text
m_2:Ext^1(S,S) tensor Ext^1(S,S) -> Ext^2(S,S).
```

The radical is nilpotent, so this completion is `A` itself. Tensor length
therefore gives `A` a positive grading with semisimple degree-zero part.
Wilson's graded Cartan theorem applies because `A` has finite global
dimension, and gives `det C(A)=1`; its grading hypotheses and determinant
corollary are at
`references/derived/text/wilson-cartan-graded-modules.txt`, lines 194--200
and 545--569.

Thus every counterexample must have a nonformal minimal Yoneda
`A_infinity` structure. The higher products are not optional bookkeeping;
they are a necessary part of any determinant-negative witness.

## Smooth positive DG algebras have no Hodge sign positivity

**Proved/literature plus exact matrix calculation.** Smoothness, properness,
positive cohomological grading, minimality, and semisimple degree zero do not
make the Euler form positive.

Let

```text
U=I+e_12,       L=I-e_21.
```

Then

```text
ULU = [ 0  1]
      [-1  0],

(ULU)^2=-I_2.
```

Take Orlov's six-factor generalized Green twisted product corresponding to

```text
K_12[2], K_21[1], K_12[2],
K_12[2], K_21[1], K_12[2].
```

The word is palindromic, so the reversal in Orlov's product convention does
not change its matrix. Orlov proves that these products are
finite-dimensional, split, smooth DG algebras with zero differential at
`references/items/arxiv/2305.19799v2/source/arxiv-source.tex`, lines
1506--1516. His Euler-matrix product formula and elementary-factor
calculation are at lines 1836--1871. The six factors give

```text
X_R=ULUULU=-I_2.
```

Every radical generator has degree one or two, so

```text
H^0(R)=k^2,       H^p(R)=0 for p<0,
```

yet the Euler form is negative definite. The Koszul dual of `R` is proper but
cannot be cohomologically concentrated in degree zero: otherwise its ordinary
projective Cartan matrix would be `(-I_2)^(-T)=-I_2`, impossible because
ordinary Cartan entries are nonnegative. Notice, however, that
`det(-I_2)=+1`: this example refutes positive-definiteness and entrywise
Hodge positivity, not a determinant-orientation theorem asserting only
`det X=+1`.

Accordingly:

- Hodge-to-de Rham degeneration supplies ranks and filtrations, not an
  integral orientation.
- DG Hirzebruch--Riemann--Roch recovers `X_R` through the Mukai pairing but
  does not turn that pairing into a positive-definite self-pairing.
- Passing to a Gram-type expression such as `X^T X` squares the determinant
  and discards the sign.

## Canonical implications

- The minimal `A_infinity` algebra locates the missing sign exactly but does
  not reduce its difficulty under Koszul duality.
- Every counterexample has nonzero essential higher multiplication after
  minimal-model gauge: its Yoneda `A_infinity` algebra is nonformal.
- Smooth/proper noncommutative Hodge theory cannot supply
  positive-definiteness or entrywise positivity without using the special
  degree-zero concentration of the Koszul dual. The example does not rule out
  a subtler determinant-orientation invariant.
