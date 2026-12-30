# Independent audit of the strong split-basic canonicality claim

Date: 2026-08-31T11:03:20+09:00
Agent: Codex (`/root/keller_math_auditor`); recorded by the lead agent

## Audited object and scope

The auditor independently checked commit
`bdb3b1cafbcd4d85ea8a760f809aa0bb9d1dcc9a`, manuscript blob
`6c661fe3116a720a78edf727648049153bca0f47`, without reading the earlier
exposition report or the revision scratch records.  The audited statement was
the strong form for every finite-dimensional split basic algebra over an
arbitrary field, with arbitrary radical multiplication: the constructed
isomorphism in `Ho(B_infinity)` must induce Keller's specified map `Phi_A`.

The audit checked the manuscript from its cited primary sources and only then
consulted the proof notes listed in `CLAIMS.md`.  It did not assess exposition,
novelty, or publication quality.

## Verdict

**FAIL for the strong theorem.**  The weak `B_infinity` equivalence is
supported at the stated split-basic scope, but the proof does not identify its
cohomology map with Keller's canonical comparison.  No counterexample to the
theorem was found; the strong statement is open at the present evidence level.

Two major gaps occur both in the manuscript and in
`2026-08-31-084520-canonical-action-on-corrected-resolution.md`.

## Major gap 1: the Keller class is not transferred to the small resolution

Let

```text
pi_mu: Bar_E(L_mu) -> P_mu
```

be the proved dg quasi-isomorphism from the full relative bar resolution to
the corrected two-cell resolution.  Contravariance gives a homotopy
equivalence

```text
pi_mu^*: Hom_(L_mu^e)(P_mu,L_mu) -> Hom_(L_mu^e)(Bar_E(L_mu),L_mu).
```

The weak comparison constructs the small cochain `rho_mu` and proves
`F_1^mu=pi_mu^* rho_mu`.  To establish strong canonicality one must also prove

```text
[K_Keller] = [pi_mu^* rho_mu]
```

for the full-bar cochain or derived bimodule map representing Keller's tensor
action.  Equivalently, for a dg section `iota_mu` of `pi_mu`, one may prove
`[iota_mu^* K_Keller]=[rho_mu]`, or construct a homotopy between the two
full-bar representatives.

The proof supplies only an existential dg section whose arity-zero value is
prescribed.  It does not compute `iota_mu(u)`.  In the deformed case this is
load-bearing: the connection

```text
nabla(u)=sum_i f_i u partial_-(m_i)
```

allows higher bar-length corrections in a dg lift, and evaluation of the
Keller cochain on such corrections can change the transferred small
representative.

The CKWW cone homotopy verifies the local formula

```text
delta(kappa_X)=pr-theta_X(m_X,0)
```

and its external component.  It does not construct a morphism of
`L_mu`-bimodule resolutions, identify the abstract cell `u` with that
homotopy under the derived Morita bimodule, or prove that all other bar
components become null.  Thus the inference from two asserted cell values to
“Keller's restricted action is represented by `rho_mu` on `P_mu`” lacks the
resolution-level comparison that would make those values meaningful.

This is a mathematical gap rather than a missing explanatory sentence.
Possible repairs are to construct the CKWW Morita bimodule and the resulting
map of bimodule resolutions explicitly, or to give an explicit deformed
section or Hom-level homotopy inverse and calculate the transferred Keller
cochain, including all higher bar-length terms.

## Major gap 2: the suspended-cell evaluation loses a degree sign

CLW arXiv:2007.06895v3, TeX lines 3768--3778 and 3843--3882, identifies a
homogeneous cochain `phi` with the suspended coordinate by

```text
phi |-> (-1)^|phi| s^(-1) phi(u),
```

not by unsigned evaluation.  If the coordinate of a degree-`d` cochain is
`s^(-1)w`, then

```text
phi(u)=(-1)^d w.
```

The manuscript instead uses `u -> w` in all degrees.  Its own dual-basis
calculation exposes the missing sign.  From

```text
-u=sum_i f_i D(m_i),   |f_i|=1,
phi(D(m_i))=-m_i w,
```

graded left linearity gives

```text
phi(-u)
  =sum_i (-1)^d f_i phi(D(m_i))
  =(-1)^(d+1)w,
```

and hence `phi(u)=(-1)^d w`.  The displayed value is therefore wrong in odd
degree over fields of characteristic different from two.  Odd degrees occur
among the path cochains.

This sign can likely be repaired locally by stating the signed evaluation
isomorphism and recomputing the opposite and transpose conjugations.  That
local repair does not close the missing transfer in the preceding section.

## Minor source issue

The relative singular-Ext comparison is correct at the finite-dimensional
separable scope, but Wang arXiv:1801.07990v1, Theorem 3.6, literally treats
the ordinary `k`-normalized complex rather than the arbitrary
`E`-relative version used in the manuscript.  The adaptation follows from
projectivity of the separable-relative normalized bar, and CLW TeX lines
2081--2143 state the relative split-retraction version.  This is a citation
imprecision, not a theorem-level gap.

## Dependencies checked without a defect

The independent audit found no load-bearing defect in the following parts.

- The tensor-coalgebra encoding and primitive twisting identities, including
  the characteristic-two case.
- The antipode, tensor reversal, opposite, and grading transports, apart from
  the suspended-cell sign above.
- The imported square-zero `B_infinity` comparison when the signed suspended
  coordinate is used.
- The dg Leavitt differential and the image of the radical multiplication
  cochain.
- The corrected connection on `P_mu`, the identity `d^2=0`, exactness, and the
  unchanged forward bar projection.
- Finite relative semi-freeness and dg projectivity after derived Cohn
  localization, including the comparison `Theta` and the homological
  epimorphism input.
- Existence of a dg section and deformation retract.  Their existential
  nature is sufficient for the weak comparison but not for canonicality.
- The factorization and quasi-isomorphism of `F_1^mu`; this proves the weak
  split-basic `B_infinity` equivalence independently of Keller's map.
- The singular Yoneda and dg Leavitt equivalence at the stated hypotheses.
- The triangular relative-to-absolute normalization, its strict
  `B_infinity` legs, and its identity on singular Ext.
- Ordinary relative Hochschild normalization, sink deletion, the effective
  semisimple subalgebra, and the all-deleted zero case.
- The final CKWW dg Morita equivalence and Keller higher-structure transport
  at the level needed for existence of the weak equivalence.

Primary sources checked included Wang arXiv:1801.07990v1, CLW
arXiv:2007.06895v3, CKWW arXiv:2109.11278v3, Braun--Chuang--Lazarev
arXiv:1505.01146v3, Keller arXiv:1809.05121v10, Gerstenhaber--Schack
(1986), and Keller's *Derived invariance of higher structures on the
Hochschild complex*.

## Canonical implications

- The former `proved/agent` strong split-basic arbitrary-radical claim is
  withdrawn.  It is `open`, not refuted.
- The weak split-basic arbitrary-radical `B_infinity` equivalence remains
  `proved/agent`.
- The corrected dg Leavitt resolution, its semi-free realization, the weak
  linear quasi-isomorphism, and both normalization arguments remain valid
  `proved/agent` inputs.
- The manuscript at commit `bdb3b1ca` must not be described as a proof of
  Keller's specified canonical-map form.  Repair requires both the signed
  suspended-cell convention and a constructed full-bar/Morita-to-`P_mu`
  comparison.
