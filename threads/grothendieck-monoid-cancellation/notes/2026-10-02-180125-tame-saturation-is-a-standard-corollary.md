# Tame saturation is a standard corollary: follow-up and shelving recommendation

Date: 2026-10-02T18:01:25+09:00
Agent: Codex (Astra, high)
Type: bounded discriminating follow-up; symbolic proof and literature comparison
Status: proved/agent consequence of identified literature; no novelty claim

Assumed background: finite-dimensional quiver representations, torsion-free
classes, and elementary affine/projective varieties. The term "generic" means
on a nonempty Zariski-open subset. This note uses representations with arrows
acting from source to target, equivalently the repository's right modules with
row actions. No independent audit was commissioned.

## Decision

**Recommend shelving this lead as a new research question.** The proposed tame
assertion follows in a few lines from canonical-decomposition scaling and the
properness of quiver Grassmannian incidence. It is stronger than the initial
question: every representation of dimension m*d has a subrepresentation of
dimension d. Extension closure and functorial finiteness are unnecessary.

Keep the explicit wild boundary construction and this short explanation as
useful records. Do not pitch the contrast as a newly discovered unsolved
phenomenon. No affine D4 computation is needed: the general argument covers
its exceptional tubes. This is a recommendation about this exploratory lead,
not an owner decision to park the existing cancellation thread.

## Exact question and answer

For an algebraically closed field k, a finite acyclic Dynkin or extended Dynkin
quiver Q, and a full additive submodule-closed subcategory F of finite-dimensional
kQ-representations, put

`S(F)={dim X : X in F} subset N^{Q_0}` and `L(F)=Z S(F)`.

Saturation means: for **every** d in L(F) and integer m>=1,
`m*d in S(F)` implies `d in S(F)`.
This quantifies over actual k-representations, not generic ones only.
For a torsion-free class F, these hypotheses hold, whether or not F is
functorially finite or its dimension monoid is finitely generated.

**Answer: yes, over every algebraically closed field, in all characteristics.**
The exact corollary is recorded at proved/agent: the input theorems are known,
and the short implication is spelled out below. We did not locate a paper
stating this precise corollary in the language of torsion-free classes.

The lattice is unambiguous. If a simple occurs in an object X of F, every
prefix of a composition series of X belongs to F. Differences of successive
prefix vectors yield that simple's coordinate vector. Thus L(F) is exactly
the coordinate lattice on the support of F. Also, m*d being nonnegative
forces d nonnegative. This checks the group-completion formulation, not just
an informal assertion about rays.

## Structural proof: generic direct summands become universal subobjects

In fact let Q be any finite acyclic quiver over an algebraically closed field,
and suppose the canonical decomposition of d is

`d = alpha_1 (+) ... (+) alpha_s`,

with every alpha_i real or isotropic. The (+) notation records the dimensions
of the indecomposable summands of a generic representation, including repeats;
it does not prescribe particular isomorphism classes.

Schofield's scaling theorem says that the canonical decomposition of m*d
consists of m copies of each alpha_i. Thus a generic representation of dimension
m*d has a direct summand of dimension d: select one copy for each occurrence
in the displayed decomposition.

Now take the closed incidence variety

`Z={(M,(U_i)) : U_i subset k^{m*d_i}, dim U_i=d_i, M_a(U_i) subset U_j for every arrow a:i->j}`

inside `Rep_Q(m*d) x product_i Gr(d_i,m*d_i)`. Its projection to Rep_Q(m*d)
is proper, because the Grassmannian factor is projective. Therefore its image
is closed. The previous paragraph shows that this image contains a nonempty
open subset of the irreducible affine space Rep_Q(m*d). Its image is consequently
all of Rep_Q(m*d). For every k-representation M of dimension m*d, the fiber
contains a k-point since k is algebraically closed. This gives the required
subrepresentation of dimension d.

For Dynkin or extended Dynkin Q the quadratic Euler form is nonnegative, so
all Schur roots in a canonical decomposition are real or isotropic. The
criterion therefore applies to every d. If M belongs to F, its subrepresentation
also belongs to F, proving saturation.

This argument does **not** presume that F(d) is open. An arbitrary torsion-free
class is an intersection of potentially infinitely many Hom-vanishing conditions;
an unrestricted intersection of opens need not be open. The proper-incidence
argument avoids that otherwise unjustified step entirely.

## The two-arrow case: explicit check against the owner's classification

Enomoto's *Monobrick*, Example 7.5, already classifies all torsion-free classes
via their simple objects. Relabel the vertices so that the arrows are 1 -> 2,
and write

`p_j=(j-1,j)`, `delta=(1,1)`, `i_j=(j,j-1)`.

These are the dimensions of the preprojective P_j, homogeneous regular simple,
and preinjective I_j respectively. The dimension monoid of F is generated by
the dimensions of its relative simple objects, because every object has a finite
F-composition series and finite direct sums are allowed. Translating the seven
cases in that classification gives the following complete table (x,y are
nonnegative integers throughout):

| Source case | Generators of S(F) | Exact set of dimension vectors |
| --- | --- | --- |
| M0 | none | {(0,0)} |
| M1, j=1 | p_1 | {(0,y)} |
| M1, j>=2 | p_1,...,p_j | {(x,y): (j-1)*y >= j*x} |
| M2 | all p_j | {(0,0)} union {(x,y):y>x} |
| M3 | p_1 and delta | {(x,y):y>=x} |
| M4, j>=2 | p_1, delta, i_j | {(x,y):j*y >= (j-1)*x} |
| M5 | i_1 | {(x,0)} |
| M6 | p_1 and i_1 | N^2 |

There are eight rows only because M1's axis case is separated. In M3, any
nonempty subset of homogeneous tubes has the same dimension monoid.

For M1, set N=j-1. A sum of t vectors (r,r+1), 0<=r<=N, has y-x=t and
0<=x<=N*t. Conversely every integer in that interval is a sum of t integers
between 0 and N. This proves the stated inequality, including the origin.
For M4, write x=j*c+b with c=floor(x/j) and 0<=b<j. Then
`c*i_j+b*delta` has minimal second coordinate
`x-floor(x/j)=ceil((j-1)*x/j)`; add copies of p_1 for all larger y.
The other rows are immediate. Each listed condition is preserved under
positive division in its supported lattice, so every case is saturated.

M2 is not finitely generated and its real cone is not closed, but its
saturation is perfectly well-defined. This is one reason to use "saturated"
for the unrestricted question instead of tacitly assuming an affine monoid.
The complete two-arrow answer is an elementary consequence of the owner's own
classification, not an independent new research discovery.

## Focused self-check of the wild contrast

The previous dossier constructed M_n over the three-arrow quiver using
`(I_n,C_n,E_11)`, with C_n cyclic. For finite nonempty D subset positive integers,
let B be the union of the submodules of the M_n, n in D. Then F=Filt(B) really
is the smallest torsion-free class containing these modules:

- splice filtrations for extension closure;
- intersect any subobject with filtration terms; each resulting quotient
  embeds into an original factor, hence into an M_n;
- use split extensions and subobjects for direct sums and summands.

Thus no additional closure operation was left unchecked. Every factor has
second dimension at least its first, since its a-arrow is injective. For a
balanced submodule of M_n, the two vertex spaces coincide and are invariant
under C_n and E_11. The latter generate all matrix units, over every field,
so the submodule is zero or all of M_n. A balanced filtered object must have
balanced factors. Therefore the **exact diagonal intersection** remains

`S(F) intersect N*(1,1) = {h*(1,1):h in <D>}`.

The ambient lattice matters here: 2*N is saturated in its own group 2*Z, but
L(F)=Z^2, so (1,1) is a genuine missing lattice point in the D={2} example.
D={2,3} also gives the simpler witness (2,2),(3,3) present and (1,1) absent.
The prior Euler-form argument still shows that these F have no nonzero
relative Ext-injectives and hence are not functorially finite.

The finite-field two-arrow example from the prior dossier also remains valid.
It explains the algebraic-closure hypothesis: a nonempty geometric
Grassmannian fiber need not have a point over the original nonclosed field.
No new module computations were needed in this follow-up.

## Known results, mechanism, and limits

The user's existing Problem 9.5 concerns normality for functorially finite
torsion-free classes over general artin algebras. This trial instead removed
functorial finiteness and restricted the ambient algebra to tame hereditary.
The wild examples do not refute that original problem. The positive corollary
settles the tame hereditary portion without using functorial finiteness.
Nothing here settles normality for general bound algebras, or cancellation of
the actual Grothendieck monoid. Indeed the source already has a two-arrow
Kronecker example where cancellation fails despite the now explicit saturated
dimension monoid.

Chindris characterizes Dynkin/Euclidean quivers by saturation of **orbit
semigroups**, which are weights of semi-invariants nonvanishing at a fixed
representation. They are not S(F), and no identification of the two monoids
has been made. His proof highlights the same canonical-decomposition scaling
input. It helped identify the standard mechanism, rather than providing a
license to substitute one monoid for another.

The more precise explanation is dimension-specific: absence of non-isotropic
imaginary Schur summands makes multiples split generically, and properness
turns generic splitting into universal subobject existence. It already applies
to suitable dimension vectors in wild quivers. Tame type ensures that it applies
to every dimension vector. We do not claim an if-and-only-if characterization
of algebras by saturation of all torsion-free dimension monoids.

## Primary sources and exact scope

1. H. Enomoto, *Monobrick, a uniform approach to torsion-free classes and wide
   subcategories*, arXiv:2005.01626v3, Example 7.5.
   https://arxiv.org/pdf/2005.01626v3
   Local source `references/items/arxiv/2005.01626v3/source/arxiv-source.tex`,
   lines 2483-2530: bricks and the complete M0-M6 list; the final paragraph
   of the example distinguishes functorial finiteness of M3.
2. H. Derksen and J. Weyman, *The Combinatorics of Quiver Representations*,
   arXiv:math/0608288v2, Section 2.4, Theorem 2.14 (Schofield's Theorem 3.8).
   https://arxiv.org/html/math/0608288v2#S2.SS4
   Local source `references/items/arxiv/math-0608288v2/source/stab.tex`:
   line 372 fixes an algebraically closed field without a characteristic-zero
   restriction; lines 688-727 state canonical decomposition and its scaling.
   Lines 632-642 explicitly discuss the positive-characteristic version of
   the neighboring generic-subrepresentation theorem. Lines 669-682 describe
   the projective incidence projection. Our proof only uses scaling and the
   elementary properness construction written above.
3. C. Chindris, *Orbit semigroups and the representation type of quivers*,
   arXiv:0708.3413v2, Theorem 1.1, Theorem 3.1, Proposition 3.2.
   https://arxiv.org/html/0708.3413v2#S3
   Local source `references/items/arxiv/0708.3413v2/source/arxiv-source.tex`,
   lines 145 and 207 impose characteristic zero; lines 649-728 explain the
   scaling argument. This source alone would not support our all-characteristic
   formulation, so the preceding arbitrary-characteristic source was checked.
4. H. Enomoto, arXiv:1908.05446v3, Problem 9.5 and its standing hypothesis:
   local `source/arxiv-source.tex` lines 3188-3210 under that reference item.
   https://arxiv.org/pdf/1908.05446v3

Versioned source archives for items 2 and 3 were obtained with the repository's
fetch helper and remain local/untracked. No exhaustive novelty or forward-citation
review is asserted; the decision to shelve needs only the explicit standard
argument, not a claim that this exact corollary has previously been published.

## Canonical implications and handoff

Record the universal subobject corollary and update the ledger's earlier
proposed tame question to answered by a standard consequence. Preserve the
original dossier and its evidence unchanged. The prior finite midpoint census
is no longer evidence needed for the tame assertion. There is no remaining
mathematical gap in the implication recorded here beyond reliance on the cited
standard inputs; it is not independently audited or owner-checked.

No further calculations, affine-D4 case accumulation, or automatic next campaign
are recommended for this lead. Present it, if useful, as a concise explanatory
observation and a successfully eliminated candidate, not as the trial's first
new worthwhile conjecture.
