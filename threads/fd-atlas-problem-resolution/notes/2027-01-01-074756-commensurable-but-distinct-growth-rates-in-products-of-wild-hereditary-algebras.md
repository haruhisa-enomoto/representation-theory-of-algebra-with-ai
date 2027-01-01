# Commensurable but distinct growth rates in products of wild hereditary algebras

Date: 2027-01-01T07:47:56+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## The theorem

Take two finite connected bipartite quivers with all arrows
directed from sources to sinks. Parallel arrows are allowed.
Write h₁,h₂>2 for the adjacency spectral radii of the
underlying multigraphs. Use the growth rates λ₁,λ₂ defined by

    λᵢ>1,                     λᵢ+λᵢ⁻¹ = hᵢ²−2.

Let H and K be the respective path algebras over any field k.
Use finite left modules.

**Theorem.** Suppose h₁²,h₂² are integers, the growth rates
are distinct, and they have equal positive powers, that is,
λ₁^b=λ₂^a for some positive integers a,b. Then

    mod(H⊗ₖK)

has no 2-cluster tilting subcategory.

For example, for any r≥5 define

    r₀=4,      r₁=r,      r_{j+1}−2=(r−2)(r_j−2)−(r_{j−1}−2).

The stars with r_a and r_b leaves, 1≤a<b, are included.
The first new pair here is r and (r−2)², for instance 5
and 9. More generally the theorem applies to *every* pair of
graphs as above with those squared radii. The two graphs
need not belong to the same family. The
[change of orientation theorem](2027-01-01-063942-transport-by-changing-the-projective-slice-in-higher-representation-infinite-type.md)
allows further source and sink changes, including every
orientation for trees.

There is also a consequence allowing equal rates. If h₁²=h₂²
is integral then over a finite extension of the prime field
in positive characteristic the product has a nonzero
periodic regular module. In characteristic zero the construction
gives a nonzero regular module over a number field with bounded
dimensions under all simultaneous twists. We do not claim
that the equal-rate case in this generality excludes cluster
tilting.

### Idea

Write Φ_H and Φ_K for the inverse 1-shifted Serre functors.
Write F,G for their actions on the respective coordinates of
the tensor product, and Φ=FG for its inverse 2-shifted Serre
functor. A regular module on this product stays a module under
all independent twists, by the
[tensor formulas](2027-01-01-050319-a-polynomial-factor-excludes-cluster-tilting-in-tensor-products.md).

We will construct regular modules for which the **dimension
vector** of a large forward simultaneous twist is that of
a large backward twist in the slower coordinate. The
[different growth rates theorem](2027-01-01-070200-different-rates-of-growth-and-asymptotic-ext-vanishing-in-a-hereditary-product.md)
makes this impossible under 2-cluster tilting. For the
construction we begin with a periodic module on a square
of stars. Generic short exact sequences of preprojectives
allow us to change each graph independently, replacing
one twist on the output side by a prescribed number of
twists on the input side. We need these short exact sequences
in both directions indefinitely. Over finite fields a
Frobenius intersection gives all the steps at once.
In characteristic zero we use good reduction of the initial
data. In particular no existence theorem for characteristic
zero periodic points of a dominant correspondence is needed.

## The obstruction from dimension vectors

Suppose λ₁<λ₂. It suffices to construct a nonzero regular
H⊗ₖK-module Y such that for infinitely many positive m
tending to infinity there are positive integers n_m tending
to infinity with

    [Φ^m Y] = [F^(−n_m)Y].                                      (1)

Here and below brackets mean ordinary Grothendieck classes,
equivalently dimension vectors of modules.

Indeed under 2-cluster tilting the different growth rates
theorem gives, for every regular module Z,

    Ext¹(Z,Φ^mY)=0                                  for m≫0.      (2)

Fix a nonzero regular H-module U, for instance the restriction
of Y. We claim that

    N_m=Hom_H(U,Φ^mY)

is a preprojective K-module for all sufficiently large m,
and is nonzero infinitely often.

For the first assertion use the asymptotic Hom vanishing
for a wild bipartite path algebra proved in the
[different growth rates note](2027-01-01-070200-different-rates-of-growth-and-asymptotic-ext-vanishing-in-a-hereditary-product.md#a-lower-bound-on-images-over-the-hereditary-factor).
We have Hom_H(U,F^mY)=0 for m≫0. Hence for
E_m=Ext¹_H(U,F^mY),

    N_m = H⁰(G^m RHom_H(U,F^mY)) = H^(−1)(Φ_K^m E_m).

The equality uses a finite projective resolution of U,
so the twist in K commutes with derived Hom in H.
By the hereditary trichotomy the last term consists of
preprojectives, coming from preinjective summands crossing
the projective boundary.

On the other hand for any two nonzero regular H-modules
U,V the Euler form satisfies

    χ_H(U,Φ_H^(−j)V)>0                                  for j≫0.

Indeed in the notation of the same note put α=√λ₁.
Both modules have strictly positive coefficients on v₊,v₋
in their Perron plane projections. The leading term has
positive sign from χ_H(v₊,v₋)=1−α⁻², while χ_H(v₋,v₋)=0.
All other singular spaces are orthogonal for the Euler form
in both orders and have strictly smaller exponential rates.
This proves the inequality. Now (1), after forgetting K,
gives the nonzero assertion about N_m.

Choose a regular K-module V such that Φ_K^(−j)V is sincere
for every j≥1. Take any nonzero regular module, for example
the restriction of Y, and first twist sufficiently far in
the negative direction. This works by the same Perron plane
calculation and strict positivity of every entry of v₋.
For every nonzero preprojective P we have Ext¹_K(V,P)≠0:
by hereditary Serre duality it is dual to Hom_K(P,Φ_K⁻¹V),
nonzero by the choice of V and translation of a vertex
projective. Consequently

    Ext¹_K(V,N_m) ⊂ Ext¹_{H⊗K}(U⊗V,Φ^mY)

is nonzero infinitely often. The inclusion follows by
derived adjunction over H, then truncation in the hereditary
K-category. But U⊗V is regular, contradicting (2).
This proves the obstruction.

## Preprojective sequences on a star

Suppose λ>1 and r=λ+λ⁻¹+2 is an integer. Let A be the
path algebra of the r-leaf star with arrows toward the
center. Write θ=√λ, so θ+θ⁻¹=√r. Use the preprojective
modules

    P_{2j}=Φ_A^j P_*,      P_{2j+1}=Φ_A^j (⊕_l P_l)      (j≥0),

where P_* is the center projective and the P_l inside
the parentheses are the individual leaf projectives.
Call the indecomposable summands of P_i the modules at
stage i. For the reversed orientation make the analogous
definition starting with the sum of the simple projectives
at the sinks, then the projective at the source.

We record details on the elementary reflection facts used
below. Simultaneously reflecting at the sinks takes the
modules at stages i≥1 to those at stage i−1 of the reversed
orientation. This holds for the projectives at the sources
by the sink kernel formula, and then by the fact that two
such reflections give the 1-shifted Serre functor. The dual
source reflection formula is proved in the
[interleaved reflection note](2027-01-01-052329-periodic-regular-modules-exclude-cluster-tilting-for-products-of-two-wild-trees.md#the-reflection-convention).
Thus we have the usual vanishing properties

    Hom(P_i,P_j)=0        if i>j,
    Ext¹(P_i,P_j)=0       if i≤j+1.

For the first, reflect j times and use that a nonisomorphic
indecomposable has no nonzero map to a simple projective.
For the second reflect min(i,j) times, so that the first
term becomes projective. The argument works summand by
summand. The hereditary trichotomy also implies that every
indecomposable submodule of a stage j module is preprojective,
necessarily of stage ≤j.

Put n_i=1 for even i and n_i=√r for odd i, and write
w_i=[P_i]/n_i in the original orientation. Then

    w_i+w_{i+2} = √r w_{i+1}.

Indeed the first two instances are [P₀]+[P₂]=[P₁] and
[P₁]+[P₃]=r[P₂], directly by source reflection. The rest
follow by twisting. For any positive integer a, solving
the recurrence gives

    [P_i]+[P_{i+2a}] = c_i [P_{i+a}],
    c_i=(n_i/n_{i+a})(θ^a+θ^(−a)).                              (3)

These coefficients for fixed a are positive integers,
depending only on parity. If a is even use λ+λ⁻¹∈ℤ.
If a is odd, (θ^a+θ^(−a))/√r is integral by the
second-order recurrence in increments of two starting
at 1 and r−3.

### Generic short exact sequences

For any i≥0 and m≥1 put

    U=P_i^m,        V=P_{i+a}^{m c_i},       W=P_{i+2a}^m.

**Lemma.** A general map U→V is injective with cokernel
isomorphic to W. A general map V→W is surjective with
kernel isomorphic to U. Here general refers to a nonempty
open subset over an algebraically closed field.

First reflect at the sinks i times. It suffices to prove
the assertions in the resulting orientation, with U a sum
of simple projectives and V,W at stages a,2a respectively.
The dimension relation [V]=[U]+[W] is preserved. The
reflection equivalences on the indicated stages preserve
the Hom spaces. Exact sequences among these three terms
transport in either direction, since the derived reflections
take them to modules. In this paragraph index stages from
zero in the new orientation.

Consider an arbitrary map f:U→V. For any indecomposable D
of stage less than 2a for which there is a surjection V→D,

    dim Hom(V,D) − dim Hom(U,D) = χ(W,D) ≤ 0.

Indeed its stage must be at least a by Hom vanishing,
so both left dimensions are Euler forms. For any fixed
surjection z:V→D, the constraint zf=0 has codimension
dim Hom(U,D) by projectivity of U. The surjections up
to scalar have dimension dim Hom(V,D)−1. The incidence
dimension bound therefore shows that a general f admits
no such z killing it, simultaneously for the finite list
of possible D. Consequently Y=coker f has no maps to
any stage less than 2a. Otherwise project the image of
a nonzero map onto an indecomposable summand and use the
submodule assertion above.

Let L=ker f, a sum of simple projectives. For the sum D
of the modules at stage 2a−1 we get

    0 ≥ χ(Y,D)=χ(W,D)+χ(L,D)=dim Hom(L,D).

Here χ(W,D)=0 by the two vanishing properties. The
stage 2a−1 aggregate is nonzero at every sink, so L=0.
To check this last positivity explicitly, the sequence
of stage vectors divided by their weights, normalized
to start with weight 1 at the new stage zero, satisfies
the same recurrence with √r. At each sink its first
values are 1,√r in either orientation: for the reversed
star the weight at stage one is 1/√r. They therefore
stay positive. Finally the absence of maps to all earlier
stages means that Y has no summands in those stages.
It stays a module upon 2a sink reflections. The resulting
dimension vector is that of the corresponding sum of
simple projectives, which determines the module. Thus
Y≅W and the first assertion follows.

The surjections V→W with kernel U form an open set.
Indeed surjectivity is open, and on that open the kernel
is a family of representations of fixed dimensions,
locally with bases by matrix reduction. The orbit of
U is open by rigidity, using the arrow differential
for a path algebra without relations. Nonemptiness
follows from the first assertion. This proves the lemma.


## Changing a factor and the number of twists

Let Q′ be any connected bipartite quiver with arrows from
sources to sinks and adjacency spectral radius

    h=θ^a+θ^(−a).

Write B for its incidence matrix with rows indexed by sinks.
By (3), h²=c₀ c₁. Choose positive integral vectors p,q
on its sources and sinks satisfying

    B p=c₀ q,                   Bᵗ q=c₁ p.                    (4)

Indeed BBᵗ has simple Perron eigenvalue h², an integer,
so a positive eigenvector q can be chosen rational.
Take p=Bᵗq/c₁ and scale to make both integral.

We now work over the algebraic closure of a finite field.
At stage zero assign to each vertex of Q′ an A-module,
and to each arrow a map in the **opposite** direction.
Use

    P₀^{q_j} at sink j,           P_a^{p_i} at source i.

For a regular A-module X the evaluation at a vertex
carrying U is Hom_A(U,X), with arrows by precomposition.
The maps of A-modules used for these arrows are the
parameters to be chosen.

For stage t≥0 reverse the orientation t times. Keep
the multiplicity of each vertex fixed, but use P_{ta}
at the current sinks and P_{(t+1)a} at the current sources.
Between stages t and t+1 require a short exact sequence
at each current sink j, writing U_v for the assigned
module including multiplicity,

    0 → U_j → ⊕_{i→j} U_i → U′_j → 0,                         (5)

using all the incident arrows once each. The first map
is assembled from the old parameters, the second from
the new ones, and U′_j has the new stage assignment.
By (4), the triple in (5) is exactly one of the triples
in the lemma, for index ta. If t is odd the roles of
p,q are exchanged, and c_{ta}=c₁ when a is odd and
c₀=c₁ when a is even. Thus the dimensions work at
every step.

There are choices of parameters satisfying (5) in both
directions indefinitely, with stages two apart identified
by applying Φ_A^a to the assignments and parameter spaces.
Here and below a negative index on P is understood in
the derived category using these identifications. We give
details because existence for a single step on its own
would not suffice.

For stage t the parameter space E_t is the product of
the Hom spaces of the individual arrows. Inside E_t×E_{t+1}
let C_t be the locally closed set of choices making (5)
exact at all sinks. Both projections are dominant by
the lemma. Moreover C_t is irreducible. For a single sink,
the injective maps with the given cokernel form an open
by the same open orbit argument as for kernels. Over this
open the second map amounts to choosing an isomorphism
from the quotient to the prescribed module. These choices
are locally a product with the automorphism group. Indeed
one can choose local bases for the quotient, then solve
the linear equations for morphisms to the prescribed
module. The solution spaces have constant dimension and
an invertible solution at a point extends locally by
matrix reduction. Automorphism groups are irreducible
open subsets of endomorphism spaces. This proves the
assertion by taking the product over sinks, using that
the quiver is bipartite. The same reasoning applies to
the other projection. In particular the two-step space

    C₀ ×_{E₁} C₁

is irreducible, with dominant projections to E₀ and E₂:
over the common nonempty open of E₁ the two projections
being combined are locally products as just described.
Identifying E₂ with E₀ by Φ_A^a yields a correspondence
over a finite field. By the Frobenius intersection theorem
of [Varshavsky, arXiv:1405.6381v3](https://arxiv.org/abs/1405.6381v3),
arxiv-source.tex lines 254–270, it contains a point with
second endpoint a Frobenius power of the first. Here the
base is affine space and the source is the irreducible
two-step space, with both projections dominant as required.
All choices in the identifications can be taken over a
finite field and we use its Frobenius. Concatenating
Frobenius conjugates gives a periodic sequence after
the indicated two-step identifications. It uses only
a finite extension.

Lift this periodic sequence to all integer stages by
transporting the maps in the derived category, using
Φ_A^a every two stages. The short exact sequences
become triangles at arbitrary stages. For any regular X,
RHom_A(U_v,X) is concentrated in degree zero even at
negative stages: U_v is an integral twist of a projective
sum, and X stays a module under every twist. Applying
Hom(−,X) to the triangles therefore gives exactly the
sink reflections on the Hom spaces, with all the needed
surjectivities. The inverse source reflections likewise
have the needed injectivities. Thus the evaluated module
over kQ′ is regular, and two sink reflections use input
Φ_A^(−a)X and the next parameters. In particular the
dimension vectors after all integer twists are determined
by the vertex assignments alone.

## Applying both changes

We may assume λ₁≤λ₂ and that λ₁=λ^a, λ₂=λ^b with
1≤a≤b and λ+λ⁻¹∈ℤ. To see this in the unequal case,
take a,b coprime with λ₁^b=λ₂^a and choose integers
u,v with au+bv=1. Then λ=λ₁^u λ₂^v. Each λᵢ is
a positive quadratic unit of norm one, since its
integral trace exceeds two. Neither λᵢ nor any
nonzero power is rational, by conjugating to the
reciprocal. Hence their common power generates both
quadratic fields. It follows that λ is an algebraic
integer with conjugate λ⁻¹ in that same field, as
claimed. If λ₁=λ₂ just take a=b=1. Set r=λ+λ⁻¹+2
and use the star A and θ as above. Then

    h₁=θ^a+θ^(−a),           h₂=θ^b+θ^(−b).

Use the
[periodic square for every star](2027-01-01-073831-the-square-of-every-wild-star-over-every-field.md)
to take a nonzero periodic regular module X on A⊗A,
over a finite extension of the prime field for now
in positive characteristic. Denote the independent
twists on A⊗A by F₀,G₀. Take the two systems just
constructed, one for H with exponent a and one for K
with exponent b. At stage zero write U_i,V_j for the
respective assignments. Form Y by

    Y_{ij}=Hom_{A⊗A}(U_i⊗V_j,X),                              (6)

with all arrows induced by precomposition. It is nonzero:
the two sink assignments use copies of the input
center projective, and X has nonzero space at its
central pair.

All the above reflection calculations apply independently.
Indeed at any stages U_i,V_j are sums of independent
twists of projectives, so the derived Hom in (6) is
concentrated in degree zero by independent regularity
of X. The triangles for any sink or source step in
either coordinate give the requisite kernel or cokernel
sequence even at negative stages. This proves regularity
of Y. In particular for all integers l,m we have

    dim (F^l G^m Y)_{ij}
        = dim Hom_{A⊗A}(U_i⊗V_j, F₀^{al} G₀^{bm} X).          (7)

Here positive twists on the output are source reflections,
so use the negative stages in the construction, with
the twists moved across Hom to obtain the signs in (7).

If a<b take positive m divisible both by a and by a
period of X under F₀G₀. Then

    F₀^{am} G₀^{bm} X ≅ F₀^{(a−b)m} X.

Comparing (7) for l=m with its use for the sole horizontal
twist gives (1) with n_m=(b−a)m/a. The different growth
obstruction above proves the theorem in positive
characteristic, by the
[separable extension theorem](2027-01-01-052902-cluster-tilting-under-algebraic-scalar-extension-and-a-test-for-failure.md).
More explicitly all the systems are defined over a finite
extension of the prime field, and we can form the compositum
with k, a finite separable extension. If a=b, formula (7)
gives bounded dimensions of the simultaneous twists. Over
a finite field, the finitely many isomorphism classes in
bounded dimensions and invertibility of the twist imply
periodicity.


## Characteristic zero by lifting the starting module

In characteristic zero the
[two-dimensional Fourier construction](2027-01-01-054539-periodic-configurations-for-the-square-of-every-wild-star-in-characteristic-zero.md)
gives X over a number field. After enlarging that field
if necessary, choose the matrices realizing its periodicity.
Outside finitely many primes one may reduce these data and
obtain the same periodicity over the residue field. Indeed
only finitely many source reflection steps and isomorphisms
need be checked in one period. Their matrices, bases for
cokernels computed by nonzero minors, and inverse matrices
all spread out after inverting finitely many primes. The
same applies to the finitely many stage-zero assignments
U_i,V_j, constructed by reflections, to the Hom spaces
between these assignments, and to (6), since their defining
linear systems have unchanged ranks away from finitely many
primes.

Fix such a prime and use the construction above over an
algebraic closure of its residue field, starting with
the reduction of X. We obtain stage-zero parameters
over a finite extension of the residue field that have
all the required further steps in both directions. After
a finite extension of the number field and a choice of
prime above the given one, the residue field contains
this finite extension: for example lift a monic
irreducible polynomial of a primitive element and adjoin
a root. Use an integral basis of each of the indicated
Hom spaces over the local discrete valuation ring, obtained
by the same linear systems. Lift all the stage-zero
parameters to these Hom spaces. No compatibility is
needed for these initial parameters besides each one
being a morphism of the assigned A-modules. Formula (6)
defines the lifted representation, with the chosen good
reduction, since the two sets of arrows act on separate
coordinates by precomposition.

For **every** finite word in the independent twist
directions, the steps of the reflection calculation on
the reduced Y have all required injectivities or
surjectivities. So do the lifts, and the dimensions of
the successive spaces are unchanged. Indeed each step
uses a split injection or split surjection of free
modules over the valuation ring, by a unit maximal
minor at the corresponding reduced step. The resulting
cokernel or kernel again commutes with reduction. Apply
this by induction for each word, always at this same
prime. The lifted Y is therefore regular and has the
same dimension vectors at all twists as its reduction.

This proves (1) over a number field for a<b, and the
claimed boundedness when a=b. These conclusions persist
under field extension. For the nonexistence assertion
pass to the compositum with the original field and use
separable ascent as before. This finishes the proof.
