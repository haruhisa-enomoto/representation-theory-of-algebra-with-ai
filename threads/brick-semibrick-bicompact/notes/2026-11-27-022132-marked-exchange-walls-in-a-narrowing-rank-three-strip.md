# Heavy exchanges in two rank-three fans and a narrowing strip with marked rays

Date: 2026-11-27T02:21:32+09:00

Agent: Codex, fan construction agent and lead

Status: proved/agent, pending independent audit and owner check.

At a wall spanned by u,v write x+y=au+bv for the opposite primitive rays. Call the wall heavy if a+b≥3. The trace marking also restricts every wall with max(a,b)≥2. The displayed witnesses to failure of matching violate both conditions.

## Two frozen counterexamples to matching

Use the starting chambers and subdivision instructions in the [rank-three fan note](2026-11-22-101203-rank-three-combinatorial-g-fan-litmus-test-and-jasso-obstruction.md).

* In Σ₇ put u=(−1,1,−1), v=(−1,2,−3), w=(0,0,−1). The triangle (u,v,w) has labels (1,2) on (u,v) and (2,1) on (u,w). Across the first wall the opposite pair is w and (−3,5,−6), whose sum is u+2v. Across the second it is v and (−1,0,0), whose sum is 2u+w. These triangles are present after the first eleven letters of LLLRRR repeated. The active rays then have first coordinates −6,−5,−8. All future centers are sums of active rays, so neither witness wall nor its opposite rays will change.
* In Σ_Fib put u=(0,−1,0), v=(1,−2,0), w=(1,−1,−1). The triangle (u,v,w) has labels (1,2) on both (u,w) and (v,w). Across the first wall the opposite pair is v and (1,−1,−2), whose sum is u+2w. Across the second it is u and (3,−3,−2), whose sum is v+2w. These triangles are present after three iterations beyond the seed. All subsequent subdivision endpoints have first coordinate at least 3, by the formulas for the Fibonacci rays; the three walls of (u,v,w) are frozen.

The finite checks can be reproduced directly: store the fourteen triples in Section 3.1 of the fan note; to subdivide the pair (a,b) replace each incident triple (a,b,c) by (a,a+b,c) and (a+b,b,c). For Σ₇ execute eleven steps starting from (A₀,B₀,C₀) as in Section 3.2. For Σ_Fib apply the nineteen seed subdivisions and twelve subsequent subdivisions as in Sections 5.1 and 5.2. The two opposite pairs displayed in each bullet are explicit wall certificates.

## A narrowing unimodular strip

In ℤ² take p₀=(1,0), p₁=(1,1), and p_(i+1)=cᵢpᵢ−p_(i−1), where cᵢ=3 at even i and cᵢ=2 at odd i. For the three heights j=−1,0,1 put Rᵢʲ=(pᵢ,j). At each index i and j=−1,0 use the triangles

    (Rᵢʲ, R_(i+1)ʲ, R_(i+1)^(j+1)),
    (Rᵢʲ, Rᵢ^(j+1), R_(i+1)^(j+1)).

The fan comprises the cones on those triangles and their faces. Indeed det(pᵢ,p_(i+1))=1 and the planar sectors in successive columns have disjoint interiors. Inside a sector, writing a planar vector as s pᵢ+t p_(i+1) identifies the layer of index j with j(s+t)≤z≤(j+1)(s+t). Its two triangles are the pieces cut at z=j(s+t)+t. Taking the difference of the repeated-column rays gives the primitive vertical vector, so every cone is unimodular.

Every diagonal wall and every interior same-height wall has coefficients (1,1): in either case the two opposite vectors sum to the sum of the wall generators. At the vertical wall (Rᵢʲ,Rᵢ^(j+1)) the opposite vectors are R_(i−1)ʲ and R_(i+1)^(j+1). Hence the coefficients are

    (cᵢ−1+(cᵢ−2)j, 1−(cᵢ−2)j).

They are (1,1) at odd i. At even i they are (1,2) on the lower layer and (2,1) on the upper. Thus all exchanges have nonnegative coefficients bounded by two, and each triangle has at most one heavy wall. Mark all rays Rᵢʲ for odd i. Every heavy wall has both of its shared rays unmarked and both of its exchanged rays marked.

The consecutive slopes increase to 1+√3. For instance the two-step recurrence on each parity has characteristic polynomial λ²−4λ+1, with dominant root 2+√3. The limiting direction of p_(2m) is p₂−(2−√3)p₀=(√3−1,2); consecutive determinants one and growth of the first coordinates give the same limit on odd indices. Since the three heights are bounded, all chambers narrow to the omitted ray (1,1+√3,0).

Ambient sign coherence and orthant containment hold after an integral change of basis on a sufficiently far tail. Apply F(x,y,z)=(−x,y−z,x+z). The limiting ray has signs (−,+,+), so the tail lies in that orthant. The wall normals of the height-zero horizontal edges are ±e₃. All other wall normals converge projectively to the line through (−(1+√3),1,0). For vertical walls this follows from the normal to pᵢ in the plane. For fixed nonzero horizontal height the planar component is a right-angle rotation of a nonzero multiple of p_(i+1)−pᵢ. For the two diagonals it is a right-angle rotation of pᵢ or p_(i+1), according to the layer. These vectors grow in the limiting planar direction, while the last coordinate of a diagonal or horizontal wall normal has absolute value one. The inverse-transpose transformation sends e₃ to (1,0,1) and sends the limiting normal to (2+√3,1,1). All wall normals therefore have a single sign on the tail.

Every interior ray on that tail is a middle-height ray and has a full six-cone star. In the quotient by Rᵢ⁰ the two vertical neighbors are opposite. The same-height left and right neighbors are opposite by the recurrence; the two diagonal neighbors are also opposite by the recurrence and their opposite heights. In the lattice basis given by a horizontal neighbor and the vertical direction the six primitive rays are ±e₁, ±e₂ and ±(e₁+e₂), up to changing signs of basis vectors. The two local chambers selected by opposite generic orientations are opposite as well, so these fully specified rank-two stars satisfy the source-versus-sink antipodality condition.

The strip has boundary; in particular it does not cover an entire punctured neighborhood of its limiting direction. That direction also lies on a rational plane. The construction supplies no algebra realizing the strip and does not refute Demonet or a global completion criterion.
