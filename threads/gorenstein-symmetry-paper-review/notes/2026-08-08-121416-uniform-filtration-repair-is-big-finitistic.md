# The uniform filtration repair is a big-finitistic hypothesis

Date: 2026-08-08T12:14:16+09:00
Agent: codex
Type: proof audit and obstruction

## Question

There is a natural way to try to repair the false use of Corollary 2.5 in
Weiqing Li, *On a proof of the Gorenstein Symmetry Conjecture*,
[arXiv:2607.28011v1](https://arxiv.org/abs/2607.28011v1).  Instead of trying
to make a simple direct summand come from one filtration factor, one could
try to prove that every factor has Gorenstein-injective dimension at most one
fixed integer `n`.  Uniformly bounded Gorenstein-injective dimension is
preserved by extensions and filtrations, and is preserved by direct
summands, so this would give the desired finite Gorenstein-injective
dimension of the simple.

This repair is formally sound after the direct-limit compatibility omitted
from v1 Lemma 3.7 is supplied.  It does not, however, provide a proof of
Gorenstein symmetry: the required uniform bound is a finitistic-dimension
hypothesis of essentially the same open strength.

## What the factors actually are

In v1 TeX lines 415--427, `U` is a set of representatives of **all** right
modules `M` satisfying

```text
Gid_Lambda(M) < infinity,    Card(M) <= kappa.
```

The set `overline(U)` additionally contains all images in a chosen projective
resolution and a chosen minimal injective resolution of every `M` in `U`.
The proof of Theorem 3.5(1), at lines 429--459, produces a retract of an
`overline(U)`-filtered module.  There is no numerical bound on
`Gid(M)` in the definition of `U`.

If one assumes a bound

```text
sup { Gid_Lambda(M) : M in U } <= n,
```

then the images added in `overline(U)` also have a uniform finite bound.  The
projective terms have finite Gorenstein-injective dimension because
`Gid_Lambda(Lambda) < infinity`, while dimension shifting along the chosen
projective and injective resolutions gives a bound depending only on `n` and
`Gid_Lambda(Lambda)`.  Li's Lemma 3.6 (TeX lines 465--469) is the finite
extension step.  The standard filtration theorem for the class `GI_m`, or a
repaired functorial version of v1 Lemma 3.7, then keeps the same uniform bound
through the transfinite filtration.  Finally, Gorenstein-injective dimension
is preserved by retracts.

Thus uniformity would repair the theorem.  The issue is obtaining it.

## Identification with a classical finitistic invariant

For a ring `R`, write

```text
FGID(R) = sup { Gid_R(M) : Gid_R(M) < infinity },
FID(R)  = sup {  id_R(M) :  id_R(M) < infinity }.
```

Holm's theorem gives

```text
FGID(R) = FID(R)
```

for every ring: Henrik Holm, *Gorenstein homological dimensions*, PhD
thesis, Theorem 2.29.  The projective analogue is Theorem 2.28 and is quoted
with its exact formula in Moradifar--Saroch,
[arXiv:2006.02182v1](https://arxiv.org/abs/2006.02182v1), TeX lines
303--324.

For an Artin algebra `Lambda`, the right big finitistic injective dimension
is the opposite-side big finitistic projective dimension:

```text
FID_right(Lambda) = Findim_left(Lambda)
                  = Findim(Lambda^op)
```

in right-module notation.  Gélinas records the two steps explicitly in
[arXiv:2004.04828v1](https://arxiv.org/abs/2004.04828v1), TeX lines
387--391: Matlis identifies big right injective finitistic dimension with
big left flat finitistic dimension, and an Artin algebra is perfect, so flat
dimension is projective dimension.

Consequently, the standard global hypothesis that would bound all of Li's
finite-Gorenstein-injective factors is precisely

```text
Findim(Lambda^op) < infinity,
```

the big finitistic-dimension condition on the opposite algebra.  Li's
one-sided assumption `Gid_Lambda(Lambda) < infinity` gives no such bound in
the paper.  Supplying it would import a conjectural finitistic assertion;
finitistic dimension is already a known route to Gorenstein symmetry.

The cardinal cutoff in `U` does not create a proved bound.  At most it asks
for a cardinal-restricted version of `FGID`; no theorem in v1 bounds that
restricted supremum from `Gid_Lambda(Lambda)`.  In particular, the fact that
every individual factor has finite dimension cannot be promoted to a
uniform integer when the filtration may have factors of arbitrarily large
finite dimension.

## Verdict

The uniform-filtration idea explains exactly what a valid replacement for
the false Corollary 2.5 would need, but it does not repair v1 under its stated
hypotheses.  It replaces the false factor-retract assertion by an unproved
uniform finitistic bound.  This obstruction is field-independent, so merely
restricting the coefficient field does not supply the missing estimate.

## Canonical implications

- A revision can validly replace Corollary 2.5 by a uniform bound on the
  Gorenstein-injective dimensions of `overline(U)`, but must prove that bound
  from the stated one-sided hypotheses.
- The standard sufficient bound is opposite-side `BigFDC`; importing it is
  not an independent proof of Gorenstein symmetry.
- The v1 proof remains invalid, and the Gorenstein Symmetry Conjecture remains
  open at the audited scope.
