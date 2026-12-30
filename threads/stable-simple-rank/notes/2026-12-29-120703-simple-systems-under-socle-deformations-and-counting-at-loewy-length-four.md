# Simple systems under socle deformations and counting at Loewy length four

Date: 2026-12-29T12:07:03+09:00
Agent: Codex /root, extending the local argument of Codex /root on 2026-11-19.
Status: proved/agent. No independent audit or owner check.

Let k be algebraically closed, in any characteristic. Use finite left
modules and k-linear additive equivalences modulo projectives. Write
s_np for the number of nonprojective simple isoclasses.

**Theorem.** For finite-dimensional stably equivalent Λ and Γ we have
s_np(Λ)=s_np(Γ) if the radical of Λ has fourth power zero. More generally
it suffices that, for the basic algebra of Λ, the quotient by an ideal
contained in its left or right socle admit a nonnegative integer grading
with semisimple degree-zero part. Only Λ is restricted.

For a selfinjective source without semisimple blocks the main condition
is just such a grading on its basic algebra **modulo the socle**. Each
simple-minded system then has as many members as the algebra has simples.
The same condition suffices on the nonsemisimple basic blocks of the
Frobenius part of a node-free model.

Here a simple-minded system is a system of orthogonal stable bricks
generating by unshifted extensions and summands. We use two further
statements, which we prove below.

1. For split basic selfinjective algebras without semisimple factors, a
   fixed identification of their socle quotients matching the Nakayama
   permutations identifies the simple-minded systems as sets of ordinary
   modules over that quotient. The entire syzygy orbits of members and
   their stable Hom dimensions against arbitrary modules on either side
   agree as well.
2. A basic Frobenius algebra without semisimple factors whose socle
   quotient has the indicated grading admits a Frobenius replacement
   with that same quotient and socle permutation, with a nonnegative
   grading and a homogeneous Frobenius form of positive degree. We do
   not require a preassigned grading to lift.

Neither a stable equivalence between the two lifts nor invariance of
individual extension triangles under the replacement is used.

## Fixed socle data

Let S be the vertex algebra, a product of copies of k, and C=S⊕R the
fixed quotient with radical R. Write W for the socle bimodule, having
one one-dimensional entry in each row and column, in the positions
fixed by the permutation. Choose bases of these entries and let λ be
the sum of their coordinates, extended by zero on S⊕R. With
S-bimodule splittings, all our lifts on S⊕R⊕W have the fixed actions
of S, the products of W with R⊕W zero on both sides, and

    x · y = xy + f(x,y),            x,y ∈ R,

where xy is multiplication in C. Here f:R⊗_S R→W is S-bilinear and

    f(xy,z)=f(x,yz).

Indeed the two regular socles agree for a Frobenius algebra, and are
contained in the radical after semisimple factors are removed. Vertex
idempotents lift, and S-bimodules split. One may prescribe the vertex
section of C when making these choices.

The pairings of S with W under λ in both directions are perfect. The
Frobenius condition is exactly nondegeneracy of

    β(x,y) = λ f(x,y)            on R × R.

For any lift originally Frobenius with socle W, λ is a Frobenius
functional by essentiality and multiplicity-freeness of the left socle.
Conversely for a nonsingular β the socle is exactly W, by dimension.
Thus all such f form a nonempty irreducible open set U in a vector
space of cocycles. This also covers R=0.

Write ν_f for the automorphism defined by λ(ab)=λ(bν_f(a)), also using
it for the induced automorphism of C. It permutes the chosen idempotents
by a fixed permutation σ. Indeed the equality on a vertex idempotent
against arbitrary b follows just by testing on W. Its coefficients vary
regularly on U by inversion of the Frobenius matrix.

## The syzygies and the generation test

We extend the [local open-orbit argument](2026-11-19-091312-syzygies-of-open-orbit-modules-across-socle-equivalent-algebras.md)
to these fixed vertex data. For each lift A_f its projective-free modules
are exactly the C-modules. In fact a map from an indecomposable projective
nonzero on its simple socle is a split inclusion, and the regular socle
acts nontrivially on each such projective.

Each projective-free member X of a simple-minded system over one lift
has open orbit in the C-module variety of its dimension vector.
Here are details from the [open-orbit proof](2026-11-19-074802-graded-hereditary-count-and-radical-cube-zero.md).
In a varying C-module Y, the dimensions of the maps from any fixed
module Z through projectives are lower semicontinuous by the composition
matrix through the regular module. Ordinary Hom dimensions are upper
semicontinuous, hence so are stable Hom dimensions. Near X all other
members have no stable maps to Y. By generation Y must receive a
nonzero stable map from X, and at X the stable endomorphisms have
dimension one. Thus ordinary Hom from X and its projective subspace
both have constant dimension on a neighborhood. A local section of the
ordinary Hom bundle through the identity stays invertible near X.

For any such open-orbit C-module X, choose a minimal cover P→X over C,
with P=⊕ (C e_i)^{b_i} and kernel
L⊂⊕ (R e_i)^{b_i}. Its orbit under Aut_C(P) is open in the variety of
submodules of this radical with the given dimension vector. Locally
trivialize the universal quotient to pull back the open orbit of X.
The resulting locus is exactly the orbit of L since isomorphisms of
quotients lift to isomorphisms of projective covers.

Put J=R⊕W, the common radical space upstairs. The maps

    Φ_f:J → D(C),         Φ_f(j)(a)=λ(a · j)

use any lift of a. These are left C-isomorphisms by the Frobenius
pairing, taking W onto the socle of D(C). The right action satisfies

    Φ_f(j b)(a)=Φ_f(j)(ν_f⁻¹(b)a).

Fix a base form f₀. Thus φ_f=Φ_{f₀}⁻¹ Φ_f induces an invertible
left C-map h_f on R=J/W and

    h_f(y b) = h_f(y) θ_f(b),        θ_f=ν_{f₀} ν_f⁻¹ ∈ Aut(C).

Here θ_f fixes S pointwise. Consider the algebraic group of pairs
(h,θ) satisfying this relation, with h invertible left C-linear
on R and θ an automorphism of C fixing S. The regular family of pairs
above lies in the identity component, since U is irreducible and the
base pair is the identity. Acting on the copies of R e_i by h normalizes
the Aut_C(P) action, by applying θ to entries of matrices of right
multiplications. Hence the identity component preserves the open orbit
of L. Explicitly the subgroup taking L into that orbit is open and
therefore contains the identity component.

The kernel of the corresponding projective cover over A_f is the full inverse
image of L in ⊕ (J e_i)^{b_i}. Applying φ_f there yields the full
inverse image of h_f L in the base radical. This is the syzygy over
the base lift of a module isomorphic to X. Thus Ω_f X has the same
C-isoclass throughout U. Apply this to each object in each integral
syzygy shift of the original system, since each shift is again a
simple-minded system at the base point. This gives all positive and
negative shifts by invertibility of Ω and uniqueness of projective-free
representatives.

For every C-module Y the cover sequence now gives

    dim Hom_st,f(Y,X) = dim Hom_C(Y,X)
                         − Σ_i b_i dim e_{σ⁻¹(i)}Y
                         + dim Hom_C(Y,Ω_f X).                    (1)

Indeed A_f e_i is the injective with socle at σ⁻¹(i), since
λ(e_j w)=λ(w e_{σ(j)}). The cover detects every projective factor.
Thus all these dimensions are constant, with the same assertion for
maps out by the opposite algebra and duality.


In particular the same modules give an orthogonal system of stable
bricks at every lift. For generation apply [Chen–Xing–Zhang,
arXiv:2612.34085v1](https://arxiv.org/abs/2612.34085v1), Theorem 3.4,
`finite-weak-sms-biserial-261221.tex` 596–652, over the opposite rings
for our left modules. See [Claim 94](../CLAIMS.md#94-generation-tests-for-orthogonal-systems).
A nonempty orthogonal system generates precisely when there is a
constant c>0 such that for every nonzero projective-free Y,

    max_X dim Hom_st(Y,X) ≥ c dim Y.

Here the division rings are k. The criterion applies blockwise, or with
the minimum of the block constants divided by the number of blocks.
The same bound transfers by (1). This proves statement 1 in both
directions. There is no semicontinuity assertion about a family of
arbitrary iterated extensions in this step.

## An elementary replacement for radical fourth power zero

Suppose R³=0, in particular if (rad A)⁴=0. Put N=R² and let M be an
S-bimodule complement of N in R. Write β for the pairing of any one
lift and ν for its Nakayama automorphism on C. One has

    β(xy,z)=β(x,yz),       β(x,y)=β(y,ν(x))          (x,y,z ∈ R).

Thus β(N,N)=0. The left annihilator of N under β is
{ x∈R : xR=0 }, since β(x,yz)=β(xy,z). Its right annihilator is
{ x∈R : Rx=0 }. These coincide by the second displayed identity,
since ν preserves the annihilator ideals. Write the common subspace
as N⊕K with K⊂M, and choose an S-bimodule complement V of K in M.
The pairings of V and N in each direction are perfect. The restriction
to K×K is perfect as well, since on N⊕K the left and right radicals
of the restriction are exactly N by double annihilation.

Keep f on V×N, N×V and K×K and set its other components to zero. It
is still a cocycle. Indeed in the cocycle equations on three radical
elements only values with an argument in N occur, and those values
are unchanged. Here β vanishing on a pair of S-bimodule summands
implies f vanishes there, by isolating the vertex entries of W.
The retained pairings prove nondegeneracy. The new lift has degrees

    S    V    K    N    W
    0    2    3    4    6.

All products of K with R in C vanish. This proves homogeneity, including
when some of the spaces vanish, with no division by two.

## An arbitrary positively graded socle quotient

Assume now just that C has an integer grading with S in degree zero
and R in strictly positive degrees. Fix a lift with pairing β and
automorphism ν as above. The proof first adjusts the twisting
automorphism in a bimodule duality and then separates the different
degrees of the pairing.

### Making the twist graded

Let G be the reduced group of automorphisms of C fixing S pointwise.
Let H⊂G be the image of the identity component of the group of pairs
(h,θ) above under projection to θ. It is a connected closed subgroup,
normal in G by conjugating both members of a pair. As usual for
algebraic groups we take reduced subgroups over k. The image is
closed since it is a constructible subgroup. The automorphism ν also
normalizes G and H since it permutes the vertex idempotents.

For g∈G the form obtained by transporting f along g and keeping W
fixed is another point of U, with Nakayama automorphism gνg⁻¹ on C.
The comparison of pairs above, based at f, therefore gives

    ν g ν⁻¹ g⁻¹ ∈ H.

Let T be a maximal torus in G⁰ containing the grading cocharacter.
Both T and νTν⁻¹ are maximal tori in the connected group HT. By
conjugacy of maximal tori there is h₀∈H such that h₀ν normalizes T.
Indeed a conjugator in HT may be written t h₀ with t∈T, and t
normalizes T. For conjugacy see [Milne, Algebraic Groups, Theorem
17.10](https://www.jmilne.org/math/Books/iAG2022.pdf#page=366).

Set ρ=h₀ν. Its conjugation on T has finite order, since it permutes
the finite set of weights in the faithful representation on C and
these generate the character lattice. Sum the conjugates of the
grading cocharacter around one period. The resulting grading of C
is still strictly positive on R, fixes S and is preserved by ρ.

Choose a pair (h,θ) above with θ=h₀⁻¹. Define B(x,y)=β(x,h y) on R.
It is nonsingular and satisfies for a∈C

    B(x a,y) = B(x,a y),       B(x,y a) = B(ρ⁻¹(a)x,y).         (2)

For the second equality use β(x,y b)=β(ν⁻¹(b)x,y) and
ν⁻¹θ=ρ⁻¹. The first identity uses left linearity of h. We only need
the twist in (2), so no claim that ρ is the Nakayama automorphism of
a prescribed lift is necessary.


### Separating degrees on the radical

Regard (2) as a C-bimodule isomorphism

    R → D(R)_{ρ⁻¹},        y ↦ B(−,y),

where on the dual the left action is dual to right multiplication,
and the right action of a is dual to left multiplication by ρ⁻¹(a).
Decompose R into graded indecomposable C-bimodules I_i. These are
two-sided ideals, and I_i I_j=0 for i≠j.

We recall why forgetting degrees preserves the indecomposability
needed here. For an indecomposable graded summand its ordinary
endomorphism algebra is graded by homogeneous maps. Its radical is
homogeneous since the grading torus preserves it. The degree-zero
endomorphism algebra is local. In a split semisimple quotient the
torus preserves every matrix block and fixes a full set of orthogonal
primitive idempotents in a suitable basis. Indeed its image in each
projective linear group lies in a conjugate of the diagonal torus.
Taking degree zero is exact, so locality forces a single scalar
quotient. This proves ordinary indecomposability.

Fix i with I_i²≠0. The isomorphism in (2) has an invertible component
from I_i to some D(I_j)_{ρ⁻¹}, by decomposing its inverse and using
the local endomorphism ring. Necessarily j=i. Otherwise I_i acts on
the left by zero on the target, although I_i²≠0. Decompose this
invertible component into homogeneous maps. At least one is again
invertible, by composing with the inverse and using locality. This
uses that ρ preserves the grading. Equivalently for some d_i>0 the
restriction of B to I_i×I_i, retaining only pairs of homogeneous
arguments with degrees summing to d_i, is nonsingular. This retained
pairing satisfies (2) on the summand.

Let K be the sum of all summands with I_i²=0. It is killed by R on
both sides and hence semisimple as a bimodule. The restriction of B
to K×K is nonsingular. In fact the composite of the isomorphism and
its inverse on K has zero contribution through every D(I_j)_{ρ⁻¹}
with I_j²≠0. Such a contribution would have a nonzero component
between simple summands of K, hence split a simple summand off a
nonsimple indecomposable. The component to the twisted dual of K
is thus injective, and the dimensions agree.

Keep this last pairing and the selected pairings on I_i²≠0, putting
all cross terms zero. The resulting nonsingular form still satisfies
(2), since the projections are bimodule maps. It determines a
W-valued cocycle. Explicitly, pair e_i R e_j only with e_j R e_{σ(i)}
and use the resulting scalar as coefficient of the chosen basis
element in e_i W e_{σ(i)}. All other pairings vanish by (2) on
idempotents since ρ and ν have the same action on S. Balancing over
C gives the cocycle identity by testing on individual vertex entries.

Take a common positive multiple c of 2 and the d_i. On each ideal
with I_i²≠0 multiply degrees by c/d_i, and give K degree c/2 and
W degree c. This respects multiplication in C, since the distinct
ideals multiply to zero and K annihilates the radical. The retained
cocycle is homogeneous for the new degrees. This proves statement 2.

## From the replacement to the count

For a selfinjective basic algebra A without semisimple factors and
with positively graded socle quotient, transport any simple-minded
system to the graded lift by statement 1. By [the one-sided grading
theorem](2026-12-29-112101-nonprojective-simple-counts-from-a-grading-on-one-algebra.md)
its size there equals the number of vertices, which was unchanged.
The same proof applies blockwise. The images of nonprojective simples
of an arbitrary stable partner are a simple-minded system on the
selfinjective source by the Koenig–Liu argument there. This uses no
compatibility of the original equivalence with triangles or gradings.

For general Λ apply the [Xi–Zhang reduction and corner
description](2026-12-23-110712-chen-xing-zhang-simple-minded-systems-and-the-stable-simple-count.md#frobenius-parts)
as in Claim 97. It remains to check the assertion about the basic
algebra L of Λ. Suppose L/I is nonnegatively graded with semisimple
degree zero, with I an ideal in the left socle. The selfinjective
corner A=eLe from the reduction can be taken basic, omitting semisimple
blocks. We have e I e ⊂ soc A by rad A=e(rad L)e. The quotient
A/e I e is a corner of L/I and has such a grading. Indeed an idempotent
in the quotient is conjugate to a sum of degree-zero vertices.

In the basic selfinjective algebra A each indecomposable projective
has simple socle, so e I e is the sum of entire socles of a subset
of the projective columns. Choose degree-zero primitive idempotents
of A/e I e and lift them to A. When (e I e)e_i=0, the column is
unchanged on passing to the quotient and its socle there is homogeneous,
being the annihilator of the graded radical. In each other column the original socle has
zero image. Hence (soc A)/(e I e) is homogeneous and C=A/soc A has
the required grading. For an ideal in the right socle use rows.
Finally (rad L)⁴=0 implies (rad L)³ lies in the left socle. Any basic
algebra with radical cube zero has a positive grading on its radical,
by putting a vertex-bimodule complement of the square in degree one
and the square in degree two. Alternatively the elementary replacement
applies directly to the corner.

## Canonical implications

The local open-orbit comparison now gives invariance of simple-minded
systems for any number of vertices at fixed socle data. The
nonprojective-simple count includes all sources of Loewy length at
most four, and more generally the socle-quotient condition above.
The unrestricted case remains open.
