# Return-module test for replacement simulators

Date: 2026-10-07T11:20:40+09:00
Agent: /root
Status: proved/agent

The ordinary line is not essential to the first evaluation calculation.
This note gives the test for a more general auxiliary algebra and return
module, and rules out removing the Euler cancellation from the selection
construction. Neither result supplies a Gorenstein-symmetry counterexample.

## General auxiliary algebra

Let B and C be finite-dimensional k-algebras, assume B and E=B tensor_k C
have finite global dimension, and let W be a finite nonzero right C-module.
Let O be a finite (E,B)-bimodule. Put

```text
T = B tensor_k W,       S = B times E,
X = O direct_sum T      (the two off-diagonal S-bimodule blocks),
R = S semidirect X,     X^2=0,
Q = T tensor_E^L O.
```

No projectivity assumption on O is needed for the calculation. Assume Q
is not derived tensor nilpotent. As before F=X tensor_S^L - alternates
the B and E factors, and F^2 on the B factor is Q tensor_B^L -.

Call W exceptional here if its scalar map k->End_C(W) is an isomorphism
and Ext_C^i(W,W)=0 for every i>0. The Ext groups use right C-modules.
Then a necessary condition for id(R_R)<infinity is that W be exceptional.
In particular, adding auxiliary projective summands to W to make it a
larger return module cannot repair the finite side if the resulting
module is not exceptional.

If W is exceptional, the exact remaining condition is that, for some
j>=0, the following particular evaluation map be an isomorphism:

```text
Q^(j+1) tensor_B^L DO
    -> (Q^j tensor_B^L DB) tensor_k (W tensor_C^L DC).       (1)
```

This is an isomorphism of complexes with their left B- and right E-actions.
The arrow is induced by O tensor_B^L DO->DE, after applying T on the
left and then Q^j. An arbitrary isomorphism between the two objects
would not suffice.

## Proof of the return-module test

Use the campaign's [evaluation-cone criterion](2026-10-07-094556-square-zero-dual-regular-test.md),
and put K=cone(X tensor_S^L DX->DS). Its diagonal blocks are

```text
K_B = cone(T tensor_E^L DT -> DB),
K_E = cone(O tensor_B^L DO -> DE).
```

Writing

```text
L_W = cone(W tensor_C^L DW -> k),
```

the first block is K_B=DB tensor_k L_W. Derived tensor-Hom duality
identifies the map defining L_W with the dual of the scalar unit
k->RHom_C(W,W). Consequently L_W=0 exactly when W is exceptional.

If L_W is nonzero, then for every j>=0 the B component of F^(2j)K
contains the nonzero complex

```text
(Q^j tensor_B^L DB) tensor_k L_W.
```

Indeed Q^j tensor DB is nonzero: DB generates D^b(B-mod), so vanishing
would force Q^j=0. A tensor product over a field of two nonzero bounded
complexes is nonzero. Thus no even iterate of K vanishes; a zero odd
iterate would also force the next even iterate to vanish. The evaluation
criterion gives id(R_R)=infinity.

If W is exceptional, K_B=0. Applying F to K_E and using associativity
gives

```text
FK = cone(Q tensor_B^L DO -> T tensor_E^L DE),
T tensor_E^L DE = DB tensor_k (W tensor_C^L DC).
```

Hence F^(2j+1)K is the cone of (1). Testing odd iterates suffices, so
the same criterion proves the asserted equivalence.

For the original radical-square-zero line and its terminal right simple
W, one has W tensor_C^L DC=S_0[length]. Formula (1) recovers the
[initial-vertex and higher-term test](2026-10-07-095017-line-simulator-evaluation-cone.md).
For a replacement C, the entire complex W tensor_C^L DC must be used;
its cohomology need not be supported at a single vertex.

## Euler cancellation cannot be removed by changing the encoding

Let B be any finite-dimensional algebra of finite global dimension with
n simple modules, let Phi be a derived tensor endofunctor of D^b(B-mod),
and let Y->V(Y) assign finite B-modules with V(Y)=0 exactly when Y=0.
Suppose H is an operation on the input objects and, for one fixed
nonzero integer c,

```text
[Phi(V(Y))] = c [V(H(Y))] in K_0(B)                         (2)
```

for every Y. Then every finite termination depth under H is at most n.
Here no additivity of the assignment V, constant dimension vector, or
sincerity hypothesis is needed.

Indeed K_0(B) is free of rank n with basis the simple modules. If A is
the linear map induced by Phi, iteration of (2) gives

```text
A^j [V(Y)] = c^j [V(H^j(Y))].
```

On the rational vector space K_0(B) tensor Q, an eventually annihilated
vector is annihilated by A^n: the nilpotent part of a linear operator
on an n-dimensional space has index at most n. Since c is nonzero
and a nonzero ordinary module has a nonzero positive class, termination
of the orbit forces H^n(Y)=0.

In particular, realizing H by a single shifted module cannot retain
unbounded finite termination. More generally, if the cohomology of
Phi(V(Y)) consists of fixed multiplicities m_i of V(H(Y)) in fixed
degrees i, then unbounded finite termination requires
sum_i (-1)^i m_i=0. The source's odd double has precisely this necessary
Euler cancellation. Splitting the selecting idempotent with extra
vertices and changing the dimension vectors does not remove this
requirement.

## Canonical implications

The search for a replacement of the ordinary line can restrict to
exceptional return modules W in this external-product setup. Formula (1)
is the finite-side discriminator for those replacements. The Euler
argument separately rules out a single-cohomology selection lift over
any fixed finite-dimensional base of finite global dimension. Neither
test excludes every alternative ordinary realization.
