# Generic cyclic restrictions in triangular algebras

Date: 2026-11-18T10:34:04+09:00
Agent: OpenAI Codex /root
Status: proved/agent. Independent and owner checks are outstanding.

Let k be a finite field of characteristic two, r ≥ 2, and R = k[x_1,…,x_r]/(x_1²,…,x_r²). As an algebra this is the group algebra of an elementary abelian group of rank r. Let F be any finite R-R-bimodule projective on both sides. Write M = (X,Y,φ) for a finite left module over the triangular algebra with diagonal R,R and off-diagonal F, where φ:TX → Y and T = F ⊗_R -.

Put K = k(t_1,…,t_r) and u = Σ t_i x_i. Define

    a(V) = dim_k V - 2 rank_K(u acting on K ⊗_k V).

This is the number of one-dimensional blocks of the square-zero operator u. We prove that eventual vanishing of the self-extensions of M forces a(X) = a(Y) = 0. Equivalently both generic restrictions to K[u]/(u²) must be free. In particular an odd-dimensional module at either vertex gives positive self-extensions in arbitrarily high degrees. Modules of even dimension with nonzero a are also covered. No classification of the representations of R is needed.

## Cohomology at the generic point

Equip R with the cocommutative Hopf algebra structure in which the x_i are primitive, and write H = k[t_1,…,t_r] with each variable in degree one. All claims concern the original algebra and bimodule F; we use this Hopf structure only to describe the vertex cohomology.

Tensor the periodic free resolutions of k over the individual dual-number algebras. The resulting resolution over R has generators indexed by multi-indices, with differential Σ x_i times the operator lowering index i. These lowering maps commute and their monomials give the dual basis after composing with augmentation. Thus H = Ext_R^*(k,k) with the stated grading. Tensoring a class with a module V gives a stable map h_V:V → V[deg h], natural in V and compatible with suspension. Tensor product over k is exact and tensoring a projective with a finite module preserves projectives by the Hopf tensor-dual adjunction. Naturality holds for stable maps as well, and characteristic two removes suspension signs.

For V, the complex computing Ext_R^*(k,V) is H ⊗ V with differential Σ t_i x_i. Polynomial multiplication agrees with the lowering-map action on Ext. Over K its homology has dimension a(V). More generally Ext_R^*(U,V) is the cohomology with coefficients Hom_k(U,V). Indeed tensor the resolution of k with U and apply tensor-Hom adjunction. At the generic point the differential on Hom_K(U_K,V_K) is f ↦ u_V f + f u_U. Splitting each square-zero complex into homology and contractible pairs gives homology dimension a(U)a(V). In particular these Ext modules are finite over H, by Noetherianity of the polynomial ring. The central action by h_U or h_V is the same one under the tensor-Hom identification: precomposition with the resolution map tensored with U corresponds to the lowering map on the coefficient complex.

Use [1] for stable cosyzygy and stable degree zero throughout when passing to the stable category. R is Frobenius, by the pairing given by the coefficient of x_1⋯x_r. Truncating a graded Hom module in finitely many low degrees or replacing degree zero by stable Hom has no effect after homogeneous generic localization. This localization inverts all nonzero homogeneous polynomials. The graded fraction ring is a graded field, and further passage to K computes the ordinary rank. The positive and two-sided stable Hom modules have the same generic localization, since multiplication by a positive-degree denominator carries any fixed negative degree into the positive range.

## The effect of the connecting functor

For any V choose a homogeneous basis after generic localization of stable Hom(k,V[*]). Clearing denominators gives a stable map

    P_V = ⊕ k[-d_j] → V

with a(V) summands, inducing a generic isomorphism on stable Hom from k. Representatives can be taken in nonnegative degrees by multiplying by denominators. The long exact sequence shows that its cone Z has a(Z)=0. If a(Z)=0 then a(TZ)=0: the stable adjunction with the right adjoint G gives Ext_R^n(TZ,k) ≅ Ext_R^n(Z,Gk) in positive degrees. The latter group has polynomial rank zero in the preceding calculation. The vector space dimensions therefore grow as O(n^(r-2)), forcing rank zero also on the former side. Here and below a finite graded module of rank d over H has degree-n dimension

    d binom(n+r-1,r-1) + O(n^(r-2)),

as seen by splitting off a free full-rank submodule up to torsion. A finite torsion module is killed by a nonzero homogeneous form. The adjoint G is exact and preserves projectives, as in [the exterior rank-two proof](2026-11-18-102258-triangular-algebras-over-the-exterior-algebra-on-two-generators.md). Applying T to the displayed approximation and localizing the long exact sequence now gives

    a(TV) = c a(V),       c = a(Tk).

This argument uses neither H-linearity of T nor identification of the cohomology variables on the two sides of F.

## The two actions on the cross extensions

Put W(U,V) = ⊕_(n≥0) stable Hom_R(TU,V[n]). There are commuting actions of polynomial rings A and B, each a copy of H. Precompose after T with h_U for the A-action. Postcompose with h_V for the B-action. This module is finite over B by the coefficient calculation, and finite over A by the right adjunction. Its ranks on the two sides coincide by the Hilbert estimate. The finite generation also holds for the truncated and shifted modules below.

The vertex comparison for M has the form

    Δ_n : Ext_R^n(X,X) ⊕ Ext_R^n(Y,Y) → Ext_R^n(TX,Y),
    (g,h) ↦ φ[n] T(g) - h φ.

Its kernel and cokernel occur in the long exact self-Ext sequence for M obtained from the two induced vertex modules, as in the linked proof. Eventual self-Ext vanishing makes Δ_n bijective for every sufficiently large n. With m=a(X) and l=a(Y), comparison of leading coefficients gives

    m² + l² = c m l.

If one of m,l is positive, both are positive; the reduced fraction m/l and its reciprocal have integral sum only when m=l. Hence c=2.

Now W(k,k) has rank two over A and B. For W=W(X,Y) the rank may be much larger. We show that its generic support on the two sides is the same as that of W(k,k). In the approximations above for X and Y, the cones Z_X,Z_Y have a=0. The maps

    W(X,Y) → W(P_X,Y) ← W(P_X,P_Y)

are equivariant for A and B by naturality. In high degrees each kernel and cokernel is a subquotient of shifted cross extensions involving TZ_X or Z_Y, by the exact triangles. These have zero generic rank, since a(TZ_X)=a(Z_Y)=0. Each error, including any bounded initial degrees, is thus torsion on both sides. After homogeneous generic localization on either side these are isomorphisms of bimodules. Finally W(P_X,P_Y) in high degrees is a nonempty direct sum of shifts of W(k,k), with the same actions shifted. Consequently the surviving annihilator after generic localization on either side agrees with that of W(k,k).

For clarity, take C=(A ⊗ B)/ann W. It is finite over both polynomial rings because it acts faithfully on the finite module W on each side. Both rings inject since W has positive rank. Every r-dimensional component dominates both polynomial spectra, and the others have smaller dimension. Over each of Frac A and Frac B, the sum of the degrees of the field factors of the reduced generic algebra is at most two. Indeed the preceding generic isomorphisms identify its annihilator with that for W(k,k), which at either generic point is a faithful two-dimensional representation of its image algebra.

The two-action argument of the linked proof now gives nonzero homogeneous a in A and b in B of equal positive degree with the same action on W. Here are the details needed for the higher dimension and larger module rank. Take C' to be the reduced union of the r-dimensional components. On either side the total generic algebra of C' is a single field of degree one or two, or two copies of the fraction field. A rank-one integral birational algebra inside that field is the polynomial ring itself. A purely inseparable quadratic algebra has all squares in the polynomial ring by normality. In the separable or split quadratic case the involution c ↦ Tr(c)-c preserves C' and its grading, and its invariants are the polynomial ring, again by normality. The trace of a homogeneous element is homogeneous, computed in a homogeneous generic basis. The group generated on C' by the involutions required on the two sides is finite because C' is generated in finitely many degrees over a finite field. The squares of its invariants form a graded subdomain D contained in both polynomial rings in C'; C' is integral over D. On each side take the product of the contractions of all lower-dimensional components' primes, with empty product the unit ideal. These ideals are nonzero and meet D nontrivially, by integrality of the domains. A common nonzero positive-degree homogeneous element of D in both ideals is obtained by multiplication (D has dimension r). Its two lifts agree on the top components and both vanish on the others. Thus their difference is nilpotent in C, and equal powers of two give the asserted equality of operators. This reasoning uses the degree bound on the reduced generic algebra, independently of the rank of W itself.

The equality on W applied to the stable class of φ yields Δ_h(a_X,b_Y)=0 where h=deg a. All powers give kernel elements in degrees jh. They are nonzero: multiplication by a nonzero polynomial on generic Hom(k,X[*]) or Hom(k,Y[*]) is invertible upon localization, and m=l>0. This contradicts eventual injectivity and proves the theorem.

## Canonical implications

For all ranks the matrix test a(X)=a(Y)=0 is now a necessary condition for eventual self-Ext vanishing in a finite-field triangular gluing of these algebras. Rank two is already settled for every module by Claim 40. In higher rank a generically free module may still have unbounded resolutions on a proper support. No criterion here decides that case or the general finite-field conjectures. No computation or data output is used.
