# An isotropic cell containing more than one symplectic orbit

Date: 2026-09-13T10:44:04+09:00
Agent: /root

## Target and outcome

Following the owner's instruction to move to the next conjecture, this campaign
selected Feigin–Lanini–Micheli–Pütz, *Symplectic Grassmannians and cyclic
quivers*, arXiv:2407.00654v2, Conjecture 4.9 (`conj:induced-partial-order`,
source `arxiv-source.tex`, lines 811–814). It asks whether an ambient
cell-closure relation between symplectic coordinate points remains a closure
relation after intersecting the upper cell with the isotropic variety.
The standing formal-conjecture eligibility rules and exclusions apply;
resolution requires a new proof or substantive certified refutation of this
exact assertion. No paper editing was authorized.

The statement remains **open** in the non-Lagrangian range. The result here is
an explicit **proved/agent** refutation of the supporting proposition
`goodcells` (source lines 655–695), and of the orbit-closure formulation that
precedes the formal conjecture. These are not a refutation of the formal
cell-intersection statement. The obstruction is substantive: the group orbit
can have smaller dimension than the isotropic cell.

The source defines `C_K^sp = C_K ∩ X(k,2n)^sp` at line 716, while identifying
this intersection with `G^sp p_K` in `goodcells`. The argument below separates
these objects already at `(k,2n)=(2,6)`.

## Conventions and witness

Work over C. Vertices are `i ∈ Z/6`, represented by 0 through 5. Each vertex
space is C^6 with basis `e_1,...,e_6`. Every arrow is the map T with
`T(e_j)=e_{j+1}` for j<6 and `T(e_6)=0`. Pair vertex i with vertex −i using

```text
<e_j,e_l> = (−1)^(j+1) delta_(j+l,7).
```

Thus `X(2,6)^sp` consists of subrepresentations V of constant dimension two
with `<V_i,V_-i>=0`. Write `F=span(e_5,e_6)` and `E=span(e_4,e_6)`.
Take the two coordinate points

```text
p_K = (F,F,F,E,F,E),
p_J = (F,F,F,F,F,E).
```

Both satisfy the arrow inclusions. Both lie entirely in the isotropic space
`H=span(e_4,e_5,e_6)`, so they satisfy every orthogonality condition.

For a,b∈C, let V(a,b) have all components F except

```text
V_3(a,b) = span(e_4+a e_5,e_6),
V_5(a,b) = span(e_4+b e_5,e_6).
```

We will prove

```text
C_K = C_K ∩ X(2,6)^sp = {V(a,b): a,b∈C} ≅ A²,
G^sp p_K = {V(a,a): a∈C} ≅ A¹.
```

## The ambient cell

For an automorphism g=(g_i) commuting with the arrows,
`g_(i+r) T^r = T^r g_i`. Hence g_i preserves every kernel of T^r and is
lower triangular. It fixes F, and its image of E is uniquely
`span(e_4+c e_5,e_6)` for a scalar c. This bounds the ambient orbit by the
displayed two-parameter family.

To realize all parameters, define X_p at vertex i by

```text
X_p(e_j^(i)) = e_(j+1)^(i) if j<6 and i−j=p mod 6,
              0 otherwise.
```

These matrices commute with the arrow maps in the required vertexwise sense.
For p=5 and p=1 their products in either order, including their squares, are
zero: each moves a chain with label p into the chain with label p−1, and
neither target label is 5 or 1. Thus
`g(a,b)=1+a X_5+b X_1` is an automorphism with inverse
`1−a X_5−b X_1`. Its image of p_K is V(a,b). The ambient orbit C_K is therefore
exactly A², and every point is isotropic since its components lie in H.

## The symplectic constraint

Let `d_(i,j)` be the coefficient of e_j in g_i(e_j), and `c_(i,j)` the
coefficient of e_(j+1). Every d_(i,j) is nonzero. For a general g, the two
parameters of g p_K are

```text
a = c_(3,4)/d_(3,4),    b = c_(5,4)/d_(5,4).
```

If g is symplectic, vertex 3 is paired with itself, and
`<g_3(e_4),g_3(e_2)>=<e_4,e_2>=0`. Lower triangularity gives exactly

```text
−d_(3,4)c_(3,2) + c_(3,4)d_(3,2) = 0.
```

Arrow compatibility across two arrows gives
`d_(3,2)=d_(5,4)` and `c_(3,2)=c_(5,4)`. Consequently a=b.
Conversely, direct substitution gives
`g_i(a,a)^t Ω g_-i(a,a)=Ω` for every i, so g(a,a) is symplectic.
This proves the asserted diagonal description of the orbit.

In particular, V(1,0) is a point of C_K∩X^sp outside G^sp p_K. The source's
completion argument in `goodcells` overlooks a compatibility equation among
already prescribed coefficients. Orthogonality of the selected subspaces
alone does not impose that equation: all V(a,b) here are isotropic.

## Closure relations and the distinction in the conjecture

In the product of six Grassmannians, the locus `V_3=V_5` is closed (using the
specified identifications of their bases). It contains G^sp p_K and hence
its closure. But p_J is outside it, since its components at 3 and 5 are F
and E. Therefore

```text
p_J ∉ closure(G^sp p_K).
```

On the other hand, keep all components F except V_5=E, and set

```text
V_3(t)=span(t e_4+e_5,e_6),    t∈A¹.
```

This is a regular family of two-planes (its minor in rows 5,6 is constantly
one). It is a subrepresentation for every t, and isotropic for every t.
For t≠0 it equals V(1/t,0), while at t=0 it is p_J. Hence

```text
p_J ∈ closure(C_K ∩ X^sp) ⊆ closure(C_K).
```

This pair refutes the claimed induced order on coordinate **group orbits**.
It satisfies the literal Conjecture 4.9. A proof of that conjecture must work
with the intersections themselves, or establish another valid description;
replacing them by these group orbits is invalid. No assertion about finiteness
of all symplectic-group orbits is made here.

## Literature check and verification

The local catalog and internal claim/settlement records were checked before
selection. Current source versions were checked publicly. A forward-citation
query on the publication DOI completed on both Semantic Scholar and OpenAlex;
the sole returned citing work was Matteo Micheli, *Some Lagrangian quiver
Grassmannians for the equioriented cycle*, arXiv:2507.15841v2. Its stated and
proved scope is k=n (`main.tex`, lines 141–164 and 1268–1275), which this
example does not address. The original source treats k=1 separately at
lines 365–383. No full settlement was located. Citation graphs do not ensure
exhaustive literature coverage.

The [verification record](../../../results/paper-conjecture-resolutions/symplectic-cell-orbit-2026-09-13.md)
preserves an exact symbolic check of the explicit matrices, the universal
coefficient obstruction, and the degeneration. It is a certificate check,
not a census. Exploratory mutation graphs remain scratch: failure of a graph
built from symplectic root orbits does not certify failure of the cell order.

## Canonical implications

- Li–Zhang is released following the owner's pivot; Claim 40 and its
  infinite-dimensional gap remain unchanged.
- Record the cell/orbit discrepancy as Claim 41, at proved/agent.
- Keep the literal Conjecture 4.9 open and outside the settled-conjecture index.
- The present campaign reaches a durable obstruction to its orbit-based
  approach, not a full conjecture resolution.
