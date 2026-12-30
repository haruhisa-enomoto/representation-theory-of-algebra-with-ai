# DQ-F folded interval control (B3 = fold of A5)

- Script: `experiments/op-invariance/dqf_folded_interval_control.py`
- Command: `uv run python experiments/op-invariance/dqf_folded_interval_control.py`
- Data: `data/op-invariance/dqf_folded_interval_control.json`
- Date: 2026-07-13 00:18 JST
- Agent: claude (independent OP campaign, session claude-op-independent-20260713)

## Conventions

Right modules over GF(2); quotient closure = trace of finite direct sums
(Gen criterion); submodule closure = joint-kernel criterion; profiles grade
closed sets by size; the folded profile grades a sigma-stable closed set by
its number of sigma-orbits. QPA (GAP) enumerates `ind` by AR knitting and
emits hom-images; closure enumeration is pure Python over GF(2). For the
interval algebras used here (A5 orientation `1->2->3<-4<-5`) hom/graph-map
combinatorics is field-independent, so GF(2) is a faithful proxy for the
algebraically closed side.

## Setup under test

`Qbar = A5` with orientation `1->2->3<-4<-5`, `sigma: i <-> 6-i`,
quotient ideal `(x1x2, x5x4)` (both sigma-conjugate length-2 paths killed;
this is the extension of a genuine ideal of the B3-species
`H = (Fbar Q)^{F_sigma}` over a finite field). Hereditary `ind = 15`,
quotient `ind = 10`; sigma-orbits: 9 hereditary, 6 quotient.

## Checks and results (all PASS)

1. **Hereditary B3 anchor.** sigma-stable closed sets per side: 48 =
   |W(B3)|, folded profile `[1,3,5,7,8,8,7,5,3,1]` on both sides —
   matches the independent equivariant folding hunt
   (`2026-07-11-1616-equivariant-folding-hunt.md`) and the folded Poincare
   polynomial (note `2026-07-11-1701-weak-op-hereditary-theorem.md`).
2. **AR word.** The AR-compatible reading of hereditary `kA5` gives
   `omega = 3 2 1 4 5 3 2 1 4 3 2 1 5 4 5`, a reduced word for `w0` in S6.
3. **Bifeasibility.** The 5 killed indecomposables occupy a position set
   `B` which is the UNIQUE reduced omega-subword for its element `b`
   (uniqueness brute-verified over all C(15,5) = 3003 subsets);
   `ell(b) = 5`; `b` lies in `W_sigma = <s1s5, s2s4, s3>` (order 48, type
   B3); `ell_sigma(b) = 3 =` number of sigma-orbit blocks of `B`.
4. **Unfolded Theorem DQ control.** Both computed profiles of the quotient
   equal the Bruhat interval polynomial `sum_{b<=v<=w0} q^(15-ell(v))`:
   `[1,5,14,27,39,44,39,27,14,5,1]` (independent re-verification of
   Theorem DQ, notes `2026-07-12-2126` + `2026-07-12-2152`, on a fresh
   example).
5. **Folded Theorem DQ-F control (the new claim).** sigma-stable closed
   sets of the quotient graded by orbit count, on BOTH sides, equal the
   folded interval polynomial
   `sum_{v in W_sigma, b <= v (Bruhat in S6)} q^(9 - ell_sigma(v))`:
   `[1,3,5,6,5,3,1]` (total 24). Q-side and S-side match each other and
   the prediction exactly.

## Scope

One fold type (B3 from A5), one quotient ideal, GF(2). This is a control
for the sigma-bookkeeping of Theorem DQ-F (note
`2026-07-13-0130-claude-dqf-finite-field-dynkin-quotient-op.md`), not a
census; the theorem's proof does not use this computation.
