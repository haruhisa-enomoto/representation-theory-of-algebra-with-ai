# One connected Jacobian algebra with inequivalent potentials

Date: 2026-09-13T18:44:05+09:00
Agent: /root

## Result and scope

Over C there is a connected 99-dimensional Jacobian algebra A with
Z(A)=C, not self-injective, and potentials W_λ, λ∈C*, all having
Jacobian algebra A, such that W_λ and W_μ cannot be weakly right
equivalent when λ/μ is not a root of unity. Here weak right equivalence
allows both a continuous change of arrow coordinates and multiplication
of the entire potential by a nonzero scalar. In particular W_1 and W_2
are inequivalent in this sense.

The construction and inequivalence argument below are proved/agent.
They use a checked nine-dimensional example of Hua–Zhou. This is a
candidate construction for FDA23-013, not its refutation: equivalence
of the unstructured triangulated cluster categories is still undecided.
No publication-novelty claim is made.

## The local algebra

Let

    Φ = a²b − Σ_{r≥4} (−1)^r b^r/r

in the cyclic quotient of C⟨⟨a,b⟩⟩. Its cyclic derivatives are

    ∂_a Φ = ab+ba,
    ∂_b Φ = (a²+a²b−b³)(1+b)^(−1).

Its completed Jacobian algebra is

    B = C⟨a,b⟩/(ab+ba, a²+a²b−b³).

The ordinary polynomial presentation here agrees with the completed
one. Hua–Zhou verify a basis

    1, a, b, a², ab, b², a²b, ab², a²b²,

with a³=ab³=b⁶=0. They also compute

    [B,B] = span_C{ab, a²b, ab²},
    ω := [Φ] = −(1/20)[a²b²] ≠ 0 in HH_0(B)=B/[B,B].

Checked source: Zheng Hua and Gui-Song Zhou, *Noncommutative
Mather-Yau theorem and its applications to Calabi-Yau algebras*,
[arXiv:1803.06128v5](https://arxiv.org/abs/1803.06128v5), local
`references/items/arxiv/1803.06128v5/source/arxiv-source.tex`,
lines 799–829, example labelled `non-quasi-homo`. The argument below
uses the displayed basis and nonzero cyclic class, not just the
description “non-quasihomogeneous.”

## A finite orbit of the potential class

For this B, the orbit of ω under Aut_C(B) is finite. More generally the
same conclusion holds for the canonical potential class of any
finite-dimensional local completed Jacobian algebra over C.

Indeed, every derivation δ of B annihilates ω in HH_0(B). Choose lifts
of δ(a) and δ(b) to the complete free algebra. Differentiating a cyclic
word, and rotating each differentiated factor to the front, gives

    δ([Φ]) = [δ(a) ∂_aΦ + δ(b) ∂_bΦ] = 0.

This computation with a formal series is legitimate after evaluation
in B: the arrow ideal is nilpotent, and after differentiation all
sufficiently long words still vanish. The last equality follows from
the defining Jacobian relations. The same calculation applies to
any finite number of loop generators.

The group G=Aut_C(B) is a finite-type linear algebraic group, its Lie
algebra is Der_C(B), and it acts algebraically on HH_0(B). The orbit
map g↦gω therefore has zero tangent map at the identity. In
characteristic zero, algebraic groups and their closed subgroups are
smooth, so the stabilizer of ω has the same dimension as G. It
contains G⁰. Since G has finitely many connected components, Gω is
finite.

Consequently, if an automorphism α satisfies α(ω)=cω for c∈C*,
then c is a root of unity: all c^nω belong to the finite orbit, and
ω≠0. This conclusion does not require the whole orbit to lie on
the line Cω.

## Joining two copies

Take two vertices with loops a_i,b_i at vertex i, for i=1,2, and
one additional arrow h:1→2. Use path multiplication in traversal
order. Set

    W_λ = Φ(a_1,b_1) + λ Φ(a_2,b_2),     λ∈C*.

There is no cycle containing h, so ∂_h W_λ=0. The other cyclic
derivatives generate the relations of B at the two vertices;
the nonzero factor λ does not change their ideal. Thus every
Jacobian algebra is canonically

    A = [ B   B⊗_C B ]
        [ 0      B   ],

where the off-diagonal bimodule is free on h. More explicitly, its
basis consists of u h v as u and v independently range over the
displayed basis of B. Hence dim_C A=9+81+9=99. The completion adds
no vectors: a path crosses h at most once and its two local portions
are subject to the nilpotent local relations.

A central element is diagonal, say (z_1,z_2), because it commutes
with the two vertex idempotents. Commuting with h requires

    z_1⊗1 = 1⊗z_2.

In B⊗_C B this implies z_1=z_2=c·1. For example, apply a linear
functional B→C sending 1 to 1 to each tensor factor in turn.
Therefore Z(A)=C, and in particular A is connected.

It is not self-injective. The right projective e_2A has dimension
9 and support only at vertex 2. The indecomposable right injectives
D(Ae_1) and D(Ae_2) have dimensions 9 and 90 respectively; the
first is supported only at vertex 1. Thus e_2A is neither of these
injectives.

## Inequivalence even after scalar rescaling

The commutator quotient of A splits as

    HH_0(A) = HH_0(B) ⊕ HH_0(B).

Indeed, every off-diagonal element m is [e_1,m], and products of
two off-diagonal elements vanish. Diagonal components of
commutators give exactly the two local commutator spaces.
Under this identification [W_λ]=(ω,λω).

An automorphism of A cannot exchange its two simple modules:
its Gabriel quiver has an arrow in just one direction between
the vertices. After an inner conjugation it fixes e_1,e_2 and
restricts to automorphisms α_1,α_2 of B. Inner automorphisms act
trivially on HH_0. Its action on the two displayed summands is
therefore induced by α_1 and α_2.

Suppose that for some α∈Aut_C(A) and c∈C* one has

    α_*[W_λ] = c[W_μ].

Comparing the two components gives

    α_1(ω)=cω,       α_2(ω)=(cμ/λ)ω.

The finite-orbit result makes both c and cμ/λ roots of unity.
Hence μ/λ is a root of unity. Taking λ=1 and μ=2 is impossible.

A weak right equivalence of the potentials would induce just such
an isomorphism of Jacobian algebras and cyclic classes. This proves
the asserted inequivalence. Allowing a quiver isomorphism does not
introduce an additional vertex permutation, because the sole bridge
has only one direction.

## The categorical gap

The Jacobi-finite Ginzburg construction supplies Hom-finite
2-Calabi–Yau cluster categories with canonical cluster-tilting
objects whose endomorphism algebra is A. See Hua–Keller,
*Cluster categories and rational curves*,
[arXiv:1810.00749v6](https://arxiv.org/abs/1810.00749v6),
`source/arxiv-source.tex`, lines 1390–1411, and the definitions at
lines 1440–1480. Taking opposites gives the common algebra in the
Atlas convention.

The preceding inequivalence of potentials does not prove that
these categories are triangle inequivalent. Three distinctions
remain essential:

- The Atlas category carries no chosen Calabi–Yau structure.
- An arbitrary triangle equivalence has not been shown to lift
  to the canonical dg enhancements.
- Such an equivalence need not take the chosen cluster-tilting
  object to the chosen cluster-tilting object.

In particular, Z(A)=C is an ordinary-algebra calculation. It does
not prove that all Calabi–Yau structures on a dg enhancement differ
by a scalar: that assertion involves Hochschild cohomology of
the dg category. No such identification is used here.

Hua–Keller's proposition at lines 1533–1552 retains a fixed exact
3CY structure when recovering a potential class. Their theorem
at lines 1620–1686 recovers the Ginzburg algebra from the
nonpositive truncation of the dg endomorphism algebra of the
canonical cluster-tilting object. Neither statement removes the
three issues above.

Ryu Tomonaga, *Auslander correspondence for higher stable dg
categories and cluster Morita theory*,
[arXiv:2608.30740v1](https://arxiv.org/abs/2608.30740v1), local source
`Auslander_correspondence_for_higher_stable_dg_categories_and_cluster_Morita_theory.tex`,
lines 313–344 and 1316–1321, likewise reconstructs from the
connective dg cluster-tilting subcategory, not merely its H^0.

Keller–Liu, *On Amiot's conjecture*,
[arXiv:2311.06538v3](https://arxiv.org/abs/2311.06538v3),
`source/On_Amiot_s_conjecture.tex`, lines 1588–1601, gives existence
of a deformed dg preprojective model under an enhanced right CY
structure and a Frobenius pseudo-compact realization. It does not
assert uniqueness from the ordinary endomorphism algebra. Their
line 1156 also records idempotent completeness of Jacobi-finite
cluster categories, as required by the Atlas.

A concrete next discriminator is the graded algebra
⊕_{p≤0} Hom(T,T[p]), which the Hua–Keller truncation theorem
identifies with negative cohomology of the Ginzburg algebra.
It has not been computed for this family. Even a distinction for
the chosen T would still require control of other cluster-tilting
objects before settling the unpointed Atlas statement.

## Literature discovery boundary

On September 13, the forward-citation query for Keller–Reiten's
*Acyclic Calabi-Yau categories* completed at both providers:
140 Semantic Scholar and 118 OpenAlex records, 149 after
deduplication. It identified the Tomonaga paper above and
Keller–Liu's *On Amiot's conjecture* as reconstruction leads.
The September 9 Fushimi paper *Cluster Morita theorem for
negative cluster categories* has d≤−2 in its abstract and
does not state the positive 2CY Atlas assertion.

The separate Hua–Zhou forward query was incomplete: Semantic
Scholar returned HTTP 429; OpenAlex returned two records,
including Hua–Keller. These are discovery checks, not a proof of
novelty or of absence of a full reconstruction theorem.

## Canonical implications

The algebra-alone route through uniqueness of a potential up to
scalar is false even for a connected, non-self-injective Jacobian
algebra with scalar center. The explicit family supplies an
unresolved categorical candidate for FDA23-013 outside Claim 12's
self-injective case. FDA23-013 remains partial, FDA23-043 remains
open, and the Atlas total stays 12 resolved out of 70.
