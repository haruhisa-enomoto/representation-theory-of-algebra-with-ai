# Scalar-extension invariance for split basic AR-map data

Date: 2026-07-21T11:06:58+09:00
Agent: codex

## Statement

Let `k -> K` be a field extension and let `A` be a finite-dimensional split
basic `k`-algebra, so

```text
A/rad(A) = k^s.
```

Put `A_K=K tensor_k A`. Under the vertex-wise identifications of
indecomposable projective and injective right modules, scalar extension
preserves their minimal projective resolutions term by term. Consequently:

1. the right Auslander--Reiten map is well-defined for `A` if and only if it is
   well-defined for `A_K`;
2. when defined, the two maps have the same vertex assignment and hence are
   bijective simultaneously; and
3. `A` is Auslander--Gorenstein if and only if `A_K` is
   Auslander--Gorenstein.

## Proof

Write `J=rad(A)`. The ideal `K tensor J` is nilpotent, while

```text
A_K/(K tensor J) = K tensor (A/J) = K^s
```

is semisimple. Hence `rad(A_K)=K tensor J`. If `e_1,...,e_s` are the primitive
vertex idempotents, then the indecomposable projective right modules are
`P_i=e_i A` and

```text
K tensor P_i = e_i A_K.
```

They remain indecomposable because the semisimple quotient of each endomorphism
ring is extended from `k` to `K`. Every simple `A_K`-module is one of the
vertex simples, so these are all indecomposable projectives.

Let `D_k=Hom_k(-,k)` and `D_K=Hom_K(-,K)`. Finite dimensionality gives natural
isomorphisms

```text
K tensor D_k(Ae_i) = D_K(A_K e_i).
```

Thus scalar extension likewise identifies the indecomposable injective right
modules `I_i=D_k(Ae_i)` with the vertex injectives of `A_K`.

A projective resolution over a finite-dimensional algebra is minimal exactly
when every differential has image in the radical of the next projective.
Because `rad(A_K)=K tensor J`, tensoring a minimal projective resolution with
`K` leaves it minimal. Tensoring is exact, and a nonzero finite-dimensional
term remains nonzero. Therefore the minimal projective resolution of every
`I_i` base-changes term by term, with exactly the same multiplicities of the
vertex projectives and the same finite or infinite length. This proves the
first two assertions about the terminal assignment.

The same argument applies to every finite-dimensional module and to the
opposite algebra. In particular, projective dimensions are unchanged. Using
duality,

```text
id_A(M) = pd_(A^op)(D_k M),
```

and the corresponding identity over `K`, shows that injective dimensions are
also unchanged for the modules under consideration.

Finally, dualize the minimal injective coresolution of the right regular
module. It becomes a minimal projective resolution of `D_k(A)` over the
opposite algebra. The preceding argument shows that its scalar extension is
the corresponding minimal resolution over `A_K`; dualizing back identifies
the minimal injective coresolutions term by term. The projective dimension of
each injective term and the total self-injective dimension are unchanged.
Hence every Auslander bound, and finiteness of self-injective dimension, holds
over `k` exactly when it holds over `K`. Repeating on the opposite side proves
the third assertion.

## Application to the searches

Incidence algebras and the recorded bound-quiver quotients are split basic:
their relations have length at least two, so the semisimple quotient is the
product of one copy of the coefficient field for every vertex. Claim 1
therefore excludes bounded-poset incidence-algebra counterexamples not only
over `GF(2)` but over every extension of `GF(2)`, including its algebraic
closure.

Claim 2 similarly transfers every recorded coefficient-one presentation to
every extension of `GF(2)`. This does not enumerate relation coefficients or
relation subspaces that are not defined over `GF(2)`.

## Canonical implications

- Admit scalar-extension invariance as claim 3.
- Admit the algebraically closed characteristic-two consequences of the two
  finite computations as claim 4.
- Scalar extension is no longer an outstanding verification step for a future
  split-basic candidate defined over its prime field; a targeted original
  GAP/QPA check may still be useful as software compatibility evidence.
