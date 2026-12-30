# Bounded perfect bar and characteristic-two cup-one boundary

Date: 2026-07-24T07:57:26+09:00
Agent: codex; proof attack supplied by internal agent
`char2_brace_polarization`, independently audited by internal agent
`audit_char2_report`

## Outcome

The standard characteristic-two bar, brace, extended-hga, and
cyclic-Deligne mechanisms do not construct Claim 31's quadratic
polarization, even after finite global dimension makes the simple bar
resolution literally bounded.

The sharp countertest is

```text
A_triangle=k(1 --a--> 2 --b--> 3)/(ba),   char(k)=2.
```

It has global dimension two, Cartan determinant one, and a normalized
relative bar with no terms above degree two.  Nevertheless the top
relative Tor word has noncocommutative deconcatenation and cannot admit a
`cup_1` homotopy.  Thus the obstruction is not caused by an infinite
contractible bar tail and is not equivalent to the Cartan sign.

The Hochschild braces have the wrong variance.  Putting an hga directly
on the minimal Yoneda algebra fails on the same ordered product.  For the
Kronecker algebra, the nonzero Gerstenhaber bracket rules out the first
Franz--Kadeishvili extension of the standard brace hga and hence any full
Kadeishvili `cup_i` tower containing it.  Cyclic Deligne theory instead
takes a cyclic or Calabi--Yau orientation as input, and the Kronecker
Yoneda category has no such pairing in any degree.

These are no-go theorems for the named standard structures.  They do not
exclude a determinant-line-specific secondary operation using the actual
multiplication and finite simple resolutions.

## A literally bounded relative bar

Use left modules, the path convention

```text
a=e_2 a e_1,   b=e_3 b e_2,
```

and `S=ke_1 direct-sum ke_2 direct-sum ke_3`.  The algebra has basis

```text
e_1,e_2,e_3,a,b
```

and radical `J=k{a,b}` with

```text
J^2=0,
J tensor_S J=k(b tensor a),
J^(tensor_S 3)=0.                                  (1)
```

The indecomposable projective resolutions are

```text
0 -> P_3 -> P_2 -> P_1 -> S_1 -> 0,
0 -> P_3 -> P_2 -> S_2 -> 0,
0 -> P_3 -> S_3 -> 0.
```

In the first resolution, `P_2 -> P_1` sends `e_2` to `a` and has kernel
`kb ~= P_3`; the second map sends `e_3` to `b`.  Hence

```text
gldim A_triangle=2.
```

With simple rows and projective columns,

```text
     [1 0 0]
C =  [1 1 0],
     [0 1 1]

det C=1.                                            (2)
```

If `N=C-I`, the Ext matrix polynomial is

```text
P_A(u)=I-uN+u^2 N^2,
det P_A(u)=1.                                       (3)
```

The one-sided multiplication bar of Claim 35 has terms

```text
Bar_r=A tensor_S J^(tensor_S r)
```

and is already zero for `r>=3` by (1).  Tensoring with `S` over `A`
gives the reduced relative bar `T_S^c(sJ)`.  Its differential is zero
because `J^2=0`.

After the standard separability embedding from relative tensors to the
ordinary `k`-tensor square, reduced deconcatenation on the unique top
word is

```text
Delta_bar([b|a])=[b] tensor [a],
tau Delta_bar([b|a])=[a] tensor [b].                (4)
```

The two tensors in (4) are independent nonzero cycles.  Since source and
target differentials vanish,

```text
[d,h]=tau Delta_bar-Delta_bar
```

cannot hold for any `h`.  The ordinary `k`-tensor target is essential:
the flip is being tested after forgetting the `S`-bimodule colors.

Thus finite multiplication, perfect simples, and a literally bounded
bar do not make standard deconcatenation homotopy cocommutative.  The
obstruction survives in

```text
Tor_2^A(S,S)=k[b|a],
```

so changing a contraction of a contractible tail cannot affect it.

## The dual Yoneda obstruction

`A_triangle` is quadratic monomial and Koszul.  Its minimal Yoneda DGA
has degree-one classes `x,y` and a degree-two class `z` with, up to the
opposite convention,

```text
y x=z !=0,   x y=0.                                 (5)
```

The first hga identity is, up to the conventional overall sign and the
terms where the differential hits the inputs,

```text
d E_1(x;y)=y x-(-1)^(|x||y|)x y.                   (6)
```

Franz states the complete convention at

```text
references/items/arxiv/1907.04778v2/source/hgashc.tex,
lines 426--483.
```

The Yoneda model is minimal, so its differential is zero.  In
characteristic two, (5)--(6) would give `0=z`.  Therefore there is no hga
structure directly on this minimal Yoneda DGA which retains the Yoneda
multiplication.

This does not contradict Deligne's conjecture.  The standard braces live
on

```text
C_S^*(A,A)=Hom_(S-S)(T_S(sJ),A),
```

not on `T_S^c(sJ)` and not on `Ext_A^*(S,S)`.  The relative bar and
Hochschild-cochain identifications are recorded in

```text
references/items/arxiv/2007.06895v3/source/
  Chen-Li-Wang-2021.tex,
lines 1332--1484.
```

Dualizing relative bar chains gives scalar or dual coefficients; it does
not turn the cochain brace into a chain-to-two-chains homotopy without an
additional identification `A ~= A^*`.

## The standard extended hga is already obstructed

Let

```text
K=k(1 --a,b--> 2),   char(k)=2.
```

This hereditary algebra has `det C(K)=1`.  Since no two arrows compose,
its normalized relative Hochschild complex in positive degree is

```text
C_S^0(K,K) -> C_S^1(K,K)=End_k(k{a,b})=M_2(k) -> 0.
```

The degree-zero image is the scalar line, so

```text
HH^1(K)=M_2(k)/kI.                                  (7)
```

For

```text
D=[[1,0],[0,0]],   N=[[0,1],[0,0]],
```

the derivation bracket satisfies

```text
[D,N]=N !=0 mod kI.                                 (8)
```

Franz's additional operations `F_(k,l)=E^1_(k,l)` construct the first
`cup_1` layer on the bar of an hga.  In particular,

```text
d(-F_(1,1))(r;s)
 =r cup_1 s+(-1)^(|r||s|)s cup_1 r,                (9)
```

so the Gerstenhaber bracket must vanish in cohomology.  Kadeishvili's
larger families `E^i_(k,l)` over `F_2` give the full `cup_i` tower.
These scopes and (9) are at

```text
references/items/arxiv/1907.04778v2/source/hgashc.tex,
lines 503--548.
```

Equations (7)--(9) prove that the standard Hochschild brace hga of `K`
has no `F_(k,l)` extension preserving its braces.  Consequently it has no
full Kadeishvili extension containing that first layer.  This does not
rule out an unrelated `E_2` model or a determinant-sector operation.

## Cyclic Deligne assumes an orientation

Ward's chain model assumes a symmetric nondegenerate cyclic pairing; its
paper works in characteristic different from two.  The algebraic pairing
and categorical input occur at

```text
references/items/arxiv/1108.4976v2/source/
  cycdeligneAGT.tex,
lines 325--415, 1110--1113, and 1195--1205,
```

with the characteristic restriction at lines `102--149` and `183`.

Brav--Rozenblyum's broader theorem likewise starts with a
noncommutative orientation: a circle-invariant Hochschild-chain class
whose cap product is an equivalence.  It then constructs a framed
`E_2` structure.  The input and theorem are at

```text
references/items/arxiv/2305.10323v1/source/
  cyclic-deligne.tex,
lines 1325--1402.
```

The Kronecker Yoneda category has identities in its diagonal degree-zero
corners and a two-dimensional degree-one off-diagonal corner with no
reverse corner.  A nondegenerate cyclic pairing of degree `d` would pair

```text
E^p_(ij) with E^(d-p)_(ji).
```

The identities force `d=0`, because there is no positive diagonal Ext.
The degree-one corner would then need a degree-minus-one reverse partner,
which does not exist.  Thus no cyclic pairing exists in any degree.

In the split setting here, `S=k^n` is separable, so finite global
dimension supplies smoothness and properness.  It does not supply the
cyclic or Calabi--Yau orientation.  The cited cyclic-Deligne theorems take
that datum as a hypothesis; they do not derive it from the ordinary
algebra assumptions.

## Canonical implications

- Claim 35's bounded `A-S` bar truncation does not repair the standard
  characteristic-two `cup_1`: `A_triangle` has no bar tail at all, and
  the obstruction is a surviving top Tor class.
- The failure occurs at determinant `+1`.  It is therefore a no-go for
  standard deconcatenation, not a detector of the Cartan sign.
- Ordinary Hochschild braces have the wrong variance, direct Yoneda hga
  structure fails, the standard extended-hga layer is not universal, and
  cyclic Deligne imports an orientation absent even for the hereditary
  Kronecker algebra.
- A surviving characteristic-two proof must act on the determinant line
  or another small quotient, alter standard deconcatenation on the top
  ordered Tor class, use the actual multiplication and bounded simple
  resolutions, and join the relevant cyclic components without assuming
  a Calabi--Yau pairing.
- No Cartan determinant proof was obtained.

## Verification

The exact finite checks were rerun with

```text
uv run python \
  .research-scratch/cartan-determinant-proof/\
  char2-brace-polarization/verify_boundaries.py
```

They verify (2)--(4), the relative tensor lengths, the ordered Yoneda
product model, the Kronecker determinant, and (8) over `F_2`.  Ruff also
passes.  The global-dimension proofs, the calculation (7), and the
operadic variance deductions are mathematical arguments rather than
independent computational certifications.
