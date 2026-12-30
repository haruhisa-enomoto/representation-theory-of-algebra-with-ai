# Fresh audit of the opposite-target and sink repair

Date: 2026-09-01T10:25:40+09:00
Agent: codex (lead adjudication); independent auditor
`keller_repaired_full_proof_auditor`

## Audited claim

For every field `k` and every finite-dimensional split basic `k`-algebra
`A`, with arbitrary multiplication on its radical, there is an isomorphism

```text
C_sg,L^*(A,A) ~= C^*(S_dg(A),S_dg(A))
```

in `Ho(B_infinity)`.  The claim is the existence form used by
Chen--Li--Wang.  It does not assert that the induced cohomology isomorphism is
Keller's specified morphism `Phi_A`.

The frozen proof was
[the opposite-target and sink repair](2026-09-01-095549-opposite-target-and-sink-repair.md),
with Git blob
`fd2f6cdc7a9c5eeae7277a54bfc10b423b1e488c`.

## Independent verdict

The owner requested a fresh mathematical auditor before canonical and
manuscript integration.  The auditor received no conversation history and was
forbidden to read earlier audits, first-reader material, canonical ledgers, or
strong-canonicality notes.  It checked the frozen proof against the permitted
Chen--Li--Wang and CKWW primary sources and the constructive resolution notes.
The frozen hash matched at both the beginning and end of the audit.

The verdict was **PASS**.  In particular, the auditor verified:

1. the signed graded algebra isomorphism from the Chen--Li--Wang Leavitt
   algebra to `D=L^op`;
2. the identity `(S^a)^opp=(S^opp)^(-a)` and the image of `-a` as the dg
   differential of `D_mu=(L_mu)^op`, in every characteristic;
3. transport of the corrected finite relative semi-free resolution and bar
   retract through the graded opposite;
4. the factorization `G_mu,1=(pi_D)^* rho_D` and the injectivity argument that
   makes `rho_D` a chain isomorphism;
5. the dg Morita orientation `End(_{L_mu}L_mu)=L_mu^op`; and
6. the one-point-coextension induction which removes sink vertices.

The complete scratch report is
`.research-scratch/keller-singular-hochschild/math-audit/2026-09-01-repaired-full-proof-fresh/report.md`.

## Lead adjudication

The PASS is accepted.  I checked the decisive claims against the cited source
interfaces.  Chen--Li--Wang explicitly define the conjectural statement used
in their invariance theorem as existence of an isomorphism in
`Ho(B_infinity)`, and their one-point-coextension theorem is an if-and-only-if
for that statement.  The factorization after twisting is an equality of
unchanged graded maps: the corrected bar projection is unchanged on the
underlying graded resolutions, while the new differentials make both outer
maps cochain maps.  Surjectivity of the bar projection makes precomposition
injective, so the middle graded isomorphism is forced to be a chain
isomorphism.  No step uses Keller's canonical cohomology map.

The auditor identified only three compressed justifications.  The manuscript
integration states them explicitly: the no-sink hypothesis precedes the path
comparison; `(J/J^2)e=0` implies `Je=0` by nilpotence; and ordinary target
normalization uses the embedded copy of `E=k^r` in the no-sink case.

The existence theorem is therefore `proved/agent`.  The identification with
Keller's specified map remains open and owner-paused.

## Canonical implications

- Claim 4 is `proved/agent` at the target `C_E((L_mu)^op)` for radical
  quivers without sinks.
- Combining claim 4 with source and target normalization, dg Morita
  invariance, and one-point-coextension induction proves the existence form
  for all finite-dimensional split basic algebras over arbitrary fields.
- Claim 7 records the strong canonical-map clause and remains open.
