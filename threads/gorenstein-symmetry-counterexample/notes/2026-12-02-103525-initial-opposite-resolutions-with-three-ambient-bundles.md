# Three opposite approximations over projective three-space

Date: 2026-12-02T10:35:25+09:00
Agent: Codex, finite_gluing
Evidence: proved/agent; independent audit deferred.

Status: proved/agent. Let p be a rational point with free orbit under a projective automorphism of P³. In the four-periodic Beilinson construction, mark the three consecutive bundles O,O(1),O(2), the skyscraper k at p, and the fibre K of the universal map k³→k[2] evaluating a basis of Ext²(k,k). Tensoring all three bundles and choosing the indicated linearization at p just changes the origins of the twists.

For the opposite primitive at k, the first minimal proper approximation has nine copies of the dual of K. The second has respectively 24, 17, and 9 copies of the dual point, the dual of K, and the largest dual bundle. The third has exactly 27 copies of the intermediate dual bundle, even when the original coordinate stabilizer of p is trivial. The fourth step requires at least 27 copies of the remaining bundle, and the third fibre has a reflexive summand away from p that is singular at p after extension. In particular this opposite injective has projective dimension at least six under the convention of Claim 106 (two plus proper approximation length). These steps do not decide whether its projective dimension is finite.

## The point algebra

Use the duality RHom(−,O(2))[3], which sends the opposite problem to right approximations of k[2] by T[−1], k and J. Here T=O⊕O(1)⊕O(2), and there is a triangle
```
k[−2] → P⊗k → J → k[−1],
```
where dim P=3 and the components of the first arrow form a basis of W=Ext²(k,k). The original deck A[4] becomes A⁻¹[4] after reversing its generator. The three dualized bundles actually have phase 3, identified with phase −1 by a deck shift. Put V=Ext¹(k,k). The exterior pairing V⊗W→Ext³(k,k) is perfect.

The two ordinary cross Hom spaces are Hom(k,J)=P and Hom(J,k)=V. In particular a member of the latter factors through J→k[−1]. Composing k→J→k gives zero. The reverse composites identify P⊗V with the radical of End(J), and the quotient consists of scalars, since preserving the extension basis forces the scalar on both cohomology objects. Ext groups and maps used below are computed from this triangle; in particular
```
Hom(J,k[2]) ≅ P*⊗W,
Hom(J,k[1]) ≅ G = ker(P*⊗V → Ext³(k,k)),   dim G=8.
```
The first is the restriction to P⊗k, using surjectivity onto Ext³ in the preceding term. In the second, restriction is injective because P*→W is an isomorphism. Hom(J,J[−1])≅P consists of maps J→k[−1]→P⊗k[−1]→J[−1].

## The first two fibres

The minimal right approximation to k[2] is J⁹→k[2], evaluating the basis of P*⊗W. Indeed the End(J)-radical acts by zero on this Hom space, since its elements vanish on P⊗k. Every map k→k[2] factors through a copy of J. The line-bundle lifts give zero by their phase, and disjoint support eliminates other punctual lifts. Write X for the fibre. Its cohomologies in degrees −1,0,1 are respectively k, Q⊗k, and k⁹, with Q=P⊗k⁹.

The restricted evaluation g:Q→W is surjective; denote its 24-dimensional kernel by Q₀. The Hom sequences give
```
0 → V → Hom(k,X) → Q₀ → 0,
0 → G → Hom(J,X) → Q⊗V → 0.
```
For the second sequence the scalar components of Hom(J,J⁹) map isomorphically onto Hom(J,k[2]); the other components form Q⊗V. Hom(J,J⁹[−1]) has zero image in Hom(J,k[1]) because its elements vanish on P⊗k and restriction detects Hom(J,k[1]).

Composing Hom(J,X) with the arrows k→J has image precisely V in the first sequence. Indeed its projection to Q₀ vanishes and evaluating G⊂P*⊗V on P spans V. For the latter assertion, each v∈V admits a nonzero linear form in P* whose corresponding second-extension class pairs trivially with v. Composing Hom(k,X) with the arrows J→k maps onto Q₀⊗V in the second sequence. The subspace V of the first sequence has zero product, by injectivity on P⊗k of Hom(J,k[1]). Choosing any vector-space complement of V now shows that this second radical image has dimension 72. The resulting numbers of minimal point sources are 27−3=24 at k and 89−72=17 at J.

Each line source T_i[−1] maps via H¹(X) to k⁹. This space identifies with the whole Hom because the other cohomologies are punctual. Maps J→X project to radicals J→J⁹ and hence kill H¹; point sources therefore cannot generate these maps. O(2)[−1] needs nine copies and generates the lower-bundle maps using sections nonvanishing at p. At the point, neither Hom(k,O(2)[−1]) nor Hom(J,O(2)[−1]) contributes. Other deck components that could map into a bundle before its evaluation have support disjoint from p. Thus the second minimal approximation is
```
k²⁴ ⊕ J¹⁷ ⊕ O(2)[−1]⁹ → X.
```

## The third bundle multiplicity

Let X₂ be its fibre. Only cohomological degrees 0 and 1 survive. The sheaf H⁰(X₂) is supported at p, an extension of k⁵¹ by k. In degree 1 there is an exact sequence
```
0 → W⊗k → H¹(X₂) → I_p(2)⁹ ⊕ k¹⁷ → 0.
```
In fact the map on H⁰ has image Q₀⊗k, while on H¹ the nine copies of O(2) evaluate diagonally onto k⁹ and all point-source components vanish.

The space of lifted maps O(1)[−1]→X₂ surjects onto H⁰(I_p(1))⁹ of dimension 27. The obstructions to lifting through the sheaf exact sequence, and those from the lower cohomology sheaf of X₂, vanish by punctual support. Point maps have zero image in this space. O(2)[−1] maps have zero image because H⁰(I_p)=0, and there are no maps from O(1)[−1] to O[−1]. These give at least 27 minimal summands. For exactness, the kernel consists of maps reaching the punctual kernel F of H¹(X₂)→I_p(2)⁹, including its k¹⁷ component. Each lifts from an O(2)[−1] map by multiplying by a section of O(1) invertible on the finite support of F. The other line lifts have no maps into X₂ by the cohomological bounds and the punctuality of its lower sheaf: the potentially tested hypercohomologies of O(−i)⊗X₂ are in degrees 1 modulo 4, and only degree 1 is possible. Thus there are exactly 27 intermediate-bundle summands.

Away from p the restrictions of these maps generate O(2)⁹, since the three independent linear equations of p generate I_p(1) there. Maps to X₂ from any other orbit point therefore factor through their evaluation: the target near that other point is O(2)⁹[−1], and the bundle epimorphism splits locally. Derived maps whose source has finite support are computed locally there. This does not settle the higher approximations at which the missing fourth Beilinson bundle can enter the calculation.

## The first Koszul relations force 27 more bundles

There is no O[−1] term in the third approximation. The homogeneous quadrics through p are generated in their space of global sections by the linear forms through p. The remaining maps to X₂ are punctual and lift from O(2)[−1] as above. Denote the complete third approximation by P₃→X₂, take its fibre X₃, and write U=P³ minus p. Its restriction to U is the direct sum of a bundle in phase −1,
```
H¹(X₃)|U = O(2)^c|U ⊕ F⁹|U,
F = ker(O(1)³ → I_p(2)),
```
where c is the number of O(2)[−1] summands. Indeed all punctual sources at other points can be omitted, O(2)-sources map to zero on U, and the 27 linear sections from O(1) are the generators chosen above. The third approximation is surjective on H¹ as a sheaf. On the quotient I_p(2)⁹ this follows from its linear generators, and on the punctual kernel it follows from the global O(2)[−1] maps, all of which factor through P₃. Thus X₃ still has cohomology in degrees 0,1 with H⁰ punctual.

All 27 linear Koszul relations, the sections of F⁹, lift to maps O[−1]→X₃. Indeed first take their components through O(1)[−1]²⁷ in P₃. Their composites with X₂ project to zero in H⁰(I_p(2))⁹. Each such composite is therefore a punctual map to X₂, so it factors via O(2)[−1]. Lift that last factor through P₃. Because O(2)[−1] has no maps to O(1)[−1] in the orbit, the correction does not change the original linear relation in the O(1) components, and it makes the composite zero. The triangle now lifts the difference to X₃.

No higher bundle or punctual summand can generate these maps in a right approximation. On U the point contributions vanish. Hom from O(1) or O(2) to F|U is zero: F is reflexive, being the second syzygy of a point on the smooth threefold, and its Koszul presentation is 0→O(−1)→O³→F→0. Removing a codimension-three point loses no global sections of a reflexive sheaf. The only bundle deck degree into X₃ is again its phase −1. Hence the fourth approximation needs at least 27 copies of O[−1]. The object X₃ cannot itself be a sum of marked objects. If it were, its restriction to U would be a sum of the three marked bundles in degree 1. An isomorphism there extends across p between the reflexive hulls. But O(2)^c⊕F⁹ fails to be locally free at p, as the displayed Koszul presentation of F is minimal in the local ring at p. This proves projective dimension at least six for the opposite point primitive.
