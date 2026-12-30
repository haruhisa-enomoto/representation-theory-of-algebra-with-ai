# Coordinate arrow modules have an exact rank recurrence detector

Date: 2026-07-30T01:51:00+09:00

Agent: codex

Status: proved/agent

## Setup

Let `A=kQ/I`, where `Q` is the loopless two-vertex quiver with arrow
spaces

```text
V: 0 -> 1,       W: 1 -> 0,
```

and `I` is admissible. Work with right modules, row-action matrices, and
left-to-right path multiplication. Fix a nonzero functional
`ell:V->k`. Define the coordinate module `M_ell` by

```text
(M_ell)_0=(M_ell)_1=k,
v acts by ell(v) for v in V,
w acts by 0 for w in W.
```

Every path of length at least two contains a `W`-arrow and hence acts by
zero. Since `I` is contained in the square of the arrow ideal, `M_ell` is
an `A`-module. An endomorphism consists of one scalar at each vertex, and
any arrow on which `ell` is nonzero forces the two scalars to agree.
Therefore

```text
End_A(M_ell)=k.
```

Choose `a in V` with `ell(a)=1`, a basis
`u_1,...,u_(p-1)` of `ker(ell)`, and a basis
`w_1,...,w_q` of `W`. For a right module `N`, write

```text
X=N(a),       U_i=N(u_i),       Y_j=N(w_j).
```

If `dim N=(d_0,d_1)`, then `X,U_i` are `d_0` by `d_1`
matrices and `Y_j` is `d_1` by `d_0`. Form

```text
C_N = [ U_1 ... U_(p-1) | X Y_1 ... X Y_q ],

D_N = [ U_1
        ...
        U_(p-1)
        Y_1 X
        ...
        Y_q X ],

T_N = [ C_N  X
          0   D_N ].
```

Here the first display is a horizontal concatenation, the second is a
vertical concatenation, and the zero block has the unique compatible size.

## Rank theorem

Let

```text
beta_N:
Hom_A(M_ell,N) x Hom_A(N,M_ell) -> End_A(M_ell)=k
```

be the composition pairing. Its rank means the matrix rank of this bilinear
form, equivalently the rank of the induced linear map from either factor to
the dual of the other. Then

```text
rank(beta_N)=rank(T_N)-rank(C_N)-rank(D_N).
```

Consequently the following are equivalent:

```text
M_ell is a direct summand of N;
beta_N is nonzero;
rank(T_N)>rank(C_N)+rank(D_N).
```

More precisely, the common rank is the Krull--Schmidt multiplicity of
`M_ell` in `N`. Indeed, write
`N~=M_ell^r direct_sum N'`, where `M_ell` is not a summand of `N'`.
Every composite through `N'` is zero: a nonzero one would be an invertible
element of `End(M_ell)=k` and would split `M_ell` from `N'`. On the
`M_ell^r` summand the pairing is the standard dot product on `k^r`, of
rank `r`.

In particular, if the last inequality holds for
`N=Omega^d(M_ell)` with `d>0`, then Claim 44 gives
`pd_A(M_ell)=infinity`.

## Proof

A map `f:M_ell->N` is determined by the row vector
`v=f_0(1) in N_0`. Arrow compatibility gives

```text
f_1(1)=vX,       vU_i=0,       vX Y_j=0.
```

Thus

```text
Hom_A(M_ell,N)={v in k^(1 by d_0):vC_N=0}.
```

A map `g:N->M_ell` is determined by the column `c` representing its
vertex-one functional. Its vertex-zero functional is `Xc`, and arrow
compatibility is

```text
U_i c=0,       Y_j Xc=0.
```

Hence

```text
Hom_A(N,M_ell)={c in k^(d_1 by 1):D_Nc=0}.
```

For such `v,c`, the composite is multiplication by the scalar `vXc` at
both vertices.

For arbitrary compatible matrices `C,X,D`, put

```text
T=[C X;0 D].
```

Splitting the domain of `D` into `ker(D)` and a complement shows

```text
rank(T)-rank(C)-rank(D)
 =rank(ker(D) -> coker(C), c |-> Xc mod image(C)).
```

Indeed, the complement contributes `rank(D)` dimensions detected by the
bottom component, while the bottom-zero image is
`image(C)+X ker(D)`. The left kernel of `C` is the full dual of
`coker(C)`, so the displayed induced-map rank is exactly the matrix rank of
`(v,c)|->vXc`. This proves the formula.

If the pairing is nonzero, some composite is a nonzero scalar multiple of
`id_(M_ell)` and is invertible; rescaling one map supplies a splitting.
Conversely, an inclusion and projection for a direct summand have composite
the identity.

## Independence of choices

Changing the bases of `ker(ell)`, `W`, `N_0`, or `N_1` performs
invertible row and column operations and preserves the rank excess. If the
normalized lift is changed from `a` to `a+u`, put `U=N(u)`; then
`U` is in the span of the `U_i`. For `X'=X+U`,

```text
col(C_N')=col(C_N),       row(D_N')=row(D_N).
```

The first equality uses `UY_j`, whose columns lie in `col(U)`, and the
second uses `Y_jU`, whose rows lie in `row(U)`. Thus the kernels and
cokernels in the block-rank formula are unchanged. Moreover `Uc=0` on
`ker(D_N)`, so the induced map is unchanged as well. Scaling `ell` gives
an isomorphic module. The criterion therefore depends only on the line
`[ell] in P(V^*)`.

## Construction from presentation data

Let `J=rad(A)`, and let
`\widetilde U subset e_0Je_1` be the arrow-space lift of
`ker(ell)`. The projective cover `e_0A->M_ell` has kernel

```text
K_ell=\widetilde U A+e_0J^2=\widetilde U+e_0J^2.
```

Choose endpoint-homogeneous lifts `g_s` of a basis of
`K_ell/K_ell J`. Its minimal projective cover is

```text
direct_sum_s e_(target(g_s))A -> K_ell,
(b_s) |-> sum_s g_s b_s,
```

and its kernel is `Omega^2(M_ell)`. Quotient multiplication matrices,
kernel bases at the two vertices, and restricted arrow multiplication
therefore construct `C,D,T` exactly from a bound-quiver presentation. This
requires neither a Krull--Schmidt decomposition nor bases for the two Hom
spaces. It does still require the relevant syzygy.

## Conditional flat-family certificate

Let a presentation family be parametrized by a commutative ring `R`. Work
on a chart where:

1. the algebra has the asserted flat dimension;
2. a relative minimal resolution specializes correctly through degree `d`;
   and
3. `Omega^d(M_ell)` is represented by free vertex modules with arrow
   matrices over `R` or the chart localization.

Form `C,D,T` over this ring. If

```text
I_(r+1)(C)=0,
I_(s+1)(D)=0,
I_(r+s+1)(T)=R,
```

then every fiber in the chart satisfies

```text
rank(C)<=r,       rank(D)<=s,       rank(T)>=r+s+1,
```

so `M_ell` splits from every specialized `Omega^d(M_ell)`. Here `I_r`
denotes the ideal of `r`-minors. To certify the exact constant ranks
`r,s`, also require `I_r(C)=R` and `I_s(D)=R`, with the usual rank-zero
convention.

When the ranks vary, the zero-excess locus must be stratified over the
possible pairs `(rank(C),rank(D))`, or described by an equivalent finite
determinantal construction. Over a finite field, field equations can then
be added to prove that this locus has no rational point. An integral
unit-ideal calculation gives an all-characteristic conclusion only where
the flatness, relative-minimality, and chart hypotheses also hold; a
localized certificate covers only fibers on which its denominator is
nonzero.

## Use in the hunt

For the coordinate module in Claim 56, this theorem gives a basis-free
rank-excess reformulation of the already certified composition-pairing
test. It does not by itself extend that binary one-orbit computation to
other P9666 orbits or to arbitrary fields.

The pointwise test removes the need for Krull--Schmidt decomposition. A
naive Python replay is not a production speedup because syzygy construction
remains necessary and matrix conversion plus binary elimination outweighs
the saved Hom calculations. Its main prospective value is instead a
symbolic constant-pivot syzygy chart: three determinantal identities could
then close a whole tail family without representative-by-representative QPA.
Such a chart, or a measured native-QPA bottleneck, should precede runner
integration.

## Canonical implications

- Add the exact detector as Claim 57, depending on Claim 44.
- Record symbolic syzygy charts as the remaining implementation opportunity;
  do not treat this theorem as a wider P9666 closure.
