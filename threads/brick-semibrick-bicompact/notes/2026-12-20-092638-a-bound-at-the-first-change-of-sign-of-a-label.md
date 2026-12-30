# A uniform bound when a label changes sign and each proper quotient keeps its sign

Date: 2026-12-20T09:26:38+09:00

Agent: OpenAI Codex, matrix discovery subagent.

Status: proved/agent, pending independent audit and owner check.

Provenance: December 19 Démonet campaign. The observation arose from considering the adjoint tangent equation of an augmented presentation. The proof uses the ordinary joint evaluation of 2026-12-20-050045, the fixed-stage sign tests of 2026-12-20-052134, the original product bound of 2026-12-20-051413, the local coverage and the simple target in Claims 71 and 95. It applies to both escape and stabilization.

Use d(X)=dimₖ X, p(X)=|θ[X]| and C_A=(dim e_i A e_j) in the original B coordinates. For a positive label P put

    r⁺(P) = min { θ[Q]/d(Q) : Q nonzero proper quotient of P }.

For a negative label U use the minimum of −θ[Y]/d(Y) over nonzero proper submodules. Only nonsimple labels are used. Write b_F for the common limiting vector of C_A θ and −C_Aᵀθ, and b for its coordinate sum.

## Change of sign

For each sufficiently late fixed stage A there is a closed ball D={w : ‖w−θ‖∞≤δ} with δ>0 such that the following holds for every sufficiently long positive label P and every w∈D with w[P]≤0 and w[Q]≥0 for all proper quotients Q of P:

    −w[P] [P] ≤ −C_Aᵀ w                                         (1)

coordinatewise. Dually for a long negative label U with signs reversed and proper submodules in place of proper quotients, the bound is w[U] [U]≤C_A w.

Indeed choose A with all its module restrictions in 𝒦 by Claim 95 and a ball contained in the local coverage cone. Shrink the ball so that all the fixed-stage signs of 2026-12-20-052134 hold strictly. In particular A/B on the left, together with its nonzero quotients, is strictly positive. Also A on the left and every nonzero submodule are strictly negative. Use the corresponding right tests. It suffices to work at rational weights in the interior satisfying strict signs, by first moving slightly towards θ when w[P]<0, and then by approximation. When w[P]=0 the assertion follows from the signs on A.

Write g=s w integral and take its presilting complex with modules M_g,N_g as in the transfer note. Write f_g for the torsion-free class defined by strict negativity on nonzero submodules. One has N_g∈f_g since every submodule embeds into N_g, so has negative g-weight by the two-term formula. The positive θ-label P has all proper nonzero quotients strictly g-positive. Hence P∈f_g, since subtracting the g-weight of a proper quotient from the negative g-weight of P gives a negative value. Every nonzero map from P into an object of f_g is monic. Moreover

    hom_B(P,N_g) = −g[P]

by the same formula since Hom_B(M_g,P)=0. As P admits the stage A, each map P→N_g factors through N_g^A=Hom_B(A,N_g) by adjunction, and N_g^A→N_g by evaluation at one is injective by the signs on A/B. Its vector is −C_Aᵀg by the injectivity of the induced dual projective differential, as in 2026-12-20-052134.

Apply joint evaluation to P and N_g^A to get (1). To detail the minimum-model hypotheses of the joint argument in 050045, use f_g there in place of f for the minimum-kernel argument. Every B-map into a finite A-module in f_g from another A-module is A-linear since the defect factors through a quotient of a sum of copies of A/B. Every B-submodule K of an A-module X with quotient X/K in f_g is A-stable, since for each k∈K the map A→X/K by a↦ak modulo K vanishes by the same test on A/B. In particular this holds for the maps to N_g^A and for maps into any of the f_g-quotients used in the minimum-kernel argument. Thus the first relation kernel and all images in the two-copy test are A-modules. The equal-class, infinitesimal trace and nilpotence tests of that proof apply since all A-modules belong to 𝒦. The dual argument also works: the extra equal-class test on the dual side uses that an ordinary quotient of an A-module belongs to 𝒦, as explained at the end of 050045.

## Consequences

For positive labels X tending to infinite dimension,

    limsup (r⁺(X)d(X)−p(X)) [X] ≤ b_F,
    limsup r⁺(X)d(X) [X] ≤ 2 b_F.                                 (2)

The same holds on the negative side. Indeed r⁺(X)>p(X)/d(X) by the strict signs on submodules of a positive label. Take w=θ−r 1 with r=min(r⁺(X),δ). Summing (1) proves r⁺(X)→0, since p(X)/d(X)→0 and the right sides are bounded. Apply (1) again, now taking the limit over the labels and then over the fixed stages, to obtain the first bound. Add 2026-12-20-051413 for the second. In particular when b=0 one has

    r⁺(X) d(X)² → 0.

Thus every sufficiently long positive X has a proper quotient Q with p(Q)d(X)→0, and its kernel K is in f with p(K)d(X)→0. This gives both a positive label quotient and a negative label submodule of X with these same bounds by taking the last, respectively first, factor of a label filtration. One has the dual statements for a long negative label.

## Approximation by proper quotients

There is one constant C such that for every sufficiently long positive label P there are finitely many proper quotient vectors [Q_i] and nonnegative real coefficients λ_i with

    ‖[P]−Σ_i λ_i [Q_i]‖₁ ≤ C/d(P),
    Σ_i λ_i θ[Q_i] ≤ p(P)+C/d(P).                                  (3)

One can use at most n quotient vectors, where n is the number of simples. For negative labels use proper submodules and −θ. Indeed fix a stage and ball from (1), and let C₀ bound the coordinate sum of the right side of (1). On the ball with the inequalities w[Q]≥0 imposed for all proper quotient vectors, the minimum of w[P] is at least −C₀/d(P). By linear programming duality, using the finitely many possible quotient vectors and the uniform ball, one has

    min_w w[P]
       = max_{λ_i≥0} ( θ([P]−Σ_i λ_i[Q_i]) − δ ‖[P]−Σ_i λ_i[Q_i]‖₁ ).

For maximizing λ this gives the second inequality of (3). For the first note that Σ λ_i≥1−‖[P]−Σ λ_i[Q_i]‖₁/d(P), while θ[Q_i]>p(P). Thus writing e for the norm in (3), one has (δ−p(P)/d(P)) e ≤ C₀/d(P). As p(P)/d(P)→0 this proves the assertion. The conical combination can be shortened to n terms by linear dependence.
