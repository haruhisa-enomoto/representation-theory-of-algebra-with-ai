# Audit of the paper-ready proof dossier

Date: 2026-08-27T18:07:38+09:00
Agent: codex

## Scope

This note records the final evidence gate for the self-contained proof in
[the paper-ready dossier](2026-08-27-180719-paper-ready-proof-dossier.md).
The theorem remains `proved/agent`; neither this audit nor the dossier is
`proved/owner-checked`. No manuscript was drafted and no Lean formalization
was used as proof evidence.

The final scratch source had 2,874 lines, 123,151 bytes, balanced Markdown
fences, and SHA-256
`30a80cc1f32e3309943ed722df4c0d730ea90db0f2db0df0eff29f4f8b19829b`.
The durable note adds only its date, agent, and evidence-status metadata.

## Continuous first reading and repair

A fresh isolated reader consumed the complete pre-repair dossier continuously
in 28 paragraph-safe segments. It recorded 543 forward-reading entries and
returned `FAIL` with eleven `[gap]` coordinates. Four exposed actual local
statement or staging defects: the leaf-cancellation invariant had not been
tracked, the ordinary-arrow clause of the zero-pair lemma was over-scoped, the
minimal counterexample was aimed at all four conclusions before nonbasic
transport, and literal bridge loops were asserted before they were proved.
The other seven had complete arguments in the campaign record but omitted a
source, coefficient-retraction interface, residual case table, or terminal
base case needed by a cold reader.

The repair did not change the global proof route. It made the following
interfaces explicit in the proof itself:

- occurrences distinguish source objects from possibly repeated target
  images, and protected coefficient retractions state their complete
  forbidden-factorization tests;
- leaf peeling tracks the middle Hom layer and the shortening boundary;
- rays and representatives, ordinary-arrow hypotheses, ray ideals, and the
  basic connected minimal target are typed at first use;
- the bridge corner, fold hexagon, two-anchor tree, and four residual crowns
  include their source diagrams, survival checks, and complete retraction
  audits;
- endpoint depth is separated from tackle path height;
- the directed long-arm certificate states the target, occurrence source,
  relation, dimension vector, naturality systems, and isolated reverse slot;
- contour normalization terminates at literal equality as well as at an
  essential contour; and
- identity rays are indexed by primitive idempotents and treated separately
  in the final multiplication argument.

## Mathematical regression

An independent whole-proof auditor checked every repaired region against its
use downstream. It caught one overbroad sentence claiming arbitrary
additivity of endpoint depth. That sentence was removed and the proof retained
only the valid statement: effective endpoint-power exponents add inside a
fixed uniserial Hom layer. On the corrected text the auditor returned `PASS`.

In particular, the audit checked the bridge corner types, the fold hexagon,
the two-anchor weighted tree, all four residual crown tables, the directed
long-arm source and target, the occurrence convention, ray ideals, the two
depth invariants, and the identity ray. It found no remaining mathematical
defect in the changed regions.

After the final two exposition repairs, the same independent auditor performed
a bounded mathematical regression and again returned `PASS`: the abstract
description agrees with
`(ar+br²)²=a²r²+2ab r³` modulo `r⁴`, and the identity clause in (9.1) is
correct for the declared left-to-right composition convention.

The complete finite evidence gate was rerun:

```text
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/normalization-form-theory/simple_diamond_completion.py
uv run python experiments/normalization-form-theory/simple_diamond_overlap_census.py
uv run python experiments/normalization-form-theory/simple_side_long_arm_obstructions.py
uv run python -m pytest tests/test_normalization_form_exact_cleaving.py -q
```

The QPA smoke test passed. The clean-diamond run returned dimension `21`,
`13` Hom slots, and `19` supplementary certificates. The overlap run returned
`18` raw pairs, `7` surviving pairs, `210` third-diamond extensions, and `221`
certificates. The long-arm run returned target dimensions `25,26,28`,
naturality equation counts `120,128,73`, group dimension `36`, representation-
variety lower bound `36`, and orbit upper bound `35`. All four exact-cleaving
tests passed. The durable certificate scope and conventions remain recorded in
[the certificate manifest](../../../results/multiplicative-basis-away-from-two/diamond-certificates-2026-08-27.md).

## Exposition regression

A fresh isolated delta reader checked all repaired regions against the
pre-repair revision. Seven of eight repair clusters passed immediately. It
correctly rejected the abstract phrase “a loop of order two” as ambiguous and
noted a nonblocking implicit identity case in equation (9.1). The abstract now
states the exact replacement `r↦ar+br²` used to cancel an `r³` term in a
loop-square relation, and the assembly treats identity factors directly via
their endpoint idempotents.

A second fresh isolated delta reader saw only these two paired changes. It
returned `PASS` for both criteria and found no introduced ambiguity, conflict,
process leakage, displaced motivation, or unnecessary rewrite. A final
sanitation scan found no conversation history, review instructions, agent
language, Lean dependence, or production-process residue in the dossier;
the retained verification commands and certificate boundary are mathematical
reproducibility data.

## Conclusion

The dossier is a continuous, self-contained human proof surface for the
characteristic-not-two theorem, with its only machine-assisted input isolated
as the exact finite statement of Proposition 7.1. Its statements, dependency
order, repaired local interfaces, finite certificates, final basis assembly,
and exposition regression all pass at `proved/agent`. The next epistemic step
is owner or external mathematical review, not further hidden reconstruction.
