# Migration and audit of the received Enomoto question collection

Date: 2026-09-12T21:39:00.827504+09:00
Agent: /root

Status: completed migration; individual evidence statuses below

**Subsequent scope correction:** The owner intended representation-finite
algebras in Q11–18. The unrestricted counterexamples below do not resolve
those questions, and the original 29-answer count is superseded by 21.
See the [remapping and scope correction](2026-09-12-222509-sibling-remap-and-representation-finite-ar-scope.md).

**Further correction after proof-level OP audit:** ENO-016–017 were already
settled by the general valued factor-ladder theorem, and ENO-012–015 are now
proved from its Hom data. The present count is 27/30. See the
[finite-AR audit](../../op-invariance/notes/2026-09-12-224139-finite-ar-reconstruction-and-enomoto-question-audit.md); this supersedes the
blanket unresolved finite-AR status in the earlier remapping.


The owner authorized the new overview thread, complete migration, source
matching and proportional proof checking. This checkpoint does not create a
proof campaign or change other threads’ owner priorities or parked states.

The [question catalog](../QUESTIONS.md) covers all 57 numbered items. The
[status catalog](../STATUS.md) separates exact statements, current answers,
source-local status and existing claim ownership. The eight mathematical
sections match the owner’s webpage. Splitting compound prompts explains the
57 numbers; the repeated gentle-algebra prompt appears once. The webpage’s
Lean/SageMath development wishes are outside this mathematical attachment.

The review read all 57 answer sections, checked the new proofs’ essential
steps, matched the literature needed for accepted answers, and compared
existing exact claims. It did not certify publication priority or conduct a
new exhaustive literature search for all unresolved questions.

## Result

All 28 claimed complete answers pass at the scopes stated in the catalog.
Existing evidence additionally refutes Q6, giving 29 answered source items
and 28 unresolved ones. Several items share proofs or already existed here;
29 is not a count of new results. No status is `proved/owner-checked`.

The checks are divided into coherent proof packages:

- [AR reconstruction](2026-09-12-213900-ar-quiver-reconstruction-audit.md): Q11–18, including the ordinary marked graph,
  component isolation, field choices, syzygies, and global dimensions.
- [Hearts, ICE and monoids](2026-09-12-213900-hearts-ice-and-grothendieck-monoids.md): Q20, 27–28, 39–40, 42–43, 52–54, 56.
- [Higher exact structures](2026-09-12-213900-higher-exact-structure-proof-audit.md): Q50–51, with explicit scrutiny of
  representability without idempotent completeness.
- [Wide-poset and relative-finiteness boundaries](2026-09-12-213900-wide-poset-and-relative-finiteness-boundaries.md): Q33–34,
  37, 45–46, including the missing computational certificates.

## Existing claims and corrections

### Q1–10

Q1 remains the active [boundedness target](../../boundedness-counterexample/LEDGER.md).
The attachment’s phrase “currently paused” is the sender’s record, not owner
direction for this repository. Q2 and Q5 are the same equality with different
packaging; the [Proj=Inj thread](../../proj-inj/LEDGER.md) remains parked.
Q3 and Q7 retain the bounds and implications in homological Claims 19 and 22.
No consequence is inferred from the now-false universal IGSO antecedent.

Q4 is not AUS-028. The latter assumes a contravariantly finite
self-orthogonal perpendicular and is answered by the Bongartz-completion
argument. Q4 quantifies over an arbitrary extension-closed category with a
finite Ext-progenerator and enough Ext-injectives; those hypotheses do not
identify it with that perpendicular. Q9 requests a classification criterion,
so the known failure of transitivity is not a complete answer. Q10 has no
new argument in the attachment.

For Q6, [homological Claim 153](../../homological-implications/CLAIMS.md#153-a-simple-counterexample-to-iwanagagorenstein-self-orthogonality)
already gives a ten-dimensional algebra B over C with both self-injective
dimensions two and a self-orthogonal right simple L of infinite projective
dimension. Its complete proof and independent audit are the owning evidence.
The statement uses left modules here: use B^op and the same right B-module,
which preserves the two-sided Iwanaga–Gorenstein hypothesis and all relevant
Ext/pd data. This is an existing `proved/agent` refutation, not a fresh
verification of every step in that prior counterexample.

For Q8, [homological Claim 72](../../homological-implications/CLAIMS.md#72-projectively-wakamatsu-tilting-need-not-be-ar-tilting)
is stronger than the attachment. Its r=2 commutative algebra becomes the
attachment’s R after permuting variables. The source proof in lines 588–717
was checked directly: coefficient-of-x coinduction reduces regular Ext to
S=k[y,z]/(y,z)^2; the minimal-cover kernel is k^t and Ext²_S(M,S) has dimension
3t, so the perpendicular is exactly the S-free modules. The embedding
m↦(dm,m) in R⊗_S M has cokernel M with x acting by −d. Dualizing supplies
DR as Ext-progenerator. For a putative right approximation P→k, the operator
D₁ on ker D₀/im D₀ has finite spectrum. Choosing λ outside it forces every
map R/(x−λy)→P→k to vanish, contradicting the nonzero residue map. This proves
the complex-field instance independently; the earlier all-field result keeps
primary ownership. No new citation to Xi or Takahashi is needed for this proof.

### Q24–26, Q31 and Q44

[Brick Claim 32](../../brick-conjectures/CLAIMS.md#32-torsion-posets-do-not-determine-faithfulness-or-classical-tilting)
already answers the faithfulness and classical tilting reconstruction questions,
using a three-dimensional path algebra and a four-dimensional loop algebra
with pentagonal torsion posets. The attachment uses different cyclic Nakayama
witnesses, and explicitly distinguishes the simplicial complex. Its complete
calculation was checked:
A=C(1→2→1)/(ab), with right-to-left composition, has projective lengths
(3,2), five indecomposables, and a six-element torsion lattice consisting of
two three-edge chains sharing endpoints. The chain swap sends the faithful
class generated by P₁ to the class generated by P₂, annihilated by a.
All these classes are functorially finite. The radical-square-zero two-cycle
has the same torsion lattice but only its two projectives have finite pd;
A also has the rigid pd-one simple S₁. Thus the classical tilting complexes
have different numbers of vertices. No assertion is made about recovering
all higher-pd partial tilting complexes from a different input invariant.

[Brick Claims 4–5](../../brick-conjectures/CLAIMS.md#4-an-infinite-ext-orthogonal-rigid-semibrick-in-global-dimension-two)
already own the Q31/Q44 example. The six independent length-two relations,
three vertices and eight arrows give dimension 3+8+16−6=21. Inverting both
identity arrows makes all three vertex spaces equal and imposes precisely
the sl₂ relations. Morphisms are exactly intertwiners, and vertexwise kernels,
cokernels and extensions preserve invertibility. Complete reducibility and
the irreducibles V(n) give a semisimple wide category with infinitely many
internal projectives. This matches the prior identity-arrow construction,
not a new algebra or a new campaign resolution. Functorial finiteness is
absent; neither Q45 nor Q46 is answered by this example.

### Other unresolved items and crosswalk

Q19 is the general torsion-lattice realization problem; the negative
sufficiency test Q20 does not classify all realizable lattices. Q21–23 have
no proposed proof. Q32 is the bounded-semibrick question in the existing
[brick campaign](../../brick-semibrick-bicompact/LEDGER.md); its mandate is
unchanged. Q35–36 and Q38 are linked to the brick theory map without treating
finite examples or specific gentle subclasses as general classifications.
Q41 still asks for classes satisfying an Ext-projective count; the accepted
ICE formula answers a different question. Q45–46 are AUS-036 and Q47 has
AUS-037 as its finite-count part. Q48–49 are broad classification requests.
Q29–30 and Q55–57 retain partial source coverage rather than an assertion
that nothing is known; the Enomoto–Saito source has conditional localization
formulas relevant to Q57.

## Evidence not supplied

The source refers to `verification/nakayama_boolean.py`,
`verification/e6_noncrossing_sbd.py`, certificates, search records and
`verification/README.md`. None came with this attachment. Thus the claimed
all-split-Nakayama result through five simples and hereditary E₆ symmetric
Boolean decomposition remain `unverified`. Neither is recorded as
`verified-computationally`. The 28-case ICE experiment is also unverified,
but the accepted general ICE proof does not depend on it.

## Canonical implications

The new thread owns the 57-item source crosswalk and newly audited proof
packages. Existing exact claims remain in their primary threads, with links
back to the overview. Q6 is corrected in this overview to the existing
refutation. Missing certificates do not create new owner tasks or permission
requirements, and the source-local paused wording changes no owner direction.
