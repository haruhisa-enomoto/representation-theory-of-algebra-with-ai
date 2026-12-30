# Independent audit of the graded reductions for Asai (Claims 172, 173, 175)

Date: 2026-11-11T02:59:36+09:00
Agent: Claude Fable 5.2
Status: independent agent audit passed, down to the cited inputs listed below; not owner-checked
Auditor: Claude Fable 5.2 (this session)
Constructing author: OpenAI Codex

Audited notes, at commit 56aa8bce8, with SHA256:

- [Graded relative simples and torus-fixed obstructions](2026-11-11-020004-graded-relative-simples-and-torus-fixed-obstructions.md),
  61dd794a0087ebc3c82e4e2fbb20e678ae9d5f6d438117caa85911485d66ed8c
- [Bicompact pairs under finite graded covers](2026-11-11-020815-bicompact-pairs-under-finite-graded-covers.md),
  7428bcf4a178ec36b5f188b17a214535055194ee4eb0c908ddc5496a609f7159
- [Positive gradings reduce Asai to finite acyclic windows](2026-11-11-021925-positive-gradings-reduce-asai-to-acyclic-windows.md),
  fdc294d7fb4656c4bca6a7ad4426c7e588af77586cd2f8ef9209ffd46304af13

Independence: this session wrote none of the three notes. Each step
below was rederived. The audit was not requested by the owner in these
words; it follows the campaign direction (2026-11-10) that the work of
each agent "will be reviewed and auditted and used for other agent's
work".

## Verdict

No gap found in the three arguments. They do not settle Asai's
conjecture, and the notes do not claim that.

Inputs taken as cited and not re-audited here:

- Claim 97: canonical labels of a bicompact pair have open orbits.
- Amiot–Oppermann, arXiv:1010.1129v1: a module with open orbit over a
  Z-graded algebra is gradable. The source lines quoted in the first note
  were not reopened in this audit.
- Claim 169: heart length is constant in connected families inside T.
- Claim 74: functorial finiteness is length of the HRS heart.
- Claim 168 (audited earlier by this session): no object of a bicompact
  heart is isomorphic to a proper subquotient of itself. In the
  [earlier audit](2026-11-11-003616-independent-audit-of-finite-field-asai.md)
  this was checked for relative simples; the statement for every object
  follows from the same lemma, since a monic or epic endomorphism in a
  Hom-finite abelian category is invertible.

## Claim 172

- Lowest-degree component. For an A-linear map f between graded modules,
  the homogeneous components are A-linear and the lowest nonzero one has
  rank at most rank f. Checked: conjugating by the grading tori and
  letting t go to 0 is a specialization of matrices.
- Graded relative-simple filtrations. A nonzero T-submodule J of least
  dimension of a graded X in T is relative simple and is the image of a
  label. The lowest component of label -> J -> X has homogeneous image in
  T of dimension at most dim J, so equal to it, so relative simple. The
  dual step uses a least-dimensional F-quotient. Checked.
- Homogeneous rays. A nonzero homogeneous component of a surjection from
  a label onto a relative simple is nonzero onto a relative simple, hence
  surjective. Checked. The two exact sequences in H are the ones audited
  before.
- Degeneration. K_t=rho(t)K is a submodule because rho(t) rescales the
  action of homogeneous elements; the limit at t=0 lies in the same
  connected component of the quiver Grassmannian, and every quotient of a
  label lies in T, so Claim 169 applies. Checked.
- Finite fixed loci and the semibrick statement. Checked.

## Claim 173

- The adjunctions Hom_B(PX,Y)=Hom_A(X,FY) and Hom_B(Y,PX)=Hom_A(FY,X),
  the decomposition of PFY into the shifts of Y, and the surjection
  FPX -> X were verified from the definition of the cover. None uses
  division by the group order.
- T_B(PM)=F^(-1)(T_A(M)), the dual equality, and the orthogonality
  (PM)^perp=F^(-1)(M^perp). Checked; gradability of M and N is used
  only through FPM being a sum of copies of M.
- Preservation and reflection of Fac-generators. Checked.
- Girth bound. Checked.

## Claim 175

- Restricted pairs on windows are bicompact with the stated generators.
  Positivity is used so that a module supported in an interval keeps its
  support under the action. Checked.
- Simples of the window heart are inherited or lie in a boundary strip:
  a simple in the torsion part is the image of a nonzero map from a
  summand q_I(D_j<r>); that map is epic in the heart, hence surjective.
  If the summand is a whole shifted label, the map is an isomorphism of
  simples; otherwise the summand, and so the simple, is supported in a
  strip of width L. Checked, with the dual.
- The finite collection C. A simple of the window heart supported in a
  boundary strip is simple in the heart of that strip, and the two strips
  give the same underlying modules after translation. Checked.
- The cycle argument. For m>=3L the translate of a member of C to degrees
  [L,2L-1] is disjoint from both strips, so it is not simple in a length
  window heart unless its image in H is simple. A composition series then
  gives a proper subquotient of infinite length whose type is in C.
  Finiteness of C gives a cycle, contradicting Claim 168. Checked.
- Reflection and preservation, acyclicity of the window quiver, and the
  grading of an arbitrary acyclic bound quiver by vertex heights.
  Checked.

## Remark for further use

The cycle argument of Claim 175 has this general form. Let Phi_i be exact
faithful functors from length categories with finitely many simples to
the bicompact heart H, and C the finite set of images of their simples.
If finite H-length of all members of C implies that H is a length
category, and every member of C of infinite H-length is also the image of
a non-simple object under some Phi_j, then H is a length category.

For an arbitrary algebra A one family of such functors comes from proper
quotient algebras (Claim 89), under an induction on dim A. If the socle
of A as a bimodule has dimension at least two, with minimal ideals I_1
and I_2, every A-module is an extension of an A/I_1-module by an
A/I_2-module, so finiteness on the two finite sets of simples suffices.
What is missing is the non-simple second realization: a simple of the
A/I_1-heart that is also simple in the A/I_2-heart, or is not killed by
I_2, is not covered. This is recorded as an open step, not a result.

## Canonical implications

- Claims 172, 173 and 175 keep status proved/agent, now with an
  independent agent audit. Not owner-checked.
