# When does an ideal quotient preserve all short exact sequences?

Date: 2026-10-03T03:43:30+09:00
Agent: Codex (current runtime model and reasoning settings unchanged)
Scope: bounded autonomous discovery cycle; no independent audit campaign.
Status: explicit obstruction proved/agent; general criterion is a proof candidate,
not owner-checked or independently reviewed; novelty not established.

## Question and reason for choosing it

Starting knowledge: finite-dimensional module categories, ideal quotients,
short exact sequences, and the defining splitting property of extriangulated
conflations with a zero endpoint.

Let A be a finite-dimensional algebra over a field k, and let Z be a full,
isomorphism-, finite-direct-sum-, and summand-closed subcategory of mod A.
Write Q = mod A/[Z] and q for the additive ideal quotient. The notation
[Z] means maps factoring through an object of Z.

The repository's fixed-middle image theorem (claim 41) distinguishes pointed
torsion theories of Q from those lifting to pretorsion pairs of mod A. Even an
abelian Q can overcount. In mod k(1 -> 2), killing the projective-injective
P = (k --id--> k) gives a semisimple additive quotient with four pointed
torsion pairs, only one of which lifts. This is inherited evidence from
the July 12 stable-image theorem and its A2 certificate, not re-audited here.

The initial question was whether extension data on Q could explain the missing
ambient information. The sharper question, formulated before the discriminating
example, was:

> For which Z can Q carry an extriangulated structure such that q sends
> EVERY ordinary short exact sequence in mod A to a conflation?

This fixes the additive ideal quotient. Replacing it by a Gabriel--Zisman
localization, or only retaining selected short exact sequences on the source,
does not answer the question as stated. Nor is an s-torsion pair automatically
the pointed torsion theory used in claim 41.

The first positive control is Z = add P above: quotienting by
projective-injectives is standard. Its sequence S2 -> P -> S1 becomes
S2 -> 0 -> S1. Thus the additive semisimple category alone forgets an
extension relation. The second control is Z = add S1: the same sequence
would become S2 -> P -> 0, forcing the surviving nonisomorphic objects S2
and P to be isomorphic. This is impossible.

The more discriminating test below keeps strong closure and approximation
properties, rather than repeating this elementary failure.

## One controlled family and its exact obstruction

Let B be any finite-dimensional k-algebra. Work in the abelian category C of
arrows of finite-dimensional right B-modules: objects are maps U -> V and
morphisms are commutative squares. This is a finite-dimensional triangular
matrix algebra's module category. Let

    D = { M --id--> M : M in mod B }, up to isomorphism.

D is additive and summand-closed. It is wide: kernels, cokernels, and images
of maps between identity arrows are identity arrows, and extensions of
identity arrows are isomorphism arrows. It is closed under ambient projective
covers and injective envelopes: these are the identity arrows of the
corresponding covers and envelopes in mod B.

**Family statement (proved/agent).** The additive ideal quotient C/[D] admits
an extriangulated structure carrying the image of every short exact sequence
of C to a conflation if and only if B is semisimple.

For the forward obstruction, take any nonsplit sequence

    0 -> M --i--> E --p--> N -> 0

in mod B. It gives the componentwise short exact sequence in C

    0 -> X=(M -> 0) --(i,0)--> Y=(E --p--> N)
      --(p,id)--> D_N=(N --id--> N) -> 0.

There are no nonzero morphisms from X to any object of D. Indeed, the
commuting square to L --id--> L forces its source component to be zero.
Consequently [D](X,X)=0. If q(i,0) had a left inverse, its source component
would give an actual B-linear retraction of i, contradicting nonsplitness.
But a conflation qX -> qY -> 0 necessarily has its first map invertible.
No choice of the extension bifunctor or negative extensions can fix this.

Conversely, if B is semisimple, every identity arrow is both projective and
injective in C. The standard projective-injective quotient construction
gives the desired structure. This is the only literature ingredient here.

An entirely explicit witness is B=R=k[e]/(e^2), S=R/(e), E=R, with
i(1)=e and p the quotient. Every R-linear a:R -> S satisfies a(e)=0.
Therefore every composite X -> Y -> X is zero, whereas id_X survives the
ideal quotient. This computation is exact over every field and uses no
finite enumeration or numerical approximation.

For this witness D=add{(S=id S),(R=id R)}, so D is even functorially finite.
Thus wide closure, projective-cover closure, injective-envelope closure,
and functorial finiteness together do not suffice. The obstruction is a
mixed extension, with one endpoint to be killed and one endpoint surviving.

## The missing mechanism: a general criterion candidate

The example suggests a precise answer, rather than a new definition.
For any Z as above, write C0 for modules having no nonzero direct summand
in Z. The following equivalence has a complete agent proof candidate below:

1. Q admits an extriangulated structure in which the image of every
   ordinary short exact sequence is a conflation.
2. Z is extension-closed, and, for every Z0 in Z and X in C0,

       Ext^1_A(Z0,X) = 0 = Ext^1_A(X,Z0).

No image-closure, representation-finiteness, or algebraic closedness is
needed for this candidate. C0 is only an additive complement on objects;
it is not asserted to be extension-closed. In the A2 positive example,
S1 and S2 lie in C0 but their extension P does not.

**Necessity.** The kernel on objects of q is exactly Z, by summand closure.
An extension with both endpoints in Z has image a conflation 0 -> qE -> 0;
hence E is in Z. This proves extension closure.

If X belongs to C0, the ideal [Z](X,X) is contained in the Jacobson radical
of End_A(X). To see this, decompose X into indecomposables. A component of
a factorization through Z cannot be an isomorphism between isomorphic
indecomposable summands: such an isomorphism would make that indecomposable
a summand of an object of Z. The usual Krull--Schmidt description of the
categorical radical gives the assertion, including repeated summands.

Now consider 0 -> X --i--> E -> Z0 -> 0. Its image has zero last term,
so qi is invertible. Lift a left inverse to g:E -> X. Then gi-id_X
belongs to [Z](X,X), so gi is invertible, and i is a split monomorphism.
Thus Ext^1_A(Z0,X)=0. Applying the dual argument to
0 -> Z0 -> E -> X -> 0 gives the other vanishing.

**Sufficiency candidate.** Put on mod A the standard relative exact
structure consisting of the short exact sequences remaining exact under
both Hom_A(Z0,-) and Hom_A(-,Z0), for all Z0 in Z. These conditions define
an exact structure; they are stable under the exact-category operations
(equivalently, successively apply the projectively and injectively relative
substructure constructions). All objects of Z are projective-injective
for this structure. Its quotient by [Z] is therefore extriangulated.

It remains to check the demand concerning ALL original short exact
sequences; merely producing the relative quotient would not suffice.
Decompose their endpoints as X0 + Z1 and Y0 + Z2, with X0,Y0 in C0.
The mixed Ext groups vanish, so the extension class has just two diagonal
components, in Ext^1_A(Y0,X0) and Ext^1_A(Z2,Z1). The sequence is
isomorphic to the direct sum of representing sequences for those components.
The first sequence belongs to the relative exact structure, by the two
mixed Ext vanishings. The second has all three terms in Z, using extension
closure, and becomes the zero conflation. Hence the image of the entire
original sequence is a conflation in the constructed quotient.

This supplies the extra verification needed beyond the standard relative
quotient theorem. It does not assert that the quotient retains the original
Ext bifunctor: internal extensions between killed objects must disappear.
The statement concerns existence of the stated structure, not uniqueness.

## Early literature comparison and novelty limit

1. Campanini--Fedele, *Building Pretorsion Theories from Torsion Theories*,
   Algebr. Represent. Theory 28 (2025), 737--753,
   DOI https://doi.org/10.1007/s10468-025-10337-6.
   Local published-text derivative:
   references/derived/text/campanini-fedele-building-pretorsion-2025.txt,
   Theorem 5.4 around lines 480--549 and A2 discussion around 667--720.
   Its quotient statement concerns canonical Z-exact sequences becoming
   kernel-cokernel pairs, not all ordinary short exact sequences.
   An older cited source/main.tex path is absent; no historical notes were
   rewritten to conceal that mismatch.

2. Adachi--Enomoto--Tsukamoto, *Intervals of s-torsion pairs in
   extriangulated categories with negative first extensions*,
   arXiv:2103.09549v1, local source/arxiv-source.tex, lines 194--249 and
   327 onward. Negative first extensions presuppose an extriangulated
   structure. They cannot turn the explicit noninvertible map above into
   the required conflation. The s-torsion definition also has different
   requirements from a pointed torsion theory in an additive category.

3. Fang--Gorsky--Palu--Plamondon--Pressland,
   *Extriangulated ideal quotients, with applications to cluster theory
   and gentle algebras*, arXiv:2308.05524v2:
   https://arxiv.org/abs/2308.05524v2.
   Local source references/items/arxiv/2308.05524v2/source/v2.tex:
   lines 556--569 give relative substructures; 611--655 define and construct
   their extriangulated ideal quotients; 726--770 explain passage to relative
   structures and the projective-injective special case; 779--806 exhibit
   an obstruction for a different ideal.
   Their construction preserves the relevant source extension bifunctor.
   Our sufficiency uses their standard mechanism after changing the source
   structure, and separately checks the images of all original sequences.
   This is a strong reason to regard the criterion as a modest application,
   not an independently new theory. This source is NOT Liu--Zhou.

4. Liu--Zhou, *Extriangulated ideal quotients and Gabriel--Zisman
   localizations*, arXiv:2208.04536v2,
   https://arxiv.org/abs/2208.04536v2; and Nakaoka--Ogawa--Sakai,
   *Localization of extriangulated categories*, arXiv:2103.16907v2,
   https://arxiv.org/abs/2103.16907v2.
   Only discovery abstracts were checked in this cycle. They establish the
   relevance of localization and subfactor constructions, not an exact match
   to the fixed-whole-category ideal quotient criterion above. No theorem
   from their full texts is claimed to have been checked.

The focused search did not certify novelty of the criterion or family.
Some broad search queries returned irrelevant results; that is not evidence
of a literature gap. There was no forward-citation clearance or independent
proof review. No paper-stated open conjecture is claimed resolved.

## Outcome and handoff

The initial hope of obtaining a general intrinsic pretorsion-lifting theory
from an extriangulated enrichment fails: even a very well-behaved
image-closed middle can prohibit the required enrichment. Mixed Ext, rather
than closure under covers/envelopes alone, explains the obstruction.

The strongest deliverable is the exact arrow-category witness plus the
mixed-Ext criterion proof candidate. They answer a narrowly framed
categorical-operation question, but do not yet offer the genuinely new,
substantial research direction sought in the delegation. Do not expand this
into an Auslander--Solberg program or another easy-corollary campaign.

If continuing this particular strand, first perform a narrowly bounded
comparison of the criterion with ideal-quotient/localization hypotheses,
and check the sufficiency argument above. Only if that reveals a real
missing mechanism should there be further work. Otherwise retain this as
an explanatory boundary and choose a different unresolved conceptual
question. No classification census is recommended.

Verification in this cycle: symbolic exact calculations and the displayed
proofs; no new QPA run, computational dataset, source download, subprocess
research worker, or external audit. Earlier A2 counts remain inherited
evidence. No existing active campaign or user session was resumed.

## Canonical implications

Add a short stable-quotient caution and this note's pointer to the owning
ledger. Do not promote the candidate into CLAIMS.md, change existing evidence
statuses, or alter owner direction. No paper manuscript is changed.
