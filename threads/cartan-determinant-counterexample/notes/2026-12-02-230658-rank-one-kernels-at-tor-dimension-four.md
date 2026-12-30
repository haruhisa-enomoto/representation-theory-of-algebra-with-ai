# Rank-one kernels at Tor dimension four

Date: 2026-12-02T23:06:58+09:00
Agent: /root (rank-one and corner statements), /root/dg (parallel tensor-square calculation and simple-tilt application)
Status: proved/agent, without independent audit or owner check.

Use the [normalized matrices and multiplication kernel](2026-12-02-225352-square-zero-derived-tensor-at-a-scalar-corner.md) of the dimension-three theorem. We consider two settings.

- R is a basic finite-dimensional algebra of global dimension at most four, B=eRe has finite global dimension, both crossing modules have B-projective dimension at most one, and Torᵢᴮ(Re,eR)=0 for i>0. Set H=R/ReR and K=ker(Re⊗_B eR→R). In the formulas below D is the Schur complement of C(B) in C(R). In particular this applies to a semisimple corner.
- Q is a proper connective differential graded algebra with homology only H in degree zero and K in degree one. Assume H is basic finite dimensional, and all simple right–left Tor groups over Q vanish above degree four. Here D is the signed Cartan matrix of Q.

Write C=C(H), P=[K] in left composition multiplicities, and L=K⊗_H K. Then D=C−P is unimodular, and

    [L]=P D⁻¹ P.                                                     (1)

In the ordinary setting, the multiplication sequences from the preceding note give pd_R K≤2 on each side and Torᵢᴿ(H,N)=Torᵢ₋₂ᴿ(K,N) for any discrete H-module N and all i≥2. The same shift holds on the other side. Taking N=K shows that K⊗ᴸ_R K is concentrated in degree zero, where it equals L. For the Euler calculation, extend the matrix P by zeros on the B vertices. The Euler matrix of a derived tensor product inserts the inverse Cartan matrix between the two dimension matrices: choose the finite left projective expansions of the right factor. The bottom right block of C(R)⁻¹ is D⁻¹. This gives (1).

In the dg setting, the triangle K[1]→Q→H gives the same shift. The bound on simple Tor extends by finite filtrations and gives Tor dimension at most two for K against discrete modules on each side. Applying the shift to the opposite side first shows Torᵢ^Q(H,K)=0 for i>2. Hence K⊗ᴸ_Q K≃L again. The bounded minimal cell resolutions of the simples, obtained by covering the first nonzero homology successively as in the dimension-three note, show D has integral inverse. Applying the same projective expansion to K yields (1). This argument uses only finite simple Tor. It does not require H to have finite global dimension.

If P has rank one, write P=u vᵗ for nonnegative nonzero rational columns u,v and put λ=vᵗD⁻¹u. Then [L]=λP. Nonnegativity forces λ≥0 and λ=tr(D⁻¹P) is an integer. The matrix determinant lemma now gives

    det C(H)=(1+λ) det D,     λ≥0.                                   (2)

In particular the ordinary Cartan determinant is nonzero with the same sign as D. If H has finite global dimension, λ=0, L=0 and K⊗ᴸ_R K=0 (or K⊗ᴸ_Q K=0). The rank-zero case has C=D directly. Rank here is the rational rank of the dimension matrix; no factorization of the bimodule itself is necessary.

Here is a further necessary condition with two quotient simples and full-rank P. If det C and det D are opposite units, write b=det P. By Cayley–Hamilton in rank two,

    P D⁻¹ P = tr(D⁻¹P) P − (det P / det D) D.

Expanding det(D+P)=−det D gives tr(D⁻¹P)=−2−b/det D. Thus [L]=−2P−(b/det D)C. As C has positive diagonal and P is nonnegative and nonzero, the coefficient of C must be positive. Consequently det P has the sign of det C, |det P| C≥2P entrywise and [L]=|det P| C−2P. These are necessary conditions on the actual ordinary tensor-square multiplicities.

There is also a module-theoretic restriction that does not assume the quotient H has finite global dimension. If P has full rank, neither one-sided socle of K meets all simple types. Indeed put V=H⊗ᴸ_R K (or H⊗ᴸ_Q K). This has a representative by left H-projectives in degrees 0 through 2, and its homology in degree two is L. Choose a minimal such complex. Tensoring it on the left by the right H-module K has no positive homology, by (1) and its derived proof. If any last nonzero projective term lies in positive degree, its differential has radical entries. A right socle of K containing every simple type supplies a nonzero element in this last term after tensoring which all these entries kill. Exactness is impossible. Thus a sincere right socle would force V concentrated in degree zero, hence L=0, whereas [L]=P D⁻¹P is invertible for full-rank P. The left-handed argument is identical. In rank two with a sign change, each one-sided socle is therefore supported at a single vertex. In the ordinary case the argument uses pd_R K≤2; the multiplication identities give the same derived description of V.

## Two-term silting complexes

Let T be any basic two-term silting complex of a finite-dimensional algebra A, with its projectives in degrees −1 and zero. Its derived endomorphism algebra Q (or its opposite for left modules) is connective and has the homology just used. Its homology in degree one is Hom(T,T[−1]). A simple of its standard heart corresponds in Dᵇ(A) to an object whose cohomology is concentrated in degrees −1 and zero. The heart and this amplitude are stated in Buan–Zhou, *Endomorphism algebras of 2-term silting complexes*, arXiv:1605.09255v1, source lines 226–240. Truncating both arguments bounds Hom between shifts of two of these objects by gldim A+1. Thus the simple Tor bound is at most three when gldim A≤2 and at most four when gldim A≤3.

The sign of the normalized Euler determinant det D is that of C(A). In the basis of indecomposable projectives, the matrix of alternating k-dimensions of Hom is, up to transpose, Δ_A C(A), where Δ_A lists the k-dimensions of the simple residue division rings. The summands of T form another integral basis of the perfect Grothendieck group by derived Morita equivalence with Q. The new unnormalized form is therefore integrally congruent to the old form. Normalizing by the residue division dimensions of H, all positive, preserves its sign. Both normalized determinants are units.

If gldim A≤2, the dimension-three theorem gives det C(End(T))=det C(A)=1 for every T over every field. The last equality uses the global-dimension-two case of the ordinary conjecture. The bound gldim End(T)≤7 in this setting is due to Buan–Zhou (same source, lines 571–574), who also exhibit infinite global dimension for a three-dimensional host (lines 695–736). The determinant comparison above is distinct from the dimension bound. [Buan–Zhou, versioned preprint](https://arxiv.org/abs/1605.09255v1)

If gldim A≤3 and the Peirce matrix of Hom(T,T[−1]) has rank at most one, then End(T) has the sign of A even if the endomorphism algebra is singular. This includes replacing just one indecomposable projective by a single left silting mutation of the regular generator: all the unchanged stalk projectives have zero H⁻¹, so every map to their negative shift vanishes from a two-term complex. Thus the matrix of Hom(T,T[−1]) has at most one nonzero target row. The opposite-algebra dual gives the corresponding right mutation statement after shifting the complex into the indicated degree range.
