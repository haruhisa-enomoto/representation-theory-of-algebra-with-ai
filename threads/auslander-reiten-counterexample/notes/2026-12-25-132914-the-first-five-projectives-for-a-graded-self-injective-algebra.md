# The first five projectives for a graded self-injective algebra

Date: 2026-12-25T13:29:14+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let k have a unit q of infinite order. The input can be any
finite-dimensional nonnegatively graded self-injective k-algebra
Λ with Λ₀=k and Λ≠k. In particular the graded dual numbers
work. We give a construction of an ordinary algebra Γ with a
nonprojective module N satisfying

    Extⁱ_Γ(N,N)=Extⁱ_Γ(N,Γ)=0             (i>0).

It uses the [mapping torus of a grading](2026-12-10-072451-the-mapping-torus-takes-the-fibre-of-the-return-map-on-the-whole-comparison-triangle.md#2-statements)
and [three copies of one module](2026-12-25-131219-three-copies-of-a-circle-and-a-comparison-in-just-two-degrees.md),
both proved/agent. We need just the ordinary Ext part of the
first construction. We prove the regular-module test for the
second one by ordinary Ext as well. The grading does two jobs.
It separates the terms at the start of the resolution, and
scaling by q separates different degrees along the entire
resolution. The final comparison has only two degrees.

## 1. Inputs beyond the local case

More generally let B=Λ₀ be arbitrary and take a B-module S
satisfying

    End_B(S)=k,       Extⁱ_B(S,S)=0   for i>0,       dim eS=1,           (1)

where e is some idempotent in B. Regard S as a Λ-module
concentrated in degree zero. Assume

    every Λ-map S→Λ takes values in strictly positive degrees.            (2)

In the local case take S=k. For (2) the radical annihilates
the image, while every element with nonzero constant term is
a unit.

For arbitrary B one can always use the ordinary trivial
extension Λ=B⋉B*, with B* in degree one, where * is k-duality.
The pairing by evaluation at 1 on the product identifies Λ
with its dual. The ideal B* annihilates precisely B* under
left multiplication. Thus (2) holds for every S. This works
in particular for **any finite acyclic quiver** and any
exceptional representation with a line at a vertex. For
example take any indecomposable projective of its path
algebra. The component at its own vertex is k. No restriction
on the representation type of the quiver is needed.

## 2. A module with just one positive self-extension

Set b equal to the highest nonzero degree of Λ and take
l>5b. Work with modules graded modulo l. The algebra D is
the ordinary matrix algebra with block from i to j equal
to the sum of Λ_r for r≡j−i modulo l, and products from Λ.
Use S in residue zero.

Take an integer-graded minimal projective resolution P of
S over Λ and then reduce its degrees modulo l. We give
the details of the degree bounds.

* The radical is rad B plus the positive ideal. One lifts
  homogeneous top generators, taking projectives generated
  by idempotents from B, with shifts. Thus in position j
  all generators have degrees from 0 to jb, by induction
  on the kernels. These projectives stay projective after
  reduction. They are injective over D as well. Indeed one
  can extend a map after forgetting the grading and take
  the degree-zero component modulo l.
* The degree-zero part of the integer-graded resolution
  is a projective resolution over B. It is exact by
  homogeneity and has projective terms because only the
  generators at zero contribute. Hence the maps to S of
  integer degree zero compute precisely (1).
* For j=0,…,4 any map S→P_j after reduction would have to
  land in strictly positive degrees by (2), applied to
  each shifted projective after forgetting the grading.
  These degrees are at most (j+1)b<l. Thus [S,P_j]=0
  including Hom, writing [−,−] for ordinary Ext in all
  nonnegative degrees.

Let σ be the functor of precomposing actions with the
automorphism multiplying the degree-r part by q^r on
every block. It fixes S. Its action θ on [S,S] has
θ−1 invertible in all positive degrees. Indeed a map
P_j→S can read generators only at integer degrees m
divisible by l. On the part reading degree m the action
is multiplication by q^m, as one sees by the chain
isomorphism P→σP multiplying a homogeneous vector of
degree t by q^t. These parts form subcomplexes, and
the part at m=0 has no positive cohomology by (1).

Take R the algebra of the diagrams

    U → V ← σU

of D-modules. Explicitly its diagonal entries are D,D and
its lower left entry is D⊕σD with the indicated twist on
the left. The two arrows are independent. Put

    M=(S,S,1,1).

The standard short exact sequence presenting a diagram
by the two inductions has kernel induced at the target
from U⊕σU. Indeed projection from the sum of the inductions
has components 1 and (α,β,1) for the given two arrows α,β.
The kernel at the target consists of (a,b,−αa−βb).
Both inductions are exact and preserve projectives. For
self-Ext we must therefore compare

    [S,S]² → [S,S]²,           (a,b) ↦ (a−b, θa−b).

Only in degree zero does this fail to be an isomorphism.
Both kernel and cokernel there are lines. The latter
contributes one degree later, so

    [M,M]=k·1 ⊕ k·x,          |x|=1.

Testing against a projective R-module uses only projective
D-modules at either vertex, so Extⁱ_R(M,R)=0 for i>1.
Resolve the first two terms of the short presentation and
lift the injection to resolutions. Taking the mapping cone
gives a projective resolution Q of M. In position j its
components use sums of P_j, P_{j−1} and
their twists, omitting position −1. The same short
presentation gives

    [M,Q_j]=0                     (0≤j≤4).                               (3)

Indeed every component has zero Ext from S, including Hom,
in these positions. We can use e in residue zero at the
first vertex of R to read a line on M. This finishes all
use of the grading and of q.

## 3. An ordinary argument for regular Ext in degree one

We prove a general assertion over **any** field. Take M
over R with the self-Ext and regular Ext of §2, condition
(3) and a line at an idempotent e. The construction in
[§§1–3 of the three-copy argument](2026-12-25-131219-three-copies-of-a-circle-and-a-comparison-in-just-two-degrees.md#1-join-two-copies-then-remove-the-scalar)
gives **N=Ω⁵ Z** violating ARC. Here we recall the operations
and make the needed changes in the proof. For a pair Y,Y'
write h(Y,Y')≤s when Extⁱ(Y,Y')=0 for i>s.

As in [the line test on a tree](2026-12-25-131219-three-copies-of-a-circle-and-a-comparison-in-just-two-degrees.md#the-same-construction-inside-a-tree),
any module J with [M,J]=k in degree zero can replace the
line hypothesis. Inducing M to the coextension R[J] adds
the line. The induced resolution is exact since higher
Tor against J* vanishes by duality. Adjunction preserves
(3), the self-Ext and the regular bound.

### The first two copies

Take A the algebra of diagrams with two ends over R
mapping to the middle over R⊗R after inserting the
missing M by external tensor product ⊠. The join X has
entries M,M,M⊠M with identity arrows. Use the exact
sequence from the two induced ends onto X with kernel
M⊠M induced at the middle. It gives

    [X,X]=k·1 ⊕ k·c,         |c|=3,          h(X,A)≤3.

Indeed the only class missed in the middle by the two
ends is x⊠x. For projectives the end tests stop at 1 and
the middle tests at 2 by tensoring resolutions.

We will need one improvement. Let D₀→X be the surjection
from the two inductions of Q₀ at the ends. Then

    [X,D₀]=0.                                                            (4)

The end tests involve [M,Q₀], and each middle test has
this same factor. This proves (4) by (3).

Use the injective I reading the chosen line on the
first end of X, with nonzero u:X→I. Put

    B'=A[X],         C=A[I],         A[J]=( A   0 )
                                          ( J*  k ).

Use L=(X→X) with identity arrow over B', P=(X→0) over C
and let r compose with u. Here the modules over A[J] are
maps Y→J⊗ₖ V. By the [one-point sequence](2026-12-25-130420-two-evaluations-replace-a-bimodule-lift.md#1-remove-the-identity),

    [P,rL]=k·c'   in degree 3,     [P,P]=[X,X],       [L,L]=k,
    h(P,C⊕rB')≤3,                 h(L,B')≤4.

In fact the last upper bound uses h(X,A)≤3 and
h(X,X)≤3. Induce D₀ at the old block of B' to obtain
a projective D'₀ mapping onto L. It surjects at the
new vertex by evaluation X*⊗_A X→k. Then

    h(P,rD'₀)≤1.                                                        (5)

This follows from (4) and the one-point sequence, whose
other term uses [X,I] concentrated in degree zero.

### The third copy

Use H the algebra of arrows of R-modules and put E=(M→0).
Use I₀=(eR)*, choose eM=k and write u_Y:Y→I₀⊗ₖ eY for
the evaluation adjoint to the identity of eY. Take

    ΨY = (Y ⊕ (M⊗ₖ eY) → I₀⊗ₖ eY),       arrow (u_Y,−u_M⊗1).

Mapping E to an arrow compares maps from M to its two
entries. Hence

    [E,E]=[M,M],             [E,ΨM]=[M,M] ×ₖ [M,M],
    h(E,H)≤2,          h(E,ΨR)≤1,          h(E,(R→0))≤1.

The fibre product means that the constants agree. For
the bounds, both entries of each projective arrow are
projective and the target of ΨR is injective. At the
source of ΨR the extra copies of M cost only degree one.

Form Γ with two ends and a middle, using the following
exact functors from the ends to the middle,

    A₁=R,                A₂=B'⊗R,              A₀=C⊗H,
    F₁(Y)=P⊠(Y→0),       F₂=r⊠Ψ.

Thus Γ has these diagonal entries and lower blocks
F₁ A₁,F₂ A₂ in the last row. Let J_i denote induction at
block i, as in the join, and set

    T=(M,0,0),           V=J₂(L⊠M),          T'=Ω³T.

The exact sequence with quotient T is

    0 → J₀(P⊠E) → J₁ M → T → 0.                                          (6)

It gives [T,T]=[M,M] and Ext^{n+1}(T,V) equal to
the degree n part of [P,rL]⊗[E,ΨM] for n≥0. Thus the
diagonal constant times c' gives a nonsplit extension

    0 → V → Z → T' → 0.                                                  (7)

### The projectives that enter the comparison

Take projectives K_j for T from the cone of resolutions
of the two induced terms in (6). Then K_j has zero
second end and

    [T,K_j]=0                        (0≤j≤4).                            (8)

Indeed J₁ Q_j uses [M,Q_j] and [E,(Q_j→0)]. For the
middle induction resolve P⊠E by tensoring resolutions,
using Q and the length-one resolution of the source
simple of an arrow for E. In position j−1 the two
entries of each arrow tested involve only Q_a with
a≤j−1. All these tests vanish by (3).

By (8), splicing with the first three projectives in
the target as well as in the source identifies positive
self-Ext of T' with that of T. This identification
respects the action on (7), by associativity. We have
[V,T']=0 by adjunction, and [V,V]=[M,M]. The two
actions on (7) in positive degrees are therefore just
the actions on the common constant of [E,ΨM]. They
give (x,x) and (x,0) up to signs. The second entry of
the second pair vanishes since evaluation into vector
spaces splits extensions. Thus in degree one the
comparison is an isomorphism, in higher degrees both
sides vanish, and at zero the identity on V spans the
target. The [three long exact sequences](2026-12-25-130420-two-evaluations-replace-a-bimodule-lift.md#4-why-the-extension-has-no-positive-self-ext)
give Extⁱ(Z,Z)=0 for i>0.

For the regular bound we have h(V,Γ)≤4+1=5 by adjunction.
For T the term J₁ M of (6) costs at most one. In the
following table the last column adds one for the
kernel in (6) and subtracts three for T'.

    target                test from P⊠E at the middle    bound for T'
    J₀ A₀                        3+2                         3
    J₁ A₁                        3+1                         2
    J₂ A₂                        3+1                         2
    J₂(D'₀⊠Q₀)                   1+1                         0

The final line uses (5). Consequently h(Z,Γ)≤5.

Resolve V by induction from tensor resolutions of
L and M, starting with D'₀ and Q₀. Its projectives H_j
satisfy [V,H_j]=0 for 0≤j≤4 by (3) on the last factor.
Also [V,K_i]=0 for every i by the zero second end.
Take the horseshoe projectives G_j=H_j⊕K_{j+3} for Z.
We claim

    Extⁱ(Z,G_j)=0                  (i≥j+2, 0≤j≤4).

It remains by (7) to test from T'. Against H₀ use
the last line of the table. Against later H_j the
third line suffices. Against K₃,K₄ use (8) by dimension
shifting. Against later K_i use h(T',Γ)≤3. This proves
the claim, which passes to minimal projectives.

Applying Hom from Z to the successive kernel sequences
now gives Extⁱ(Z,Ωʲ Z)=0 for i>j up through j=5.
Shifting the first variable proves both required
vanishings for N=Ω⁵ Z. Finally M has infinite projective
dimension. Otherwise the last term of a finite minimal
resolution detects its length by Ext into the regular
module, so the length would be at most one. Length zero
contradicts x≠0. Length one contradicts [M,Q₁]=0, since
the last injection in a minimal resolution would split.
The projection onto the second end, followed by restriction
to R, takes projectives to projectives and Z to a nonzero
sum of copies of M. This proves that N is nonprojective.
