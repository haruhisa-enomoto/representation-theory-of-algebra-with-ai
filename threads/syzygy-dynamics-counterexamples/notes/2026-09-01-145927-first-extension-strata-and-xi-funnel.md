# First Extension strata and the Xi-funnel near-miss

Date: 2026-09-01T14:59:27+09:00
Agent: codex
Type: construction checkpoint and computational handoff

## Outcome

No Extension-Conjecture counterexample was found in the first strata.  The
main positive outcome is an explicit transfer of the Xi--Zhang corner into a
finite-dimensional marked-loop funnel.  It reproduces the desired Pagoda
prefix

```text
dim Ext^i(S,S)=1,             0<=i<=3,
```

but the marked projective returns in degree four.  Over `Q` its multiplicity
is four.  In the derivative-zero `GF(2)` specialization the multiplicity falls
to two, but remains nonzero.  The exact finite comparison is
[`verified-computationally`](../../../results/syzygy-dynamics-counterexamples/xi-funnel-near-miss.md).

## Exact construction idea

For Xi--Zhang's local algebra attached to `F(T)=T^2`, put

```text
h_lambda=x0+lambda*x1+lambda^2*x2.
```

After passing to the opposite algebra, their annihilator calculation becomes

```text
ann_right(h_lambda)=h_(lambda^2) B.                 (1)
```

Hence the quotients `B/h_(lambda^2)B` move under syzygy by Frobenius. To turn
this into an Extension counterexample, a late syzygy of the marked simple
should be generated away from vertex one, with a column governed by
`h_lambda`. Equation (1) would then continue the resolution inside the
vertex-two corner.

The tested funnel has a marked loop `a`, bridges `b:1->2` and `c:2->1`, and
relations

```text
a^2+bc=0,
ab+b*h_lambda=0,
cb+h_lambda^2=0,
b*h_(lambda^2)=0,
rad^5=0,
```

together with the Xi--Zhang corner relations.  The first three equations make
`(b,h_lambda)` the intended away column, and the fourth tries to extend (1)
across the bridge.  QPA shows that this column is not the whole relation
kernel: mixed bridge overlaps produce additional marked generators in degree
four.  In characteristic two their multiplicity decreases but does not
vanish.

This identifies the missing equation precisely. It is not enough to retain
the corner annihilator identity. For this tested Pagoda prefix, a successful
funnel must prove both

```text
top_1 ker(P_3 -> Omega^3)=0,
the resulting away kernel has Xi-type annihilator recursion,              (2)
```

without introducing a marked generator through the relations used to enforce
(2). Equivalently, `Omega^4` must be generated away from the marked vertex;
an earlier away-supported handoff would also suffice. This is the same
handoff issue seen in the earlier quantum-exterior drift corner, but the
Frobenius corner changes the correction multiplicity and therefore supplies
genuinely new coefficient freedom.

## Closed diagnostic strata

The following scratch computations guided the construction.  They are bounded
diagnostics, not unrestricted no-go theorems.

1. The complete 625-case `GF(2)` quadratic census on the two-vertex quiver
   with one arrow in every endpoint block and radical-four truncation found no
   repeated away-supported syzygy cycle through depth 24.  Every degree-three
   escape in that census returned.
2. Varying the truncation length from four through ten in the known
   12-dimensional escape packet left its exact four-periodic profile
   `1,1,1,0` unchanged.
3. None of 80 local three-vertex socle-splice variants had both degree-three
   and degree-four marked multiplicity zero.
4. A 1,280-case characteristic-two matrix pilot with one loop, two marked
   relations, five marked relation patterns, and all 16-by-16 forward/reverse
   bridge matrices found no profile ending in `(1,1,2,0)` or
   `(1,1,2,2,0)`.  The degree-four marked multiplicities were `3`, `5`, or
   `8` on the `(1,1,2,2)` branch.
5. A one-way 16-case closed-tail splice produced only the old periodic profile
   or immediate growth; no away-supported cycle appeared through degree
   eight.

These computations live in
`.research-scratch/syzygy-dynamics-counterexamples/2026-09-01-extension-splice/`.
Only the Xi-funnel comparison has been promoted to a durable verifier.

## Next construction stratum

Before another broad search, solve the kernel equations in (2) at the level
of Peirce bimodules. The target is a presentation in which the marked
correction block is identically zero as a polynomial condition. Only then
should finite-dimensionality relations be added, preferably at auxiliary
vertices so that no pure marked-loop cutoff creates a Shamash return. The
full `GF(2)` radical reverse-transport census and the corrected degree-four
kernel are recorded in the later
[`2026-09-01-153651`](2026-09-01-153651-omega-four-correction-and-radicalization.md)
checkpoint.

## Canonical implications

- The Extension Conjecture remains open and is still the sole allocated
  target.
- The Xi--Zhang annihilator dynamics can be transplanted into an ordinary
  finite-dimensional marked-loop presentation, but the first tested funnel is
  a near-miss, not a counterexample.
- Positive-characteristic derivative-zero dynamics has a measurable effect on
  the marked correction multiplicity.  It does not by itself eliminate the
  Artinian return mechanism.
