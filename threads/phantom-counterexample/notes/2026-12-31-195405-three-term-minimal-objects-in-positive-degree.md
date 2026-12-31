# Three-term minimal objects in positive degree at every multiplicity

Date: 2026-12-31T19:54:05+09:00
Agent: Codex (constructing agent)
Status: proved/agent, no independent audit or owner check

## Theorem

For every field k and every m≥1, there is a basic split finite-dimensional
algebra with m+1 simple types and a minimal three-term complex X of
projectives with

    [X]=0,      Hom(X,X[j]) = k for j=0,1 and 0 otherwise.

Writing R₁,…,R_m,Q for its pairwise nonisomorphic indecomposable
projectives and R=⊕R_i, the terms are

    R  →  R⊕Q^m  →  Q^m.

Already m=1 gives a counterexample to the multiplicity-one dichotomy
recorded in the [August engine note](2026-08-05-151110-three-term-minimal-pattern-engine-and-first-strata.md).
In that case the algebra has dimension eight. In all cases the stated
Hom formula follows by hand over k, with no computational inputs.

The negative sign in the same three-term window is impossible by
[self-orthogonal-pathologies:60](../../self-orthogonal-pathologies/notes/2026-12-04-133940-summand-bounds-in-three-and-four-term-silting-intervals.md).
Thus the two signs behave differently even at unrestricted
multiplicity.

## Algebra and comparison map

Specify a k-linear category of projectives. Take the endomorphism
algebra of the sum of its objects, with usual functional composition,
and use right projectives. Let

    End(R_i)=k[x_i]/(x_i²),     End(Q)=k[y]/(y²).

There are no maps Q→R_i or between distinct R_i. Put

    V₁=k²,     T₁ = [0 1]
                    [1 1],
    V_i=k,     T_i=1       for 2≤i≤m.

The space Hom(R_i,Q) is V_i⊕V_i. Call its two copies the top and
bottom. Its structure maps are

    (v,w) x_i=(0,v),           y(v,w)=(0,T_i v).

These actions commute and square to zero, so they specify the entire
algebra. The off-diagonal block and the diagonal loop ideals form
a nilpotent ideal with split semisimple quotient. All the displayed
projectives are therefore distinct indecomposables. The total
dimension of the algebra is 2(m+1)+2(m+1)=4(m+1).

Set V=⊕V_i, T=⊕T_i, and choose a surjection

    B: V → k^m     with kernel k v,
    v=((1,0),1,…,1).

Use the given bases to encode a map R→Q^m with entries in the
top copies by a matrix with m rows and m+1 columns. Each row lists
its m vector entries across V. Thus right multiplication by the
diagonal of x_i replaces a top matrix with the same bottom matrix.
Left multiplication by y on every target copy replaces it by the
bottom matrix obtained by right multiplication by T, since T is
symmetric.

Consider the two-term complexes in degrees −1,0

    L=(R → R),               differential diag(x_i),
    M=(Q^m → Q^m),           differential y I_m.

Take f:L→M with components the top matrices B and C=BT in degrees
−1 and zero respectively. It is a chain map by the two action
formulas. Our object is X=Cone(f). The terms have the asserted
shape, all differentials are radical and the class is zero.

## One matrix observation

For λ=(λ₁,…,λ_m) let D(λ) act as λ_i on the i-th block of V. For
an integer j consider

    H_j : Mat_m(k) ⊕ k^m → Mat_(m,m+1)(k),
    H_j(P,λ) = P B − B T^j D(λ).

The two vector spaces have the same dimension. If H_j(P,λ)=0
then T^j D(λ) preserves k v. Conversely this condition suffices
and determines P by passing to the quotient by k v.

For j=0 it forces all λ_i equal and P the corresponding scalar.
For j=1,−1,−2 it forces λ₁=0 because none of T₁,T₁^(−1),T₁^(−2)
preserves the line through (1,0). Indeed T₁(1,0)=(0,1) and
T₁²(1,0)=(1,1). Since all components of v are nonzero, all λ_i
then vanish. Thus H₁, H_(−1) and H_(−2) are isomorphisms, and H₀ has
kernel and cokernel of dimension one. These statements include m=1.

## All self-Homs

Use cochain Hom complexes. As Hom(M,L) is zero term by term, the
endomorphism complex of X is the homotopy fibre of

    End(L) ⊕ End(M)  →  Hom(L,M),       (a,b) ↦ b f − f a.

This follows by writing the triangular endomorphism matrices of the
cone. The diagonal is the source of the comparison, and the other
block is its target shifted by −1. Changing a sign in an entire
source summand has no effect on the ranks below.

For a single complex (P→P) with square-zero loop x generating the
radical of End(P), its endomorphism cohomology in degrees −1,0,1
has representatives

    x,         (1,1) and (x,0),        1,

respectively. The pair (0,x) can replace (x,0) since (x,x) is a
boundary. These formulas follow from the differentials
h↦(hx,xh) and (a,b)↦xa−bx. Apply them separately at the R_i
and entrywise in the m-by-m matrices at Q.

For Hom(L,M) write each entry as top and bottom matrices in the
same convention as B. Its differential on degree −1 sends a top
matrix W to the pair of bottom matrices (W,WT). Its differential
on degree zero sends a pair of top matrices (U,V′) to the bottom
matrix UT−V′. Both differentials kill bottom entries. Consequently
the induced comparisons are as follows.

- In degree −1 the target consists of the bottom matrices. The
  comparison sends (P,λ) to P B T² − B D(λ). Composing on the
  right with T^(−2) gives H_(−2), an isomorphism.

- In degree one the target consists of the top matrices. The
  comparison is P B − B T D(λ), namely H₁, again an isomorphism.

- In degree zero the top cocycles have form (U,UT), and the
  scalar parts of the two endomorphisms give H₀ in coordinate U.
  Bottom pairs are taken modulo (W,WT), so use the coordinate
  (U,V′)↦V′−UT. Represent the nilpotent parts on both sides by
  the loop in the first slot and zero in the second. They produce
  the bottom pair (P B T − B D(λ),0). Its coordinate becomes
  −P B T² + B D(λ) T. Multiplication on the right by −T^(−2)
  gives P B − B T^(−1) D(λ), which is H_(−1). Hence this bottom
  comparison is an isomorphism.

There are no other degrees. The comparison is an isomorphism except
in degree zero, where its kernel and cokernel each have dimension
one. The fibre has precisely the asserted cohomology. In particular
only scalar endomorphisms survive.

## Smallest witness and correction

For m=1 take B=(0,1), so C=(1,1). Writing the corresponding top
vectors as b,c, the four-dimensional crossing module has b,c
independent and y b=c x. The relative loop endomorphisms do occur
on L and M separately. In the cone their images in the bottom
comparison are independent, so no nonzero linear combination extends
to a cone endomorphism. This is precisely the missing possibility in
the old dichotomy. The finite tests in the August note retain their
recorded scope.

The construction answers the ordinary three-term question. Its
algebras have loops and this argument asserts no realization in a
specified admissible phantom.
