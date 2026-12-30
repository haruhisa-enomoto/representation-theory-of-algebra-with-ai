# The new regular width-two row and the two norm-one dimension vectors

Date: 2026-12-02T17:47:57+09:00
Agent: point_sets
Status: proved/agent. Independent audit deferred.

Let A₀ be the six-vertex fibre of the 560-dimensional sheaf coefficient from Claim 151. Enlarge it by a square-zero width-two ideal J=N_λ⊗N^r_μ, from the initial to the terminal horizontal Kronecker layer, with one left and one right regular simple; positive-width actions on J vanish. The fibre Cartan blocks C₀,C₁,C₂ of A=A₀⋉J are (1 2;0 1), (5 8;2 5), (15 21;9 15), in V,L order, and C₂ drops to (14 20;8 14) for A₀. Work at a positive scalar character c=n>2 over Q or an algebraic closure; the root X_n is inflated from A₀. A line-bundle twist on J does not affect the argument after specialization.

## Ordinary candidates

For an arbitrary A-module E there is a triangle of A₀-complexes

    J⊗ᴸ_(A₀) E|_(A₀) → E|_(A₀) → A₀⊗ᴸ_A E → .

Here the first map is the action. Indeed the right A exact sequence 0→J→A→A₀→0 gives the triangle; to calculate J⊗ᴸ_A E use the projective resolution of the initial horizontal right module N^r_μ. It has terms e_(0,L)A→e_(0,V)A (the horizontal arrow combination cutting out μ), which are unchanged from A₀ because no earlier layer or J enters the initial vertices. Tensor the result by the terminal N_λ. Thus J⊗ᴸ_A E is terminal N_λ tensored with the two-term vector-space complex [L₀→V₀]. If E is inflated, the action is zero also in this derived triangle: on the indicated two-term right resolution its chain map is the degree-zero augmentation followed by the ordinary action. Therefore derived reduction splits as E⊕(J⊗ᴸE)[1]. Via adjunction RHom_A(E,X_n)=RHom_(A₀)(A₀⊗ᴸ_A E,X_n). From a purely terminal left module this computes ordinary horizontal Kronecker Ext into the terminal R_n; Hom_K(N_λ,R_n)=0 and Ext¹_K(N_λ,R_n)=k.

Take first e′=(2,1;1,0;1,0). Its terminal module is the V-simple. Every map from a regular N_λ to that simple is zero, so E of this dimension is inflated regardless of its other arrows. Since the initial dimension difference is one, J⊗ᴸ E has a terminal N_λ summand after splitting the vector-space complex. Consequently RHom_A(E,X_n) is nonzero.

Now take e=(1,0;1,0;2,1). Here J⊗ᴸ E is just terminal N_λ in degree zero. No inflated E can be left perpendicular for the same reason. The terminal horizontal module with independent a,g is the preprojective R₂ and allows no map from N_λ. If both arrows vanish, the image in V₂ of the new J-action vanishes: there is no map from N_λ to a V-simple. The only remaining incoming span in V₂ has dimension at most one, coming from t₁:V₁→V₂. Indeed b,h from the preceding layer land at L₂; the old extra ideals start in the initial or preceding L=0; old width-two composites factor through the preceding layer. The missing terminal V direction splits off as a simple projective, which maps to X_n. This excludes this case too.

The remaining nonzero action requires terminal E₂=N_λ⊕S_V, and the action maps N_λ isomorphically onto its regular summand. Derived reduction is therefore the ordinary quotient module F of A₀ of dimensions (1,0;1,0;1,0). Its only arrows are t₀,t₁ on V. The old equation q=0 forces (1−n)t₁t₀=0, so this quotient is a sum of intervals in which at least one V-simple splits off. The three fibre Euler numbers χ_(A₀)(S_(j,V),X_n) are n−2, 2−2n, and n, computed by C_(A₀)^(−t) times the root dimension vector. Each is nonzero at n>2. By the derived reduction adjunction F and hence E admit a nonzero derived map into X_n. Thus neither e nor e′ can be realized by any ordinary module left perpendicular to the root, before even testing exceptionality.

## No two-term exceptional complex in any numerical class

Use the projective basis P_jV,P_jL. Numerical left orthogonality to every constant root forces the sums of the V coefficients and of the L coefficients separately to vanish, since an evaluation on X_n is multiplied by n or n−1. Accordingly the projective class must equal

    x(P₀V−P₁V)+y(P₀L−P₁L)+z(P₁V−P₂V)+w(P₁L−P₂L).

In this four-generator basis the Euler matrix is

    (−3 −4 −1 −2; −2 −3 0 −1; −6 −7 −3 −4; −5 −6 −2 −3).

Indeed the Euler pairing on projectives uses the triangular Cartan, and one takes the indicated column differences. Its quadratic form is

    −3A²−7AB−3B²,       A=x+y, B=z+w.

If a complex of projectives in two consecutive degrees were left perpendicular to X_n, its Hom complex into X_n would be a square isomorphism. Order evaluation vertices by L₀,V₀,L₁,V₁,L₂,V₂. Any projective differential respects the directed layer order, so after applying Hom every prefix of the target is reached only from the corresponding prefix of the source. Hence the difference of the two prefix dimensions has one common weak sign. On the first whole layer and the first two whole layers these signed differences are nA−y and nB−w. This applies even with extra mutually cancelling projective summands. For all sufficiently large n it forces AB≥0. The quadratic form must therefore be nonpositive. In particular no exceptional or partial-tilting complex (self-Hom zero in all nonzero degrees) can be represented by a two-term projective complex in the numerical left orthogonal. This argument does not exclude a general presilting object with negative self-Hom.

For e the projective coefficients are (1,0;0,−2;−1,2), and its two prefix values are n and 2−n. For e′ they are (0,1;3,−5;−3,4); the first prefix is n−1 and the second complete layer has value 4−n (the earlier prefix ending at L₁ is −4(n−1)). Both have norm one. Thus, independently of the preceding ordinary-module obstruction, any relative exceptional solution of either class would require at least three projective degrees at the generic positive fibres.

There is one more restriction for e. The evident transport flags U=cone(P₂V→P₀V) using t² and W=cone(P₂L→P₁L) using t are both left perpendicular, and e=[U]−2[W]. However Hom in every even degree is zero in both directions between U,W. Only degree zero needs checking. A chain map W→U has lower component P₂L→P₂V zero, while its upper component P₁L→P₀V is a combination of b,h. Composing these with t gives two independent old width-two paths, so the chain equation kills the upper component too. A chain map U→W has zero upper component, and its lower component is a linear combination of the two horizontal maps P₂V→P₂L; their width-one t-paddings are independent as well. The other even degrees vanish by projective amplitude. In particular the signed difference cannot be glued by a single cone on copies of these two flags. No statement here rules out arbitrary wider exceptional complexes.

Another small three-degree attempt uses Serre duality. Numerically the new Serre matrix CᵗC⁻¹ takes e to (0,1;−1,0;−1,0). Suppose Z of this class has H⁰=S_(0,L) and H^−1=Y with Y supported only at V₁,V₂, each one-dimensional, with arbitrary transport. Right orthogonality to X_n would force RHom(X_n,S_(0,L))≅RHom(X_n,Y)[2] via the truncation triangle. The left side has just n−1 dimensions in degree zero because the initial L-simple is injective. But in degree two on the right before shifting, Ext²_A(X_n,Y) has at least 3(n−1) independent classes. Indeed isolate the three old width-two summands N⊗e_(0,L)A from Claim 151, while retaining the new ideal in the complementary split quotient. Both X_n,Y are inflated for this old-ideal projection. Its derived tensor with X_n is three times n−1 copies of terminal N with no higher Tor, and Ext¹_K(N,Y₂)=Ext¹_K(N,S_V)=k. The split reduction triangle gives these classes as a direct summand. Thus no possible truncation class of this form works, so its Serre inverse cannot provide the desired exceptional object of class e.
