# Lead adjudication of the strong-canonicality audit

Date: 2026-08-31T11:20:28+09:00
Agent: codex (lead agent)

## Scope

I independently checked the findings that determine the verdict in the
[independent mathematical audit](2026-08-31-110320-independent-strong-canonicality-audit.md).
The audited object remains the frozen circulation manuscript at commit
`bdb3b1cafbcd4d85ea8a760f809aa0bb9d1dcc9a`, blob
`6c661fe3116a720a78edf727648049153bca0f47`.  I compared the manuscript and
the underlying canonical-action proof note directly with CLW
arXiv:2007.06895v3, CKWW arXiv:2109.11278v3, Keller
arXiv:1809.05121v10, and Wang arXiv:1801.07990v1.

This adjudication checks the two findings needed to decide whether the strong
theorem is proved, plus the reported citation mismatch.  It is not a second
complete audit of every positive dependency listed in the independent report.

## Verdict

The independent report's **FAIL for the strong theorem is correct**.  The
current proof does not establish that the weak `B_infinity` equivalence
induces Keller's specified map.  The theorem is not refuted; the
strong split-basic arbitrary-radical statement remains open.

The two decisive findings are genuine.  The suspended-cell sign is an explicit
error.  The missing transfer is a substantive proof gap, with the following
refinement: an explicit formula for a bar section is one possible repair, not
a logically necessary form of the repair.  What is necessary is a constructed
and checked comparison showing that the proposed small-resolution cochain is
the representative of Keller's derived tensor-action class.

## 1. The suspended-cell sign is wrong as written

CLW TeX lines 3771--3778 identify the suspended summand by

```text
phi |-> (-1)^|phi| s^(-1) phi(u).
```

Their lines 3851--3855 give the corresponding signed bimodule map, and lines
3879--3882 obtain the arrow formula `-alpha w`.  The manuscript instead uses
unsigned evaluation at lines 719--722 and concludes `u -> w` at lines
1361--1369.

Let `phi` have degree `d` and suspended coordinate `s^(-1)w`.  CLW's
identification gives

```text
phi(u)=(-1)^d w.
```

The same conclusion follows from the manuscript's own displayed identities.
Using `-u=sum_i f_i D(m_i)`, `|f_i|=1`, and
`phi(D(m_i))=-m_i w`, graded left linearity gives

```text
phi(-u)
  = sum_i (-1)^d f_i phi(D(m_i))
  = (-1)^(d+1)w,
```

so `phi(u)=(-1)^d w`.  Thus the unsigned cell value is false for odd `d`
outside characteristic two.  This is not vacuous because the path cochains
occur in odd as well as even cohomological degrees.

This error appears in both the manuscript and
`2026-08-31-084520-canonical-action-on-corrected-resolution.md`.  It is likely
locally repairable by imposing CLW's signed coordinate convention consistently
and then recomputing the opposite/transpose transport.  That repair does not
resolve the next gap.

## 2. The Keller-class transfer is absent

The manuscript proves a dg quasi-isomorphism

```text
pi_mu: Bar_E(L_mu) -> P_mu
```

and therefore a homotopy equivalence

```text
pi_mu^*: Hom(P_mu,L_mu) -> Hom(Bar_E(L_mu),L_mu).
```

It also constructs `rho_mu` and proves the weak-comparison identity
`F_1^mu=pi_mu^*rho_mu`.  These facts show that `rho_mu` represents the class
of the constructed weak comparison.  They do not show that this class is the
independently specified Keller class.

The missing assertion is, in one possible full-bar formulation,

```text
[K_Keller]=[pi_mu^* rho_mu].
```

At manuscript lines 1314--1319 the proof says that Keller's restricted class
may be computed on `P_mu` and then identifies the cells `v` and `u` with the
object component and the naturality homotopy.  The subsequent CKWW calculation
supplies the local cone homotopy and its external component, but it does not
prove that this homotopy is the `u` cell under the derived Morita bimodule or
that the resulting two cell values are the transfer of Keller's class.

CKWW TeX lines 1604--1711 identify
`End_SY(E)` with `L_mu^op` and their lines 1378--1465 provide the cone
homotopy.  They do not construct this Hochschild-class comparison; indeed,
CKWW line 1599 presents the relation between the singular Hochschild
`B_infinity` structure and the Hochschild complex of the singular Yoneda
category as an expectation.  Keller TeX lines 797--817 likewise make clear
that the intermediate complexes involving the right adjoint in `H=F^!G^*`
are not automatically explicit or cofibrant.

The existential dg section proved for `pi_mu` is sufficient to compute
Hochschild cohomology on `P_mu`, but only its arity-zero value is fixed.  The
deformed differential contains

```text
nabla(u)=sum_i f_i u partial_-(m_i),
```

so a lift of `u` can contain higher bar-length corrections.  Nothing in the
current proof shows that Keller's representative vanishes on, or is
cohomologically insensitive to, those corrections.

An explicit deformed section and calculation would repair the gap if it works.
It is not the only option: one could instead construct the CKWW Morita
bimodule and a compatible map of bimodule resolutions, or give a direct
derived-category diagram and homotopy proving the displayed equality of
classes.  The present text and proof note provide none of these comparisons.
Consequently this is a mathematical gap, not merely missing exposition.

## 3. The relative Wang citation is imprecise but not fatal

Wang arXiv:1801.07990v1, TeX lines 407--543, treats the ordinary
`k`-normalized singular complex.  The manuscript cites it for the
`E`-relative statement.  CLW arXiv:2007.06895v3, TeX lines 2081--2143,
states the relative split-retraction version, and the usual relative-bar
projectivity argument gives the required adaptation at the current separable
finite-dimensional scope.  This is a citation repair, not another theorem-level
gap.

## Canonical implications

- Claim 6 remains `open`: the current manuscript and proof notes do not prove
  strong canonicality for split basic algebras with arbitrary radical
  multiplication.
- The adjudication finds no counterexample and does not refute the conjecture.
- The sign error is probably local; the full-bar/Morita-to-`P_mu` comparison is
  the genuinely unresolved mathematical obligation.
- This adjudication does not independently recertify every positive check in
  the report.  The weak comparison retains its current `proved/agent` status
  from its existing evidence and the independent audit, not from a duplicate
  full audit here.
- The circulation manuscript at commit `bdb3b1ca` cannot be described as a
  proof of Keller's specified canonical-map statement.
