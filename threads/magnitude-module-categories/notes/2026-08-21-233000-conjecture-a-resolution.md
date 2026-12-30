# Resolution of Børve--Horiatakis--Kalck Conjecture A (representation-finite algebras over an algebraically closed field)

Date: 2026-08-21T23:30:00+09:00
Agent: Claude (Fable 5), with Codex (GPT-5) claims 1--10 and parallel audit

## Statement

Let `k` be an algebraically closed field and `Lambda=kQ/I` a
representation-finite bound path algebra of rank `n`.  Then

1. `chi(Lambda-mod) >= n`;
2. `chi(Lambda-mod) = n` if and only if `Lambda` is special biserial.

Status: `proved/agent` (owner check pending).  Source of the conjecture:
arXiv:2607.07555v1, `magnitude.tex` lines 201--207.  The proof is an
assembly of repository claims and classical literature; every step is
recorded below with its evidence and its auditor.

## Notation

`S(A)=chi(A-mod)-rank(A)`.  By the source paper
(`formula with 1-meshes and 3-meshes`) and Claim 1, `S(A)=2E-A` where `E`
is the number of meshes and `A` the number of arrows of the AR quiver;
equivalently `S(A)=sum_v c(v)` over AR vertices with
`c(v)=2[v nonprojective]-indeg(v)`.  `beta(A)` is the maximal number of
nonprojective middle terms of an almost split sequence.  For a simple `E`
with idempotent `e`, `H_E` is the set of indecomposables with `E` as a
composition factor.

## Step 1 (directed deletion inequality). For every basic representation-directed `D` and every simple `E`, `S(D) >= S(D/DeD)`.

- Claim 3: `S(D)-S(D/DeD) = e(H_E) + c_E - r_E`, with `e(H_E) >= 0` and
  `e(H_E)=0` iff the hammock function `dim_E` is identically `1` on `H_E`
  (Ringel--Vossieck, *Hammocks*, §8 and §10).  `c_E` = new irreducible maps,
  `r_E` = new meshes of `(D/DeD)-mod` (Claim 5).
- Claim 8: `c_E` and `r_E` are computed sourcewise/sinkwise by the maximal
  `B`-quotient/submodule functors applied to ambient source/sink maps, with
  no cancellation (Ringel--Vossieck relative almost split sequences;
  direct proof of minimality in the audit).
- Claim 9: `c_E >= r_E`.  Proof: Scheuer's plus/minus decomposition of the
  hammock boundary, the one-point-extension almost split sequence
  (Simson--Skowronski XV.1.6) on the plus side, its dual on the minus side,
  and the side-transfer lemma (`E` not in `top p` implies `E` in `soc q`,
  by `Ext^1_D(N,E)=Hom_D(N,I(a)/E) != 0` and the Auslander--Reiten formula).
  Records:
  [`2026-08-21-110128-representation-directed-inequality.md`](2026-08-21-110128-representation-directed-inequality.md)
  and the closing note
  [`2026-08-21-232549-claim9-side-consistency-without-nakayama-pairs.md`](2026-08-21-232549-claim9-side-consistency-without-nakayama-pairs.md).

Audits (2026-08-21): Claims 3, 5, 8 — no errors (independent auditor and
Codex); Claim 9 — all steps verified against the sources except the
Nakayama-pair identification, which the closing note removes.  Independent
computational control: all 373 directed deletions of the 75-algebra corpus
and the 4,836 deletions of the D5/D6/E6 monomial census satisfy the
identity and `c_E >= r_E`.

## Step 2 (covering reduction). For every standard representation-finite `A-bar` and every primitive `e`, `S(A-bar) >= S(A-bar/A-bar e A-bar)`.

Claim 20 and its audit
([`2026-08-21-225821-covering-reduction-to-directed-case.md`](2026-08-21-225821-covering-reduction-to-directed-case.md),
[`2026-08-21-231328-covering-reduction-audit.md`](2026-08-21-231328-covering-reduction-audit.md)).

- Bongartz--Gabriel Theorem 2.9 and Bretscher--Gabriel 3.1: `A-bar=A~/G`
  where `A~` (projective vertices of the mesh category of the universal
  cover `Gamma~` of `Gamma_A`) is locally representation-finite with
  `Gamma_{A~}=Gamma~`, and `G=pi_1(Gamma_A)` is free.
- Bongartz--Gabriel Proposition 1.6: `Gamma~` carries a length function
  increasing along arrows, so `A~` is directed; every finite convex
  subcategory `D` of `A~`, or of a Serre quotient of `A~`, is a finite
  dimensional representation-directed algebra.
- Gabriel's covering theorem (LNM 903, 3.6/3.7; the group is torsion-free):
  for every finite-index normal `N <= G`, `S(A~/N) = [G:N] S(A-bar)`, and
  likewise for the Serre quotients `A~/(Gx)` covering `A-bar/A-bar e A-bar`.
- A primitive deletion changes the AR quiver only inside a finite
  Hom-neighbourhood of `H_x` (local representation-finiteness; the new
  source/sink maps are adjoint images of finitely many boundary maps).
  Residual finiteness of `G` gives `N` whose translates of this
  neighbourhood are disjoint.  Deleting the `[G:N]` lifts of `e` one at a
  time, each step equals `S(D_j)-S(D_j/(g_j x))` for a finite directed
  window `D_j` in the current quotient of `A~`.  Hence
  `S(A-bar)-S(A-bar/A-bar e A-bar)` is the average of these `>= 0` terms.

Computational control: 22 cyclic Z-covers (`S(A_m)=m S(A)` exactly) and
76 single-lift deletion steps, all nonnegative with the right total
(`.research-scratch/magnitude-module-categories/claude-cover-check/`).

## Step 3 (inequality). `S(A) >= 0` for every representation-finite `A`.

Induction on rank.  `A` and its standard form `A-bar` have the same AR
quiver (Bretscher--Gabriel 3.1, quoting Bongartz--Gabriel), hence the same
`S`, rank and `beta`; in characteristic `!= 2`, `A ~= A-bar` (BGRS).  By
Step 2, `S(A)=S(A-bar) >= S(A-bar/A-bar e A-bar) >= 0` by induction
(rank one: `k[x]/(x^m)`, surplus zero).  Monotonicity is asserted for the
standard form only.

## Step 4 (equality). `S(A)=0` implies `A` special biserial; the converse is the source paper's Theorem `thm:SpecialBiserial`.

If `S(A)=0` then `S(A-bar)=0` and, by Steps 2--3, every term
`S(D_j)-S(D_j/(g_j x))` vanishes; for the first lift, Claim 3 gives
`e(H_x)=0`, so (Ringel--Vossieck) `dim_x` is identically `1` on the
hammock of `x` in `D_1`, which contains every `A~`-module with a
composition factor at `x`.  Ranging over all objects `x`: every
indecomposable `A~`-module is thin.  For every finite convex `D` in `A~`,
all indecomposable `D`-modules are multiplicity-free, so `D` is a
representation-finite biserial algebra (Pogorzaly--Skowronski,
Proposition 1) and `beta(D) <= 2` (Skowronski--Waschbüsch 1983, Corollary
to Theorem 1, as quoted in the source's Lemma `lem:WW`(iii)).  Every mesh
of `Gamma_A` lifts to a mesh of `Gamma~`, which is a mesh of some such
`D`; hence `beta(A) <= 2`, and `A` is special biserial by `lem:WW`(iii).

## Scope and assumptions

- Field: algebraically closed, any characteristic.  (The conjecture is
  stated for an arbitrary field; the owner authorised the algebraically
  closed case.  The source's Remark `rem:fielddoesntmatter` shows the AR
  quiver and the magnitude are invariant under field extension for bound
  path algebras, so the statement for a field `k` follows whenever
  `k-bar Q/I` is representation-finite.)
- Algebras: basic (bound path algebras); connectedness is not needed since
  `S` and rank are additive.
- Nonstandard algebras (characteristic two) are handled through the
  AR-quiver isomorphism with the standard form; no statement is made about
  primitive quotients of a nonstandard presentation.

## Dependency table

| Input | Status | Where |
|---|---|---|
| `S=2E-A`, weighted mesh formulas | proved/agent (Claim 1) and source Lemma | CLAIMS 1 |
| Deletion identity, hammock excess | proved/agent (Claim 3), audited | CLAIMS 3, RV §8, §10 |
| New meshes `r_E=x_E-(p_E-1)` | proved/agent (Claim 5), audited | CLAIMS 5 |
| Relative source/sink maps, no cancellation | proved/agent (Claim 8), audited | CLAIMS 8, RV §3 |
| `c_E>=r_E` | proved/agent (Claim 9 + closing note) | CLAIMS 9 |
| Covering reduction | proved/agent (Claim 20), audited by Codex | CLAIMS 20 |
| Universal cover directed | proved/literature | Bongartz--Gabriel 1982, Prop. 1.6 |
| `A~` locally rep-finite, `Gamma_{A-bar}=Gamma_A` | proved/literature | Bongartz--Gabriel Thm 2.9; Bretscher--Gabriel 3.1 |
| Push-down preserves AR quivers | proved/literature | Gabriel, LNM 903, 3.6--3.7 |
| Free groups residually finite | classical | — |
| Thin ⇒ biserial | proved/literature | Pogorzaly--Skowronski, Prop. 1 |
| Rep-finite biserial ⇔ `beta<=2` ⇔ special biserial | proved/literature | Skowronski--Waschbüsch 1983; source `lem:WW` |
| Special biserial ⇒ equality | proved/literature (source paper) | `thm:SpecialBiserial` |

## Owner-check focus

1. Claim 9's closing note, Lemma 3 (the `Ext^1` side-transfer) and
   Lemma 4 (v)--(ix) (conventions of the one-point extension and the
   extension-by-zero of the successor-side submodule).
2. Claim 20, Section 4--5 (confinement of a deletion to a finite
   neighbourhood and the disjointness of `N`-translates).
3. Claim 3's use of Ringel--Vossieck's hammock theorem for `H_E`
   (representation-directed hypothesis).

## Canonical implications

- Record Conjecture A as resolved (`proved/agent`) in CLAIMS (Claim 21),
  LEDGER, ACTIVE, the thread index, and the settled-conjecture registry.
- The remaining nondirected routes (Claims 11--19) are no longer needed
  for the resolution; they stay as durable structure.
