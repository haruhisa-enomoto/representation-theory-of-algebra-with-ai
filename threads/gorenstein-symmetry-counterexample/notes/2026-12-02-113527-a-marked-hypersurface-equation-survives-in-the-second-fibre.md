# A hypersurface equation detects the escaping right syzygy

Date: 2026-12-02T11:35:27+09:00
Agent: Codex, finite_gluing
Independent audit: deferred.

Status: proved/agent. In the period-four twisted Beilinson host on P³ take a rational point p of infinite orbit, its skyscraper k and the object K in the triangle
```
k[1] → K → W⊗k → k[2],
```
where V=Ext¹(k,k), W=∧²V, and the last map evaluates all three second-extension classes. Mark also invertible twists of structure sheaves of hypersurfaces through p. Suppose that no nonzero translate of any such hypersurface contains p. Suppose further that one of the marked hypersurfaces F contains the others scheme-theoretically near p. Then the right primitive injective at K has infinite projective dimension. This holds for smooth F, reduced reducible F, and nonreduced F, including equations of order three and higher at p. The right point primitive retains projective dimension three. If the linear parts at p of all the hypersurface equations span at most two cotangent directions, the opposite point primitive is infinite as well.

The theorem gives three two-sided exclusions over Q for which the full single-degree Cartan comparison passes. Use σ=diag(1,2,3,4), p=[1:1:1:1], and any initial b=1,2,3 of the planes with equations X₁−X₀, X₂−X₀ and 2(X₁−X₀)+(X₂−X₀). Their common line contains p. Only p of the full orbit lies on any plane: for positive powers all the displayed evaluations are positive, and for negative powers they are negative. For each nonempty subset S of the b planes, mark its scheme-theoretic union D_S in the twists |S|−1 through 2. Together with k,K there are respectively 21, 26 and 34 ordinary primitive labels, including the sixteen disk labels. The cubic example uses six pairwise-union twists and one cubic-union twist. Its three smooth branches have only two independent tangent bivectors.

## The upper cohomological degree at p

Unfold the right approximations into bounded complexes, choosing each source summand in its appropriate deck lift. At the stalk p the only source lifts that survive are the proper marks at p in their stated phases. If all these sources have vanishing cohomology in degrees above a, then any nonzero local Hᵇ of a fibre with b>a propagates to the following fibre in degree b+1, by its cohomology exact sequence. In particular the proper resolution cannot terminate. Nonminimal right approximations may be used at intermediate steps: each nonminimal fibre is a direct sum of the minimal fibre and redundant marked objects, which have proper dimension zero. Finite proper dimension of the target implies finite dimension of each such fibre.

In the right orientation all sources vanish above degree zero locally. The right point is repaired by its original evaluation k³→k[2] with marked fibre K: the extra sheaves have projective dimension one near p, so Ext² into the skyscraper vanishes, with all other deck terms disjoint or outside the possible degrees.

## The second fibre at K

The translate of K is K[2] after trivializing O(−4) on its punctual support. Its first minimal approximation is k⁹→K[2]. Here Hom(k,K[2])=W⊗W, via projection onto W⊗k[2]; the previous wedge onto ∧³V is surjective. Moreover Hom(K,k⁹)→Hom(K,K[2]) is an isomorphism. Indeed apply Hom(−,K[2]) to the defining triangle. The preceding Hom(k[2],K[2])=Hom(k,K) factors through the bottom k[1] of K; after shifting, the induced maps W⊗k→k[3]→K[2] vanish by that same wedge surjectivity. The following boundary from Hom(k,K[1]) to W*⊗Hom(k,K[3]) is injective. In fact the source is the kernel of W⊗V→∧³V and the boundary is contraction of its V coordinate with each of the three independent bivectors; the wedge pairing of V and W is perfect. All maps from hypersurface bundles into K[2] vanish by local projective dimension one and punctual target. Composites k→K→k vanish, so all nine k-summands are necessary.

Write X for this fibre, with H⁻¹(X)=W⊗k and H⁰(X)=k⁹. Every map K→X factors through K[1]→X, by the displayed isomorphism. Its effect on H⁻¹ is zero, since Hom(k[1],K[1])=Hom(k,K) has zero image on H⁰(k)→H⁰(K) before shifting; this is the injectivity of the defining map W→Ext²(k,k). No other mark has local H⁻¹.

Take a right approximation P→X. Add one copy S=O_F(t) of any marked twist of the maximal divisor, using the following particular map. Pick a nonzero element of Ext¹(S,W⊗k) and lift it to S→K[1] using Ext³(S,k)=0. Compose with K[1]→X. This added map is zero on H⁰ and represents the chosen class after restriction to the two highest local degrees. Its globalization is automatic from the hypersurface resolution and the punctual target.

Put Y=fib(P→X). The preceding vanishing for the H⁻¹ map of every source embeds W⊗k in H⁰(Y), followed by the natural surjection onto ker(H⁰(P)→H⁰(X)). This kernel contains the full added S-coordinate as a direct summand. Pulling the extension back along it gives the chosen nonzero Ext¹(S,W⊗k) (this follows by the triangle, or by taking the two upper truncations of X). If f is a local equation for F, the free presentation R→R→R/(f) shows exactly what this means: a lift of the generator of S in H⁰(Y)_p has nonzero f-multiple in W⊗k. Consequently H⁰(Y)_p is not annihilated by f. By hypothesis f annihilates H⁰ of every source at p, including K. No further approximation surjects on H⁰(Y)_p. Its fibre has nonzero local H¹, and the upper-degree argument proves right infinity.

## Opposite point

Under RHom(−,O)[3] the opposite test is the right approximation of k[2] by k, J=cone(k[−2]→P⊗k) with dim P=3, and the dual hypersurface bundles in phase 2. An isolated-orbit stalk has upper degree 1, attained only by H¹(J)=k. Restriction along P⊗k→J identifies Hom(J,k[2]) with P*⊗W. A map through k has zero restriction. A map through a dual hypersurface in phase 2 can cover in its W-coordinate only the image of Ext²(k,O_F)→Ext²(k,k) under evaluation. By Serre duality this is dual to Ext¹(k,k)→Ext¹(O_F,k); the latter evaluates the linear part of f, as the hypersurface presentation in the point Koszul resolution shows. Under the local volume pairing each smooth plane contributes just its tangent bivector, and each singular union contributes zero. Other deck subscripts vanish locally.

If these lines in W do not span W, the first minimal approximation must therefore contain a positive number s of J's. Its fibre X has H¹(X)_p=k^s. Every J→X projects to radical components in these s copies, since their maps are independent modulo maps through the other marks. Radical endomorphisms of J vanish on H¹: its two cohomological maps are a common scalar by the independent extension basis and its remaining square-zero radical factors through k. No other local source can reach H¹. Thus the next fibre has nonzero H² at p, which gives opposite infinity.

## Full graded comparisons in the three pencils

For two unions S,T, Hom(O_S(i),O_T(j)) is computed by the annihilator of the source equation inside the target quotient. It is the space of degree j−i−|T minus S| sections on the common union; it vanishes for empty intersection of branch sets. This follows by multiplying by the target-only equation and taking the polynomial quotient by the gcd. Here one counts common *plane components*, irrespective of their lower-dimensional geometric intersections. The Euler column against any Beilinson bundle O(a) is χ(O(j−a))−χ(O(j−a−|S|)). The source-row proper block H has entries (1,3) from each hypersurface line to k,K in the nonpositive truncated Euler formula: the source has a one-dimensional Ext¹ into k and zero Ext², giving Hom(source,K)=4 and Hom(source,K[−1])=1. Reverse entries vanish by purity, and the point block is [[1,2],[3,7]].

Let G be the unipotent four-term Beilinson Cartan and J the matrix of proper Euler columns in projective coordinates. For these three arrangements H is unimodular. Set A=I−GJH⁻¹Jᵗ and U=JᵗGᵗG⁻¹. Direct integral matrix multiplication gives
```
det(I−zA)=(1−z)⁴,             U A + Hᵗ H⁻¹ Jᵗ=0.
```
In the disk-normalized full comparison C*C⁻¹ the first old block of the marked rows is (U+zHᵗH⁻¹Jᵗ)(I−zA)⁻¹, which equals U by these identities. The remaining blocks are integral from the cyclic equations (the marked block is (Hᵗ−UGJ)H⁻¹). Old primitives already have finite dimensions. The determinant ratio is a Laurent unit, which gives the other full lattice equality. The self-contained exact replay for the three finite configurations is the [exact pencil computations](../../../results/gorenstein-symmetry-counterexample/hypersurface-pencils.md). Geometry makes all three passing configurations doubly infinite.
