# Kronecker summands preserving the regular resolutions

Date: 2026-11-18T10:47:34+09:00
Agent: Codex /root
Status: proved/agent for the transfers, exclusions and necessary tests.
The coupled example is decided in the [periodic-resolution argument](2026-11-18-104851-periodic-resolutions-in-the-four-summand-endomorphism-algebra.md).

Keep B,L,r,wᵢ,W and the four projective and injective functors from
[the aligned bimodule construction](2026-11-18-104547-regular-resolutions-from-an-aligned-quantum-exterior-bimodule.md). Put H₀=B/W, V=rad H₀,
and use the basis y,w₀,…,wᵣ₋₁ of V. Thus H₀ has square-zero radical
of dimension r+1.

## A construction from representations of the Kronecker quiver

Take a representation Z of the quiver with r+1 arrows from K to U.
Write the first arrow as j and the others as aᵢ, and suppose that j is
injective. Construct the left B-module

    H(Z) = (H₀ ⊗ₖ U) / { y⊗jv − Σᵢ wᵢ⊗aᵢv : v∈K }.

Set n=dim U, k₀=dim K and l=n−k₀. Its top is U and its socle has
dimension rn+l. The r copies wᵢ⊗U inject as a direct sum in this
socle. A complement is represented by y⊗U' for any complement U' of
jK. Thus the required map (H/soc H)ʳ→H is injective and the old
projective resolutions of the two left injectives I_B,I_L remain
exact at every H(Z).

Hereafter the added Zᵢ are pairwise nonisomorphic indecomposables, with
split local endomorphism rings when using their graded Cartan matrix.
The gradings put the top in degree zero and the radical generators in
degree one. A degree-zero map H(Zᵢ)→H(Zⱼ) is specified by its map on
tops. It takes the displayed relations into relations exactly when it
belongs to Hom(Zᵢ,Zⱼ) for the quiver. The positive-degree maps are
precisely the arbitrary maps Uᵢ→soc H(Zⱼ) in degree one. In particular
H(Z) is indecomposable whenever Z is.

The dimensions in the other blocks can be obtained without constructing
resolutions. In a map H→B each top generator maps into rad B since W
annihilates H and does not annihilate 1. Let D be the sum of the x-
and y-coefficients, regarded as a linear functional on U. Left
multiplication by w₀ on these images gives −qD s and multiplication
by wᵢ for i>0 gives D tᵢ. The r coefficients of left multiplication
by y are arbitrary functionals subject to their prescribed values on
jK from the relations. For any D these extend freely over U'. The
homogeneous degree-one and degree-two dimensions of Hom(H,B) are
therefore n+rl and rn. The degree-zero maps H→L are the l top
functionals vanishing on jK, and the degree-one maps are arbitrary
functionals on U. Finally Hom(L,H)=soc H and is concentrated in
degree one.

Both original right injectives F_B,F_L retain their resolutions as
well. For F_B, evaluation of its old cover at H has image dimension

    r[(r+1)n+rl] − (r²−1)(n+l) = (r+1)n+l = dim H.

For F_L, evaluate the old Q_Bʳ→F_L at H. On the independent wᵢ⊗U,
the respective socle-coordinate functionals of the r maps H→B give
arbitrary functionals on the r copies of U. On the complement y⊗U'
the extension choices above prescribe arbitrary additional values.
This gives the whole dual of Hom(L,H). Exactness at the preceding
representable follows from the actual kernel of the source map in the
linked note. Exactness at the remaining term follows from the dimension
identity

    (r−1)[(r+1)n+rl] + (r−(r²−1))(n+l) = rn+l.

Consequently every possible failure of regular finiteness in these
enlargements is at one of the added summands.

## What the graded projective classes detect

Let C(t) have row j, column i equal to the graded dimension of
Hom_B(Gᵢ,Gⱼ). The columns are the left projectives. Use u=1+t and
v=1+rt. The old two by two block and the column and row for a new
summand are respectively

    C₀ = [ uv   rtu ]       cᵢ = [ t(nᵢv+rlᵢ) ]       bⱼ = [ nⱼv+lⱼt, (rnⱼ+lⱼ)t ].
         [  u    u  ]            [    lᵢ+nᵢt   ]

The new (j,i) entry is hⱼᵢ+nᵢ(rnⱼ+lⱼ)t, where hⱼᵢ=dim Hom(Zᵢ,Zⱼ).
Since C₀⁻¹cᵢ=(nᵢt,lᵢ)ᵀ/u, subtracting these old columns gives the
following formula for the Schur complement:

    u Sⱼᵢ = hⱼᵢ + t·dim Ext¹(Zᵢ,Zⱼ).

Indeed the difference of the two coefficients is the Euler form
kᵢkⱼ+nᵢnⱼ−(r+1)kᵢnⱼ of the arrow quiver, with kᵢ=nᵢ−lᵢ.
The Euler formula also follows at once from its two-term projective
resolution.

For a single new summand with n>0, both regular dimensions are
infinite. A finite projective resolution of any graded injective gives
a graded Euler vector in the Laurent span of the projective columns.
This also tests ungraded finiteness since one can choose the minimal
projective covers graded by lifting a homogeneous basis of each top.
At t=−1 the first two rows of the old columns vanish. The first two
coordinates available from the new column are

    ((r−1)n−rl, l−n).

The corresponding coordinates of the new left injective are
(−(r−1)n−l,−rn−l). Their determinant is
(r+1)[l²−(r−1)n(n−l)]. It is nonzero. For l=0 or n this follows
directly. In the intermediate case its vanishing would make
(r−1)(r+3)=(r+1)²−4 a square, strictly between r² and (r+1)²
for r≥2. The transposed test interchanges the two vectors and gives
the opposite infinite dimension. This excludes additions of a single
indecomposable in all dimensions even when the determinant test alone
passes.

## Replacing a simple by a module with a single relation

Let the added list consist of H₀ and Y=H(Z) with dim K=1, the r+1
arrow images spanning U and j nonzero. Write n=dim U, choose a basis
of U with first vector j(1), and denote the single relation of Y in
H₀ⁿ by ρ. The n coefficients of ρ in V are linearly independent.
For the four-summand algebra the Schur formula gives det C(t)=1.
In fact it has finite global dimension for every 1≤n≤r+1.

To prove this, first include the simple k among the summands, giving
Γ=End_B(B⊕L⊕H₀⊕Y⊕k). The ideal of maps through k is a heredity
ideal. For each pair of modules its multiplication map identifies
maps through k with the full space of linear maps from the top of
the source to the socle of the target. In the quotient the H₀ corner
is k. The only other source with a nonzero map into H₀ there is B,
with its quotient map B→H₀. For Y, a nonzero degree-zero map to H₀
would give a functional on U killing all the arrow images. For L,
every map to H₀ has image in its socle. Composition with B→H₀ is
injective on the remaining maps out of H₀ modulo maps through k,
since the quotient induces an isomorphism on tops. Therefore the
H₀ ideal in this quotient is also a heredity ideal. Explicitly, in
each case multiplication identifies the ideal with a tensor product
of a projective column and a projective row over the corner field.

After removing both ideals the B, L and Y endomorphism rings are k.
Every radical map B→B factors through H₀, and there are no remaining
maps from B to L or Y. Maps L→Y factor through k. The remaining algebra
is directed in the order Y,L,B and has finite global dimension, by
induction on the simples. The same holds for Γ: for a heredity ideal
AfA with fAf=k, the ideal is projective on the left, so A/AfA has
left A-projective dimension at most one. A simple supported off f
inherits a finite resolution from the quotient. The radical of Af is
annihilated by AfA since f rad(A) f=0, which also gives finite pd for
the simple at f.

Let R' be the endomorphism ring omitting k. A map Y→k lifts to L→k
exactly when its top functional vanishes on jK. Take a functional f
with f(j(1))=1. The sum L⊕Y→k of the quotient L→k and f is a right
approximation of k by the summands of R'. The B and H₀ maps lift
through L. Its kernel is H₀ⁿ. Indeed H₀ⁿ→L⊕Y can be chosen with
components a lift of −f and the quotient to Y. The first component
takes ρ to a nonzero socle element of L because the wᵢ kill L.
This makes the map injective, and the dimensions give the kernel.
Thus Hom_B(B⊕L⊕H₀⊕Y,k) has right R'-projective dimension at most one.

For the idempotent e retaining these four summands, Γe is the sum of
that module and R' on the right. Every right R'-module X is the
restriction of X⊗_{R'} eΓ, since (X⊗eΓ)e=X. Restrict a finite
Γ-projective resolution by (−)e and dimension-shift. This proves
finite global dimension of R'. At n=r+1 the short exact sequence
k→H₀ⁿ→Y additionally gives an add(B⊕L⊕H₀)-split exchange.
In that case finite global dimension also follows from the derived
equivalence for such exchanges. [Hu and Xi, Theorem 1.1](https://arxiv.org/abs/0810.4757v1)

## A coupled four-summand input

Use r=3, let K have dimension two with a single nilpotent Jordan block
N, and put U=K⊕K. Use the four maps

    j(v)=(v,0),   a₀(v)=(0,v),   a₁(v)=(Nv,0),   a₂(v)=(0,Nv).

Their endomorphisms are precisely k[N]. The first two force the same
map on both copies of K and the others force it to commute with N.
Thus H=H(Z) is indecomposable. It has n=4, l=2 and dimension 18.
Let R'=End_B(B⊕L⊕H₀⊕H). The two original summands have the finite
regular-side resolutions on both orientations exhibited above.

In the displayed order the graded Cartan matrix is

    [ (1+t)(1+3t)  3t(1+t)  4t+3t²  10t+12t² ]
    [  1+t          1+t      1+t      2+4t    ]
    [  1+4t         4t       1+4t     16t     ]
    [  4+14t        14t      4+14t    2+56t   ].

The Schur formula gives det C(t)=2(1−t). Despite the factor 2 both
orientations have integral graded projective Euler classes. For
verification the matrix E(t)=C(t)⁻¹ C(t⁻¹)ᵀ is

    [ (3−8t)/t²   (1−3t)/t   (7t²−15t+4)/t   2(12t²−26t+7)/t ]
    [  8/t         3          7                 24             ]
    [  0           0         −7t               −24t            ]
    [  0           0          2                 7              ].

Both identities can be checked by polynomial multiplication. The
opposite matrix is E(t⁻¹)⁻¹ and is Laurent integral because
det E(t)=−1/t. These are necessary class tests. No claim of finite
projective dimension for either added injective follows from them.

## Canonical implications

The original finite injective resolutions persist through a category
of explicitly encoded representations. A single new indecomposable
always forces two infinite regular dimensions. The pair comprising
H₀ and a one-relation module with spanning arrow images always has
finite global dimension. The two-relation input above passes the full
graded Euler tests. The [two periodic resolutions](2026-11-18-104851-periodic-resolutions-in-the-four-summand-endomorphism-algebra.md) show that
its regular dimensions are both finite, although its global dimension
is infinite.
