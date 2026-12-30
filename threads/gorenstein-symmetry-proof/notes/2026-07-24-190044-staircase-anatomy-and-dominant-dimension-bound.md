# Stratum P-8: staircase anatomy; counterexamples have dominant dimension at most n

> Scope update (2026-09-09): the [canonical tilting completion](2026-09-09-020650-canonical-tilting-completion-excludes-the-equality-staircase.md)
> proves that pd Z_j≤j, j≥pd DA, forces Gorenstein symmetry.
> Thus the hypothetical whole-module equality staircase discussed below
> cannot occur. The conditional construction from an individual low-pd
> summand alongside high-pd summands remains valid. Historical numbering
> is retained in this note.

Date: 2026-07-24T19:00:44+09:00
Agent: claude

Standing notation as in P-2..P-6. "Staircase algebra" = hypothetical
GSC counterexample: `id(_A A) = n >= 2`, `X = Ω^n Q` nonprojective
(claim 13 gives `id(Ω^j Q) >= j` for all `j >= n`). "Exact staircase"
= the flavor `m = id(X) = n` (then `id(Ω^j Q) = j` exactly).

## 0. Field normalization

The campaign goal permits any base-field assumption. Standing choice
from this stratum on: `k` algebraically closed where convenient. All
strata so far are field-free; `k = k̄` is a free extra resource
(dimension counting, one-dimensional endomorphism rings of simples),
not a restriction of the achieved scope.

## 1. Why no computational stratum

The interesting direction of claims 12-13 cannot be exercised on any
verifiable example: an algebra passes the machinery nontrivially only
if `X` is nonprojective, i.e. only if it already refutes GSC. On
every known algebra with a finite side, `X` is projective and every
statement collapses to trivial truth. The testable pieces (Lemmas
T1, T2, B) are elementary and were verified inline. Additionally the
repository's `lib/*_qpa.py` modules are facades over a `qpa` engine
that is not present, and GAP/QPA is not a live backend (owner
directive 2026-07-22). Building a fresh engine to test only trivial
directions is negative expected value; skipped.

## 2. Theorem Q: dominant dimension of a counterexample is at most n

Inputs, all audited: FGR75 Theorem 3.7 window symmetry (P-7,
Kvamme--Marczinzik Theorem 17): for every window length `w`,
`id P_k(D(A)_A) <= k` for all `k < w` iff `pd I^k(A_A) <= k` for all
`k < w`; the identification `pd(_A J^k) = id(T_k)` for
`J^k = D(T_k)` the terms of the minimal left injective coresolution
of `_A A` and `T_k = P_k(D(A)_A)`; claim 10 (Auslander--Reiten 1994:
all-`k`-Gorenstein + one finite side implies the other); dominant
dimension is left-right symmetric (classical, B. Mueller 1968; cf.
Hoshino, Osaka J. Math. 26 (1989), in the ingested bibliography).

**Theorem Q.** Let `A` be a GSC counterexample with finite side
`id(_A A) = n`. Then `domdim(A) <= n`.

Proof. Let `d = domdim(A)`, computed on the minimal injective
coresolution `0 -> A_A -> I^0 -> I^1 -> ...`: the terms `I^k` are
projective-injective for `k <= d - 1`. Suppose `d >= n + 1`. Then
`pd I^k = 0 <= k` for all `k <= n`, so the right window condition
holds at length `n + 1`; by FGR75 the left window holds at length
`n + 1`: `pd J^k <= k` for `0 <= k <= n`. Since `id(_A A) = n`, the
left coresolution has no terms beyond `J^n`, so windows of every
length hold on the left, hence (FGR75 again, each length) on the
right: `A` is `k`-Gorenstein for all `k`. Claim 10 then forces
`id(A_A) < ∞`, contradicting the counterexample. So `d <= n`. QED

Complementary fact (P-7 assembly, Kvamme--Marczinzik Props 18(ii) +
21(ii) applied to `A^op`, plus domdim symmetry): `domdim(A) = ∞`
with `id(_A A) < ∞` forces `A` selfinjective. Theorem Q is the
quantitative strengthening: not only is `domdim` finite on a
counterexample, it is at most the finite side. Contrapositive
known-class addition: **GSC-direction holds for every algebra with
`domdim > id(_A A)`** — e.g. all algebras with `domdim > n` in the
`id = n` stratum; at `n = 2` any counterexample has
`domdim ∈ {0, 1, 2}`.

Corollary (window failure position). On a counterexample the
Auslander window fails at some position `j_0 <= n` on both sides
(claim 10 + FGR75), and the right failure position is `>= domdim`.
So `domdim <= j_0 <= n`: the coresolution of `A_A` acquires a
non-projective injective term at latest at position `n`, and its
first "too-deep" term (`pd I^{j_0} > j_0`) sits between `domdim`
and `n`.

## 3. Anatomy of an exact staircase at n = 2

Forced facts for `id(_A A) = 2`, `X = Ω^2 Q` nonprojective,
`m = id X = 2` (each with its source):

1. `id(Y_j) = j` and `Y_j ≠ 0` for all `j >= 2`; `pd Y_j = ∞` for
   all `j >= 0` (claim 13; `pd Y_0 = pd Q = id(A_A) = ∞`; for
   `j >= 2`, `Y_j ∈ ⊥A` nonprojective and Lemma T1).
2. `X` is reflexive (claim 12.2: `m = n` makes sub-target (A)
   automatic), semi-Gorenstein-projective, not
   Gorenstein-projective (GP with finite `id` is projective), not
   `3`-torsionfree: `Ext^{1,2}_{A^op}(Tr X, A) = 0`,
   `Ext^3_{A^op}(Tr X, A) ≅ D(st-End X) ≠ 0`.
3. Uniform Ext tower: with `V := st-End(X) ≠ 0`,
   `Ext^i_{A^op}(X^*, A) ≅ D(V)` for every `i >= 1` (telescope
   Lemma H + P-4 dictionary + Lemma P1). Hence `pd X^* = ∞`, and
   `X^* ∈ Ω^∞(mod-A^op)` (chains `(D_k)`): `A` is **not right
   Co-Gorenstein**, with `X^*` an explicit witness.
4. Persistent diagonal: `st-Hom(X, Y_j) ≅ V` for all `j >= 2`,
   `= 0` for `j = 0, 1` (Lemma P1 + torsionfreeness).
5. Witness simples: `W := {S simple : Ext^3(S, Y_3) ≠ 0}` is
   nonempty and equals `{S : Ext^j(S, Y_j) ≠ 0}` for every
   `j >= 3`; equivalently `W = {S : st-Hom(Ω^2 S, X) ≠ 0}`. The
   top of every deep coresolution is supported on the same simples.
6. `γ^2 = Ext^2(D(A), A) ≠ 0`, `γ^i = 0` for `i >= 3` (claim 11);
   `γ^1` unconstrained so far.
7. `Findim(A^op) = ∞`, witnessed by the cosyzygies `Z_j = D(Y_j)`
   of `A_A` with `pd Z_j = j`; `findim` of left modules `<= 2`;
   every right module of finite injective dimension has `id <= 2`
   (`co-findim_R = findim_L`).
8. `A` is representation-infinite with indecomposables of finite
   injective dimension `j` for every `j >= 2`; not left weakly
   Gorenstein (claim 4 + fact 2); not `k`-Gorenstein for all `k`
   (claim 10), with window failure position `j_0 <= 2`.
9. `domdim(A) <= 2` (Theorem Q), and `domdim <= j_0`.
10. `m = 3` flavor instead (`id X = 3`, already a certified
    counterexample by claim 12): additionally `pd Z_1 = 2` and
    `I^0` has an indecomposable summand of projective dimension
    exactly `2` (else `pd Z_2 <= 2` by the two coresolution
    sequences).

## 4. Sibling sieve refinement

For the hunt profile `[id(_A A) = 2, id(Ω^2 D(A)) = 3]` (live
signature, claim 12): candidates must have `pd Z_1 = 2` and a
summand of `I^0` of `pd = 2` — both one-step linear algebra, so the
sieve can reject most algebras before any deep coresolution. For
the exact-staircase profile `[m = 2]` (must then pass claim-6
certification): candidates must further satisfy facts 2-9; cheapest
filters first: `domdim <= 2`, `γ^2 ≠ 0`, window failure by
position `2`.

## 5. Frontier after this stratum

The anatomy concentrates on three numbers: `domdim d`, window
failure `j_0`, and `n`, with `d <= j_0 <= n`. At `n = 2` only six
`(d, j_0)` pairs survive. Next candidate strata: (i) close small
pairs — e.g. `j_0 = 0` means `J^0 = E(_A A)` nonprojective
(`domdim = 0`); `j_0 = d` boundary cases may collide with fact 3
(non-co-Gorenstein) or the `V`-tower; (ii) audit "Fishing for
complements" for a homology-aware completion criterion at the
3-term wall; (iii) the `Ω^2 S`-witness structure (fact 5) against
`γ^2 ≠ 0`: both live in degree-2 homological data of simples —
attempt to force `W`-simples into the socle support that makes
`E(_A A)` projective, colliding with `j_0 = 0` cases.

Dependencies: claims 10-13; P-7 imports (FGR75 Thm 3.7 via
Kvamme--Marczinzik Thm 17, Props 18(ii), 21(ii)); Mueller domdim
symmetry (classical); Theorem Q and the anatomy proved inline.
