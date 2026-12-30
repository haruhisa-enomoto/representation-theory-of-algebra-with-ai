# Independent audit of the rank-two bisection proof

Date: 2026-11-10T23:43:23+09:00
Audit performed: 2026-11-10T23:39:26+09:00
Agent: OpenAI Codex
Status: independent agent audit passed for Theorem A and Proposition B; Theorem C wording correction applied on 2026-11-11; not owner-checked
Auditor: OpenAI Codex, primary agent
Constructing author: Claude Fable 5.2

Audited repository note:
threads/brick-semibrick-bicompact/notes/
2026-11-10-232840-demonet-rank-two-by-bisection-of-generic-extensions.md
Commit: aae3410b0
SHA256: 6e560c0a8629e9b6683f604169af4ef316ebbd1a41cf4327697ae4375698a79d

## Canonicalization handoff

Completion (2026-11-11): the other agent applied the finite-cover wording
correction in the proof and Claim 164, linked this audit from the proof and
Claims 164–165, and updated the ledger and active state in commit
`795ffb999`. The original handoff below is retained as the audit record;
its wording and linkage requests are complete. This does not certify a
separate catalog-curation pass or owner checking.

Theorem A and Proposition B pass the independent audit. The rank-two
resolution and its numerical bound stand; the separate stable-family
theorem used for the network consequences was not re-audited here.

The constructing agent should:

- Replace the “only finitely many cones ... meet” clause in Theorem C of
  [the proof note](2026-11-10-232840-demonet-rank-two-by-bisection-of-generic-extensions.md)
  and [Claim 164](../CLAIMS.md#164-rigid-extensions-of-a-one-sided-ext-orthogonal-pair-bisect-and-planar-slices-of-an-e-finite-g-fan-are-finite)
  with “Finitely many cones of the g-fan cover the cone spanned by [E] and [L].”
  Section 5 below explains the distinction and verifies the intended conclusion.
- Link this audit from the proof and Claims 164–165, and reconcile the ledger
  and active-state audit language. Keep the evidence status `proved/agent`;
  independent agent checking does not confer `proved/owner-checked`.
- Review the retained rank-two target entries under the existing owner
  direction before any catalog deletion or renumbering.

The proof note and claim catalog have not been edited in this handoff.

## Verdict

Theorem A and Proposition B pass this audit. The rank-two conclusion
E-finite implies tau-tilting finite, hence brick-finite, is supported by
a complete argument over an algebraically closed field of arbitrary
characteristic. The mixed-quadrant bound 2^(x+1)-2 is also supported.
This is an independent agent audit, not an owner check or formal verification.

There is one overstatement in the higher-rank Theorem C, repeated in
Claim 164. Its proof establishes a finite covering by fan cones, not that
only finitely many ambient cones meet the sector. Replace that clause as
specified below. This issue is not used in the proof of Theorem A.

## 1. Open orbits and representatives

For fixed projective terms, the quotient of the differential space by
maps beta*d-d*alpha is exactly Hom_K(X,X[1]). Its vanishing gives a
surjective differential for the orbit map. The source and target are
smooth varieties, so the orbit is open, including in positive
characteristic. The rigidity locus is open by the maximal-rank condition
on this linear map. All rigid points with these fixed terms lie in the
same orbit because the differential space is irreducible.

Every extension triangle of two two-term complexes is represented by
the displayed block-upper-triangular differential. This remains true
when an intermediate rigid object Z is decomposable or its chosen
representative has contractible summands. Minimal representatives are
not needed during bisection. Thus changing representatives does not
invalidate the extension-family construction.

## 2. The load-bearing bisection step

Let W=Hom(L,E[1]) and let w be the connecting class of the rigid
extension Z. If W!=0, then w!=0, since the split sum E+L would not
be rigid. The two long exact Hom sequences give precisely

 Hom(Z,E[1]) = W/(End(E)*w),
 Hom(L,Z[1]) = W/(w*End(L)).

Both denominator spaces contain w. Each new dimension is therefore
strictly smaller than dim W. The required one-sided vanishings for
(E,Z) and (Z,L) follow from the same triangle, with the direction of
each Hom checked explicitly.

For a>=b, projection onto the b-by-b extension block is a surjective
linear map of affine spaces. The inverse image of the open locus whose
quotient is Z^b is nonempty open. The original rigidity locus is also
nonempty open by (GR). Their intersection is nonempty. At a point of
that intersection, the rigid object has a triangle

 E^(a-b) -> G_(a,b)(E,L) -> Z^b -> E^(a-b)[1].

For a<=b the corresponding subcomplex argument gives

 Z^a -> G_(a,b)(E,L) -> L^(b-a) -> Z^a[1].

These are existence statements about a simultaneously chosen generic
point. They do not require every rigid representative to have the
chosen quotient, nor that an arbitrary quotient of a rigid object be
rigid. That distinction is essential and the recorded proof handles it
correctly. Taking (a,b)=(a'+b',b') or (a',a'+b') proves the full (GR)
condition for the child pairs, for every pair of multiplicities.

## 3. Termination and the numerical bound

Induction on the nonnegative integer dim Hom(L,E[1]) is valid because
all three requirements persist: rigidity of the endpoints, the
one-sided vanishing, and (GR). At zero, all extensions split. A binary
tree of depth at most e has at most 2^e-1 internal nodes. Every summand
of every rigid extension occurs in one of the endpoint objects or one
of those internal-node objects. No bound on multiplicities of summands
is needed.

For rank two, a minimal rigid differential has disjoint projective
supports: otherwise a map which is identity between common projective
summands would lie in the radical by the rigidity formula, impossible.
Thus every mixed indecomposable has the exact terms P_2^b -> P_1^a.
E-finiteness supplies a rigid differential with those terms for every
a,b, establishing (GR) for E=P_1, L=P_2[1]. The four remaining classes
are stalk projectives and shifted stalk projectives.

Every rigid two-term object has at most two distinct indecomposable
summands. Hence the internal nodes contribute at most 2*(2^x-1)
classes in the mixed quadrant. This gives the claimed bound and proves
finiteness independently of Theorem C.

## 4. Checked external inputs

The following local primary sources were inspected, not merely inferred
from their bibliographic descriptions:

- Adachi--Iyama--Reiten, arXiv:1210.1036v4,
  source/TAUTILTING5.tex, Proposition silt2.28 (around lines 1779--1796):
  every two-term presilting object completes to two-term silting;
  together with Proposition number of summands of silting this gives
  the rank bound on distinct summands. Theorem sptsil4 and Lemma
  sptsil1 identify the relevant silting and tau-rigid objects.
- Demonet--Iyama--Jasso, arXiv:1503.00285v6,
  source/content.tex, Theorem brick-tau-rigid-wide-finite (around
  lines 1033--1052): tau-tilting finiteness is equivalent to finiteness
  of all ordinary brick classes.

The proof does not assume that ordinary rigid modules are tau-rigid,
that corners are commutative, or that the algebra is triangular. It
also does not use the author's disposable finite computations as
proof of an infinite-scope assertion.

## 5. Theorem c: what passes and what needs rewording

Lemma 5's tangent-surjectivity proof is valid. The two surjections are

 Hom(L^b,E^a[1]) -> Hom(X,E^a[1]) -> Hom(X,X[1]),

using rigidity and Hom(E,L[1])=0. Their composite is the asserted
extension-block variation. Thus the group-saturation of the extension
family is dominant and meets the open rigid orbit in the full space
of differentials with those terms. Adding contractible summands to
an E-finite minimal representative gives exactly those prescribed
terms. This proves (GR) and hence finite planar coverage.

For precision, rational points of the sector may require positive
integer scaling to become a nonnegative integer combination of [E]
and [L]. Such scaling exists because the generators are integral, and
fan cones are homogeneous. This supplies the rational-density step
also when the generators are dependent. Closedness of a finite union
then gives the whole real sector.

The wording at note lines 35--36, also in Claim 164, should be:

  'Finitely many cones of the g-fan cover the cone spanned by [E] and
   [L]. In particular, every real point of that cone lies in the
   support of the g-fan.'

It should not say 'only finitely many cones ... meet' that cone.
All cones already meet it at the origin. Even with nonzero intersection
intended, the proof does not bound the number of cofaces of a face
contained in the sector. The correct finite-cover statement is all
that the later rational/real coverage argument requires.

A finite induced subdivision of the sector can also be justified:
intersect an arbitrary fan cone with a fixed finite covering. Its
intersection with each covering cone is a face of that covering cone.
There are only finitely many such faces and hence finitely many
possible induced intersections with the sector. This still does not
bound the number of distinct ambient cones producing an intersection.

## 6. Scope of the audit

The independent bisection proof supports Claim 165's rank-two Demonet
conclusion and its numerical bound. The listed stable-family network
consequences additionally use brick-conjectures:5 as the note states;
that separate stable-family theorem was not re-audited in this pass.
There is no new claim that the theorem is owner-checked or literature-
proved, and no claim of a higher-rank resolution.

The audit itself was performed read-only. This report was subsequently
placed in the repository at the owner's request for canonicalization by
the constructing agent. The paused research goal was not resumed.
