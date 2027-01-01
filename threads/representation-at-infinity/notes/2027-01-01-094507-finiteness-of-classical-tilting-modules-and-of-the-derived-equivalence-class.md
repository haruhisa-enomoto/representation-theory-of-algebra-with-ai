# Finiteness of classical tilting modules and of the derived equivalence class

Date: 2027-01-01T09:45:07+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

## 1. Statement

Consider the following four properties of an ordinary
finite-dimensional k-algebra A. Count basic objects up
to isomorphism, use finite right modules and k-linear
derived equivalence.

1. A has only finitely many classical tilting modules,
   allowing arbitrary finite projective dimensions.
2. The projective dimensions of its classical tilting
   modules are bounded.
3. A has only finitely many tilting complexes up to
   common shift.
4. A has only finitely many Morita classes in its
   derived equivalence class.

**Theorem.** Over every field each problem is undecidable,
already on a family of connected split basic algebras
with fixed simple count and bounded Loewy length. The
same input tables over each prime field work over all
of its extensions. In characteristic zero the tables
can even have fixed dimension and entries affine in
**one integer parameter**. In positive characteristic
over the algebraic closure of the prime field, fixed
dimension and affine dependence on **one algebraic
parameter** suffice.

On the families below all four properties agree and
are Σ⁰₁-complete as predicates of the index. Every input
is tilting-discrete, even with at most (d+1)² tilting
complexes between any tilting object and its d-fold
shift for d≥0. The entire tilting poset, its shift and
its regular object have the following description:

    {(a,b) ∈ ℤ² :  ℓ ≤ b−a ≤ u},    shift (1,1),    origin (0,0).      (1)

Use coordinate order, writing a smaller coordinate pair
first for ≥ on tilting complexes. In the finite cases
both ℓ≤−2 and u≥0 are finite integers. In the infinite
cases the poset is all of ℤ².

Every basic classical tilting module has the same almost
complete projective summand Q. There is exactly one
module for each integral projective dimension 0≤j≤u,
with no others. Its projective resolution is (0,j).
Thus even the finiteness of the set of classical
tilting complements of an almost complete projective
is undecidable. Among the positive instances there
is no computable bound in terms of the input size on
the number of modules, their maximum projective
dimension or the number of tilting complexes modulo
shift.

The main steps are a description of the entire poset
using one Gorenstein-projective, then a construction
in which the syzygies of that module test a two-sided
orbit. The ordinary module conclusion uses the vanishing
of **all** positive self-extensions, for which we
strengthen the [Gorenstein-projective construction](2027-01-01-092504-every-reversible-counter-runs-on-gorenstein-projectives.md).
The proofs concerning classical tilting in this thread,
in particular [the truncation length for modules](2026-12-24-122038-the-grade-of-a-quotient-counts-how-many-degrees-lift-to-modules.md)
and [the example with all complements](2026-12-24-122801-one-injective-simple-and-all-the-tilting-complements-on-the-other-side.md),
are earlier motivation.

## 2. One Gorenstein-projective and one auxiliary module

Let R be a split basic finite-dimensional algebra. For
the inputs to this section use **left** R-modules. Take
M indecomposable nonprojective Gorenstein-projective with
split local endomorphism ring. Write Ω for syzygy on the
stable category of Gorenstein-projectives, using minimal
complete projective resolutions. Fix any finite module K
and put

    S = {s∈ℤ : Hom̲_R(Ω^s M,K)≠0},
    u = min {−s : s∈S, s≤0},
    ℓ = −1 − min {s : s∈S, s≥1},                                     (2)

using ∞ for empty minima. An underline means quotient by
factorizations through projectives. The target K need
not be Gorenstein-projective.

Put P=R, C=add(P⊕M) and use the single extra projective
of [the tilting-discreteness proof](2027-01-01-094507-tilting-discreteness-of-finite-dimensional-algebras-is-undecidable.md),
§§2–3, with the functor enlarged to

    F_K(X) = Hom_R(P,X) ⊕ D Hom_R(X,P) ⊕ D Hom_R(X,K).

Thus the new object t has endomorphism ring k[ε]/(ε²)
and

    Hom(t,X) = F_K(X),                  Hom(X,t) = D F_K(X).

Here D is k-duality, ε kills crossings and all two-crossing
products are zero. Use the functor and its dual for
composition with old maps. Take

    A = End_{C⁺}(P⊕M⊕t),               Q=P⊕t

using C⁺ also for its equivalent category of **right**
A-projectives. The algebra is connected split basic.
Indeed all old summands have split local endomorphism
rings and nonzero maps to and from t. For fixed P,M the
Loewy lengths are uniformly bounded as K varies, since
at most one crossing occurs in a nonzero composite.

### All tilting complexes

On a minimal complete resolution put C₀=M. For j>0 put

    C_j = [M → P⁰ → ⋯ → P^{j−1}]                 in degrees −j,…,0,
    C_{−j} = [P_{j−1} → ⋯ → P₀ → M]              in degrees 0,…,j.

All P terms are projective. In R-modules the cohomology
of C_j for any j∈ℤ is Ω^{−j}M in degree zero. These
are also complexes of objects of C.

We claim the basic tilting complexes of A are precisely

    (t ⊕ P ⊕ C_{b−a})[a]                               for (1).        (3)

We recall the inputs from the tilting-discreteness proof
at proved/agent status. Its splitting argument in §2
uses only the functor and its dual to force t to split
off with one common shift. The other summand Y, before
this shift, is tilting in Kᵇ(C) and satisfies HⁱF_K(Y)=0
for i≠0. Conversely these conditions suffice. The first
two summands of F_K force P∈add Y by compatibility with
Y and the summand count. Given P∈add Y the only remaining
condition from t is

    Hⁱ Hom_R(Y,K)=0                                   for i≠0,        (4)

using the termwise Hom complex and **no** resolution
of Y or K.

By §3 there, applied with a single mark M, the silting
reduction Kᵇ(C)/Kᵇ(add P) has the indecomposable silting
generator M̄. Its endomorphism algebra is the stable
endomorphism algebra of M. The silting objects in this
quotient are exactly shifts of M̄. The unique lift of
M̄[j] as a basic silting object containing P is P⊕C_j.
It is tilting by the change along a complete resolution
in the same section, which works with any single mark.
These facts use Iyama–Yang reduction and the indecomposable
silting result of Aihara–Iyama, with source details
given there and in §5 of that proof.

For j>0 the positive cohomologies of Hom_R(C_j,K) are

    Hom̲_R(Ω^{i−j} M,K)                           (1≤i≤j).

Indeed a cycle factors through the indicated cokernel,
including the leftmost M when i=j. Boundaries are exactly
the maps through projectives because any map to a
projective extends along the next embedding on a complete
resolution. There are no negative terms. For C_{−r},
r>0, there are no positive terms. In negative degrees
the first arrow on Hom is injective, and exactness holds
at Hom_R(P₀,K) if that term is in negative degree. The
remaining negative cohomologies are

    Ext_R^p(M,K) = Hom̲_R(Ω^p M,K)                 (1≤p≤r−2)

by the resolution and dual exactness. This proves (3)
from (2) and (4), also when r=1,2.

The t summands require a≤a' for the comparison with
(a',b'). Given this inequality, the tests involving
t and P hold in all positive shifts by (4) and tilting
at the individual pairs. For the remaining tests the
relative shifts are positive, so one can test in the
silting reduction by §3 of the cited proof. This is
the comparison of M̄[b] with M̄[b'], giving exactly b≤b'
by the identity and positive vanishing. This proves
the order statement and interval bound.

### Which complexes are modules

Now suppose

    Ext_R^i(M,M)=0                                  for all i>0.      (5)

A tilting complex arising from a module in degree zero
must have a=0 by its t summand. For j=b≥0 in the strip
apply the functor representing right A-projectives,

    Hom_{C⁺}(P⊕M⊕t,−),

to C_j. Its values at P and t have cohomology only in
degree zero by construction. At M the complex starts
with a monomorphism for j>0. At Hom_R(M,P⁰) the complex is exact if that term
is in negative degree. The remaining negative cohomologies
are Ext_R^p(M,M) for 1≤p≤j−2, since the projectives in
the coresolution have zero higher Ext from M. Hence we
obtain a module. Its projective dimension is exactly
j by minimality, since all entries of the complete
resolution are radical, including the maps at M.
For j=−r<0 the same evaluation at M has cohomology

    H^r Hom_R(M,C_{−r}) = End̲_R(M) ≠ 0,

excluding all remaining resolutions.

The modules just obtained are classical tilting. For
the definition requiring a coresolution of the regular
module by summands of sums of the tilting module T,
apply the tilting equivalence to the regular object.
The inequalities A ≥ T ≥ A[j] give a representative by
projectives in degrees 0,…,j over End_A(T), by the
extreme term test of §5 of the tilting-discreteness
proof. Returning term by term gives the required
coresolution. More explicitly, the stupid filtration
returns a tower with quotients shifts of sums of
summands of T. Since T has no higher self-Ext, the
corresponding complex of modules represents this
tower by iterated cones (or use the fully faithful
functor Kᵇ(add T)→Dᵇ(mod A), by checking maps on its
stalk generators). Its cohomology is A at zero.
Conversely the classical conditions give tilting
complexes on taking projective resolutions. In
particular Q has exactly the claimed complements.

If the strip has finite width there are only finitely
many Morita classes in the derived equivalence class
by Rickard's theorem, as used in [the derived-equivalence
proof](2027-01-01-092739-membership-in-one-derived-equivalence-class-of-finite-dimensional-algebras-is-undecidable.md#1-statement).
If u is infinite and the dimensions of Ω^{−j}M for
j≥0 are unbounded, there are infinitely many such
classes. In fact the endomorphism algebras in (3)
are basic by the Krull–Schmidt property. Their
dimensions are unbounded since they contain as
a matrix entry the space

    Hom(P,C_j) ≅ Hom_R(P,Ω^{−j}M).

Basic algebras of different dimensions cannot be
Morita equivalent. This last argument will apply
uniformly to the infinite cases.

## 3. Reversible counters with no positive self-extensions

The next input combines three proved/agent constructions.

* [The counter operations](2027-01-01-092251-a-finite-directed-category-implementing-both-directions-and-both-tests-of-a-counter.md)
  implement all five elementary partial bijections and
  their adjoints on one sequence of marks.
* [The signed orbit](../../auslander-reiten-counterexample/notes/2026-12-12-123127-a-direct-finite-field-refutation-by-comparing-two-shifts.md),
  §§3–6, changes the sign of the positive self-map.
* [The Gorenstein-projective construction](2027-01-01-092504-every-reversible-counter-runs-on-gorenstein-projectives.md)
  realizes a reversible counter permutation U by syzygies.

**Strengthening.** In the third construction we can
require End̲_R(M_x)=k and

    Ext_R^i(M_x,M_x)=0        for every i>0 on every nonperiodic orbit.

In fact the graded Hom in the singularity category from
M_x to M_y is supported in

    ⋃_{j∈ℤ : U^j x=y} [jh−w,jh],                                      (6)

and nonzero at every jh indicated, for fixed h>2w+1.
We keep the fixed algebra, effectivity and size assertions
in the sense of that theorem with exponent **9** in
place of 6, using a different R. In particular

    Ω^h M_x ≅ M_{U x},              dim M_x ≍ ∏_i(1+x_i)^9

where x_i are register values.

### The two endpoint charts

We detail why the zero and positive tests for the
counter still work after changing the sign. Use the
square C and its marks N_m from §2 of the counter
operations. These are the square and marks of §3 of
the signed orbit. The letter C is local to the present
section. Recall that C has three blocks

    A⊗A₀  ←  A₀⊗A₀  →  A₀⊗A,

with A₀ the common and A the full finite nonpositive
dg category. Let P_m denote the ordinary marked cycle
of length m in the notation of the signed orbit, with
one root and m states. The mark N_m is the diagram
obtained from P_m⊠P_m with identity transitions.

Put T=C⊗A and Y_m=N_m⊠P_m. Use the two readings r,s
from T-modules to C-modules of §3 there. The first
evaluates the last coordinate at the root. The second
evaluates the second coordinate of the left face at
the root and makes a square with the last coordinate.
They agree at the common root. Both take Y_m to N_m.

On C use exactly the zero and positive charts z,v
of the counter operations, including the two extra
common-coordinate tests in (2) of that proof. On T
use the corresponding charts as follows. In the
first two coordinates impose the same conditions
at every vertex of the remaining coordinate. In the
last coordinate impose invertibility of the links
and the specified matrices, and impose the same
zero or positive tests for the full action there.
Equivalently include the matching chart tests on
rY and sY as well. All these tests are cones on
projectives by the matrix calculation of §4 of the
signed orbit and §2 of the counter operations,
allowing inverses cleared by block matrices. The
zero chart has ordinary modules sums of Y₀, since
only root spaces remain and all links and transitions
are identified. The positive chart contains every
Y_m for m>0. At either chart both readings land
in the corresponding chart for C.

The images of the two charts on T are mutually
orthogonal in all degrees. Use first the orthogonality
over C of §2 of the counter operations at every pair
of vertices in the last factor. The finite diagonal
resolution of A computes the remaining maps by cones
from these zero terms. This works on unbounded modules.

Insertion in all coordinates identifies the preimages
of the positive charts with the positive charts by
the substitution and recovery in §§4,6 of the signed
orbit. For T one uses the insertion and image tests
also on the last full action. One can first work on
the ordinary actions, then with the derivative calculation
in each coordinate, exactly as there. Preimages of the
extra common-coordinate tests are perfect tests by
substitution. The insertion equivalences on the two
endpoints commute with r,s and their root agreement
since insertion fixes the root and uses just the actions
of one coordinate at a time. The restrictions to the
preimages respect the same readings.

### The crossing

Replace C as the input to the three-copy lift by
the finite directed triangular dg category Ĉ of
§3 of the signed orbit. Its objects of representations
are triples (X,Y,f) with X over C, Y over T and
f:Q'⊗_C X→Y for the perfect crossing Q' there. To
recall the construction, write Δ for the diagonal
of C, W₀ for the pair of vertex projectives at the
common root and ! for the exchanged bimodule
projective dual. Induction along a reading a on the
output side is denoted by a₊. The crossing is

    cone(r₊Δ! → r₊W₀ = s₊W₀ → r₊Δ ⊕ s₊Δ),

meaning the cone of the composite with signs +,−
on the two multiplications and dual multiplication
on the first map. On proper objects its arrow
complex is

    fib( H_C(X,rY) ⊕ H_C(X,sY) → D H_C(rY,X) ),

where H denotes derived Hom. The marked triples H_m
have endpoints N_m,Y_m and the arrow of the two
identities. The calculation in §3 of the signed orbit
gives mutual orthogonality and

    H^* H_Ĉ(H_m,H_m) = k in degrees 0,−1 only.

Use the two chart conditions at both endpoints
separately, inducing the tests to Ĉ. By the paragraph
on compatibility with localization in that same §3,
insertion on the endpoints lifts to the triangular
categories. Indeed the extension of Δ is the localized
diagonal, extension commutes with ! on perfect
bimodules and root multiplication is preserved. Since
r,s restrict and commute with insertion, the crossing
composites agree after these localizations. This gives
the equivalence from the two preimage conditions to
the two positive conditions and takes H_m to H_{m+1}.

We need orthogonality of the **whole** zero and positive
charts on Ĉ. The two endpoint Hom complexes already
vanish in either direction. In the mapping fiber for
triples it remains to prove

    H_T(Q'⊗_C X,Y)=0

when X,Y have opposite chart conditions. For the two
diagonal terms use rY,sY and the orthogonality over C.
For the exchanged dual term we must check

    H_C(Δ!⊗_C X,rY)=0.                                                (7)

We give details to avoid using finite-dimensional
trace duality on two unrestricted modules. If X=N₀,
the k-dual of (7)'s complex identifies with H_C(rY,N₀)
for any Y. If rY=N₀⊗V for an arbitrary vector space V,
(7)'s complex identifies with Hom_k(H_C(N₀,X),V).
These two identities follow on vertex pairs from
finite-dimensionality of the spaces of N₀, then on
the finite diagonal using cones and the exchanged
dual. For example a pair giving Hom_k(X_i,Y_j')
before exchange gives Hom_k(X_j,Y_i') afterwards,
where Y'=rY. The first identity also suffices for
X any sum of N₀ by taking products. Thus (7) holds
for all ordinary endpoint modules by the description
of the zero charts.

The truncation argument of §4 of the signed orbit
works here on the endpoints, both nonpositive. In
detail Δ!⊗_C− has uniformly bounded amplitude by
its finite cells, so the orthogonality of the standard
t-structure discards the high tail of the target for
a bounded source and bounded-below target in each
degree. Finite truncations are handled by the ordinary
case and triangles. Use the homotopy colimit of upper
truncations for a bounded-below source, then discard
a sufficiently negative source tail in each degree
when the target is bounded below. Finally use the
homotopy limit of lower truncations in the target.
The tests on these two endpoints are on cohomology
so the truncations preserve them. This proves (7)
without a connectivity assertion for Ĉ itself.

### The lift and the ordinary algebra

We have precisely the two orthogonal chart images and
the preimage equivalence required in §§3–4 of the
counter operations. Apply the three-copy lift with
its excluded input and output conditions there. The
marks now are

    H_m^{⊠3} ⊠ Z_*

with the fixed eleven-vertex auxiliary of that proof.
Their graded endomorphisms are nonpositive with degree
zero k, since Z_* likewise has self-maps in degrees
0,−1 only. Their total cohomology dimensions are
≍(1+m)^9 in a common range. Indeed N_m has size
≍(1+m)², Y_m has size ≍(1+m)³, and the triangular
mark has these two vertex restrictions. Models on
the two blocks with the indicated arrow can be
taken with the given ordinary endpoints by taking
a finite cell model of the crossing, so that its
tensor with N_m is projective as a dg module on
the output side up to a finite cell filtration.

Use these marks for every register in §§2–5 of
the Gorenstein-projective construction, with the
same finite control states and rules. Denote the
resulting dg marks by E_y, the line embedding by I
and its images by X_y=I E_y over the ordinary directed
algebra Γ. As there put R=Γ⋉L and inflate X_y to R.
Use a common sufficiently high syzygy cut b to get
the modules M_y. The degree shift h in the line
construction may be taken arbitrarily large. In the
singularity map formula (6) of that proof a difference
j of the two iteration indices contributes only if
U^j x=y, and then it contributes the self-map space
of the corresponding E in degree t−jh at shift t.
These spaces are supported in [−w,0] with k in
degree zero. This proves (6) here and the assertion
about endomorphisms and self-extensions. All the
size estimates there use the exponent only through
the sizes of the initial marks and bounded change
in one step. Thus they hold with exponent 9.

## 4. A two-sided orbit and the first reduction

Fix an infinite computably enumerable complete set W
of nonnegative integers including zero. Take the
first permutation T of [the reversible counter](2027-01-01-092052-a-reversible-counter-with-a-fixed-orbit-of-undecidable-membership.md),
at proved/agent status. It has checkpoint configurations
q_m at the same state, with register contents m,0,…,0.
On the orbit through q₀ these occur precisely at distinct
nonnegative times j_m for m∈W, and j_m≥m since a step
changes a register by at most one. The orbit is
nonperiodic.

Use two copies +,− of the system, and three phases.
In phase zero perform T on the plus copy and identity
on the minus copy. In phase one swap q₀⁺ and q₀⁻
and fix the rest. In phase two perform identity on
the plus and T⁻¹ on the minus copy. Advance phase
cyclically after each operation. These are total
reversible elementary rules, since T⁻¹ uses the
inverse elementary rules and the swap partitions
the checkpoint state using zero and positive tests
on all registers. Write U for the resulting one-step
permutation, x for q₀⁺ in phase zero, and q_m^±
also for the corresponding phase-zero points.

Reading every third step, x goes forward along the
original T-orbit in the plus copy. Its first predecessor
at a distance of three steps is q₀⁻, and the earlier
predecessors in phase zero follow the same forward
T-orbit in the minus copy. Consequently for m≥1 the
only occurrences of q_m^± on this orbit are

    U^{3j_m} x = q_m⁺,           U^{−3(j_m+1)} x = q_m⁻       (m∈W).    (8)

Apply §3 with this U. Take M=M_x, satisfying (5).
The dimensions of Ω^{−j}M are unbounded for j≥0 by
the negative times in (8) and the size estimate of §3.
For the first family take

    K_m = M_{q_m⁺} ⊕ M_{q_m⁻},                     m≥1.

For these targets the groups in (2) are computed
by (6), using that Ω corresponds to the shift [−1]
in the singularity category. If m∉W then S is empty.
If m∈W it meets both signs, contains both centers

    3h j_m,                          −3h(j_m+1),

and is contained in the union of their intervals
of radius w. This proves the finite and infinite
alternatives of the theorem by §2.

All operations use finite linear algebra on the
fixed prime-field data and the computable marks,
and base change preserves them by the cited
constructions. On the finite cases u≥3h(j_m+1)−w.
A computable upper bound for u there would bound
the positive time of q_m from q₀ on W, giving a
decision algorithm by bounded simulation. The count
of modules is u+1 and the count of tilting complexes
modulo shift is u−ℓ+1. This gives all the claimed
bounds and degrees of undecidability for this family.

## 5. Affine dependence in fixed dimension

For a fixed-dimensional family we replace the variable
targets K_m by high syzygies of a single family of
cones. In characteristic zero the variable will be
λ=m for integers m≥1. In characteristic p>0 choose
a prime q different from p and take the enumeration
set in §4 to be

    W = {0} ∪ {q^i : i∈W₀},

where W₀ is an infinite computably enumerable complete
subset of the positive integers. Index the input
family by i≥1 and let λ be a primitive q^{i+1}-st root
of unity. Such inputs are computable as algebraic
elements, for example by factoring the appropriate
cyclotomic polynomial over the prime field and
adjoining a root of one factor. The argument applies
in any extension containing these inputs.

### A test before the line embedding

On the finite directed dg category of the marks E_y
of §3 take a perfect object D_λ given by the cone of

    f₀ + λ f₁ : D' → D''

between fixed perfect objects. We construct it so
that H^* RHom(D_λ,E_y) is nonzero on the orbit of x
precisely at the two phase-zero checkpoints in (8)
with m=λ in characteristic zero and m=q^i in
characteristic p. In either case this means there
are no such points at all on a negative instance.

Use only the two phase-zero checkpoint states in the
direct product over states, making identical tests
in both. For each register other than the input use
the zero mark as source, detecting precisely zero
by orthogonality. In the input factor H_m^{⊠3}⊠Z_*
use the regular modules on the last three factors
so that these always give nonzero graded Hom. In
the first copy of Ĉ select the C endpoint, then
its left face, and evaluate its second coordinate
at the root. The remaining spaces are exactly those
of the ordinary marked P_m. All these evaluations
are represented by the corresponding vertex projectives.

Write W'=(r,b;c,d) for the cycle matrix in §5 of the
signed orbit. Here r acts at the root, d on the states,
c enters the first state and b returns the last state
to the root when m>0. The operator d is the nilpotent
forward shift on m states. For m=0 the state space
is zero. All its letters and the identity links occur
between adjacent layers. Thus any block matrix linear
in the entries of W' and the links is obtained on
evaluation by a map of sums of vertex projectives,
in reverse direction. Its cone detects failure of
that matrix to be invertible on the mark.

In characteristic zero test the matrix with outputs

    λv − b z₁,                (1−d)z₁ − z₂,              (1−d)z₂ − cv

on the root and two copies of the state space. The
two state blocks are invertible, leaving the scalar

    λ − b(1−d)^{−2}c = λ − m.

Indeed if m>0 then b d^a c is 1 for a=m−1 only.
For the positive characteristic version tensor the
root and state spaces with k^{q−1} and use the
companion matrix H of Φ_q, the q-th cyclotomic
polynomial, over the prime field. Test the outputs

    Hv − λ b z,                           (1−λd)z − cv.

At m=0 the test is invertible. At m>0 its Schur
complement is H−λ^m. Since q≠p this is singular
precisely if λ^m is a primitive q-th root. Among
the positive checkpoint values in W this selects
only m=q^i, when that value occurs. These formulas
prove the required assertion for D_λ by the
exterior Hom formula. They also give a common
finite range [−v,v] containing the possible degrees
of maps out of D',D'',D_λ to the E_y for every
configuration and λ, by bounded support of the marks
and finite cells.

### From the test to a module

Let ν_Γ be the Serre functor on the bounded derived
category of the finite global dimension algebra Γ
in §3. Put

    L'=ν_Γ I D',      L''=ν_Γ I D'',      L_λ=ν_Γ I D_λ.

These are bounded Γ-complexes, with L_λ the cone
of the image of the displayed affine map. By ordinary
projective duality on bounded complexes and full
faithfulness of I,

    Hom_Γ(X_y,L_λ[t]) ≅ D Hom(D_λ,E_y[−t])                            (9)

for derived morphisms, and similarly for the endpoints.
In particular the bound v is independent of the choice
of the large shift h. We take h larger than 2v+3
as well as 2w+1.

Inflate these objects to R and take a common large
cut c on bounded-above projective resolutions. For
each L among these objects put K(L)=coker d^{−c−1}
and K_λ=K(L_λ). For every s∈ℤ we have

    Hom̲_R(Ω^s M,K(L))
      ≅ ⊕_{j∈ℤ} Hom_Γ(X_{U^j x},L[s+b−c−jh]).                         (10)

Here b is the common cut of §3. To check signs and
the use of arbitrary targets, choose a≫0 and write

    Ω^s M ≅ Ω^{s+ha} M_{U^{−a}x}.

Stable maps from this positive syzygy to K(L) are
Ext^{s+ha}_R(M_{U^{−a}x},K(L)) by dual exactness.
The maps from X_y to M_y[b] and from L to K(L)[c]
have perfect cones by truncation. The first cones
have uniformly bounded projective range. For high
positive degrees maps from these first cones to a
module vanish, and maps from M_y to the second cone
vanish by Gorenstein-projectivity, with bounds
independent of y. Thus the group equals

    Hom_R(X_{U^{−a}x},L[s+ha+b−c]).

Use the inflated-pair formula (5) of [the Gorenstein-projective
construction](2027-01-01-092504-every-reversible-counter-runs-on-gorenstein-projectives.md#3-the-ordinary-modules-and-complete-resolutions)
and reindex by j equal to the iteration index minus a.
Initially j≥−a, but (9) bounds the needed j independently
of a. This proves (10).

We may increase b first to put it beyond all required
lower truncations of L',L'' and their shifted cones.
Choose c with 0≤c−b<h and

    1+b−c  mod h      outside the residues of [−v,v].

Then (10) gives Ext¹_R(M,K(L''))=0. For L=L_λ the
support S in (2) is empty on negative instances.
On positive instances (8)–(10) give at least one
degree within v of each of

    3h j_m+c−b,                      −3h(j_m+1)+c−b,

and no degree outside those two intervals. They have
strictly opposite signs since j_m≥1. This again
gives (1) with the two alternatives and no computable
bound on the finite u.

### The multiplication tables

Choose projective resolutions for L',L'' over R once
and lift the two fixed maps to chain maps. For L_λ
take the cone of their affine combination. Minimality
is unnecessary in this target cut. Its degreewise split
sequence of complexes gives

    0 → K(L'') → K_λ → K(L'[1]) → 0.                                 (11)

Indeed the terms of the first and third complexes
are exact near the cut, so passage to the indicated
cokernels is exact. There is a vector-space splitting
in which the R-action is affine in λ. To see this
choose representatives for the last cokernel in
its fixed projective term and lift them in the
graded sum forming the cone. For each action on
these representatives the difference from a
representative of the quotient action is a boundary
in the last complex. Lift it by a fixed linear section
of its boundary operator. Subtraction of that cone
boundary gives the correction in the first cokernel
by the affine off-diagonal entry of the differential.
Thus only the upper-right block varies, affinely.

Applying Hom_R(P⊕M,−) to (11) remains exact by the
choice of c. The resulting right End_R(P⊕M)-module
also has action affine in λ in fixed bases. In fact
write the linear lifts of a map to the last term
using the preceding vector-space splitting. The
equations for the corrections in the first term
which make this lift R-linear have a **fixed** left
side and affine right side by the block form. They
are solvable for every λ by exactness, so a fixed
linear section gives corrections affine in λ. Taking
the difference after precomposition as above gives
affine action matrices. All these choices use the
prime field, for example choosing sections over it
on the image of each fixed linear map.

Use K=K_λ in §2. Both new crossing actions are now
affine, and products of two crossings vanish. All
other structure constants are fixed. This proves
the fixed-dimensional assertions of the theorem.
The construction concerns ordinary finite-dimensional
algebras throughout the decision statements. Perfect
dg categories are used only to construct the constant
data and to verify the formulas.
