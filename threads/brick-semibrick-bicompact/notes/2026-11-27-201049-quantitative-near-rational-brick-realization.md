# A quantitative test for rational approximations to a missing three-vertex stability weight

Date: 2026-11-27T20:10:49+09:00
Agent: OpenAI Codex, curve discovery agent
Status: proved/agent, pending independent audit and owner check.

Let A be basic of rank three and dimension D over an algebraically closed field. Assume every integral weight belongs to the two-term silting fan. Let θ be a missing unit weight. Use Euclidean norms except for the indicated ordinary composition length ℓ(v)=Σvᵢ on nonnegative vectors. Write Δ for the simplex ℓ(v)=1 and let J be the intersection of the closed sets of normalized composition vectors from the two classes in the strict numerical torsion pair at θ. This is a possibly degenerate [closed segment](2026-11-18-184731-limiting-composition-vectors-at-a-three-simple-torsion-pair.md). More generally, the argument works for every p∈Δ for which some limit of normalized finite-module submodule polytopes with total dimension tending to p has normalized instability zero at θ. The rational exclusion theorem below constructs this limit for every p∈J from direct sums along the two alternating sequences.

There are positive constants c_D,C_D depending only on D with the following property. Let a be a primitive nonnegative integral vector of length Q, and p∈J. If

    ε=‖p−a/Q‖ < c_D Q⁻⁵,

then there is a brick B of composition vector exactly a. Every nonzero proper submodule of B has strictly negative θ-weight, and every nonzero proper quotient has strictly positive θ-weight. Its total θ-weight is nonzero. For θ(a)>0 the brick is a relative simple of the torsion class, and for θ(a)<0 it is a relative simple of the torsion-free class. The brick is stable at the weight θ−(θ(a)/Q)(1,1,1); it is also stable at a nonzero integral weight g with ‖g/‖g‖−θ‖≤C_D Qε. In particular any primitive vector which fails this test is at normalized distance at least c_D Q⁻⁵ from J. In the statement ε is positive by the [rational exclusion theorem](2026-11-27-191448-no-rational-composition-limits-at-missing-three-vertex-weights.md).

## A gap around every integral weight

For every nonzero v∈ℤ³,

    ‖v‖ dist(v,ℝθ) ≥ κ_D = 1/(√3 D).

Orient v towards θ, negating it if necessary, and represent v by a minimal two-term presilting differential U. The projective terms have disjoint labels, so H⁰U and H⁻¹νU each have length at most D‖v‖₁. The strict inequalities of the Asai interval neighborhood of U test the nonzero quotients of the former and submodules of the latter. At v every signed test is a positive integer. The open ball of radius 1/(D‖v‖₁) about v therefore lies in this neighborhood. The proper Jasso reduction is brick-finite by the [rank-two theorem](2026-11-10-232840-demonet-rank-two-by-bisection-of-generic-extensions.md) and inheritance of integral coverage. Its interval neighborhood lies in the fan by [the interval-neighborhood coverage theorem, Proposition 2](2026-11-11-101620-two-simple-torsion-finiteness-and-closed-interval-coverage.md). Since the positive ray through θ misses the fan, the asserted distance bound follows. In the case v is perpendicular to θ the nearest point is the origin and the estimate also holds. The use of the *whole* fan and all signed tests, independently of the face containing v, is important here.

## One narrow lattice vector, and a complementary vector

Put Λ=a⊥∩ℤ³, a Euclidean plane lattice of covolume A₀=‖a‖ between Q/√3 and Q. Let η be the normalized orthogonal projection of θ to this plane. Since θ(p)=0, ‖θ−η‖≤Cε for ε small, with numerical C, using ‖a/Q‖≥1/√3. Choose a large absolute constant K and then T sufficiently large in terms of K. Write

    w=T√(Qε),             L=KQ/w.

Then L‖θ−η‖≤w. By making c_D small we can require w≤δ_D/Q² for arbitrarily small fixed δ_D. In orthonormal coordinates along η and its perpendicular within Λℝ, scale by 1/L and 1/w. The scaled lattice has covolume b=A₀/(Lw)≤1/K. Its shortest nonzero vector has norm s with s²≤2b/√3. Indeed it is primitive; complete it to a basis by a vector with parallel projection of norm at most s/2 and perpendicular height b/s. This latter vector has length at least s, giving the inequality. Take K≥4, so that the shortest vector unscales to a primitive g∈Λ with longitudinal absolute coordinate ≤L and transverse absolute coordinate ≤w. Orient g toward η; the longitudinal coordinate cannot be zero since w<1. Its distance from ℝθ is at most Cw, so the gap around integral weights gives

    κ_D/(Cw) ≤ ‖g‖ ≤ 2L,      ‖g/‖g‖−θ‖ ≤ C_D w² ≤ C_D Qε.

In particular ‖g‖>Q². Complete g to an integral basis g,h of Λ, choosing the parallel component of h relative to g to have norm at most ‖g‖/2. Then g×h=±a, and h has perpendicular component relative to g of magnitude ‖a‖/‖g‖≤C_D Qw. In particular ‖h‖≤‖g‖ upon taking δ_D small. Its distance from the full line ℝθ is at most C_D Qw. For M≥2, Mg+h points toward θ and dist(Mg+h,ℝ₊θ)≤C_D(M+Q)w.

## Integral rounding and a Bongartz completion

Let H be the normalized instability obtained from the limiting submodule polytope. It satisfies H(v)≥|v·p|, is 3-Lipschitz in Euclidean norm, is homogeneous, vanishes at θ, and is additive on the indecomposable summands of any presilting representative. These facts follow from the Newton-polytope calculation in the rational exclusion theorem linked above. Any integral g-vector v decomposes into the positive integral combination of its independent primitive presilting summand rays u. The summands' projective terms have common signs, so each satisfies ‖u‖≤‖v‖₁. Therefore whenever v∈Λ has small defect, every summand u satisfies

    |u·a|/Q ≤ H(v)+‖v‖₁ε.

Take v=g, or v=Mg+h with M an integer between 2 and 4+2√3 DQ. Its absolute distance to the positive ray through θ is at most C_D Qw and its norm is at most 2(M+1)L. As Lε≤w, the right hand side above is at most C_D Qw, which is <1/Q by the choice of δ_D. Thus every summand belongs to Λ, and neither of these v can lie in the interior of a three-dimensional chamber.

If g has two nonisomorphic summands, their two classes extend to a lattice basis. Their common perpendicular is spanned by the simple brick of the rank-one semistable category at g. This simple has vector a, since both are primitive and nonnegative. If g is a single ray, it has both positive and negative coordinates: a single ray with only one sign is a projective or its shift, whose weight has norm one. Let β₁,β₂ be the two simple vectors in its semistable category. They form a basis of g⊥∩ℤ³ with β₁×β₂=±g. Write a=m₁β₁+m₂β₂. The coefficients cannot both be nonpositive; if they are both positive, then ‖g‖≤‖β₁‖‖β₂‖≤Q², impossible. If one is zero then primitivity gives the other coefficient one, proving the assertion.

It remains to exclude opposite signs. They imply h·β₁,h·β₂ have the same nonzero sign, as h is independent of g and annihilates a. Choose between the two canonical Bongartz completions with dual bases (d,β₁,β₂) and (d′,−β₁,−β₂), so that the last two columns pair positively with h. The first column c has g·c=1 and ‖c‖≤D‖g‖₁ by [the linear Jasso–Bongartz bound, Theorem 2](2026-11-23-092418-primitive-cross-products-linear-jasso-bounds-and-local-cohomological-linearity-in-rank-three.md). Projecting h to ℝg gives a coefficient of absolute value ≤1, with perpendicular component of magnitude ‖a‖/‖g‖. Thus |h·c|≤1+√3DQ. We can take M=⌈2+√3DQ⌉ and Mg+h now pairs positively with every dual column. This puts it in a full chamber, contradicting the rounding step. Consequently there is always a simple B of class a in the exact g-semistable category, hence stable at g.

## Returning to the original finite torsion pair

For every integral vector 0≤d≤a other than 0,a, primitivity of a makes b=a×d nonzero, with ‖b‖≤Q². The first estimate and the vector triple product give

    κ_D/Q² ≤ ‖b×θ‖ ≤ Q(|θ·d|+|θ·a|).

Because |θ·a|≤Qε, this gives |θ·d|≥κ_D/(2Q³) on reducing c_D. The difference between evaluating θ and g/‖g‖ on d has magnitude at most C_D Q²ε, strictly smaller. Thus g-stability gives the strict negative and positive signs at θ on all proper submodules and proper quotients of B, respectively. By [rank-three wall coverage](2026-11-11-180839-cohomological-wall-sublinearity-unconditional-rank-three-wall-coverage-and-generic-brick-instability.md), θ admits no nonzero semistable ordinary module, so θ(a)≠0. For θ(a)>0, every nonzero quotient of B has positive weight, and every proper submodule is torsion-free since each of its nonzero submodules has negative weight. For θ(a)<0 the dual argument applies. The shift by (θ(a)/Q)(1,1,1) makes the total weight zero and changes each proper pairing by at most |θ(a)|, still less than the uniform margin. This proves stability on the stated one-parameter line.

At any fixed D, the conclusion applies to all algebras that satisfy the hypotheses and every missing θ. The result leaves open very good rational approximations carried by actual relative simples of the correct sign. Ordinary simultaneous approximation to a point of a two-dimensional simplex does not force approximations to order Q⁻⁵.


## Restrictions on every point of the segment

For two independent integral vectors u,v the gap applied to b=u×v, together with the vector triple product, gives

    κ_D ≤ ‖u×v‖(‖u‖ |θ·v| + ‖v‖ |θ·u|).                  (1)

In particular, writing δ_u=dist(u/ℓ(u),J) for nonzero nonnegative composition vectors of lengths P,Q, we obtain

    κ_D ≤ ‖u×v‖ P Q (δ_u+δ_v).

At each height cutoff H there is at most one primitive composition vector of length at most H with δ_u<κ_D/(2H⁴). Moreover, for any τ>4, the successive heights P<Q of distinct vectors with δ_u≤P⁻τ, δ_v≤Q⁻τ satisfy Q≥(κ_D/2)¹ᐟ² P^(τ/2−1). Thus successive denominators in this set grow by at least a fixed power greater than one. The set of points of J with infinitely many approximations of exponent >4 has Hausdorff dimension zero: for any fixed exponent τ>4 and all large m, among vectors with 2^{m−1}<ℓ(u)≤2^m there is at most one ball of radius 2^{−(m−1)τ} around u/ℓ(u) meeting J. The sum of the s-th powers of these diameters converges for each s>0; take the countable union over rational τ>4.

The rational rank of θ is the dimension over ℚ of the span of its three coordinates. If this rank is two, take b primitive spanning the integral kernel of θ. For any integral u independent of b, (1) gives |θ·u|≥κ_D/(‖b‖² ‖u‖). It follows that every primitive nonnegative u of length Q has δ_u≥c_{D,b,J}Q⁻². Indeed, only ±b can escape (1), and, if nonnegative, their normalized point is a fixed positive distance from the segment by rational exclusion. This bound holds at every height and simultaneously for all p∈J, independently of the position or signs of b.

If θ has rational rank three, put ρ=(3+√5)/2. There are arbitrarily large positive integers H for which

    |θ·d| ≥ c_D H⁻ρ    for all 0≠d∈ℤ³ with ‖d‖₁≤H.         (2)

In particular for all composition vectors a of length Q≤H simultaneously one has dist(a/Q,J)≥c_D H⁻ρ/Q. Here the constant depends only on D. An elementary proof is included to retain its uniformity. Suppose that at all sufficiently large H the minimum of the nonzero errors |θ·d| were <c_D H⁻ρ. Take successive strict record vectors a_n of heights q_n=‖a_n‖₁, with errors Δ_n. These vectors exist under the supposition; each is primitive and consecutive record vectors are independent. As q_{n+1}−1≥q_{n+1}/2 we have Δ_n≤c′q_{n+1}⁻ρ for c′=2^ρ c_D. Inequality (1) now gives

    q_n ≥ (κ_D/(2c′)) q_{n+1}^(ρ−2).

Infinitely many consecutive triples of record vectors are independent. Otherwise the consecutive pairs eventually span the same rational plane with primitive integral normal b. Since θ has rational rank three, b×θ≠0. The cross product of a consecutive pair is a nonzero integral multiple of b, and its cross product with θ has norm at most 2q_{n+1}Δ_n, tending to zero. This is impossible. At each independent triple, expand the integral determinant of a_{n−1},a_n,a_{n+1} in an orthonormal basis with last axis θ. Its absolute value is at least 1 and at most 3q_n q_{n+1}Δ_{n−1}, whence

    q_{n+1} ≥ (3c′)⁻¹ q_n^(ρ−1).

As (ρ−1)(ρ−2)=1, the inequalities are incompatible if (κ_D/(2c′))(3c′)^−(ρ−2)>1. This proves (2) with an explicit choice of c_D. It bounds uniform dual approximation to the missing line even when isolated individual approximations are much better.
