# Mesh-correction cokernels of periodic mesh categories

Date: 2026-09-09T16:04:47+09:00
Agent: Claude Fable 5.1 (computation drafted by a subagent, rerun and checked by the lead)
Status: verified-computationally for the exact finite scope below

## Question

The manuscript `paper/multiplicative-bases-via-deformations` (frozen at
`3fb4b80c`) states in Proposition `prop:mesh-correction-spaces` that for a
finite-dimensional scalar mesh category whose object quotients all have
bricks, the mesh derivative `D_m` is surjective for every `m ≥ 2` outside
characteristic two, and that in characteristic two the total cokernel is one
line per retained periodic component, in the single degree `d = 2s+2`, with
no arrow-parallel paths in degrees `2..d-2`. Proposition
`prop:integral-bockstein` states that each retained cokernel over the
2-adic integers is `Z/2`. This computation checks these statements
directly from the definitions on the periodic models
`ZΔ/⟨τ^s ρ⟩` of Appendix A, independently of the trace arguments in
Appendices B and C.

## Conventions

- Rooted tree `Δ`, oriented away from the root; repetition `ZΔ` with arrows
  `(p,j)→(v,j)` and `(v,j)→(p,j+1)` for each tree edge `p→v`, translation
  `τ(v,j)=(v,j-1)`; quotient by `g:(v,j)↦(ρv,j+s)`. Odd quotients of
  `ZA_{2n}` use the coordinates at the end of Appendix A.
- Mesh category over `Z`, `F_2` and `F_p` (`p = 2^31-1`, as a proxy for `Q`),
  paths composed left to right, meshes `r_x = Σ_a c_{x,a} (σa) a`.
- Two coefficient systems: all `c = 1`, and signed preprojective
  coefficients (`+1` through a child edge, `-1` through the parent edge).
- `D_m: ⊕_{a:u→v} C_m(u,v) → ⊕_x C_{m+1}(τx,x)` exactly as in
  `eq:mesh-derivative`; cokernel over `Z` by Smith normal form (own
  implementation, cross-checked against sympy on 19 matrices), and
  independently over `F_2` and `F_p`.
- Brick hypothesis tested greedily: remove an object whose radical
  endomorphisms all factor through the remaining objects; the hypothesis
  holds iff every object is eventually removed.
- Independent brute force from literal paths and contextual relations for
  all pilot cases and for several larger ones (`verify.py`).

## Exact scope

87 triples `(Δ, s, ρ)`, each with both coefficient systems, all degrees
`m` from `2` to the top degree minus one:
`A_2..A_5` (`s=1..4`, identity); `A_3, A_5` (`s=1..4`, reflection);
`A_4, A_6` odd quotients `η^r`, `r=1,3,5,7`; `D_4` (`s=1..4`, identity,
swap, both 3-cycles); `D_5, D_6` (`s=1..4`, identity and swap); `D_7`
(`s=3,5` identity, `s=4` swap); `E_6` (`s=1..4`, identity and reflection);
`E_7` (`s=1..7`); `E_8` (`s=1,2,3,7,13`).
All are finite-dimensional with total dimension `s · dim Π(Δ)`
(156, 399, 1240 for `E_6, E_7, E_8`) and top degree `h-2`.

## Results

- Over `Q` (proxy prime) the cokernel is zero in every degree for every
  case.
- The two coefficient systems give identical results in every case.
- In every case satisfying the brick hypothesis, the `F_2`-cokernel is zero
  or one-dimensional, concentrated in the degree `d = 2s+2`, and the
  integral cokernel there is exactly `Z/2`:

  | case | d | coker over Z |
  | --- | --- | --- |
  | `D_5`, `s=2`, swap | 6 | `Z/2` |
  | `D_6`, `s=3`, identity | 8 | `Z/2` |
  | `D_7`, `s=3`, identity | 8 | `Z/2` |
  | `D_7`, `s=4`, swap | 10 | `Z/2` |
  | `E_6`, `s=4`, reflection | 10 | `Z/2` |
  | `E_7`, `s=7` | 16 | `Z/2` |
  | `E_8`, `s=13` | 28 | `Z/2` |

  All other brick-satisfying cases have zero cokernel in every degree.
- The arrow-parallel spaces `C_m(u,v)` for arrows `u→v` vanish for
  `2 ≤ m ≤ 2s` in every rooted model; they are nonzero only for
  `m ≡ 1 (mod 2s)`.
- Cases failing the brick hypothesis can have odd torsion (`Z/3`, `Z/5` at
  `s=1,2` for `E_6, E_7, E_8`) and one case has `Z/4`: `E_6` with reflection
  and `s=1` in degree 4. The manuscript's exclusion of `s=1` by the central
  `D_4` deletion is therefore load-bearing for the integral statement.
- Brick-hypothesis outcomes agree with the manuscript's explicit exclusions:
  pure `D_4` with `s=1,2` has no brick; reflected `A_{2L+1}` needs `s>L`; odd
  `A_{2n}` quotients need `r>2n-1`; all `s=1,2` pure translations of types
  `D` and `E` fail.

## Reproduction

From the repository root (Python 3.12.11, sympy 1.14.0):

```bash
D=experiments/multiplicative-basis-conceptual-proof/mesh_correction_cokernels
for w in pilot small priority e8 e7more; do uv run python $D/run_cases.py $w; done
uv run python $D/verify.py
```

Total runtime is under one minute. Machine-readable outputs
(`results_<set>.json`, logs) are in
`data/multiplicative-basis-conceptual-proof/mesh-correction-cokernels/`
(local, untracked). Expected invariants: no `MISMATCH` line in any log; the
seven `Z/2` rows above; zero cokernel over the proxy prime everywhere.
