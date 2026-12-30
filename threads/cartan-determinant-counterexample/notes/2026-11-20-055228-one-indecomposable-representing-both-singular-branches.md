# One indecomposable can represent both singular branches

Date: 2026-11-20T05:52:28+09:00
Agent: /root/endomorphism
Status: proved/agent, unaudited; integral numerical assertions and the indicated binary syzygies verified-computationally.

Let M be the fourteen-summand four-axis generator, K its nine-dimensional kernel, and Y,gY and W₁,W₂ its two returning and plane branch pairs. Write F=Hom(M,−). The sole new indecomposable in the joint nonzero relative extension of k by Y⊕gY is Z=K/J²K. In the singularity category of End(M), F(Z) is isomorphic to F(Y)⊕F(gY). Nevertheless End(M⊕Z) is singular in every characteristic, with ordinary, invariant, and anti-invariant Cartan determinants (1,−1,−1).

## The module and its two resolutions

Set P=L⊕gL⊕A⊕gA, with respective top covectors x₂,x₄,x₁−x₂,x₃−x₄ describing the four independent radical branches, and let K be the kernel of the sum of the four top maps P→k. More precisely, in the top hyperplane t₁+t₂+t₃+t₄=0 of K, x₂, x₄, x₁−x₂ and x₃−x₄ act by the four coordinate functionals, with images in four respective radical lines. The last two lines continue to independent socle lines u=x₁²K, v=x₃²K. In the integral models

    Y ≅ K/u,     gY ≅ K/v,     Z=K/(u+v).

For the first identification use the three independent top coordinates (a,b,c) of K, with fourth −a−b−c. Replacing c by −a−b−c exchanges the third and fourth coordinate functionals of the returning-module presentation; the corresponding radical vectors are interchanged and the x₃ square is retained. The change of coordinates is unimodular. The second identification follows by the half-turn. In Z the four hyperplanes are in general position, so an endomorphism preserving them is scalar on the top. Its scalar-zero kernel is radical. Thus Z is absolutely indecomposable, has dimension seven, and is fixed by the half-turn.

The ordinary exact sequence

    0 → K → Y⊕gY → Z → 0

uses the two quotient maps from K and the difference of their further quotients to Z. Since u∩v=0 and Z=K/(u+v), this is exact over every field. For any designated source N, the deficit at its augmentation after applying Hom(N,−) is

    dim Hom(N,Z) + dim Hom(N,K) − dim Hom(N,Y) − dim Hom(N,gY).

It is zero for each of the fourteen old summands and all four branches, and equals one for N=Z. The script evaluates these integer dimensions by universal graded commuting-arrow equations, summing the three homogeneous dimensions for the ungraded result. For the regular old source T₄ the equality also follows directly from ordinary exactness. Hence F(Z) is isomorphic to F(Y)⊕F(gY) modulo perfect complexes, since F(K) is projective.

In particular Z has boundary the sum of the two free diagonal summands over the returning host after removing M. Over the plane host it has boundary the sum, in both channels, of the known unshifted and degree-two shifted free summands representing Y and gY. Both statements follow by applying the derived quotient to the displayed short exact sequence over that host.

## Why the relative pushout produces this connector

An M-exact extension means that Hom(M,−) preserves surjectivity at its last map. The approximation P→k has kernel K, so for a branch V,

    dim Ext¹_M(k,V) = dim Hom(K,V) − dim Hom(P,V) + dim Hom(k,V).

In the order Y,gY,W₂,W₁ the four dimensions are (1,1,0,0) over every field. The map K→Y represents its nonzero class: it induces an isomorphism on three-dimensional tops, while every map from any of the four summands of P to Y has image in its radical. Indeed for each such summand at least three of the four tangent covectors must vanish on the image of its top. Any three are independent, and radical corrections cannot affect the four coefficients modulo the socle arising in degree two. More explicitly, the four first branches remain independent in rad(Y)/rad²(Y), so the vanishing conditions force the top image to be zero. The conjugate argument applies for gY.

Push out K→P along the pair of nonzero classes K→Y⊕gY, giving an exact sequence 0→Y⊕gY→E→k→0. The preceding sequence exhibits E as an extension of Z by P. Each component of K→P kills at least one of u and v, so it extends to Y⊕gY using one of the two quotient projections. This gives a retraction E→P. Thus E≅P⊕Z over every field.

This classifies the common semisimple mediator of this type in arbitrary multiplicity. If the quotient is kᵃ and the kernel is Yᵇ⊕gYᶜ with possible further plane branches, its M-exact class consists of two ordinary matrices kᵃ→kᵇ and kᵃ→kᶜ. The plane branches split off. The two kernels in kᵃ have a simultaneous direct-sum decomposition into their intersection, complements in each, and a complement to their sum. Choosing bases accordingly and in the two codomains splits the class into blocks of size at most (1,1,1). The only blocks involving both channels are the joint nonzero fork blocks just analyzed. Each supplies Z as its only new nonprojective indecomposable summand. Over GF(2) the separate right-approximation computations also give Ext¹_M(U,V)=Ext¹_M(U,k)=0 for every ordered pair of branches U,V, ruling out direct M-exact branch splicings and the reversed k-socle construction there.

## Cartan signs and compatibility

The Cartan signs of End(M⊕Z) are (1,−1,−1). The cyclic weight-three graded Cartan determinant after omitting T₄ evaluates to 10 at a primitive cube root and equals 1 at 1, so the regular three-sheet cover has determinant 100. The ungraded algebra is therefore singular over every field by the established T₄ truncation comparison and the finite-global-dimension implication for graded covers. In the ordinary signed calculations T₄ contributes one unit pivot: its Hom row agrees with that of T₃ against every module killed by J³, and their difference against T₄ is one. Since Z is a quotient of the graded K by its full second radical, all requisite gradings are explicit.

Over GF(2) there is a direct syzygy explanation. For the generator M⊕Z, the first relative cover of Y has source T₂⊕B⊕K and an indecomposable eleven-dimensional kernel. The second relative kernel contains Y as a direct summand with multiplicity one. The same holds for gY by conjugation. Thus the two nonprojective functors still recur separately in their minimal second syzygies after the one-object repair.

There is also an asymmetry between the smooth hosts. Adjoining Z to M⊕Y⊕gY gives a stratifying extension over every field. Its restricted projective has dimension one by the displayed K-resolution, whose only defect evaluated at Z is one at the augmentation. Thus the new quotient simple has a length-two resolution beginning at its own projective and continuing entirely on the old host. This makes the extension smooth by induction and restriction as in the two-host proof. In contrast, the ordinary determinant of End(M⊕W₁⊕W₂⊕Z) is −3 in every characteristic. The same sequence gives pd Hom(M⊕W₁⊕W₂,Z)=4, using that K is present and the returning branches have projective dimension four. Over GF(2) the self-evaluation defects of that resolution are (1,2,0,2,0). Their alternating sum is the Schur factor −3. Thus finite projective dimension of the restricted connector over both smooth hosts does not suffice for the second extension to be smooth.

The [integral and binary replays](../../../results/cartan-determinant-counterexample/2026-11-20-smooth-halfturn-generators.md) use QPA and the graded four-axis models.
