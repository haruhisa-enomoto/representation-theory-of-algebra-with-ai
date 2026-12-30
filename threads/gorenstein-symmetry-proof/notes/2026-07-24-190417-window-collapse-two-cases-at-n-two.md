# Stratum P-9: window collapse — domdim <= n - 1, two cases at n = 2

Date: 2026-07-24T19:04:17+09:00
Agent: claude

Standing notation as before; `A` a GSC counterexample with
`id(_A A) = n >= 2`; `I^k` = terms of the minimal injective
coresolution of `A_A`, `J^k` = of `_A A`; window condition at
position `k` (right): `pd I^k <= k`; `j_0` = least failing position.

## 1. Theorem R: the window can only fail below n

**Lemma R0.** Every injective right module has `pd <= n`, so the
right window condition holds automatically at every position
`k >= n` (`pd I^k <= n <= k`).

Proof. Injective right modules are summands of `D(A)^r` and
`pd D(A)_A = id(_A A) = n`. QED

**Theorem R.** On a counterexample the right window failure
position satisfies `j_0 <= n - 1`, the left window also fails at
some position `<= n - 1`, and `domdim(A) <= j_0 <= n - 1`.

Proof. If the right window held at all positions `k <= n - 1`, then
with Lemma R0 it holds at all positions, i.e. at every window
length; FGR75 (P-7 import) transfers each length to the left; so
`A` is `k`-Gorenstein for all `k`, and claim 10 gives
`id(A_A) < ∞`, contradiction. So `j_0 <= n - 1` on the right. The
failure length `j_0 + 1 <= n` transfers to the left by FGR75: the
left list `pd J^k <= k` fails at some `k <= n - 1` as well. The
first `domdim(A)` terms `I^k` are projective, so positions
`k < domdim` hold; hence `domdim <= j_0`. QED

This sharpens Theorem Q (claim 15) from `domdim <= n` to
`domdim <= n - 1`. Contrapositive class (restated):
**`domdim(A) >= id(_A A)` implies `id(A_A) = id(_A A)`** — algebras
whose dominant dimension reaches the finite self-injective
dimension are Gorenstein. (Likely known in substance — cf.
Marczinzik's dominant-dimension program — but assembled here from
audited pieces: Lemma R0, FGR75, AR94.)

## 2. Exactly two cases at n = 2

`domdim <= j_0 <= 1`, and `j_0 = 0` iff `pd I^0 >= 1` iff `I^0`
nonprojective iff `domdim = 0`. So:

- **Case (0,0)**: `domdim(A) = 0`. Both `E(A_A)` and `E(_A A)` are
  nonprojective (Mueller symmetry).
- **Case (1,1)**: `domdim(A) = 1` exactly, right window fails at
  position 1 with `pd I^1 = 2` exactly (it is `>= 2` by failure
  and `<= 2` by Lemma R0); on the left `pd J^1 >= 2` (possibly
  `∞`).

No other `(domdim, j_0)` pairs exist at `n = 2`.

## 3. Structure of case (1,1)

`domdim >= 1` means `I^0(A_A)` and `J^0(_A A)` are
projective-injective (QF-3 algebra; there is a minimal faithful
projective-injective module). Consequences in our coordinates:

1. `I^k = D(P_k)` for the minimal projective resolution `P_•` of
   `Q = _A D(A)` (P-6 note). `I^0 = D(P_0)` projective means
   **`P_0` — the projective cover of the cogenerator `Q` — is
   projective-injective as a left module**. In particular the
   projective cover of every indecomposable left injective is
   itself injective.
2. Hence `Y_1 = ΩQ ⊆ P_0` has its injective envelope inside
   `add(P_0)`: the coresolution of `Y_1` begins with
   projective-injectives.
3. The failure `pd I^1 = 2`: some indecomposable injective summand
   `E'` of `I^1 = D(P_1)` has `pd E' = 2`, equivalently some
   indecomposable summand `P'` of `P_1` (the first-syzygy cover
   level of `Q`) has `id(_A P') = 2` and `P'` is not injective.
4. Case (1,1) with `domdim exactly 1` blocks Mueller's double
   centralizer property (which needs `domdim >= 2`), so
   `A -> End_{eAe}(eA)` is a proper embedding for the minimal
   faithful `eA`.

## 4. Frontier decision

The open kernel at `n = 2` is now two disjoint structured cases.
Both remain open; the sharpest available levers:

- Case (0,0): no projective envelope on either side. Here
  `domdim = 0` plus `γ^2 ≠ 0` plus the uniform Ext tower (claim
  16) are the only handles; no completion-type tool applies. This
  is the "generic" wall.
- Case (1,1): QF-3 structure is a real resource — proj-inj cover
  of the cogenerator, `eAe`-relative theory available. Candidate
  next stratum: run the P-2..P-6 machinery RELATIVE to the
  idempotent `e` (Schur functor to `mod eAe`), where `eA` proj-inj
  faithful tends to preserve the homological bookkeeping, and try
  to force `domdim >= 2` (contradiction with case bounds) or
  descend the staircase to `eAe` with smaller data.

General `n`: Theorem R gives failure and domdim inside `[0, n-1]`;
the case count at level `n` is `n` (values `j_0 = domdim` vs
mixed... precisely pairs `(d, j_0)` with `d <= j_0 <= n - 1` and
`j_0 = 0 => d = 0`).

Dependencies: claims 10, 13, 15 (sharpened here), 16; FGR75 via
P-7; Mueller domdim symmetry and double centralizer (classical);
Lemma R0, Theorem R, case structure proved inline.
