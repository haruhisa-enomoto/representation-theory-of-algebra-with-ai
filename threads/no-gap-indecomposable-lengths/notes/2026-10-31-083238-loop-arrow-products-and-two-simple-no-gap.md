# Loop-arrow products and two-simple no-gap

Date: 2026-10-31T08:32:38+09:00
Agent: Codex (GPT-6), constructing agent
Status: proved/agent for the theorems below; not independently audited or owner-checked. No novelty claim.

## Outcome and scope

Let A be finite-dimensional over a perfect field, with at most two simple
module isomorphism classes. The following additional cases satisfy numerical
no-gap, with every positive indecomposable composition length in infinite
representation type:

1. At most one vertex has an ordinary-quiver loop, and all nonloop arrows
   go in one direction. There is no Loewy-length bound in this assertion.
2. (rad A)³=0 and at most one vertex has a loop; both nonloop directions
   are allowed.
3. (rad A)³=0 and every nonzero nonloop arrow block is invertible as a
   bimodule over its endpoint division rings. Both vertices may have loops.

Here vertices refer to a basic Morita representative. Invertible means rank
one on both endpoint sides. A looped vertex means one with nonzero
e_i(rad A/rad² A)e_i; the assertions do not presuppose a split quiver.
The existing loopless two-simple theorem remains valid without a
Loewy-length bound.

The main new step is a four-object hereditary affine quotient in the actual
integer cover of A/(rad A)³. It detects a nonzero product of a loop and a
double-valued arrow. The complementary zero-product case has a full
comparison, with nilpotent kernel, to a subcategory of a Dynkin flag species.
For invertible arrows the remaining cubic relations have torsion-free
presentation groups, so the earlier center-cover theorem applies.

There is also an immediate Artin-scope consequence of the preceding run:
every local Artin algebra satisfies no-gap, with the chain-ring dichotomy
specified in Section 1.

These results shrink the two-simple part of the perfect-field campaign.
They do not resolve the general campaign or all two-simple algebras.

Owner direction (2026-10-31, following the Artin square-zero and replacement
checkpoint): "Attack further".

Interpretation (agent): continue the existing no-gap attack into actual
higher radical products and the remaining minimal-infinite configurations.

Modules are finite left modules; length is composition length. In diagrams,
an arrow u→v denotes a bimodule with left action of the division ring at v
and right action of the division ring at u. Passing to the opposite algebra
and taking k-duals preserves the statements about lengths and representation
type, so the one-way arguments may orient arrows away from a looped vertex.

## 1. Local Artin algebras

Let A be local Artin, J=rad A, D=A/J and r=dim_D(J/J²). The left and
right D-dimensions are equal, since D and J/J² are finite-dimensional over
the residue field of a local Artinian coefficient ring.

If r≥2, the separated species of A/J² has two copies of D joined by a
bimodule of valuation (r,r). It is representation-infinite, since r²≥4.
The all-Artin first-radical-quotient criterion from the
[preceding note](2026-10-31-075623-artin-no-gap-and-nilpotent-quotient-replacement.md),
Section 4, gives every positive composition length.

If r≤1, the existing chain-ring argument applies over an Artinian
coefficient ring: a lift t of a nonzero element of J/J² generates J on
both sides, and J^a=At^a=t^aA. Thus A is a local Nakayama ring. Its
indecomposables are A/J^s for 1≤s≤L, where L is its Loewy length.
For r=0 this reads A=D and L=1. This strengthens Claim 13 from its
previous perfect-field scope to all local Artin algebras.

## 2. Reductions on the two-vertex arrow species

For the remainder k is perfect. Use a basic connected representative;
disconnected algebras are handled componentwise and one-simple algebras by
Section 1. Put S=D_1×D_2 and choose a semisimple coefficient subalgebra.
The existing socle-gluing and first-radical-quotient results allow us to
assume that every corner is uniserial as an endpoint bimodule and that
A/J² is representation-finite. If either assumption fails, every positive
length is already available.

In particular each loop block has rank at most one over its division
ring, and each nonloop block has valuation product at most three. A block
with product one is invertible; a block with product two or three has
one rank equal to one and is a simple coefficient bimodule.

A loop of rank one beside a triple-valued arrow gives a separated
three-vertex path with edge products 1,3. Its Cartan determinant is
8−2(1+3)=0, so it is not Dynkin. Thus a remaining arrow next to a loop
has product one or two.

If a double-valued arrow and an opposite arrow are both present, the
endpoint division-ring dimensions have ratio two. The opposite arrow
therefore also has valuation product at least two. With a loop, the
separated species contains the four-vertex path with products 2,1,2
(or a larger-valued path). The path 2,1,2 is affine: the leading Cartan
determinants are 2,2,2,0. This again contradicts finite type of A/J².
Consequently a remaining double-valued arrow goes in only one direction.

Finally, loops at both vertices together with arrows in both directions
give a cycle in the separated graph, already non-Dynkin. Thus two looped
vertices force a one-way nonloop arrow in the remaining cases.

These conclusions use the Dynkin criterion and arbitrary-field species
theorem already recorded in Claims 12 and 25. The displayed determinant
calculations are symbolic, not finite computational evidence.

## 3. A nonzero loop-arrow product gives an affine quotient

Suppose there is just one looped vertex u, with coefficient ring D, and
a one-way arrow u→v of valuation product two, with coefficient ring E
at v. Write L for the invertible D–D loop bimodule and M for the
E–D arrow bimodule. Assume that the product map

    M⊗_D L → e_v(J²/J³)e_u                            (1)

is nonzero. The source is simple, since M is simple and L invertible.
As these are the only paths of length two from u to v, (1) identifies
the source with that entire degree-two block.

Use the actual grading of B=A/J³ in degrees zero, one and two from
Claim 31, and its integer covering category C. Retain exactly the objects

    (u,0), (u,1), (v,1), (v,2).

The finite-support quotient has arrow diagram

    (v,1) ← (u,0) → (u,1) → (v,2).

The two end arrows have valuation product two and the middle arrow is
invertible. Its only length-two path is (u,0)→(u,1)→(v,2), whose
product is nonzero and has no kernel by (1). There is no alternate
factorization through a deleted object: v has no loop and there are no
arrows v→u. All longer paths in the diagram are absent. Hence this is
exactly a hereditary species of affine type, with edge products 2,1,2.

This point about deleted objects is essential. The construction uses a
finite-support quotient, and not extension by zero from an arbitrary full
subcategory. Here the degree-two block survives that quotient for the
explicit reason just given.

The hereditary-species theorem supplies every positive composition length
in this four-object algebra. Inflate to C, push down along its Z-cover to
B, and inflate along A→B. Each operation preserves indecomposability and
composition length on these modules, by Claim 15 and quotient inflation.
Therefore A has every positive indecomposable length.

The case of an arrow directed toward the looped vertex follows by duality.
No bound on the original J is required; only the indicated product in the
actual cubic quotient is used.

## 4. The zero-product case is a Dynkin flag problem

First consider the following general coefficient configuration. Let Λ be
a local Artin Nakayama algebra of Loewy length h and residue division ring
D, let E be a division ring, and let M be an E–D-bimodule of valuation
product one or two. Form the triangular algebra whose left modules are
triples

    (V,W,α),  V∈mod Λ, W∈mod E,
    α:M⊗_D top_Λ V→W.

Equivalently, the only off-diagonal ideal is M, and the radical of Λ
annihilates its action. Assume these are Artin algebras and finite modules
over a common coefficient ring, so the categories are Krull--Schmidt.

This triangular algebra is representation-finite. To prove it, write

    V=⊕_{p=1}^h U_p^{n_p},   U_p=Λ/(rad Λ)^p.

On T=top V put the flag T_1⊆⋯⊆T_h=T, where T_q is the sum of the
top spaces belonging to summands U_p with p≤q. One may work on the
additive skeleton of these fixed direct sums, avoiding any claim of a
canonical chosen decomposition for arbitrary V.

A homomorphism U_p→U_q can induce an arbitrary D-linear map on top
when p≥q, and induces zero on top when p<q. Therefore the image of
Hom_Λ(V,V') on tops is exactly the space of flag-preserving maps.
Its kernel consists of maps with image in (rad Λ)V'; this ideal has
nilpotence index at most h.

It follows that the category of triples above has a full, essentially
surjective additive functor, with nilpotent kernel, onto the category of
representations of the species

    T_1 → T_2 → ⋯ → T_h → W,

in which the first h−1 arrows are injective. The first h vertices have
division ring D and identity arrow bimodules; the last vertex has E,
and the last arrow has bimodule M. Fullness follows from the top-map
calculation, since the equation involving α depends only on those maps.
Essential surjectivity follows by splitting a flag and setting n_p to its
successive dimensions. Maps invisible on top are invisible to α as well.

The subcategory with injective internal arrows is closed under direct
summands. Indecomposability is unchanged by its inclusion into the full
species category, and by the full functor with nilpotent kernel. The
underlying valued graph is Dynkin A_{h+1} for product one, or B_{h+1}/C_{h+1}
for product two, since its only multiple edge is terminal. It has finitely
many indecomposables, proving the assertion.

This comparison is used for representation-finiteness only. It does not
preserve total length: the flag dimensions have different weights from the
lengths p of U_p. We do not infer numerical no-gap by treating that functor
as a length-preserving equivalence.

Now return to A with one-way arrows and exactly one looped vertex u.
After duality orient the arrow u→v. The corner Λ=e_uAe_u is local
Nakayama: its radical is generated by the rank-one loop, since no path
leaves and returns to u. Over perfect k it has a presentation
D[x;σ]/(x^h), obtained by a coefficient-bimodule lift of the loop.
The other corner is E. Write N=e_vAe_u for the off-diagonal corner.
All its nonconstant paths are the arrow followed, in algebra-product
notation, by successive powers of the loop. Thus

    e_vJ²e_u=N rad Λ,    e_vJ³e_u=N(rad Λ)².

If the degree-two product is zero, these two submodules coincide.
Nakayama applied to the right Λ-module N rad Λ makes both zero.
Then N is exactly its arrow bimodule M and the preceding flag argument
proves finite representation type when its valuation product is two.

If the arrow is invertible, no separate finite-type assertion is needed.
Choose its coefficient-bimodule lift. N is cyclic as a right Λ-module,
with kernel a power of rad Λ, so the bound species has only the relations
x^h=0 and a x^t=0 (using algebra-product notation). These are monomial
relations in invertible arrows. Claim 19 therefore gives no-gap, regardless
of h and t. If there is no loop, the algebra is already radical-square-zero.

Together with Section 3 and the valuation reductions, this proves outcome 1
without a Loewy-length bound.

## 5. Cubic relations with invertible arrows have free walk groups

Suppose J³=0 and all nonloop arrow blocks are invertible, after the
reductions in Section 2. Choose the actual cubic grading. Every loop block
has rank one. All degree-two path bimodules are invertible and simple.
Uniseriality of the endpoint corner bimodules makes the relevant
semisimple socle block either zero or a single invertible coefficient
bimodule. Relations in each such block are therefore zero-path relations
or a two-path relation with invertible coefficients.

There are two configurations needing attention.

**One loop and opposite arrows.** Write x for the loop at u and a,b for
the arrows between u and v. The only parallel degree-two paths are x²
and the return path through v. The other degree-two path spaces have
single paths. Thus there is at most one nonmonomial relation, identifying
the return path with x². With a as spanning-tree edge, the walk group
before that relation is free on x and the return cycle z. If the relation
occurs, it says z=x² and the resulting group is infinite cyclic;
otherwise it remains free on x,z. All cubic zero relations are monomial
and add no walk-group identifications.

**Two loops and a one-way arrow.** Write x,y for the loops and a for the
arrow. The only parallel degree-two paths are the two ways to compose a
with a loop at one endpoint. If both survive, their images span the same
simple socle bimodule, yielding one two-path relation. The walk group
is free on x,y before that relation; after spanning-tree transport along
a, the relation identifies x and y. Hence it is again free or infinite
cyclic. One loop and a one-way arrow is the monomial subcase.

These relations are center-homogeneous. Indeed a nonzero identification
between two invertible coefficient path bimodules forces their induced
endpoint-center maps to agree; conjugation by the nonzero coefficient does
not change the action on the center. Thus these presentations meet the
hypotheses of Claim 19. Their free walk groups are torsion-free, so that
claim proves no-gap with arbitrary division-ring and center twists.

There are no additional relations of higher degree to check: J³=0,
the presentation is homogeneous in degrees zero, one and two, and all
length-three path bimodules belong to the ideal. If either corner or
off-diagonal socle had multiple independent constituents instead, the
socle-gluing reduction would already have supplied all lengths.

This proves outcome 3. For outcome 2, Section 2 reduces a noninvertible
arrow to the one-way double-valued case, already covered by outcome 1.
The remaining arrows are invertible, so the present argument applies.

## 6. The obstruction that remains in the two-simple cubic case

The only configuration not covered by the preceding arguments, after the
existing reductions, has loops at both vertices and one double-valued
arrow between them. If the two mixed products survive and are identified,
the four-object support from Section 3 instead contains a diamond:

    (u,0) → (u,1)
      ↓        ↓
    (v,1) → (v,2).

Its length-two paths can satisfy a relation of the form x·a=a·y, with
the appropriate coefficient-bimodule identification. Deleting either
intermediate object then kills the product through the retained object
as well. Consequently the proposed hereditary affine path is not a
quotient in this situation. Simply ignoring the extra loop would give
an invalid transfer argument.

The zero-action alternative with both vertices looped is also outside
Section 4: it produces flags at both ends of the valued arrow. The double
edge is then internal, and that flag graph need not be Dynkin. Moreover
the flag comparison is not length-preserving. These facts prevent the
one-sided flag proof from being applied unchanged.

A useful next problem is therefore the two-sided loop-action matrix
problem over one index-two pair of division rings. For nonzero coupled
actions, one can try to unwind the compatible loop automorphisms and
retain the commuting-square relations. A proof still has to transport
indecomposability and the actual composition-length weights; neither a
scalar-extension classification nor a weighted flag reformulation alone
does that.

For general Loewy length, the other remaining two-simple configuration has
exactly one looped vertex, invertible arrows in both directions, and J³≠0.
The cubic argument does not normalize its higher relations or prove that
its walk group is torsion-free. Cases with three or more simples remain
outside the present two-vertex analysis.

## Dependencies and evidence

This proof uses existing constructing-agent results at their recorded
status: Claim 8 (socle gluing and the uniserial-corner reduction), Claim 15
(torsion-free pushdown), Claims 17 and 19 (coefficient structure and center
holonomy), Claim 25 (hereditary species and the first-radical-quotient
criterion), Claim 30's previous loopless case, and the actual cubic grading
in Claim 31. Finite representation type uses the existing all-Artin
finite-type no-gap theorem, primary multiplicative-basis-conceptual-proof:48.
None of these inherited proofs was independently audited in this run.

The flag comparison, affine four-object quotient and presentation-group
calculations are constructing-agent proofs above, not computational
inferences. A separate scratch QPA probe of a coupled split fork over F₂
used qpa-rust 0.2.1 after the required preflight and the repository's AR
knitting routine with a 100-module cap. It reached its 50-second wall-time
limit without returning a classification. It supplies no theorem or
finite-type claim. The disposable script is
`.research-scratch/no-gap-indecomposable-lengths/2026-10-31-loop-arrow/coupled_probe.py`;
no durable computation or data file was produced.

A targeted literature check also located Qi Wang,
*Representation-finite tensor product algebras*,
[arXiv:2407.11363v1](https://arxiv.org/abs/2407.11363v1).
Its local `source/arxiv-source.tex`, lines 540–548 and 566–579, states
finite type for the tensor product of the dual numbers with a split A₃
path algebra over an algebraically closed field. This is a possible input
for the coupled square-zero-loop subcase. It is not used in the theorems
above: the requisite reduction of the general two-sided loop problem,
including longer local corners and its length weights, is not supplied by
that tensor-product assertion. No source originals were modified or fetched.

## Canonical implications

- Extend Claim 13's local-algebra dichotomy to every local Artin algebra.
- Strengthen Claim 30 with the three additional two-simple cases above,
  retaining its existing loopless case rather than adding a duplicate entry.
- Sharpen Claim 9's two-simple necessary form: a one-loop counterexample
  must have both nonloop directions, invertible arrows and nonzero radical
  cube; a cubic counterexample must have loops at both vertices and a
  one-way double-valued arrow.
- Keep the full perfect-field campaign open. No manuscript, new thread,
  owner-checked status, or publication-novelty assertion is authorized.
