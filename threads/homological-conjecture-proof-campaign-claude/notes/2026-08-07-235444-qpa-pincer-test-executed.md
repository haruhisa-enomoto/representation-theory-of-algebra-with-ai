# QPA pincer test executed: both jaws confirmed, both candidates periodic

Date: 2026-08-07T23:54:44+09:00
Agent: claude

Round-37 spec executed. Engine: qpa python binding (Rust port), via
`uv run`. Scope: exactly 2 algebras over GF(2), Ext-window to i = 12,
full syzygy-isomorphism scan, corner/ideal dims machine-verified by
GF(2) span closure. Scripts:
`experiments/homological-conjecture-proof-campaign-claude/ec-pincer-two-vertex-qpa.py`,
`.../ec-pincer-corner-check.py`. Total runtime seconds.

Quiver `Q`: loop `x` at 1, `a: 1→2`, `b: 2→1`; `f = e_2`, `S = S_1`.

## Variant 1: `I = (x² − ab, ba, xa, bx)`, dim Λ = 6

- Syzygies: `Ω¹S ≅ Ω²S` — period 1 from degree 1. Dimvec of every
  `Ω^i S` (i ≥ 1) is (2,1), top (1,1).
- `dim Ext^i(S,S) = 1` for ALL i ≥ 0; `dim Ext^i(S,S_2) = 1` for i ≥ 1.
- Corner data (machine): `fΛf = k` (dim 1), `Λf` dim 2, `fΛ` dim 2,
  `ΛfΛ` dim 4. So `Λf ⊗_{fΛf} fΛ` has dim 2·2 = 4 = dim ΛfΛ and the
  corner is semisimple: `ΛfΛ` IS STRATIFYING.
- Pincer location: stratifying jaw. `L = Λ/ΛfΛ = k[x]/x²`,
  `dim Ext_L^i(k,k) = 1` — the round-35 lower bound
  `Ext_Λ(S,S) ⊇ Ext_L(k,k)` is TIGHT here (1 = 1 in every degree).

## Variant 2: `I = (x² − ab, xa, bx)` (ba survives), dim Λ = 7

- Syzygies: `Ω⁴S ≅ S` (machine `isomorphic_to`) — S is Ω-PERIODIC of
  period 4. Dimvecs cycle (1,0),(2,1),(2,2),(2,1).
- `dim Ext^i(S,S) = 1` for ALL i; `Ext^i(S,S_2)` cycles 0,1,1,0.
- Corner data (machine): `fΛf = k[t]/t²` with `t = ba`, `(ba)² = 0`
  (dim 2); `Λf` dim 3, `fΛ` dim 3, `ΛfΛ` dim 5.
- As right `fΛf`-modules `Λf = k·a ⊕ (fΛf)·e_2` (proved: `a·ba =
  (ab)a = x²a = x(xa) = 0`); dually `fΛ = k·b ⊕ fΛf`. Hence
  `Tor_i^{fΛf}(Λf, fΛ) ⊇ Tor_i^{fΛf}(k,k) ≅ k ≠ 0` for EVERY i ≥ 1
  (`k[t]/t²` periodic resolution): `ΛfΛ` is NOT STRATIFYING — the
  CPS Tor-vanishing fails in all positive degrees. (Degree 0 is
  fine: dim 1+1+1+2 = 5 = dim ΛfΛ.)
- Pincer location: escapes the stratifying jaw entirely, caught by
  the periodicity jaw (round-31 lemma: periodic simple satisfies EC
  outright).

## Conclusions (proved/agent, machine-verified)

1. The pincer closes with NO visible gap at this size: one candidate
   per jaw, EC holds in both, and the stratified lower bound is
   exact where it applies.
2. Structural lesson: BOTH smallest two-vertex loop candidates have
   Ω-periodic simple (periods 1 and 4) with bounded Betti numbers.
   The counterexample anatomy (round 31: non-periodic + eventually
   rigid) is unreachable at this size — periodicity is forced.
   Consistent with Diveris–Purin: escaping both jaws needs a
   ℤA∞-type stable component, hence bigger algebras.
3. Calibration for REG/descent: variant 2 supplies the first
   concrete NON-stratifying loop datum — `L = k[x]/x²`,
   `REL = L ⊗^L_Λ L` with `H_i(REL) = Tor_i^Λ(L,L)` NOT concentrated
   in degree 0 — while `S` is still REL-perfect-compatible only
   because periodicity keeps the window infinite. This is the model
   to test the descent identity `C ⊗^L_L REL ≃ S ⊗^L_Λ REL` against.

## Canonical implications

- Ledger: round 40; QPA pincer test closed (exact scope: 2 algebras,
  i ≤ 12); both jaws confirmed tight/necessary; next conceptual
  target is the Verdier comparison lemma, with variant 2 as the
  standing calibration model.
