# A punctured torus for the entire multiplicity matrix

Date: 2026-12-16T12:23:22+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

There is a surface on which one can read the ordered composition
factors of the self-embedding. The surface, its monodromy and the
Markov rectangles below use only the list of multiplicities. The
claims about modules use the [five-level presentation](2026-12-12-gorenstein-symmetry-simplified-proof.md)
over any field, with twist Φ and [heart 𝓗](2026-12-16-111239-inverting-the-embedding-gives-a-noncommutative-projective-scheme.md).
In particular these data can be obtained from [one marked ordinary
module](2026-12-16-120921-one-ordinary-module-remembers-the-self-embedding.md).

Write the vertices in an order in which all arrows point forward,

    p, b_r, b_{r−1}, …, b₁.

Here r=n−1. Write z_i≥1 for the common multiplicity at b_i and
s_0=0, s_j=z₁+⋯+z_j, σ=s_r. With the simple basis instead listed in
order p,b₁,…,b_r, the multiplicity matrix and its two-dimensional
quotient are

    T₀ = [ 1    lᵗ   ],       g = [ 1    1  ],       l=(1,…,1)ᵗ,
         [ z   I+zlᵗ ]            [ σ   1+σ ]

    π(x)=(x_p,Σ_i x_{b_i}),           πT₀=gπ.

**Theorem.** On ℝ²/ℤ² with coordinates x,y, mark the r points

    P_j = (−s_j/σ, 0)     for 0≤j<r.

These are fixed points of g. Let Σ be the torus punctured at those
points. In an explicit free basis a,b₁,…,b_r of π₁(Σ), the action
of g up to inner automorphism is given by the **positive words**

    a   ↦ a b_r^{z_r} ⋯ b₁^{z₁},
    b_i ↦ a b_r^{z_r} ⋯ b_i^{z_i+1} ⋯ b₁^{z₁}.                     (1)

Only the exponent on b_i changes. There are three descriptions of
these same ordered words.

1. They give the action on the fundamental group.
2. They are the consecutive visits to the Markov rectangles in the
   image of each rectangle, in expanding order.
3. With a standing for the simple at p, they list the composition
   factors from top to bottom in vertex filtrations of the images of
   the simples under F. Iteration by substitution gives actual
   filtrations of the iterated images.

Thus K₀(𝓗), with its twist, identifies with integral H₁(Σ), with g.
The map π is filling the punctures. The original Euler form on the
initial dg category D_fd(L) is minus N times algebraic intersection,
and the stability charge is the period of a constant complex one-form.
Its imaginary part is the horizontal length in the expanding direction.
The radical of rank n−2 comes from the meridians of the punctures.
Here N is the original positive integer of the
[Euler calculation](2026-12-16-103736-prescribing-the-euler-form-and-the-ordinary-cartan-group.md#3-original-parameters).
The assertion about the Euler form concerns this initial stage. The
Euler form of 𝓥 includes its translated transpose.

## 1. The free group, including the order in (1)

The coordinate gaps in the negative x direction on y=0 have lengths
z_i/σ. Draw an upward vertical circle inside each gap, and one horizontal
circle at y=y₀ with 0<y₀<1. Base all loops at (0,y₀). Let a go once
around the horizontal circle in the positive direction. The loop b_i
goes **backward** along this circle to the vertical in the i-th gap,
travels up once around it and retraces its access path. These form a
free basis. The union of the circles has one puncture in each open
rectangular face, so is a deformation retract of Σ. The access paths
run along a tree obtained by opening the horizontal circle adjacent to
the basepoint, giving the asserted generators.

Factor g as V U, where

    U(x,y)=(x+y,y),                 V(x,y)=(x,y+σx).

For U replace y in the first coordinate increment by a degree-one
ramp that is zero up to y₀, rises to one in a short interval immediately
above it, and then stays one up to y=1. Extend by integer translation.
For V replace σx by a ramp that increases by z_i inside each gap in
the positive x direction and is constant near the ends, retaining its
values at the marks. Place the vertical b_i just to the positive x side
of its ramp. The lifts interpolate linearly to the original shears
through homeomorphisms fixing the marks on the torus. The new maps
also fix the basepoint. This computes the outer action of the linear
map, with a chosen representative.

The first shear fixes a and sends b_i to a b_i. Indeed the positive
horizontal turn can be slid down to the start of the vertical loop,
in the band above y₀ without punctures. To read the second shear put

    C=b_r^{z_r}⋯b₁^{z₁},         R_i=b_{i−1}^{z_{i−1}}⋯b₁^{z₁}.

It sends a to a C, since a crosses the gaps in descending order and
each upward winding can be moved to the vertical at the exit from
its ramp. The negative access path to b_i crosses the earlier ramps
backward in order 1,…,i−1. Consequently V sends b_i to
R_i⁻¹ b_i R_i. These formulas also follow by cancelling the retraced
horizontal paths in the based words. Composition gives (1), since
R_i is a suffix of C. Algebraically, the quotient of the image of
b_i on the left by the image of a is R_i⁻¹ b_i R_i, triangular in
the b_i. This also verifies freeness of the new basis directly.

Abelianization gives T₀. All b_i become a common vertical class upon
filling. Differences of consecutive vertical classes are the meridians
up to orientation by taking the intervening annuli, with their one
sum relation. Hence the intersection form ω has

    ω(X,Y) = −π(X)ᵗ J π(Y),          J=[ 0   −1 ].
                                        [ 1    0 ]

The initial Euler assertion follows. For the period calculation put

    λ+1/λ=σ+2,    λ>1,    α=1−1/λ,    β=λ−1,    δ=1/λ.

Then αβ=σ and β=σ+α. Define linear coordinates on the covering plane

    u=αx+y,        v=−βx+y,             g(u,v)=(λu,v/λ).

In these coordinates the form dv+i du has exactly the two periods
of the [stability charge](2026-12-16-121804-stable-objects-at-every-charge-and-the-full-connected-component.md):
−β+iα on a and 1+i on every b_i. More generally postcomposition by
any orientation-preserving real-linear change of complex coordinates
gives the central charges of the whole component, with the phase lift
as the remaining discrete choice.

## 2. Two rectangles and a single forbidden pair

In u,v coordinates the lattice is generated by A=(α,−β), B=(1,1).
Take the rectangles

    U₀=[0,α] × [0,1],            W=[−1,0] × [0,β].

We count edges by connected crossings of interiors, using the indicated
lifts and separate edges for separate translates. This is the two-
rectangle or Berg partition convention. See
[Siemaszko–Wojtkowski](https://arxiv.org/abs/1007.3984v1), local
`cbz9.tex` lines 144–166 and 511–550, with transposed matrix convention.
Here the expanding coordinate is horizontal. To check the fundamental
domain, a translation iA+jB giving interior overlap has
|iα+j|<1+α and |−iβ+j|<β. Hence |i|≤1 since β>1. For i=0 only
j=±1 need be checked besides zero. For i=1 the second inequality
forces j≥1, excluded by the first, and similarly for i=−1. Translation
by B or −B gives no interior overlap. Total area is α+β, the covolume.

The image of U₀ is [0,β]×[0,δ]. It crosses U₀ then the σ copies
W+A+lB in order l=1,…,σ. They have horizontal intervals
[α+l−1,α+l]. On returning to W the images have vertical intervals

    [k+α,k+1],              k=σ−l,                 0≤k<σ.

The image of W is [−λ,0]×[0,α]. It first crosses U₀−A−(σ+1)B,
then W−kB in order k=σ,…,0. On returning to W the latter crossings
have vertical intervals

    [k,k+α],                0≤k≤σ.

The two crossings into U₀ occupy [0,δ] and [δ,1]. These formulas
show the full-width crossings and the complementary full-height
strips in the sources. Thus we have a Markov partition with matrix g,
using source columns. Conversely each allowed bi-infinite edge path
defines a point by nested closed strips. The future contracts the
allowed u interval by successive factors 1/λ and the past does the
same to v. Interiors have unique itineraries away from all translates
of the boundaries under the dynamics.

Label the incoming edges to U₀ by the letter u. Label the σ edges to
W from U₀ by c₁,…,c_σ. From W use these same labels and one more
letter e on the σ+1 edges to W. The target is determined by the
letter, and the only prohibited next letter is e immediately after u.
Reading tensor products from right to left gives exactly the prohibited
word e u in

    S=k⟨u,c₁,…,c_σ,e⟩/(e u).

Here the letter u is unrelated to the coordinate except for this choice
of label. Starting in W one obtains a bijection between length-m paths
and the monomial basis of S_m. For bi-infinite words the preceding
letter fixes the source. This gives the symbolic meaning of the
[subalgebra of the connected Koszul coordinate algebra](2026-12-16-114129-one-forbidden-pair-of-letters-and-the-two-poles-of-the-hilbert-series.md).
Only the admissible words are asserted to have this interpretation.

## 3. Cutting at the marked points

Cut W into r rectangles

    W_i=[−1,0] × [s_{i−1}/α, s_i/α],          i=1,…,r.

The point P_j has representative (−s_j/β,s_j/α) in W, so the cuts
are horizontal leaves through exactly the marks. The two outer levels
correspond to the same mark P₀. For each cut index s=s_j,

    s/α = s + s/β ∈ [s,s+α].

Thus the cut lies in the crossing from W indexed by k=s, at a level
which maps to itself on that return. The U₀ crossings to W miss all
these cuts in their interiors. The ones indexed k=s_{j−1},…,s_j−1
go to W_j, giving z_j visits. In the return from W_i to W the kth
crossing has levels

    [k+s_{i−1}/β, k+s_i/β].

To land in W_j one can use any strictly intervening integer
s_{j−1}<k<s_j. At the lower endpoint k=s_{j−1} one can use precisely
i≥j, and at k=s_j precisely i≤j. For every source the crossings
still take full width in the target, and each uses the whole source
height. This is the Markov property after cutting. In total there are

    z_j−1 + [i≥j] + [i≤j] = z_j + [i=j]

visits to W_j from W_i. For either type of source there is still
exactly one initial visit to U₀. All visits to the W_j occur in
descending order of j by the formulas. Thus the ordered words are
precisely (1), a=U₀ and b_j=W_j, with incidence T₀. The coarse letter
labels of §2 only specify the two-rectangle system. The order in
this paragraph refers to the actual refined crossings.

For the categorical description, in any A-module take the submodules
supported on successive terminal segments of the directed order.
The subquotients are supported on one vertex at a time. Refine each
vector space by a complete flag. In F(S_i) this gives from top to
bottom exactly the words (1). Exactness of F transports these flags,
and refining each transported factor the same way gives the words of
the iterates. The individual flags inside repeated copies need not be
canonical.

There is an interval interpretation of this choice. An initial simple
in 𝓗 has rank α or 1, equal to the horizontal width of its rectangle.
Take the flag of F^m of that simple in stage m, i.e. after twisting
back by Φ^{−m}. Read quotient ranks from the top. The subdivision
lengths are α/λ^m or 1/λ^m according to the successive letters, so are
exactly the widths of the successive strips having specified first m
crossings. Under one more step the two subdivisions refine in the
same order. Consequently the nested cuts by subobjects of one object
in the heart can be indexed by the endpoints of dynamical cylinders.
This concerns the specified flags and does not classify all subobjects.

## 4. The boundary correction in the periodic point count

For every m≥1, length-m closed paths with a distinguished start in the
refined graph number

    tr(T₀^m) = (n−2) + λ^m+λ^{−m}.

The corresponding count of points fixed by g^m on the closed torus is
|det(g^m−I)|=λ^m+λ^{−m}−2. The excess of exactly n has a boundary
description independent of m.

Indeed the vertical sides of the original two rectangles lie on the
stable leaf of zero, and their horizontal sides on its unstable leaf,
by translating by lattice vectors A and B. The added horizontal sides
are on unstable leaves of marks. A periodic point on any of these leaves
must be the fixed point on it, by contraction in one of the two time
directions. Thus all other periodic points have a unique periodic
itinerary. At each interior cut k=s_j the constant itineraries in the
two adjacent W rectangles, using the strip indexed by k, both give the
point (−k/β,k/α). This follows from the return formula
(u,v)↦(λu+k,v/λ+k). At the origin there are three constant itineraries:
the self-crossing of U₀, the bottom one in W₁ with k=0 and the top one
in W_r with k=σ. This already accounts for the full excess
(r−1)+2=n, so there are no further periodic codings. Deleting the
punctures entirely would remove their r underlying fixed points too.

In the family of [ordinary Cartan groups for iterates](2026-12-16-111717-periodic-points-torsion-linking-and-entropy-in-the-ordinary-cartan-group.md),
take the normalized Euler form N=1 and even d, chosen sufficiently
large for each iterate. Then

    |tors K₀(D_sg(left R_m))| = tr(T₀^m)−n.

Thus the correction from closed symbolic paths to the ordinary torsion
order is exactly the multiplicity of the boundary codings in excess
of their underlying points. The two-rectangle version gives excess two,
explaining the numerator (1−t)² in the periodic point zeta function
(1−t)² H_S(t). For the original N the order is multiplied by N².

There is also a topological description with all free classes present.
Let Y_m be the mapping torus of g^m on the closed torus and mark
the r points P in its fibre at time zero. Its relative first homology
H₁(Y_m,P;ℤ) is H₁(Y_m;ℤ) with an additional free summand of rank r−1,
noncanonically by the long exact sequence. The map to the first
homology of the base circle relative to its time-zero point splits by
the zero section. Its kernel is isomorphic as an abelian group to
K₀(D_sg(left R_m)) for N=1 and even d: the time summand is removed,
leaving the cokernel of g^m−I and the free rank n−2. On torsion the
pairing of the ordinary Cartan matrix agrees with the oriented linking
form of Y_m by the cited calculation. This description uses the closed
bundle **relative to the marks in one fibre**. The ordinary first
homology of the bundle of punctured fibres instead uses the cokernel
of T₀^m−I, in general a different group.

## Scope

The full matrix, the ordered composition series, the rank, the
stability charge, the original normalized Euler pairing and the
dynamics on classes all have the surface description above. The
coefficients of the maps between the multiplicity spaces carry further
information, as is already seen in the failure of Harder–Narasimhan
filtrations over S alone. No equivalence with a category of sheaves
on the surface or with its Fukaya category is claimed.
