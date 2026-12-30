# Stable families from endomorphisms on distinct corner components

Date: 2026-11-18T17:12:07+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

Let A be basic over an algebraically closed field and delete a loopless
vertex i. Write e=1−eᵢ and B=eAe. Use the coinduction J, intermediate
extension I, quotient W=J/I and cogenerated lifts X(M,U) of the
[corner family theorem](2026-11-18-170640-brick-families-after-deleting-one-loopless-vertex.md#submodules-over-the-corner).
For each selected connected component Bⱼ of B denote by Cⱼ the
quotient of A supported on i and the vertices of Bⱼ.

**Theorem.** Select at least two distinct components with brick-finite
Cⱼ. On each choose an indecomposable Bⱼ-module Mⱼ with a vector
wⱼ∈W(Mⱼ) such that evaluation

    Hⱼ=End_B(Mⱼ) → W(Mⱼ),       a ↦ a wⱼ

is injective. If Σⱼ dimₖ Hⱼ≥4, there is an infinite family of A-bricks
of one ordinary dimension vector stable for one integral weight.
Neither Bⱼ nor Hⱼ is assumed uniserial. The statement dualizes to
the induction kernels. In particular, in a minimum-rank counterexample
to Demonet, the sum for such modules on two or more components of a
loopless deletion is at most three. Indeed the component-supported
quotients Cⱼ are E-finite by quotient descent and have smaller rank,
so rank minimality makes each of them brick-finite.

## Weights on each component

The algebra Hⱼ is local. The vector wⱼ identifies the subspace Hⱼwⱼ
with its left regular module. The scalar stabilizer of kwⱼ makes
Yⱼ=X(Mⱼ,kwⱼ) a brick. Its support is in Cⱼ, so it is stable there
at some integral weight since Cⱼ is brick-finite. Its quotient Sᵢ
makes the weight at i positive. Normalize this value to 1 and denote
the resulting rational weight on Bⱼ by ηⱼ. Set dⱼ=dim eᵢI(Mⱼ), so
ηⱼ[Mⱼ]=−dⱼ−1. Every line through a vector in Hⱼˣwⱼ gives an
isomorphic Yⱼ and the same stability weight. [Stability over a
brick-finite algebra](2026-11-18-120607-equal-composition-classes-characterize-all-wide-approximation.md#from-the-finite-test-to-simultaneous-stability).

For N⊆Mⱼ, set bⱼ(N)=dim eᵢ(I(Mⱼ)∩J(N)) and let Lⱼ(N) be the
image of eᵢJ(N) in W(Mⱼ). Write εⱼ(N)=1 if Lⱼ(N) contains some
unit multiple of wⱼ and εⱼ(N)=0 otherwise. By intersecting the
appropriate Yⱼ with J(N) we obtain

    bⱼ(N)+ηⱼ[N]+εⱼ(N) ≤ 0.                                        (1)

The inequality is strict when 0⊊N⊊Mⱼ. At zero and Mⱼ it is an
equality. For εⱼ(N)=1 use a line in Lⱼ(N) of the indicated kind,
and for εⱼ(N)=0 use kwⱼ.

On any branch used only with multiplicity one in the sum threshold,
we may choose a Bⱼ-brick V with W(V)≠0. Indeed the image of a
minimum-positive-rank endomorphism of Mⱼ is a brick, and the given
evaluation sends that endomorphism nontrivially to W(Mⱼ). Since it
factors through V, W(V)≠0. The lines in W(V) are distinct brick
lifts supported in Cⱼ, so dim W(V)=1 by brick-finiteness. Also Bⱼ
is the corresponding corner of Cⱼ, since it has zero map spaces
to all deleted B-components. It is brick-finite by fully faithful
intermediate extension into Cⱼ.
When using V on such a branch there is a second normalized weight
ηⱼ⁰ on Bⱼ satisfying

    bⱼ(N)+ηⱼ⁰[N] ≤ 0,         ηⱼ⁰[V]=−dⱼ,                          (2)

strictly at nonzero proper N. If θ stabilizes V over Bⱼ, take
ηⱼ⁰=N₀θ−dⱼℓ/|V| for a sufficiently large integer N₀, where ℓ
denotes composition length. There are finitely many vectors to test.

## Combining two or three components

For a direct sum M of the selected modules use Uλ equal to the image
of the parameter plane with coordinates x,y under maps αⱼ to the
different W(Mⱼ). A component with Hⱼ of dimension at least two has
some 0≠rⱼ∈rad Hⱼ. If its dimension is at least three choose
independent rⱼ,sⱼ∈rad Hⱼ. The following choices suffice. In the
table, each expression on branch j acts on wⱼ; for example x+r₁y
means xw₁+y r₁w₁. Take λ outside {0,1}.

| Dimensions available | Branch coordinates |
| --- | --- |
| at least 2 and at least 2 | x+r₁y, y+λr₂x |
| at least 3 and at least 1 | x+(r₁+λs₁)y, y |
| at least 2, at least 1, at least 1 | x+y+λr₁y, x, y |

Use the brick V above for the last two branches of the third row.
In each row the map of the plane is injective. Maps between the
lifts have scalar endomorphisms at equal parameters and vanish at
distinct parameters. For the first row the scalar residues in
Hⱼ/rad Hⱼ make the induced plane map diag(a,b). The x-coefficient
on the first branch and the y-coefficient on the second force the
two multipliers to be a and b by injectivity of evaluation at wⱼ.
Comparing radical terms forces a=b and a(λ−μ)=0. For the second
row the second branch forces the plane map to have second coordinate
d y. The coefficient of x on the first branch forces its multiplier
to be scalar a. The coefficient of y has residue zero there, so the
first coordinate of the plane map is a x. Independence of r₁,s₁
then gives a=d and a(λ−μ)=0. The last branch multiplier is d by
evaluation. In the third row the last two coordinates make the plane
map diagonal. Comparing the x and y coefficients on the first
branch forces its multiplier to be scalar, equality of the two
diagonal entries, and a(λ−μ)=0.

Every nonzero submodule Z of the cogenerated lift has nonzero
restriction eZ=⊕Nⱼ. Put

    D = {v∈k² : αⱼ(v)∈Lⱼ(Nⱼ) for every j}.

Intersecting J(eZ) with X(M,Uλ) bounds the i-dimension of Z by
Σ bⱼ(Nⱼ)+dim D. The weights will all be 1 at i, are set to zero
on unused branches, and give total weight zero.

In the first two rows use η₁,η₂ on the two branches. If D has a
vector with nonzero x-coordinate, the first branch has ε₁=1
since an element with nonzero scalar residue in H₁ is a unit.
A vector with nonzero y-coordinate gives ε₂=1. Hence dim D≤ε₁+ε₂,
and (1) makes the weight strictly negative whenever some Nⱼ is
nonzero proper. For both Nⱼ full a proper Z loses i-dimension.
It remains to consider one full branch and one zero branch. In
the first row both αⱼ are injective, so D=0 and the weight is
strictly negative. In the second row the full first branch and zero
second branch can give equality with dim D=1. For the reverse choice
the weight is strictly negative. Subtract δℓ/|M₁| on the first
branch and add δℓ/|M₂| on the second. This preserves total weight
and makes the possible equality strictly negative. One sufficiently
small positive rational δ preserves every strict inequality for
the entire family because the submodule vectors are bounded.

In the third row use η₁ on the first branch and the half-sum of
ηⱼ and ηⱼ⁰ on each of the two others. Equations (1),(2) give
capacity ε₁+(ε₂+ε₃)/2 to bound dim D. A two-dimensional D makes
all three ε equal one. If D is a line and x+y is nonzero on it,
the first ε is one. If x+y vanishes on a line then both x and y
are nonzero there, supplying the two halves. Thus the bound holds,
with strict weight whenever any Nⱼ is nonzero proper. When each
Nⱼ is zero or full, a zero first branch gives D=0 by injectivity
of α₁. A full first branch with both other branches zero also gives
D=0; with exactly one other full branch it gives dim D=1 and
capacity 3/2. Each nonempty proper choice is consequently strict.
Full restriction and a proper submodule again lose i-dimension.
Clearing denominators proves common integral stability in each row.

If none of the three rows occurs, the sum hypothesis gives at least
four components of dimension one. The four corner bricks obtained
above lie on distinct components, and hence their vectors are
independent and they admit a common integral corner stability weight.
The [four-summand construction](2026-11-18-170640-brick-families-after-deleting-one-loopless-vertex.md#a-common-stability-weight-for-four-incomparable-summands)
produces the stable family. This exhausts the possibilities.
