# Three copies of a circle and a comparison in just two degrees

Date: 2026-12-25T13:12:19+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

We can use the same module three times in place of a sphere,
a lifting class and a periodic direction. Two copies form the
join. The third copy supplies the entire last comparison

    k² → k            in degree zero,           (a,b) ↦ a−b,
    k² → k²           in degree one,            (a,b) ↦ (a−b,a).

**There is no field assumption in this step.** The ordinary
Kronecker and tree inputs below still require an infinite
motion. This distinction matters over finite fields.

Use finite left modules over finite-dimensional k-algebras.
Write [U,V] for all ordinary Ext groups including degree zero.
In the first version assume an R-module M with

    [M,M]=k·1 ⊕ k·x,     |x|=1,       Extⁱ_R(M,R)=0  (i>0),            (1)
    dim eM=1 for some idempotent e,
    Hom_R(M,Q_j)=0               (j=0,1,2,3),                            (2)

where Q is a projective resolution of M. We construct Γ and
an ordinary Γ-module Z such that **Ω⁴Z violates ARC**.
No other test on the resolution is needed beyond (1),(2).
We call a module with (1) a circle with zero positive regular Ext.

For the proof we give the complete operations and specify
which elementary long exact sequences from [two evaluations](2026-12-25-130420-two-evaluations-replace-a-bimodule-lift.md)
apply. The use of a fixed module on one arm, using the space at
an idempotent, occurs also in [the two axes](2026-12-16-153307-the-two-axes-are-a-wedge-of-arbitrary-derived-endomorphism-algebras.md#2-the-wedge)
(proved/agent). Here the two actions on first extensions
will be the diagonal and a single axis.

## 1. Join two copies, then remove the scalar

Use two copies of M in the ordinary join. Thus A is the
algebra of diagrams with ends over R and middle over R⊗R.
The arrows insert the missing copy of M before mapping to
the middle. Put X=(M,M,M⊠M) with identity arrows, where
⊠ denotes external tensor product over k. As in
[the join calculation](2026-12-25-130420-two-evaluations-replace-a-bimodule-lift.md#6-how-to-meet-the-hypotheses),

    [X,X]=k·1 ⊕ k·c,    |c|=3,        Extⁱ_A(X,A)=0   (i>2).

In fact the only class missed by the two ends in the middle
is x⊠x, contributing c one degree later. Use I the injective
for the idempotent e on the first end, so [X,I]=k·u in
degree zero by evaluation on the line eM.

Take the one-point coextensions

    B=A[X],        C=A[I],            A[J] = ( A   0 )
                                              ( J*  k )

with * denoting k-duality. A module over A[J] is a map
Y→J⊗V with Y over A and V a vector space. Write L for
the new injective X→X over B, P for X→0 over C, and
r:B-mod→C-mod for composition with u on the output. The
[one-point sequence](2026-12-25-130420-two-evaluations-replace-a-bimodule-lift.md#1-remove-the-identity)
gives

    [P,rL]=k·c' in degree 3,       [P,P]=[X,X],       [L,L]=k.
    Ext^{>2}_C(P,C⊕rB)=0,          Ext^{>4}_B(L,B)=0.                   (3)

Indeed mapping P to rL compares [X,X] with [X,I], removing
just the common scalar by u.

## 2. The two readings of the third copy

Use H the algebra of arrows of R-modules, E=(M→0) and
I₀=(eR)*. Choose an identification eM=k. Let u_N:N→I₀⊗eN
be the natural evaluation map, adjoint to the identity of eN.
It sends n to the function a↦an on eR. In particular
u_M:M→I₀ is fixed. The exact functor from R-modules to
H-modules is

    Ψ(N) = ( N ⊕ (M⊗ₖ eN) → I₀⊗ₖ eN ),        map (u_N,−u_M⊗1).

Both components are exact in N. On the second summand
we keep only the vector space eN and put copies of M on
it. This simple operation replaces the twist of a periodic
module. The first extension becomes zero under this reading
since every short exact sequence of vector spaces splits.

Mapping E into an arrow J→K compares [M,J] with [M,K] by
the length-one resolution of the source simple of an arrow.
Thus

    [E,E]=[M,M],       [E,ΨM] = [M,M] ×ₖ [M,M].

The fibre product denotes pairs with equal constant term.
Indeed at ΨM the target contributes only k in degree zero,
and the arrow subtracts the constants. Let g:E→ΨM be
diagonal on the source. Then

    g x=(x,x),                  Ψ(x) g=(x,0).                           (4)

These identities follow by projection to the source entries,
which detects all the indicated classes. The two columns are a
basis in every characteristic. For the regular tests

    Ext^{>1}_H(E,H⊕ΨR)=0,      Ext^{>0}_H(E,(R→0))=0.                  (5)

Indeed both entries of a projective diagram are projective,
while ΨR has in addition copies of M at the source and an
injective at the target. Use (1) and the arrow comparison.

## 3. One extension and four syzygies

Use the ordinary algebra

    A₁=R,              A₂=B⊗R,           A₀=C⊗H,
    F₁(N)=P⊠(N→0),     F₂=r⊠Ψ,

    Γ = ( A₁       0       0  )
        (  0      A₂       0  )
        ( F₁ A₁  F₂ A₂    A₀ ).

External products of functors use the tensor product of
their bimodules. Both functors are exact. Write J_i for
induction at each of the three blocks as in the join, so
that J_i is exact, preserves projectives and is left adjoint
to evaluation. Define

    T=(M,0,0),       V=J₂(L⊠M),       W₁=F₁ M,       W₂=F₂(L⊠M).

The exact sequence J₀ W₁→J₁ M→T with zero outer terms gives

    [T,T]=[V,V]=[M,M],         [V,T]=0,
    Ext^{n+1}(T,V)=Extⁿ(W₁,W₂)=(k c'⊗[E,ΨM])ⁿ        (n≥0).            (6)

Each end acts by the corresponding reading of §2. Indeed the
sequence is functorial in the first module, while the other
action is obtained by evaluating the second induction in the
middle. Define Z by any nonsplit sequence

    0 → V → Z → Ω³T → 0.

There is exactly one line of classes by (6), generated by
c'⊗g after the displayed identification and dimension shifting.

Here are the checks needed to apply [the self-extension and
regular tests](2026-12-25-130420-two-evaluations-replace-a-bimodule-lift.md#4-why-the-extension-has-no-positive-self-ext).

* In the resolution of T formed from the two inductions in
  (6), the first three projectives receive zero Ext including
  Hom from T. The terms induced at the first end test M to
  Q_j and E to (Q_j→0). The terms induced in the middle
  test E into diagrams whose entries are sums of Q_a with
  a≤j−1. This follows by tensoring the resolution of M with
  the length-one resolution of the source simple of the arrow.
  Use (1) and (2). Thus Ω³T still has the same positive
  self-Ext, compatibly with (6). Every projective in this
  resolution is zero at the second end.
* Consequently the comparison on the extension is onto at
  zero, an isomorphism in degree one by (4), and an
  isomorphism of zero spaces in all larger degrees. The
  three long exact sequences there give Ext^{>0}(Z,Z)=0.
* Against Γ, T and V both have zero Ext above four. For V
  use (3) and (1). For T the first induction tests M against
  R, while in the middle one tests P⊠E to C⊠H, P⊠(R→0)
  and rB⊠ΨR. The bounds are 2+1, 3+0 and 2+1 by (3),(5).
  Hence Ω³T has regular Ext only up to degree one.
* The first four projectives in the induced tensor resolution
  of V receive zero Ext in all degrees from V, again by
  (1),(2). Thus in a horseshoe resolution of Z the first
  four projectives G_j satisfy Ext^{≥2}(Z,G_j)=0. The four
  projective kernel sequences give Extⁱ(Z,Ω⁴Z)=0 for i>4.
  Shifting proves both positive vanishings on Ω⁴Z.

Finally M has infinite projective dimension. Otherwise a
minimal finite resolution would have its top degree detected
by maps to R, so (1) would imply projectivity, contradicting
x≠0. Projection to the second end and restriction to R take
projectives to projectives and take Z to copies of M. Thus
Ω⁴Z is nonprojective.


## 4. How to space the projectives

There is a standard way of meeting (2). Suppose Λ is
nonnegatively graded and M is a module concentrated in
degree zero. Suppose (1) holds over Λ, dim eM=1 for
a degree-zero idempotent e, x is represented by an extension
concentrated in degree zero and every map M→Λ takes values
in strictly positive degrees. Take the ordinary
algebra of modules graded modulo l. Concretely its block
from i to j is the sum of the homogeneous parts of Λ of
degrees congruent to j−i modulo l. Use M at residue zero.

Take a minimal integer-graded projective resolution of M.
One obtains it by lifting homogeneous top generators, since
the radical is the positive ideal plus the radical of the
degree-zero algebra. Its projectives all have generators in
nonnegative degrees. Let b be the largest degree in which
Λ is nonzero and b' the largest degree of a generator in
positions zero through three. Take l>b+b'. On graded maps
the positive Ext to each projective still vanishes by
taking a homogeneous component of the ungraded calculation.
The same calculation gives (1), since the first extension
was assumed homogeneous of degree zero. For the first four
projectives the image of a map from M lies in strictly
positive degrees at most b+b', hence avoids residue zero.
This proves (2). The line is retained at the corresponding
copy of e.

### The twisted trivial extension of Kronecker

Use the [twisted trivial extension](2026-12-25-123234-two-syzygies-and-an-elementary-regular-test-for-the-change-of-period.md#two-arrows-with-no-appeal-to-translation-theory)
of the path algebra A of the Kronecker quiver. The grading
puts A in degree zero and the dual ideal in degree one.
Take M on two lines with arrows (1,s), the ideal acting
by zero. The movement of the parameter is s↦s+1 from
zero in characteristic zero or s↦qs from one for a unit
of infinite order. The two-arrow computation gives (1),
and x is represented by an extension over A. All maps to
the regular module land in the dual ideal, since that ideal
annihilates precisely itself by left multiplication.

Here l=3 works. In the projective sequence for two syzygies
the two projectives have generators in the current degree,
and the next copy of the moving module is in the following
degree. Thus b=b'=1. Equivalently take three copies of A
around a triangle and put the twisted dual between each
successive pair, with all products of two duals zero.
One can twist on the last edge alone, by changing the
identifications at the other vertices. More explicitly, if
all edges carry the same twist σ, successive changes of
coordinates by σ and σ² concentrate the total twist σ³
on the last edge. Starting instead with total twist σ
there gives the same calculation with one movement per
full circuit. Two syzygies advance to the next layer.
The first four projectives are generated at layers 0 and 1.
Only projectives generated at 2 could receive maps from M
at 0. This proves all the hypotheses by elementary ordinary
projective presentations.

### The same construction inside a tree

Take Λ=H₀⋉N and M=Y₀ from the [transpose calculation](2026-12-25-123234-two-syzygies-and-an-elementary-regular-test-for-the-change-of-period.md#4-the-second-circle-on-a-non-dynkin-tree).
Here H₀ is the path algebra and N is the bimodule induced
by the Kronecker pair. In that proof (1) holds, including
the first extension from H₀. All maps to Λ land in N since
Hom_{H₀}(Y₀,H₀)=0. Again two syzygies advance the generator
degree by one, so l=3 works.

The [test at the extending leaf](2026-12-25-130420-two-evaluations-replace-a-bimodule-lift.md#a-tree-alone-supplies-both-inputs)
is either a line in M, or a projective target J with
[M,J]=k in degree zero, before taking the cover. In the
second case take that projective with generator degree −1
in the cover, so the line survives. In general any J with
[M,J]=k in degree zero can replace the line assumption in
(2). To see this, pass to R[J] as in §1, and use the module
induced from the old vertex block,

    M' = (M,J*⊗_R M,1).

The new vector space is a line. The induced projective
resolution is exact because the duals of Tor_i(J*,M) are
Extⁱ(M,J), zero for i>0. By adjunction all self-Ext and
the tests from M into old projectives are unchanged. The
projective just at the new sink receives no Ext in any
degree by the same adjunction. This proves (1),(2) for M'.

The quiver, the two-point calculation in its Kronecker
subcategory and a movement with no return suffice. In
particular no automorphism on the whole tree is required.
