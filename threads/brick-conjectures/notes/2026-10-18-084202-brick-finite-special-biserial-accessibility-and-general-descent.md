# Brick-finite special-biserial accessibility and the general descent boundary

Date: 2026-10-18T08:42:02+09:00
Agent: OpenAI coding assistant (constructing lead)
Status: proved/agent. The subsequent owner-requested independent audit accepted §§1–3 at 2026-10-18T08:49:38+09:00; the computation and general investigation in §§4–5 were outside that audit. Nothing is owner-checked. General representation-finite no-gap remains open.

## Scope and authorization

The owner asked to extend the biserial argument, ideally to all
representation-finite algebras, then requested a further attack and clarified:
“Goal all cleared. Attack usually. It has nothing to do with goal.” This
resumes ordinary directed investigation of the general no-gap problem. It
creates no persistent harness goal, standalone new campaign, or manuscript
edit authority. The old general discovery pause no longer blocks this task.

This note proves a genuine extension in the finiteness hypothesis, gives a
central-quotient extension beyond biserial algebras, and records the remaining
general descent obstruction. The constructive biserial proof and its
independent audit remain the inputs established earlier. A subsequent
[owner-requested independent audit](2026-10-18-084938-brick-finite-special-biserial-independent-audit.md)
accepted the new extension and examples in §§1–3; its scope excludes the
general descent investigation and computational package.

Unless stated otherwise, k is algebraically closed, A is basic and finite
dimensional, and modules are finite-dimensional right modules. A brick has
End=k. Paths and row-action matrices use traversal-order multiplication.
“Brick-finite” means finitely many brick isomorphism classes, not finite
representation type.

## 1. Brick-finite string algebras have finite-type faithful brick quotients

**Proposition.** Let A be a brick-finite string algebra and M a brick.
Then M is a string module and B=A/ann_A(M) is a representation-finite
gentle algebra.

**Proof.** A band module cannot be a brick over a brick-finite algebra.
Indeed a brick band must have rank one, and varying its nonzero band
parameter produces infinitely many nonisomorphic bricks. For the exact
source statement see Schroll–Treffinger–Valdivieso, Proposition
`prop:bandbrick`, at the locator below. Alternatively the brick locus in
the one-parameter family is open, so one brick parameter gives infinitely
many; the band classification identifies parameters only up to a finite
ambiguity. Thus string/band classification makes M a string module.

The [faithful-quotient lemma](2026-10-17-231924-biserial-brick-accessibility-via-gentle-endpoints.md#1-a-faithful-brick-string-has-a-gentle-acting-algebra)
(Claim 56) makes B gentle. Inflation preserves endomorphisms and distinguishes
isomorphism classes, so B is brick-finite. Plamondon's Theorem 1.1, together
with the brick-finiteness characterization of tau-tilting finiteness, says
that a brick-finite gentle algebra is representation-finite. Hence B has
finite representation type. ∎

No claim is made that the original A is representation-finite. Its band
modules can all be nonbricks. Nor are Ext groups transported from A to B:
any subsequent local cut inequalities are evaluated over B.

## 2. Accessibility for every brick-finite special-biserial algebra

**Theorem.** Let A be a brick-finite special-biserial algebra. Every nonsimple
brick M has a brick submodule or quotient of dimension dim M−1. Consequently
all its bricks are recursively accessible through bricks, and, if A is
nonzero, its brick dimension spectrum is {1,2,…,D} for some finite D.

**Proof for string algebras.** Apply the proposition to M. The already
proved finite-type gentle endpoint theorem and local-cut criterion over B
produce a brick simple cut. The underlying submodule or quotient remains
the same after inflation to A, and its endomorphism ring is unchanged.

**Reduction from special biserial to string.** Let S be the sum of the
socles of the nonuniserial indecomposable projective-injective summands of
A. Wald–Waschbüsch's reduction applies without representation-finiteness:
C=A/S is a string algebra, and every indecomposable other than those
exceptional projective-injectives is annihilated by S. The remaining
projective summands are also annihilated by S, as in the earlier audited
reduction. Since C is a quotient of A, it is brick-finite.

A nonexceptional brick therefore descends to C, where the string case gives
a brick simple cut. If M is exceptional, it is projective and its socle is
simple. Every nonzero quotient N of a projective brick P is a brick: an
endomorphism of N lifts along P→N to an endomorphism of P, which is scalar,
and surjectivity makes the original endomorphism scalar. Hence M/soc M is
the required brick quotient.

Repeating the theorem on each resulting brick gives all smaller positive
dimensions. Brick-finiteness supplies a finite maximum D. ∎

This includes the earlier representation-finite biserial theorem, since
Skowroński–Waschbüsch makes a representation-finite biserial algebra special
biserial. It does **not** claim the corresponding extension to every
brick-finite biserial algebra: the finite-type reduction to special biserial
cannot simply be used after dropping finite representation type.

### A connected representation-infinite example in the new scope

Take vertices v,p,q and arrows

```text
a:v→p, c:p→v, b:v→q, d:q→v,
A = kQ/(ca,cb,da,db).
```

This is a nine-dimensional string algebra: its basis consists of the three
vertices, four arrows, and the two paths ac,bd. Every path of length three
vanishes. The vertex v is a node: all incoming-to-outgoing compositions at
v are zero.

For a brick M, if an incoming action at v is nonzero, its image gives S_v
in the socle. Brickness forces S_v out of the top, so the incoming images
span M_v; consequently both outgoing maps vanish. If no incoming action is
nonzero, both incoming maps vanish already. Thus every brick factors through
either the outward fork v→p,v→q or the inward fork p→v,q→v. Each is a
hereditary A3 algebra. Their six indecomposables are bricks, and the only
common ones are the three simples. Therefore A has exactly nine bricks:
three of dimension one, four of dimension two, and two of dimension three.

Nevertheless A is representation-infinite. For λ in k*, put dimension two
at v and one at p,q, and take

```text
a=b=[[1],[0]],  c=[[0,1]],  d=[[0,λ]].
```

The relations hold. The endomorphism at v is exactly
`[[r,s],[0,r]]`, with scalar r at p and q. Hence the endomorphism algebra is
the dual numbers and the module is indecomposable. Its nonzero path actions
satisfy `M(bd)=λ M(ac)`, so different λ give nonisomorphic modules. This is
an all-characteristic argument, not a finite census.

## 3. A central-quotient extension beyond biserial algebras

**Lemma (any field).** Let A be a finite-dimensional algebra and let J be
the ideal generated by Z(A)∩rad A. Inflation identifies the bricks of A/J
with all bricks of A. It preserves dimensions and the existence of brick
simple cuts. Thus A and A/J have the same brick spectrum and satisfy brick
accessibility simultaneously.

**Proof.** If z is central and in the radical, multiplication by z is a
nilpotent A-linear endomorphism of a brick. A division ring has no nonzero
nilpotents, so z annihilates every brick. Its generated ideal does too.
Every brick therefore descends to A/J. Inflation is fully faithful, and
submodules and quotients of a module killed by J are also killed by J.
These observations give all assertions. ∎

**Corollary.** Over an algebraically closed field, if A/J is brick-finite
special biserial, then A is brick-finite and has brick accessibility and
no gaps. The algebra A itself need not be biserial or representation-finite.

For example, for any finite-dimensional commutative local k-algebra R with
residue field k and any brick-finite special-biserial B, all bricks of
R⊗_k B are precisely the inflated bricks of B: the kernel of R⊗B→B is
generated by the central nilpotents r⊗1 with r in rad R. Taking
`R=k[x,y]/(x,y)^2` and `B=k(1→2→3)` gives a connected nonbiserial example
with brick spectrum {1,2,3}. Its ordinary quiver has two loops and the
outgoing chain arrow at vertex 1, violating the biserial outdegree bound.
This is an elementary transport consequence, not a claim of publication
novelty or a solution for arbitrary finite-type faithful quotients.

## 4. The ordinary general attack: tested boundaries

The existing inaccessible seven-dimensional brick still refutes universal
brick simple cuts, including universal positivity of the local Hom/Ext
margins. It does not refute no-gap or cut-and-deform descent.

The [fixed-census continuation](../../../results/brick-conjectures/no-gap-continuation.md)
records eleven explicit presentations over F5, with replay of all saved
modules and complete AR-neighbour closure. Eight are one-point extensions
or opposite-algebra coextensions of the inaccessible-brick algebra; three
are loopless six-vertex attachments to the Schurian square example.
In particular the previously unresolved presentations R6 and R24 now have
complete censuses. Each checked algebra has coordinate descent for its
brick dimension vectors.

There is a stronger explanation than the dimension-vector check: every
nonsimple brick in these censuses has a strictly positive local cut margin,
except the inherited seven-dimensional brick (or its dual), whose already
constructed six-dimensional replacement deforms to a simple cut. The
split-census transport (Claim 47) and Hom/Ext base change therefore establish
cut-and-deform descent for these eleven algebras over the algebraic closure
of F5. This remains an explicitly bounded result.

Five other inherited attachment candidates did not finish within their
180-second diagnostic guards: extension [9] and coextensions [2,7], [2,24],
[7], [24], in the old 57-module catalog's indexing. They are **undecided**,
not excluded and not evidence of representation-infinitude. Scratch
presentations and logs are under
`.research-scratch/brick-conjectures/2026-10-18-no-gap-general/`.

## 5. Exact general obstruction

No argument here proves that, for every finite-type brick M, there is a
simple cut N and a brick B of the same vector with N in the closure of the
orbit of B. The missing step is global selection of a coordinate and an
appropriate component, not the existence of deformation formulas once a
good cut has been selected.

The inherited [deformation criteria](2026-10-04-192317-deforming-simple-cuts-into-bricks.md)
remain useful: a direct sum of two Hom-orthogonal bricks is a degeneration
of a brick exactly when one cross-Ext group is nonzero. The
[cut-stratum formulas](2026-10-04-192927-generic-cut-strata-and-the-selection-gap.md)
do not force such a direct sum, and some cut vectors admit no brick at all.
An infinitesimal deformation with scalar stabilizer still needs an
integration argument; finite representation type alone does not supply it.
The computations above produce no new counterexample to the proposed global
selection statement, but also no proof of it. The new special-biserial
extension bypasses this selection problem by recovering finite type in the
faithful gentle quotient; it does not solve selection for arbitrary modules.

## Checked literature and provenance

- Pierre-Guy Plamondon, *tau-tilting finite gentle algebras are
  representation-finite*, arXiv:1809.06313v3, `source/arxiv-source.tex`,
  lines 220–222 (`theo::main`), with arbitrary-field convention at lines
  236–238 and the Demonet–Iyama–Jasso equivalence at lines 249–254.
  Exact input: a brick-finite gentle algebra is representation-finite.
- Sibylle Schroll, Hipolito Treffinger and Yadira Valdivieso, *On band modules
  and tau-tilting finiteness*, arXiv:1911.09021v2,
  `source/arxiv-source.tex`, lines 363–374 (`prop:higherbands`) and
  505–518 (`prop:bandbrick`), algebraically closed convention at line 263.
  Only the exclusion of brick bands is needed, not an assertion that
  exceptional projective-injective bricks are string modules.
- Wald–Waschbüsch, *Tame biserial algebras*, J. Algebra 95 (1985), 480–500,
  §2, p. 485. The managed page image was checked again: the socle-ideal
  reduction is for arbitrary special biserial algebras, not only finite type.
- The gentle endpoint proof and faithful-quotient lemma are the October 17
  constructing-agent results, accepted by the October 18 independent audit.
  The local-cut criterion retains its original `/root/brick_nogap_sources`
  provenance. The finite-field transport and inaccessible-brick deformation
  retain their October 4 constructing-agent provenance.

Forward-citation queries for both arXiv sources completed against the two
configured providers. Screening their returned metadata supplied no identified
brick no-gap resolution; this is not an exhaustive novelty audit. Both source
files and citation-query outputs are retained in ignored local storage;
the bibliographic identities and checkable locators above are tracked.

## Canonical implications

Strengthen Claim 53 to brick-finite special-biserial accessibility, including
the central-quotient corollary, while retaining the independently audited
finite-type biserial result as an input and special case. Add the finite-type
faithful-quotient consequence to Claim 56. Record the owner's general directed
resumption and the bounded continuation certificate. Do not mark general
representation-finite no-gap solved, extend the independent audit's scope
to the computation or general investigation, or edit the live manuscript.
