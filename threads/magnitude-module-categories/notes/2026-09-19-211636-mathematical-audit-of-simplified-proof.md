# Mathematical audit of the consolidated magnitude proof

Date: 2026-09-19T21:16:36+09:00
Agent: Codex (GPT-6)
Status: agent mathematical audit completed; no substantive gap found
Audited artifact: `threads/magnitude-module-categories/SIMPLIFIED-PROOF.md`
Audited Git blob: `541bc901af4d374e175f70854c9ef0981b6e3c7e` (1,064 lines, revision of 2026-09-19 20:48)

## Conclusion and scope

The complete assembled proof supports the magnitude inequality and its special
biserial equality criterion for every finite-dimensional representation-finite
algebra over an algebraically closed field. I found no false step, circular
use of the general inequality, missing mathematical hypothesis, or unresolved
load-bearing gap. No change to the mathematical argument is required by this
audit. This is an agent audit of the new assembly, not owner verification or a
formal proof. The theorem and its constituent claims remain `proved/agent`.

This audit was conducted by the manuscript-writing session, separately from
the session that constructed the replacements. No subagent was launched.
All Sections 1–13 were read; the main new arguments were reconstructed, and
the sensitive standard-form and one-sided biseriality imports were checked
against the primary sources. Ordinary finite-dimensional AR theory and the
stated classical theorems are inputs, not reproved here. The live manuscript,
frozen F1, and Lean source were not edited. This is not an exposition review.

## Local argument: Sections 2–9

1. **Quotient sequences.** A vanishing composite modulo maps through B can
   be lifted and corrected by a map through B using the ambient almost split
   factorization. The corrected composite is zero in mod A, so the ambient
   exact sequence supplies the weak kernel or cokernel. The proof uses a weak
   cokernel only when the first endpoint survives, and a weak kernel only when
   the last endpoint survives. These are exactly the cases established.
   Projective/injective boundary cases and zero translates are covered.
   Maps through B lie in the square of the radical between survivors, so the
   irreducible bases and minimality assertions descend as claimed.

2. **Boundary multiplicities.** In the finite-kernel lemma, the obstruction
   to extending ker(f) -> Z is Ext^1(Im(f),Z), which vanishes by the stated
   hypothesis. Scalar endomorphisms identify the kernels as actual submodules;
   injectivity and End(I)=k then make the maps proportional. Bounded length
   plus finite representation type gives finitely many possible kernels,
   including decomposable kernels. The field is infinite. AR duality supplies
   the needed Ext vanishing for boundary objects. This proves multiplicity
   one without the general realization theorem.

3. **Heights and counts.** In the topological induction, the arrows
   tau(X) -> Y paired with arrows Y -> X have already been processed.
   Consequently all predecessors Y have the same height. Radical nilpotence
   then identifies every path length and proves (4.2), without a mesh
   presentation or a purity theorem. Reindexing the incoming-arrow sum by tau
   gives precisely a_D = 2N_D-L-2 and epsilon = L-(p-1).

4. **Poset equivalence.** Fullness at a non-tau-projective X uses the weak
   cokernel just verified and the surjectivity of F(theta(X) -> X).
   Essential surjectivity uses the actual ambient module M=V/Im(alpha).
   Its relation module is generated at e; hence Hom(K,tau_A Q)=0 for each
   quotient-boundary Q and Ext^1(Q,K)=0. Maps from Q therefore lift to V.
   Exact evaluation gives Me=W and F_s(M)=sum_(t<=s) W_t=W_s.
   This proves equivalence with the whole category T-Sp, with no hidden
   restriction to a subcategory of poset representations.

5. **Intrinsic equality.** The square tuple (a,-c,0,...) is nonzero and lies
   in the kernel of the right almost split map, even in characteristic two.
   Its weak-kernel factorization and the height equality identify its source
   with the translate of its target. Two squares built from a three-element
   antichain contradict injectivity of translation. Dilworth and the explicit
   simultaneous-basis argument then imply that every indecomposable has total
   dimension one. The empty-poset/single-object case also satisfies the formulas.

6. **Relative sequences and compensation.** The restriction End(q) ->
   End(R_B q) is a unital surjection onto a nonzero ring; because End(q)=k,
   the restricted kernel is indecomposable. This establishes minimality of the
   restricted almost split map. The new arrow bound uses an irreducible
   B-map being monic or epic and the correct injections on Ext. In the new
   sequence, the Ext map to the ambient translate vanishes; this removes the
   old middle summands from the compensation inequality. Distinct left and
   right endpoints justify summing it. The crossing-arrow bijection counts
   multiplicities once and gives r=z-p+1. Thus sigma(A)-sigma(B)=epsilon+c-r
   and both nonnegativity and directed equality follow.

## Global argument: Sections 10–12

The stronger standard-form input is valid: one needs the full equivalence
between ind S and the mesh category, not merely an AR-quiver isomorphism.
Quadratic homogeneous mesh relations give the Hom grading used here. The
regular right module gives End_S(S)=S with ordinary composition, so the module
side and the sign in Hom_gr(M_X<s>,M_Y<t>)=Hom^(s-t)(X,Y) are correct.

The graded classification is valid. In the degree-zero identity decomposition,
every summand belongs to the local ring End_gr(V); therefore one is a unit.
The homogeneous factors split V off a shift of an ungraded indecomposable,
forcing an isomorphism. Finite support proves uniqueness of the shift.
No general gradability theorem is assumed. The shift strictly decreases along
nonzero nonisomorphisms, which makes the interval algebras directed.

The finite-category/module equivalence uses monotonicity of degrees at the
interval boundary; a product cannot leave an interval and return. All objects
in a nonzero radical-square factorization into an interior target occur in
the same interval, which verifies the interior arrow count.

Here is an explicit bound behind the O(1) notation. Put

    D = sum_X (u_X-l_X),
    C_Y = sum_X dim_k Hom_S(X,Y),
    a = a(S).

For m>=2h, N(S_m)=(m+1)N(S)-D exactly. Let B_m be the sum of indegrees
at targets outside 0<=t<=m-2h. There are at most 3h such shifts for each Y,
and the sum of all incoming homogeneous Hom dimensions at a fixed target is
C_Y. Therefore

    0 <= B_m <= 3h sum_Y C_Y,
    sigma(S_m) = (m+1)sigma(S) + 2h a - 2D - B_m.

In particular the absolute error is bounded by
2h a + 2D + 3h sum_Y C_Y, independently of m. This certifies the limit in
Section 11 and, with r fixed, its use as q increases in Section 12.
It uses only the directed theorem already proved in Section 9.

For equality, the separation length r+h+1 puts different retained blocks at
least h+1 degrees apart. No morphism crosses such a gap, and no morphism
within a block factors through a deleted vertex. The quotient is exactly
S_r raised to the q-th product power. Directed deletion gives
q sigma(S_r)<=sigma(S_M); division by q forces sigma(S_r)=0 when sigma(S)=0.
This extra step is essential: bounded error alone would not prove equality.

For C=S_(h+2), homogeneous incoming irreducible bases yield the underlying
almost split S-sequence with middle in degrees [1,h+1]. Its degree-zero
factorization and minimality properties survive in C. A nonprojective middle
summand M_Y<1> still has its own nonsplit epimorphism with middle and kernel
in [2,h+2]. Thus it remains nonprojective, which proves the required
beta_R(S)<=beta_R(C). No preservation of injectivity, nor a converse
projectivity implication, is used.

## Source checks

- **Bongartz–Gabriel / Bretscher–Gabriel.** BG Section 2.9, p. 343,
  takes the AR quiver to a Riedtmann quiver; its defining conditions in
  Section 2.8 make the mesh category an Auslander category. The proposition
  at the end of Section 2.4, p. 339, identifies it with the indecomposable
  modules over its projective-vertex subcategory. BrG Section 3.1, p. 36,
  identifies that subcategory as the standard form and states preservation
  of representation type and AR quiver. BG Section 5.1, p. 352, also gives
  the associated-graded mesh description. Existing page images 9, 11, 13,
  22 and BrG page 16 under `references/derived/pages/magnitude-graded-standard-form/`
  were inspected. The Section 2.9 definition was read in the preserved text.

- **Skowroński–Waschbüsch.** The rendered printed pp. 172–173 in
  `references/derived/pages/skowronski-waschbuesch-two-sided-criterion/`
  explicitly support the one-sided condition. Page 172 states
  beta_L=beta_R when either is at least three, and therefore the equivalence
  of beta_L<=2, beta_R<=2 and max(beta_L,beta_R)<=2. The corollary on p. 173
  identifies the last condition with biseriality in finite representation
  type. Page 172 attributes the observation to Gabriel via private
  communication; the consolidated proof correctly treats the published
  statement as a literature input. The corollary alone would not justify
  the one-sided formulation.

- **Pogorzały–Skowroński.** Proposition 1 on p. 464 has no hereditary-factor
  hypothesis: all indecomposable modules being multiplicity-free suffices.
  The more restrictive Theorem 1 above it is not the input used. Theorem 2
  on p. 466 gives precisely the special biserial presentation needed.
  Both pages were visually verified using the repository renderer; new
  derivatives are under `references/derived/pages/magnitude-simplified-proof-audit/`.

- **AR duality and BHK.** AIR's versioned TeX, Section 1.2, verifies the
  stable/costable conventions and duality. BHK's versioned source statements
  `lem:MagARQuiver` and `thm:SpecialBiserial`, already checked in this session,
  give the count and converse used here. The ordinary AR facts and Dilworth's
  finite-poset theorem remain explicitly stated classical inputs.

## Assessment for manuscript integration

This is a substantive simplification. It removes the local general quotient
and realization imports, the local mesh-presentation and purity proofs, and
the global Galois pushdown/locality/deletion-order averaging machinery.
The explicit poset-representation equivalence survives with a direct proof.
The height argument, generated-relation construction, uniform count and
separated-copy equality argument should stay explicit when integrated.

The standard-form theorem remains a substantial input whose classical proof
uses coverings. The finite intervals are degree unfoldings. Thus the proof
is suitable as the new manuscript basis, but does not establish independence
from covering theory throughout its dependencies. This audit does not assess
first-reading exposition; manuscript terminology should retain the owner's
full left/right tau-sequence names.

## Canonical implications

The consolidated assembly has now received a separate agent mathematical audit
with no substantive gap found. Its evidence status and Claims 3, 9 and 21
remain `proved/agent`; no owner-checked or formal status is inferred. Only
audit metadata and present-facing ledger/active-state pointers are synchronized.
The mathematical proof body, live paper, F1 and Lean remain unchanged.
No computation or data output was produced. Rendered source pages are reference
derivatives, not mathematical computation certificates.
