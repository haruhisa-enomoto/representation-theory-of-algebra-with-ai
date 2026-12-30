# Thread: Beligiannis lemma and the Nakayama conjecture

Status: complete (audit complete; Lemma 6.19(3) subsequently refuted over every field)
Active mode: none
Last updated: 2026-12-30 (cross-thread refutation sync)
Claim catalog: none
Active state: none

## Owner direction

Audit Apostolos Beligiannis's paper *The homological theory of
contravariantly finite subcategories: Auslander--Buchweitz contexts,
Gorenstein categories and (co-)stabilization*, with specific focus on the
reported claim that Lemma 6.19(3) yields the Nakayama conjecture.

The owner-supplied ChatGPT inbound has been migrated and triaged. Both the
conditional implication from Lemma 6.19(3) to the Nakayama conjecture and the
printed proof of the lemma itself have now been audited.

## Scope and conventions

- The exact ambient ring class, module side, and notation must come from the
  primary source rather than from the inbound summary.
- Keep fixed-algebra implications separate from universal implications, and
  display every passage to the opposite algebra.
- Historical reports by Sauter, Kvamme, or Marczinzik can establish provenance
  only after source checking; they do not replace an audit of the printed lemma
  or its proof.
- The general implication graph remains owned by
  [`homological-implications`](../homological-implications/LEDGER.md). This
  thread owns the focused audit of Beligiannis Lemma 6.19(3) and the deduction
  attributed to it.

## Present evidence boundary

The owner-supplied ChatGPT response is preserved as
`chatgpt-homological-conjectures.md`.
It is correspondence with `unverified` mathematical content. The migration and
initial audit boundary are recorded in
[`2026-08-06-204246-chatgpt-inbound-migration.md`](notes/2026-08-06-204246-chatgpt-inbound-migration.md).

The focused implication audit is recorded in
[`2026-08-06-210320-beligiannis-lemma-implies-nakayama.md`](notes/2026-08-06-210320-beligiannis-lemma-implies-nakayama.md).
It proves the following fixed-algebra conditional statement for every Artin
algebra `A`:

```text
[Beligiannis Lemma 6.19(3) holds for A] => NC(A).
```

The proof assumes the conclusion of Lemma 6.19(3) exactly once and does not
audit its disputed proof. Status: `proved/literature`, with the exact statement
and proof also appearing in Kvamme--Marczinzik, arXiv:1805.00274v2,
Proposition 18.

The corresponding implication-map result is already source checked elsewhere.
Claim
[`homological-implications:9`](../homological-implications/CLAIMS.md#9-kvamme--marczinzik-co-gorenstein-chain)
records, for an Artin algebra `A`,

```text
GNC_L(A^op) => KMC_L(A) => NC(A).
```

The opposite algebra is load-bearing only in the displayed handout-`KMC`
translation. The direct implication from the right-syzygy assertion in
Beligiannis Lemma 6.19(3) to `NC(A)` stays at the same algebra and uses no
opposite-algebra passage.

No duplicate claim is admitted in this thread because the exact graph edge is
owned by `homological-implications:9`.

The proof-gap audit is recorded in
[`2026-08-06-213926-lemma-619-gap-audit.md`](notes/2026-08-06-213926-lemma-619-gap-audit.md).
Its verdict separates two issues:

- The printed proof is `disputed`. Beligiannis's sole sentence “Part (3)
  follows from [7]” cites Auslander--Reiten, but that paper supplies only the
  bounds `id P_n(DA) <= n+1`; it does not supply the Co-Gorenstein conclusion
  and explicitly leaves a relevant converse open.
- The underlying general assertion (Kvamme--Marczinzik Conjecture 1) is now **refuted over every field**: since `B19_3(A) => NC(A)` holds at each fixed Artin algebra (`proved/literature` above), every finite-dimensional nonselfinjective algebra of infinite dominant dimension refutes Lemma 6.19(3) — witnessed over `k = 𝔽₂(q, H₁, H₂)` (`proved/literature`, [Oct 7 audit](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md)) and over **every field `k`** via [`hexagon:2612.03817v1`](https://hexagonmath.org/2612.03817v1) Theorem C / `PALOMAR-2026-12-24-000158` (`auslander-reiten-counterexample:1` + `homological-implications:90`).

The exact successful partial argument is the following. If
`U = add{P_n(DA) | n >= 0}`, extension closure at every syzygy level implies

```text
Ω^∞(mod-A) is contained in ^perp U.
```

Right Co-Gorensteinness requires `Ω^∞(mod-A)` to be contained in
`^perp A`, equivalently Ext-orthogonality to every projective. The missing
step is therefore projective coverage: why should the resolution terms
`P_n(DA)` control every indecomposable projective? GNC supplies exactly that
step, but it is not a consequence established in the cited paper.

## Audit map

| Question raised by the inbound | Current status |
|---|---|
| Exact printed statement, hypotheses, and right-module convention of Beligiannis Lemma 6.19(3) | `proved/literature`; published page 4591 visually checked |
| Validity of the printed proof of Lemma 6.19(3) | `disputed`; the cited Auslander--Reiten results stop at Ext-orthogonality to the terms `P_n(DA)` |
| Status of the mathematical assertion in Lemma 6.19(3) | `refuted` over every field (via fixed-algebra `B19_3(A) => NC(A)` applied to `NC` counterexamples over `𝔽₂(q, H₁, H₂)` [`proved/literature`, Oct 7 audit] and every field [`hexagon:2612.03817v1` Thm C / `PALOMAR-2026-12-24-000158`]) |
| Exact deduction from the lemma to `NC`, including fixed/universal scope | `proved/literature`; fixed-algebra conditional, hence also universal |
| Report that a counterexample to the lemma would give a counterexample to `GNC` | `proved/literature`; fixed-algebra contrapositive of Kvamme--Marczinzik Proposition 21, with no opposite-algebra passage |
| Kvamme--Marczinzik's gap report | `proved/literature`; arXiv:1805.00274v2, Conjecture 1 and its footnote |
| Relation with the Kvamme--Marczinzik `KMC`/Co-Gorenstein formulation | Partly `proved/literature` in `homological-implications:9`, with the opposite-algebra correction above |
| Grevstad, Chen, Happel, and other broader survey identifications | Inbound leads only; outside the central audit unless needed for provenance or definitions |

## Current opportunities

None for the unrestricted assertion (refuted over every field via `B19_3(A) => NC(A)`). Only restricted-class questions (identifying hypotheses under which `add{P_n(DA)}` controls all projectives) remain meaningful.

## Durable guard

The [September 25 Auslander--Gorenstein audit](../finite-stage-auslander-gorenstein-proof/notes/2026-09-25-224115-co-gorenstein-gap-and-transpose-witness.md)
also checks Corollary 6.21(1): its passage from infinite
transpose-torsionfreeness to Co-Gorensteinness does not supply
same-module regular Ext vanishing. On the Auslander stratum its
Co-Gorenstein conclusion is already equivalent to AGC. The unsupported
CoGorConv=>AGC edge has been removed from homological-implications:52.

The implication to `NC` is established only conditionally on Lemma 6.19(3).
The lemma's printed proof is disputed and its general assertion is now refuted
over every field via `NC` counterexamples; do not cite Lemma 6.19(3) as a valid
lemma. The ChatGPT narrative and its broader displayed chain remain inbound
correspondence except where separately source checked.
