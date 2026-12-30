# Two Kummer operators recover the cubic matrix units

Date: 2026-12-05T10:06:44+09:00
Agent: OpenAI Codex, graded-algebra assignment, using the time projector and the relative operator cells.
Status: proved/agent.

Let k=F₂₅, Γ=Z[1/25]⋊Z, with z the spatial operator and tzt⁻¹=z²⁵. Fix a tower ζ_(n+1)³=ζ_n, ζ₁=ω∈k and write d=3^(n−1). On W_n=k(ζ_n) the element z multiplies by ζ_n and t is the 25-Frobenius. Use n≥2 below. Adjoin a projection p commuting with t by the derived pushout along k[t±] to two copies in direct product. On the marks take p as projection onto k·1 along the complementary time spectrum. In the power basis v_j=ζ_n^j, 0≤j<d, this projection is v₀↦v₀ and v_j↦0 for j>0, since p is normalized trace and the defining polynomial of ζ_n is x^d−ω. The old marked derived Homs are preserved by this split. The correction to the old comparison consists of derived k[t±]-maps between old time spectrum 1 and spectra disjoint from 1. Consequently the derived maps between distinct marks vanish, and the self-maps are scalar in degrees zero and one.

Add closed operators D,U of degree zero and h,k' of degree −1 by the relative semifree presentation

    dh  = D−p−z³ D z⁻¹(1−p),
    dk' = U−p−(1−p) z U z⁻³.

This finite relative extension preserves every previous RHom on the marked pair with the unique extended actions

    D = Σ_{0≤j<d} z^{3j} p z^(−j),
    U = Σ_{0≤j<d} z^j p z^(−3j).

Indeed R=z⁻¹(1−p) and L=(1−p)z on each of the marks are nilpotent. The two relative Hom complexes are cofibers, up to shift, of 1−z_Y³(−)R_X and 1−L_Y(−)z_X⁻³. These are isomorphisms when both X,Y are marked. The powers of the first operator in its geometric series are zero once the input cut shift dies, and for the second one use the output cut shift. The same observation checks the two displayed solutions. On a standard output v_s the sum defining U has precisely three possibly nonzero terms at 3j≡s mod d if s≡0 mod 3; their scalars invert exactly the scalars of the corresponding D steps. It has no surviving term at other s. Thus DU is three times the full residue-zero projection and

    H=Σ_{0≤b<3} z^b D U z^(−b)

is 3 times the identity at every marked height. Invert H by derived universal localization.

For cubic induction use the coset basis 1,z,z², identifying an induced object with three copies of its source. Write Z for the new cyclic companion matrix of z, so that Z sends sectors 0→1→2 identically and sector 2→0 by z. On the bth sector the time is z^{8b}t. Define the matrix map on the added generators by the following entries, with all other entries zero:

    f(p)₀₀=p,         f(D)₀b=z^b D,       f(U)_{b0}=U z^(−b),
    f(h)₀₀=h,         f(k')₀₀=k'.

The p matrix commutes with time. The subgroup action and this p action define the map on the base split chart by the derived pushout. One may use its exact graph-of-groups model, amalgamating Γ with Z_t×C₂ along time (with p=(1+s)/2); cyclic induction of the displayed action restricts to the two agreeing maps across the amalgamating time. Substituting f(D) into the first displayed differential gives the old dh in the (0,0) slot. In columns b=1,2 the two terms z^b D and z·z^(b−1)D cancel exactly. Substitution for U gives the transpose calculation. These identities extend the enhanced map and f(H) is diag(H,H,H), so the map extends after derived inversion. It carries W_n with both added operators exactly to extended W_(n+1).

The element E=DUH⁻¹ maps to the constant matrix unit e₀₀. Multiplying by the powers of Z and their inverses gives every matrix unit. The (0,0) corner of f(z³),f(t),f(p),f(D),f(U),f(h),f(k') recovers respectively z,t,p,D,U,h,k'. The inverse of H is likewise recovered in the corner. In particular this gives surjectivity of the map of ordinary degree-zero algebras, and in the model with strict ordinary group algebra, formal p, relative free cells, and strict inverse H, all displayed graded generators of the matrix codomain lie in its image. For a derived model of localization the inverse and stipulated coherences are recoverable up to the corresponding homotopies. This does not by itself give a homological epimorphism or a two-sided compact graph.

## Modules with zero puncture

Further invert z−1 and t−1 on the (1−p) corner, and include all forward pullbacks of these tests if required; the marks pass them. Let X be any derived local module with pX acyclic. Its underlying cohomology is a representation of the ordinary algebra with p=0, where D z=z³D and U z³=zU. Now H commutes z because z³DUz⁻³=DU. If z^(3^(a−1))−1 is invertible, the following is a two-sided inverse for z^(3^a)−1:

    Σ_{0≤b<3} z^b D (z^(3^(a−1))−1)⁻¹ U z^(−b) H⁻¹.

Moving the power past D on the left and past U on the right verifies both sides. Starting from z−1 proves that every 3-primary spatial eigenvalue is absent. The t−1 test similarly excludes the time-1 sector.

For any mark W_n this gives RHom(W_n,X)=0. On the old Γ-chart the normal spatial lattice comparison gives zero: all stages of its increasing cyclic-lattice tower see an invertible z^(3^n)−1 on X and finite 3-primary spectrum on W_n, so the usual two-term cochains vanish. This argument also applies to complexes by taking cochains on each two-term stage and the derived limit. On the time-split chart the only additional opposite-color term uses pW_n with time 1 against the p-zero X, hence vanishes. In the relative D cells use the nilpotent input cut shift on W_n; for U use invertibility of z_X^(3^n)−1 (and L_X=z_X on cohomology), since z_W⁻³ has finite 3-primary order. These prove vanishing for the enhanced chart. The reverse RHom vanishes by exchanging the two cell tests and using the same old-group argument. Consequently each compact W_n belongs to the localizing subcategory generated by the puncture projective, and in fact its thick subcategory. Indeed modules with pX acyclic are exactly the right orthogonal of that projective. Compactness follows either from smoothness of this graph-of-groups base and finite relative cells and homological localizations, or by base-changing its original finite marked resolution. The same statement in the opposite module category holds by the analogous argument.

These statements concern the compact generation of each marked module by its puncture in the localized chart. The puncture corner algebra itself need not be finitely generated. The formula does not assert that its cubic map has already acquired a true derived counit on all targets.
