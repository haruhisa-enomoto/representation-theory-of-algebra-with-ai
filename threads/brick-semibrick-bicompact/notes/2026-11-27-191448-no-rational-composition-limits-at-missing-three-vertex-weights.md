# No rational asymptotically semistable composition vector at a missing rank-three weight

Date: 2026-11-27T19:14:48+09:00
Agent: OpenAI Codex, curve discovery agent
Status: proved/agent, pending independent audit and owner check.

In rank three, no sequence of nonzero modules over an E-finite algebra over an algebraically closed field can approach both a rational normalized composition vector and zero normalized instability at a missing weight. In particular the entire common limiting segment of the two torsion classes avoids rational points. The proof uses continued fractions and both completions of an indecomposable presilting complex.

The [proportional-defect theorem](2026-11-18-121854-proportional-defects-of-projective-maps-on-bricks.md) proves the uniform proportional defect for all noninvertible projective maps of bounded size. The estimates below use dependence on the size of a presilting representative and the geometry of the normalized submodule polytopes.

## A bound retaining the size of the weight

Work over an algebraically closed field with A basic of dimension D. Fix an integral g in its two-term silting fan, represented by the minimal presilting differential U in disjoint projective terms. Set h=‖g‖₁. For a finite E write δ_U(E) for the sum of the dimensions of the kernel and cokernel of Hom_A(U⁻¹→U⁰,E). For N(E), the convex hull of submodule composition vectors, one has

    δ_U(E)=2 max_{x∈N(E)} g·x − g·[E].

For example, complete U to a silting complex. The associated torsion part tE has its evaluation by the differential of U surjective, while that differential acts injectively on E/tE. The kernel therefore has dimension g·[tE]. Each submodule of E maps into E/tE with nonpositive weight and meets tE in a submodule of weight at most g·[tE], since its quotient in tE has nonnegative weight. This proves the maximum expression; the index gives the cokernel.

The trace and cotrace construction of the November 18 12:18 note provides a subquotient Y∈J(U) with

    ℓ(E)−ℓ(Y) ≤ D h δ_U(E).

Indeed both H⁰U and H⁻¹νU have dimension ≤Dh, and the respective trace and cotrace losses are bounded by their dimensions times the kernel and cokernel dimensions. This estimate applies to arbitrary E. In the interior of a full chamber J(U)=0, so δ_U(E)/ℓ(E)≥1/(Dh).

Suppose along a sequence of finite bricks of unbounded length the vectors [E]/ℓ(E) converge to z and N(E)/ℓ(E) converge in the Hausdorff metric to K. Set

    H(g)=2 max_{x∈K} g·x − g·z.

For g fixed in a nonfull cone let C_g be the convex hull of the normalized composition vectors of the simple objects of J(U). The subquotient estimate and a composition series inside J(U) give

    dist₁(z,C_g) ≤ 2Dh H(g).

For a nonzero Y, normalizing its ordinary dimension by its own length rather than ℓ(E) costs at most (ℓ(E)−ℓ(Y))/ℓ(E) in one-norm. If Y=0 then Dh δ_U(E)/ℓ(E)≥1 and simplex diameter two suffices. In a least-rank, least-dimension E-finite counterexample the November 18 theorem gives H(g)>0 for each nonzero rational g. Thus the normal cone at z/2 in K contains no nonzero rational vector.

## Rank three at a rational z

Assume A is E-finite of rank three and the unit stability weights of the bricks converge to a missing unit direction θ. Write z=z₀/ℓ(z₀) with z₀ a primitive nonnegative integral vector. Then θ·z₀=0 and K lies in θ·x≤0. Write Π=z₀⊥. Let g be a primitive integral vector in Π with direction near θ and h=‖g‖₁. Every such g is in the fan by E-finiteness and is in the fixed mixed orthant of θ. Along any sequence of such directions converging to θ, h tends to infinity since θ is irrational.

**The arithmetic strip consists only of presilting rays.** If H(g)<1/ℓ(z₀), all indecomposable summand rays u of d_g belong to Π. Indeed write g=Σmᵢuᵢ with positive integer multiplicities. Additivity of the projective evaluation defect on this cone gives H(g)=ΣmᵢH(uᵢ), and H(uᵢ)≥|uᵢ·z|. A nonzero uᵢ·z₀ would therefore contradict the bound. Three independent summands in Π are impossible. With two summands u,v, the unique simple in their Jasso reduction has class ±u×v by unimodularity, hence exactly z₀. There are finitely many bricks of this vector and all their semistability walls are closed and avoid θ by Claim 4, since W_θ(A)=0. Thus, on a sufficiently small fixed neighborhood of θ, H(g)<1/ℓ(z₀) forces g itself to be an indecomposable presilting ray. This includes every primitive g sufficiently close in *absolute distance* to the ray ℝ₊θ, because H is homogeneous Lipschitz and H(θ)=0. In particular all sufficiently late ordinary continued-fraction convergents in the rational plane Π are actual fan rays. No two distinct such rays span a common cone in that neighborhood: their wall simple would again have vector z₀.

**The inverse-linear lower bound on Π.** For such a fan ray, the classes β₁,β₂ of the two simple objects of J(U) form a basis of the integral lattice g⊥, by the c-matrix of a Bongartz completion. Their total length is at most Dh by Claim 117. Eventually z lies outside their closed normalized segment. Otherwise z₀=m₁β₁+m₂β₂ with nonnegative integral coefficients, at least one positive. Some simple has length ≤ℓ(z₀). Only finitely many such bricks exist and their walls avoid θ. For either β=βⱼ, the vector z₀×β is a nonzero integral multiple of primitive g, giving distance at least c_z h/ℓ(β) between the normalized classes. The three normalized classes lie on the affine line in g⊥ of vectors with coordinate sum one. Since z is outside the segment, its distance from the segment is its distance from one endpoint and is bounded below uniformly. The subquotient bound gives H(g)≥c/h on rays, and the preceding constant bound gives it for all sufficiently close primitive directions in Π.

**Both transverse directions occur in the exposed face.** For any unit e∈Π perpendicular to θ, the face K_θ of K exposed by θ satisfies

    max_{x∈K_θ} e·x > 0,       min_{x∈K_θ} e·x < 0.

To see this, choose the continued-fraction convergents on either side of θ in the rank-two lattice Π∩ℤ³. They have g=tθ+se with t comparable to h, s nonzero of the selected sign and |s|≤C/h. A point x_g∈K maximizing g satisfies H(g)=2g·x_g since g·z=0. Now θ·x_g≤0, so c/h≤H(g)≤2s(e·x_g). It follows that sign(s)e·x_g≥c/(2C). Along a subsequence the maximizers converge to a point of K_θ, since g/‖g‖₂→θ. This proves both strict inequalities. One may choose maximizing points of N(E)/ℓ(E) from actual submodules and pass to a diagonal limit; the Hausdorff limit and compactness give the same signs and weight zero. In particular K_θ has dimension two and z/2 lies in its relative interior: it contains 0 and z and points on both sides of their line within θ⊥. Strong exposure of just [0,z] is impossible. These deductions about H and K_θ need no quotient-minimality.

**Near-difference and a simultaneous Hom test.** On each of the strip rays above orient the two τ-perpendicular simple classes β₊,β₋ so that z₀=aβ₊−bβ₋ for positive integers a,b; positivity follows since z is outside their normalized segment and z₀≥0 is nonzero. Taking cross products with each β gives a,b≤C_zD, using their length bound and |β₊×β₋|=|g|. Both simple lengths are bounded below by a positive multiple of h as well, using the nonzero multiples z₀×β_± of g and the fixed size of z₀. After subselection a,b are fixed and the two normalized classes approach one another. For every m≥1 and every A-module Z of vector mz₀, the plus brick B₊ has simultaneously Hom_A(B₊,Z)≠0 and Hom_A(Z,B₊)≠0. Indeed (B₊)^{am} and (B₋)^{bm}⊕Z have equal class, and E-finiteness forbids zero Hom in either direction. Hom-orthogonality of the two Jasso simples gives the conclusion.

## Bongartz completion excludes the entire rational-limit scenario

In fact a rational z as above cannot occur. The strip lemma and the integral chamber coordinates give a contradiction without any assumption about transverse exposure.

Use ordinary consecutive continued-fraction convergents g,h of the irrational line ℝθ in the primitive plane lattice Π∩ℤ³, with g the later one, on the oriented positive half-line. These are primitive vectors forming a lattice basis, with g×h=±z₀, ‖h‖₂/‖g‖₂ bounded, and the absolute distances of both g and h from ℝ₊θ tending to zero. These assertions follow by writing the convergents in any fixed integral basis of the plane; the linear coordinate change affects the distances only by constants. In particular g is an indecomposable fan ray by the strip lemma. In the notation above z₀=aβ₊−bβ₋ with a,b>0. Thus h·β₊ and h·β₋ have the same nonzero sign: their positive multiples agree, and if both were zero then h would be parallel to g.

By [the linear Bongartz bounds, Theorem 2](2026-11-23-092418-primitive-cross-products-linear-jasso-bounds-and-local-cohomological-linearity-in-rank-three.md) (Claim 117), the two Bongartz completions at this ray have dual column bases of the shapes (c₀,β₁,β₂) and (c₀′,−β₁,−β₂), with g·c₀=g·c₀′=1 and ‖c₀‖₁,‖c₀′‖₁≤D‖g‖₁. Choose the one for which the last two columns evaluate positively on h, and call its first column d₀. Write h=tg+v with v Euclidean perpendicular to g. Then |t| is bounded and ‖v‖₂=‖z₀‖₂/‖g‖₂. Consequently

    |d₀·h| ≤ |t|+D√3 ‖z₀‖₂,

uniformly in the convergents. Choose a fixed positive integer M larger than this bound. The integral point Mg+h pairs positively with all three dual columns of the chosen completion: on the first it gives M+d₀·h>0 and on the last two the original positive values of h. Hence Mg+h lies in the interior of a full-dimensional silting chamber. But Mg+h is primitive (g,h are a lattice basis), lies in Π, and has absolute distance tending to zero from ℝ₊θ. The strip lemma says it is an indecomposable fan ray. This is impossible. This argument uses the precise sizes of only the two canonical Bongartz and co-Bongartz dual columns, independently of every other chamber in the link.

The argument applies to any sequence of finite modules for which the normalized Newton polytopes converge to K, the normalized dimension tends to z, and H(θ)=0 at a missing θ. Strict stability and even indecomposability of the sequence are unnecessary. For example, if two sequences of normalized θ-asymptotically semistable classes approach x,y, direct sums with suitable multiplicities give any prescribed limit in [x,y]. The Newton-support function of a direct sum is the sum of those of its constituents; this follows from submodule images and intersections in direct sums. Thus no rational point can occur on such a segment. This conclusion excludes rational points in the known two-sided limiting segment when its endpoints are realized by the alternating brick sequences stable at weights tending to θ.

For every fixed rational normalized composition vector z there are in fact ε,δ>0 such that for every unit missing θ and every finite nonzero M with ‖[M]/ℓ(M)−z‖₁<δ one has

    (2 max_{U⊂M} θ·[U] − θ·[M])/ℓ(M) ≥ ε.

Otherwise pass to limits using compactness of the missing unit set (Claim 4), simplex and normalized Newton polytopes, obtaining H(θ)=0 with rational total vector z. This global instability gap applies simultaneously to all missing weights and all module dimensions near the prescribed ray.

## Two distinct sequences stable near the same totally irrational weight

Use the [five-leaf star](2026-11-27-183749-hereditary-stars-at-irrational-missing-weights.md), with c=√2−1 and λ₁,…,λ₅ linearly independent over ℚ(c) in (1,1.001). In coordinates center first let θ=(−cΣλⱼ;λ₁,…,λ₅). Its first sequence of stable configurations has five general leaves of equal dimension d with d/N→c at center dimension N. Every projective nonisomorphism of bounded size has proportional defect on this sequence. For a class g with g₀+cΣⱼgⱼ≠0 use the absolute index. For a nonzero class with equality one has g₀=Σⱼgⱼ=0, so the subrepresentation consisting of a positive leaf and its central image gives positive proportional kernel dimension. For class zero use nilpotence of the residual noninvertible projective endomorphism and the positive vertex proportions.

For the second sequence set

    b=(cΣλⱼ−(λ₁+λ₂)/2)/(λ₃+λ₄+λ₅).

Take even N→∞. The first two leaves of a general configuration have dimension N/2 and the other three dimension d with b_N=d/N→b. All configurations are stable for large N on a nonempty open set at the weight with the same leaf coordinates but center coordinate −(λ₁+λ₂)/2−b_N(λ₃+λ₄+λ₅), which tends to the same θ. The first two general leaves are complementary, so the nonisomorphism P_center→P₁⊕P₂ given by the two arrows evaluates to an actual isomorphism. All five arrows and every vertex still have positive proportional rank.

To prove stability, put bⱼ=1/2 for the first two leaves and bⱼ=b_N for the rest. A destabilizing p-plane W in the center would have feasible intersection dimensions hⱼ with δⱼ=hⱼ−bⱼp and Σλⱼδⱼ≥0. With ε=.001 we get Σδⱼ≥−5ε min(p,N−p), using |δⱼ|≤min(p,N−p). The total Schubert codimension for fixed W is Σ hⱼ(N−bⱼN−p+hⱼ). Its expansion is the base value [1/2+3b_N(1−b_N)]p(N−p), plus Σ Lⱼδⱼ, plus nonnegative squares, where Lⱼ=N−p−bⱼ(N−2p) belongs to [0,N]. Subtracting the common low-leaf coefficient gives

    Σ Lⱼδⱼ = L₃ Σδⱼ − (1/2−b_N)(N−2p)(δ₁+δ₂).

The first term is at least −10εp(N−p). For p≤N/2 one has δ₁+δ₂≤p and N−2p≤N−p. For p≥N/2 one has δ₁+δ₂≥−(N−p) and 2p−N≤p. Thus the second term costs at most (1/2−b_N)p(N−p). Since b lies in (.35,.365), the resulting factor 1/2+3b_N(1−b_N)−10ε−(1/2−b_N) exceeds one for all large N. This is larger than dim Gr(p,N), and the same incidence argument as in the first sequence gives stability over every algebraically closed field. A center of full dimension with a missing leaf has negative weight, and a zero center gives the zero subrepresentation.

This realizes exact invertibility and its uniform bounded-size exclusion at the same missing limiting weight in the same E-infinite algebra. The normalized ordinary dimension vectors differ for the two sequences, a necessary distinction for this construction.

Status: proved/agent, pending independent audit and owner check.
