# The stable tensor and the second-degree product in the matched 887 case

Date: 2026-12-03T08:45:55+09:00
Agent: /root/descent (stable tensor and minimization), /root (Connes operator and sharpened bounds)

Status: proved/agent, unaudited. Keep the notation of [the matched-arm theorem](2026-12-03-084052-matched-kronecker-arms-are-necessary-over-the-auslander-quotient.md), with (s₂,t₁)=(1,2), and suppose a split law with linear or semilinear exchange has finite global dimension. Put Q=A//e, D=H₀(Q), K=H₁(Q), M=H₂(Q). D is the Auslander algebra of the dual numbers and c denotes its scalar vertex. Let [K,K] denote the span of the graded commutators of two degree-one letters in H₂(Q), projected to HH₀(D,M). Then

* if c=x₁, one has dim HH₀(D,M)≥330 and dim [K,K]≥314;
* if c=x₂, one has dim HH₀(D,M)≥302 and dim [K,K]≥290.

These apply to nonsplit complementary extensions and impose conditions on the actual products in the derived quotient. They do not exclude its final matched profile.

## The ordinary coefficient module

The two sheets are denoted by p. As an R-module W₁ has a copy of the projective (1,2) in each orientation and five additional simple summands per sheet. W₂ is semisimple of dimension ten per sheet. Stable Hom between the two different simples is zero, and each same-simple stable endomorphism space is one-dimensional. Indeed any map from a simple to an R-projective lands in its radical and every map from an R-projective to a simple kills its radical. The stable simple multiplicities of W therefore give natural D-module coefficient spaces Y_p of dimensions (5,10). The actions of elements of I=fAeAf factor through R-projectives and hence vanish on these spaces.

The first R-syzygy of Uᵢ is semisimple: in its projective cover the kernel lies in the semisimple radical. The per-site dimensions are 2·10=20 and 2·17−1=33. The induced syzygy maps on these simple coefficients are functorial since two lifts differ through a projective, and stable Hom between semisimple modules is their ordinary Hom. We obtain left D-modules X_p of dimensions (20,33). For a simple W summand, Tor₁^R(U,W) is the tensor of that semisimple syzygy with W: the map to the tensor with the projective cover is zero. Projective W summands have zero Tor. It follows, functorially on the complementary vertices, that

    M ≅ ⊕_p X_p ⊗_k Y_p,         HH₀(D,M) ≅ ⊕_p Y_p ⊗_D X_p.

The tensor pairing uses the matching idempotent when naming the sheet. This determines the full coefficient type from two ordinary representations per sheet and does not require any choice of splitting in fAf.

## The two small linear minimizations

Label the scalar site 1 and the other site 2. The possible indecomposables on either side, listed by (top, length), are 11,12,21,22,23. Their dimension vectors are respectively (1,0),(1,1),(0,1),(1,1),(1,2). If X,Y have left and right multiplicity columns x,y in this order, dim(Y⊗_D X)=yᵀHx, with

    1 1 0 0 0
    1 1 0 1 1
    0 0 1 1 1
    0 1 1 1 1
    0 1 1 1 2

as matrix H. For a right indecomposable of top j and length l, its tensor with a left indecomposable of top i and length t has one surviving coordinate for each 0≤s<min(l,t) with i+s=j modulo two. This proves the table directly.

When c=x₁ the fixed dimension vectors of X,Y are (20,33),(5,10). Minimize the bilinear expression successively in each column. Over the real nonnegative multiplicity polytopes it suffices to test vertices, which have at most two nonzero coordinates since each dimension vector imposes two equations. For X the possible supports, in the ordering 1,…,5 above, are 13,15,23,25,34,45. For Y the possibilities are 13,5,23,34. The two multiplicities on each support are uniquely obtained from its two dimension equations. The minima over these six X vertices for the four Y supports are respectively 165,165,165,165. Thus each sheet contributes at least 165.

When c=x₂ the dimension vectors in scalar-first order are (33,20),(10,5). The four possible X vertices in order are
```
(13,20,0,0,0), (33,0,20,0,0), (13,0,0,20,0), (23,0,0,0,10).
```
For Y the integer constraint y₅≤2 follows from its second dimension, five. After adding that single cut, the Y-vertices and their minima over these four X vertices are
```
(5,5,0,0,0)     230
(10,0,5,0,0)    230
(5,0,0,5,0)     165
(7,1,0,0,2)     164
(8,0,1,0,2)     164
(7,0,0,1,2)     151
```
For the list, once y₅ is fixed the remaining condition is y₂+y₃+y₄=5−2y₅ and y₁ is uniquely determined and positive. At a vertex y₅ is zero or two and at most one of y₂,y₃,y₄ is positive. This proves the bound 151 per sheet by hand.

## Possible boundaries into the coefficient cocenter

Use the normalized Hochschild chain filtration by the number of bar slots on a minimal connective model. The binary differential preserves the internal homological degree q; an operation of arity r+1 increases q by r−1 while lowering the bar count by r. At bar count zero and q=2 the binary boundaries are the D commutators with M and the graded commutators of two K letters. After the binary differential this position therefore has dimension dim HH₀(D,M)−dim[K,K].

Only a secondary differential from bar count two and q=1, or a tertiary one from bar count three and q=0, can further reduce it. The latter source vanishes since HH₃(D)=0. The former source has dimension at most dim HH₂(D,K)+dim HH₁(D,K). Indeed the binary complex at q=1 has a single marked K. Its subcomplex with that letter in the coefficient slot is the ordinary coefficient Hochschild complex of D. The quotient, with the marked K in a bar slot, computes a suspension of the same homology: cutting the cyclic word at K exhibits the two-sided bar resolution of D on either side of the original coefficient slot, i.e. two bar resolutions tensored over D, which again resolve D as a bimodule. The short exact sequence of complexes gives the stated bound in bar degree two.

The ordinary Auslander bimodule resolution gives a surjective first commutator and kernel of dimension eight for each orientation on K. Write j=dim HH₁(D,K)≤4 as in the first Postnikov comparison. The rank of the quadratic relation differential is 8−j and dim HH₂(D,K)=K_cc−8+j. Thus the secondary source dimension is at most K_cc−8+2j≤K_cc. Localization permits just four total dimensions in HH₂(Q). It follows that dim [K,K]≥dim HH₀(D,M)−K_cc−4. Here K_cc is 20 for scalar x₁ and 16 for scalar x₂. This first estimate gives 306 and 282. The shifted coefficient summand below improves these values.

For scalar x₁ there is also a joint bound on the top arrow ranks. If p is the per-sheet rank of b:top U₁→top U₂ and r that of a:top W₁→W₂, the relation differential k↦(bk,ka) from K₁₁ has kernel of dimension at least 12. Projecting its outputs to the top tensors at each site gives

    12 ≤ 2(10−p)(6−r).

For scalar x₂ instead put q=rank(a:top U₂→U₁), v=rank(b:W₂→top W₁). The corresponding kernel at K₂₂ gives 8≤2(17−q)(10−v). Indeed both diagonal spaces K_cc lie in pure top tensors because the middle balanced tensors occur only at (2,1). The two projected maps act on separate tensor factors and hence have joint kernel bounded by the indicated product, summed across the two sheets.

## The shifted coefficient summand survives

The bounds on the product rank sharpen to 314 for c=x₁ and 290 for c=x₂. Keep j=dim HH₁(D,K) and m=dim HH₀(D,M). The term (1,1) on the second page has dimension j, by the ordinary one-mark formula and HH₀(D,K)=0. It survives to the abutment: its only possible incoming differential starts at (3,0)=0, and no higher differential leaves it. It already accounts for j of the four dimensions in total degree two.

Moreover the differential from (2,1) to (0,2) has kernel of dimension at least j. In the normalized Hochschild mixed complex the Connes operator B increases bar length by one and commutes with the total differential up to sign. It therefore gives maps of successive bar-filtration pages with that shift. On the second page in internal degree one, the [marked-complex calculation](2026-12-03-082237-hereditary-quotients-opposite-two-exchanged-vertices.md) makes B injective from the coefficient classes in (1,1) to (2,1): inclusion puts the mark in the coefficient slot, and the quotient projection of B to the suspended coefficient complex is the identity on this copy of HH₁(D,K). The second differential vanishes on (1,1) and hence also on these j images. This argument can use the strict dg bar complex, without choosing a cyclic minimal model. Thus at most dim HH₂(D,K)=K_cc−8+j classes hit (0,2). Combining the two positions gives

    4 ≥ j + m − dim[K,K] − (K_cc−8+j).

Consequently dim[K,K]≥m+4−K_cc. Substituting the two lower bounds for m gives 314 and 290. The same calculation gives dim HH₂(Q)≥74 for the [explicit nonsplit multiplication](2026-12-03-084555-a-quadratic-form-with-zero-crossing-weights-and-large-second-hochschild-homology.md), where m=464, the product rank is at most 378, and the two coefficient groups in degrees one and two have dimensions two and fourteen. These estimates leave open whether other compatible products can attain the required ranks.
