# Shared bottom relations pair eight first classes and the original quartic row reaches the same eight

Date: 2026-11-18T17:23:46+09:00
Agent: Codex /root
Status: proved/agent using verified-computationally rational ranks. Independent mathematical audit and owner check are deferred.

Over ℚ let B=G₀/(ξ,wf,wh,wz), with ξ=e(s−2z) and w=ef+(z−h)s. Use its vector (1,5,9,4,0) without extra simple summands. Take C=R₀=e₀J, of vector (2,10,20,20,8). On the receiver F of the [upper projective presentation](2026-11-18-171640-a-projective-receiver-of-determinant-one-and-the-regular-entry-for-every-such-graph.md#an-injective-rectangular-projective-map), a surjection q:R₀→B induces an isomorphism on eight first Tor classes. A source of projective dimension one maps the same number of classes isomorphically into the receiver and into eight original left columns. Both types of tensor comparison thus hold with actual positive groups in a single ordinary algebra.

## Moving the receiver classes into the original row

Write d:P₃²→P₄⁴ for the injective map defining F. In the two-generator presentation of R₀ the relations are quartic, whereas B₄=0. Take q to send the bottom generators to minus the generator of B and zero in the certified basis. Tensoring d with R₀ gives a 32-by-40 matrix of rank 32. Tensoring it with B gives the zero map from dimension eight to zero. The vertex-three component q₃, taken twice, maps the eight-dimensional kernel isomorphically onto B₃². Its determinant on the certified rational kernel basis is −892452867638400/67327875833. [Exact induced map and cubic basis](../../../results/gorenstein-symmetry-counterexample/quadratic-socle-and-projective-receiver.md)

Set I=J e₀ and U=F⊕I⊕P₀⁶. The ordinary comparisons q⊗U have dimensions 16→8 and are surjective. Indeed R₀⊗F=B⊗F=0, and q is surjective on the other two ordinary tensors. Both rows have zero first Tor with I, and P₀ is projective. Thus q₁ is an isomorphism on all of Tor₁(B,U). Take g to include C identically in one original R₀ coordinate. This meets the [receiver field conditions](2026-11-18-172346-finite-left-dimension-forces-the-receiver-field-onto-in-every-degree.md) in every degree.

## A projective presentation for the shared classes

The images of efh, ehz, fhz, fhs form a basis of B₃. Put one copy of these four words in each coordinate of P₃² to define λ:P₀⁸→P₃². Make a source by the presentation

    0 → P₀⁸ → P₄⁴ ⊕ P₂⁸ → M → 0,

where the top component of the relation matrix is dλ and the bottom component is the diagonal matrix with all eight entries ξ. The eight copies of ξ have separate target coordinates and are nonzero, which gives injectivity. Map the P₄⁴ to F in U by the presentation quotient. Map the eight P₂ into separate J e₁ columns by their top generator u₁, annihilated by ξ. These define the added and original components of the first product. In the added component use a single bottom generator in B⊗P.

Both components of the relation matrix vanish after tensoring with B, on the upper generators since B₄=0 and on the lower generators since ξ is the quadratic defining relation. Thus Tor₁(B,M) has dimension eight. Its map to Tor₁(B,U)=B₃² is the chosen cubic basis. Its map to the eight copies of Tor₁(B,J e₁) sends each class to the nonzero ξ cycle on u₁ in its own column. There are no higher classes on any of the three modules. On the inflated source the field structural map in Q(iM) injects in every degree, since g is the identity into an original projective coordinate.

For an ordinary realization take P=P₀⁸⊕P₁⁸, marking the entire bottom of I⊕P₀⁶ and sending P₁⁸ to zero under α. The source and receiver have vectors (92,80,48,20,4) and (8,22,30,18,4). The base has dimension 138, the original block with the added coefficient has dimension 1814, its P column has dimension 4160, the row and its P evaluation contribute 156, and the three cyclic sources with their arms contribute 498. Thus the algebra has dimension 6766.

In the opposite first-product comparison the ordinary map from R₀⊗M has a 64-dimensional kernel. Its domain has dimension 176: the sixteen bottom relations inject into the lower component after tensor with R₀ since its bottom generators are free through degree two. Its image has dimension 112. The upper component maps to R₀⊗F=0. On each of the eight lower copies the image of P₂→J e₁ has bottom dimension seven, and R₀⊗(−) on these modules reads two copies of the bottom. The selected kernel therefore gives a shift of the intermediate right simple in its second signed power. [Original column at two and its seven-dimensional bottom](2026-11-18-165549-a-mixed-quadratic-product-covers-the-first-tor-and-the-original-column-tests-every-intermediate-row.md#the-right-coefficient-and-the-active-submodule-of-the-first-column)

## The graded determinant excludes every integral source vector on this receiver

The exclusion holds for every choice of M, P and the maps, with only the displayed vectors of B,C,U fixed. In the basis (1+x)ⁱ put D equal to multiplication by 2(1+x) modulo (1+x)⁵, F_y=(1+yD)⁻¹, and let m denote the five coefficients of the source in this basis. The old Cartan pairing gives

    a=(1,1,0,−3,1),        r=(2,2,2,2,0),        u=(2,0,0,2,4).

The [graded determinant](2026-11-18-152046-a-projective-row-kernel-passes-the-extension-comparisons-and-a-terminal-evaluation-retains-a-quotient.md#the-dimension-and-graded-determinant) equals 1+y aF_yu+y²rF_ym+y³[(aF_yu)(rF_ym)−(aF_ym)(rF_yu)]. Since r and u have even entries, every nonconstant coefficient is even. Finiteness on either side would force the polynomial to be identically one by the unit leading-coefficient condition. Its linear coefficient is already zero. Equating the coefficients in degrees two through six to zero and dividing each equation by its common integer factor gives the following augmented matrix, with m₀,…,m₄ as unknowns.

    1   1   1   1   0  |   4
   −3  −3  −1   6  −2  |   0
    2   0  −8  −3   1  |  −6
   −1   7   3   2  −1  |  −2
   −3   1   1   1   1  |   0.

The determinant of the coefficient matrix is 1172 and its unique solution is (520,−145,263,534,908)/293. The change of basis from an ordinary dimension vector is integral. No source can therefore make either ordinary regular dimension finite. For the specified source the polynomial is 1+168y²−848y³−80y⁴+3104y⁵−2688y⁶. The actual eight-class comparison can be retained independently of this scalar obstruction, but a successful continuation must change at least one of the three right-coefficient, intermediate-row or receiver dimension vectors.
