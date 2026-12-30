Date: 2026-09-28T11:12:35+09:00
Agent: /root
Type: literature

# Audit of stable brick families for E-infinite algebras

## Verdict and scope

Theorems A and B, the stronger component theorem, and Corollaries C--F
pass this proof audit. The incidence lemma and the minimum-image stability
argument are valid in arbitrary characteristic. Several omitted
justifications and a missing qualifier are supplied below; none breaks
the main results. The final example's missing ray and failure of
tau-convergence also check out. Its minimal brick-infinitude is a matching
literature input, rather than a new classification proof in this audit.
The ancillary assertion of wild representation type is not needed for
these conclusions and is not promoted as a separately audited result.

The primary results are `proved/literature`, with an agent proof audit,
not owner-checked. Consequences using existing repository agent proofs
remain `proved/agent`; those earlier proofs have not been independently
reaudited here. The owner's request authorizes this source audit and its
canonical consequences, not resumption of either paused campaign.

Assumed background: finite-dimensional module categories, projective
presentations, Auslander--Reiten translation, and basic algebraic geometry.
Throughout, k is algebraically closed, A is finite-dimensional and basic,
and modules are finite-dimensional left modules in the paper's conventions.
There is no characteristic-zero or tameness assumption. Morita equivalence
extends the existential conclusions to nonbasic algebras. An integral
weight theta acts on dimension vectors; stability means theta(B)=0 and
theta(L)<0 for every proper nonzero submodule L. A brick has End_A(B)=k.

E-finite means every integral projective Grothendieck class is in the
support of the two-term silting (tau-tilting) fan. Equivalently, every
generically tau-regular component has a dense orbit. A component Z is
tau-regular when its generic orbit codimension c(Z) equals the generic
value of dim Hom(X,tau X). E-infinite means failure of E-finiteness.

## Bibliographic identity and source locators

- Kaveh Mousavand and Charles Paquette, *A Proof of the Second
  brick-Brauer-Thrall Conjecture for E-infinite algebras* (2026).
- Exact version: [arXiv:2609.31417v1](https://arxiv.org/abs/2609.31417v1),
  submitted September 25, 2026; the landing page listed only v1 at audit.
- Local source: `references/items/arxiv/2609.31417v1/source/ArxiV_Sept2026_1_.tex`.
- Original source archive SHA-256:
  `15ab0dba7f9012d330ab6ae282634346f973828a3dd986eeee835c2b58fd130d`.
- Conventions and definitions: lines 87--128. Main statements: 139--205.
  Presentation input: 221--246. Incidence lemma: 252--305.
  Minimum-image lemma and stability proposition: 310--355.
  Component theorem and Theorem A: 361--402. Theorem B: 406--411.
  Example: 416--442.

The versioned original was fetched through `tools/fetch_arxiv.py` and
preserved unchanged. TeX suffices: the quiver and block equations are
explicit in source, so no PDF transcription or visual recovery was needed.
This is not a forward-citation survey or a publication-priority claim.

## Proof audit

### Generic presentations and the weight identity

For a tau-regular Z with c(Z)>0, choose a fixed minimal projective shape
P_1 -> P_0 and a nonempty open U in H=Hom_A(P_1,P_0) whose cokernels X_p
belong to Z and satisfy dim Hom(X_p,tau X_p)=c(Z). This is the correct
scope of the cited presentation theorem. Bobinski--Schroer,
arXiv:2502.13709v2, `source/TauRegComp_2026.tex`, lines 2356--2440
(`cor:bundle2`, `cor:bundle3`), supplies the required statement;
lines 2460--2498 (`cor:bundle4`) give the disjoint projective supports.

The sentence at line 361 of the audited paper omits the tau-regular
qualification when recalling disjoint supports for a general component.
Insert it. The actual theorem and its application already impose it,
and the incidence argument does not require disjoint supports.

Writing sigma=[P_0]-[P_1], the transpose/Nakayama construction gives
an exact sequence

    0 -> Hom(X_p,M) -> Hom(P_0,M) -> Hom(P_1,M)
      -> D Hom(M,tau X_p) -> 0.

Consequently sigma(M)=dim Hom(X_p,M)-dim Hom(M,tau X_p).
This is ordinary Hom into tau X_p, not stable Hom and not merely Ext^1.
Minimality is required for this equality in its stated form.

### Incidence lemma, including nonminimal presentations

Fix nonzero B and let a=dim Hom(P_0,B), b=dim Hom(P_1,B), N=dim H.
The incidence variety I_B={(p,q): q:P_0 ->> B, qp=0} is a vector
bundle of rank N-b over the nonempty open set of epimorphisms in
Hom(P_0,B), or is empty. Indeed projectivity of P_1 makes
Hom(P_1,P_0) -> Hom(P_1,B) surjective for each such q. In the nonempty
case I_B is irreducible and has dimension N+a-b.

If its projection to H is not dominant, the closure of the image is
the required proper closed set. If it is dominant, its generic fibre
has dimension a-b. At p in the image, the fibre is the open set of
epimorphisms X_p ->> B in ker p_B, where p_B(q)=qp. Hence its dimension
is a-rank p_B. Dominance therefore forces rank p_B=b generically;
the rank-drop locus is proper closed.

Line 284 uses the implication Hom(B,tau X_p) != 0 => rank p_B<b for
arbitrary p, although the preceding equality was stated only for minimal
presentations. The implication remains valid: any projective presentation
splits as its minimal presentation plus contractible summands and a
summand (Q -> 0). Thus coker p_B is the direct sum of
D Hom(B,tau X_p) and Hom(Q,B). Alternatively, restrict all bad sets to
U, where presentations are minimal; this is sufficient for the theorem.
This supplies the missing justification without altering the lemma.

Only finite unions of proper closed sets occur. No uncountability of k
is used; in particular the proof applies to algebraic closures of finite
fields.

### Minimum images are stable

Choose a nonzero f:X -> tau X with image B of minimum positive dimension.
Any nonzero noninvertible endomorphism of B would compose with
X ->> B -> tau X to give a smaller nonzero image. Hence B is a brick.

For an exact sequence 0 -> L -> B -> Q -> 0 with L,Q nonzero,
minimality gives Hom(X,L)=0 and Hom(Q,tau X)=0. The inclusion of L
and the quotient onto Q give sigma(L)<0 and sigma(Q)>0, respectively.
With ell=[A], so ell(M)=dim_k M, define

    theta_B = (dim_k B) sigma - sigma(B) ell.

Then theta_B(B)=0 and
theta_B(L)=(dim Q)sigma(L)-(dim L)sigma(Q)<0. This checks both the sign
and integrality of the proposed weight, including the vacuous simple
case. This argument is useful independently of generic components.

### Infinitely many images, one weight, and positive orbit codimension

For every p in U choose a minimum image B_p. It is both a quotient of
X_p and a submodule of tau X_p, so p lies in its bad incidence set.
Finitely many isomorphism classes of B_p would cover U by finitely
many proper closed subsets of H, impossible. The dimensions of B_p
are componentwise bounded by dimvec X_p=d. Pigeonhole therefore gives
infinitely many classes of one vector b<=d. The formula for theta_B
depends only on b and the fixed sigma, so they share one integral weight.

Some component W of rep(A,b) contains infinitely many of these stable
bricks. Its stable locus is nonempty open, hence dense. The proof at
lines 390--398 does not explicitly finish c(W)>0. Every brick orbit
has dimension dim G_b-1, the maximum possible for a nonzero module.
If c(W)=0, each such orbit in W is open dense, and two distinct such
orbits cannot coexist in the irreducible W. This contradicts the
infinite family. It also shows these bricks cannot be ordinarily rigid.

### Theorem B and the corollaries

A stable family gives infinitely many distinct points of its finite-type
moduli space, hence positive dimension. Conversely, if a fixed-dimension
semistable moduli space is positive-dimensional, there are infinitely
many polystable isomorphism classes. If only finitely many stable factors
of vectors b<=d occurred, only finitely many direct sums of them could
have vector d. Thus one obtains infinitely many stable modules of some
fixed vector b<=d, as asserted at line 409.

For a rigid integral theta, the semistable category is the perpendicular
category of a two-term presilting complex and has finitely many simples,
at most rank A, by silting reduction. These simples are the theta-stable
modules. The paper expresses the same fact through left-finite wide
categories. Matching source inputs are Asai, arXiv:2604.04505v1,
`source/bicompact_tors1_arXiv1.tex`, lines 663--703 (presilting cones and
numerical torsion pairs), and Asai, arXiv:1610.05860v5,
`source/arxiv-source.tex`, lines 185--210, 255--287 (left-finite semibricks,
their cardinality bound and finite algebra models). This contradiction
proves stably-discrete iff E-finite. The usual multiplicity-free
semi-invariant formulation is the same moduli condition used in the paper.

Corollary C uses Hom-orthogonality of distinct stable objects for one
weight. Corollary D uses that containing every rational vector forces
density of the fan. For Corollary E, ordinarily rigid modules have open
orbits, so in each fixed dimension vector there are only finitely many
rigid isomorphism classes. An infinite stable family contradicts cofinite
ordinary rigidity. Do not use the false converse from open orbit to
ordinary rigidity.

Corollary F uses quotient inflation and the matching theorem in
Mousavand--Paquette, arXiv:2103.12700v2,
`source/Minimal_tau_tilting_infinite_algebras_Version_2`, lines 738--740:
a minimal brick-infinite algebra with infinitely many unfaithful bricks
is brick-continuous. The preceding proof is at lines 710--734. A minimal
counterexample to second brick BT can in fact now be required to be
E-finite, which is stronger than the stated g-tame restriction.

## Final example

The algebra is exactly Wang's Omega_3, arXiv:2206.00239v2,
`source/arxiv-source.tex`, lines 88--101 and 638--799, where minimal
tau-tilting infinitude is proved. This matches minimal brick-infinitude.
It is already the algebra in brick-semibrick-bicompact:87, with a stronger
agent numerical analysis; it is not a new repository counterexample.

In the project's right-module/path convention it has projective dimensions
(1,3), (0,3), and Cartan form q(x,y)=x^2+3xy+3y^2. This positive-definite
form is bounded away from zero on the normalized g-vector sphere, so
tau-convergence is impossible. The definition being checked is
arXiv:2311.14863v3, `source/Third_Version__Dec_2025_.tex`, lines 872--881.
This gives a simpler complete justification than only evaluating the
unique missing direction. It agrees with the existing evidence for Claim 87.

The block reduction in lines 426--439 of the audited source identifies
the remaining infinitesimal orbit map with that for a pair of
(a-b)-by-b matrices. The pertinent Kronecker datum is the dimension
vector (b,a-b), up to orientation, rather than literally the g-vector
named there. A generic Kronecker representation of unequal coordinates
is rigid (a sum of adjacent preprojectives or preinjectives); for equal
positive coordinates its generic self-Ext is nonzero. Thus the missing
ray is exactly R_{>0}(2,-1): the cones between adjacent Kronecker
preprojective or preinjective rays cover every real direction on either
side, not merely the integral points. For a<=b the source's cokernel description
must also retain the unused degree-minus-one projective summands;
these form a presilting presentation with the S_1 summands. Other
quadrants are projective or shifted projective cones since
Hom(P_1,P_2)=0. These observations complete the g-tameness argument.

For the claimed unfaithful brick family, take vector spaces k at 1 and
k u + k v at 2, gamma(1)=u, alpha(u)=v, beta(u)=lambda v, and both
loops zero on v. Commuting with gamma and alpha forces every endomorphism
to be scalar; an isomorphism forces equality of lambda. The nonzero
element beta-lambda alpha annihilates this module. This is a direct
all-characteristic verification of the source's family, not a finite-field
computation or an independently proposed counterexample.

## Canonical implications

1. Own the minimum-image stability construction and the E-infinite stable
   family theorem in brick-conjectures:52--53, at `proved/literature`.
   The latter includes the component bound b<=d and Theorem B.
2. Demonet's conjecture and stable second brick BT are now equivalent,
   using Theorem B for the reverse direction. Neither is resolved for
   arbitrary brick-infinite algebras. Ordinary second brick BT remains
   open in the residual E-finite case; its converse implication to Demonet
   would additionally require the stable-brick conjecture.
3. Apply the source to the existing generic-grain-to-nonrigid-weight proof
   in brick-semibrick-bicompact:139: any generic grain forces a fixed-vector
   infinite stable semibrick without E-tameness or central finiteness.
   Keep the older quantitative bounds under their stated hypotheses;
   the new existential theorem supplies no uniform endolength bound.
   An arbitrary generic brick need not be a grain, so the full generic-brick
   conjecture is still open. This combination retains `proved/agent`.
4. Apply Corollary E to brick-semibrick-bicompact:137. Cofinite ordinary
   rigidity implies E-finiteness. In rank at most three, the recorded
   wall argument gives finitely many nonconvex wall hyperplanes; its
   integral-completeness theorem then gives brick finiteness. Thus remove
   E-tameness from that rank-three result. More generally the same wall
   hypothesis now yields stable brick families for every brick-infinite
   algebra in that class. These use the existing agent wall theorem,
   without independently auditing it or upgrading its evidence status.
5. Add the paper's corroboration and missing-ray statement to the existing
   Omega_3 claim; retain the agent status of its sharper Euler minimum.
   Preserve both campaign pauses and all eight unrestricted open targets.
