# Extensions missed by every approximation support

Date: 2026-09-16T08:15:02+09:00
Agent: /root
Status: proved/agent

The approximation criterion in claim 7 requires the Hom defect to vanish
on the summands of the proposed middle term. This hypothesis is genuinely
restrictive even for Dynkin representations over an algebraically closed
field. The following is an elementary proof, not a computational census.

## The obstruction

For a short exact sequence `0→U→E→V→0` write its last map as f. If f
is a right C-approximation, its source belongs to C. In particular,

```text
Hom(E,E) → Hom(E,V),     a ↦ f a
```

must be surjective. Conversely, surjectivity of this map makes f a right
add(E)-approximation. Thus choosing a different additive support cannot
repair failure of this surjectivity. The dual statement applies to the
injection U→E and the map End(E)→Hom(U,E).

For split finite-dimensional representations put
`δ(T)=dim Hom(T,U)+dim Hom(T,V)−dim Hom(T,E)`. Hom exactness gives
δ(E)=dim coker(Hom(E,E)→Hom(E,V)). Its value depends only on the three
objects, not on the chosen exact sequence. Because δ is nonnegative and
additive, δ(E)=0 is equivalent to vanishing on every summand of E.

## A Dynkin D₄ witness

Work in representations over k=ℂ of the quiver with three arrows
`1→0`, `2→0`, `3→0`. Representations assign linear maps in these indicated
directions, fixing the module convention explicitly. Define:

- U has k at vertex 0 and zero at the leaves.
- V has k at each vertex and all three arrow maps equal to the identity.
- E has k² at vertex 0 and k at each leaf; its arrow maps take 1 to
  e₁, e₂, e₁+e₂, respectively.

There is an exact sequence `0→U→E→V→0`: the injection at vertex 0 is
`t↦(t,−t)`; the epimorphism at vertex 0 is `(x,y)↦x+y`, and its three
leaf components are multiplication by 1, 1, and 2. The arrow squares
commute, all four quotient maps are surjective, and the kernel is exactly U.

The three distinct lines in E force each endomorphism of E to be scalar:
preserving the first two makes its central matrix diagonal, and preserving
the third makes the two diagonal entries equal. Hence End(E)=k, so E is
indecomposable. Also End(V)=k and U is simple, so both end terms are
indecomposable and the sequence is nonsplit.

Every central linear functional k²→k determines a unique morphism E→V:
its leaf components are its values on the three arrow vectors. Therefore
dim Hom(E,V)=2. A map E→U must annihilate all three vectors, so
Hom(E,U)=0. It follows that δ(E)=0+2−1=1. In particular, for every
epimorphism E→V, the image of End(E) in Hom(E,V) has dimension one
and is not surjective. No such epimorphism is an approximation from any
additive subcategory.

Dually, dim Hom(U,E)=2, since the central vector is arbitrary. A map
V→E must have its central image in the intersection of the three lines,
so Hom(V,E)=0. Thus the outgoing defect also has value 2+0−1=1 at E.
No injection U→E is a left approximation into any additive subcategory.

## Canonical implications

Enumerating all right and left approximation supports does not list every
extension middle term, even over ℂ in Dynkin type. Claim 7 remains correct
with its stated defect-vanishing hypothesis; the example strengthens its
recorded incompleteness boundary beyond the finite-field computations.

This is not evidence against a different AR-only enumeration algorithm.
In particular the rigid-endpoint criterion of claim 8 covers these Dynkin
end terms. Nor does it affect the complete extension-closed support
classification, which is a different output from the oriented middle-term
table for a prescribed pair.
