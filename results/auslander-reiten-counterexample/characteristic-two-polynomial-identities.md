# Polynomial identities for the characteristic-two ARC extension

Date: 2026-10-07T21:21:49+09:00
Agent: /root
Status: verified-computationally, at the finite scope below

## Question and exact scope

The [one-parameter proof](../../threads/auslander-reiten-counterexample/notes/2026-10-07-212149-characteristic-two-one-parameter-arc.md)
uses the OpenAI ARC cochain and twisted boundary identity with dependent
parameters H_1=q and H_2=q². This run checks their polynomial coefficient
identities. It does not compute the final triangular algebra, its module,
or infinitely many Ext groups.

Source: `openai-math`, frozen commit
`adc7f1241b42e322a6451854ab7e4b4c146bf78a`. The cochain appendix is
`preprints/An-explicit-counterexample-to-the-Auslander-Reiten-conjecture-September-23-2026/build/09-cochain.tex`,
SHA256 `838a489943b88b3501248a02d4835d09124a6b0002834de6fd380057948d340a`.

## Reproduction and conventions

From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/openai-homological-counterexample-audit/check_finite_identities.py \
  --source openai-math \
  --output data/auslander-reiten-counterexample/characteristic-two-polynomial-identities.json
```

Both commands passed. Python: 3.12.11. Engine: qpa-rust 0.1.0 through
`import qpa`; the verifier is reused unchanged. Its SHA256 is
`33ba1409ee27bf96dad8d20e57a6e79e01f2365f168fa5dc4f71a398719e0cbf`.
It uses the complete structure-constant table and left/right corner
idempotents from the source. The proof uses left modules; this verifier
checks algebra and cochain operations only.

The coefficient field is GF(2^8), with q the degree-eight generator and
Conway modulus x^8+x^4+x^3+x^2+1. The current output records ascending
coefficients `[1,0,1,1,1,0,0,0,1]`. This run uses the current engine and
does not depend on the older audit JSON's inconsistent printed modulus.

## Result

| Check | Exhaustive finite scope |
| --- | --- |
| Multiplication | Unit and all 8,000 triples of the twenty-letter basis |
| Cochain | 179 distinct inputs; endpoints and weight −1 |
| Cocycle | All 104,976 radical four-words, including 15,250 composable words |
| Twisted boundary | Both coefficients in H on all 324 radical pairs and 20 output coordinates: 12,960 equations |
| Required nonzero values | (ut)² and q²p(t,x,J)+p(t,y,J)=q³f |

The residual polynomials in q have degree at most five: multiplication
coefficients have degree at most two, and cochain coefficients degree
at most three. A degree-eight algebraic element cannot annihilate a
nonzero polynomial of degree at most five. Thus this is exact
verification of polynomial identities over F_2[q], not sampling of
parameter values. The two boundary coefficients give an identity over
F_2[q,H], so substituting H=q or H=q² preserves it.

The all-degree nonvanishing needed for the counterexample is proved
separately from q's infinite order. No counterexample over GF(2^8) is
asserted by the computation.

Output: `data/auslander-reiten-counterexample/characteristic-two-polynomial-identities.json`
(local and untracked).
SHA256: `41ddc16d647e26d8ce357b3c92994e5943eff6902868d744547de9861300e685`.
