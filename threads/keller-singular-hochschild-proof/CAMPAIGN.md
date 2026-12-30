# Campaign: strong Keller comparison for split basic algebras

Status: exact theorem proved/agent; corrected candidate accepted by independent audit
Date: 2026-09-05T13:49:01+09:00
Last updated: 2026-09-05T15:42:35+09:00
Agent: codex (GPT-6 Astra)

## Owner mandate

On 2026-09-05, after a read-only alignment on the surviving existence theorem
and the failed strong-form repairs, the owner directed: "Begin for campaign
for strong form proof for split-basic case!" This resumes the strong campaign
paused on 2026-08-31. The completed existence-form campaign remains evidence
for claim 4 and the cited existence audits; its completion alone did not
complete this campaign.

## Exact target and conventions

For every finite-dimensional split basic algebra `A` over an arbitrary field
`k`, construct an isomorphism

```text
C_sg^*(A,A) ~= C^*(S_dg(A),S_dg(A)) in Ho(B_infinity)
```

whose induced cohomology map is Keller's specified canonical comparison

```text
Phi_A: HH_sg^*(A,A) -> HH^*(S_dg(A),S_dg(A)).
```

Use Keller's right-module convention. In the CKWW left-module model put
`Lambda=A^op=E direct-sum J`, with `E=k^r`, `J=rad(Lambda)`, and the actual
arbitrary multiplication `mu:J tensor_E J->J`. The correct intermediate
Hochschild target is `C_E^*((L_mu)^op,(L_mu)^op)`: the regular left module
over `L_mu` has endomorphism algebra `(L_mu)^op`. All graded opposites,
source transpose/antipode transports, suspension signs, and relative-to-
absolute identifications must be explicit when they carry the canonical map.

The target includes all finite radical quivers, including sinks, and every
field characteristic. A proof may use any in-scope route, not only the
finite-dual repair recorded below.

## Starting evidence and unresolved comparison

- Claim 4 and the September 1 existence audits give the repaired existence
  theorem at `proved/agent`.
  [The opposite-target and sink repair](notes/2026-09-01-095549-opposite-target-and-sink-repair.md)
  and its [fresh audit](notes/2026-09-01-102540-fresh-audit-of-opposite-target-and-sink-repair.md)
  control the orientation and arbitrary-quiver assembly.
- Claim 1 gives strong canonicality for split radical-square-zero algebras.
- Primitive twisting, corrected semi-free resolutions, the finite bar
  section, and split triangular normalization are reusable at their recorded
  scopes. Earlier calculations written with target `L_mu` need the later
  opposite transport before use in the final comparison.
- The [category-Morita audit](notes/2026-08-31-185235-fresh-independent-audit-of-category-morita-stable-kernel.md)
  accepts the category-level localization square and the restricted diagonal.
- The [finite-dual audit](notes/2026-08-31-195414-independent-audit-of-finite-dual-action-repair.md)
  accepts a Koszul--Moore-side finite syzygy construction but does not identify
  it with Keller's right-adjoint action. The missing comparison must account
  for variance, both endomorphism actions, totalization, and naturality on
  bimodule morphisms.
- The ordinary tensor involving the acyclic localized complex `U_L` is not
  its standard derived tensor over `Lambda`. The [decisive audit](notes/2026-08-31-155502-second-independent-correctness-audit-of-morphism-kernel.md)
  remains a regression test against that invalid identification.

## Scope and limits

Mathematical proof work, targeted primary-source research, scratch work,
necessary verification, and canonical recording are authorized. No finite
search or wall-clock budget was imposed. Split-nonbasic extension, nonsplit
descent and broader noetherian scope are outside this
campaign.

The initial campaign mandate did not authorize manuscript revision.
After the independent proof audit and discussion of the integration plan,
the owner separately directed revision of the paper and waived further
subagent review for now. The completed manuscript integration
incorporates the corrected strong proof; this later authorization does not
expand the algebraic scope of the campaign.

## Resolution and return conditions

Completion requires a complete proof at the exact scope above, with the
prescribed cohomology map, all normalization and opposite transports, and the
case of sinks included. Preserve the earlier owner-required fresh independent
mathematical audit gate before accepting a candidate strong proof as complete.
An abstract equivalence, a bounded example, a naturality assertion without its
construction, or an equivalent-strength reformulation is progress only.

Continue while a credible in-scope next step has worthwhile expected value.
Return on exact resolution or certified refutation, a material owner
dependency, a precise obstruction surviving the credible routes, or clearly
diminishing expected value. Record a literature settlement as a target
correction, not as success of this proof campaign.

## Current stratum

The [dual-cobar-kernel candidate](notes/2026-09-05-143554-dual-cobar-kernel-strong-candidate.md),
together with its [independent audit and sign correction](notes/2026-09-05-145927-independent-dual-cobar-audit-and-sign-correction.md),
proves the exact strong target at `proved/agent` (claim 6). The audit accepts
the dg-natural right-dual kernel, finite forms, unit mate, opposite target,
and canonical sink square. The raw adjunction needs `(-1)^p` at form stage
`p`; the same factor occurs in the dual connecting map and cancels in the
singular roof. The final comparison is unchanged. This corrected argument
meets the independent mathematical audit condition. The subsequent
owner-authorized manuscript integration is complete. No owner check or
broader-scope extension is recorded.

The forward-citation check, previously incomplete because of provider errors,
was [completed on 2026-09-05](notes/2026-09-05-215823-forward-citation-and-novelty-check.md).
No collision was found: nothing in the literature proves Keller's conjecture
for all split basic algebras, and nothing found proves the specified-map form
at that scope. Known existence cases include Chen--Li--Wang's Memoir (radical
square zero and gentle algebras) and Yiping Chen's skew-gentle algebras in
every characteristic (arXiv:2212.06467v2). One-point operations, singular
equivalences with levels, and bounded extensions (arXiv:2407.21480v3) give
inheritance results. This is a public search without review-database access,
so it establishes no collision rather than novelty.
