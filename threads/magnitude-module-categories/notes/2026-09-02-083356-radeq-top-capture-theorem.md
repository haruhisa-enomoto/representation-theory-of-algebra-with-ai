# Radeq tops are captured on the shared ladder: Lemma L under (H1)

Date: 2026-09-02T08:33:56+09:00

Agent: Claude (Fable 5.1)

## Scope and status

Three cover-free results about a pair of radical-equality columns at
one `(3,3)` mesh, closing the "never-dim-1" gap of residue `(A)`
under the slot-freeness hypothesis (H1).  Statuses: Lemma A,
Theorem B, and Theorem C are `proved/agent`; the audit is
`verified-computationally` on 153 algebras
(`verify_radeq_capture_theorem.py`), and the broader anchoring
census is `verified-computationally` on the same strata
(`verify_radeq_top_anchoring_census.py`).

Everything below takes place in the module category of a basic
finite-dimensional algebra `A` over an algebraically closed field,
with a finite Auslander--Reiten quiver.  Nothing uses coverings,
hammocks, or von Hoehne.

## Setting

A `(3,3)` mesh is an almost split sequence
`0 -> R -> P + P' + B -> X -> 0` all of whose six arms are
monomorphisms.  A column with middle `P` is *radeq* when `P` is
projective and the upper arm `R -> P` has simple cokernel, i.e.
`R ~ rad P` and `P/R = gamma := top P`.  For two radeq columns
`P`, `P'` (automatically `P !~ P'` by multiplicity one of the arrow
`R -> P`, and hence `gamma !~ gamma'`), write `U_k = tau^{-k} P`,
`U'_k = tau^{-k} P'`, `W_k = tau^{-k} X`.

`slots(M)` is the number of indecomposable projectives having `M`
as a direct summand of their radical.

**(H1)** Every noninjective module on either line is slot-free:
`slots(U_k) = 0` and `slots(U'_k) = 0` whenever `U_k`, resp.
`U'_k`, is noninjective.

Under (H1) the recorded ladder structure holds (Claims 100, 102,
103, reproved here in the form used):

- *Thin lines.*  For `U_k` noninjective, the arrows out of `U_k`
  are one arrow `U_k -> W_k` plus `slots(U_k)` arrows to
  projectives (an arrow `U_k -> Y` with `Y` nonprojective is the
  translate of an arrow `tau Y -> U_k`; inductively the only arrow
  into `U_k` comes from `W_{k-1}`, which is noninjective whenever
  `U_k` is noninjective, since otherwise `U_k` would have no arrow
  out at all).  Hence the *line mesh*
  `0 -> U_k -> W_k -> U_{k+1} -> 0` is almost split for
  `0 <= k < m`, where `U_m =: I` is the first injective on the
  line; same for `P'` with the same rungs `W_k`.
- *K0 identity.*  `[U_k] - [U'_k] = (-1)^k ([gamma] - [gamma'])`
  (base `[P] - [P'] = [gamma] - [gamma']` since
  `rad P ~ rad P' ~ R`; induction through the shared rung).
- *Synchronized death* `m = m'` (Claim 103, Theorem 1).
- (H1) excludes the degenerate case `R ~ U_k` for `k >= 1`, since
  `R = rad P = rad P'` would carry two slots.  The audit also finds
  `R` on no forward `tau`-orbit of any radeq `P`.

## Lemma A (injective-middle lemma)

*An almost split sequence `0 -> A -> E -> C -> 0` whose middle term
`E` is an indecomposable injective has simple end term `C`.
Dually, an indecomposable projective middle forces a simple start
term.*

Proof.  `soc E = s` is simple and essential, so `s <= A` because
`A != 0`.  Let `sigma <= C` be simple.  If `sigma != C` the inclusion
`sigma -> C` is not a split epimorphism, so it lifts through the
right almost split map `E -> C` to a nonzero, hence injective, map
`sigma -> E`; its image is a simple submodule of `E`, so it equals
`s <= A = ker(E -> C)`, and the composite `sigma -> E -> C` would be
zero.  Contradiction; so `C = sigma` is simple.  QED

Consequence for the ladder: a (D1) death (`W_{m-1}` injective)
forces `dim I = 1`, so every (D1) death is a capture in the sense
of Claim 102.  A never-dim-1 ladder can only die by (D2).  (This
consequence is now superseded by Theorem C but is retained as
structure.)

## Theorem B (death-socle rule)

*Under (H1), with `m` the common death level, the boundary
injectives `I = U_m`, `I' = U'_m` satisfy*

```text
m even:  soc I = gamma,   soc I' = gamma'
m odd:   soc I = gamma',  soc I' = gamma
```

*and `m_gamma(R) = m_gamma'(R)` (composition multiplicities).*

Proof.  Write `sigma = soc I`, `sigma' = soc I'` (simple, since
`I`, `I'` are indecomposable injectives).  For simples `S`, `T`,
Cartan symmetry gives `m_S(I(T)) = dim Hom(P_S, I(T)) = m_T(P_S)`.
The K0 identity at level `m` reads
`m_S(I) - m_S(I') = (-1)^m (delta_{S,gamma} - delta_{S,gamma'})` for
every simple `S`.  Evaluate at `S = gamma` and `S = gamma'`, using
`P_gamma = P`, `P_gamma' = P'`, `[P] = [R] + [gamma]`,
`[P'] = [R] + [gamma']`:

```text
(m_sigma(R) + d(sigma,gamma))  - (m_sigma'(R) + d(sigma',gamma))  =  (-1)^m
(m_sigma(R) + d(sigma,gamma')) - (m_sigma'(R) + d(sigma',gamma')) = -(-1)^m
```

with `d` the Kronecker delta.  Subtracting,
`(d(sigma,gamma) - d(sigma,gamma')) - (d(sigma',gamma) - d(sigma',gamma')) = 2(-1)^m`;
each bracket lies in `{-1,0,1}`, so for `m` even the first is `1`
and the second `-1`, i.e. `sigma = gamma`, `sigma' = gamma'`; for `m`
odd the roles swap.  Adding the two displays then gives
`m_sigma(R) = m_sigma'(R)`, i.e. `m_gamma(R) = m_gamma'(R)`.  QED

No death typing and no dimension hypothesis is used.

## Theorem C (capture theorem)

*Under (H1), `gamma ~ U_j` or `gamma ~ U'_j` for some `1 <= j <= m`,
and likewise `gamma'`.  In particular the mesh ending at `gamma` is
the one-mesh `0 -> U_{j-1} -> W_{j-1} -> gamma -> 0` (or its primed
version): `alpha(gamma) = 1`, `gamma` is anchored, and its cokernel
occurrence at the upper arm `U_{j-1} -> W_{j-1}` is a second
occurrence distinct from `R -> P` (as `W_{j-1}` is nonprojective).*

Proof.  Let `s(M) = dim Hom(gamma, M)`, the multiplicity of `gamma`
in `soc M`.  For every almost split sequence `0 -> A -> E -> C -> 0`,

```text
s(A) - s(E) + s(C) = 1 if C ~ gamma, else 0,
```

because `Hom(gamma, -)` is exact on the sequence except at `C ~ gamma`,
where the cokernel of `Hom(gamma, E) -> End(gamma) = k` is `k`
(no automorphism of `gamma` factors through the right almost split
map).  Suppose neither line contains `gamma` at a level `j >= 1`.
Then `s` is additive on all `2m` line meshes, so
`s(U_{k+1}) - s(U'_{k+1}) = -(s(U_k) - s(U'_k))` for `0 <= k < m`, and

```text
s(I) - s(I') = (-1)^m (s(P) - s(P')).
```

The right side vanishes: a nonsimple indecomposable projective has
its socle inside its radical (a simple `S <= P` with `S` not inside
`rad P` gives `P = S + rad P` and then `P = S (+) rad P`), so
`soc P = soc R = soc P'` and `s(P) = s(P') = m_gamma(soc R)`.  The
left side is `+-1` by Theorem B: exactly one of `I`, `I'` has socle
`gamma`, and `Hom(gamma, I) = Hom(gamma, soc I)`.  Contradiction.
The same argument with `gamma'` in place of `gamma` captures
`gamma'`.  QED

Remarks.  (1) The argument is a two-line comparison of the additive
function `s`; the only inputs are the line meshes, `soc P = soc R`,
and Theorem B.  (2) Theorem B is where the two columns interact
through K0; Theorem C is where the socle information is transported
back down the ladder.  (3) The parity of the capture level is
forced by Claim 102's own/crossed rule and is consistent with the
census (own capture at even `j`, crossed at odd `j`).

## Consequence for residue (A)

Claim 93 reduced residue `(A)` to Lemma L: two radeq columns force
each radeq top to occur twice as a mono-charge.  Theorem C proves
the stronger `alpha(gamma) = alpha(gamma') = 1` under (H1).  Hence,
under (H1), a `(3,3)` mesh has at most one leaking column: a leak
column's top is an unanchored singleton, and a second radeq column
would anchor it.  The "never-dim-1 exclusion" of Claims 102/103 is
therefore closed; residue `(A)` is reduced to (H1) alone, plus the
two standing scope questions below.  Dually at `(0,0)` meshes.

## Audit (`verify_radeq_capture_theorem.py`, exit 0)

Strata `--hered --inc4 --inc5 0 29 --inc6 0 102`: 153 algebras.

```text
check                                                   result
(A) one-meshes with injective middle: end simple        173/173
(A) one-meshes with projective middle: start simple     152/152
(B) both-thin radeq pairs: synchronized death           26/26
(B) death-socle parity rule                             26/26
(B) s(P) = s(P') and s(I) - s(I') = +-1                 26/26
(C) both tops on the ladder with alpha = 1              52/52
(C') R never on the forward tau-orbit of a radeq P      0 hits
```

Pairs with at least one branched line (47) are outside the theorem's
hypothesis and are skipped by design.  A single failure in any row
would have refuted the corresponding proof.

Broader census (`verify_radeq_top_anchoring_census.py`, same
strata): all 86 radeq columns at multi-radeq meshes have
`alpha(top) = 1` and at least two mono-occurrences of the top,
INCLUDING the 29 branched columns.  So the unconditional statement
"two radeq columns anchor both tops" is empirically true beyond
(H1); a proof for branched lines is the natural next target and
would remove (H1) from residue `(A)` entirely.

## What remains open for residue (A)

1. **(H1)** itself (slot-freeness along both lines): verified 8/8 on
   leak orbits, not proved.  The branched census above suggests the
   conclusion survives without it.
2. **Leak columns have projective middles.**  All ten negative-
   surplus leak witnesses are of radeq form (leak anatomy note,
   Section 3b), but a general leak column at a `(3,3)` mesh is not
   yet proved to have a projective middle.
3. **Terminal versus ambient projectivity.**  The theorem is a
   module-category statement.  Applied in the terminal category of
   Claim 30, "projective" must mean terminal-projective; Claim 93's
   census columns are ambient-projective middles.  The two notions
   must be reconciled before residue `(A)` is declared closed under
   (H1) in the terminal setting.

## Canonical implications

- New Claim 105 records Lemma A, Theorems B and C, and the audit.
- Residue `(A)` of Claim 91's audit: the never-dim-1 exclusion of
  Claims 102/103 is closed; residue `(A)` = (H1) + items 2--3.
- The endgame map's `(L2)` status line should cite this note.
