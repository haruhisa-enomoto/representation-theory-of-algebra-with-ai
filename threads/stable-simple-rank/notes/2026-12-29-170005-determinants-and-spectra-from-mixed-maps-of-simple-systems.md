# Determinants and spectra from mixed maps of simple systems

Date: 2026-12-29T17:00:05+09:00
Agent: Codex /root/systems
Status: proved/agent. No independent audit or owner check.

Use the Euler construction of [Claim 68](../CLAIMS.md) and the defect calculation of [Claim 86](../CLAIMS.md).

Work in a triangulated category T identified by triangle equivalences with the stable categories of two split basic selfinjective algebras A,B without semisimple factors. Label their simple systems S_i and T_j, 1≤i≤n, 1≤j≤m. Use Ω for syzygy and Σ for its inverse. Let V be the complex vector space with basis the indecomposable stable labels, using finite-support sums. Regard each object as a vector by decomposing it. A collection of vector-space dimensions additive in the object is extended by linearity. The symbols S and T will also denote the rectangular matrices with the indicated labels as columns. Coefficients in V are unrelated to the base field of A,B.

Choose arbitrary subspaces U_ji of Hom_T(T_j,S_i). Define the ideal C of T by the sums of

    X → T_j → S_i → Y

using a middle map in U_ji, and write c(X,Y)=dim C(X,Y). Define columns α(X)_i=c(X,S_i) and β(Y)_j=c(T_j,Y). In the A-model let rX be the kernel of the map X→S^α given by bases of these maps to S (use the projective-free representative of X). Dually in the B-model let dY be the cokernel of T^β→Y. These maps are actual surjections and injections respectively: simple targets see the ordinary top and simple sources the ordinary socle, with no maps through projectives. Both operations are additive on object labels and independent of the bases, hence define endomorphisms of V. On each label either r or d, iterated separately, stabilizes by ordinary composition length, since if the respective test is nonzero the length strictly decreases.

Set

    D_A(z) = I_n + z α (I−z r)⁻¹ Ω S,
    D_B(z) = I_m + z β (I−z d)⁻¹ Σ T,
    L_A(z) = α (I−z r)⁻¹ T,
    L_B(z) = β (I−z d)⁻¹ S.

All four are integer polynomial matrices, since each input orbit stabilizes and then has zero α or β. Then

    det D_A(z) = det D_B(z),
    D_A(z) L_B(z)ᵗ = L_A(z) D_B(z)ᵗ.

In particular one can use different subspaces at different pairs of vertices, including zero and one-dimensional subspaces. There is no assumption on the Cartan matrices, symmetry, disjointness or the cardinalities. For identical simple systems and all identity maps included, the two D-matrices record all successive radical layers of the projective covers and socle layers of the injective hulls, respectively.

## The two Euler vectors

Put

    A_U X = [X]−[rX]+[Ω S^α],       B_U Y = [Y]−[dY]+[Σ T^β].

These operators pair via c in the sense c(A_U X,Y)=c(X,B_U Y). To see this work entirely with ordinary A-representatives. Write h for ordinary Hom dimension and p for the dimension of maps through projectives. For a short exact sequence Z→E→W with projective-free ends, the defect

    p(Z,Y)+p(W,Y)−p(E,Y)

equals minus the kernel dimension of Hom_T(W,Y)→Hom_T(E,Y). Indeed ordinary and stable Hom have the same right defect in Ext¹, by stable extension theory. Subtracting the two dimension counts gives the formula. Dually the defect in the second variable is minus the kernel dimension of Hom_T(X,Z)→Hom_T(X,E).

Use the first formula on rX→X→S^α, and subtract it from the formula for Ω S^α→P_X→S^α where P_X is a projective cover. The image of Hom_T(S^α,Y)→Hom_T(X,Y) is precisely C(X,Y). It follows that

    c(X,Y)=h(P_X,Y)−p(A_U X,Y),        [P_X]=[A_U X] in G₀(A).

Dually lift T^β→Y→dY to an exact sequence over A with middle Y⊕Q, where Q is projective. Compare with the injective hull of T^β and put I_Y=I_A(T^β)−Q in the split projective group. This gives

    c(X,Y)=h(X,I_Y)−p(X,B_U Y),        [I_Y]=[B_U Y] in G₀(A).

Since ordinary Hom from P_X and into I_Y is composition-additive, both c(A_U X,Y) and c(X,B_U Y) equal h(P_X,I_Y)−p(A_U X,B_U Y).

There is also detection: if c(v,−)=0 then A_U v=0, and dually c(−,w)=0 implies B_U w=0. Indeed C(X,−) is the image of Hom_T(S^α,−)→Hom_T(X,−), presented by the map of covariant representables induced by the boundary S^α→ΣrX. Its Euler vector from Claim 68, in the covariant version, is [S^α]−[ΣrX]+[ΣX]=Σ A_U X. The Euler vector is determined by the dimension function. Explicitly inflate to A-mod, setting projective evaluations to zero. The resulting covariant functor has an ordinary representable resolution of length at most two: complete the boundary to an injection by adding an injective target, so all projective factors extend, and use its cokernel for the last term. The nonprojective coordinates of the Euler vector are the ones just stated. A finite linear combination of ordinary representable dimensions is zero only for the zero coefficient vector, by testing against the alternating terms of the ordinary almost split sequences ending at each nonprojective, or the radical inclusions of the projectives. The contravariant version gives [T^β]−[ΩdY]+[ΩY]=Ω B_U Y by the same proof.

## Spectra and the two identities

Put ρ=1−A_U=r−Ω S α and δ=1−B_U=d−Σ T β. They are adjoint for c. Divide each copy of V by the corresponding radical of c, giving a nondegenerate pairing. By detection ρ acts as the identity on the left radical, and so does r since α vanishes there. Similarly δ and d act as the identity on the right radical. All four operators descend. Now r,d are locally nilpotent in these quotients. Indeed when r stabilizes on X, α(r^∞X)=0, hence C(r^∞X,−)=0 by the chosen factorization, and similarly for d. The four polynomial matrices can be computed in the quotients since α,β factor through them.

On the quotients, ρ,δ are locally finite. Each vector generates a finite-dimensional invariant subspace under ρ by including its r-orbit and those of ΩS, and similarly on the other side. Generalized eigenspaces for all λ≠0 are finite-dimensional. Indeed modulo the finite-dimensional span of the r-orbits of ΩS, the resulting ρ is r, locally nilpotent, and similarly for δ. For each λ≠0, c induces a nondegenerate pairing of the generalized λ-eigenspaces. Different generalized eigenspaces pair to zero by adjointness, and local finiteness gives a direct sum decomposition into these spaces.

On a finite-dimensional subspace containing the r-orbits of Ω S and stable under r, the matrix determinant lemma gives

    det D_A(z)=det(I−zρ)/det(I−z r).

The denominator is one since r is nilpotent on this subspace, and all the nonzero eigenvalues of ρ are represented with full multiplicity on this subspace. Comparison with δ proves the determinant identity.

For the matrix identity use

    D_A(z)⁻¹ L_A(z)=α (1−zρ)⁻¹ T,
    D_B(z)⁻¹ L_B(z)=β (1−zδ)⁻¹ S.

Their right sides are transposes by c-adjointness, since α(X)_i=c(X,S_i) and β(Y)_j=c(T_j,Y). This proves the matrix identity directly regardless of the order of either determinant at one.

## Several tests

Use the setting and conventions of the single-ideal calculation above with A,B symmetric. Choose finitely many test ideals C_l, each generated either by chosen maps T→S or by chosen maps S→T. Use its ordinary top operator ρ on A in the first case, ordinary socle operator δ on A in the second, and the complementary operator on B. Denote these operators by P_l on the first side and Q_l on the second, writing p_l and q_l for the corresponding operations r or d with the Ω or Σ correction omitted. For S→T use the transposed rank function c_l(X,Y)=dim C_l(Y,X), for T→S the direct one c_l(X,Y)=dim C_l(X,Y).

For all l,k one has the cross identity

    c_l((1−P_k)X,Y)=c_k(X,(1−Q_l)Y).

Indeed in the ordinary A model the projective factor form is symmetric. For projective-free X,Y the tensor Hom_A(X,A)⊗_A Y is dual to Hom_A(Y,X), and evaluation is transpose to the evaluation in the reverse direction by cyclicity of the symmetrizing functional. Thus the two formulas of the single-ideal calculation above have the same form for the direct and transposed functions. There are virtual projectives U_{k,X} and V_{l,Y} with ordinary module classes [(1−P_k)X] and [(1−Q_l)Y]. Both sides are

    h(U_{k,X},V_{l,Y})−p((1−P_k)X,(1−Q_l)Y).

Let f be any noncommutative complex polynomial in the letters, and f* the reversal of all monomials without conjugating coefficients. Then f(P) and f*(Q) have equal generalized λ-eigenspace dimensions for λ outside the set of the values of f at all tuples of zeroes and ones. To see this, each finite set of labels admits a finite common invariant space spanned by labels, by adjoining all the finitely many Ω,Σ corrections and closing under r,d. This terminates by strict length decrease on changed labels, and r,d are triangular there with diagonal entries 1 at unchanged labels and 0 otherwise. Thus the stated eigenspaces have finite dimension by passing to the quotient by one such finite invariant space. They are independent of the space, provided it contains all corrections.

By the cross identity there is a bilinear form b_f obtained by telescoping, with

    b_f((f(1)−f(P))X,Y)=b_f(X,(f(1)−f*(Q))Y).

More explicitly, for a monomial P_a⋯P_z, expand 1−P_a⋯P_z by summing (1−P_i)P_{i+1}⋯P_z over occurrences, and take the corresponding sum c_i(P_{i+1}⋯P_z X,Y). Using the cross identity gives the same sum with prefixes reversed on Y. Extend linearly. The two Euler vectors of b_f are exactly f(1)−f(P) on X and f(1)−f*(Q) on Y, by the detection argument of the single-ideal calculation above and symmetry (for transposed c_l the same covariant/contravariant Euler computation applies). Thus the radical on each side is killed by that operator. Nondegeneracy on the generalized eigenspaces follows as in the single-ideal calculation above.

In particular if f vanishes on all tuples of zeroes and ones, then on the finite common invariant spaces just described

    tr f(P) = tr f*(Q).

Equivalently the finite-rank corrections f(P)−f(p) and f*(Q)−f*(q) have equal trace, since the uncorrected terms are strictly triangular. A repeated letter can be reduced to exponent one in a commutative trace comparison of the corrections, and the order of letters may be permuted. These relations do not force equality of the trace of P_1 P_2−p_1 p_2 with the reverse trace when two different letters are present.

## The missing trace for the complete two-way tests

Take all maps T→S and S→T. On A set α(X)=the dimensions of maps X→T→S and λ(X)=those of S→T→X, and put

    P_1=r−Ω S α,    P_2=d−Σ S λ,    D_i=rad P_i/soc P_i.

Here P_i in the expression for D_i denotes an ordinary indecomposable projective. Then α(ΣS)=λ(ΩS)=I. Indeed T has all simples in its tops and socles by transport, and ΣS_i is projective and ΩS_i injective over A/soc A. Consequently rΣS=dΩS=D and

    tr(P_1 P_2−r d)=n−tr α(D)−tr λ(D).

For a loop-free quiver the two last terms vanish since top and socle of D_i contain no S_i. The corresponding trace on B is m for a loop-free B.

The coincidence

    (1−P_1) Σ S_i = (1−P_2) Ω S_i = ΩS_i+ΣS_i−D_i

is universal. Both rank functions evaluated at the indicated argument give the coordinate of S_i, since ΣS_i→S_i and S_i→ΩS_i are almost vanishing. Thus there is an n-dimensional common image of the two Euler operators. When α(D)=λ(D)=0 every ΩS_i is fixed by P_1 P_2. This records the reason the eigenvalue-one problem survives the one-test determinant proof.

## Projection formulas

Let j be a simple label of a symmetric algebra with Ext¹(S_j,S_j)=0. On stable split classes write

    P=ρ_[S_j] = r_j−ΩS_j top_j,
    Q=δ_[Ω S_j].

Here [W] denotes the ideal of maps factoring through sums of W; ρ,δ are the Euler operators in the single-ideal calculation above. Under shifts the ideal and its Euler operators transform by conjugation, directly from the triangle formula. Then P,Q are projections with the same kernel. Their common-kernel claim also holds for any family of labels with no internal arrows. The shifted form says ρ_[Σ S_j] and δ_[S_j] have the same kernel. The dual formulas give equality of the images of ρ_[Ω S_j] and δ_[S_j], and of ρ_[S_j] and δ_[Σ S_j].

For proof, write QX=vX−S_j b(X) where b(X)=dim Ext¹(S_j,X), and vX is the projective-free part of the universal extension X→VX→S_j^{b(X)}. Indeed the chosen maps Ω S_j→X are a basis of these extension classes, and taking their cone gives VX. This is also obtained by conjugating the ordinary socle formula by Ω. The universal extension kills b, and b(S_j)=0, so Q is a projection. Similarly P is a projection. In VX the top at j consists of the newly added copies of S_j together with any old top at j, because the old maps X→S_j extend by the no-loop hypothesis. The kernel after stripping that top is r_j X. A projective summand of VX has top j, since it cannot be contained in a projective-free X. If there are a such summands, r_j(vX) therefore has class r_j X−a ΩS_j and top_j(vX)=top_j X+b(X)−a. It follows PQ=P.

Conversely for the quotient X→S_j^{top_j X} with kernel r_j X, taking Ext¹(S_j,−) gives b(r_j X)=b(X)+top_j X−s, with s the number of S_j summands in X. A universal extension of r_j X is VX with the s simple summands removed. Indeed the extension r_j X→VX has semisimple quotient by the no-loop condition and its boundary surjects onto Ext¹(S_j,r_j X), since Ext¹(S_j,VX)=0. Exactly s redundant quotient copies split off. Therefore QP=Q. For multiple labels use the same proof componentwise.

For the same-image assertion directly observe that the image of the ordinary top projection is spanned by all labels without j in the top, and similarly for socles. The criterion top_j(Σ X)=0 is soc_j(X)=0, by the minimal injective hull, giving both image assertions.

In the unshifted Claim 102 geometry one can use the extra ideals [R_K] and [L_J]. Their ρ operators on C are universal extensions by O and J as subobjects, respectively; their δ operators on D are universal extensions by K and O′ as quotients. This offers a way of testing private simples, although the associated uncorrected operations can now increase length.
