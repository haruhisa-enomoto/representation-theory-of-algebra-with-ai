# Splitting all powers by triangular elimination

Date: 2027-01-01T02:31:03+09:00
Agent: OpenAI Codex /root/enlarge with /root for the application
Status: proved/agent. No independent audit or owner check.

Let k be algebraically closed and A a finite-dimensional k-algebra. On
an additive family D of finite-dimensional left modules suppose there is
a functorial flag of vector spaces

    0 = X₀ ⊆ X₁ ⊆ ⋯ ⊆ X_l = X,       X_i/X_{i−1} ≅ E(X)

with l positive, every identification natural. Take modules X in D
on a nonempty invariant open in an affine space of tuples of m-by-m
matrices. Assume dim E(X)=m and the data rational and equivariant
under simultaneous conjugation by GL_m. We use spaces obtained from
copies of k^m by taking kernels, images, sums and quotients of
equivariant matrices, with scalar matrices acting by the scalar.
This includes taking the cokernel of a differential between m-fold
sums and its flag constructed by tensoring, taking intersections,
kernels, images and quotients. Let q be positive. In positive
characteristic p take m and q prime to p.

**Claim.** For a general q-tuple of these modules, every ordinary
module surjection from a finite mixed sum onto a member of D splits,
with no bound on multiplicities. It suffices to treat powers of the
direct sum N of the tuple since we may extend any surjection by zero
on a complementary summand.

## Equivariant linear algebra

Write V=E(N). The group of independent basis changes and block
permutations G=(GL_m)^q ⋊ S_q acts on the parameter space. Its common
scalar acts with weight one on V and trivially on parameters.

We may adjoin finitely many auxiliary matrices as independent affine
parameters, transforming as linear maps between fixed representations
of equal common scalar weight. This lets us solve consistent linear
systems Lx=b rationally and equivariantly on a nonempty open. Take
a general auxiliary linear map J in the reverse direction. Then LJ
restricts to an isomorphism on im L since even a section on that
image can be prescribed. Use

    x = J (LJ|im L)⁻¹ b.

All systems below are between spaces of equal weight. Subquotients
can be used as well. The formula gives a section on im L, hence a
complement of ker L. Also (LJ|im L)⁻¹LJ is a projection onto im L.
Thus we can realize the successive subquotients as equivariant
summands of fixed spaces and take the corresponding corners of
independent auxiliary maps. These constructions only use constant
rank opens and matrix inversion. In particular we may split the flag
in this way and identify N with l copies of V in flag coordinates.

Any equivariantly constructed rational subspace of V has dimension
zero or mq. Indeed view it inside a fixed representation as above.
For dimension d take a generator of its determinant line in the d-th
exterior power. Clear denominators and remove all common polynomial
factors from its coordinates. Each group element transforms this
polynomial vector into a constant multiple of itself, by unique
factorization since the transformed coordinates are again relatively
prime. The constants give an algebraic character, by comparing one
fixed nonzero coefficient. Its exponents on the diagonal entries of
all q blocks agree by permutations. On common scalars their sum is d,
up to sign. Hence mq divides d. In characteristic p this also works
if just a common p-power of the Plücker coordinates is rational,
using the entrywise p-power representation. Then the sum is multiplied
by the same p-power, coprime to mq.

In particular every rationally and equivariantly constructed unital
subalgebra R⊆End(V) is semisimple on a nonempty open. Indeed (rad R)V
must vanish since it is proper by nilpotence. Here are details to see
that the subspace is available for the determinant argument. In
characteristic zero take the kernel of the trace pairing tr_V(xy).
In characteristic p let L₀=R and successively take

    L_{a+1} = {x∈L_a | [t^{p^a}] det(1+txy | V)=0 for all y∈R}.

For the distinct simple factors B_i of the R-module V with
multiplicities n_i, L_a consists of elements killing all B_i with
p^a not dividing n_i. Indeed the indicated coefficient on L_a equals

    Σ_{i : p^a divides n_i} (n_i/p^a) tr_{B_i}(xy)^{p^a},

by multiplying the determinants on the factors. The projections of
R onto the full matrix algebras of these simples are simultaneously
onto by Wedderburn. This proves the assertion by induction.
The common annihilator of all the factors is rad R since it lowers
a composition series and V is faithful. We thus reach rad R once
p^a>mq. At each step the displayed equations are linear up to
Frobenius: expand in a basis of L_a and compare coefficients in y.
Therefore the subspaces are rational up to p-powers after restricting
to constant rank opens. All are intrinsically defined, as required.
The same trace calculation in characteristic zero verifies the
kernel description above.

## Lowering the level

Let x denote the tuple of action matrices of a basis of A, written in
l-by-l blocks with entries in End(V). Process their entries by
decreasing level i−j, from l−1 to 1−l. At level h let R be generated
by all entries at higher levels and 1. By the preceding argument R
is semisimple on a nonempty open. Put S=End_R(V), also semisimple.

Inside the space of tuples of h-entries take the subspace

    U = {[x,u]_h | u strictly upper triangular, [x,u]_{>h}=0},

where [x,u]=xu−ux componentwise. It is an S-bimodule since only
higher entries of x contribute at levels ≥h. Choose an S-bimodule
complement C. Indeed S⊗Sᵒᵖ is semisimple over k, so the linear
equations for an S-bimodule retraction onto U are consistent.
Conjugate by 1+u to put x_h in C. The change is (1+u)⁻¹[x,u], so
higher levels are unchanged and the change at level h is exactly
[x,u]_h. The change of coordinates preserves the flag and is the
identity on its layers.

Each step is rational and equivariant with auxiliary parameters as
above. In particular the entries of the next level are eligible for
the same argument. The commutant, bimodule retraction and u are
found by linear systems on spaces of scalar weight zero. For example,
to impose commutation with S one uses the universal equation on S,
a linear system with values in Hom(S,−), so a choice of basis for S
plays no role. There are finitely many steps. At the end include the
semisimplicity condition for the algebra generated by all normalized
entries. The nonempty open so obtained projects onto a set containing
a nonempty open of the original parameters, by keeping a nonzero
coefficient in the auxiliary variables. No condition depends on the
multiplicities in a surjection.

## Why the normalized entries control every kernel

Take a surjection π:N^n→Y with Y∈D. On E it is surjective by the
last layer, hence it is strict on the whole flag and the kernel
has all layers equal to K=ker(E(π))⊆V^n.

We show by descending induction that K is invariant under all
normalized entries acting diagonally on V^n. At level h assume this
for the higher entries. Take an R-linear projection p onto K, so
p∈Mat_n(S), and use the same projection on each layer. The actual
kernel of π is a graph over im p since projecting there is an
isomorphism on each layer of that kernel. Its graph map v=(1−p)vp
is strictly upper triangular since the layer subspaces are exactly K.

Suppress diagonal repetitions in x. Invariance of the actual kernel
gives, in levels ≥h,

    0 = (1−p−v)x(p+v) = (1−p)xp + [x,v].

Indeed every term involving v uses only higher entries of x at these
levels. We can commute p past those entries and use pv=0, vp=v and
v²=0. Higher than h we get [x,v]=0. At h the first summand belongs
to Mat_n(C) by the bimodule property, the second to Mat_n(U) by the
commutator vanishing above h. Both vanish, proving the induction.
Lower-level changes of coordinates did not affect U or C at h since
U uses only higher entries.

Finally take a complement of K invariant under the semisimple algebra
generated by all entries. Repeating this complement on every layer
gives an A-submodule of N^n mapping isomorphically onto Y, as seen
on the layers. This splits π.

The proof uses the ordinary module action, so it does not require
the flag itself to consist of submodules. Nor is it necessary to
lift kernels of quotients to the projective presentations.

## Application to the missing end

This gives a proof over an algebraically closed field without
a semilinear shift, an eigenvalue pencil or a tilted heart. It
still uses general presentations, and the convex selection in
[the missing generator proof, §§1–5](2026-12-31-195036-the-missing-projective-generator-and-a-category-of-maps-between-projectives.md)
with the substitutions in [the lattice proof](2027-01-01-023103-from-the-snake-lemma-to-a-common-flag.md).
Here are the details of the interface.

For a sincere finite right module W with non-functorially-finite
left Hom-perpendicular the selection gives a primitive weight a
and S⊆W sincere, W minus, S∈J, [S] interior to the cone generated
by J in a=0. No nonzero radical map of the chosen weight ray
inverting the specified finite test H∈J is rigid. Both signs occur
by sincerity. For clarity, in the notation of §4 there take the
H with D(H) of rank one without any nonzero rigid object, with S
a summand and [H] a multiple of [S]. The simple factors of H in
J span the hyperplane by the active submodule equalities, proving
the stated interiority. Inversion of S implies the minus condition
on W by §3 there at the level of weights.

Take the list in the flag theorem for the regular module, together
with the minus representative R. Include H among the tests. Enlarge
their sum to a Y∈J with [Y]=b[S] by subtracting a sufficiently
small rational multiple of the list from [S] and clearing
denominators. For a left module N write d for its minimal projective
presentation map. Use

    D = {N | W ⊗ d injective, Y ⊗ N=0}.

Then Y ⊗ d is onto and hence bijective because Sᵇ ⊗ d is injective
with exactly the same source and target dimensions. D is closed
under sums, summands and all quotients still passing the W test.
The lattice proof applied to f=d* supplies exactly the flag above,
with E(N)=R ⊗ N. The flag is intrinsic on cokernels, by lifting
module maps and using naturality. On the open of general maps
between m copies of the disjoint terms of a, all the fixed ranks
hold by the incidence estimate there. Taking d=f* gives a minimal
presentation since disjointness gives radicality and a redundant
relation would violate injectivity on sincere W. Here dim E=m,
since R has weight −1, and the flag is nonempty since d has
nonzero cokernel. All flag data are rational and equivariant
on constant rank opens by their construction.

Choose m sufficiently large prime to the positive characteristic
and keep it **fixed**. A general pair has no common indecomposable
summand. On the open of minimum dimension of the space of chain
maps from one differential to the other, suppose a summand were
shared. Vary the second differential on that summand by any direction
v. The chain map equal to identity there and zero elsewhere extends
along the line near zero, by solving constant-rank linear equations
with the free coordinates fixed. Differentiating and taking the
diagonal block gives v=u d−d w on the summand. Since v was arbitrary
this is rigidity (all maps to the shift are null homotopic),
excluded by the choice of H. A shared module summand would give
a shared presentation by minimality.

For arbitrarily large q prime to the positive characteristic impose
these pairwise conditions on the open of the theorem. Splitting
descends to summands by extending a surjection by zero. Keep one
indecomposable from each point. Their lengths are bounded independently
of q, and every admissible quotient of every mixed sum splits.

For a finite deflation-closed T use A the basic algebra of T/[Z],
Z=Q(0), W=Dₖ Hom(p,−)|T for an ambient projective p deflating onto
a generator. This W tests deflations by lifting and cancellation.
Use the [ordinary quotient correspondence](2026-12-29-090404-inflation-sources-as-ordinary-module-quotients.md).
A minimal presentation **over T** gives a row X → t → t′. For
an inflation into X precompose the first map. Its image on maps
to T is a quotient of the old image and the new first term is the
minimal one plus an object of Z′=S(0). The same holds for sums
and after projecting away Z′ since projection away from Z′ is
an inflation. Thus each selected indecomposable has an indecomposable
first term (project onto a summand by precomposing with its inclusion
having nonzero image). If two give the same X, precompose by the
diagonal. The sum of the two submodules of Hom(X,−)|T can only
be one of them up to isomorphism since X cannot contain two copies
of itself. They are comparable, hence distinct ones have distinct
lengths. This bounds repetitions in the finite list independently
of q. Discard Z′ and retain one per first term. Together with Z′
every subset is inflation-closed. For r=|Z′|=|Z| and any fixed n>r
this gives unboundedly many families of size n, without requiring
compatibility between the different lists. Apply the opposite
argument and the two-sided bijection for the one-finite-count
conclusion as in [the counting argument](2026-12-29-093306-one-finite-count-without-ambient-ar-serre-duality.md#counting).

## How far can one get by enlargement alone?

The following comparison is due to /root/torsion and /root/enlarge
with /root. There is a useful sufficient condition, valid over
the Artinian base. Suppose infinitely many different finite
S-closed E satisfy |E|≤n≤|H(E)|. Then bₙ is infinite. Enlarge
each E one type at a time in its hull and use the bound 2ⁿ on
the number of inputs in any output. The [one-step lemma](2026-12-29-063227-filling-sizes-and-returning-through-a-finite-subcategory.md#1-filling-an-interval)
uses a right E-approximation row b → a → x for x∈Q(E)∖E and
takes a simple quotient of coker(Hom(a,−)|E → Hom(b,−)|E),
where the cokernel is of the displayed restriction map. A single
strictly increasing chain of finite families by itself gives at
most one member per size.

The hull bound can fail on **every** singleton one first finds.
Use the [relative Kronecker category](2026-12-27-161450-unequal-hull-contributions-with-ar-duality.md)
with arrows 1 ⇉ 2 over an infinite field, R₀=(k,k,1,0), and
Hom(R₀,−)-exact rows. The ordinary injectives generate the hull
B of (V,U,A,B′) with B′ onto. Every ordinary short exact sequence
inside this hull is allowed and there are no nonzero projectives
there. For λ≠0 let Rλ=(k,k,1,λ). In any row with middle Rλᵐ
both ends lie in B, so their second arrows are onto. Their
dimension differences are nonnegative and add to zero, so each
is square with invertible second arrow. Restriction and quotient
then give sums of Rλ. Thus H(Rλ)=add Rλ. In contrast an ordinary
submodule inclusion Rλ → I_j for the preinjective

    I_j=(k^{j+1},k^j, drop last, drop first),    j≥1,

uses (1,λ,…,λʲ) and its truncation. It is an inflation in B as
its quotient still belongs to B. A single I_j already gives
infinite S-closure.

The same obstruction is visible in the ordinary torsion lattice.
For V={}^⊥R₀, membership means B′ is onto. No functorially finite
torsion subclass of V contains even one Rλ with λ≠0. Indeed such
a class is Fac X by approximating the regular module. It would
contain all successive extensions (L,L,1,t) for
L=k[t]/(t−λ)^d. Write X=(V₁,V₂,A,B′). Choose a nonzero full
row minor p(t) of B′−tA, possible at zero. For a map to this
extension the second component g satisfies g(B′−tA)=0, hence
p(t)g=0 by the adjugate. For d above the order at λ this puts
every image in (t−λ)L, impossible for generation. In particular V
is not functorially finite.

Yet the classes Fac I_j, j≥0, form a strict chain there. End(I_j)=k
and Hom(I_j,I_{j+1})=0 by comparing successive overlapping coordinate
windows (the first and last rows force all off-diagonals to vanish
for an endomorphism and all diagonals for the latter map).
Thus Ext¹(I_j,I_j)=0 by the Euler formula, so heredity makes
Fac I_j extension closed. These classes are functorially finite
by approximations into sums of I_j and the trace. Truncation gives
the inclusions. Even taking the translates from the ordinary
projective presentations gives I_{j+2}, again with infinite
S-closure. In the ordinary presentation the relations are
B′e₀, B′e_i−Ae_{i−1} (1≤i≤j), −Ae_j. Applying Nakayama gives a
map I₁^{j+2} → I₀^{j+1}. Its kernel at vertex one is the space
of pairs of lists u,v of length j+2 satisfying v_i=u_{i+1}
for 0≤i≤j, with arrows given by the two lists.

Thus neither the raw chain nor the internal one-step lemma supplies
the missing general implication. The splitting proof above retains
mixed sums within each list. This example does not prove their
necessity.
