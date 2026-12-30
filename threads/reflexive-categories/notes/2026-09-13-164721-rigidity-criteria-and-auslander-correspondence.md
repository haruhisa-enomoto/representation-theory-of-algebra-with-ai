# When reflexive equivalence forces Morita equivalence

Date: 2026-09-13T16:47:21+09:00
Agent: /root
Status: proved/agent, using the identified literature inputs below

## Scope and terminology

The owner asked for classes beyond the hereditary examples and
k(1 → 2 → 3)/J². Call A rigid in this note if every finite-dimensional
k-algebra B with ref B ≃ₖ ref A is k-linearly Morita equivalent to A.
This is a local abbreviation, not a claim of established terminology.
All algebras are nonzero and finite-dimensional, and modules are finite
right modules. The field k is arbitrary except where specified. Endomorphism
rings multiply by composition, and D means Hom_k(−,k).

The structural deductions have agent proofs, not owner verification. No
novelty claim is made. The cited literature establishes the inputs specified
below, rather than an asserted attribution for this rigidity formulation.

## An exact criterion for a basic algebra

Let A be basic, with primitive orthogonal idempotents e₁,...,eₙ summing to 1.
Then A is rigid if and only if both conditions hold:

1. ref A = proj A.
2. For each nonempty proper subset S of {1,...,n}, writing e = Σ_{i∈S}e_i,
   at least one of the following fails: Ae is reflexive as a right eAe-module;
   the natural left-action map A → End_{eAe}(Ae) is an isomorphism.

The second condition is a finite list of module and algebra tests. The first
condition is a separate problem about A; no general algorithm for checking
it is asserted here.

### Why all reflexives must be projective

If X is a nonprojective indecomposable reflexive A-module, then the
enlargement lemma, reflexive-categories:1, gives

ref A ≃ₖ ref End_A(A ⊕ X).

The endomorphism algebra has n+1 simple isomorphism classes, whereas A has n.
Indeed the basic module A ⊕ X has n+1 pairwise nonisomorphic indecomposable
summands, and their projections give the primitive idempotents of its
endomorphism algebra. Thus it is not Morita equivalent to A. Reflexivity
passes to direct summands, so this proves necessity of condition 1.

### Why the proper-corner tests are exact

Under condition 1, A itself is a basic additive generator of ref A. The
finite corner criterion, reflexive-categories:3, therefore applies with
C = End_A(A) = A. Its passing corners form a complete list of the basic
algebras with equivalent reflexive category. Every proper corner has fewer
than n simple isomorphism classes, so is not Morita equivalent to A.
Consequently rigidity is exactly the absence of a passing proper corner.

## A sufficient condition preserved under taking corners

**Proposition.** Suppose A is basic and

ref(eAe) = proj(eAe)

for every nonempty sum e of primitive idempotents, including e=1. Then A
is rigid. In particular it suffices that gl.dim(eAe) ≤ 2 for every such e.

Proof. Pull a basic regular B back along ref A → ref B. Since ref A = proj A,
its inverse image is a basic projective eA and B ≅ eAe. For this corner the
reflexive category consists of projectives and has exactly as many
indecomposables as selected vertices. Equivalence with proj A forces all
vertices to be selected. Ordinary Morita invariance reduces arbitrary B to
the basic case.

For the global-dimension assertion, a reflexive module M is a second syzygy:
dualizing a finite projective presentation of M* gives 0 → M → Q₀ → Q₁
with Q_i projective. If gl.dim H ≤ 2, dimension shifting shows
Ext¹_H(M,X)=0 for all X. Hence ref H = proj H. This sufficiency argument
does not require the unrestricted enlargement lemma.

### Quasi-tilted algebras

Every finite-dimensional quasi-tilted algebra is rigid, including all tilted,
hereditary, and canonical algebras. Quasi-tilted algebras have global dimension
at most two, and every corner of a quasi-tilted algebra is quasi-tilted.
Applying the proposition proves the assertion. This uses neither finite
representation type nor a restriction to Dynkin quivers.

The corner-closure input is Happel–Reiten–Smalø, *Tilting in abelian categories
and quasitilted algebras*, Chapter II, Proposition 1.15, printed pp. 40–41.
It is stated there for artin algebras as closure of almost hereditary
algebras under End(P)^op, with left modules. Chapter II, Section 2 identifies
almost hereditary and quasi-tilted algebras. Opposite rings and changing
module sides preserve these classes, so the assertion applies to eAe in
our right-module convention, over arbitrary k. The existing derivative is
`references/derived/text/happel-reiten-smalo-tilting-in-abelian-categories.txt`,
lines 2841–2885 (PDF pages 47–48). The statement and scope are also confirmed
by the independent primary-source checks below.

Assem–Redondo–Schiffler, *A note on sequential walks*, arXiv:1910.06267v1,
`references/items/arxiv/1910.06267v1/source/arxiv-source.tex`, lines 249–280,
states the global-dimension bound and corner closure, citing HRS II.1.15.
That paper works over an algebraically closed field. For the general artin
scope, Assem–Coelho, *Endomorphism rings of projectives over laura algebras*,
J. Algebra Appl. 3 (2004), 49–60, introduction and Theorem (e), states and
reproves quasi-tilted corner closure for connected artin algebras and
connected corners. Apply it componentwise for disconnected corners.
Public sources:
https://arxiv.org/abs/1910.06267v1 and
https://repositorio.usp.br/directbitstream/0dd88dd7-d1a4-412a-bb87-984d1980e166/1256496.pdf.

## Local and commutative algebras

**Proposition.** If A is local, or more generally a finite product of local
algebras, then A is rigid if and only if ref A = proj A. In particular this
equivalence holds for every finite-dimensional commutative k-algebra A,
even though comparison algebras B need not be commutative.

Necessity is the general obstruction. For a local A satisfying ref A = proj A,
the inverse image of any regular B is A^m, so B ≅ End_A(A^m) is Morita
equivalent to A. For a product of local algebras, passing to basic
representatives makes every corner a product of some factors. Reflexivity
and projectivity are componentwise, so all corners have ref = proj and the
previous proposition applies.

### An infinite-global-dimension family

For every integer r ≥ 2, the algebra

A_r = k[x₁,...,x_r]/(x_i x_j : 1 ≤ i,j ≤ r)

is rigid. Here A_r = k ⊕ J, J²=0, and dim_k J = r.

To prove ref A_r = proj A_r, start with a submodule N of A_r^m. If N is not
contained in J A_r^m, it contains a vector with a unit coordinate. An
automorphism of the ambient free module sends that vector to a standard
basis vector. This splits a free summand off N and off its ambient module.
Repeating leaves a submodule of a radical, which is semisimple. Thus every
torsionless module has the form A_r^a ⊕ k^b.

For the simple module k, one has k* = J ≅ k^r and k** ≅ k^{r²}. Since r≥2,
k is not reflexive, and direct-sum compatibility forces b=0 for a reflexive
module. This proves the assertion. The minimal syzygies of k are k^{r^t}
in degree t, so its projective dimension is infinite.

This includes k[x,y]/(x,y)², of dimension three. For r=1 the algebra is the
dual numbers and is not rigid, as already classified. For r=0 it is k and
is rigid.

For context, Ringel–Zhang, *Gorenstein-projective modules over short local
algebras*, arXiv:1912.02081v6, Theorem 1.1, gives stronger obstructions to
nonprojective reflexives over short split local algebras. The source's
conventions are at lines 120–128 and its theorem at lines 207–212 of
`references/items/arxiv/1912.02081v6/source/arxiv-source.tex`. The local family
above has the elementary proof just given and does not depend on that theorem.

## An exact answer in the Morita–Tachikawa setting

**Theorem.** Let dom.dim A ≥ 2, and write A ≅ End_R(M) for its
Morita–Tachikawa pair, with M a generator-cogenerator in mod R. Then

A is rigid if and only if mod R = add(R ⊕ DR).

Equivalently every indecomposable R-module must be projective or injective.
In this case R is representation-finite, M is an additive generator of
mod R, and A is Morita equivalent to the classical Auslander algebra of R.

### Exhausting the algebras whose reflexives are mod R

The needed literature inputs are Hanihara's characterization

ref B is abelian if and only if dom.dim B ≥ 2,

and the Morita–Tachikawa interpretation

ref End_R(N) ≃ₖ mod R for every generator-cogenerator N.

Suppose ref B ≃ₖ mod R. Abelianity is invariant under equivalence, so B has
dominant dimension at least two. Write B = End_{R'}(N') by Morita–Tachikawa.
Then mod R' ≃ₖ ref B ≃ₖ mod R. Transport N' through this Morita equivalence
to a generator-cogenerator N over R. Endomorphism rings are preserved, so
B ≅ End_R(N). Conversely every such N gives the desired equivalence.
Thus the generator-cogenerators over R give an exhaustive description.

### Proof of the rigidity criterion

If M omits some indecomposable X of mod R, both M and M ⊕ X are
generator-cogenerators, and their endomorphism algebras have the same
reflexive category but different numbers of simple modules. Hence rigidity
forces add M = mod R and in particular finite representation type.

If there is an indecomposable neither projective nor injective, the basic
generator-cogenerator formed from R ⊕ DR omits it. Its endomorphism algebra
still has reflexive category mod R, but has fewer simple modules than
End_R(M), so rigidity fails. Conversely, if every indecomposable is
projective or injective, every generator-cogenerator N contains all of
mod R in add N. All their endomorphism algebras are then Morita equivalent.

This proof uses the cited Morita–Tachikawa results, not our unrestricted
enlargement lemma.

In fact the condition on R forces R to be hereditary: an indecomposable
summand of a submodule of a projective is either projective or injective.
If injective, its embedding into the ambient projective splits, so it is
projective too. Thus every submodule of a projective is projective.

### Examples and a global-dimension obstruction to naive converses

- R=k(1→2): every indecomposable is projective or injective; its Auslander
  algebra is the rigid k(1→2→3)/J² from the preceding note.
- R=k(1→2←3): the six indecomposables are the three simples, the two edge
  representations, and the representation with k at all vertices and
  identity arrows. The projectives are the sink simple and the two edge
  modules; the injectives are the two source simples and the full-support
  module. These exhaust the indecomposables by splitting the two images and
  their intersection. Its Auslander algebra is therefore rigid. The opposite
  fork gives another example by duality.
- R=k(1→2→3): the middle simple is neither projective nor injective. Its
  Auslander algebra has six simple modules and is not rigid:
  End_R(R ⊕ DR) has five simple isomorphism classes and the same reflexive
  category. Repeated summands in R ⊕ DR do not affect this count.
- R=k[ε]/(ε²): the simple is neither projective nor injective; its Auslander
  algebra is not rigid, as our complete two-class calculation already shows.

In particular global dimension at most two is not sufficient for rigidity,
even for classical Auslander algebras.

Literature locators: Norihiro Hanihara, *Reflexive modules and Auslander-type
conditions*, arXiv:2412.19625v1,
`references/items/arxiv/2412.19625v1/source/reflexive.tex`, lines 633–675
(abelianity characterization and proof), 702–712 (Morita–Tachikawa), and
714–728 (the reflexive-category interpretation and proof).
Public source: https://arxiv.org/abs/2412.19625v1.

## Consequence for Auslander–Gorenstein algebras

If A satisfies the two-sided (2,2)-condition and is rigid, then gl.dim A ≤ 2.
Indeed the condition implies ref A = Ω²(mod A), while rigidity implies
ref A = proj A. Therefore every module has projective dimension at most two.

For precision, the (2,2)-condition says that the first two injectives in the
minimal injective resolution of the regular module have projective dimension
at most one, on both sides. Hanihara's source, lines 149–160, identifies it
with strong-grade bounds on Ext²; lines 357–364 state the grade criterion
for Ω² = ref, citing Auslander–Reiten. The former bounds imply the latter
on both sides, so the right-module convention causes no ambiguity.

Every Auslander–Gorenstein algebra satisfies the two-sided (2,2)-condition
(definitions and symmetry in the same source, lines 161–170). Thus a rigid
Auslander–Gorenstein algebra must actually be Auslander–regular of global
dimension at most two. The converse fails for the Auslander algebra of the
dual numbers. The bound also rules out every nonsemisimple self-injective
algebra; more directly these have nonprojective reflexive simple modules.

## Canonical implications

The rigidity question separates into absence of nonprojective reflexives
and absence of proper passing corners. Quasi-tilted algebras satisfy a
uniform sufficient condition. Local algebras reduce the problem exactly to
absence of nonprojective reflexives and include infinite-global-dimension
examples. For dominant dimension at least two, Morita–Tachikawa gives the
exact projective-or-injective criterion over the underlying algebra R.
The earlier path-algebra and three-vertex examples are retained in their
proof notes and absorbed into these broader present-facing claims.
