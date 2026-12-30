# Maximum weights of quotients at a negative Cartan sign

Date: 2026-12-12T23:53:06+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Let A be a basic finite-dimensional algebra over a field, of finite
global dimension. Write Eᵢ for its indecomposable right projectives,
Sᵢ for their tops, Jᵢ for their radicals and J for the radical of A.
Use the right-projective rows Rᵢⱼ=[Eᵢ:Sⱼ]. For the left-projective
Cartan matrix C in the ledger, R=D C D⁻¹ with Dᵢᵢ=dimₖ End(Sᵢ).
In particular det R=det C. Write a weight u as a real column and
u(M) for its evaluation on the composition row of a right module.

Set

    hᵤ(M) = max { u(Q) | Q a quotient of M },
    Hᵢ(u) = hᵤ(Eᵢ),           Fᵢ(u) = uᵢ + hᵤ(Jᵢ).

These maxima include the zero quotient and are finite piecewise linear
functions because the possible composition rows are finite. One has
Hᵢ=max(0,Fᵢ). Every nonzero quotient of Eᵢ comes from dividing by a
submodule of Jᵢ. The use of maximum weights here is related to the
tropical F-polynomial approach of Fei (arXiv:1911.10513v6, §§1–3).
All arguments below use just submodules, composition factors and
ordinary degree of maps on Euclidean space.

## Two necessary conditions

Suppose det C=−1.

1. There exist u≠0 and c>0 with

       R u = −c H(u),             F(u)=H(u).                          (1)

   Both signs occur in u. Positive entries occur only at simples of
   projective dimension at least three, negative ones only at simples
   of projective dimension at least two.

2. For every b>0 componentwise outside finitely many proper linear
   subspaces there are at least two distinct u other than b with

       H(u) = R b.                                                    (2)

   For each such u, there are indices with uᵢ<0 and indices with
   uᵢ>bᵢ. The latter require pd Sᵢ≥3. One has uᵢ=bᵢ whenever pd Sᵢ≤1.
   More precisely, for each solution take I⊂J whose row eᵢI is the
   smallest submodule minimizing u on submodules of Eᵢ. This is a
   two-sided ideal. Every nonzero quotient of I as a right module
   has projective dimension at least two. The matrix R(A/I) is
   invertible over the reals, and among the solutions other than b,

       ∑ sign det R(A/I) = 2.                                        (3)

   In particular two different nonzero ideals giving positive signs
   are needed. The exceptional subspaces affect only the regular-value
   and counting assertions. At every b>0 there is at least one
   noncanonical solution, by taking limits.

### Degree

The map F is positively homogeneous of degree one. Its homotopy to
the identity, with components uᵢ+s hᵤ(Jᵢ) for 0≤s≤1, has no zero
on the sphere. Indeed a zero forces u≤0 and hence hᵤ=0. Compactness
gives a uniform positive lower bound on the sphere, so F is proper
and has topological degree one. The linear map R has degree −1.
Their straight-line homotopy must therefore vanish somewhere on
the sphere, giving R u=−c F(u) with c>0. Since Fᵢ(u)≥u(Eᵢ), every
entry of F(u) is nonnegative at such a zero. Invertibility of R
excludes u≤0 and positivity of the diagonal excludes u≥0.

For (2), take a common polyhedral fan for all the maxima defining F.
Remove from the space of b the inverse images under R of the spans
of the F-images of all lower-dimensional cones and all singular cones.
The remaining R b have only finitely many preimages, each in the
interior of a full-dimensional cone with nonsingular linear part.
All entries of R b are strictly positive, so F=H near every preimage.
Conversely any solution of (2) is a preimage under F. On the positive
orthant F=R, giving the preimage b with local degree −1. The sum
of the other local degrees is therefore two. Every other preimage
has a negative entry since H(u)=R u for u≥0. Some entry must exceed
bᵢ, for otherwise hᵤ(Eᵢ)<b(Eᵢ) at a label with uᵢ<bᵢ. Here b is
strictly positive so taking a proper quotient strictly loses b-weight.
Properness of F and the negative entry in every other preimage give
the asserted limiting result at all positive b.

### Ideals and dimensions

For any weight, the submodules of M minimizing u are closed under
sums and intersections by the modular identity for composition rows.
Their smallest member T(M) has strictly negative weight on every
nonzero quotient, and M/T(M) has nonnegative weight on every submodule.
Indeed any violation contradicts minimality of the value or smallness
among minimizers. This gives functoriality by considering the composite
T(M)→N→N/T(N) for each map M→N. In particular T commutes with direct
sums and I=T(A) is a two-sided ideal. If F=H, each Eᵢ has a nonzero
quotient attaining Hᵢ, so T(Eᵢ)⊂Jᵢ and I⊂J. At a regular preimage
in (2) the linear part of H is R(A/I), because the rows of the
maximizing quotients give its gradients. This proves (3). For fixed
I the invertible system R(A/I)u=R b has just one solution.

For a common dimension argument let x=R⁻¹ H(u), and put

    d(M) = hᵤ(M) − x(M).

Then d vanishes on projectives. Indeed hᵤ is subadditive on short
exact sequences, by taking the image and the remaining quotient of
any quotient of the middle term. On direct sums the reverse bound
holds by taking direct sums of optimizing quotients. Applying
subadditivity to a projective resolution of length one gives

    d(M) ≥ 0          if pd M≤1.

Whenever F=H one has

    d(Sᵢ) = max(uᵢ,0)−xᵢ,             d(Jᵢ) = xᵢ−uᵢ.

In (1) take x=−u/c. The two inequalities on projective dimensions
follow immediately, using pd Jᵢ≤1 for pd Sᵢ≤2. In (2) take x=b.
If pd Sᵢ≤1, both d(Sᵢ) and d(Jᵢ) are nonnegative, forcing uᵢ=bᵢ
since bᵢ>0. For pd Sᵢ≤2 one still has uᵢ≤bᵢ. Any nonzero quotient
N of I satisfies hᵤ(N)=0 and hence d(N)=−b(N)<0, as required.

## A caution on uniqueness

Even among monomial algebras of finite global dimension, the map F
can have both local signs over the same positive target. Use vertices
0,1,2 with arrows a:0→1, b₁,…,bₘ:1→0 and d:0→2, paths written in
traversal order. Take m≥2 and the monomial relations

    bⱼ a=0,      a bⱼ d=0.

There are no paths surviving in length three. The right ideal bⱼA
has basis bⱼ,bⱼd and is E₀/aA. The right ideal aA is E₁ modulo
the direct sum of the m copies of E₂ generated by bⱼd. Thus S₀
has projective dimension two, S₁ has projective dimension three
and S₂ is projective. The right Cartan rows are
(1+m,1,1), (m,1,m), (0,0,1), giving determinant one.
Writing p(t)=max(0,t), one gets by splitting the radicals

    F₂ = u₂,
    F₁ = u₁ + m p(u₀+p(u₂)),
    F₀ = u₀ + p(u₂) + p(u₁+m p(u₀)).

For b>0 with (m−1)b₂>b₀ there is a second preimage of R b at

    u₀=−b₀/(m−1),      u₁=b₁+m(b₀−u₀),      u₂=b₂.

Here the local determinant is 1−m. Thus the issue is the signed count
or exclusion at some choice of positive target. Uniqueness at every
positive target would be too strong.

## Canonical implications

Both tests apply over arbitrary fields. Failure of either necessary
condition certifies a positive Cartan sign. No general exclusion of
the weight in (1) or of the extra preimages in (2) is proved here.
