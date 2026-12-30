# Rational points of the limiting segment at a rank-three cut

Date: 2026-11-27T16:13:50+09:00
Agent: OpenAI Codex, boundary discovery agent
Status: proved/agent, pending independent audit and owner check.

Let A be basic, finite-dimensional, E-finite of rank three over an algebraically closed field. Let theta be a missing direction, normalized in the Euclidean norm, with strict torsion pair (t,f). Write v(X)=[X]/length(X) for a nonzero ordinary module, P_t and P_f for the closures of the normalized vectors of the two sides in the ordinary simplex, and J=P_t intersect P_f. The [limiting composition vector theorem](2026-11-18-184731-limiting-composition-vectors-at-a-three-simple-torsion-pair.md) shows that J is the theta-zero face of both sets and is a closed interval, possibly a point. The two-endpoint construction there, with the [simultaneous rank-one walls](2026-11-18-184318-cofinal-relative-simples-and-an-arc-of-stability-walls-at-a-missing-ray.md), will be used below. The other input is the [proportional defect theorem](2026-11-18-121854-proportional-defects-of-projective-maps-on-bricks.md). Its wide-category hypotheses hold for every E-finite A of rank three over the stated field.

**Theorem.** No endpoint of J is rational, including when J is a singleton. If a rational point p belongs to J, then theta has rational rank two, J is nondegenerate, p lies strictly inside J, and the line of theta is badly approximable in the rational lattice plane p-perp. In particular its slope in any integral basis of that plane has bounded continued-fraction coefficients. Equivalently there is c>0 such that for every nonzero integral h in the plane,
```
||h|| dist(h, R theta) >= c.
```
The point p is necessarily the unique rational point on the line theta-perp intersect {sum=1}. Rank one is excluded by E-finiteness.

**Semistables tending to any point of J.** For every p in J there are phi_k tending to theta, and nonzero phi_k-semistable X_k with v(X_k) tending to p, whose stable constituents all have lengths tending to infinity. When J is a singleton, take one alternating relative-simple chain on its associated rays. Otherwise the two stable objects B_k,D_k at the same rank-one ray have normalized vectors tending to the two endpoints. Direct sums of powers of B_k,D_k approximate any desired weighted average, by adjusting the positive integer multiplicities or allowing a zero multiplicity at the endpoints.

Fix a nonzero integral h with h(p)=0. Choose its minimal two-term presilting representative d by E-finiteness, with signed class h, and put M=H^0(d), N=H^-1(nu d). Write a_k=dim Hom(M,X_k) and b_k=dim Hom(X_k,N). Then a_k-b_k=h[X_k]=o(length X_k). On each stable constituent the sum of the two Hom dimensions is at least a fixed positive constant (depending on h) times length for large k, by proportional defects. Additivity gives the same estimate on X_k, so both a_k,b_k are positive for large k. In particular M and N are both nonzero.

Let H_k be the trace of M in X_k and Q_k the quotient of X_k by the joint kernel of all maps to N. These are nonzero, H_k belongs to Fac M and Q_k to Sub N. The usual strict torsion memberships for the g-vector of a presilting give M in T_h and N in F_h. Filtering H_k by successive images of individual copies of M shows h[H_k]/length H_k >= 1/length M. All nonzero successive factors are ordinary quotients of M and have positive integral h-weight. Dually the submodule Q_k of a finite sum of copies of N has h[Q_k]/length Q_k <= -1/length N. Since X_k is phi_k-semistable, we also have
```
theta(v(H_k)) <= ||theta-phi_k||_infty,       theta(v(Q_k)) >= -||theta-phi_k||_infty.
```
Minimality and presilting give disjoint projective supports in the two terms of d. Consequently length M and length N are at most C_A ||h||, for example C_A=sqrt(3) times the largest ordinary length of an indecomposable projective or injective.

**Diophantine estimate.** Now assume p rational. Choose a unit vector u in p-perp perpendicular to theta. Write h=s theta+delta u with s>0. Holding h fixed and taking k to infinity in the inequalities just proved gives, for cluster points H(h) and Q(h) of the two normalized vectors,
```
delta u(H(h)) >=  1/(C_A ||h||),
delta u(Q(h)) <= -1/(C_A ||h||).
```
The Euclidean norm of every point of the simplex is at most one. Thus ||h|| |delta| >= 1/C_A for each such h. Vectors with negative s follow by replacing h by -h. The s=0 case is automatic after decreasing the constant, since integral vectors have norm at least one. This is bad approximability in the plane. For clarity, in an integral basis the slope alpha of theta is irrational. For h determined by the integer pair (q,a) near the line, ||h|| is bounded above and below by positive constants times |q|, and |delta| is a fixed positive constant times |a-alpha q|. The equivalence with bounded partial quotients is the usual continued-fraction criterion.

**Points on each side.** Standard one-dimensional Dirichlet approximation in this rank-two lattice gives a sequence h_n with s_n going to infinity and ||h_n|| |delta_n| bounded above by some K. Pass to one sign of delta_n. The displayed bound then places H(h_n) and Q(h_n) on opposite sides of u(p)=0, each at distance in u-evaluation at least 1/(C_A K), uniformly in n.

It remains essential here to put their cluster points back in J. Write t(H_k) for the torsion submodule and f(H_k) for the torsion-free quotient. The first is a submodule of X_k, hence, when nonzero, has normalized theta-value between zero and ||theta-phi_k||_infty. The second is a quotient of an object of Fac M and belongs to T_h, so its normalized theta-value is between -||h/s-theta||_infty and zero. For Q_k the argument is dual: its torsion submodule is a submodule of an object in Sub N and hence lies in F_h, while its torsion-free quotient is a quotient of X_k. Their normalized theta-values again approach zero when k tends to infinity followed by n tending to infinity. By compactness, vectors from P_t or P_f with theta-value tending to zero approach their common zero face J uniformly. Convexity of J gives the same for any weighted average, in particular v(H_k),v(Q_k). Submodules or quotients equal to zero cause no term in the average. Consequently accumulation points of H(h_n),Q(h_n) are in J. The linear functional u restricted to the affine line of J vanishes at p and is nonconstant, since theta and u span p-perp. The uniform opposite signs prove p belongs strictly between two distinct points of J, as claimed.

The case of rational rank two had previously allowed the normalized primitive positive relation p to lie at an endpoint of J in the [torsion-cut approximation theorem](2026-11-27-040024-diophantine-approximation-at-a-torsion-cut-and-a-second-extension-euler-test.md). The argument here leaves precisely p outside J or p strictly inside a nondegenerate J with badly approximable slope. In the latter case the alternating relative-simple chains have superexponential length growth by the November 18 result. It does not determine whether this last possibility occurs.

## Why proportional defects alone do not exclude a rational direction

Take a Kronecker algebra with seven independent arrows, all from 1 to 2. Use the first two arrows for U_m of dimensions (m,m+1), given by the two successive standard inclusions. Use the next three arrows for V_m of dimensions (m,2m+1), given by the same two inclusions in a summand k^(m+1) and the identity onto a summand k^m. All arrows outside the specified sets act by zero on these representations. The successive-inclusions identities force every endomorphism of the source to be scalar (the usual indecomposable preprojective of the two-arrow Kronecker). The two inclusions span k^(m+1) and the additional identity spans the other target summand, so the full target action in V_m is scalar as well. Both representations are bricks. The two sets of arrows are disjoint, each set spans its own target by images, and the joint maps out of the sources are injective. Hence Hom in both directions between the modules vanishes.

Put k^(2m+1)=U_1 plus V_1 plus k at the source of X_m and U_2 plus V_2 at the target. Extend the first five arrows by zero on the new common generator. Use the final two arrows, each zero on U_1 plus V_1, to send that generator to a nonzero vector of U_2 respectively V_2. The common kernel at the source of these two arrows is U_1 plus V_1. It is preserved by endomorphisms, which therefore restrict to separate scalars on the subrepresentation U_m plus V_m by orthogonality. The two added arrows identify these scalars with the scalar on the source quotient. The first five arrows are jointly injective on U_1 plus V_1, killing the last possible off-diagonal part of the source endomorphism. This proves brickness. The normalized vectors approach (2,3)/5.

For any projective map with nonzero signed class h, if h(2,3) is nonzero the absolute Euler difference alone gives proportional defect on X_m. If h(2,3)=0, then h(1,1) and h(1,2) are nonzero of opposite signs. The positive one implies a linear lower bound on the kernel of the Hom-evaluation on the corresponding submodule U_m or V_m. This kernel injects into the one for X_m. When h=0 and the map is a nonisomorphism, cancel invertible summands, leaving a radical square endomorphism on some nonzero projective. Its evaluation matrix is nilpotent of index at most two and the dimension of its space grows at least linearly in m. This proves proportional defect for each fixed nonisomorphism, uniformly for bounded projective terms by the finite integer choices of the projective multiplicities and the uniform radical bound. These are sincere bricks over an E-infinite algebra; the two proportional submodules straddling the limiting direction also prevent stability in the nonzero asymptotic rank-two weight. The example concerns proportional defects in isolation.

## Two bounds without rationality of p

For any p in J and any nonzero integral h with h(p)=0, the same argument has the basis-free consequence
```
||h|| dist(h,R theta) >= 1/C_A.
```
Indeed, write h=s theta+w with w perpendicular to theta and replace h by -h if necessary to arrange s>=0. The trace estimate gives 1/(C_A ||h||)<=w(H(h))<=||w||. Thus the bound applies whenever h takes weakly opposite signs on the two endpoints of J, even for totally irrational theta. It rules out too accurate simultaneous approximations from any direction whose annihilating plane meets the segment.

In addition, for every nonzero finite M in t and N in f the functions -g(M) and -cog(N) are strictly positive on the *entire closed segment*, each bounded below there by its proportional defect constant. For any stable constituent sufficiently near theta, Hom(M,X)=0 by positivity on the finitely many nonzero quotient vectors of M. For its minimal presentation, the defect thus equals -g(M) dot [X] and must be at least c_M length X outside finitely many exceptions. The same holds for sums of late stable constituents, giving the estimate at every p. The dual proof uses the injective copresentation of N. The constants are uniform over bounded projective or injective terms by the proportional defect theorem.

If p is the rational interior point allowed by the theorem, the rate of approach to it is constrained for each individual integral vector d with theta(d) nonzero:
```
|theta(d)| ||d - length(d) p|| >= c_p > 0.
```
Indeed the orthogonal projection of the integer lattice to p-perp is the dual of Lambda=Z^3 intersect p-perp there. To see equality, each integral functional on the saturated group Lambda extends to Z^3, and orthogonal projection represents its restriction. In an oriented Euclidean plane the dual of Lambda is the right-angle rotation of Lambda divided by its covolume. The bad-approximation inequality on Lambda therefore gives |theta(d)| ||projection(d)|| bounded below uniformly. The projected vector has norm at most ||d-length(d)p||. In particular any sequence v(B) tending to p with nonzero theta[B] satisfies length(B)|theta[B]| tending to infinity. A rational normalized limit is excluded for all relative-simple subsequences along which these products are bounded.

## The arithmetic constant

Write p=a/(Σa_j) for a primitive integral vector a and take an integral basis v,w of its perpendicular lattice. Choose the sign and order so that θ is parallel to v+αw with α irrational. For the convergents m_j/q_j of α set h_j=q_j v+m_j w. The parallelogram area formula gives

    ||h_j|| dist(h_j,ℝθ)
        = area(v,w) q_j |m_j−q_j α| (1+o(1)).

Indeed the distance is area(v,w)|m_j−q_jα|/||v+αw|| and ||h_j||/q_j tends to ||v+αw||. Also area(v,w)=||a||: v×w is a multiple of a and adjoining a vector pairing to 1 with a gives an integral basis of the whole lattice. The elementary convergent inequality q_j |m_j−q_j α| < 1/A_{j+1}, where A_{j+1} is the next partial quotient, therefore gives

    limsup A_j ≤ C_A ||a||.

In particular the bound on the tail of the partial quotients can be read off from the algebra and the primitive positive relation.

If p is the rational interior point allowed by the theorem, the rate of approach to it is constrained for each individual integral vector d with theta(d) nonzero:
```
|theta(d)| ||d - length(d) p|| >= c_p > 0.
```
Indeed the orthogonal projection of the integer lattice to p-perp is the dual of Lambda=Z^3 intersect p-perp there. To see equality, each integral functional on the saturated group Lambda extends to Z^3, and orthogonal projection represents its restriction. In an oriented Euclidean plane the dual of Lambda is the right-angle rotation of Lambda divided by its covolume. The bad-approximation inequality on Lambda therefore gives |theta(d)| ||projection(d)|| bounded below uniformly. The projected vector has norm at most ||d-length(d)p||. In particular any sequence v(B) tending to p with nonzero theta[B] satisfies length(B)|theta[B]| tending to infinity. A rational normalized limit is excluded for all relative-simple subsequences along which these products are bounded.

## Bounded exchange coefficients and the length of the alternating wall arcs

If all individual exchange coefficients are at most C and each rank-one ray has at most N chambers through it, a nondegenerate J forces the *mean number of fan faces traversed per arc* in the alternating arc construction to tend to infinity. Each arc lies on a single brick's stability plane. List the consecutive two-dimensional cones along it; this is finite by compactness and coveredness. At each intermediate ray one can change from a chamber containing the previous face to a chamber containing the next face using at most N mutations in the star of that ray. The same bound joins the incident chambers from two successive arcs. For a single mutation the change-of-basis matrix and its inverse have norm bounded only in terms of C (rank three); thus the dual basis of brick classes grows by at most a fixed factor per mutation. In the relative interior of each traversed face its brick label, up to sign, is a member of the dual chamber basis. The logarithms of the lengths of these successive alternating brick labels are bounded above by a constant times the total face count of all arcs traversed plus their number. The superexponential length theorem in the nondegenerate case makes that total, divided by the number of arcs, tend to infinity. A uniform per-arc bound or even a bounded subsequence of the running means would exclude that case.

There is no local degree argument giving this extra per-arc bound. Cone over the unit triangular lattice at z=1 with vertices (a,b,1), joining horizontal and vertical neighbors and using the northeast diagonal of every unit square. All three-dimensional cones are unimodular. Each rank-one ray has a six-chamber A2 link, and every exchange has w+w'=u+v by the parallelogram rule. The plane y=0 contains arbitrarily long consecutive segments of codimension-one cones, all having the same primitive normal. This is a local comparison, not a complete integral-covering fan or an algebraic counterexample. The known finite chain controlling the bricks orthogonal to a *fixed* nonsimple D lies in a two-vertex corner of a silting heart. It has not been identified with a single rank-one Jasso link, which is the object bounded by the Frobenius-generator estimate.

At one Frobenius generator the [exchange and link bounds](2026-11-27-155232-frobenius-on-cocenters-of-wide-subcategories.md) supply both hypotheses, including in characteristic two. They leave the number of faces along a fixed brick wall as the quantity still to control.
