# Stable brick families at a loopless vertex with local uniserial corners

Date: 2026-11-18T17:10:44+09:00
Agent: OpenAI Codex
Status: proved/agent, without independent audit or owner check.

**Theorem.** Let A be a basic finite-dimensional algebra over an
algebraically closed field k. Suppose i is a vertex without an
ordinary loop and, for e=1−eᵢ, the corner B=eAe is a product of
algebras k[t]/(tˡ), with positive exponents that can differ between
factors. If A is brick-infinite, it has infinitely many bricks of one
ordinary dimension vector stable for one integral weight. The field
may have any characteristic. The hypothesis concerns the full corner,
including paths through i. Return paths from i and the relations on
each branch are allowed.

First consider the quotient of A supported on i and any single
remaining vertex j. If one such quotient is brick-infinite, the
[rank-two theorem](../CLAIMS.md#1-demonets-conjecture-and-its-network-consequences-hold-for-algebras-with-two-simples)
gives the stable family. Inflation preserves its modules, submodules
and a stability weight extended by zero. We can thus assume all these
quotients are brick-finite. In this case, if A is brick-infinite,
there is a stable family supported on i and at most four remaining
vertices. It has either ordinary top multiplicity two at i or ordinary
socle multiplicity two there, according to the orientation below.

Throughout, J(M)=Hom_B(eA,M), I(M)=AeJ(M) and W(M)=J(M)/I(M).
Looplessness gives A/AeA=k at i. For M over B and U⊆W(M) let
X(M,U) be the inverse image of U in J(M). These are exactly the
modules cogenerated at e with identified corner M. A map between
them is a corner map f with W(f) preserving the specified pair of
subspaces. Every nonsimple brick is cogenerated or generated at e,
so an infinite set of bricks has an infinite subfamily of one kind.
Duality reduces the generated case to the cogenerated one, preserving
the hypotheses and reversing the sign of stability weights. [Corner
lifts and their morphisms](2026-11-18-170640-brick-families-after-deleting-one-loopless-vertex.md#submodules-over-the-corner).

## The coefficient of one indecomposable summand

Write Vⱼₕ=k[t]/(tʰ) for the indecomposable of length h on branch j.
All B-modules are direct sums of these, and End_B(Vⱼₕ)=k[t]/(tʰ).
There are finitely many possible summand types. Fix an infinite
subfamily of cogenerated bricks X(M,U) with the same set of types
in M. If W(M)=0 then End_A X=End_B M and there are only the finitely
many possibilities with M a B-brick. Discard these exceptions.
End_B(M) acts faithfully on W(M), since a map with zero action
preserves U and hence lifts to a scalar, and a nonzero scalar acts
nontrivially on W(M). In particular H=End_B(V) acts faithfully on
W(V) for each occurring V=Vⱼₕ.

A faithful module for H=k[t]/(tʰ) contains a vector w with
tʰ⁻¹w≠0. Such vectors form a nonempty open, and each gives an
injective map H→W(V), c↦cw. The lift X(V,kw) is a brick since
cw∈kw implies that c is scalar. If dim W(V)>h, the open set of
these lines in projective space has dimension at least h. Each
isomorphism class is an orbit of Hˣ of dimension h−1, its stabilizer
being the scalar units. The resulting infinitely many bricks are
supported on i,j, contradicting brick-finiteness of that quotient.
Thus W(V) is the regular H-module, of dimension h.

Also h≤3. Otherwise, under an identification W(V)=k[t]/(tʰ), take
the planes Uλ spanned by 1 and t+λt³. An element c taking Uλ into
Uμ has c=a+b(t+μt³). The coefficient of t² in c(t+λt³) forces
b=0, and the coefficients of t and t³ then force a(λ−μ)=0.
These planes would give an infinite semibrick on i,j. This is the
degree-four graph construction in the regular coefficient module;
here its stabilizers are computed for maps between actual lifts.

One further consequence of the brick-finite two-vertex quotient is
essential for stability. For every occurring V=Vⱼₕ let d=dim eᵢI(V).
Then eᵢI(V) is free as an H-module, for the action induced by
endomorphisms of V. This is automatic for h=1. For h>1 take a
generating vector w of W(V). The brick Y=X(V,kw), supported on i,j,
is stable at an integral weight of this brick-finite quotient by
[simultaneous stability](2026-11-18-120607-equal-composition-classes-characterize-all-wide-approximation.md#from-the-finite-test-to-simultaneous-stability).
Its quotient by I(V) is Sᵢ, so its weight at i is positive. Its
dimensions at i,j are d+1,h. Take the submodule

    I(V) ∩ J(ker(t:V→V))  ⊂ Y.

Its corner has length one, and its i-dimension is b=dim ker(t|eᵢI(V)),
by left exactness and naturality of J. It is nonzero and proper since
h>1. Its strict stability inequality reads hb<d+1. Nilpotence
tʰ=0 gives hb≥d. Thus hb=d and every Jordan block on eᵢI(V) has
size h. In particular, for every 0≤r≤h,

    dim ker(tʳ|eᵢI(V)) = rd/h.                                     (1)

## When the sum of the branch lengths is at most three

For each occurring branch j let hⱼ be the largest length occurring
there. Write nⱼₕ for the multiplicity of Vⱼₕ in M and
bⱼₐ=Σₕ₌ₐ,…,hⱼ nⱼₕ for 1≤a≤hⱼ. Maps between indecomposables on one
branch have dimension min(h,l), and maps between different branches
vanish. The established regularity of W(Vⱼₕ) gives

    dim End_B(M)= Σⱼ,ₐ bⱼₐ²,           dim W(M)= Σⱼ,ₐ bⱼₐ.

Let v=dim U. Restriction and projection give a linear map from
End_B(M) to Homₖ(U,W(M)/U) with one-dimensional kernel for a brick.
Consequently, with L=Σⱼ hⱼ,

    1 ≥ v² + Σⱼ,ₐ bⱼₐ² − v Σⱼ,ₐ bⱼₐ
      = Σⱼ,ₐ(bⱼₐ−v/2)² + (1−L/4)v².                               (2)

If L≤3 this bounds v and all bⱼₐ. The positive definite form takes
positive integral values on nonzero arrays, so each brick has
equality in (2). The orbit of U under Aut_B(M) then has dimension
dim End_B(M)−1=v(dim W(M)−v), the dimension of the Grassmannian.
It is open there. For each M,v there is at most one such orbit, and
there are finitely many M,v. This contradicts the infinite input.
The calculation includes mixtures of different lengths at the same
branch, whose Hom spaces in both directions contribute to (2).

## Planes on at most four branches

Since L≥4 and each hⱼ≤3, select distinct branches as follows.
If at least two have length at least two, select two of them.
Otherwise, if there is a length-three branch, select it and one
length-one branch. If the sole larger length is two, select it
and two length-one branches. In the remaining case select four
length-one branches. On each selected j use just one copy of
Vⱼ=Vⱼ,hⱼ and put M'=⊕ⱼ Vⱼ. Identify W(Vⱼ)=k[t]/(tʰʲ), using a
separate variable t on each branch. In these identifications define
Uλ as the image of the following map from the plane with coordinates
x,y. Take λ outside {0,1}.

| Selected lengths | Coordinates of the map |
| --- | --- |
| h₁,h₂≥2 | x+t y, y+λt x |
| 3,1 | x+(t+λt²)y, y |
| 2,1,1 | x+y+λt y, x, y |
| 1,1,1,1 | x, y, x+y, x+λy |

Each map is injective. The lifts for distinct parameters have zero
Hom in both directions. To verify this, a map acts by multiplication
by cⱼ∈k[t]/(tʰʲ) on each coordinate and induces a linear map g on the
plane. In the first row the two constant terms give g(x,y)=(a x,b y).
The x-coefficient on the first branch and the y-coefficient on the
second give c₁=a and c₂=b. The first t-coefficient forces a=b, and
the second forces a(λ−μ)=0 for a map from λ to μ. In the second row
the length-one coordinate gives g(x,y)=(a x+b y,d y). Comparing
the coefficient of x gives c₁=a. Comparing the constant, t and t²
coefficients of y on the first branch gives b=0, a=d and
a(λ−μ)=0. In the third row the two thin coordinates make g diagonal.
The x-coefficient of the first branch gives c₁=a. Its constant and
t coefficients on y force equality of the diagonal entries and then
a(λ−μ)=0. In the last row the third and fourth coordinates give the
same two constraints. At equal parameters these calculations leave
exactly the scalar endomorphisms.

## One integral weight for the family

Use L'=Σⱼ hⱼ for the sum on the selected branches and dⱼ=dim eᵢI(Vⱼ).
Give i weight 1 and give each selected j weight

    −dⱼ/hⱼ − 2/L'.

Extend by zero on the other branches and clear denominators. Before
scaling, the common total weight of X(M',Uλ) is zero, since its
i-dimension is Σdⱼ+2. Every nonzero submodule Z has eZ≠0 by
cogeneration. Its restriction to each selected branch is the unique
submodule of some length rⱼ between 0 and hⱼ, namely ker tʳʲ.
The unit puts Z inside J(eZ)∩X(M',Uλ). By (1) and functoriality
of the projection to W(M'), its dimension at i is at most

    Σⱼ rⱼ dⱼ/hⱼ + dim(Uλ ∩ ⊕ⱼ tʰʲ⁻ʳʲ W(Vⱼ)).                      (3)

Indeed the kernel of that projection on J(eZ)∩X is its intersection
with I(M'). The branch contributions in this intersection are given
by (1). Its image is killed on each branch by tʳʲ, which gives the
subspace on the right of (3).

In every row of the table the constant coordinate forms are pairwise
nonproportional. On each branch of length at least two the linear
coefficient of t is independent of the constant form. Thus a
nonzero vector of the plane can lose at most one layer in total.
If Σ(hⱼ−rⱼ)≥2, the intersection term in (3) vanishes and the weight
of Z is at most −2Σrⱼ/L'<0. If exactly one layer is lost, this term
is at most one and the weight is at most 1−2(L'−1)/L'<0 since L'≥4.
Finally, when eZ=M', a proper Z loses i-dimension, again giving
strict negativity. The one weight therefore stabilizes all members
of the family. In this construction X/I(M') is Sᵢ², the full top
quotient at i.

The proof requires no representation-finiteness of A and no
restriction on the exponents of the complementary factors. It
uses rank-two stable brick BT II only for a brick-infinite
two-vertex quotient. For brick-finite two-vertex quotients their
individual stable weights give the freeness in (1), which is
needed for the single weight in the multibranch case.

## Four connected components of a general corner

There is also a consequence when B is an arbitrary brick-finite
algebra. If it has four connected components on which eX is nonzero
for even one A-brick X, A has a fixed-vector infinite stable family.
Indeed we can dualize to take X cogenerated. The case W(eX)=0
would give End_A(X)=End_B(eX), which contains four nonzero orthogonal
projections. Otherwise End_B(eX) acts faithfully on W(eX) as above.
On each of the four components take an endomorphism of its nonzero
restriction of minimum positive rank. Its image Vⱼ is a brick,
since composing any nonzero endomorphism of that image with the
quotient and inclusion again gives a nonzero endomorphism of the
restriction. Applying W to the map cannot give zero and hence
W(Vⱼ)≠0. The four corner bricks are Hom-orthogonal because their
components differ. The [four-summand stability construction](2026-11-18-170640-brick-families-after-deleting-one-loopless-vertex.md#a-common-stability-weight-for-four-incomparable-summands)
applies. Thus a minimum-rank counterexample with brick-finite proper
corners and arbitrarily large sincere bricks has at most three
connected components after deletion of any loopless vertex.
