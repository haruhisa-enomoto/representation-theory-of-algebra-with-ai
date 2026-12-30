Date: 2026-07-13 08:10 JST
Agent: claude
Type: proof

# Λ(3,k) closed form: degree-5 quasi-polynomial, out-of-sample verified

Completes T-I3₍₃₎ (structure: note 2026-07-13-0735). With the
nine-maxima enumeration extended to k = 22:

> **THEOREM T-I3₍₃₎(b).** |L_I(Λ(3,k))| =
>   (11/135) k⁵ + (22/27) k⁴ + (61/27) k³ + c₂ k² + c₁ k + c₀,
> with period-3 lower coefficients
>   k ≡ 0 (3): c₂ = 8/3,   c₁ = 31/15,   c₀ = 1;
>   k ≡ 1 (3): c₂ = 68/27, c₁ = 259/135, c₀ = 11/27;
>   k ≡ 2 (3): c₂ = 64/27, c₁ = 119/135, c₀ = 1/27.
>
> The three residue classes share the top three coefficients; only the
> quadratic and lower terms see the residue. Status as T-I3(b):
> quasi-polynomiality of the constrained lattice-point count is
> Ehrhart-type; the coefficients are pinned by 18 exact values
> (k = 2..19) and VERIFIED OUT-OF-SAMPLE at k = 20, 21, 22 — the three
> predictions 410151, 513388, 636119 computed from the fit before the
> verification run, all confirmed exactly.

Sequence (new; not in OEIS at 5 terms as of round 4): 45, 178, 485,
1110, 2287, 4238, 7323, 12040, 18827, 28356, 41485, 58940, 81801,
111382, 148769, 195546, 253579, 324386, 410151, 513388, 636119
(k = 2..22).

Cross-n pattern now visible: leading terms k³/3 (n = 2), 11k⁵/135
(n = 3) — degree 2n−1 with period-n lower corrections; the general-n
structure theorem (n²-maxima; note 0735) makes |L_I(Λ(n,k))| a
degree-(2n−1) quasi-polynomial in k of period n for every fixed n —
the qualitative statement is proved by the same Ehrhart argument, the
coefficients computable per n by the same pipeline.

## Proposed ledger changes

1. Row 18: append T-I3₍₃₎(b) (closed form above; 21 exact values with
   3-point out-of-sample confirmation; general-n degree/period law).
