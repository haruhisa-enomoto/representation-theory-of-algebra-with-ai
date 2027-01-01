# Undecidable projections of exceptional dimension vectors on one hereditary algebra

Date: 2027-01-01T10:12:09+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## 1. Statements

Take a finite acyclic quiver Q and finite-dimensional
representations over a field k. Write R_Q for the set
of dimension vectors of indecomposable rigid representations.
Here rigidity means vanishing of first self-extensions.
For a hereditary algebra the set is unchanged if we use

* exceptional representations,
* indecomposable τ-rigid representations, or
* indecomposable summands of classical tilting modules.

We will use ordinary integer coordinates on K₀. There
are two results. In the first one we seek just **one**
dimension vector.

**Theorem 1.** There is one fixed bipartite quiver Q,
whose underlying graph is a simple tree of maximum degree
three, and a split surjection of free abelian groups

    π : ℤ^{Q₀} → ℤ^r

such that

    {m∈ℕ : (1,e,m,0,…,0) ∈ π(R_Q)} = W_e                               (1)

for a universal enumeration of the computably enumerable
sets W_e. This holds over **every field** with the same
map. The path algebra is hereditary with radical square
zero. The assertion remains true with R_Q replaced by
**all positive real roots**, and also by the orbit of
one specified simple root under the Weyl group.

Consequently the problem of finding out whether a given
class modulo a **fixed** subgroup of K₀ occurs as the
class of an exceptional module is Σ⁰₁-complete on one
affine line. There is no computable bound on the size
of the least witness when one exists. One can equally
ask for an exceptional object of the entire bounded
derived category. The same description works for a
projection of the g-vectors of indecomposable summands
of two-term silting complexes. In (1) the finiteness of
the set of **distinct projected values** as m varies is
Σ⁰₂-complete in e.

For the two-term silting version over an algebraic
closure of the prime field there is no computable
bound on the least number of mutations from the
regular object needed to witness membership on
positive instances.

The projection is an integer linear map. It can be
made a coordinate projection **after a change of lattice
basis**. These results do not assert undecidability of
membership for a fully specified dimension vector or a
fully specified g-vector. Nor does finiteness of the
set of values in (1) count all witnesses inside its
fibres.

The second result allows queries on several vectors at
once. For a set D⊂ℤ^n consider the additive structure

    (ℤ, +, 0, 1, D)

with D as an n-ary predicate on coordinates. Thus even
an existential test involving only equations can ask
for dimension vectors subject to linear equations with
integer coefficients. The underlying quiver is fixed.

**Theorem 2.** Suppose Q is connected and has at most
two parallel arrows from any vertex to any other.
Then for D=R_Q there is a dichotomy.

* For Dynkin and Euclidean diagrams, the predicate is
  semilinear. The whole first-order theory, also with
  order, is decidable.
* For every other such diagram, even the positive
  existential theory with linear equations is undecidable.
  In fact a single test of the predicate on a tuple of
  affine linear expressions in t,z defines **z=t²**
  for t,z∈ℤ.

This holds for R_Q over every field and for the predicate
of positive real roots. Equivalently the boundary in
this class is the usual boundary between finite or tame
type and wild type over an algebraically closed field.
The undecidable side extends to **any** connected acyclic
quiver containing a proper full connected Euclidean
subquiver. In particular the quiver

    •  →  •  ⇉  •

already suffices, in any orientation of its two edges.
In contrast, even for three or more parallel arrows
between **two vertices** the first-order theory with
this predicate and order is decidable.

For the predicate of **all** indecomposable dimension
vectors over an algebraically closed field, the same
boundary holds for the full first-order theory. On the
undecidable side we can define z=t² with one positive
and one negated test of that predicate.

The proofs use elementary reflections and the fact
that a framing by a one-dimensional vector space can
make a multiple of an exceptional module exceptional.
The decision input from arithmetic is the
Davis–Putnam–Robinson–Matiyasevich theorem as in
[the earlier fixed-table construction](2026-12-24-051912-a-fixed-multiplication-table-with-one-parameter-for-successive-dimension-losses.md#2-forcing-nonnegative-integers),
or [Pasten, arXiv:2012.14054v3](https://arxiv.org/abs/2012.14054v3),
arxiv-source.tex lines 248–252. Every computably enumerable
subset of ℕ^s is a projection of the nonnegative integer
zeros of an integer polynomial.

## 2. Hereditary preliminaries

Use representations with arrows acting in their displayed
direction. Let E be the Euler matrix and put

    ⟨d,e⟩ = dᵗEe = ∑ d_i e_i − ∑_{i→j} d_i e_j,
    q(d) = ⟨d,d⟩,                 (d,e) = ⟨d,e⟩ + ⟨e,d⟩.

An arrow is counted with multiplicity. For two modules
the Euler pairing on their dimensions equals the difference
of the dimensions of Hom and Ext¹ by the vertex-arrow
projective resolution. The simple reflections are
s_i d=d−(d,e_i)e_i at the coordinate vectors e_i. The
Weyl group is generated by them and the real roots are
their orbits on simple roots. We use standard root facts
and Kac's theorem in the form recalled by
[Paquette, arXiv:1503.02054v1](https://arxiv.org/abs/1503.02054v1),
arxiv-source.tex lines 104–129. A real root is either
nonnegative or nonpositive and has q=1. The positive
imaginary roots are the Weyl translates of nonzero
nonnegative vectors d of connected support with
(d,e_i)≤0 for all i. They have q≤0. Over an algebraically
closed field all positive roots together are precisely
the indecomposable dimensions.

An indecomposable rigid representation X has End X=k
over every field. Here are details. Every nonzero
endomorphism with image I and cokernel C is invertible.
Indeed lift the extension of C by I given by the
target X to an extension of C by X along X→I, using
Ext²=0. Write Y for the new middle term, with map
Y→X over C. The identity on C lifts from the target
X into Y over C by Ext¹(X,X)=0. If C≠0 the composite
X→Y→X is not nilpotent and so invertible by
indecomposability. The resulting section on I splits
the original epimorphism X→I, so I≅X and C=0 after
all. This proves the division assertion. If dim End X=m
then all coordinates are multiples of m, whereas
q(dim X)=m. Thus m² divides m and m=1. This also
gives absolute indecomposability and rigidity, so in
particular R_Q is contained in the positive real roots.

For a hereditary algebra H, the projective presentation
and τ=D Tr give Hom(Y,τX)=D Ext¹(X,Y). Indeed dualize
the cokernel defining the transpose and apply Hom,
using that the presentation is a resolution. This
identifies the two rigidity tests. To complete a rigid
X to a tilting module, take a universal extension
0→H→U→X^a→0 using a basis of Ext¹(X,H). Its construction
gives Ext¹(X,U)=0, and the same sequence gives
Ext¹(U,X)=Ext¹(U,U)=0. Thus X⊕U is tilting, after
removing repeats. This proves the equalities in §1.

We also recall the elementary reflection argument applied
below. At a sink i a representation without the vertex
simple as a summand has surjective input into i.
Replace the space at i by the kernel and reverse the
arrows there using the projections. The inverse at
the new source uses the cokernel of the combined
output, which is injective. These are inverse equivalences
on objects without the indicated simple summand,
with dimension change s_i. They preserve the Euler
pairing after changing orientation, as follows from
the formula for E, and preserve rigidity by the Hom
identification. This is the Bernstein–Gelfand–Ponomarev
reflection construction.

### A fact about Euclidean quivers

Let H be a full connected Euclidean quiver, δ its
primitive positive null root. Then q is positive
semidefinite with radical ℝδ and is positive definite
on any proper coordinate subspace. These assertions
also follow by taking the positive integral solution
2δ_i=∑_{j adjacent to i}δ_j and writing

    q(d) = (1/2) ∑_{edges ij} δ_iδ_j(d_i/δ_i−d_j/δ_j)².

Define the defect of d to be ∂d=⟨δ,d⟩. In particular
a sink simple has defect −δ_i and a source simple
has defect δ_i. The defect is preserved by reflection
with the new orientation, since δ is fixed.

Reflect every vertex once at sinks in reverse topological
order, giving the original orientation again. The overall
linear map is

    C = −E^{-1} Eᵗ,              ⟨u,v⟩ = −⟨v,Cu⟩.                     (2)

Indeed in each update to d'_i, outgoing neighbours
have already been updated and incoming ones have not.
Thus E d'=−Eᵗd. The automorphism C has finite order
modulo ℤδ, since the quotient lattice has positive
definite form. Choose h≥1 giving the identity there.
Then

    C^h d = d + κ (∂d)δ

for a nonzero rational κ. In fact the linear functional
in the difference is invariant under C, so proportional
to ∂ since the fixed subspace has dimension one by
(2). If C had finite order over ℚ, its fixed line
ℚδ would have an invariant complement on which C−1
was invertible, contradicting the invariant nonzero
functional ∂ vanishing on δ.

We will use the following elementary consequence. Every
nonnegative integral d with q(d)=1 and ∂d≠0 is a
real root and occurs as the dimension of an exceptional
module over **every** field. In one direction repeated
C or repeated C^{-1} eventually gives a negative entry.
Use the corresponding individual sink or source
reflections until that happens. For a nonnegative
vector of norm q=1 a reflection making an entry negative
can only be reflection of the corresponding simple
root. Indeed

    1 = d_i (d_i−∑_{j adjacent to i} d_j) + q(d off i),

so d_i=1 and the proper positive definite remainder
is zero. After reaching this simple root, reverse the
previous steps using the reflection equivalences.
A forbidden vertex simple cannot occur at such an
inverse step because the previous dimension vector
was nonnegative. This constructs the desired module.

It follows also that κ>0. If κ<0 then a sink simple
could be taken to a negative entry by the **source**
sequence giving powers of C^{-1}. Its negative defect
precludes a source simple at any step, a contradiction.
Here and below we can choose h effectively by iterating
the integral action on the quotient lattice.

## 3. Squaring from one affine subquiver and a vertex

Assume Q contains a proper connected full Euclidean
subquiver H. Choose v outside H adjacent to it. Extend
vectors by zero outside H∪{v}, and write λ for the
row of multiplicities of the edges from v to H in
the underlying graph. We may first arrange that v
is a source by source reflections at the vertices
preceding v in a topological ordering. They never
change the v coordinate. In the reverse sequence
a module of dimension 1 there therefore never meets
an excluded vertex simple. The composite of the
inverse reflections is an integral linear map that
can be applied to the vectors constructed below to
restore the original orientation. This works equally
for the root assertions, by Weyl invariance and
positivity of the v coordinate.

In this new orientation take α=e_i for a sink i of
the induced H. Put

    s = λα,                    l = λδ > 0,
    u_t = α + tδ,              p_t = s+lt.

For any integer t, u_t is a real root of H. If t≥0
it is nonnegative of q=1 with negative defect, and
if t<0 its negative is nonnegative of q=1 with positive
defect. Thus by §2 the nonnegative choice of sign
is the dimension of an exceptional module B_t.
Define an **affine linear** vector in t,z by

    d(t,z) = e_v + (s+lt) α + (st+lz) δ.                              (3)

The key calculation is

    q_Q(d(t,z)) = 1 + l²(t²−z).                                       (4)

Indeed q_H is zero on its radical and the interaction
with the v coordinate of dimension 1 subtracts λ
of the H vector.

**Lemma.** For all integers t,z,

    d(t,z) ∈ R_Q  ⇔  d(t,z) is a positive real root  ⇔  z=t².          (5)

For the second equivalence one may even use the Weyl
orbit of e_v. For all positive roots together the
condition is z≥t².

By (4) the real root or rigidity test forces z=t².
At equality one has

    d(t,t²) = e_v + p_t u_t = s_{u_t}(e_v),                           (6)

where s_u is reflection in a real root u. This is
in the Weyl group by conjugating a simple reflection.
On H take |p_t| copies of B_t. The sum of the dimensions
of B_t at the ends of all the arrows from v, counted
with multiplicity, is |p_t|. Use a one-dimensional
space at v, and take the combined arrow vector to
give an isomorphism from the dual of the multiplicity
space to this sum of endpoint spaces. An endomorphism
of the H part acts just on the multiplicity space
since End B_t=k. Compatibility with the vector forces
it to be scalar with the scalar at v. When p_t=0
just use the simple at v. We have q=1 and endomorphisms
k, hence rigidity. The same construction with dual
vectors works directly if v is a sink.

For z>t² apply s_{u_t}, which fixes δ. The result is

    e_v + l(z−t²)δ.

It has connected support and nonpositive simple
pairings on H and outside H∪{v}. At v its pairing
is 2−l²(z−t²), also nonpositive unless l=z−t²=1.
In that case reflection at v leaves δ. Thus it is
a positive imaginary root in all cases by §2. For
z<t² equation (4) excludes any root. This proves
the lemma. In particular the test for all positive
roots at (t,z), together with failure at (t,z−1),
gives equality.

Knowing the square relation in the additive structure
defines multiplication by

    2xy = (x+y)² − x² − y².

Each use needs just existential variables and equations.
Nonnegative integers can be specified as sums of four
squares by Lagrange's theorem. Thus (5) gives the
claimed undecidability with positive predicate tests,
and the last assertion gives it for the full
indecomposable predicate with negations allowed.
In fact integer arithmetic can be interpreted using
only the given coordinates, with each square given
by the same affine tuple. For the small example of
a double edge with one additional arrow to the
first vertex, one can use the second vertex as sink
inside the double edge, giving

    d(t,z) = (1,z,z+t).

## 4. One dimension vector suffices

To obtain Theorem 1 we use many copies of (3) but
require just one dimension vector in a single fixed
tree. We give both directions of the construction
because an Euler equation for the total vector alone
would allow unwanted cancellations between squares.

Use a Euclidean tree H of type D̃₅, with two adjacent
trivalent vertices and two leaves at each of them.
Then δ is 2 at both trivalent vertices and 1 at the
four leaves. Attach a new edge at a leaf i₀, and
choose α=e_i at a different leaf i, a sink of H in
the bipartite orientation. We can take i on the
opposite side of the central edge so i₀ is a source.
Here l=1 and s=0.

Take N copies of this H, with N to be fixed. Connect
them by a path of 2N−1 vertices, using one attachment
at each odd vertex of the path. Orient the resulting
tree bipartitely with these odd vertices sinks and
arrows i₀→v. All vertices have degree at most three.
Use d_* for the vector with 1 on the path, zero
elsewhere. It is a real root in the orbit of a
simple at an endpoint of the path, by successively
reflecting the next vertex along the path.

For integers t_j,z_j, 1≤j≤N, put

    d = d_* + ∑_j (t_j α_j + z_j δ_j),                                (7)

using the indicated copies of the leaf and null root.
We claim that being an exceptional dimension, being
a positive real root, and being in the orbit of the
specified simple root all give exactly

    z_j = t_j²                     for all j.                          (8)

If (8) holds, take the dual form of the framing
construction in (6) on each copy, with identities
between the one-dimensional spaces along the path.
These force all scalars to agree, so the endomorphisms
are k. Also

    q(d) = 1 + ∑_j (t_j² − z_j).                                      (9)

Hence this module is exceptional. Conversely the
dimension of every exceptional is a positive real
root by §2. For any real root of the form (7) apply
the commuting reflections at

    u_j = α_j + t_j δ_j.

The new vector is

    d_* + ∑_j (z_j−t_j²) δ_j.

It is a real root and stays 1 on the path. Sign
coherence of real roots gives z_j≥t_j² separately
for every j. Equation (9) now implies (8). The
same calculation shows that the root lies in the
specified orbit.

### The projection

Choose a universal computably enumerable relation
U⊂ℕ², with sections W_e, including (0,0),(1,0),(0,1).
For example set the first two sections equal to ℕ and
use the usual enumeration shifted by two for the rest.
By the arithmetic input of §1 express U by an integer
polynomial with nonnegative witnesses. Convert this
to finitely many affine linear equations and squarings
on integer variables, using the multiplication formula
of §3 and four squares for nonnegativity. Give the
input variables e,m and every auxiliary variable a
position t_j. Include its square z_j whether or not
needed. The number of positions fixes N. We obtain

    (e,m)∈U   ⇔   there are t,z satisfying (8) and
                   a fixed system of affine linear equations,          (10)

with the first two t coordinates e,m.

The conditions that an integer vector have the form
(7) are linear with constants. Use 1 on the first
path coordinate, and set all other path coordinates
equal to that one. On each arm z_j is its i₀ coordinate,
and t_j the i coordinate minus the i₀ coordinate.
Require the other coordinates to be as given in
(7). Homogenize constants in the equations of (10)
by the first path coordinate. Thus there is one
integer linear map L recording the first path
coordinate, then e,m, then the left-minus-right
sides of all the homogeneous constraints. Formula
(1) holds with L by (7)–(10).

Finally replace the codomain by the image lattice
of L. It contains the first three coordinate vectors
by the three specified points of U. They extend to
a basis there by splitting off the first three
coordinates and choosing a basis of the kernel of
that projection. This gives π as stated, and it
splits since the target is free abelian.

This proves the common membership assertion in
Theorem 1. In particular a computable bound for
the least dimension of a witness on the instances
where it exists would decide a complete section
by bounded search over (7)–(10). Finiteness of W_e
is the usual Σ⁰₂-complete index set. For instance,
to reduce ∃a ∀b R(e,a,b) with computable R, at each
stage n enumerate the least a≤n passing all tests
with b≤n, or n+1 if there is none. The values remain
bounded precisely on the positive instances. This
proves the claimed degree of the finiteness problem.

## 5. Tilting and silting mutation

The derived category of a hereditary algebra has all
indecomposables shifts of modules, by repeatedly
splitting the truncation triangles using Ext²=0.
For an exceptional object its class is therefore a
sign times a vector in R_Q. The first path coordinate
of 1 excludes negative vectors. The module conclusion
applies also to indecomposable summands of classical
tilting modules by §2.

For two-term silting, identify the Grothendieck group
on the projective basis with the dimension lattice by
the matrix of projective dimension vectors. Here this
is a unimodular change of basis, by acyclicity. Under
it a two-term silting summand gives an indecomposable
rigid module dimension or the negative of a projective
dimension vector. Indeed the only other possibility
by hereditary splitting is a shifted module with sole
cohomology in degree −1, which must be projective
since it embeds into a projective. Conversely every
indecomposable rigid module occurs, by the classical
tilting construction. Again the negatives never
contribute at the required coordinate. Composing
π with the indicated basis change proves the g-vector
assertion for ordinary algebras.

For the mutation assertion one may fix an algebraic
closure of any prime field. The two-term silting
exchange graph of an acyclic path algebra is connected,
as recalled in [Brüstle–Yang, arXiv:1302.6045v6](https://arxiv.org/abs/1302.6045v6),
arxiv-source.tex lines 1897–1938. Here edges allow
both directions of mutation. Every finite ball at
the regular object can be computed. For example
one can take the left and right approximation
triangles at the individual summands and retain
the two-term results after removal of contractible
summands. All Hom spaces are finite linear systems
modulo homotopies. One can work with tops over the finite endomorphism
algebra of the remaining summands to select a minimal
approximation, by taking projective covers of the
corresponding Hom modules. Over the algebraic
closure these finite choices are effective, also
by elimination over algebraically closed fields.
Thus a bound as in §1 would decide occurrence of
the projected g-vector by a finite search.

## 6. The positive semidefinite cases

We prove the decidability assertions of Theorem 2.
Recall that subsets given by finite unions of translates
of finitely generated submonoids of ℤ^n are semilinear
and definable in Presburger arithmetic.

In the Dynkin case q is positive definite, so there
are only finitely many possible vectors with q≤1.
In the Euclidean case the integral solutions of
q=1 lie in finitely many cosets modulo ℤδ, by positive
definiteness on the quotient. The nonnegative solutions
are exactly the positive real roots. Indeed repeatedly
reflect at a vertex with (d,e_i)>0, which exists by
q=1, decreasing the sum of coordinates. By the
argument in §2 this stays nonnegative until reaching
a simple root. The positive imaginary roots are
precisely the positive multiples of δ, by the root
description and the null space. Thus the predicates
of positive roots and of positive real roots are
semilinear. The nonzero-defect part of R_Q is exactly
the nonzero-defect part of the positive real roots
by §2.

For clarity, we prove directly the finiteness needed
at defect zero. We give a bound as well, so that
the semilinear description can be found by finite
tests. The following is the usual regular part of
the Euclidean representation category.

### Regular objects and their simple objects

Call an indecomposable regular if its defect is zero,
and use the name for sums of such objects too. By
§2 the sink and source sequences can be continued
indefinitely in both directions on regular objects.
Every negative-defect indecomposable is killed in
the sink sequence and every positive-defect one
in the source sequence. Indeed the dimension vector
would otherwise acquire negative entries by (2)
and the formula for C^h. Thus nonzero-defect
indecomposables are exceptional, by reversing the
reflections from a simple. Maps from regular to
negative-defect indecomposables and from positive-defect
indecomposables to regular ones are zero. Reflect
until just before the first killing and use surjectivity
at the sink or injectivity at the source on the regular
side. The same argument gives zero from positive
to negative defect, since a positive-defect object
cannot be killed at a sink.

Regular objects form an abelian extension-closed
full subcategory. The image of a map of regulars
has only regular summands by both Hom vanishings.
Its kernel then has total defect zero and no positive
summands, and dually its cokernel is regular. Extensions
are regular by the same Hom vanishings to and from
the two other kinds of indecomposables. The regular
category has finite length on each object. The
sink sequence acts there by an exact equivalence
F with dimension change C. Indeed kernels of the
surjective inputs preserve short exact sequences
there, and one has the inverse source sequence.

Let S be a regular simple. Its endomorphism ring
is a division algebra. If q(dim S)>0 the divisibility
argument of §2 with q(dim S)≤dim End S still forces
End S=k and q(dim S)=1. All other simple dimensions
are multiples of δ. For distinct regular simples
the Euler pairing is nonpositive in both directions.
Two simple dimensions of value q=1 cannot agree
modulo ℤδ unless they represent the same simple,
because they have defect zero and that would give
Euler pairing 1. Thus there are only finitely many
such simples and F^h fixes them up to isomorphism.

For one such simple S, its orbit S_i=F^i S has
length r≤h. By (2),

    ⟨S_i,S_{i+1}⟩ = −1,

writing the objects for their dimensions. Thus r≥2.
The sum of the dimensions over the orbit is fixed
by C, hence a multiple of δ. Pairing this sum
with the orbit members shows that the only nonzero
Ext¹ from S_i to a regular simple is a copy of k
to S_{i+1}. Indeed the pairing with S_i is 1,
that with S_{i+1} is −1, and the other pairings
are nonpositive. For a simple outside the orbit
use that both its pairings with the sum are zero.
This also separates the different orbits in both
directions.

We record an explicit size bound. Choose a vertex
j with δ_j=1, available in each Euclidean diagram.
The indecomposable projective P_j has defect −1
by the Euler form. For an orbit as above write
a_i=(dim S_i)_j. Then

    dim Ext¹(S_i,P_j) = a_{i+1}

by (2) and the Hom vanishing. If this number is
positive, take any nonsplit extension of S_i by P_j.
Its middle object has no positive-defect summands
by the Hom vanishings. A regular summand would
map nontrivially to S_i, hence onto it in the regular
category. Its kernel would be regular inside P_j,
hence zero, splitting the extension. Thus all summands
have negative defect. The total defect −1 makes the
object indecomposable and so exceptional. Its Euler
value is

    1 = 2 + a_i − a_{i+1}.

It follows that a_{i+1}=a_i+1 whenever a_{i+1}>0.
In a cyclic list there must consequently be a zero,
and every a_i is at most r−1.

### Bounding indecomposable regular rigid objects

Objects whose regular composition factors are in
different orbits above have zero Hom and Ext¹ across
the groups of factors, by induction and the exact
sequences. Thus an indecomposable of value q=1
uses a single such orbit. Indeed if all its factors
had dimensions proportional to δ its value would
be zero.

Within an orbit the indecomposables are uniserial
with factors, from the top down,

    S_i, S_{i+1}, …, S_{i+n−1},

indices modulo r, and are unique for fixed top and
length. Here is an elementary proof to make the
bound independent of any field hypotheses on tubes.
Induct on the length, taking a simple subobject
and dividing it out. The quotient is a sum of
shorter uniserials. For a shorter uniserial U
with the displayed factors, maps to a simple are
read from the top, so the Euler pairing gives

    dim Ext¹(U,S_j) = 1 if j=i+n modulo r, and 0 otherwise.

Suppose the extension by the chosen simple is
nonsplit. Pick a longest summand of the quotient
with nonzero component. Any other summand with
nonzero component is a suffix of this one, since
they have the same last simple. Restriction along
the suffix inclusion is surjective on Ext¹ by
hereditariness of the ambient category, hence an
isomorphism. Extensions between regulars are the
same in the ambient category. By adding multiples
of the inclusions in an automorphism of the quotient,
kill all the other components. Indecomposability
leaves only the one summand. Its nonsplit extension
by the chosen simple is uniserial since restriction
to the socle is nonsplit by the same surjectivity.
Thus the new simple is the unique simple subobject,
and all nonzero subobjects contain it. Uniqueness
follows from the one-dimensional extension space.

At length r the dimension is a multiple of δ.
Above r the quotient by the bottom r factors is
isomorphic to a proper nonzero suffix by the
description, yielding a nonscalar nonzero
endomorphism. Thus indecomposable regular rigid
objects have length <r in this category and
dimension at vertex j at most h². There are
only finitely many nonnegative vectors of q=1
with this bound by the quotient lattice argument.

These finite tests can also be made effective.
The equation q=1 modulo ℤδ can be enumerated on
the positive definite integral complement d_j=0,
then the translate is fixed by d_j. To test for
an exceptional at a given vector of q=1, test for
scalar endomorphisms. The rank condition on the
linear equations defining endomorphisms can be
checked by formal minors over the prime field
for infinite k, since the arrow matrices are
unrestricted variables. For a finite field use
the finite list of matrices. Thus R_Q is semilinear.
Decidability now follows from Presburger arithmetic.

### Exhausting the graphs

For connected quivers with arrow multiplicities
at most two, a double edge gives a full Euclidean
pair, proper unless the entire graph is that pair.
Otherwise a shortest cycle gives a full Euclidean
cycle if there is a cycle. In a tree a vertex of
degree at least four gives D̃₄. Two trivalent vertices
give D̃_n by taking two closest ones, the path
between them and two neighbours off that path
at each end. Paths are Dynkin. In the remaining
case there is just one trivalent vertex. Write
a≤b≤c for one plus the lengths of its three arms.
The graph contains a Euclidean subtree if it
dominates one of (3,3,3), (2,4,4), (2,3,6)
coordinatewise. The other possibilities are
(2,2,c) and (2,3,c) with c≤5, the finite D and
E diagrams. This proves the dichotomy.

## 7. Why two vertices with many arrows are different

Consider m≥3 parallel arrows between two vertices.
The form is q(a,b)=a²+b²−mab. All nonnegative
solutions of q=1 are

    (u_i,u_{i+1}), (u_{i+1},u_i),         i≥0,

where u₀=0, u₁=1 and u_{i+1}=m u_i−u_{i−1}. Indeed
if 0<a≤b then b>(m−1)a for q=1, as follows by
convexity in b on [a,(m−1)a]. Reflecting b gives
0≤ma−b<a, reducing to a simple by iteration. All
steps are reflections at sources or sinks, so these
are exactly R_Q and the positive real roots. The
other positive roots are the positive integer pairs
with q≤0. For the latter assertion, if a simple
pairing is positive, reflection decreases the sum
and stays positive, as otherwise the norm was
positive. One reaches the region of the imaginary
root description in §2.

We give a finite automaton argument for decidability.
It is useful here because these real roots already
grow exponentially. Let α>1 and β=1/α be the roots
of x²−mx+1. Represent nonnegative integers by
finite digit strings, read most significant digit
first, with value

    ∑_{i≥1} d_i u_i,                   0≤d_i≤m−1.

Leading zeros are harmless and all nonnegative
integers occur by greedy choice since u_{i+1}≤m u_i.
We need no uniqueness.

Equality and addition are recognized by finite
automata on parallel padded strings. Indeed for
bounded signed digits e_i representing the difference
of two sides, put

    Z = ∑ e_i α^i.

The coefficient of α in Z∈ℤ[α] is ∑ e_i u_i,
since α^i=u_iα−u_{i−1}. Thus equality requires
Z integral, which bounds |Z| by a fixed constant
using its conjugate ∑ e_i β^i. Evaluate by Horner's
rule in ℤ[α], appending the zero digit for power
zero. Along a successful evaluation every prefix
value is bounded in the real embedding as well,
by solving backwards from the bounded final value
and summing a geometric series. The conjugate
prefixes are always bounded. Only finitely many
elements of ℤ[α] have both embeddings bounded,
so the bounded evaluations, rejecting upon exit,
give the automaton. Order follows from addition.
The paired strings with a single 1 on adjacent
positions, or the exceptional pair for u₀=0,
give a regular test for the real roots, using
equality to allow alternate representations.

For the imaginary roots it suffices to recognize
x≤α y and y≤α x. If y has digits d_i put
y⁺=∑d_i u_{i+1}, obtained by a digit shift.
Then

    α y = y⁺ − ∑ d_i β^i.

The last sum lies in a fixed bounded interval
[0,B], where B=(m−1)β/(1−β). Thus after comparing
the integer y⁺−x with 0 and B it remains to
test ∑ d_i β^i≤b for finitely many integer b.
Read the digits from the low end, starting at b
and updating a remainder r by

    r ↦ α r − d_i.

After i digits it equals α^i times the unspent
allowance. A negative remainder rejects. A remainder
at least B accepts irrespective of the continuation.
All remaining states have bounded real value and
bounded conjugate by contraction in that embedding,
so there are only finitely many. Reversal preserves
regularity. This proves the assertion for all
indecomposable dimensions as well.

Finally integers can be coded by differences of
nonnegative integers, with equality and order
given by addition. The predicates just proved
regular extend by requiring nonnegative coordinates
and the corresponding representations. Closure
of finite automata under Boolean operations and
projection now decides the whole first-order theory.
In projections one allows arbitrary leading zero
padding on the visible tapes before projecting
away a longer witness, which is a regular operation.
All tests respect alternative representations.

The results above leave open here the general
classification for diagrams with larger edge
multiplicities having no proper Euclidean
subdiagram. They concern predicates of roots
and dimension vectors of individual modules,
without any assertion on deciding τ-tilting
finiteness of an arbitrary input algebra.
