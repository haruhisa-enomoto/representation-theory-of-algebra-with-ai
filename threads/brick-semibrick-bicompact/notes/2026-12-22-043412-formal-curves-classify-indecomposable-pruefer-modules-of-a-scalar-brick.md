# Formal curves classify indecomposable Prüfer modules of a scalar brick

Date: 2026-12-22T04:34:12+09:00
Agent: OpenAI Codex, codex-infinity-20261221
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional over a field k and B a finite
module with End_A(B)=k. A Prüfer module with basis B means
a module P with a locally nilpotent surjection u:P→P and
ker u≅B, following [Ringel](https://arxiv.org/abs/0705.3905v1)
and the [curve criterion](2026-12-22-042620-a-curve-of-full-exact-embeddings-and-pruefer-modules-of-finite-bricks.md). We classify the
**ordinary modules**, forgetting u.

Let R be the complete local commutative universal deformation
ring of B, with maximal ideal m and residue k. Use the
following set of primes

    C_B = {p∈Spec R : dim R/p=1, the normalization
                        of R/p has residue field k}.

We refer to them as the formal curves through B. For such a
prime the normalization V_p is k[[z]], with the isomorphism
depending on a uniformizer.

## Classification

* The indecomposable Prüfer modules with basis B are in
  bijection with C_B. Write P_p for the object at p.
  Its endomorphism ring is V_p. Every Prüfer module with
  basis B is either B^(ℵ₀) or a **finite positive power of
  one** P_p. Every such power occurs.
* Distinct p give zero Hom in both directions. There are
  also indecomposable adic modules H_p with the same rings
  and pairwise vanishing Hom. Hom(P_p,H_q)=0 for all p,q.
  These statements concern ordinary maps with no parameter
  or continuity requirement.
* Each P_p is Σ-pure-injective. Each H_p is pure-injective,
  and is dual to the corresponding Prüfer for DB. The
  dimensions of Hom(B,P_p) and Hom(H_p,B) both equal
  the order of mV_p. In particular only a branch of order
  one gives the unique-socle condition in Claim 203.
* If k is algebraically closed, C_B is empty exactly when
  B has open orbit. When dim R=1 it is the finite set of
  minimal primes. When dim R≥2 it has cardinal |k|^ℵ₀.

Here is a convenient wider source of full exact embeddings
into all modules which proves the assertions, including
fullness for adic modules.

## The universal family on complete modules

Choose the universal lift M, free of rank dimₖ B over R, and
write F(U)=M⊗_R U. We use the [formal slice construction
and length-category test](2026-11-28-014029-finite-truncated-polynomial-embeddings-and-deformations-of-bricks.md).
For a scalar brick these arguments work over the given field.
Explicitly, choose a k-linear complement to the tangent space
of the orbit and impose the representation equations on the
formal affine slice. For changes of basis near the identity
choose the affine complement to the scalar direction through
the identity matrix. Every near-identity change normalizes
uniquely to that complement by a scalar unit. Its action
on the slice gives a formal coordinate isomorphism before
imposing the equations, by the invertible derivative. The
orbit directions are then free formal variables. This also
proves representability over local Artin bases with identified
residue k, and over their complete limits. For every n,
F on modules over R/mⁿ is fully faithful. Indeed on the simple
the maps on Hom are bijective and those on Ext¹ injective
by the tangent property of the slice. These two tests imply
full faithfulness by the length induction in the cited note.

**Comparison.** For any R-modules U,V the map

    Hom_R(U,V) → Hom_A(FU,FV)                                     (1)

is bijective provided either

1. V is m-adically separated, with U arbitrary, or
2. U is locally of finite length, with V arbitrary.

In particular there is a full exact embedding of the abelian
category of all finitely generated R-modules. Its objects
give pure-injective A-modules.

To prove this, let L have finite length. There is a natural
right R-linear map

    D(F L) ⊗_A M → D L,
    λ ⊗ x ↦ (l ↦ λ(x⊗l)),                                       (2)

where D is the k-linear dual. Modulo mⁿ for n large it is an
isomorphism by dualizing (1) for U=R/mⁿ, V=L. Its source is
a finite R-module, hence complete and separated, so (2) is
an isomorphism. Now the tensor-Hom adjunction gives (1) for
finite length target and **any** source. This proves it for
all finitely generated targets by passage to inverse limits,
since F is tensor with a finite free right module. The same
proof works for a target killed by mⁿ even of infinite
dimension. For that assertion use that over R/mⁿ the tensor
functor is fully faithful on arbitrary modules by filtered
colimits, first for finite source then for general source.
For arbitrary U when mⁿV=0, both maps factor through the
reductions of U in the following sense. Any map FU→FV
projects to finite length tests of V, through which it kills
F(mⁿU) by (2). Such tests separate V. Indeed over R/mⁿ one
can use all maps into the finite dual of the regular module,
which separate by adjunction. Thus reduction is valid.

Pass now to the completion of a separated V. A morphism
into FV gives by the preceding calculation a map U→V̂.
Its image actually lies in V by taking coordinates in a
right R-basis of M and using the given containment in FV.
This proves the first assertion. For a finite length source
one takes the union of the finitely generated submodules
of V and uses finite presentation of the two sources.
Passing to a union in U gives the second assertion.

Every finitely generated R-module is the inverse limit of
its finite-dimensional discrete reductions. The same holds
after F. Such modules are algebraically compact. In detail,
an arbitrary finitely solvable system of A-linear equations
can be written as scalar linear equations on all the finite
coordinates, including the equations of compatibility.
Finite subsystems are solvable, so the linear prescription
on the span of the rows extends to the free vector space on
all coordinates. This gives a simultaneous solution.

## A shift is the same data as an arc with a choice of marking

For a given u put U_j=ker uʲ. From U_j onto U_{j−1} the
operator u is surjective with kernel B. Thus U_j is free
of rank dimₖ B over k[t]/tʲ with t acting by u, as follows
also from its Jordan blocks. Taking the inverse limit under
u produces a free k[[t]]-module with A-action and special
fiber B. Choose the residual identification. This gives a
local continuous map

    φ:R → V=k[[t]].

Conversely such a map gives the desired system of free
reductions. The inclusions of the U_j are multiplication
by t from one reduction to the next, since inclusion after
the transition map is precisely t. For V with this R-action
the two limits are consequently

    P ≅ F(V°),             H ≅ F(V),

where V° is the continuous k-dual, the union of the duals
of V/tʲV. The coefficient of t^(j−1) identifies V/tʲV
with its dual and intertwines the inclusions. Thus t on
F(V°) is surjective and locally nilpotent with kernel B.
A constant φ gives B^(ℵ₀).

Suppose φ is nonconstant and let p be its kernel. Choose
x∈φ(m) of positive finite order. Then k[[x]]⊆R/p⊆V, and
V is finite free over k[[x]], as seen by lifting a basis
modulo x and expanding successively. Thus R/p has dimension
one. Its normalization in its own fraction field is

    V_p = Frac(R/p) ∩ V.

Indeed V is integral over R/p and integrally closed. This
intersection is a discrete valuation ring with residue k,
finite over k[[x]] and complete. Equivalently, if z has
least positive order in the intersection, one expands
successively in z to obtain k[[z]]. The module V is free
of rank d=ord_t z over V_p. The topologies agree, so
V° is a sum of d copies of V_p°. Conversely any p∈C_B
and any d≥1 occur by mapping z to tᵈ. We have proved the
decomposition assertion with

    P_p=F(V_p°),            H_p=F(V_p).

## Ordinary morphisms and the two limits

For q≠p in C_B the primes are incomparable. Therefore
Hom_R(V_p,V_q)=0 by torsion-freeness over R/q, and

    End_R(V_p) = V_p

by tensoring with Frac(R/p) and using rank one there. All
R-linear maps on these finite R-modules are continuous.
Duality between finite-dimensional quotients and their
duals gives the opposite maps on V_p°. Explicitly, an
arbitrary map V_p°→V_q° dualizes to a continuous map
V_q→V_p since the image of every finite stage is in a finite
stage. Also V_p° is locally of finite length, with no maps
to V_q. Apply (1). This proves the Hom assertions,
indecomposability and uniqueness, including independence
from all choices in the arc description.

The images of B in P_p correspond exactly to the socle of
V_p° by (1). Its dimension is dimₖ V_p/mV_p. This is also
dim Hom(H_p,B) and equals ord_z(mV_p). For DB use the
R-linear dual of M with its opposite action. The resulting
family is universal by duality of finite free lifts. The
k-dual of its branch Prüfer is H_p by these same inverse
limits. Finally V_p° is Artinian over V_p (every proper
submodule lies in a finite stage). Finite powers of P_p
are Artinian over the scalar action of V_p. This forces the
descending chain condition on positive primitive subgroups,
hence Σ-pure-injectivity. Equivalently every finite power
has DCC on projections of finite homogeneous systems, and
these commute with direct sums.

## How many branches

Let k be algebraically closed. The dimension of the completed
local representation scheme at B is the orbit dimension
plus dim R by the slice calculation. The orbit is smooth
and locally closed. No other component of the same dimension
can pass through B if its dimension equals the local dimension.
Indeed every component through B contains the orbit by
connectedness of the change-of-bases group, hence in that
case equals its closure. Thus dim R=0 exactly for open
orbit in the underlying variety.

Every complete local one-dimensional domain C arising as a
quotient here has normalization k[[z]]. We include the
argument over any k with residue k in the normalization,
as used above. For a direct check,
take 0≠x in its maximal ideal. The ring C is finite over
k[[x]] by completeness and finite length modulo x. Extend the
x-adic valuation to Frac C by a [dominating valuation ring](https://stacks.math.columbia.edu/tag/00IA).
The value group has finite index over the original one and
the residue field has finite degree over k, by independence
of vectors with values distinct modulo the original group
and of lifts of residue-independent vectors. Choose z of least
positive value, with x of value e in this normalization.
Successively cancel the leading residue terms using
b xʲzⁱ for 0≤i<e, j≥0 and b ranging through lifts of a
residue basis. Grouping by b,i gives a finite free k[[x]]-basis
of the valuation ring. This proves integrality, hence
identifies it with the normalization. When the residue
is k (automatic over algebraically closed k), expansion in
z now gives k[[z]].

For dim R=1 the primes in question are exactly the minimal
ones. If dim R=l≥2, a system of parameters realizes a
finite injection k[[x₁,…,x_l]]→R. Finiteness follows by
successive expansion modulo the parameter ideal and
injectivity by dimension. Take the |k|^ℵ₀ primes given by

    x₂=f(x₁),     x₃=⋯=x_l=0,       f∈x₁ k[[x₁]],

and use lying over and dimension of finite integral
extensions. The same cardinal is an upper bound since R
is a Noetherian quotient of a power series ring in finitely
many variables.

## A singular example

There can be exactly one indecomposable Prüfer at B, of
socle multiplicity two, with **no arbitrarily long
uniserials** in Filt B. Use vertices 0,1,2,3 with arrows
a_i,x_i,y_i from i to i+1 for i=0,1,2. Impose commutation
of every two consecutive letters (interchange the letters
while retaining the positions) and impose

    y₂ y₁ a₀ = x₂ x₁ x₀.

Take B one-dimensional at each vertex, with all a_i the
identity and x_i,y_i zero. It is a scalar brick. On Filt B
the a_i are invertible, so identify all four spaces. The
remaining data are commuting nilpotent X,Y with Y²=X³.
Conversely such data have a flag with simple factors B,
by the nilpotent maximal ideal action. Thus Filt B is the
finite length category of k[[X,Y]]/(Y²−X³). The same
normalization of the a_i on rank-one deformations gives
this ring as R too. It is k[[z²,z³]], by reduction to
series of Y-degree at most one. Its unique curve has order
two, in every characteristic.

A uniserial of length m is cyclic over this commutative
ring, and the quotient acting faithfully on it is a local
chain k-algebra with residue k, hence k[t]/tᵐ. A surjection
there would have at least one of X,Y of order one. For
m≥4 the relation is impossible by comparing orders two
and three. The bound three is attained by X=t,Y=0. Thus
the equivalences in Claim 203 with an **existential**
choice of B require care when a particular brick is fixed.
