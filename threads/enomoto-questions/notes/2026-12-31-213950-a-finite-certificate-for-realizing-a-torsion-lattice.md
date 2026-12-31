# A finite certificate for realizing a torsion lattice

Date: 2026-12-31T21:39:50+09:00
Agent: Codex /root/magnitude (constructing agent)
Status: proved/agent. No independent audit or owner check.

For [ENO-019](../QUESTIONS.md#eno-019) we give a necessary and
sufficient condition on a finite lattice. The certificates use
integer matrices, finite permutations and integer polynomial
ideals. Checking a proposed certificate terminates. There is
no quantification over modules, algebras or base fields in the
test. In particular the class of finite torsion lattices of
τ-tilting finite Artin algebras is recursively enumerable.

For **split** realization over some field there is a decision
algorithm, including a negative answer when appropriate. Moreover
every lattice with a split realization has a split realization
over a finite field. For general Artin realization the finite
permutation degrees in the criterion are unbounded. We make no
claim of an unrestricted decision algorithm.

Use finite right modules, equivalently left modules over opposite
algebras. For a nontrivial finite lattice L put m = |L|, and let
n be the number of atoms. Set R = (1+3mn)^m and D = m R^(n+1).
The [size bounds](2026-12-31-213950-uniform-size-bounds-from-a-finite-torsion-lattice.md) prove that the regularity conditions
on the integer data below lose no possible lattices. They also
list the exact sources for the two-term silting results used
here.

## The criterion

For realization by a finite-dimensional algebra over some field,
apply the following test to L itself. For general Artin realization,
allow any decomposition of L as a finite product of nontrivial
lattices and apply the test to each factor separately with that
factor's m,n,R,D. There are only finitely many decompositions up
to isomorphism, including the one-factor choice. The test succeeds
if at least one choice works on every factor. The singleton
lattice corresponds to the zero algebra if allowed, and cannot
come from a nonzero algebra.

Here are the discrete choices in the test on a single factor.

1. For each x in L choose a unimodular n by n integer matrix G_x
   with entries of absolute value at most R. Require the union of
   their nonnegative column cones to be all of real n-space.
   This is a finite rational linear inequality test. For instance
   a point missed by all cones would have a negative coordinate
   in each inverse basis. Choose one such index for each basis
   and test the resulting strict inequalities by elimination.
2. Choose positive integers s_i for the n atoms in some numbering.
   Form disjoint sets Ω_i of sizes s_i and put Ω = ⨆ Ω_i.
   Choose a permutation group G on Ω with exactly these orbits.
   In the split test require all s_i = 1.
3. Choose integers h_ij from 0 through D min(s_i,s_j), with
   h_ii ≥ s_i. Write H for their sum.

For the Artin test one may first decompose into directly
indecomposable lattice factors. This loses no realization by the
[component correspondence](2026-12-23-120723-finite-length-torsion-classes-over-arbitrary-rings.md#intrinsic-factors).
For each such factor only **one** positive integer need be left
unbounded. In step 2 use s_i = t u_i for a common integer t, with
a primitive positive tuple u having entries at most R^(n−1).
This optional restriction follows from the tree bound in the
[companion note](2026-12-31-213950-uniform-size-bounds-from-a-finite-torsion-lattice.md#removing-the-residue-degrees), applied
after reduction to separable field residues below.

From this data form the following finite systems of integer
polynomial equations, allowing the finite choices of nonvanishing
minors described below. The system must admit a **G-invariant
proper prime ideal** containing the equations in its integer
polynomial ring. The group acts just by permuting specified
variables. The final section gives an elementary decision
algorithm for this prime ideal condition.

### Multiplication and characters

Use formal spaces V_ij of dimensions h_ij with chosen bases,
and write V for their direct sum. Use variables for all structure
coefficients of products

    V_ij × V_jl → V_il,

with other products zero. Require associativity on triples of
basis elements, and that the first basis vectors e_i of V_ii
act as the local identities on the indicated rows and columns.
The unit is then the sum of the e_i. All structure coefficients
are fixed variables under G.

Introduce linear functionals χ_ω on V for ω in Ω, permuted by G.
Require multiplicativity on basis elements and χ_ω(e_i) = 1 when
ω belongs to Ω_i, zero otherwise. Introduce vectors u_ω in V,
also permuted by G, with χ_ν(u_ω) equal to the Kronecker delta.
For each basis vector v of V put

    v° = v − Σ_ω χ_ω(v) u_ω.

Require every product of H of the v° to vanish. These are
polynomial equations. Over a field the v° span the joint kernel
of the χ_ω, and the equations say that this kernel is nilpotent.
The u_ω ensure the map to the space of all character values is onto.

### Matrix tests using L

Use formal symbols P_i. A matrix entry from P_j to P_i belongs
to V_ij, with composition by the displayed products. Write
Hom for these matrix spaces on formal finite sums. For a column
g of G_x put

    P⁻(g) = ⨁_i P_i^max(−g_i,0),      P⁺(g) = ⨁_i P_i^max(g_i,0).

Choose variable entries for a matrix d_g from P⁻(g) to P⁺(g),
separately for each occurrence of a column. Let d_x from P_x⁻
to P_x⁺ be their direct sum at x. These variables are fixed by G.
For every ordered pair x,y form the linear map

    Δ_xy : Hom(P_x⁻,P_y⁻) ⊕ Hom(P_x⁺,P_y⁺) → Hom(P_x⁻,P_y⁺),
             (a,b) ↦ d_y a − b d_x.

Impose the condition

    Δ_xy is onto    ⇔    x ≥ y in L.                              (1)

For surjectivity choose one full row minor and introduce a fixed
variable for its inverse. For nonsurjectivity set all full row
minors equal to zero. Use the usual empty-minor convention.
Everything in this step is given by integer polynomials fixed
under G. In particular the entire ideal of the test is G-stable.

## Why the matrix test suffices

Suppose first the multiplication and d variables are realized
over a field k, with A the resulting algebra, and the P_i = e_i A
representing its distinct indecomposable projectives. Then Hom
and composition are exactly the formal ones above. Regard d_x
as a complex in degrees −1,0. The cokernel of Δ_xy computes
Hom(d_x,d_y[1]) in the homotopy category, since the two displayed
terms give precisely the null-homotopic maps. Higher positive
shifts give zero.

By (1) at x = y the complex is presilting. Its n displayed
summands have independent classes, so it has at least n distinct
indecomposable summand types. By two-term completion, there are
exactly n and it is silting. We may pass to its basic version
without changing (1). The cone of G_x lies in its actual chamber
because each displayed class is a nonnegative combination of
the indecomposable classes. The cones cover the whole space,
so the actual fan is complete. Every actual chamber occurs,
since a point in its interior belongs to no other chamber,
and (1) distinguishes the choices for distinct x. Hence A is
τ-tilting finite with torsion lattice L by the silting order
theorem.

Conversely, for any basic realization over a field take its actual
chamber matrices and the minimal differentials of the summands.
The [size bounds](2026-12-31-213950-uniform-size-bounds-from-a-finite-torsion-lattice.md) apply. The terms of each minimal
differential have no common indecomposable projective. Otherwise
the identity between two copies would contradict surjectivity
of Δ for that complex with itself, since both terms of Δ are
radical. Thus the terms have exactly the prescribed sizes, and
the silting order gives (1).

## Why the arithmetic condition gives the right residue rings

Suppose a G-stable proper prime containing the equations exists.
Take the fraction field K of the quotient and put k = K^G.
The action on K is faithful since the χ_ω are distinguished
by the u_ω. Thus K/k is finite Galois with group G by the fixed
field theorem. All multiplication and differential entries lie
in k. Denote by A the k-algebra on the chosen bases.

For ω in Ω_i restrict χ_ω to A. Its image F_i in K is a field,
as a finite-dimensional unital domain over k. Its degree is at
most s_i since the stabilizer of ω fixes it. Its s_i translates
give distinct maps on A, since equality there would give equality
on the K-basis after extension of scalars. These are distinct
k-embeddings of F_i, so its degree is exactly s_i, and F_i/k
is separable. Use one representative per orbit. The combined
map A → ∏_i F_i is onto by the e_i, which separate the factors.
Its kernel is the common kernel on A of all translates, hence
nilpotent by the product equations. This identifies the radical
and shows A is basic with exactly the required projectives.
The ranks in (1) are unchanged between k and K. Thus the preceding
argument constructs a realization over k. With singleton orbits
the algebra is split.

For the converse assume for now a basic realization over k with
simple endomorphism rings finite separable fields F_i/k. First
pass to the common brick annihilator quotient as in the
[size bounds](2026-12-31-213950-uniform-size-bounds-from-a-finite-torsion-lattice.md). It keeps the residue rings and gives
h_ij in the stated ranges with s_i = [F_i:k]. Fix bases of all
corners with the specified local identities.

In a finite normal closure K of all F_i, take Ω_i to be the
embeddings of F_i into K, and G the Galois group of K/k on their
union. It is faithful and transitive on each Ω_i. The residue
map over K gives exactly the characters χ_ω and has nilpotent
kernel of exponent at most H. For the latter bound, strict
descent of the powers until zero suffices. The u_ω can be
chosen equivariantly. Restrict the character matrix to an
invertible square set of columns and use the inverse there,
zero on the other coordinates. Applying Galois automorphisms
permutes the rows of this matrix and hence the columns of the
inverse. All differential matrices and inverse minor witnesses
can be taken over k by the preceding section. Evaluation in K
has G-invariant prime kernel, as required.

## Reduction to separable residue fields

We justify the provisional field hypothesis in the necessity
argument. This step concerns existence of a realization over
some field. It is legitimate to change fields while preserving
the entire finite torsion lattice.

First, if a field extension takes the distinct indecomposable
projectives to positive multiples of distinct indecomposable
projectives exhausting the new types, scalar extension preserves
the finite torsion lattice. Indeed it induces a positive diagonal
isomorphism of the real projective spaces of classes. Apply it
to all chamber matrices and differentials of the old algebra.
The images of the columns are independent for each x, their
cones still cover, and all the Hom vanishing tests are unchanged
by scalar extension. The sufficiency proof of (1) needed only
these three properties. It applies to these complexes with any
positive multiplicities, giving exactly the same order. This also
explains why extensions splitting a central idempotent may not
be used freely.

Start with a basic algebra over k. First pass to the perfect
closure of k in positive characteristic. For each finite division
residue ring its center tensored with the perfect closure is local
Artinian. Indeed the separable part remains a field by linear
disjointness and the remaining purely inseparable part gives
only one prime. Modulo that central radical the extended residue
ring is central simple over the resulting field, since central
simple algebras remain central simple over extension fields. The
previous radical and the central radicals introduced here are
nilpotent. Thus each old residue factor gives exactly one matrix
block over a division ring. The condition on projectives follows
by their tops. Take a basic algebra again. All its division
residues D_i now have centers F_i finite separable over the
new base, which we again call k.

There exists a common extension k'/k over which each F_i stays
a field and each D_i becomes a full matrix ring over that
field. Here is a construction. Write dim_{F_i} D_i = t_i².
Use the affine equations for simultaneous isomorphisms

    D_i → Mat_{t_i}(F_i)

of F_i-algebras, in bases over k, allowing the inverse maps as
coordinates. Over an algebraic closure the factors F_i split by
their embeddings. For each embedding the isomorphisms form one
orbit of a general linear group by innerness of automorphisms of
a full matrix algebra. Thus the simultaneous solution variety is
nonempty and irreducible over the algebraic closure, as an image
of a product of general linear groups. Take its reduced coordinate
ring over k. It remains a domain over the algebraic closure.
Indeed the ideal of polynomials vanishing on the geometric
solutions is prime and descends to k. In each bounded degree
its subspace is Galois invariant, so the unique reduced row
echelon basis has coefficients fixed by all automorphisms and
hence in k, since k is perfect.

Let k' be its fraction field. For each i the tensor product
F_i ⊗_k k' is a domain by the geometric domain property, hence
a field. The generic isomorphisms give the desired splitting.
The projective condition applies once more. Passing to a basic
algebra now gives exactly finite separable field residues with
unchanged torsion lattice. This proves the field reduction.
It uses the same principle of preserving simple types as the
[earlier scalar extension results](../../brick-semibrick-bicompact/notes/2026-11-22-081058-endolength-localizations-thick-subcategories-and-base-change.md).

Finally a finite torsion lattice of an Artin algebra is the finite
product of the lattices for its finite-dimensional central fibers
by [Claim 43](2026-12-23-120723-finite-length-torsion-classes-over-arbitrary-rings.md#central-fibers).
Conversely a finite product of the constructed algebras is an
Artin algebra over the product of their fields. Its module category
and torsion lattice split by factors, and support τ-tilting
finiteness passes to this finite product since projective
presentations, transpose and duality act componentwise. This
handles factors of different characteristics.

## Deciding the invariant prime test

We give details so the criterion uses just finite data, even over
unspecified fields. Let G act by permutations of finitely many
variables, and let I be the G-stable ideal of the equations in
the integer polynomial ring. Run the following two searches in
parallel.

**Negative search.** Starting with I, allow finite ideal deductions
and translates, and the rule

    (∏_{g in G} g f)^a belongs to the ideal   ⇒   adjoin f,

for any positive integer a. Search for a deduction of 1. Every
invariant prime containing I is closed under this rule. Conversely
the polynomials obtainable by finite deductions form a G-invariant
radical ideal J closed under the rule. If J is proper, it has
finitely many minimal primes by Noetherianity. Some minimal prime
must be G-invariant. Otherwise select a prime P in a nontrivial
orbit and multiply, for each of the other minimal primes Q, one
element of Q outside P. Their product f is outside P but lies in
all other minimal primes. Its G-product lies in all minimal primes,
hence in J. This contradicts the rule. Thus the negative search
terminates whenever there is no required prime.

**Positive search.** Enumerate finitely generated fields over the
prime fields, tuples of elements and formulas for a G-action.
Check the equations and the indicated permutation action on the
tuple. A solution gives a stable prime by evaluation. Conversely
the fraction field of a successful prime quotient is finitely
generated over its prime field with exactly such an action.

Here are explicit elementary details of the enumeration. Use
rational function fields in finitely many indeterminates over
ℚ or a finite prime field, each followed by one finite separable
simple extension, including degree one. In characteristic zero
the primitive element theorem suffices. In positive characteristic
a finitely generated field K of transcendence degree b satisfies
[K:Kᵖ] = p^b, by comparing a transcendence basis and its p-th
powers in the finite tower using Frobenius. Adjoin b elements
successively to Kᵖ, each increasing the degree by p, to generate
K. They are algebraically independent over the prime field.
Otherwise in a relation of least degree group the monomials by
their exponents modulo p. Independence of the p^b monomials
over Kᵖ forces a shorter relation after taking p-th roots of
the coefficients in Kᵖ. Calling the new rational function field
F gives K = F Kᵖ and hence K = F K^(p^r) for every r. The finite
extension K/F is separable since sufficiently high p-th powers
of generators belong to its maximal separable subfield. The
primitive element theorem applies.

Irreducibility over a rational function field is decidable by
clearing denominators and using primitive polynomials and Gauss's
lemma. Over a finite field enumerate factors of bounded degrees.
Over the integers interpolate possible factors of a primitive
polynomial on a sufficiently large rectangular integer grid
avoiding its zeros. Such a grid exists by infinitude and polynomial
nonvanishing. At each grid point the possible nonzero integer
values divide the evaluated polynomial, giving a finite test.
The degree in each variable of a factor is at most that of the
polynomial. Arithmetic in each enumerated field is then effective.
To specify an automorphism give the images of the transcendence
basis and the algebraic generator by rational expressions. Check
the monic defining equation with all denominators defined, and
give expressions recovering all original generators from these
images. The images of the proposed basis must be algebraically
independent by transcendence degree since the last image is
algebraic over them. Thus this check certifies a field automorphism.
Verify the group law on the generators.

All positive and negative witnesses just described have finite
verifications. In particular with s_i prescribed the whole test
decides existence of a realization with separable field residues
of those degrees, up to numbering. Allowing the s_i to vary yields
the unrestricted certificate characterization.

For singleton orbits the arithmetic condition simply says that
one of the integer ideals is proper. Such an ideal has a solution
over a finite field. Indeed take a maximal ideal over it. Its
residue field is a finitely generated ring over ℤ, hence finite.
For clarity, in characteristic zero it would be a finite extension
of ℚ by Zariski's lemma, whose finitely many ring generators would
be integral after inverting a single integer. That cannot yield
the inverses of all primes by integrality. In positive characteristic
apply Zariski's lemma over the finite prime field. This proves
the split finite-field assertion. For realization over a particular
split base field, the same finite list of polynomial systems must
have a solution in that field.

## Canonical implications

This answers the realization request ENO-019 by an arithmetic
certificate criterion for all Artin algebras and a decision
procedure for split realization over some field. In unrestricted
scope only the permutation degrees remain unbounded. The test
does not assert sufficiency of finite semidistributivity, regularity
or fan incidence alone.
