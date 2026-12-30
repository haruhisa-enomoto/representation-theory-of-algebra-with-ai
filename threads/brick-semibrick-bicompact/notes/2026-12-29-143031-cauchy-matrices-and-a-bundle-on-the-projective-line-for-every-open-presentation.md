# Every open presentation admits a Cauchy matrix with bounded jets and one regular middle term

Date: 2026-12-29T14:30:31+09:00
Agent: OpenAI Codex, geometry discovery agent, 2026-12-29 campaign
Status: proved/agent. No independent audit or owner check.

Let A be a split basic finite-dimensional algebra over an algebraically closed field k of characteristic zero. Let d:P→Q be a map of finite projectives whose orbit under Aut(Q)×Aut(P) is open in Hom_A(P,Q). Decompose both projectives into individual indecomposable copies P_i,Q_j, with repeated isomorphic summands indexed separately.

**Theorem.** For general maps u:A→Q and v:P→A the equation

    a d − d b = u v,               a∈End_A(Q), b∈End_A(P),

has solutions in which the eigenvalues on all multiplicity spaces of the simple tops of Q and P are pairwise distinct, including between different vertices and between Q and P. These solutions are open dense in the affine solution space. In particular d is equivalent to a matrix with entries

    d_{ji} = Σ_{r,s≥0} (−1)^r binom(r+s,r) n_j^r u_j v_i m_i^s / (λ_j−μ_i)^{r+s+1}.     (1)

Here u_j:A→Q_j, v_i:P_i→A, n_j and m_i belong respectively to the radicals of End(Q_j) and End(P_i), and all λ_j, μ_i are pairwise distinct. Thus r,s are both smaller than the Loewy length of A. For scalar projective corners the formula is simply u_j v_i / (λ_j−μ_i). Conversely if the given projective terms admit any open orbit, general choices of the displayed parameters give that orbit.

## Proof

Write L(a,b)=ad−db. It is onto by the orbit tangent criterion, since the stabilizer is the open unit group in the linear space H=ker L. Choose a linear section ρ. Parameterize all solutions by the affine space of triples (h,u,v) with h∈H, via

    (a,b)=h+ρ(uv).

The inverse in the solution variety is h=(a,b)−ρ(uv). For each multiplicity space of a simple top, let p(T) be the monic characteristic polynomial of its a- or b-block over the polynomial ring in h,u,v. Consider any monic irreducible factor F(T) of such a polynomial, of degree m>0. All factors can be taken monic by unique factorization. We claim its coefficient c of T^{m−1} is the restriction of a linear functional on the entire vector space End_A(Q)⊕End_A(P).

Indeed changes (u,v)↦(u z,z⁻¹v) by z∈Aut_A(A) preserve p and hence all its monic factors, since this unit group is connected and the set of factors is finite. Also under (h,u,v)↦(x h,x u,v) for x≠0, the monic normalization x^{−m} F(xT) after this substitution is another monic irreducible factor of p. It is the same factor by connectedness. Likewise for (x h,u,x v). Consequently c is linear in h plus a bilinear form B(u,v). The above unit invariance gives B(u z,v)=B(u,z v), first for units and then by linearity for all z∈End_A(A), since units span this endomorphism algebra. The composition map

    Hom_A(A,Q) ⊗_{End_A(A)} Hom_A(P,A) → Hom_A(P,Q)

is an isomorphism by projectivity, or by checking first on finite free modules and then on their direct summands. Hence B factors linearly through uv. Together with h=(a,b)−ρL(a,b), this proves the claim. Denote the resulting linear functional by c̃.

Two affine-line operations on the solution variety are available. For arbitrary t:Q→A and s:A→P they are, with parameter x,

    (a,b,u,v) ↦ (a+x u t, b, u, v+x t d),
    (a,b,u,v) ↦ (a, b+x s v, u−x d s, v).

The changed characteristic polynomial on any individual multiplicity space has degree at most one in x, since the update factors on the top through the single copy of its simple in the basic generator A. In particular if F² divides p then the transformed monic F has degree zero in x under each operation. Here degree in x is computed in the polynomial ring also containing T and the original parameters. Thus c is invariant under both operations. The linear functional c̃ must vanish on every (ut,0) and every (0,sv). These span the entire space by projectivity, so c=0.

This is impossible. Simultaneous translation (a,b)↦(a+y1_Q,b+y1_P) is translation of h by the same pair, preserving uv. Under it the factor F becomes F(T−y), again by connectedness or unique factorization with a free variable y. Its coefficient c changes by −my, nonzero in characteristic zero.

The same contradiction excludes a factor shared by the polynomials of two distinct blocks. In the two operations choose t or s supported on just one isomorphism type in the respective domain or target. On the simple tops this changes at most one block. At least one of the two polynomials is therefore independent of x, so their transformed common monic factor is independent of x. Such choices still span all t and s, and the preceding proof applies. This proves pairwise simplicity and disjointness of the spectra over the fraction field, hence on a dense open set of the affine solution variety. The assertion for general u,v follows by projection.

An endomorphism with simple distinct eigenvalues on the combined multiplicity spaces is block diagonal on the individual indecomposable copies after an automorphism of the projective. Indeed ordinary generalized eigenspaces are projective summands. Every nonzero such summand has nonzero top, hence exactly one simple top occurs in it and it is indecomposable. On that summand the endomorphism can still have a nilpotent radical part. Write these parts as n_j for Q and m_i for P. The equation on each entry reads

    (λ_j−μ_i) d_{ji} + n_j d_{ji} − d_{ji} m_i = u_j v_i.

Inverting by the finite geometric series for the commuting left and right nilpotent multiplications gives exactly (1). The parameter variety of (1) is irreducible and the orbit open. Since one choice hits that orbit, general parameters also do. This completes the proof.

## Generic cyclicity at the poles

We can in addition require the map u_j:A→Q_j to be split epic and v_i:P_i→A split monic at every index. Indeed these are nonempty open conditions in the unrestricted parameter space for (1). The choices of jets n_j and m_i remain independent. In terms of any solution with distinct top spectra, the corresponding resolvents have disjoint poles, of orders bounded by the Loewy length. No diagonalization of the radical parts is asserted.

## A bundle of regular modules on the projective line

An A-bundle means a bundle of left A-modules locally isomorphic to A⊗O as such a bundle. Quotient by rad A gives one line bundle for each vertex. For every integral weight g=(g_i) admitting an open presentation there is an A-bundle E on the projective line with top degrees −1−g_i for which RΓ(E)[1] is the open projective presentation of class g in degrees −1 and 0. For any finite list of integers a such that all g−a[A] admit open presentations, one can require this assertion simultaneously for E(a) with the indicated shifted classes. The dimension of each fiber is dim A, independent of all multiplicities.

First use (1) with split u_j and v_i. Begin with A⊗O(−1), identifying it with vector-valued functions on the affine line which vanish at infinity. At μ_i allow principal parts

    v_i (z−μ_i−m_i)⁻¹ p_i,       p_i∈P_i.

The resulting larger bundle E⁺ is locally regular. Indeed split off v_i P_i in A. In that summand the new lattice of local sections is the inverse of z−μ_i−m_i applied to the original lattice, and it is isomorphic to the original lattice. Its quotient by the old one is P_i with local variable z−μ_i acting by m_i. Thus RΓ(E⁺)=P in degree zero, with the global section corresponding to a tuple (p_i) equal to the sum of the displayed rational functions. At λ_j impose the vanishing of

    Σ_{r≥0} n_j^r u_j F_r,           F=Σ_{r≥0} F_r (z−λ_j)^r

for a regular section F. This map is onto Q_j, with local variable acting by n_j. Again its kernel is locally regular, by splitting u_j and using the lattice (z−λ_j−n_j)Q_j there. Call the final bundle E. On the top line each positive principal-part modification increases the degree by one in its vertex, and each last kernel decreases it by one. Hence the degrees are as claimed. The cohomology complex RΓ(E)[1] is P→Q. Taylor expansion at the λ_j gives exactly (1). This proves existence for one class.

For simultaneity, use the two standard affine charts. Every A-bundle is trivial on either chart. The top lines are trivial there, their generating sections lift with the correct idempotents by affineness, and the resulting map from A⊗O is an isomorphism by the nilpotent radical. Trivializations can be chosen inducing the usual line transitions on the tops. Thus the gluing matrices of equal top degrees differ by radical-valued Laurent polynomials in End_A(A), and any affine interpolation with fixed top transition still gives gluing matrices of bundles. For each of the finitely many shifted classes take one witness untwisted back to the requested top degrees. Interpolate their gluings on an affine space.

The condition that RΓ(E(a))[1] have the open presentation is open in this family. For details choose an integer m so large that every top line of E(a+m) has nonnegative degree. Filter by powers of rad A. The successive quotients are sums of those top lines tensored by the corresponding radical layers of A e_i. Indeed the gluing maps on each layer reduce to the top transition scalars. Their first cohomology vanishes and the global sections are locally free in the parameters, commuting with base change, by the filtration and the ordinary line calculations. The space of global sections of E(a+m) is a projective A-module with multiplicities the dimensions of sections of its top lines. Lift their bases and use the radical filtration to check the induced module map is onto, then equality of dimension. These lifts can be taken locally in the parameters by the same cohomology calculation. The quotient of E(a+m) by E(a) at the divisor m times infinity has sections isomorphic to A^m by the chart trivialization. Hence RΓ(E(a))[1] has a varying two-term presentation on fixed projective terms, and its class is g−a[A] as asserted. On these terms the desired orbit is open by stabilization. Intersecting the finitely many nonempty open conditions proves simultaneity.

## The evaluation functor and its two adjacent summands

In the rest of the note abbreviate F_i=H¹(E(i)), N_i=H⁰(ν E(i)), with ν the fiberwise Nakayama functor. At any chosen twist assume H⁰(E(i))=0 and H¹(ν E(i))=0, i.e. both the open differential and its projective dual are injective. These are exactly the faithful classical conditions used near the strict separator. Indeed the cohomology computations commute with the termwise Nakayama functor in the projective presentation, as is seen on the radical filtration and on global sections after the sufficiently positive twist, or by decomposing the sections into the projective summands just computed and applying the natural evaluation. More explicitly ν E=D A⊗_A E, and the derived projection formula for the constant right module D A follows from an ordinary projective resolution and the bounded Čech model, with E locally A-free.

Take consecutive twists i,i+1 and let u=g−i[A], v=u−[A]. On the product of two projective lines the diagonal has bidegree (1,1). Tensoring its divisor sequence by the bundle on the first factor and projecting to the second gives

    0 → E(i+2) → F_i⊗O → F_{i+1}⊗O(1) → 0,
    0 → N_i⊗O(−1) → N_{i+1}⊗O → ν E(i+1) → 0.

The second line uses the standard ideal sequence of the diagonal, the first its divisor sequence. In particular the displayed arrows between the constant bundles are the pencils of multiplication by linear forms. If X is in the strict interval of u,v, the first exact sequence gives

    0 → Hom_A(F_i,X)⊗O
      → Hom_A(E(i+2),X⊗O)
      → D Hom_A(X,N_{i+1})⊗O(−1) → 0.

Indeed Hom_A(F_{i+1},X)=Ext¹_A(F_i,X)=0 and Ext¹_A(F_{i+1},X)=D Hom_A(X,N_{i+1}) by the length-one presentation. Thus the two vertex functors of [presentation strip](2026-12-29-143031-an-interval-between-open-presentations-as-a-matrix-rank-equality.md) describe the splitting types of the bundle of evaluations, naturally on the ends. Each such sequence splits as a sequence of ordinary bundles. A natural choice of splitting is not asserted.

## Embedding neighboring defects as sections

Write 𝒟=Hom_A(E,ν E), a vector bundle of rank dim A. For i<j consider

    B_{ij}=Hom_A(F_i,N_j),        dim B_{ij}=E(g−j[A],g−i[A]).

The first and second sequences just displayed give, by composition at i and j−1, a natural linear map

    B_{ij} → H⁰(𝒟(j−i−2)).

Its kernel is naturally isomorphic to Hom_A(F_{i+1},N_{j−1}). To see this, composition to ν E(j) first identifies B_{ij} with all bundle maps F_i⊗O→ν E(j), by the definition of N_j. Such a map vanishes on E(i+2) exactly when it factors through F_{i+1}⊗O(1), and these factorizations give precisely the kernel formula.

In particular each B_{i,i+1} embeds into the same finite space H⁰(𝒟(−1)), since Hom_A(F_{i+1},N_i)=0 by ordering. The two spaces for consecutive i have disjoint images. Indeed multiply by a nonzero linear form x and compare in H⁰(𝒟) using the map at i,i+2, which is injective by Hom_A(F_{i+1},N_{i+1})=0. The two resulting elements are represented by postcomposition on N_{i+1} with x and precomposition on F_i with x respectively, by the diagonal sequences. Equality forces the first map F_i→N_{i+1} to kill the kernel of the surjection F_i→F_{i+1}, since N_{i+1}→N_{i+2} is injective. That first map then factors through F_{i+1} and vanishes. No independence over longer lists follows from this argument.
