# The negative D5 rings are not higher-Gorenstein inputs

Date: 2026-08-10T11:30:19+09:00

Agent: codex

## Status

The complete 34-algebra exclusion below is verified-computationally over
`GF(3)`.  The inference from the displayed syzygy recurrence to infinite
projective dimension, and hence failure of right and Iwanaga--Gorensteinness,
is proved/agent.  No Cartan counterexample is obtained.

## 1. The proposed two-stage compiler

The type-`D5` screen in Claim 83 produced 34 explicit singular algebras

```text
B_N=End_A(N)^op
```

with `det C(B_N)=-1`.  Their singularity is controlled by a finite relative
transition graph.  This suggested a noncircular composition with Claim 75:
if some `B_N` were CM-finite Iwanaga--Gorenstein of dimension at least three,
then its CM-Auslander algebra would automatically have finite global
dimension, and its determinant would be decided by the stable-mesh sign.

This is a genuine theory-first bridge: the first stage supplies a singular
orientation-reversing algebra, and the CM-Auslander construction would
resolve it without requiring the singular quotient itself to have finite
global dimension.

## 2. Complete failure by injective doubling

For each of the 34 negative omitted sets from Claim 83, the verifier
reconstructs the endomorphism algebra as a quiver algebra with complete
relations.  In QPA's presentation orientation it then finds an
indecomposable injective right module `I` and an integer `r in {2,3,4}` for
which

```text
Omega^(r+4)(I) isomorphic_to Omega^r(I)^2,             (1)
Omega^r(I) != 0.
```

Minimal projective covers and syzygy are additive on direct sums.  Applying
`Omega^4` repeatedly to (1) gives

```text
Omega^(r+4m)(I) isomorphic_to Omega^r(I)^(2^m)
```

for every `m>=0`.  Hence `pdim(I)=infinity`.  Thus one of the two
self-injective dimensions is infinite and the algebra is not
Iwanaga--Gorenstein.  Passing between `End_A(N)` and
`B_N=End_A(N)^op` only exchanges the two sides and does not affect this
conclusion.

The recurrence occurs at degrees

```text
2 -> 6:  2 algebras,
3 -> 7: 16 algebras,
4 -> 8: 16 algebras.
```

This covers all 34 negative rings, of ranks 8--12 and dimensions 29--61.
The exact matrices, injective indices, and syzygy dimension vectors are in
the ignored output; the durable verifier and summary are
[`cluster-tilted-d5-negative-gorenstein-screen-gf3.md`](../../../results/cartan-determinant-counterexample/cluster-tilted-d5-negative-gorenstein-screen-gf3.md).

## 3. Construction consequence

The D5 negative orientation cannot simply be passed through the CM-Auslander
compiler.  More strongly, the obstruction is not confined to the simple
modules used in the first-stage global-dimension test.  The same branching
reappears in an injective resolution as a four-step doubling operator, so the
candidate fails the defining higher-Gorenstein input condition itself.

This identifies the precise deformation target.  A successor should retain
the negative quotient or Cartan orientation while replacing the doubling
branch by a finite Gorenstein tail.  Merely shortening one relative
resolution or deleting one transition edge is insufficient unless it also
makes every injective have finite projective dimension.

The most structured available source of such finite tails is the replicated
minimal Auslander--Gorenstein construction: a twisted fractionally
Calabi--Yau algebra `C` produces explicit replicated algebras `C^(ell-1)` of
known Gorenstein dimension `ell+m-1`.  The relevant literature input is
Chan--Iyama--Marczinzik, arXiv:2604.19582v1, source lines 326--399 and
619--733.  The remaining nonformal test is whether a nonmonomial,
CM-finite member can carry the required negative projective-boundary/stable-
mesh mismatch.  The replicated dual numbers are explicit but their ordinary
module enumeration already grows rapidly; they should be treated through
their Gorenstein-projective description, not by a full module census.

## Canonical implications

- None of the 34 determinant-`-1` endomorphism rings from the cluster-tilted
  `D5` host is Iwanaga--Gorenstein.
- Every one has a right-injective four-step syzygy-doubling certificate, so
  the exclusion is exact rather than bounded.
- The direct two-stage route “negative D5 ring, then CM-Auslander algebra” is
  closed.
- The next higher-Gorenstein construction must repair injective branching as
  well as the original relative-resolution cycle.
