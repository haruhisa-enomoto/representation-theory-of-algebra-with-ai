# Canonical prefixes are module cuts, and the `D=4` lift is a matric Toda class

Date: 2026-08-18T17:34:46+09:00

Agent: codex; dual-resolution and source audit by internal agent
`dual_resolution`, independently audited by internal agents `d4_cellflow`,
`sign_termination`, and lead codex

## Status

The canonical reconstruction-model theorem, the two dimension shifts, and
the two-extension lifting lemma below are proved/agent over every field for a
split-basic algebra of finite global dimension. The bar/cobar and generator
inputs are proved/literature at the cited hypotheses. The rank-two terminal
description is conditional on the fixed canonical reconstruction model,
adapted composition flags, and the strong no-loop theorem. Nothing below
proves that a good common cut exists, and the Cartan determinant conjecture
remains open.

## 1. Canonical cell models and their strict submodules

Let `A` be finite dimensional and split basic, put `S=A/J=k^n`, and use the
left-module Yoneda convention

```text
e_y E^q e_x=Ext_A^q(S_x,S_y).
```

Choose a reconstruction-compatible strictly unital minimal `A_infinity`
model `E`. The canonical finite right-`E` model of the `i`th augmentation
simple is

```text
P_i=D(e_iA) twisted_tensor_S E.                         (1)
```

Its type-`j` cell space is `D(e_iAe_j)`. Thus its cell matrix is exactly
`C(A)^T`, including the transpose required by the campaign convention.

Choose a section `V=J/J^2 -> J`. The linear coaction on `D(e_iA)` is dual to
right multiplication

```text
e_iA tensor_S V -> e_iA.                               (2)
```

Higher differential terms evaluate iterated coactions through the higher
products of `E`; (2) concerns the linear coaction, not the full differential.
For an `S`-graded subspace `F<=D(e_iA)`, coefficientwise twist stability is
equivalent to

```text
F is a left A-submodule of D(e_iA)
iff F^perp is a right A-submodule of e_iA.              (3)
```

Hence strict twisted submodules of (1) are ordinary submodules of the
injective `I_i=D(e_iA)`. A given `F` is a coordinate prefix after choosing a
composition flag adapted to `F`; it need not be a prefix in an unrelated
fixed cell basis. The mirror left-`E` model uses right `A`-submodules
`G<=D(Ae_j)`. This theorem concerns the chosen canonical reconstruction
models and adapted flags, not every unidentified semifree model in Claim 44.

## 2. The double prefix is ordinary `Ext`

Write

```text
Phi(M)=RHom_A(S,M),               a right E-module,
Psi(N)=RHom_A(N,S),               a left E-module.
```

Let `F<=I_i`, let `G<=D(Ae_j)` be a right `A`-submodule, and dualize the
second inclusion to a quotient

```text
Ae_j -> L=D(G).
```

Evaluation through the classical generator `S` gives

```text
Phi(F) tensor_E^L Psi(L) ~= RHom_A(L,F).               (4)
```

The explicit twisted prefix models are semifree and therefore already
compute the derived tensor. Put

```text
Q=I_i/F,                  K=ker(Ae_j -> L).             (5)
```

Taking the two terminal quotients in (4) gives

```text
Phi(Q) tensor_E^L Psi(K) ~= RHom_A(K,Q).                (6)
```

If `eta_R in Ext_A^1(Q,F)` and `eta_L in Ext_A^1(L,K)` are the two cut
extensions, the injectivity of `I_i` and projectivity of `Ae_j` give, for
every `q>=1`,

```text
Ext_A^q(K,Q) ~= Ext_A^(q+2)(L,F),
xi |-> +/- eta_R compose xi compose eta_L.             (7)
```

Thus at global dimension four the formerly abstract double-prefix top group
is exactly

```text
Ext_A^2(K,Q) ~= Ext_A^4(L,F).                           (8)
```

This is a genuine simplification: optimizing compatible prefixes is an
incidence problem in the submodule lattices of one injective and one
projective, not an unconstrained change-of-basis problem.

## 3. The optimized rank-two terminal modules

Assume now the rank-two determinant-negative `D=4` setup of Claims 45--46,
with unique top corner `e_aE^4e_d`, `a!=d`. In the fixed reconstruction model,
maximize a cut over coaction-compatible basis changes. The right terminal
quotient and left terminal kernel then have exact Loewy presentations

```text
0 -> S_a -> Q -> S_d^r -> 0,                           (9)
0 -> S_a^s -> K -> S_d -> 0.                          (10)
```

Let their extension classes be

```text
alpha in Ext_A^1(S_d^r,S_a),
beta  in Ext_A^1(S_d,S_a^s).                          (11)
```

The central terminal array has

```text
q in Ext_A^2(S_a^s,S_d^r).                            (12)
```

The variance in (9)--(10) is important. `S_a^s` is a submodule of `K`, while
`S_d^r` is a quotient of `Q`; there is no automatic push-pull map from (12)
to `Ext_A^2(K,Q)`.

## 4. The exact two-extension lifting lemma

There is a natural edge map

```text
gamma:Ext_A^2(K,Q) -> Ext_A^2(S_a^s,S_d^r).            (13)
```

For `q` as in (12), form the two primary edge products

```text
alpha q in Ext_A^3(S_a^s,S_a),
q beta  in Ext_A^3(S_d,S_d^r).                        (14)
```

If both vanish, lift `q` to `qhat in Ext_A^2(S_a^s,Q)`. Then
`qhat beta` comes from a chosen class `c in Ext_A^3(S_d,S_a)`. Its coset

```text
omega(q)=[c] in Ext_A^3(S_d,S_a)/
  (alpha Ext_A^2(S_d,S_d^r)
   + Ext_A^2(S_a^s,S_a) beta)                         (15)
```

is independent of the lift and the chosen preimage. Two long-exact-sequence
chases give the sharp criterion

```text
q in im(gamma)
iff alpha q=0=q beta and omega(q)=0.                  (16)
```

Indeed, `alpha q=0` is precisely the condition for lifting through
`Q->S_d^r`. Restriction from `K` is possible precisely when the lifted class
annihilates `beta`. The second primary condition puts the remaining defect in
`Ext_A^3(S_d,S_a)`; changing the two choices gives exactly the two summands
in the denominator of (15).

In a chosen transferred minimal Yoneda model,

```text
+/- m_3(alpha,q,beta)                                 (17)
```

represents the coset (15). Only the coset is gauge invariant. Thus the root
component isolated in Claim 46 is exactly a matric triple-Massey, or Toda,
obstruction rather than merely an analogous higher-product term.

## 5. What this settles, and what it does not

If the right cut is one-sided top-exact, then

```text
Ext_A^4(S_d,F)=0,             Ext_A^3(S_d,Q)=0.
```

The first equality forces the relevant multiplication by `alpha` in degree
two to be surjective and in degree three to be an isomorphism. In particular,
the quotient (15) vanishes. Equation (8) also gives
`Ext_A^2(K,Q)=0` for every opposite terminal cut. Consequently (16) recovers
Claim 46's injectivity of the selected pair of degree-two edge maps.

The desired contradiction is now exact: one must choose the same adapted
right and left cuts so that

1. one cut is top-exact; and
2. a nonzero delayed relation class supplied by Claims 46--47 satisfies the
   two primary conditions (14) and has vanishing Toda obstruction (15).

Then (16) would both lift the class into `Ext_A^2(K,Q)` and force that group
to vanish.

Two simpler formulations are insufficient. If `A_0,D_0,B_0` are
two-dimensional vector spaces, the lines

```text
k(a_0 tensor d_0+a_1 tensor d_1) <= A_0 tensor D_0,
k(d_0 tensor b_0+d_1 tensor b_1) <= D_0 tensor B_0
```

both have full middle support, but their induced planes in
`A_0 tensor D_0 tensor B_0` intersect trivially. Thus a common delayed
direction does not supply the required tensor class. Likewise, Claim 44
splits `ker(tau)` modulo the common kernel into the two one-sided kernels;
the induced transfer is an idempotent projection, so merely raising relation
arity once cannot yield an infinite-filtration contradiction.

The strongest next target is therefore a same-cut, two-boundary coherence
theorem for the complete minimal bimodule resolution. Further scalar Hall
inequalities, separate one-sided survival, bare Stasheff identities, or an
unconstrained flag-variety argument do not address (16).

## Sources and audits

- Keller, *A-infinity algebras, modules and functor categories*,
  arXiv:math/0510508v3, source lines 875--890, 1107--1206, 1260--1309,
  1355--1421, and 1461--1506.
- Keller, *A remark on Hochschild cohomology and Koszul duality*,
  arXiv:1911.00965, source lines 395--498 and 510--555.
- Herscovich, *Hochschild (co)homology and Koszul duality*,
  arXiv:1405.2247, source lines 1927--1942, 2026--2038, and 2109--2188.
- Booth, *The derived deformation theory of a point*,
  arXiv:2009.01590v2, source lines 1949--1972, for the semisimple-base
  transport.
- Lu--Palmieri--Wu--Zhang, *A-infinity structure on Ext-algebras*,
  arXiv:math/0606144v1, source lines 646--700, for transferred higher
  products and Massey representatives.

The right/left conventions, both dimension shifts, the adapted-prefix scope,
the indeterminacy in (15), and the identification (17) were independently
audited. No characteristic restriction enters these statements.

## Canonical implications

- Add the module-cut and Toda-lifting theorem as Claim 49.
- Replace the vague joint-prefix target by the exact incidence criterion
  (16).
- Keep the open quantifier explicit: the theorem does not produce a common
  top-exact and delayed-crossing pair of cuts.
