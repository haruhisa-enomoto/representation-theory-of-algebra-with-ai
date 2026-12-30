# Degree-one maps between lifts and quiver roots

Date: 2026-11-18T14:51:29+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be a basic finite-dimensional algebra over an algebraically closed
field. Take finitely many nonzero minimal two-term presilting complexes
T₁,…,Tₛ whose projective classes gᵢ belong to one closed sign orthant.
No projective type therefore occurs in opposite degrees anywhere on
the list. Mutual presilting compatibility is not assumed. Form the
ordinary quiver Q on the indices, with

    eᵢⱼ = dimₖ Hom_K(Tᵢ,Tⱼ[1])

arrows from i to j. It has no loops. For a real multiplicity vector x
put g(x)=Σ xᵢgᵢ and q(x)=Σ xᵢ²−Σ eᵢⱼ xᵢxⱼ.

**Theorem.** Suppose m is a nonnegative integral vector and an
indecomposable two-term presilting complex has class g(m). Then a
nonempty open set of ordinary representations of Q of dimension m
consists of indecomposables. In particular m is a positive quiver root.
If the gᵢ are independent, the numerical bound q(x)≤1 holds for every
nonnegative *rational* x for which g(x) is the class of an indecomposable
presilting complex. This includes bases that do not span a saturated
sublattice. Every accumulation direction of such classes approached
inside the cone then has q(x)≤0 in its coefficient coordinates.

## A linear family of differentials

Write Tᵢ=(Pᵢ⁻→Pᵢ⁺) with differential dᵢ. For each ordered pair choose
maps Pᵢ⁻→Pⱼ⁺ representing a basis of Hom_K(Tᵢ,Tⱼ[1]), a complement
to the images of u dᵢ−dⱼ v. At size m write d₀=⊕ dᵢ⊗1ₘᵢ. An ordinary
representation ρ of Q on the multiplicities gives a differential D(ρ)
by adding to d₀, in each block, the chosen basis maps tensored with
the corresponding arrow matrices of ρ. A direct sum of representations
gives a direct sum of these complexes. A multiplicity change of basis
acts on D(ρ) by the same change on the two projective terms. Every
nonzero summand produces a nonzero minimal complex by the common sign
condition.

Let G be the automorphism group of both projective terms together and
M the affine space of their differentials. The derivative at (1,0) of

    G × Rep(Q,m) → M,       (a,ρ) ↦ a·D(ρ),

is onto. Its group part is the tangent to the orbit of d₀, and its
arrow part gives all matrix units over the chosen complements, one
block at a time. Source and target are smooth, so the map is smooth
near (1,0) and is dominant. The group translates of D(ρ) therefore
meet any open orbit in M. Its inverse image under ρ↦D(ρ) is a nonempty
open subset of the irreducible quiver representation space. If the
open orbit represents an indecomposable complex, every representation
in this subset must be indecomposable by the direct-sum property.
Kac's positive-root theorem gives q(m)≤1. The theorem applies to
finite loopless quivers with arbitrary orientation over algebraically
closed fields. See [Kac, *Infinite root systems, representations of
graphs and invariant theory*, Theorems 1 and 2](https://doi.org/10.1007/BFb0063236).

For rational x choose an integer c>0 clearing its denominators.
If X is indecomposable presilting of class g(x), the open orbit for
g(cx) is represented by Xᶜ. Take ρ of dimension cx mapping into it.
For any indecomposable direct summand of ρ with dimension vector v,
the corresponding nonzero complex is isomorphic to Xᵗ for some
1≤t≤c by Krull–Schmidt. Hence g(v)=t g(x), and independence gives
v=t x. Kac yields t²q(x)≤1. For infinitely many distinct such X
the norms of their g-vectors tend to infinity after passage to a
subsequence, since there is at most one rigid class per integral
vector. In the independent coordinates the norms of x also tend to
infinity. Dividing the inequality by their squares proves the
assertion about limit directions.

## Dynkin and affine components irrespective of radical depth

For integral multiplicities an indecomposable lift has support on a
single connected component of Q. The same holds at rational coefficients
under independence by v=t x. On a Dynkin component the positive definite
form bounds all admissible integral classes and yields finitely many
presiltings, also in the independent rational case because the g-vectors
are integral. On an affine component the form is positive semidefinite
with kernel the line of its primitive positive null root δ. Every
unbounded sequence of indecomposable presiltings on the component
therefore has the direction of g(δ) as its limit. The vector g(δ)
is nonzero by the sign condition. A limit of distinct indecomposable
presilting rays lies outside the fan by [Asai's torsion-neighborhood
argument](2026-11-18-142833-missing-null-root-directions-and-posets-at-branching-vertices.md).
Thus g(δ) itself is missing. One obtains the same finite bound from the
positive definite form transverse to δ and the open neighborhood of a
covered g(δ) as in that note. This proof uses the surjective tangent
map at d₀. Higher radical terms may identify quiver representations,
and these identifications cause no problem for the direct-sum argument.

Here is a finite criterion. Suppose C=A/D is brick-finite, with
D⊆rad A. Take any lift of every indecomposable quotient presilting
differential. If one lift has a nonzero degree-one self-Hom, its
quotient ray gives a missing integral vector by [rigidity of all
lifts on a covered ray](2026-11-18-145023-lifts-of-indecomposable-presilting-quotient-complexes.md). Otherwise form Q for the lifts of
the summands of each basic two-term silting complex of C. If all their
components are Dynkin or affine, A is brick-finite if and only if the
finitely many vectors g(δ) from the affine components are covered.
In particular if A is brick-infinite, one of these specified tests
supplies a missing vector and hence infinitely many bricks of one
ordinary vector stable for one integral weight.

Indeed the complete finite quotient fan supplies finitely many bases
on closed sign orthants. Each integral class in a chamber has integral
coefficients in its basic silting basis. An infinite set of indecomposable
presiltings over A would give unbounded classes in one such chamber
and on one component of its quiver. Only an affine component can do
this, and its null-root vector is then missing. Conversely brick-finite
A has a complete fan. The same argument uses the hereditary Dynkin
first layer on each sign support, for which there are finitely many
lists and every open differential projects to their sums. Consequently
in an E-finite brick-infinite example, above every brick-finite
radical quotient some chamber must have a wild component in this
quiver of actual degree-one maps. No bound on the Loewy length is
needed. The root inequality still restricts the possible directions
inside such a component.

## Deleting one projective type

Fix a primitive idempotent e_v and put f=1−e_v. If fAf is brick-finite,
a finite collection of the preceding cones covers each sign orthant.
To construct them, take the two-term silting chambers of fAf in the
remaining coordinates and add Ae_v, shifted by one for a negative
v-coordinate. Induction Af⊗_{fAf}− is fully faithful on projectives
in add(fAf) and their bounded homotopy category, since it identifies
the corresponding projective Hom spaces and their compositions.
The old summands T₁,…,Tₛ are therefore mutually presilting over A.
Faces are taken when some coordinates are zero. The new quiver is
always a star and isolated vertices. If v is positive, all arrows
point into Ae_v, since Hom_K(Ae_v,Tᵢ[1])=0. If v is negative, all
arrows point out of Ae_v[1], since Hom_K(Tᵢ,Ae_v[2])=0.

Write b for the absolute v-coordinate, mᵢ for the old silting
coefficients, and aᵢ for the number of arrows between the new stalk
and Tᵢ. Every indecomposable presilting in this cone satisfies

    b² + Σ mᵢ² − b Σ aᵢmᵢ ≤ 1.

For a negative v the number aᵢ is dimₖ e_v H⁰(Tᵢ), by projectivity.
For a positive v it is the dimension of the cokernel of
Hom_A(Tᵢ⁺,Ae_v)→Hom_A(Tᵢ⁻,Ae_v). Thus the numbers are obtained
over a fixed finite list. At any accumulation direction with b>0,
homogeneity gives the simultaneous constraint for the corresponding
corner chamber at each choice of v,

    Σ (mᵢ/b − aᵢ/2)² ≤ (Σ aᵢ²)/4 − 1.

With Σ aᵢ²<4 the star form is positive definite. With Σ aᵢ²=4,
its kernel is a single rational ray, given by 2mᵢ=aᵢb, and the
preceding affine argument applies. Hence if Σ aᵢ²≤4 for every
required chamber at one such vertex, stable brick Brauer–Thrall
holds. It is enough to make this choice separately on each orthant,
or on each of finitely many subcones covering it. A star with just
one nonzero aᵢ also has finite presilting type under E-finiteness,
regardless of that value. The isolated vertices split in the linear
family, and the one remaining leaf and the stalk have one-sided
vanishing of shifted Hom. Apply [the rigid-extension bisection
theorem](2026-11-10-232840-demonet-rank-two-by-bisection-of-generic-extensions.md).
In particular a rank-three E-finite counterexample requires an
unbounded sequence using both active leaves in a corner chamber,
one joined by at least two arrows. This must hold for each choice
of the deleted vertex along a common subsequence.

## At most four simples with scalar actions at the endpoints

Suppose A has at most four simple classes and the local radicals
annihilate the off-diagonal projective Hom spaces at both ends.
In idempotent notation this means (eᵢ rad A eᵢ)(eᵢAeⱼ)=0 and
(eᵢAeⱼ)(eⱼ rad A eⱼ)=0 for distinct i,j. It holds if eᵢAeᵢ=k at
each vertex, in particular if A is triangular. It also holds if
every off-diagonal space eᵢAeⱼ has dimension at most one, with
arbitrary local algebras at the vertices. Then stable brick
Brauer–Thrall holds in every characteristic and at every Loewy
length. There are the following explicit possibilities.

If some eᵢAeⱼ has dimension ≥2, the relative two-term signed class
[Aeⱼ]−[Aeᵢ] is missing. Indeed the change of basis on this space
acts only by scalars and has no open orbit. Suppose all these
dimensions are at most one. In rank at most three every A of this
kind is brick-finite. In rank four A is brick-infinite exactly when
it has a quotient which is the hereditary four-vertex square with
two sources and two sinks, every source joined to every sink.

To prove the latter statements take the stalks in each sign orthant.
Their degree-one quiver is a simple bipartite graph. With at most
three vertices its components are Dynkin. With four vertices the
only further possibility is the square, whose null root is (1,1,1,1).
If there are infinitely many indecomposable presiltings, some square
has its signed null-root vector missing. In that orthant, at size
one on all four labels the nonzero entries form a torus. Row and
column scalings have three-dimensional orbits there, with one
cross-ratio distinguishing them. A radical change between the two
rows adds t times the other row to the chosen row, with fixed
coefficients c₁,c₂ at the two columns. At generic entries
(x₁,x₂) in the changed row and (y₁,y₂) in the other row it varies
the cross-ratio if c₁y₁x₂−c₂y₂x₁≠0. This holds on a nonempty open
set whenever (c₁,c₂)≠(0,0), in any characteristic. The same applies
to column changes. Such a change, together with the torus, would
give a four-dimensional orbit and cover the null-root vector.
Consequently all changes between distinct rows or distinct columns
act by zero. The local radicals already act by zero.

Each of the four cross lines now survives in rad A/(rad A)².
Indeed any product of two radical maps between its endpoints
factors through one of the four labels. The intermediate vertex
lies on the side of one endpoint, where the radical change just
proved ineffective kills the product. In A/(rad A)² keep these
four arrows and divide by all other radical lines. Their span has
no composable pair, so the resulting quotient is the hereditary
square asserted above. Conversely, put a one-dimensional space
at each vertex of this quotient, choose nonzero arrow entries and
vary their cross-ratio. These give pairwise nonisomorphic bricks,
stable at weight +1 at each source and −1 at each sink. Every
proper nonzero submodule meeting either source contains both
sinks and at most one source, and one supported only at the sinks
also has negative weight. Inflation preserves all submodules.
This gives an ordinary family of dimension one at each of the
four simple labels.
