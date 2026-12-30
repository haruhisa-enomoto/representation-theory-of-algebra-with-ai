# Computation: dimensions of the literal OpenAI ARC algebra and module

Date: 2026-10-09T22:36:25+09:00
Agent: /root
Status: verified-computationally

## Question and scope

Compute dim Λ and dim Z for the ARC counterexample of
*An explicit counterexample to the Auslander–Reiten conjecture*
(openai/math `adc7f1241b42e322a6451854ab7e4b4c146bf78a`), following the
paper's own fixed finite choices literally. No minimal or reduced
replacement is used. The paper states only dim Λ = 800 + dim F
(Table 1); it does not compute dim F.

## Conventions and encoding

The recipe and its source labels in `build/`:

- C (`alg:C-corners`), T = C⋉DC, A = T⊗T (dim 400), R = A^e (dim 160000).
- P_n = T⊗_I 𝔯^{⊗_I n}⊗_I T, the normalized bar resolution relative to
  I = ke⊕kf (`alg:bar`). Here 𝔯 = rad T.
- K = Cone(p)⊗Cone(p) and C_1 = coker(K_2→K_1) (Lemma `cone:finite`,
  equation `branch:Y`). C_1 is filtered by bar syzygies Ω_1, Ω_3, Ω_3, Ω_5
  of A over P⊗P.
- Σ_R M = coker(M→Hom_k(R,M)) (`branch:finite-embedding`), 𝒴 = Σ_R^4 C_1.
- F = ker(U_1⊕U_2⊕R⊗_k𝒴 → 𝒴) (`branch:finite-fiber`), Λ = [[A,0],[F,A]].
- Z = (X, (FX⊕Q_X)/X, ι) (`conv:finite-module`), X = s⊗s.

These dimensions do not depend on the cocycle map p, the lifts g_i, or v_0.
The paper leaves the projective embedding X→Q_X unspecified. The
computation reports the injective envelope Q_X = A(f⊗f) (dim 64) and the
coinduction Q_X = Hom_k(A,X) (dim 400).

FX is computed through ev(M) = dim M⊗_A X. Every sequence in the recipe
splits on the right, so ev is additive along it, with ev(A) = 1 and
ev(R) = 400.

## Implementation

- Program: `experiments/openai-homological-counterexample-audit/literal_arc_dimensions.py`
- Backend: plain Python 3.12.11, exact integers; no QPA needed.
- Command from repository root:

  ```bash
  uv run python experiments/openai-homological-counterexample-audit/literal_arc_dimensions.py \
    data/openai-homological-counterexample-audit/literal-arc-dimensions.json
  ```

- Deterministic; the run takes under a second.

## Output

- Artifact: `data/openai-homological-counterexample-audit/literal-arc-dimensions.json`
  (local only), sha256
  `b8e18daa2fe33ef75710c12aa1dc908b451a8fb658584f2fb43429dd234767eb`.
- Internal checks in the script:
  - The corner dimensions of T and 𝔯 are derived from the paper's basis
    table. They are (eTe, eTf, fTe, fTf) = (8,4,4,4) and (7,4,4,3).
  - dim P_n and dim P_n⊗_T s for n ≤ 3 are recounted by enumerating
    composable letter words.
  - Every syzygy dimension is positive.
  - ev(Ω_1) = 63 = dim rad A(f⊗f), matching Lemma `lift:evaluation`.

## Result

| Quantity | Exact value |
|---|---|
| dim P_n, n=0..6 | 208, 1968, 18640, 176560, 1672400, 15841200, 150050000 |
| dim Ω_1, Ω_3, Ω_5 | 42864, 10851440, 1602143600 |
| dim C_1 | 1623889344 |
| dim C_1⊗_A X | 2209788 |
| dim 𝒴 = 159999^4 · dim C_1 | 1064205514930256267950843729344 |
| dim F | 170271818183326072615867045851311456 |
| **dim Λ = 1600 + 159999^5 · 1623889344** | **170271818183326072615867045851312256** (≈1.70×10^35) |
| dim FX = dim F⊗_A X | 425679545458315181539667616478214 |
| **dim Z, Q_X = A(f⊗f)** | **425679545458315181539667616478278** (≈4.26×10^32) |
| dim Z, Q_X = Hom_k(A,X) | 425679545458315181539667616478614 |

dim Z = dim FX + dim Q_X. Λ has eight vertices, as the paper states.
This computes sizes only. It makes no claim about minimality or
arrow counts.
