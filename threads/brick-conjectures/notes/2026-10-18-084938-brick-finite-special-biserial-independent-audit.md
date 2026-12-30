# Independent audit of the brick-finite special-biserial extension

Date: 2026-10-18T08:49:38+09:00
Agent: OpenAI Codex /root (auditing agent)
Status: audit accepted; the results remain proved/agent, not owner-checked

## Scope and verdict

The owner requested an independent mathematical audit of the recorded
brick-finite special-biserial extension, an explanation of whether its scope
strictly exceeds finite representation type, and advice about incorporating
it into the manuscript. This expressly authorizes the present audit.

The object audited is §§1–3 of the constructing agent's
[continuation note](2026-10-18-084202-brick-finite-special-biserial-accessibility-and-general-descent.md).
Its general descent investigation and eleven-algebra computation in §§4–5
are outside this audit. The earlier finite-type accessibility theorem and
arbitrary-field faithful-quotient lemma have the separate
[independent audit](2026-10-18-070943-biserial-brick-accessibility-independent-audit.md).
The constructing agents retain proof provenance; this note records an
independent check of the extension and its examples.

**Verdict: accepted.** Over an algebraically closed field, every nonsimple
brick over a basic finite-dimensional brick-finite special-biserial algebra
has a brick submodule or quotient of dimension one less. The central-radical
quotient extension is also valid. No substantive mathematical gap was found.
The connected nine-dimensional example below proves that the new theorem is
strictly stronger than the representation-finite biserial theorem, and its
brick spectrum is not confined to dimension one.

## Why brick-finiteness suffices

First let A be a string algebra and M a brick. The string/band classification
applies over the algebraically closed base field. If a band family contains
a brick, it contains infinitely many pairwise nonisomorphic bricks. One can
see this from upper semicontinuity of endomorphism dimension: in a fixed
one-parameter band family the locus where End has dimension one is open;
if nonempty, it contains infinitely many parameters. The band classification
has only finite parameter ambiguity for a fixed band. Equivalently, use
Schroll–Treffinger–Valdivieso's Proposition 3.1 in the published version.
Thus brick-finiteness excludes band bricks, so M is a string module.

Put B=A/ann_A(M). The previously audited faithful-quotient lemma makes B
gentle without any finite-type hypothesis on A. Inflation from B to A is
fully faithful: maps commute with the B-action exactly when they commute
with the A-action. In particular, infinitely many nonisomorphic B-bricks
would give infinitely many nonisomorphic A-bricks. Hence B is brick-finite.

Demonet–Iyama–Jasso identify brick-finiteness with tau-tilting finiteness.
Plamondon's Theorem 1.1 says that a gentle algebra is tau-tilting finite
if and only if it is representation-finite. Consequently B is
representation-finite. Apply our finite-type gentle accessibility theorem
to M over B, and inflate the resulting brick submodule or quotient to A.
Its dimension, underlying submodule or quotient, and endomorphism ring
are unchanged.

This is the crucial point: the proof restores finite representation type
for the algebra acting faithfully on each individual brick. It does not
deduce finite representation type for A. The local Hom/Ext cut criterion
retains its finite-type hypothesis and is applied over B. No assertion
identifying Ext over A and B is needed or justified here.

For special-biserial A, the Wald–Waschbüsch socle-ideal reduction supplies
a string quotient C=A/S. It is valid without a representation-finiteness
hypothesis. Every nonprojective indecomposable is annihilated by S; among
projectives, only the designated nonuniserial projective-injectives can
fail to descend. For the other projective summands eA, the direct-summand
description gives eS=0, and (eA)S=eS=0 because S is an ideal. The quotient
C is brick-finite by the same inflation argument.

Apply the string case to each descending brick. For an exceptional
projective-injective brick P, its socle is simple. The nonzero quotient
N=P/soc P is a brick: given f in End(N), projectivity lifts the composite
P→N→N to an endomorphism g of P; since g is scalar, surjectivity makes f
the same scalar. This gives the required dimension-one cut. The exceptional
projectives are nonuniserial and therefore nonsimple, so N is nonzero.

Iteration produces every smaller positive dimension from each brick.
Brick-finiteness supplies a largest dimension D, giving spectrum
{1,2,…,D} for a nonzero algebra. Representation-finite biserial algebras
remain included by Skowroński–Waschbüsch's finite-type reduction to special
biserial algebras. This last reduction does not establish a theorem for
arbitrary brick-finite biserial algebras.

## A representation-infinite example with exactly nine bricks

Use right modules and traversal-order paths. Let Q have vertices v,p,q
and arrows

```text
a:v→p, c:p→v, b:v→q, d:q→v,
A=kQ/(ca,cb,da,db).
```

The surviving paths are the three vertex idempotents, the four arrows,
and ac,bd. Every path of length three vanishes, so dim A=9. There are at
most two arrows entering or leaving a vertex, and each arrow has at most
one permitted predecessor and successor. Thus A is a connected string
algebra, hence special biserial. It is not gentle: c has two forbidden
successors a,b, as does d.

To classify its bricks, let M be one and set
U=im M(c)+im M(d) in M_v. All outgoing arrows annihilate U by the relations.
If U is nonzero, S_v occurs in soc M. If M_v/U were also nonzero, S_v would
occur in top M. A surjection M→S_v followed by an injection S_v→M would
then give a nonzero endomorphism of rank one. The module cannot be simple
when U is nonzero, so this contradicts brickness. Therefore U=M_v and both
outgoing maps vanish. If U=0, both incoming maps vanish instead.

Every brick consequently factors through one of the two path algebras

```text
p←v→q       or       p→v←q.
```

Both are hereditary of Dynkin type A3. Each has six indecomposables, all
bricks: three simples, two arrow modules, and the module supported on all
three vertices. A module factoring through both forks has all arrows zero;
if it is a brick, it is one of the three simples. Inflation preserves
brickness. Thus the complete brick counts are

| Dimension | Number of brick isomorphism classes |
|---|---:|
| 1 | 3 |
| 2 | 4 |
| 3 | 2 |

There are no bricks of other dimensions.

Nevertheless A has infinitely many indecomposables. For each λ∈k*, take
M_λ with dimensions (2,1,1) at (v,p,q), and row-action matrices

```text
a=b=[[1],[0]],   c=[[0,1]],   d=[[0,λ]].
```

All four defining relations hold. Write T for an endomorphism at v and
r_p,r_q for its scalar components at p,q. The equations
T a=a r_p, T b=b r_q, c T=r_p c, d T=r_q d force

```text
r_p=r_q=r,       T=[[r,s],[0,r]].
```

Conversely these matrices always define endomorphisms. Thus
End_A(M_λ)≅k[ε]/(ε²), a local algebra, and M_λ is indecomposable but not a
brick. The path ac acts nontrivially, and M_λ(bd)=λ M_λ(ac). This scalar
relation is preserved by module isomorphisms, so M_λ≅M_μ forces λ=μ.
The algebraically closed field is infinite, giving infinitely many
indecomposable isomorphism classes. This proof works in every characteristic
and uses no finite census or computational extrapolation.

## Central quotients

The transport lemma in §3 is valid over any field. If z∈Z(A)∩rad A, then
multiplication by z is an A-linear nilpotent endomorphism of any brick M.
A division ring has no nonzero nilpotents, so zM=0 (or Mz=0 for the right
module convention). Hence the ideal J generated by these elements kills
every brick. Fully faithful inflation from A/J therefore identifies all
bricks, their dimensions, and their brick submodules and quotients.

In particular, A/J brick-finite special biserial implies the claimed
accessibility and no-gap conclusions for A. The tensor-product example
R⊗B also works: the kernel of R⊗B→B, for commutative local R with residue
field k, is generated by the central nilpotents r⊗1, r∈rad R. This directly
identifies its bricks with those of B; one need not claim that this kernel
is the entire ideal generated by the central radical. For
R=k[x,y]/(x,y)² and B=k(1→2→3), the ordinary quiver has two loops and a
chain arrow leaving vertex 1, so it violates the biserial degree bound.
Its brick spectrum is {1,2,3} as asserted.

## Source checks and citation improvement

- Plamondon, *τ-tilting finite gentle algebras are representation-finite*,
  [published paper](https://msp.org/pjm/2019/302-2/pjm-v302-n2-p13-p.pdf),
  Theorem 1.1, p. 710; the Demonet–Iyama–Jasso equivalence is recalled as
  Theorem 2.1, p. 711. Local source: arXiv:1809.06313v3,
  `source/arxiv-source.tex`, labels `theo::main` and the statement of
  the brick-finiteness characterization at lines 249–254.
- Schroll–Treffinger–Valdivieso, *On band modules and τ-tilting finiteness*,
  [published version](https://link.springer.com/article/10.1007/s00209-020-02687-2),
  Proposition 3.1. The needed proposition survives in arXiv:1911.09021v4,
  fetched through the repository helper and checked at
  `source/arxiv-source.tex`, lines 394–407, label `prop:bandbrick`;
  the algebraically closed field convention is at line 297.
  The continuation cites v2. The v4 revision notice reports removal of an
  erroneous old Proposition 3.1, but that was a different combinatorial
  statement, not the brick-band result used here. Cite the published
  proposition or v4 in the manuscript to avoid version ambiguity.
- Wald–Waschbüsch, *Tame biserial algebras*, J. Algebra 95 (1985),
  480–500, §2, p. 485: checked against the original managed page image
  `references/derived/pages/wald-waschbuesch-tame-biserial/tame-biserial-algebras_p6.png`.
  The reduction is stated for general special algebras, without finite type.
- The existence of representation-infinite brick-finite special-biserial
  algebras is established territory, including Mousavand's
  [*τ-tilting finiteness of biserial algebras*](https://arxiv.org/abs/1904.11514).
  Plamondon's introduction also gives a representation-infinite local
  string algebra with only one brick and acknowledges Mousavand's families.
  The present audit establishes strict enlargement of our theorem's scope;
  it is not an exhaustive priority audit of brick accessibility or no-gap.

## Manuscript assessment and canonical implications

Recommend promoting brick-finite special-biserial accessibility to the main
theorem, retaining representation-finite biserial accessibility as an explicit
corollary, and adding the nine-dimensional example to explain the strict
strengthening. The existing finite-type gentle proof and local criterion
can remain at their present scope. Only the final reduction needs the
brick-band exclusion and Plamondon's theorem. The central-quotient result
fits as a short further corollary if desired.

This audit does not edit the manuscript. Claims 53 and 56 should cite this
audit; the extension is now independently agent-audited, while its evidence
status remains proved/agent. No general finite-type no-gap result or
brick-finite biserial result beyond special biserial is asserted.
