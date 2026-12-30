# A column-augmented generator and the Frobenius restriction test

Date: 2026-10-07T12:34:11+09:00
Agent: /root
Status: proved/agent for the Ext profile and exclusion below; the regular
injective dimensions of the new candidate are open

Adding a source column to the Tachikawa generator gives a specified ordinary
endomorphism algebra outside the eventual-self-Ext-vanishing exclusion.
Its dominant dimension is exactly three. The first relative approximation
steps are accessible from the source's all-degree calculation. They do not
yet establish finite injective dimension on either side.

## The candidate

Use the frozen OpenAI Tachikawa construction over k=F_2(q,H_1,H_2), at
repository commit `adc7f1241b42e322a6451854ab7e4b4c146bf78a`. Retain its
E, X, F, and

```text
Lambda = [[E,0],[F,E]],
D_0(L)=(L,F tensor_E L,id),       D_1(L)=(0,L,0),
Z = cone(D_1(X) --v_0-> D_0(X)) in the stable GP category,
S = Lambda semidirect DLambda.
```

The actual ordinary module Z is the finite triple in the source's
`triangular.tex`, equation `t:explicit-module`; the displayed cone specifies
its stable class. Define ordinary S-modules and an ordinary algebra by

```text
U = D_0(X),
P = S tensor_Lambda U,
M = S tensor_Lambda Z,
G = S direct_sum P direct_sum M,
Gamma = End_S(G), using ordinary composition.
```

M is the source's Tachikawa module. These definitions specify a finite
algebra: the source supplies finite bimodule models, maps, and Z. P adds
one original column of the triangular construction.

Put h_m=m+1. For each m>=1 the positive Ext dimensions, with row the
source and column the target in the order (P,M), are

```text
degree 3m-1:   [[0, h_m],       degree 3m:   [[2h_m, h_m],
                [0,   0]],                      [ h_m,   0]],

degree 3m+1:   [[0,   0],
                [h_m, 0]].
```

Degree one is zero; the cases above cover every other positive degree.
Mueller's formula gives

```text
domdim Gamma = 3.                                             (1)
```

The symmetric eventual-Ext exclusion does not apply to P direct_sum M.
Moreover P is outside thick(M) in the stable category of S: every pair
of objects in thick(M) has bounded stable Hom support, whereas
Ext_S^(3m)(P,P) is nonzero for all m>=1.

## Cross-Hom before induction

Write C for the stable category of finite GP Lambda-modules, with
[1]=Omega^(-1), and put

```text
H^a = Hom_(stable E)(X,X[a]),
V^a = Hom_(stable E)(X,(F tensor_E X)[a]).
```

For P_m=k[tau_1,tau_2]_m the source gives
H^(3m)=P_m and H^(-3m-1)=DP_m for m>=0, with the other groups zero.
The triangle D_1X->U->Z->D_1X[1] and the column adjunctions give

```text
Hom_C(U,U[a])=H^a,       Hom_C(U,Z[a])=H^a.
```

For the other cross-Hom consider f^a:H^a->V^a, g |-> F(g)v_0.
This map is injective in every degree. On each supported positive or
negative polynomial group its projection into (H^a)^2 has two nonzero
scalar coefficients, by `t:projected-delta`. At zero, 1 maps to v_0
and gives an isomorphism onto V^0. The remaining boundary data are
V^(-2)=k and V^(-1)=k^2. Applying Hom_C(-,U[a]) to the triangle gives

```text
R^a := Hom_C(Z,U[a]) = coker(f^(a-1)).                        (2)
```

Thus R^(-1)=R^0=k; for m>=1,

```text
R^(3m+1)=P_m,       R^(-3m)=DP_m,
```

and the other groups vanish. Only vector-space identifications are
needed here. The source also gives Hom_C(Z,Z[a])=k for a=-1,0 and
zero otherwise.

Source locations in
`preprints/A-counterexample-to-Tachikawas-second-conjecture-September-23-2026/build/sections/`:
`triangular.tex`, identities `t:diagonal-hom`, `t:cross-hom`,
`t:fiber-hom`, `t:projected-delta`, and `t:neighboring-degrees`;
`stable.tex`, proposition `e:all-degrees`.

## Ext after induction

For finite GP Lambda-modules V,W and n>0, the argument in the source's
`transfer.tex` yields the pairwise formula

```text
Ext_S^n(S tensor_Lambda V, S tensor_Lambda W)
  = Hom_C(V,W[n]) direct_sum D Hom_C(W,V[-n-1]).              (3)
```

Indeed tensoring a complete projective resolution of V with S gives
an exact projective complex: its restriction is the direct sum of that
resolution and its Nakayama image. Induction-restriction adjunction
computes Ext into W direct_sum (DLambda tensor_Lambda W). The first
summand is positive Tate Hom. The Nakayama image of a complete
resolution of W is an exact complex of injectives; its negative tail
coresolves DLambda tensor_Lambda W. Termwise evaluation-duality
Hom_Lambda(V,DLambda tensor P_j)=D Hom_Lambda(P_j,V) identifies the
degree-n cohomology of this tail with D Hom_C(W,V[-n-1]).

For P,P both terms in (3) contribute P_m in degree 3m. For P,M the
contributions occur in degrees 3m and 3m-1; for M,P they occur in
degrees 3m+1 and 3m. For M,M both terms vanish in every positive
degree. This proves the matrices, and then (1), since G is a
generator-cogenerator over the symmetric algebra S.

## First relative approximations

Let N=P direct_sum M. The unordered pair of regular injective
dimensions of Gamma is

```text
{ 3 + G-resdim(Omega^3 N),
  3 + G-coresdim(Omega^(-3) N) }.                            (4)
```

Resolutions are preserved by Hom_S(G,-), and coresolutions by
Hom_S(-,G). Opposite algebras interchange the two dimensions, so
one finite and one infinite value meets the campaign target.
Formula (4) is Chen--Koenig's generator-cogenerator formula at dominant
dimension three, using tau=Omega^2 for symmetric S. Sources:
arXiv:1506.03337v1, proposition `left-right`, and arXiv:1608.04212v2,
theorem `theoremchekoe`.

Stable Serre duality D Hom(V,W[i])=Hom(W,V[-i-1]) gives

```text
Hom(P,Omega^3 P)=0,        Hom(M,Omega^3 P)=k^2,
Hom(P,Omega^3 M)=0,        Hom(M,Omega^3 M)=0,                 (5)
```

where these are stable Hom spaces. Thus an ordinary projective cover
of Omega^3 M is already a right add(G)-approximation. Its kernel is
Omega^4 M, and

```text
Hom(P,Omega^4 M)=k^2,       Hom(M,Omega^4 M)=0.               (6)
```

For Omega^3 P, a basis of the two maps from M, supplemented by an
ordinary projective cover, gives a right approximation. For Omega^4 M
use the analogous two maps from P. No minimality of these chosen
two-copy approximations is asserted.

Dually, all stable maps from Omega^(-3)P into P and M vanish. Its
first relative cosyzygy is Omega^(-4)P; the stable maps from this
module into M form k^2 and those into P vanish. The stable maps from
Omega^(-3)M into P already form k^2.

The remaining calculation is to continue these proper relative
resolutions using actual maps and their compositions. The Ext
dimensions do not certify termination. If Gamma refutes symmetry,
its finite regular injective dimension is at least five, by
gorenstein-symmetry-proof:9 and (1).

## The Frobenius tensor-factor exclusion

Let S_0 be finite-dimensional symmetric, C_0 finite-dimensional
Frobenius, A=C_0 tensor_k S_0, and N a finite A-module. Suppose
L=Res_(S_0)N is nonprojective and Ext_(S_0)^i(L,L)=0 for all sufficiently
large i. Then End_A(A direct_sum N) has both regular injective
dimensions infinite.

Restriction sends A-projectives to S_0-projectives and commutes with
syzygy in stable categories. The Nakayama functor nu_A twists only the
C_0-action, since DC_0 is a twisted regular bimodule and S_0 is
symmetric. Therefore Res_(S_0)(nu_A N) is isomorphic to L.

If d>=1 is the first positive self-Ext degree of N over A, finiteness
of the dimension corresponding to relative resolutions would give a
finite add(A direct_sum N)-resolution of Omega_A^(d+1)nu_A N. Restricting
it gives, up to projective summands, a finite add(S_0 direct_sum L)-
resolution of Omega_(S_0)^(d+1)L. This contradicts the shift argument
in the [symmetric exclusion](2026-10-07-105127-eventual-self-ext-vanishing-excludes-symmetric-endomorphism-rings.md):
if r is the highest nonnegative self-Hom degree of L, applying
Hom(L,-[r+d+1]) kills every constituent of such a finite resolution
but not its target. If N has no positive self-Ext, use instead the
self-orthogonal generator exclusion. Applying the argument over
A^op to DN proves infinity on the other side.

In particular the conclusion holds when the nonzero stable restriction
L belongs to thick(M_0) for a symmetric Tachikawa module M_0. Arbitrary
commuting C_0-actions on such modules do not remove the obstruction.
The column-augmented candidate escapes the eventual-Ext hypothesis.

## Canonical implications

Strengthen claim 6 by the Frobenius restriction test. Record the
all-degree Ext profile and dominant dimension of the column-augmented
generator as the current concrete candidate. Both regular injective
dimensions remain open; the next test is the continuation of (4)--(6).
No data files or algebra-engine calculations were produced.
