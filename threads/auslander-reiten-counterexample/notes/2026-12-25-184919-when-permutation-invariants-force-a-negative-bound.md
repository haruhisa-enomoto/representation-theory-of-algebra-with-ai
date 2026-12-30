# When permutation invariants force a negative bound

Date: 2026-12-25T18:49:19+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let M be a finite left module over a finite-dimensional
algebra R over k. Put

    E=RHom_R(M,M),                I=RHom_R(M,R) ⊗ᴸ_R M.

Assume Extⁱ(M,R)=0 for i>h, h≥0. Thus Hⁱ I=0 above
h, and all its groups are finite-dimensional. Indeed
truncate the regular dual above h and use a projective
resolution in the tensor. Write top for the highest
nonzero cohomological degree, with top of an acyclic
complex equal to −∞.

Here are sufficient conditions for constructing ordinary
Auslander–Reiten (ARC) counterexamples from M. Assume

    H* E = k·1 ⊕ k·x,            |x|=1.                                 (1)

Each of the following conditions suffices.

* In characteristic zero, H^{2j} I=0 for all j≥0.
* Over any field, H⁰ I=0 and Hⁱ I=0 for i>1.

Previously [strict negativity](2026-12-25-172603-one-nakayama-test-suffices-for-a-module-with-one-first-self-extension.md) was sufficient.
The change is that odd positive classes can be present.
In particular for h=1 the second condition has just
one group to test. We make no assertion that these
hypotheses are necessary for ARC failure.

Section 1 gives a short characteristic-zero proof on
the original projective resolution. Sections 2–4 give
the general calculation, also for a pair of **different**
modules. The later argument in [the one Nakayama test](2026-12-25-172603-one-nakayama-test-suffices-for-a-module-with-one-first-self-extension.md#3-returning-to-the-self-extension)
and the [cube](2026-12-25-155402-a-cycle-of-complexes-for-a-one-sided-ext-calculation.md#3-the-bound-needed-by-the-cube)
then works unchanged. The repository results cited here
have status proved/agent.

## 1. The determinant inside a tensor power

Take m≥1 with m! invertible. Use the ordinary skew
group algebra and module

    A = R^{⊗m} ⋊ k𝔖_m,                U = M^{⊠m}.

A module has m commuting R-actions permuted by the
symmetric group. The module U has its natural permutation
action. Use P^{⊠m} for a resolution, where P resolves M
in nonpositive degrees. Its permutations use the signs
for complexes. It is projective termwise also over A.
Indeed one lifts a map across an epimorphism over the
tensor product and averages its translates.

By averaging on Hom complexes,

    Ext*_A(U,U) = ((H* E)^{⊗m})^{𝔖_m},
    H* I_A(U,U) = ((H* I)^{⊗m})^{𝔖_m}.                                  (2)

For the first line take maps to U. For the second take
maps between projective resolutions with finite support
in each degree. Termwise evaluation identifies this
subcomplex over R with Hom_R(P,R)⊗_R P using direct
sums on the diagonals. Therefore finite-support maps
on tensor powers are tensor products of those complexes,
including the permutation signs, since at any fixed
position there are only finitely many decompositions.
Finally Extⁱ_A(U,A)=0 for i>mh. Indeed restriction of A
to the tensor power is free, and taking invariants is
exact.

The invariants of graded tensors have one basis
element per multiset of homogeneous basis elements,
with no repetitions of odd elements. A repetition in
odd degree is killed by its transposition. Otherwise
take the signed sum over distinct placements, whose
coefficients are forced by any one of them. In positive
characteristic with m! invertible the same proof works,
including m=1.

In (1) only 1 and the sum of the m placements of x
survive. Equivalently the latter is the only nonzero
positive degree, of dimension one. Under the first
hypothesis on I put

    b = Σ_{i>0} (i+1) dim Hⁱ I.

In the second formula of (2) each nonnegative basis
element can occur at most once, and every other entry
costs at least one negative degree. Consequently

    top I_A(U,U) ≤ b−m.                                                   (3)

Conversely if any even nonnegative class exists,
repeating it gives a nonnegative class in every
such power. Thus over characteristic zero the parity
test is exact for making the second line of (2)
strictly negative.

For the line needed in the cube take any idempotent e
with l=dim eM>0, for instance e=1. Use a multiple m of l.
In consecutive blocks of l positions take the alternating
idempotents in the group algebra and multiply their
product by e^{⊗m}. These idempotents commute. The image
on U is the tensor product of m/l copies of

    Λ^l(eM),

so has dimension one. In particular both the line and
the estimates come from the same ordinary algebra.
Take m≥b+5, a multiple of l with m! invertible. This
is always possible in characteristic zero. The cube
with a=1, regular bound mh and syzygy indices n,n+2
for n≥3 max(mh,2) gives the claimed counterexample.
With I=0 one can instead take just m=l and apply
[the three exact diagrams](2026-12-25-181147-three-quiver-diagrams-and-one-nonsplit-extension.md#2-drawing-the-algebra-and-its-two-modules)
if the corresponding row vanishing is known, or
directly [the exterior algebra comparison](2026-12-25-182111-a-diagram-of-partial-injections-computes-the-maps-between-high-syzygies.md#6-producing-ordinary-counterexamples)
which requires no row hypothesis in this case.

## 2. A divided power for two different modules

Here m is unrestricted. Use Γᵐ V=(V^{⊗m})^{𝔖_m}
for vector spaces, and set

    G=R^m,         A_m=(Γᵐ End_R(G))ᵒᵖ,        U_M=Γᵐ Hom_R(G,M).

Take another finite module N. The two computations
from [the projective calculation](2026-12-25-132001-a-circle-supplies-its-own-line-over-any-field.md#2-the-resolution-calculation)
and [the bounded direction](2026-12-25-172603-one-nakayama-test-suffices-for-a-module-with-one-first-self-extension.md#2-the-general-estimate)
take the following form. Use the same notation I_R(M,N)
with N as second tensor factor and E_R(M,N)=RHom_R(M,N).
For a nonnegative cochain complex C let Γᵐ_c C mean
cosimplicial denormalization, then divided powers
degreewise, then normalization. Similarly write Γᵐ_s
on nonnegative **chain** complexes. The notation Φ_m
on a double complex in bidegrees (i,j), i,j≥0,
means cosimplicial in i and simplicial in j, with
the single divided power after both denormalizations,
then normalization in both directions and direct-sum
totalization in degree i−j.

For projective resolutions P,Q of M,N with finite
terms, placed with P_j in degree −j and similarly
for Q, put

    F=τ_{≤h} Hom_R(P,R),                   C^{i,j}=Fⁱ⊗_R Q_j.

Then

    E_{A_m}(U_M,U_N) ≃ Γᵐ_c E_R(M,N),
    I_{A_m}(U_M,U_N) ≃ Φ_m C,              Ext^{>mh}(U_M,A_m)=0.         (4)

Here E_R(M,N) may be given by maps from P to N.
For the second equation C has bounded first index
and Tot C computes I_R(M,N).

For clarity the proof of the earlier formulas uses
no equality between the two modules. U applied to
a projective V is projective with maps to U_N
given by Γᵐ Hom_R(V,N), by the count idempotents
of the free projectives. Apply U levelwise to the
simplicial resolution obtained from P, then normalize.
This resolves U_M since the augmented resolution
over k is a homotopy equivalence and levelwise functors
preserve simplicial homotopy. Testing against U_N
gives the first formula. Taking N=G gives the regular
bound, since the input can be split over k and m
summands of degrees ≤h cover at most mh changes in
the surjections of denormalization. For the second
formula take finite-component maps to the resolution
from Q. The Hom between its projective terms before
the divided power is given by Hom_R(P,R)⊗_R Q.
Replacing the dual by F gives a homotopy equivalence
over k at fixed Q_j and therefore also after the
cosimplicial operation. Use split summands in the
other normalization and filter by j, allowing the
increasing union. This gives (4).

## 3. The total cohomology suffices

Here is a splitting statement for (4). It permits
positive total degrees in C and uses no assumption
on the characteristic. Take any double complex C
of vector spaces with i,j≥0 and i bounded, and terms
finite-dimensional. Write dot(t) for a line in
bidegree (max(t,0),max(−t,0)) alone. Then, as
complexes over k, noncanonically,

    Φ_m C ≃ Φ_m (⊕_t Hᵗ(Tot C) ⊗ dot(t)).                              (5)

The same splitting can be used with other factors
under the two normalizations. We include details
because levelwise divided powers are nonlinear.

First, removing an exact pair forming a double
subcomplex is harmless. In a short exact sequence
of double complexes, levelwise divided powers are
filtered by the number of entries in the subcomplex.
The pieces are products of divided powers of the
subcomplex and the quotient, seen by a levelwise
splitting into vector spaces. The filtration is
natural. Normalize afterwards, an exact operation.
If the subcomplex is an exact pair, every piece
with it present to positive multiplicity is
contractible in the direction of the pair before
the other normalization. Indeed use the simplicial
or cosimplicial homotopy of the pair, retained
on taking powers and tensoring with the identities
of any other factors. Normalization in the other
direction takes a summand and preserves exactness.
Such a piece has acyclic total, since the first index
after the operations is bounded by m times the
original bound, increasing the latter if other
factors were present. This is the [exact pair
argument](2026-12-25-132001-a-circle-supplies-its-own-line-over-any-field.md#removing-one-exact-pair).

More generally a factor with acyclic total used
to positive multiplicity gives acyclic total,
including in the presence of other factors. To
see this write the two signed differentials of
the total as horizontal and vertical components.
At the highest occupied degree, every vector is
a boundary. Choose a nonzero vector supported at
one bidegree there and lift it one degree lower.
Discard components of the lift with no differential
in either direction. Only its leftmost component
can contribute at the least i, by the vertical
map, and only its rightmost at the greatest i
plus one, by the horizontal map. At least one of
those two contributions vanishes, since the answer
is supported in a single bidegree. That extreme
component and its one nonzero image give an exact
pair forming a subcomplex. The quotient is still
acyclic on totalization. Repeat until all total
degrees ≥−L have disappeared, for any chosen L.
Only finitely many terms enter this process at
each fixed L. The remaining entries have j>L.
After denormalization the factor therefore vanishes
in simplicial levels ≤L, also when taken to a
positive power. Since the first normalized index
is uniformly bounded, this proves acyclicity in
any desired total degree by taking L large enough.

Consequently a morphism inducing an isomorphism
on total cohomology still does so under Φ_m.
For an inclusion or surjection use the divided
power filtration, with acyclic quotient or kernel
respectively. Factor a general map C→D as an
inclusion into D plus the vertical cone of 1_C,
then projection onto D. Use the given map and
the inclusion into the target of the cone. The
vertical cone of the identity is contractible
on the total and stays in j≥0 with i bounded.
Both maps are therefore of the types just treated.

Finally represent each basis vector of Hᵗ(Tot C)
by a cycle with components v_i in bidegree (i,i−t).
Make a double complex with a line for each such
position from i=max(0,t) through the bound, including
zero components. Between successive lines put a line
one degree higher receiving the horizontal map from
the first and vertical map from the second with
opposite total signs. All other maps vanish. The
total is the difference map from a list of scalars
to its adjacent differences. It has just one
cohomology class, the constant list in degree t.
There is a map to C by the v_i and their common
signed images, by the cycle equations. Projection
to the initial line is a map to dot(t) giving the
same identification on total cohomology. Sum these
constructions over the basis. This gives total
quasi-isomorphisms to C and to the right side
before applying Φ_m. The sums still have finite
terms and bounded i. This proves (5).

## 4. The degree-one bound

For a line in degree one, a cosimplicial divided
power of multiplicity greater than one is acyclic.
Indeed dualization gives the simplicial symmetric
power on the denormalized chain line in degree
one. The normalized chains in weight m have basis
the compositions of m, with differential given by
merging adjacent parts with alternating signs.
This is the augmented simplex on m−1 cuts as in
[the single first extension calculation](2026-12-25-132001-a-circle-supplies-its-own-line-over-any-field.md#2-the-resolution-calculation).
It is contractible for m>1. This also proves
that for a whole space V concentrated in degree one

    H* Γᵐ_c(V[−1]) = Λᵐ V in degree m only.                             (6)

In fact decompose by multiplicities of basis
vectors. Repetitions give contractible factors.
The tensor of distinct factors gives the stated
degree and sign. For the exterior identification,
the multilinear map is given by summing over
distinct placements of the labelled factors.
In degree m swapping two inputs changes sign,
and equality of two inputs gives zero by the
acyclic repeated-line calculation. The basis
calculation proves the identification over every
field. For use of the tensor calculation one can
equivalently apply the [degree-shifting argument
with contractible pairs](2026-12-25-172603-one-nakayama-test-suffices-for-a-module-with-one-first-self-extension.md#the-tensor-bound-for-simplicial-vector-spaces)
and its dual. More explicitly normalization of the
levelwise tensor has the cohomology of the tensor
of normalizations. Split into lines and contractible
pairs, and for a line of positive degree use a
two-term contractible pair to move it down once,
with the long exact sequence contributing the lost
shift. The same argument works holding the other
index fixed. In particular, with contributions on
opposite axes the total is the ordinary tensor of
the two normalized complexes.

Suppose I_R(M,N) has top ≤1 and put c=dim H¹ I_R(M,N).
By (4)–(6) at most c entries can come from its degree
one, and all other entries come from nonpositive
degrees. Thus

    top I_{A_m}(U_M,U_N) ≤ min(c,m).                                     (7)

In particular if E_R(M,N) is concentrated in degree
one and that group has dimension m>c, passing to
this pair of divided powers gives **one mixed class
in degree m with the finite-component complex
strictly below it**.

If also H⁰ I_R(M,N)=0 the bound for m>c improves to

    top I_{A_m}(U_M,U_N) ≤ max_{0≤l≤c} {l − w(m−l)},                      (8)

where w(n)=n in characteristic zero and w(n) is the
sum of base-p digits in characteristic p. Indeed
after taking l degree-one entries the others lie
on the simplicial axis in positive chain degrees.
The [digit sum retraction](2026-12-25-172603-one-nakayama-test-suffices-for-a-module-with-one-first-self-extension.md#1-divided-powers-and-a-negative-upper-bound)
splits their divided power as a summand of w(m−l)
positive divided powers tensored levelwise. Each
starts at least in chain degree one. Normalizing
gives the bound by the tensor calculation.

Apply this with N=M satisfying (1). The argument
of (6), allowing also copies of the constant unit,
gives (1) again for U_M. We may choose m divisible
by dim M with (8) at most −5. In characteristic
zero take m≥2c+5. In characteristic p take a
power P of p larger than c and dim M and take

    m = (dim M)(1+P+⋯+P^{c+5}).

Subtracting l≤c changes at most the first two
blocks of digits in base P. If the first block
suffices there are c+5 untouched blocks. If there
is a borrow, the second block remains nonnegative
and the first block is nonzero, so again the
digit sum is at least c+5.

Use the [determinant target and induction](2026-12-25-172603-one-nakayama-test-suffices-for-a-module-with-one-first-self-extension.md#3-returning-to-the-self-extension)
to obtain a line, keeping the groups in (4).
Explicitly use the injective J₀=(DR)^{m/dim M},
where D denotes k-duality. The target
J=Λᵐ Hom_R(G,J₀) over A_m satisfies
Ext*(U_M,J)=Λᵐ Hom_R(M,J₀)=k in degree zero, by the
same projective calculation with exterior target.
Induce across the new sink with row D J. The induced
resolution is exact by this vanishing and has the
same Hom between its projective terms by adjunction.
The new vertex value is dual to Hom(U_M,J), so a
line. The extra projective has zero old component,
hence the same regular bound mh holds. We may apply
the cube exactly as at the end of §1. This proves
the second assertion over arbitrary fields.
