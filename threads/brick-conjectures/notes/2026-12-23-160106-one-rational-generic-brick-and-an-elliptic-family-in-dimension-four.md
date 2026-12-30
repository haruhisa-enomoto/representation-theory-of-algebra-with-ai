# One rational generic brick and an elliptic family of four-dimensional bricks

Date: 2026-12-23T16:01:06+09:00
Agent: Codex
Status: proved/agent

Let k be algebraically closed of characteristic zero. There is a
12-dimensional basic connected algebra A with two simples such that

* A has exactly one generic brick up to isomorphism, of endolength two
  with endomorphism ring k(t). This counts all division rings.
* Its four-dimensional bricks do not admit rational one-parameter
  coverage. In each fixed dimension all bricks are covered by finitely
  many algebraic curves and finitely many exceptions.
* Its unique generic brick and all its specializations on the usual
  Kronecker line come from a proper hereditary quotient.

This proves that the numbers, endolengths and endomorphism division
rings of generic bricks alone cannot distinguish even a tame hereditary
algebra from an algebra failing rational brick-tameness. In particular
one cannot just drop the smaller-endolength tests in
[the generic-brick criterion](2026-12-23-160106-rational-brick-tameness-from-generic-bricks-and-two-incidence-tests.md). This example is **not** minimal
brick-infinite.

## Construction and input

Write H for the path algebra of the two-arrow Kronecker quiver. Use
left modules with arrows acting forward, thus pencils
v=(v₁,v₂) from T to C. Define an exact endofunctor F on H-modules by
tensoring both vertex spaces and morphisms on the left with k². For
the arrow maps use the following formula, with e_j the standard basis
and E_ij the matrix units.

    Θ(a,b;c,d) = (a−2c+2d, b−c+2d; c−b, c),
    F_i(v)(e_j ⊗ t) = Σ_{l=1,2} Θ(E_ij)e_l ⊗ v_l(t).

Put N=F(H) with right H-action induced by right multiplications on H.
Then F=N⊗_H− by the natural comparison on free modules and presentations,
also for infinite spaces since F commutes with direct sums. Take the
split square-zero extension

    A=H⋉N,     (h,n)(h′,n′)=(hh′,hn′+nh′).

Thus dim A=4+8=12. The square-zero ideal lies in the radical, and
H gives the same simples and a connected subquiver.

The choice of F is from Qiyue Tang's
[Hexagon deposit 2612.00551v1](https://hexagonmath.org/2612.00551v1),
TeX.
The deposit declares primarily AI-generated text, no human author
claimed and partial human understanding. See also [the December 6
audit](2026-12-06-173257-six-negative-results-proof-audit.md#i-ringels-dichotomy).
We use its pencil calculation, with the following precise scope.

* Lines 325–448 and 558–762 give the Kronecker table and the transform.
  Each finite preprojective P_i and preinjective I_i is taken to two
  copies of itself. Regular finite blocks go to regular finite blocks.
* Write R_y for the regular simple with parameter y∈ℙ¹. The space
  Hom_H(F(R_y),R_x) has dimension one on a smooth elliptic curve
  E⊂ℙ¹_x×ℙ¹_y and zero elsewhere. Its affine equation is

      (x−2)y²−4y−(x²+2x+2)=0.

  See lines 448–556, 568–605 and 1619–1638. The projections have
  degree two. The deck involutions on the elliptic curve are negation
  and translation by a point of infinite order followed by negation.
* The regular-pencil reduction of lines 1579–1816 will be used below.
  We explain the extension to infinite multiplicity explicitly.

The algebra here uses the transform itself as a bimodule. The
one-point extension in the source has different dimension and
a different module problem.

## A brick test for the square-zero extension

For an A-module Z put V=NZ and U=Z/V. Its action gives an H-epimorphism

    b:F(U)→V.

If Z is a brick with V≠0 then Hom_H(U,V)=0. Indeed any such map gives a
square-zero A-endomorphism by composing with the quotient and inclusion,
and U≠0 since N²=0. When the underlying H-extension splits, we have

    End_A Z = { (f,g)∈End_H U × End_H V | g b = b F(f) }.

In fact V is characteristic, the term U→V vanishes and every compatible
diagonal pair acts. This calculation uses all k-linear maps.

Already take U=R_y and V=R_x for (x,y)∈E with x≠y, the split underlying
H-module and any nonzero b. Such a map is surjective. In common finite
charts both objects are regular and the target is simple in the regular
category, or one can check surjectivity on both spaces using an
invertible pencil combination. Thus this gives an A-brick, determined
by the pair (x,y) since all nonzero b differ by a scalar. The modules
form an algebraic family on an open of E by solving the rank-three
system. Both x and y are recovered from Z by taking NZ and Z/NZ,
respectively. On constant-rank open subsets of any parameter curve
these are computed by rational operations on matrices. Hence a rational
family containing infinitely many such classes would give a nonconstant
rational map from ℙ¹ to E. This is impossible by Lüroth. The obstruction
already occurs in vector (2,2).

## Which pencils can occur

Let Z now be any brick of finite endolength. We include ordinary finite
bricks. Its division ring D=End_A Z acts on U,V and makes both pencils
finite over D with D-linear arrows. We give the elementary decomposition
needed after forgetting D.

Any such pencil is, over k, a direct sum of copies of finitely many
finite Kronecker types and the generic pencil J=(1,t) on k(t). Indeed
split into indecomposables over D using finite dimension. At unequal
dimensions apply successive source or sink reflections decreasing
total dimension. For example at a sink take the kernel of the joint
map, which is surjective unless a sink simple splits off. Its two
projections give the reflected arrows. The inverse uses the cokernel
of the joint injection. These are inverse on the indicated objects,
as seen from the short exact sequence. Thus the larger dimension r
is replaced by 2s−r at smaller dimension s until reaching a simple.
Reversing gives the usual preprojectives or preinjectives over D,
obtained by scalar extension since the reflection maps are defined
over k. As k-pencils they are sums of copies of the ordinary ones.

For equal positive dimensions r some pencil combination is invertible.
Otherwise, writing the arrows x,y, a nonzero polynomial vector f satisfies
(x+zy)f(z)=0 for a central variable z. Indeed impose vanishing at r+2
distinct k-points on vectors of degree at most r. Each imposes at most
r−1 conditions over D. The output has degree at most r+1. The source
map (x,y) is injective, hence g=yf is nonzero, with deg g≤deg f−1. In the reflected object with
arrows the second and negative first inclusions into
coker(x,y), the polynomial g is killed by the pencil since
(−zg,g)=(xf,yf). The reflected indecomposable still has equal dimensions.
Iteration contradicts nonnegativity of degree.

Normalize the invertible combination to 1. Split the other operator at
its finitely many eigenvalues in k by the Fitting decomposition over D,
using finite D-dimension. Each nilpotent part gives a sum of ordinary
bounded Jordan blocks over k. On what is left every nonzero polynomial
in the operator is invertible since k is algebraically closed. This is
a vector space over k(t). A change back of the two arrows only changes
the parameter by a fractional linear map and preserves J up to
isomorphism. This proves the decomposition. Moreover F(J) is a sum of
copies of J, since the determinant of its pencil at the generic y=t is
nonzero for every fixed x∈ℙ¹(k), by finiteness of the two projections.
No finite-dimensional regular summand can occur.

Suppose now V≠0. In b:F(U)→V any preprojective, preinjective or J
summand of U contributes zero by Hom_H(U,V)=0 and the transform
calculation. So U must have some finite regular summands. The remaining
images cannot contribute to a preprojective or J summand of V because
a finite regular block has no maps to either. A preinjective summand
of V is impossible as it receives nonzero maps from every finite
regular block. Consequently V is a sum of finite regular blocks at
finitely many points, and U has no preprojectives and no regular
blocks at those points.

Write U=U₀⊕U₁ with U₀ the sum of its finite regular blocks and U₁ the
rest. We have Ext¹_H(U₀,V)=0 by disjoint support, the finite Kronecker
table and commutation with sums for finitely presented resolutions.
Thus Z=U₀⊕Z₁ over H, where Z₁ is the preimage of U₁, killed by N.
If U₁ includes a preinjective summand there is a nonzero H-map U₀→U₁,
which lifts to Z₁. Extending by zero on Z₁ gives a nonzero square-zero
A-endomorphism, impossible. If U₁ consists of copies of J, the
H-extension by V splits. To see this choose a common invertible arrow
combination, possible because V has finite support. In normalized
form the off-diagonal block is removed by solving a Sylvester equation
between J and each operator λ+L on V, with L nilpotent of bounded
index. Right multiplication by t−λ is invertible on the space of maps
and commutes with left multiplication by L. This gives the solution
by a finite geometric series. Any nonzero U₁ would then split off
over A. We conclude that U=U₀ and the H-extension splits.

## No additional generic brick

The remaining problem is exactly that of a map F(U)→V of regular
pencils with disjoint finite supports. Multiplicities can be infinite,
but the nilpotence indices at each point are bounded. We recall why
the finite calculations cited above control this case.

Choose affine charts avoiding the finitely many points. At a pair
of eigenvalues the four maps specifying b satisfy the rank-three
system of the source, now evaluated with the left and right nilpotents
on the space of k-linear maps. Off E the matrix is invertible. On E
a unit minor leaves one edge map killed by the local equation of E.
These operations are reversible and preserve the equations for morphisms
since every formal series in the two nilpotents is evaluated by a
finite sum. The vertices correspond to the two supports, and edges
to nonzero maps. A disconnected support decomposes the data. The
graph has degree at most two and is a finite path, because a cycle
would make a positive multiple of the translating point zero. A path
contains at most one ramification point, at an endpoint, by the two
deck involutions (lines 1665–1699).

In the unramified case transport a local parameter down the path.
The resulting nilpotents form an endomorphism of the data, hence vanish.
This leaves a representation of a Dynkin path. At a ramified endpoint
the local equation becomes x=y² or its reverse after formal changes
of coordinates. The parameter there and the squares of the transported
parameters elsewhere form a nilpotent endomorphism and vanish. The
remaining data are a module over the path algebra with vertex rings
k at that endpoint and k[ε]/(ε²) elsewhere, imposing commutation of
ε on all edges except the first. The endomorphism comparison is exact,
including for infinite multiplicity. All the substitutions are invertible
on the indicated nilpotents and the same naturality gives the inverse
comparison.

This last algebra is brick-finite. The source, lines 1740–1816,
identifies the symmetrizable Dynkin algebra with diagonal symmetrizer
(1,2,…,2), then applies
[Geiß–Leclerc–Schröer](https://arxiv.org/abs/1812.09663v2),
Theorem 1.2(a), Lemma 6.2 and Corollary 6.3, and
[Demonet–Iyama–Jasso](https://arxiv.org/abs/1503.00285v6),
Corollary 2.9 and Theorem 4.2. The ordinary path case is representation
finite. In either case [Sentieri's theorem as stated by
Mousavand–Paquette](https://arxiv.org/abs/2209.05696v2),
TeX
lines 423–427, makes every brick finite-dimensional. Hence all original
multiplicity spaces are finite and Z is finite over k.

If V=0 the Kronecker decomposition gives just one infinite brick of
finite endolength, namely J. Its endomorphisms are the multiplications
by k(t), since every k-linear map commuting with t commutes with all
rational functions. Thus its endolength is two.

For completeness, in each finite dimension only finitely many ramified
paths occur, since length is bounded and an initial branch edge has
only finitely many choices. The unramified paths have one-dimensional
vertex spaces by the type A interval classification and the nonzero
edge maps can all be normalized. A starting point of E and finitely
many successive applications of the two involutions determine their
labels. The reduced maps lift by rational operations on finitely many
charts, restricting to the surjectivity and disjoint-support loci.
Together with the H-bricks this proves the curve coverage claimed
above. The nonconstant elliptic family in dimension four is detected
by the two different specializations of the same Kronecker generic in
its quotient and submodule.

For the December 23 forward lookup of hexagon:2612.00551v1 OpenAlex
reported zero citing items. Semantic Scholar had no exact match.
The preprint's explicit linear transform and the earlier audit above
are the source of the input. The square-zero extension and the argument
about all generic bricks are agent work.
