# Undecidability for short commutative local rings and cubic Jacobian algebras

Date: 2027-01-01T09:23:02+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. Results

Work over any field k. Use the commutative algebra C
and module P constructed in
[Simple summands of syzygies over one commutative ring of length nine](2027-01-01-092041-simple-summands-of-syzygies-over-one-commutative-ring-of-length-nine.md),
proved/agent. Form the commutative local rings

    R=C⋉P,             G=R⋉R^*.

The two added modules are square-zero ideals. Shift P
to put its top in degree one in R and grade (R_i)^*
in degree 3−i in G. Write

    g=4+v,       r=4+u,       h=g+r,

where v,u are the top and radical dimensions of P.
These are **quadratic** standard graded algebras with
Hilbert functions (1,g,r) and (1,h,h,1), respectively.
G is Gorenstein. All coefficients in their multiplication
tables are integral affine-linear in the parameters.
The quadratic dual G^! is the ordinary Jacobian algebra
of an integral affine family of homogeneous cubic
potentials on a quiver with one vertex and h loops.

The construction works for any computable enumeration
of finite lists of integral polynomials. Let d_n record
the vanishing of a list at its assigned index as in the
cited note, and put F(z)=∑ d_n zⁿ. Thus F=0 means
there are no matches, and F is a polynomial exactly
for finitely many matches. For A=R,G write

    E_A=Ext_A^*(k,k),       A^!=its diagonal subalgebra,

where the diagonal consists of classes of internal
degree equal to cohomological degree. The usual
quadratic-dual identification is recalled below.
Write H_B(z) for the dimension series of a graded
algebra B. Then for **both** rings

    1/H_{E_A}(z) = H_A(−z) − z(1+z) F(z),
    1/H_{A^!}(z) = H_A(−z) − z² F(z).                                (1)

The following tests all have the indicated completeness
even restricted to the constructed families.

* Koszulness of A, generation of E_A in degree one,
  and Koszulness of A^! are each equivalent to F=0.
  So are ordinary global dimension two for R^! or
  E_R and the **3-Calabi–Yau property of G^!**.
  These are Π⁰₁-complete.
* Finite generation and finite presentation of E_A,
  and homological smoothness of either E_A or A^!,
  are each equivalent to F being a polynomial.
  These are Σ⁰₂-complete.
* Rationality, algebraicity and D-finiteness of either
  integer series in (1) are Σ⁰₂-complete, also equivalent
  to F being a polynomial. So are rationality and
  algebraicity after reduction modulo any prime.
  The same equivalence holds for **algebraicity of
  the exponential growth rate** of each series, in
  particular for algebraicity of the curvature of
  the residue field of A. The latter completeness
  is on the promised families.
* R^! and E_R have ordinary global dimension two or
  three, and G^! and E_G always have global dimension
  **three**, whether or not smooth.

We use ordinary uncompleted algebras, and for the
Calabi–Yau condition use homological smoothness and
the untwisted bimodule duality in dimension three,
forgetting the internal grading. All the quadratic
duals are given by explicit finite homogeneous
presentations.

The decision inputs have prime-field coefficients.
The reductions are simultaneous in all characteristics.
In characteristic zero one fixed affine line and its
nonnegative integer points suffice, so all numbers
of variables and relations and the two local Hilbert
functions can be held constant. Alternatively take
**single integral tables and an integral cubic potential**
with only the prime of reduction as input. All the
same completeness results hold, and the characteristic-
zero data can be required to have F=0. In particular
a 3-Calabi–Yau cubic Jacobian algebra in characteristic
zero can have an undecidable set of primes of
3-Calabi–Yau reduction of the given presentation.

For earlier results see Anick, *Diophantine equations,
Hilbert series, and undecidable spaces*, Ann. of Math.
122 (1985), 87–112, Theorems 3.1–3.2 on pp. 100–101.
In particular those pages give characteristic-zero
undecidability results involving prescribed Poincaré
series and degree-one generation for short commutative
rings. See the [earlier noncommutative construction, §1](2027-01-01-091148-undecidable-yoneda-generation-and-rationality-on-quadratic-algebras-with-radical-cube-zero.md#1-results)
for the source check. The arguments here do not rely
on those results.


## 2. The first extension

Write D=E_C. We use §§2–4 of the length-nine note,
including the normal form there for the Yoneda algebra
of a trivial extension. In the notation of that proof

    N_C(P)=Ext_C^*(P,k)=Q⊕K,
    K=⨁_{n:d_n=1} D⟨n⟩,

and Q has minimal right D-resolution

    0 → K⟨1⟩ → D^u⟨1⟩ → D^v → Q → 0.                                 (2)

The shifts ⟨a⟩ raise cohomological degree by a.
For P before raising its generator degree in R, Q
lies on the diagonal and K one internal degree above.
Thus multiplication gives vector space isomorphisms
and left D-free decompositions

    E_R = D ⊗ T(Σ(Q⊕K)),           R^! = D ⊗ T(Σ Q),                   (3)

where Σ raises cohomological degree by one. The shift
of P in R raises the internal labels by one, so the
Σ Q term remains diagonal and Σ K still lies one
above it. This proves (1) for R, using
H_D(z)=1/(1−2z)² and (2).

For a standard graded augmented algebra, the diagonal
Ext algebra is generated in degree one and is the
quadratic dual. In the normalized bar complex, chains
of degree n and internal label n have all entries in
degree one, and no boundaries reach them. The different
products of adjacent entries lie in summands with
different degree patterns. Thus the cycles are the
intersection of all subspaces putting a quadratic
relation in one adjacent pair. Dualizing, with the
bar diagonal, gives the tensor algebra on the dual
letters modulo the orthogonal quadratic relations.
Also the algebra is quadratic if Ext² has only label
two. Indeed the minimal relations are the generators
of the kernel at the first free map to the augmentation
ideal. Equivalently they are the defining ideal in
the free algebra modulo its products on either side
with positive words. Lifting a basis generates the
ideal by induction on degree. These statements also
follow from [the graded calculation, §5](2027-01-01-091148-undecidable-yoneda-generation-and-rationality-on-quadratic-algebras-with-radical-cube-zero.md#5-graded-facts-and-decision-upper-bounds).

R has its asserted grading and Hilbert function as P
is generated by its top. All d_n have n≥2, so (3)
gives only diagonal classes in degree two. This proves
quadraticity of R. Its socle is exactly R₂. Indeed C
has socle C₂ and P has socle its radical. A degree-one
socle element would have its C-component killed by
C₁ and then also its P-component killed by C₁, forcing
both to vanish. In particular R^* graded by assigning
degree 2−i to (R_i)^* is generated in degree zero.


## 3. The second extension and its dualizing module

In this section use the last grading on R^*, before
the additional shift by one as an ideal of G. Duality
gives an exact sequence of graded R-modules

    0 → C^∨ → R^* → P^∨ → 0,                                        (4)

where both outside terms are inflated along R→C and
their tops are in degree zero. Thus C^∨ has homogeneous
components (C_{2−i})^* in degree i and P^∨ is the
similarly shifted dual of P with top of dimension u.

Both outside terms are linear over C by §§3–4 of the
length-nine note. Their Ext modules over D have the
following minimal resolutions.

    0 → D⟨2⟩ → D⁴⟨1⟩ → D⁴ → N_C(C^∨) → 0,
    0 →         D^v⟨1⟩ → D^u → N_C(P^∨) → 0.                          (5)

The second uses the injectivity for the dual in §4
there. For the first, over each two-generator square-zero
factor the shifted dual has top of dimension two and
radical of dimension one. The connecting column over
the free algebra on its two letters has these letters
as entries and is injective. This gives the length-one
resolution with ranks two and one. Tensor the two
resolutions, with the graded tensor signs. This
computes the first module since the tensor product
of minimal resolutions over the two square-zero rings
computes Ext and splicing takes the graded tensor
product. One can see the product directly by tensoring
the comparison maps of the two resolutions with the
usual chain signs.

By (4) of the length-nine note,

    N_R(C^∨) = N_C(C^∨) ⊗_D E_R,
    N_R(P^∨) = N_C(P^∨) ⊗_D E_R.

These are generated in degree zero, and induction
preserves the exactness and minimality of (5) by
left freeness. The connecting map from N_R(C^∨)
to N_R(P^∨) raising cohomological degree by one
is zero. Indeed label zero cannot occur in positive
degree for a module generated in degree zero. Hence
the connecting map is zero on generators, and it
commutes with splicing. It follows that

    0 → N_R(P^∨) → N_R(R^*) → N_R(C^∨) → 0                             (6)

is exact. The same is true for the diagonal parts
in (6), and on the outside the latter parts are
induced from (5) along D⊆R^! by (3). In particular
N_R(R^*) is generated in degree zero over E_R.
It has a linear resolution over E_R with ranks

    r,       g,       1                                               (7)

in degrees 0,1,2. The diagonal part has the identical
ranks over R^!. For example take the exact sequences
of Tor with k in (6). The outer groups are linear by
(5), so the connecting maps, which preserve the
internal module grading here given by cohomological
degree and lower the Tor degree, all vanish.

Consequently

    H_{N_R(R^*)}(z) = (r−g z+z²) H_{E_R}(z),

and the same formula with the diagonal part and R^!
in place of the two full modules. Now give R^* its
degree-one shift in G. The normal form of the
length-nine note applied over R proves (1) for G.
All classes in E_G of degree two are diagonal, by
degree-zero generation of N_R(R^*) and the corresponding
statement for E_R. Thus G too is quadratic. The
multiplication pairing through the trace
(a,φ)↦φ(1) is perfect symmetric, of degree three.
This proves the Gorenstein assertion and the Hilbert
function follows by construction. The entries of
both multiplication tables are obtained from the
original module actions and their transposes.



## 4. Augmentation Tor and global dimension

Consider either of the two extensions in the proof,
using the full Ext algebra or its diagonal. Use
the normal form

    B = A ⊗ T(W)

with the base algebra A and suspended module W.
The number of W letters is an additional grading
on B. For this calculation one has an isomorphism
of graded vector spaces

    Tor_i^B(k,k) ≅ Tor_i^A(k,k) ⊕ Tor_{i−1}^A(W,k)                     (8)

with the last term zero for i=0. The right A-action
on W in (8) is the suspended action on the indicated
Ext module.

We justify (8) including the action when A is not
generated in degree one. Multiplication identifies

    0 → B⊗W → B → A → 0

as a free left resolution by the last W letter in
the normal form. Transport the right A-action on
the multiplication kernel through the first map.
For homogeneous w∈W and a∈A the product w a has
the form

    w a = w ▷ a    modulo A₊ ⊗ W,

where A₊ is the positive ideal. For degree-one a
this is the interchange formula in the length-nine
note. In general use its proof and the primitive
coproduct on the base cobar complex O. At chain level

    w a = ∑ (−1)^{|w| |a₁|} a₁ (w ▷ a₂),       Δa=∑ a₁⊗a₂.

This follows on a letter from the definition of ▷,
then on words by induction using the graded tensor
signs. It descends to cohomology by the chain
coproduct and Künneth, proving the claim since the
only component with first degree zero is 1⊗a.
For the diagonal version all terms remain diagonal
by additivity of labels and their lower bounds.
Hence tensoring the resolution with k on the left
gives k and W with zero differential as right
A-modules. Taking derived tensor over A with k
gives (8) by associativity. Equivalently the displayed
two-term resolution computes k⊗^L_B A with its
right action since its terms are left B-free.

The augmentation Tor of D has ranks 1,4,4 in degrees
0,1,2 on the diagonal. This follows by the graded
tensor product of the length-one resolutions over
the two free algebras. In positive Tor degrees,
applying (8) to the first extension with (2) gives
the following list of degrees and multiplicities.
An entry ⟨a⟩ denotes one copy of k in internal degree
a, here the grading by cohomological degree on the
Ext algebra. Put Z=⨁_{n:d_n=1} k⟨n⟩.

    B         Tor₁                  Tor₂          Tor₃
    R^!       k^g⟨1⟩                k^r⟨2⟩        Z⟨2⟩
    E_R       k^g⟨1⟩ ⊕ Z⟨1⟩         k^r⟨2⟩        Z⟨2⟩
    G^!       k^h⟨1⟩                k^h⟨2⟩        k⟨3⟩ ⊕ Z⟨2⟩
    E_G       k^h⟨1⟩ ⊕ Z⟨1⟩         k^h⟨2⟩        k⟨3⟩ ⊕ Z⟨2⟩

The last two rows use (8) a second time, with (7).
All higher groups vanish.

For these positively graded connected algebras, finite
in each degree, the last nonzero augmentation Tor
degree gives ordinary global dimension on both sides,
and finite total Tor is equivalent to homological
smoothness. Here is the argument to include algebras
with infinitely many generators. Construct a minimal
graded bimodule resolution of B, successively lifting
bases of the kernel modulo positive elements acting
on either side, starting from its lowest degree.
Reducing the resolution by k on both sides kills
all maps and computes Tor^B(k,k), since the resolution
splits over either side before reduction and remains
projective on the other side after one reduction.
Thus the groups in the table record all bimodule
generators. Tensoring the bimodule resolution with
any module gives the stated bound on ordinary projective
dimensions, and Tor gives equality. Finiteness of
the table in total dimension gives a finite resolution
by finitely generated projective bimodules. Conversely
a perfect bimodule diagonal gives finite total Tor
by derived reduction on both sides.

Finite-dimensional first Tor means finite algebra
generation, by lifting its homogeneous basis. Finite
second Tor also gives finite relations on these
generators by the defining-ideal description in §2,
valid for homogeneous generators of arbitrary positive
degrees. Ordinary finite generation gives finite
homogeneous generation by taking graded components.
This proves the generation, presentation and smoothness
criteria in §1. Equations (3) and (6) show Koszulness
of R and G exactly for F=0, since all new factors are
diagonal precisely in that case. Equivalently E_R
and E_G are generated in degree one. The table gives
the assertion on Koszulness of the two quadratic
duals directly since Z begins in degrees at least two.


## 5. The Jacobian algebra and bimodule duality

Let b_i be the indicated homogeneous basis of G₁,
consisting of the basis in C₁, the one in the top
of P and the one dual to the basis of R₂. Every
b_i squares to zero. Let z_i be the corresponding
dual letters and put

    t_{ijk} = tr(b_i b_j b_k),

using the degree-three trace of §3. This tensor is
symmetric and is zero on repeated indices. In the
ordinary free algebra modulo cyclic permutation
take the potential

    W = ∑_{i<j<k} t_{ijk} (z_i z_j z_k + z_i z_k z_j).

Its cyclic derivative by z_i is ∑_{j,k} t_{ijk} z_j z_k.
Since the pairing of G₁ with G₂ is perfect, these
derivatives are a basis of the image of the transpose
of multiplication G₁⊗G₁→G₂. This is exactly the
quadratic-relation space for G^!. Thus G^! is the
Jacobian algebra of W over every field. In each
nonzero cubic term one letter comes from the basis
dual to R₂ and two from the R₁ part of G₁. Its
coefficient is a multiplication coefficient for R,
so the potential has the stated affine dependence.
No division by an integer is needed.

Write B=G^!. If F=0 the table gives Koszulness of B.
We supply the bimodule duality proof to fix the
twist and cover small characteristics. Put
K_i=(G_i)^*, identified with the degree-i intersection
of quadratic relations for B in tensor powers of B₁
as in §2. Here the identification in all degrees
uses quadraticity of G. The bimodule Koszul complex
has terms

    P_i=B⊗K_i⊗B,                   0≤i≤3,

with differential d_i stripping the first letter and
multiplying on the left factor, plus (−1)^i times
stripping the last letter and multiplying on the
right factor. The adjacent compositions vanish from
the quadratic relations and cancellation of the two
end choices. Its augmentation is multiplication.
For exactness, first recall that the minimal left
resolution of k over a Koszul algebra is the one
stripping first letters. Inductively, the lowest
degree kernel at each stage is precisely the next
quadratic intersection and generates by linearity.
Now filter the bimodule complex in each total internal
degree by degree at least j on the rightmost B.
The associated graded uses this left resolution,
so it is exact in positive homological degrees.
The filtration is finite in each degree. Degree-zero
homology is B by the relations identifying the
multiplication by each letter on the two factors.

Dualize the complex into B^e, interchanging sides
to regard the result as a bimodule complex. The dual
terms are B⊗G_i⊗B. Under the identification evaluating
a⊗g⊗b on 1⊗c⊗1 as c(g) b⊗a^op, the dual map to
d_i sends a⊗g⊗b with g∈G_{i−1} to

    ∑_j ( a⊗b_j g⊗z_j b + (−1)^i a z_j⊗g b_j⊗b ).

The trace identifies G_{i−1} with K_{4−i}, and G_i
with K_{3−i}. Under these identifications multiplication
by b_j transposes to stripping the corresponding
letter. Since G is commutative the displayed map
is (−1)^i d_{4−i}. Thus, up to signs of individual
terms, the dual complex is the same resolution
reversed. This proves untwisted 3-Calabi–Yau duality.

If F has infinite support then B is not smooth.
Suppose F has finite nonempty support. If B were
3-Calabi–Yau, then Ext_B³(k,B) for the right simple
would have dimension one. Indeed for a finite
projective bimodule resolution P_•, dualizing
k⊗_B P_• as a right resolution identifies its dual
with the flipped bimodule dual of P_• tensored on
the right with k, by evaluation on free bimodules
and passage to summands. Bimodule duality gives
k in degree three. But a minimal right resolution
of k ends at degree three with rank 1+dim Z by the
table. Upon dualization the image into its last
term has positive entries, so the cokernel maps
onto a space of dimension 1+dim Z>1 by reduction
modulo the positive ideal. This contradiction proves
the criterion.


## 6. Curvature

For a series H=∑ a_j z^j in (1) let κ=limsup a_j^{1/j}.
For H=H_{E_A} this is the curvature of the residue
field. The radius ρ=1/κ satisfies 0<ρ≤1/2. Indeed
all four algebras contain D in the displayed normal
forms, and the dual bar construction over the
finite-dimensional A bounds the coefficients above
by an exponential.

Since the coefficients are nonnegative, ρ is a
singularity on the positive real axis. For a direct
argument, if H extended holomorphically there, its
Taylor coefficients at ρ would be the monotone
limits of the nonnegative derivative sums from below.
Evaluating that Taylor series slightly to the right
and interchanging nonnegative sums would yield
convergence of the original series past ρ. The right
sides of (1) are holomorphic in the open unit disk,
so the corresponding denominator vanishes at ρ.
For polynomial F this makes κ algebraic.

For infinite support, write a₁<a₂<⋯ for the nonzero
exponents of F in the following argument. At every
real algebraic α with 0<α<1 the value F(α) is
transcendental. Suppose otherwise and take one number
field containing α and F(α). Choose a positive integer
b clearing denominators to algebraic integers for
both numbers. Then

    b^{a_j+1} ( F(α) − ∑_{i≤j} α^{a_i} )

is a nonzero algebraic integer. Every conjugate has
absolute value at most exp(O(a_j)), but the chosen
embedding has absolute value at most

    b^{a_j+1} α^{a_{j+1}}/(1−α).

Since a_{j+1}/a_j→∞, the absolute norm tends to
zero, impossible for a nonzero integer. This proves
the assertion. Thus ρ cannot be algebraic, since
its equation from (1) would make F(ρ) algebraic
with a nonzero multiplier. This proves the curvature
and growth criterion.


## 7. Remaining decision claims

As in §6 of the length-nine note, infinite F has
the unit circle as a natural boundary and is
transcendental over the rational function field
over every coefficient field. Either formula (1)
transfers formal transcendence to H. For the integer
series a meromorphic continuation through an arc
of the circle would give one of F by taking the
reciprocal, after shrinking the arc if needed.
This proves non-D-finiteness too. Finite F gives
rationality in both formulas.

The tests in the theorem are therefore each exactly
the no-match or the finite-match condition, which
give the claimed lower and upper bounds on the
promised families by
[the free-kernel construction, §6](2027-01-01-091730-free-kernels-recording-arbitrary-computations-over-two-free-algebras.md#6-applications-over-the-fixed-d).
In particular one line in characteristic zero works
by printing t−j for each distinct element enumerated
in row j of a universal enumeration. For the single
integral examples instead print the constant p_j
for each such report, where p_j is prime number j
in a computable listing without repetition. Then
row j alone contributes in characteristic p_j, and
there are no matches in characteristic zero. The
modules in the length-nine note admit exactly the
same single integral specialization by primes.

Several upper bounds hold without a family promise.
For finite graded tables, Ext and its products in
each bidegree are computable by the bar construction.
Koszulness and degree-one generation are universal
tests. For finite generation quantify a generator
bound followed by the multiplication tests in each
degree. For finite presentation one can similarly
quantify bounds on homogeneous generator and relation
degrees and compare all degrees of the induced
presentation, using the finite Tor₂ characterization
in §4. On the finitely presented graded duals finite
total Tor and the vanishing above a given degree
are a bound followed by a universal test and a
universal test, respectively. The series tests use
the coefficient equations discussed in the length-nine
note. No upper bound for testing algebraicity of
arbitrary computable growth rates, or for arbitrary
ungraded presentations, is used here.
