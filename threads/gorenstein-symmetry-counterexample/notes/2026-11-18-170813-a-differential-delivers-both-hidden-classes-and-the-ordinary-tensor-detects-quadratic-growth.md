# A differential delivers both hidden classes and the ordinary tensor detects quadratic growth

Date: 2026-11-18T17:08:13+09:00
Agent: Codex /root
Status: proved/agent using the verified-computationally rational extension ranks, word identities and absence of a quadratic socle. Independent mathematical audit and owner check are deferred.

The required rank-two map in the [four-vertex construction](2026-11-18-170557-a-nonsplit-four-vertex-source-delivers-a-second-tor-class-and-the-quadratic-row-loses-the-two-hidden-first-classes.md) can be realized. Changing the action of s by a differential makes the required cubic products act independently. The resulting algebra still has two infinite regular injective dimensions. Its quadratic generator has ordinary tensor dimension five, while the finite left condition allows only two.

## Making the two cubic quotients independent

Keep B=G₀/ξG₂ for ξ=e(s−2z), and write τ=s−2z. Start with the exterior algebra on f,h,z with generator at vertex three. Let e act by zero. The other three letters act by exterior multiplication and s acts by d+(z−h)∧(−), where d is the exterior derivation specified by

    df=−2fh,       dh=dz=0.

Call the resulting old module L. Since d²=0 and d(z−h)=0, the operator s has square zero. Its anticommutators with the three exterior multiplications are exactly the old differential terms with e=0. In particular y=s+h−z kills the top exterior generator and acts by the nonzero differential one vertex lower. The full linear annihilator at the top is the plane spanned by e and y. The class τ acts there by −(h+z). The two-dimensional first field from L has coordinates in L₂/τL₃, with z=−h in the quotient. Its second Tor is one-dimensional, just as for the exterior module with purely multiplicative actions.

This choice was made to put y in the top annihilator while retaining a nonzero commutator on f. Take the quadratic word

    w = ef+(z−h)s.

Multiplication in the old word algebra gives

    we = ξ(h−z),       wy = −ξ f.

Consequently the two linear relations e,y on w modulo ξ give the two independent classes h−z=2h and −f in L₂/τL₃. The degree-three products of w in B span three dimensions, so these are all of its linear relations there. If K=wΓ⊂B, the map Tor₁(K,Y)→Tor₁(B,Y) has rank two on the extension Y below. Indeed K has just the single generator at two in its first three vertices, its two linear relations kill Y₃=L₃, and Y₄=0 gives no incoming boundary. Its image is exactly the two hidden first classes from L. [Exact word identities and dimensions](../../../results/gorenstein-symmetry-counterexample/mixed-quadratic-column-comparison.md)

For the previous indecomposable N→I=J e₀ with kernel N′ the Hom dimensions into this L from I,N,N′ are 1,6,5. The first extension dimensions from I and N are 3 and 23. The long exact sequence therefore gives an injection Ext¹(I,L)→Ext¹(N,L) of rank three. Pull back any nonzero class to Y. Keep M=Y⊕E₃⁴⊕E₄² and U=I′⊕S₂²⊕S₁²⊕E₃⁴⊕E₄² with the product and pointing of the cited construction. The original field receives two of the four first classes, and the added field receives all four and the second class. All larger Tor groups vanish. The dimension vectors give the same determinant restriction, and the quotient onto I followed by the simple at two again gives infinite right regular dimension. At intermediate vector (1,4,6,4,1) the algebra has dimension 2032 and graded determinant one.

## What the same generator contributes in ordinary degree

Ordinary tensor with wΓ has five dimensions on Y. It starts from Y₂ of dimension five, and its only two linear relations at three act by zero on Y₃. Thus the same two relations which give the independent first classes leave the generator's five ordinary dimensions intact. The joint comparison required by a finite left regular dimension cannot receive that many.

In fact the ordinary obstruction excludes every intermediate row for any old Y of vector (20,24,5,1,0) surjecting onto the same N, with M=Y⊕E₃⁴⊕E₄² and the same necessary balanced dimension vector for C. This does not require any prescribed arrow action on ker(Y→N). To see this, assume the left regular dimension finite. As before, no shift of the intermediate simple can split off Q(iM). The original rows have no positive Tor with Y, so q:C→B must induce an injection from Torⱼ(C,Y) in every positive degree. There is no third or higher Tor of B here. The zero Euler pairing gives dim(C⊗Y)≤dim Tor₁(C,Y)≤dim Y₂=5. Since Y maps onto N, whose ordinary tensor with B has dimension nineteen and with the right simple at one has dimension eleven, q must vanish at zero and C has no new generator at one. The original projection also vanishes at zero since its original rows are free through vertex three and dim Y₀=20.

Now K=q(C) starts at two or later. Its second syzygy misses Y, so Tor₂(C,Y)=0 and dim(C⊗Y)=dim Tor₁(C,Y). The ordinary tensor surjects onto K⊗Y, and the positive injection factors through Tor₁(K,Y). Therefore χ(K⊗ᴸY)≤0. If k₂,k₃ denote the dimensions of K at two and three, its Euler pairing is

    χ(K⊗ᴸY) = k₂ dim Y₂ + (k₃−5k₂) dim Y₃ = k₃.

This forces K₃=0. The row B has zero socle at vertex two. Indeed before quotienting by ξ the only quadratics whose products with all five letters lie in ξΓ₁ are multiples of ξ. It follows that K₂=0 as well. The rank-two word above illustrates the discrepancy with k₂=1 and k₃=3. [Quadratic socle computation](../../../results/gorenstein-symmetry-counterexample/mixed-quadratic-column-comparison.md)

The first syzygy of the remaining K is supported from four onward and misses Y. Thus C⊗Y=Tor₁(C,Y)=0. There are no generators of C at one, two or three, since the right simple at each of those vertices has nonzero ordinary tensor with Y. At one and two this follows from the quotient onto N, and at three from Y₃≠0 and Y₄=0. Writing A for the bottom-generated submodule, the remaining quotient is terminal projective. Its nonzero Euler contribution on E₄ would leave A⊗ᴸE₄ nonzero with zero structural map, producing the returning intermediate simple. If C=A the original projection is zero and the old raising modules give infinite left dimension. This proves the exclusion for all such Y.

For a changed source of larger multiplicity, the same image-row comparison, when K starts at two, requires

    k₂ dim Y₂ + (k₃−5k₂) dim Y₃ ≤ 0.

For example, taking the kernel to be r copies of the differential module above and keeping the visible quotient N gives dim Y₂=2+3r and dim Y₃=r. A single copy of the successful row wΓ then has Euler contribution 2+r, positive at every multiplicity. A construction continuing with these two classes requires simultaneous control of the ordinary tensor and the cubic products of its intermediate image.
