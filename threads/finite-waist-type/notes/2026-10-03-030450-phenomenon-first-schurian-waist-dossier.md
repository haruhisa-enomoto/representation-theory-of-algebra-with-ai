# Phenomenon-first discovery: relations, thin modules, and proper waists

Date: 2026-10-03T03:04:50+09:00
Agent: Codex (Astra, high)
Authority: dot's next bounded autonomous discovery cycle.
Status: discovery dossier; general statement below is a proof candidate.
No independent audit, owner verification, or publication-novelty claim.

Assumed background: finite-dimensional bound-quiver algebras and their finite
modules. A proper waist is a nonzero proper submodule comparable with every
submodule. A thin module has each simple composition factor at most once.
All constructions below use right modules, with traversal-order paths.

## Three phenomena screened

### 1. Separate silting realizations which cannot coexist -- not selected

Exact recorded example: A=kQ/(ac,bd), with a:1->2, b:1->3, c:2->4,
d:3->4; C=add S_1 and K=add(B_12 direct-sum P_3 direct-sum S_4).
Here B_12 is the thin module on 1->2. Both cuts are individually realized
by three-term silting objects; there is an actual joint aisle, but no
joint silting aisle. Internal Ext^1 vanishes in both cuts.
This is CE/KE claim 48, at its existing proved/agent status.

Tension: finite module data and separate realizations lose compatibility
of the derived data. Representation-finiteness of A does not settle
silting inside the common tilted heart.
Natural question: can the missing compatibility be recognized using the
automorphism action in that heart, without enumerating silting objects?

Fast elimination: the exact example is already explained by that mechanism.
Its source-deleted heart algebra is
B=k(3 --q-> v --x,y-> 4)/(qx). The shear y -> y+t*x preserves
idempotents. A tau-rigid module is fixed up to isomorphism because its
g-vector is fixed; hence surjectivity of x forces surjectivity of y.
The cuts require the opposite rank pattern. Merely repackaging this
as an orbit criterion would be known/tautological. A useful general
finite-input sufficiency criterion remains the existing active Q3/Q4
problem, not a new small phenomenon exposed here.

Record:
../../ce-ke-t-structures/notes/2026-09-17-192112-individually-silting-cuts-without-joint-realization.md
Primary input: Adachi--Iyama--Reiten, arXiv:1210.1036v4,
source/TAUTILTING5.tex 2405--2412, g-vector injectivity.

### 2. Periodic simples with nonperiodic two-dimensional modules -- not selected

Exact recorded example: the 36-dimensional weakly symmetric algebra
Lambda(q) of periodicity claim 7. Its quiver has parallel arrows a,A:1->2,
b,B:2->3, c,C:3->1, with the twelve relations in the linked proof.
For U_lambda of dimension (1,1,0), a acts by lambda, A by 1, and the
other arrows by zero. The simples have period four, whereas
Omega^2 U_lambda = U_(q*lambda). Distinct parameters have zero Hom.
For q=2 over C, every nonzero parameter has infinite orbit.

Tension: a fixed finite collection of simple objects misses dynamics
on a family of fixed dimension. Twisted bimodule periodicity does not
force finite orbits of its automorphism on all modules.
Natural question: which strata of the module parameter space have finite
syzygy orbits, and how does that relate to the twist?

Fast elimination: for this displayed stratum the answer is already exactly
the multiplicative orbit lambda -> q*lambda. Root-of-unity specializations,
period counting, or replotting the orbit would add no new mechanism.
The existing program already records the locally finite field theorem
and the nonsymmetric boundary. No new symmetry-restricted conjecture is
allocated and no periodicity campaign is resumed.

Record:
../../periodicity-conjecture-proof/notes/2026-09-08-222812-twisted-periodic-algebra-with-a-nonperiodic-module.md
The inherited proof/audit provenance is unchanged; it was not re-audited.

### 3. Relations erase one kind of waist parameter but preserve another -- selected

Start with the unrestricted diamond Q above. The thin full-support modules
with (a,b,c,d)=(1,1,1,lambda), lambda!=0, have proper waists and pairwise
distinct path ratio lambda. Adding ac=bd forces lambda=1. Yet the
four-arrow rectangle a->c,a->d,b->c,b->d has thin waist modules with
coefficients (1,1,1,lambda) and a free cross-ratio, without any parallel
directed paths. Thus simply removing graph cycles is the wrong explanation.

The previous waist classifications distinguish path algebras and radical
square zero; neither immediately covers relations identifying longer paths.
Schurian algebras (dim e_i A e_j <=1 for every pair of primitive
idempotents) isolate the representation-theoretic issue: scalar path
ambiguity has been removed in the algebra itself.

Chosen question: for split basic triangular Schurian algebras over an
infinite field, is finite waist type equivalent to the ordinary quiver
having no four-arrow rectangle on four distinct vertices?

This is a question about which module families survive relations, not a
classification of graphs for its own sake. No claim about arbitrary
bound-quiver algebras is inferred.

## Known/new boundary from a primary source

Iovanov--Koffi, On Incidence Algebras and their Representations,
arXiv:1702.03356v5, already classifies thin modules by their annihilator
and first cohomology of an associated poset. In particular, a faithful
thin module forces its algebra to be an incidence algebra.
The rectangle's cross-ratio is itself explicitly their example.

Local source:
references/items/arxiv/1702.03356v5/source/arxiv-source.tex
- lines 848--868: faithful distributive/thin incidence modules and H^1;
- lines 871--885: the four-point rectangle and its cross-ratio;
- lines 1064--1070, label t.Ann: the annihilator quotient;
- lines 1074--1079: annihilator plus H^1 classification.
Primary URL: https://arxiv.org/abs/1702.03356v5

This source was fetched through the repository helper after a local catalog
lookup. These exact statements were read, not inferred from the abstract.
Its left-module formulas are applied to the opposite algebra when needed.
No matching waist criterion was located in this limited check; that is not
a priority claim. No forward-citation campaign was run or claimed complete.

Thus thin-module cohomology, the rectangle parameter, and its gauge
interpretation are KNOWN. The potentially useful contribution here is the
waist-specific reduction below and its short structural criterion. It is
plausibly a standard corollary, not evidence of a new representation theory.

## One small discriminating check

Source-faithful qpa-rust 0.1.0 examined EVERY thin matrix presentation of
the commutative diamond over GF(3), excluding the zero module:
135 inputs, 56 rejected by the relation, 79 valid modules.
Complete QPA submodule lattices and inclusion factorization found 24
waist presentations, in exactly seven QPA-tested isomorphism classes.
The full-support nonzero-arrow case has one class.
Two unrestricted path-diamond controls with lambda=1,2 both have two
proper waists and are nonisomorphic; only lambda=1 satisfies ac=bd.

This discriminates relation-induced collapse from unchanged graph shape.
It does not prove the infinite-field criterion or certify modules with
larger dimension vectors. Thinness in the argument below, not a dimension
cutoff, is what would justify excluding such waist modules.

Reproduce:
    uv run python experiments/finite-waist-type/commutative_diamond_thin_check.py

Manifest: ../../../results/finite-waist-type/commutative_diamond_thin_check.md
Local output: data/finite-waist-type/commutative_diamond_thin_check.json

## A short proof candidate for the selected question

Let k be infinite and A split basic triangular Schurian, with primitive
idempotents e_i. The following argument gives the proposed criterion.

1. A waist module is thin.
   For a proper waist N of M, each N e_i is either zero or M e_i.
   Otherwise choose x in M e_i outside N e_i. Comparability forces
   N inside xA, whose i-component is kx since e_i A e_i=k, a contradiction.
   Let U support M/N and W support N. They are nonempty disjoint sets.
   For each u in U, w in W, and nonzero x in M e_u, the space
   x(e_u A e_w) must equal M e_w. Since dim e_u A e_w<=1, this makes
   M e_w one-dimensional and the resulting map M e_u -> M e_w injective.
   Thus M e_u is also one-dimensional. Every nonzero vertex space is covered.

2. Only finitely many annihilators can occur.
   Every two-sided ideal I is the direct sum of e_i I e_j. Each of these
   is zero or the whole at-most-one-dimensional e_i A e_j. Hence A has
   finitely many two-sided ideals. This elementary fact uses Schurianity,
   not representation-finiteness.

3. Fix one such annihilator I of a waist module.
   By Iovanov--Koffi, B=A/I is an incidence algebra of a poset P, and
   the induced module is faithful thin. Orient P so arrows act upward
   on right representations. All comparable maps are nonzero.
   A submodule is therefore an upper subset W. It is a waist exactly
   when every vertex in U=P\W is below every vertex in W:
   each outside vertex must generate all of the waist.
   Thus P is the ordinal sum U followed by W.

4. A rectangle-free quiver forces U or W to be connected.
   Connectivity here is in the undirected comparability graph.
   If both have at least two components, choose maxima u_1,u_2
   from distinct U components and minima w_1,w_2 from distinct W
   components. Each u_i<w_j is a cover of P. These are four arrows
   forming a rectangle in the quiver of B.
   A quotient algebra's ordinary quiver is obtained by deleting vertices
   and arrows from that of A: rad B=(rad A+I)/I. It cannot acquire a new
   arrow from a path of length two. So this would give a rectangle in A.

5. For this fixed I, there is only one faithful thin module up to isomorphism.
   This can be read from the known H^1 classification; here is the
   elementary scalar argument avoiding any unproved topological step.
   Suppose U is connected. For a multiplicative system of nonzero
   incidence-map scalars, choose w_0 in W and normalize every u->w_0
   scalar to 1 by changes of vertex bases. Multiplicativity makes all
   maps within U equal to 1. Choose u_0 in U and normalize all u_0->w
   scalars to 1, preserving the previous normalization. Along every
   comparability edge of U, multiplicativity identifies its two scalars
   into each fixed w; connectivity makes every cross scalar 1.
   Multiplicativity then makes all maps within W equal to 1.
   The connected-W case is dual. With finitely many I, there are only
   finitely many waist modules.

6. Conversely, a four-arrow rectangle in the quiver of A gives an
   infinite family by inflation from A/(rad A)^2, setting every
   unselected arrow and vertex to zero. On the four selected vertices,
   use coefficients (1,1,1,lambda), lambda in k*. The two target
   spaces form a waist; the cross-ratio distinguishes isomorphism
   classes. This is the already known radical-square-zero obstruction,
   not a new construction.

The positive mechanism is therefore finite annihilator choices plus
trivial scalar gluing on a waist cut with a connected side. The infinite
field is needed only for the rectangle family. The proof is written out
as a candidate, without promoting it to a catalog theorem in this cycle.
No claim of novelty, independence from thin-module theory, or general
classification outside the Schurian class is made.

## Recommendation and canonical implications

This candidate survives as a useful, modest structural corollary connecting
the repository's two waist classifications. It does NOT yet justify a new
theory-development campaign. Recommended next step: a narrowly targeted
comparison of this exact Schurian waist criterion with the older waist
literature and Iovanov--Koffi's predecessors, then decide whether to retain
it as a lemma or a genuine extension. Do not generate a ladder of weakened
hypotheses or run more small-algebra scans.

The missing perspective, if novelty is required, is a mechanism for
non-thin waist modules and varying annihilators; the present cohomological
framework already explains the thin part. That observation is a boundary,
not a newly allocated project.

Keep the finite-waist program active. Record this candidate and its bounded
check in the ledger; retain the existing three established agent claims
unchanged. The Ext-iteration strand is now shelved by dot's explicit
instruction, while its owning higher-duality program remains active.
No manuscript, publication, push, model change, external correspondence,
large computation, unrelated edit, or schedule was initiated.
