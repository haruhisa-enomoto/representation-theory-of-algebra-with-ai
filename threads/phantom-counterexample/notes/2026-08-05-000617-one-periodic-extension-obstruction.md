# The one-periodic folded corner satisfies the Extension Conjecture

Date: 2026-08-05T00:06:17+09:00
Agent: codex

## Status and scope

This note closes the explicit folded-corner candidate from
[`2026-08-04-231438`](2026-08-04-231438-extension-categorical-pattern-and-realization-boundary.md),
but it does not close the campaign.  The new vertex has at least 21 first
self-extensions, but its self-extensions are nonzero in infinitely many
positive degrees.  Thus this algebra satisfies, rather than refutes, the
Extension Conjecture.

The proof is a reusable obstruction for **one-periodic** derived quotients.
It uses a one-sided two-cell resolution and an Euler-characteristic
divisibility argument.  It does not assert that the odd Laurent periodicity
class is Hochschild-central or that its cone is a bimodule cone.

## 1. The candidate and its local derived quotient

Retain the notation of the earlier note.  Thus

```text
A_i = End_Lambda(M_0 direct-sum X_i),
S_i = the simple at the X_i vertex,
Q_i = A_i /^L A_i(1-f)A_i,
D_i = H^0(Q_i).
```

The exact folded-corner comparison gives

```text
Q_i ~= Q_i' := tau_{<=0} W_i,
W_i = RHom_X(F_i,F_i) tensor C[t,t^{-1}],    |t|=1,
RHom_{A_i}(S_i,S_i) ~= RHom_{Q_i'}(k,k),
```

where `k=D_i/rad(D_i)=C`.  Moreover, `D_i` is finite-dimensional and
local, and the protected 21-dimensional subspace of
`Ext_X^1(F_i,F_i)` injects into `rad(D_i)/rad(D_i)^2`.  In particular,

```text
dim_C D_i >= 22.
```

Every `H^j(Q_i')` is finite-dimensional, because the total self-Ext of
`F_i` is bounded and finite-dimensional.

## 2. Eventual Ext-vanishing would make the residue field perfect

We use the following elementary local-dg lemma.

**Lemma.**  Let `Q` be a nonpositive augmented dg algebra such that `H^0(Q)`
is a finite-dimensional local algebra with residue field `k`, and every
`H^j(Q)` is finite-dimensional.  If `RHom_Q(k,k)` is finite-dimensional in
total, then `k` belongs to `per(Q)`.

**Proof.**  A minimal semifree resolution `P -> k` exists with

```text
P^natural = direct-sum_{r>=0} Sigma^r(Q^natural)^{m_r},
d(P) subset P ker(Q -> k),
```

and each `m_r` finite.  Apassov's construction is reproduced in
arXiv:1309.0304v3, `arxiv-source.tex` lines 381--515.  Minimality makes the
differential of `Hom_Q(P,k)` zero, so each semifree generator contributes a
basis vector to `Ext_Q^*(k,k)`; the calculation is written explicitly at
lines 1158--1186.  Finite total self-Ext therefore leaves only finitely many
generators, and `P` is a finite semifree, hence perfect, resolution.  QED.

This lemma is a direct consequence of the displayed construction.  It does
not use the withdrawn paper's false claim that a certain derived quotient has
finite-dimensional total cohomology, and it is recorded here as
`proved/agent`, not as support for that paper's main theorem.

For the ordinary finite-dimensional algebra `A_i`, every individual
`Ext_{A_i}^n(S_i,S_i)` is finite-dimensional and negative self-Ext vanishes.
Consequently, if the positive self-extensions were eventually zero, then
`RHom_{Q_i'}(k,k)` would be finite-dimensional in total.  The lemma would
give

```text
k in per(Q_i').
```

## 3. The one-sided Laurent resolution

Put `u=1 tensor t^{-1}`.  Signed right multiplication by `u` is a morphism
of left dg `Q_i'`-modules

```text
rho_u : Q_i'[1] -> Q_i'.
```

For a homogeneous element, the usual sign in right multiplication makes
`rho_u(aq)=(-1)^{|a|}a rho_u(q)`.  On cohomology it is, up to this sign,
multiplication by `t^{-1}`:

```text
H^{n+1}(Q_i') -> H^n(Q_i').
```

This is an isomorphism for every `n<0`, by the Laurent model, while the
source in degree zero is zero.  Hence there is a quasi-isomorphism of left
`Q_i'`-modules

```text
Cone(Q_i'[1] --rho_u--> Q_i') ~= D_i.
```

The cone need not be a `Q_i'`-bimodule resolution.  A left-module resolution
is exactly what is needed below to compute the underlying complex of a
derived tensor product.

Assume for contradiction that `k in per(Q_i')`, and set

```text
Y = k tensor^L_{Q_i'} D_i.
```

Extension of scalars sends `per(Q_i')` to `per(D_i)`, so `Y` is a perfect
right `D_i`-complex.  Forgetting the right `D_i`-action and using the
two-cell left-module resolution above gives

```text
Y ~= Cone(0 : k[1] -> k) ~= k direct-sum k[2]
```

as a complex of vector spaces: the augmentation kills `u`.  Therefore

```text
chi_C(Y)=2.
```

On the other hand, every finitely generated projective module over the
finite-dimensional local algebra `D_i` is free.  The vector-space Euler
characteristic of every object of `per(D_i)` is consequently divisible by
`dim_C D_i`.  Since `dim_C D_i>=22`, it cannot equal `2`.  This contradiction
shows that `k` is not perfect over `Q_i'`.

## 4. Consequence and sign guardrail

We have proved

```text
Ext_{A_i}^n(S_i,S_i) != 0 for infinitely many n>0.
```

Together with `dim Ext_{A_i}^1(S_i,S_i)>=21`, this puts the explicit
folded-corner algebra on the positive side of the Extension Conjecture.

The degree-minus-one element `t^{-1}` is not graded-central: in
characteristic zero an odd graded-central element squares to zero, whereas
`t^{-1}` is invertible in the Laurent model.  KLS explicitly note that
`C[t,t^{-1}]` with `|t|=1` is not graded-commutative at
arXiv:2608.00177v1, `draft6.tex` lines 1750--1753.  Thus Booth's
Hochschild-central bimodule periodicity theorem must not be invoked with
period one here.  The valid argument is the one-sided resolution above.

This also identifies a concrete escape route.  For an even-period compiler,
tensoring the analogous cone gives Euler characteristic zero rather than
two, so this particular divisibility obstruction disappears.  Constructing
and auditing such a compiler is the next Extension branch; it is not a
counterexample yet.

## Canonical implications

- Replace the open weighted-Koszul-dual status of the explicit
  one-periodic algebra `A_i` by a proof that it satisfies the Extension
  Conjecture at `S_i`.
- Retain the categorical bounded self-Ext object and the exact folded-corner
  comparison as reusable inputs.
- Exclude one-periodic local corners of dimension not dividing `2` from the
  Extension-counterexample search.
- Investigate even-period folding, where the Euler obstruction vanishes.
