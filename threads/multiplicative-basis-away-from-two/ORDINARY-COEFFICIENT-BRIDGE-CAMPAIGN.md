# Campaign: ordinary-algebra coefficient bridges

Date: 2026-09-01
Status: completed
Completion record:
[`notes/2026-09-01-083442-all-ordinary-coefficient-bridges.md`](notes/2026-09-01-083442-all-ordinary-coefficient-bridges.md)

## Exact target

Repair the load-bearing passage from finite maximal-branch tables to natural
coefficient projections before the proof has constructed a multiplicative
ray basis.

The first required theorem is the exact `A03/F01` statement: for its protected
occurrence-wise ray-transversal bases in the ordinary algebra category, every
bad triple has zero coefficient at every selected output source path.  This
must yield the natural Hom-bifunctor retraction used to exclude the reverse
morphism in Claim 4 of Proposition 4.3.

After A03 is closed, inventory every manuscript application of the tree
criterion or a maximal-branch factorization table whose target is the
ordinary algebra rather than a genuine ray linearization.  Prove the required
coefficient statement at each such application or replace it by a single
general lemma whose hypotheses are explicitly verified there.  Applications
already taking place in `kP` are outside the repair because the existing
ray-basis cancellation proof applies to them.

## Conventions and accepted inputs

- `A` is a basic finite-dimensional representation-finite algebra over the
  field assumed in the surrounding manuscript.  The repair should be
  characteristic-independent if the local hypotheses permit it.
- The endpoint-uniserial ray calculus already proved in Section 2, the exact
  coefficient criterion of Section 3, the verified four A03 terminal rows,
  and the finite source-path certificate may be used.
- Standard Auslander--Reiten theory and the campaign's previously accepted
  elementary algebra are allowed.
- Existing Lean declarations and finite programs may guide and audit the
  proof, but the human theorem must state the full universal boundary and
  supply the mathematical reduction.

## Freedom of method

No proposed route is mandatory.  The campaign may use a direct finite
bad-triple classification, a general filtered coefficient lemma, an explicit
module embedding, a different obstruction source, or another self-contained
argument.  Exact computer exhaustion is welcome for genuinely finite source
combinatorics when the surrounding arbitrary-algebra implications are proved
in ordinary mathematics.

## Excluded load-bearing inputs

- No BGRS, Bongartz--Gabriel, covering, cleaving, or reconstruction theorem
  may be imported as a black box to supply the missing bridge.
- Do not replace the bridge by Gabriel's openness of finite representation
  type, an orbit-degeneration argument, or comparably technical algebraic
  geometry.
- Do not assume that an arbitrary ray transversal in `A` is multiplicative,
  that ordinary multiplication agrees with ray multiplication, or that
  representation-infiniteness of `k ray(A)` already transfers to `A`.
- A successful Lean proof is verification evidence, not a substitute for the
  human-readable argument.

## Completion standard

The campaign is complete only when all of the following hold.

1. The universal A03 bad-triple coefficient theorem is proved or the claimed
   reverse-seam conclusion is rigorously replaced by another proof.
2. The resulting Hom retraction and representation-infinite contradiction
   are obtained without circular use of the normed multiplicative-basis
   theorem or standardness.
3. Every other ordinary-algebra use of the same maximal-branch shortcut in the
   zero-detection dependency cone has been inventoried and either certified or
   repaired.
4. The repaired human proof is self-contained at the manuscript's accepted
   level and its exact dependency boundary is recorded.
5. The repaired proof receives a proportionate convention and dependency
   audit.  Paper integration is a separate owner-authorized writing step.

A proof of only the four terminal A03 rows, a finite source-path enumeration
without the arbitrary ambient-basis argument, or an equivalent reformulation
of the missing coefficient theorem is progress rather than completion.

## Initial routes

The first stratum will enumerate the finite A03 source contexts and separate
three kinds of ambient middle vectors: existing source images, protected
identity or shorter-`delta` representatives at repeated-object pairs, and
genuinely competing rays.  It will then test whether endpoint-layer
propagation reduces the third class uniformly to the four terminal rows.  In
parallel only at the level of ideas, the campaign will keep open the
possibility of replacing coefficient projection by a more direct
representation embedding.

## Completion

The A03 bridge is now closed at `proved/agent` level by
[`notes/2026-09-01-082314-a03-generator-naturality-repair.md`](notes/2026-09-01-082314-a03-generator-naturality-repair.md).
Naturality need only be checked against the five source arrows, not against
all two-sided source paths simultaneously.  The 36 resulting one-sided
equations split into twenty stable aligned equations, ten automatic residue
equations, two ordinary-arrow `rad^2` equations, and exactly the four terminal
rows already proved in the manuscript.  Stable endpoint-span cancellation
settles the aligned equations; the repeated-object exception is the literal
shorter-`delta` representative.

The same generator-naturality argument closes `A01`, `A02`, `A04`, and `A05`.
Across the five sources, the 190 one-arrow equations split into 90 stable
aligned equations, 54 automatic identity-output equations, and 46 local
endpoint equations.  The last group is proved by the opposite-control
inclusions, the four A03 terminal rows, ordinary-arrow `rad^2` separation,
and one filtered multiplication argument for the two crossed A05 rows.

These are all ordinary-algebra occurrences before zero detection.  Every
later maximal-branch application has a genuine ray linearization as target,
while the long-arm and characteristic-two sources use direct finite
coordinate projections.  The completion record includes the convention and
dependency audit required by the contract.  Paper integration remains a
separate owner-authorized step.

## Return conditions

Return to the owner if the exact A03 theorem is refuted, if its proof requires
one of the excluded deep inputs, if repairing it changes a major statement of
the paper, or if the remaining obligation is a precise obstruction on which
the available routes have clearly diminishing expected value.
