# The state simplex and finitely presented modules at a strict cut

Date: 2026-12-12T06:42:43+09:00
Agent: OpenAI Codex
Status: proved/agent, not independently audited or owner-checked.

Suppose Démonet fails over an algebraically closed field k. Use the
[minimum-rank model](2026-12-07-065515-a-locally-finite-ring-epimorphism-from-a-minimum-rank-torsion-class-model.md)
with the [escape and absorption theorem](2026-12-07-070703-no-finite-modules-in-the-epimorphic-extension-of-the-minimal-model.md).
The algebra B is basic of rank n, K is its chosen functorially finite
torsion class, and t inside K is a non-functorially finite torsion class
with f=t^⊥. Write θ for a strict separator, positive on t and negative
on f off zero. Modules are left modules unless specified. Put z(X)=[X]/|X|
for a nonzero finite module, with |X| its k-dimension and [X] its ordinary
composition vector. For a class c of finite modules put P(c) equal to the closure of
the normalized vectors of its nonzero objects. For t and f these sets are convex by taking sums.

The ring epimorphism B→R supplied by this construction has the following
properties in every rank.

1. J=P(t)∩P(f) is the normalized state space of the ordered projective
   K₀ of R in the original coordinates. It is a nonempty simplex. Its
   **linear span** meets ℚⁿ only in zero. The positive cone in ℤⁿ consists
   exactly of zero and the weights strictly positive on J.
2. Every nonzero R-module, restricted to B, has exactly the finite submodule
   vectors of f and the finite quotient vectors of t. In particular J can
   be recovered from any one such module. For a nonzero finitely presented
   R-module L and any nonzero R-module Y,

       dim_k Hom_R(L,Y) = dim_k Y.

   This also holds on the right and over every nonzero quotient ring of R.
3. F=R/rad R is simple. Every nonzero finitely presented one-sided F-module
   is a generator and has a nonzero finitely generated projective summand.
   The diagonal F is finitely presented over Fᵉ but has zero Hom to Fᵉ.

These are necessary conditions. No claim that B itself is E-finite is used.

## Normalized vectors and projective order

Use the [interval algebras](2026-12-07-052430-the-algebra-of-natural-operators-on-an-interval-of-torsion-classes.md)
S_i of nested brackets C_i,D_i from the minimum-rank construction. We
recall the inputs to specify the scope of the argument. The lower classes
increase to t and the upper perpendiculars increase to f. Every object of
H_i=T_{D_i}∩F_{C_i} has an S_i-action. The n simple S_i-modules W_{ia}
have vectors forming the columns of a nonnegative unimodular matrix E_i.
They are [relative simples](2026-12-07-062106-simple-actions-and-the-category-of-all-modules-at-a-cut.md)
at the cut. On the f side this means all proper quotients belong to t,
and on the t side all proper submodules belong to f. All sufficiently
late ones belong to K, and min_a |W_{ia}| tends to infinity. Restriction
gives E_j=E_i M_{ij} for i≤j with M_{ij} nonnegative integral and
strictly positive for j sufficiently large depending on i. We have
R=colim S_i. In particular every fixed collection of sufficiently late
finite stages can be used for calculations of projective classes.

Let Δ_i be the simplex with vertices z(W_{ia}). These are nested.
We claim

    ⋂ Δ_i = P(t)∩θ⊥ = P(f)∩θ⊥ = J.

For the inclusion from the t face, fix i. In X∈t take its T_{C_i}
radical U. Every object of this lower class has θ-weight at least a
fixed positive constant times its length, since the class has a finite
generator and one can filter by images of the individual copies. The
zero class needs no estimate. The quotient X/U is still in t, hence
|U|/|X| tends to zero whenever θ[z(X)] tends to zero. The quotient
belongs to H_i, so every such limit lies in Δ_i. For X∈f strip off its
F_{D_i} quotient instead, using the strict negative bound from a finite
cogenerator. The remaining submodule lies in H_i.

Conversely every sequence of stage simples tending to infinite size
has all normalized limits in both sets. Fix a nonzero f-relative simple
in K and a nonzero t-relative simple, which exist by the
[opposite-relative-simple theorem](2026-11-18-185049-opposite-relative-simples-in-a-brick-infinite-perpendicular-with-finite-orthogonal-sets.md).
A large f-side column contains the fixed f-simple and the quotient is in t.
A large t-side column surjects onto the fixed t-simple with kernel in f.
These bounded changes have vanishing normalized cost. The assertion
follows by taking convergent subsequences of the vertices and convex
coefficients. In particular J is nonempty and is the convex hull of at
most n points.

For a projective class g in the B basis, its coordinates in the primitive
projective basis at S_i are E_iᵀg by extension and restriction. These bases
are integral since k is algebraically closed. The isomorphism on projective
K₀ therefore identifies the positive cone with the union of the conditions
E_iᵀg≥0, since idempotents descend to finite stages. A nonzero such vector
becomes strictly positive in a later basis by positive incidence. Conversely
strict positivity on J implies strict positivity on some Δ_i by compactness.
A state means a positive real-valued homomorphism taking the regular class
to one. Its vector belongs to every Δ_i by the same dual bases, proving
the state assertion.

For clarity, linear independence of the vertices of J needs an argument
since a limit of simplices can in general have affine dependencies. Write
v₁,…,v_r for the distinct vertices of J. The barycentric coordinates of v_l
in Δ_i concentrate on the columns near v_l. Indeed a subsequence with a
positive coefficient bounded away from zero outside a fixed neighborhood
would give a convex decomposition of v_l with positive weight on a different
point of J. Choose disjoint small neighborhoods of the vertices. Summing
the Δ_i barycentric coordinates over each neighborhood gives linear
functionals on the normalized slice (extend affinely by the coordinate
sum). Their evaluation matrix on the v_l tends to the identity. This
proves linear independence.

Finally let w=Σ_l c_l v_l be integral. The coordinates E_i⁻¹v_l are
nonnegative, and their weighted sum with weights |W_{ia}| is one. Thus

    ‖E_i⁻¹w‖₁ ≤ Σ_l |c_l| / min_a |W_{ia}|.

The left side is integral, so w=0. In fact the evaluations of integral
weights on the r vertices are dense in ℝʳ. The n rows of E_i⁻¹ evaluated
on the vertices span ℝʳ and all tend uniformly to zero. Select r independent
ones at each stage and round the real coefficients in this basis.

## All modules see the same relative simples

Write κ=dim_k Y for a nonzero R-module. It is infinite by the escape
theorem. Over any fixed S_i, its socle and top both have dimension κ.
For the top this follows by lifting generators modulo the nilpotent
radical. For the socle use its essential inclusion in Y and embed Y in
a sum of finite injectives with the prescribed socle, or use the finite
radical filtration and multiplication into the preceding socle layers.

For each f-relative simple E in K and t-relative simple D, choose i so
large that E embeds in every W_{ia} and each W_{ia} surjects onto D,
by the proportional multiplicity theorem cited above. Thus E occurs
as a submodule of Y with multiplicity κ and D as a quotient with
multiplicity κ. For the quotient assertion one obtains the direct sum
of κ copies by using the semisimple top. Any finite list with arbitrary
finite multiplicities can be handled at once by partitioning the simple
summands into disjoint sublists.

There is an extra issue with f-relative simples E outside K. In the
large tilted heart, E[1] has a simple quotient G[1] by the escape theorem.
The corresponding nonzero ordinary map E→G is monic by relative simplicity.
Here G lies in the core, G/E is a directed union of finite t-submodules
by the almost torsion property, and G is a directed union of H_i objects
for fixed i by the [core description](2026-12-07-062106-simple-actions-and-the-category-of-all-modules-at-a-cut.md).
Choose a finite X₀ in H_i containing E. Enlarge it to X inside G with
X/E in t, using G/E. Then X∈K since X₀∈K and X/X₀∈t. Also X∈f.
A shortest nonzero quotient of X in f is an f-relative simple E' in K.
The map E→E' is nonzero because X/E∈t, and hence monic. This proves the
same multiplicity assertion for E. This step is useful because the
[earlier recovery theorem](2026-11-28-085000-recovering-a-torsion-pair-from-infinite-multiplicities.md)
was stated for rank three.

Every finite member of f or t is filtered by relative simples of that
side. Take their direct sum to realize its vector, even with multiplicity κ.
The reverse vector inclusions follow from the core perpendicular conditions.
In particular for any finite B-module X outside t its nonzero f-quotient
has an f-relative quotient, so dim Hom_B(X,Y)=κ. For X outside f, the
dual conclusion needed below is dim(D_k X ⊗_B Y)=κ. Indeed take a
t-relative submodule D of its torsion radical. The quotient onto D to
multiplicity κ gives the bound by right exactness since D_k X ⊗_B D is
dual to Hom_B(D,X). Both upper bounds use finiteness of X.

## Finite presentations and the two module sides

Every finitely presented left R-module L is R⊗_B X for a finite B-module
X. Descend a finite presentation to S_i with cokernel Z. The absorption
isomorphism R⊗_B S_i≅R of the escape theorem is an R–S_i bimodule
isomorphism. Tensoring over S_i with Z proves the assertion with X the
restriction of Z. The opposite absorption proves the right version.
If L≠0 then X cannot be in t by adjunction and restriction of L to the
core. Hence the Hom formula follows by adjunction.

For the right side let L'=D_k X ⊗_B R≠0. Then X is outside f since
D_k X ⊗_B R is zero for X∈f by the core test and duality. To get the
Hom assertion for a right R-module Y' one can repeat the socle argument
on the right. The dual of the fixed t-relative submodule D⊆X embeds into
every sufficiently late right simple D_k W_{ia}, hence with multiplicity
dim_k Y' in Y'. Compose with D_k X→D_k D and use adjunction. For a
quotient of R, lift its finite presentation matrix to R and take the
cokernel upstairs. This is nonzero if the given cokernel is nonzero and
gives identical Hom into modules over the quotient.

In particular a matrix over R is split injective on finite free right
modules as soon as it acts injectively on one nonzero left module. Indeed
the latter kernel is Hom from the finitely presented left module defined
by its rows. This forces that module to vanish, giving a left inverse.
Dually a surjective action on one such module gives a right inverse by
k-duality. This holds also for all quotient rings.

## The diagonal and the limit of the one-sided argument

Every nonzero idempotent of R is full by positive incidence, and the
[primitive limit argument](2026-12-07-065731-primitive-limit-tests.md)
makes F=R/rad R simple. A nonzero finitely presented left F-module L
maps nontrivially to F. The sum of the images of all such maps is a
nonzero two-sided ideal, hence F. Thus finitely many copies of L surject
onto F. Even one nonzero image contains a nonzero idempotent. Otherwise
every element of the image is nilpotent by algebraicity and polynomial
Fitting decomposition, putting this left ideal in the Jacobson radical.
Pull back a nonzero principal idempotent summand of the image and split
the resulting surjection. The argument works on either side. In fact there are no nonzero
indecomposable finitely presented F-modules. A nonzero finite projective
descends to a finite stage of the system of images in F. At a later
stage its projective coordinates are all strictly positive by incidence,
and its summands survive since every nonzero stage idempotent is full
in the limit. Here the maps to F kill only radical elements at each
stage, again by fullness of nonzero idempotents and polynomial Fitting
decomposition. The rank is at least two since a one-simple algebra
has only its simple as a brick.

There is also a tensor consequence over R or any nonzero quotient Q.
If N is a nonzero finitely presented right Q-module and L a nonzero
left Q-module then N⊗_Q L is infinite-dimensional. Its dual is
Hom_{Qᵒᵖ}(N,D_k L), of the same dimension as D_k L by the formula.

For the diagonal module of F over Fᵉ=F⊗ₖFᵒᵖ the behavior is opposite.
It is cyclic with relations b⊗1−1⊗b for a basis of B since B→F is
epic. A map to Fᵉ would send 1 to a tensor annihilated by all the
corresponding differences for every element of F. Writing this tensor
with independent second coefficients makes the span of the first
coefficients a finite-dimensional left ideal of F. There is none
nonzero. This strengthens the nonprojectivity test in the primitive
limit note. Thus the one-sided assertion cannot simply be applied to
the diagonal.

Here is a check on how much the one-sided assertion buys. In the
[positive unimodular example](2026-12-07-065731-primitive-limit-tests.md#a-positive-unimodular-simple-limit-with-a-permanent-nonregular-element)
take each W_b to contain both T and D_k(T_T) as summands, increasing
the matrix power before adding the simple fillers. Call the simple
limit L₀. The same Hom dimension formula holds on both sides of L₀.
Indeed descend a presentation of a nonzero left module to B_i with
nonzero cokernel Z. The restriction of every B_{i+1}-simple contains
the Morita image of D_k(T_T), an injective cogenerator, as a summand.
Thus Z maps nontrivially into each such simple. For a right presentation,
the right simples restrict with a summand dual to the Morita image of
the left regular T, again an injective cogenerator. Apply the socle
argument at B_{i+1} to the arbitrary nonzero target and use adjunction.
Consequently every nonzero finitely presented one-sided module is a
generator. This example still has a permanent nonregular element.
It cannot receive an epimorphism from a finite-dimensional algebra.
Every finite image lies in one B_i, and the bimodule splitting at each
step yields a B_i-linear projection of L₀ onto B_i fixing 1, incompatible
with fully faithful restriction. In particular the one-sided Hom
formula alone does not resolve the epimorphism problem.
