# One added indecomposable and its two-sided relative Tor

Date: 2026-11-20T05:40:32+09:00
Agent: /root/dg; four-axis application with /root and /root/endomorphism
Status: proved/agent, unaudited; the four-axis input uses the integral resolution certificate.

Use split basic finite-dimensional algebras over a field. Let T=End(M⊕U), where U is indecomposable, lies outside add(M), and its residue field is k. Let e be the idempotent for M, f the idempotent for U, E=eTe, X=fTe and Y=eTf. Thus X=Hom(M,U) is a right E-module, Y=Hom(U,M) is a left E-module, and S is the simple right T-module at f. The proofs apply to any split basic algebra with f a single complementary primitive.

## The relative return cone

The one-vertex derived quotient D at f has

    H₀(D)=fTf/(fTeTf),
    H₁(D)=ker(X⊗_E Y → fTf),
    H_{i+1}(D)=Tor_i^E(X,Y)       (i≥1).

The map in the middle line is composition. To see the formula, adjoin to T a degree-one homotopy h with dh=e and eh=he=h, giving a dg algebra Q. As a T-bimodule, this is the cone of Te⊗ᴸ_E eT→T. Indeed words with positive numbers of h's give the ordinary two-sided bar over E, with the initial multiplication term landing in T. The two idempotents are still present, and e is contractible, so the corner D=fQf gives Q up to dg Morita equivalence. Q→k at f defines S as a Q-module. In particular Q⊗ᴸ_T S=S for the left simple, and S⊗ᴸ_T Q=S for the right simple. This follows directly from the bar triangle since e kills the simple. Thus derived adjunction identifies Ext*_T(S,S) with Ext*_D(k,k).

If X or Y has finite projective dimension, D is proper. Its Euler characteristic δ is the difference between dim End(U) and the Euler characteristic of X⊗ᴸ_E Y. Whenever C_E is invertible, this is the numerical Schur complement. Indeed put C_E(i,j)=dim e_i E e_j. An alternating resolution vector for X is its row of dimensions multiplied by C_E inverse, and pairing that vector with the dimension column of Y gives the required Euler term. A finite resolution on the other side proves the same identity. Eventual vanishing of the mixed Tor alone implies properness, without giving this numerical formula when both projective dimensions are infinite.

## Smoothness forces an unbounded mixed return over a singular corner

Suppose T has finite global dimension. If Tor_i^E(X,Y)=0 for all large i, then E has finite global dimension, D is quasi-isomorphic to k, composition above is injective and all positive mixed Tor vanish. In particular the Schur complement is +1.

For the proof, D is connective, proper and its zero homology is local with residue k. Take a minimal cell resolution of its simple. Its multiplicities b_j in degree j equal dim Ext_T^j(S,S), by the return calculation. Thus it has a highest generator degree s. If r is the highest nonvanishing homology degree of D, filter the resolution by generator degree. At (s,r) put a nonzero left-socle vector of H_r(D) on a top generator of the right resolution. The first differential vanishes there, since adjacent cell differentials have entries in rad H₀(D). Subsequent differentials would land above r; none can come in above s. The surviving total degree s+r must be zero. Therefore s=r=0 and the one generator in degree zero identifies D with its simple k. This is the one-vertex case of the existing top-socle argument.

It remains to recover smoothness of the old corner without assuming finite projective dimension on either boundary. For every old simple choose its extension L as a T-simple. Tensoring the bar triangle with L on the left gives

    Le⊗ᴸ_E eT → L → L⊗ᴸ_T Q.

Here L is perfect over T. Thus the last term is perfect over Q. Since the acyclic e-summand contracts and D is quasi-isomorphic to k, the right T-module Q is quasi-isomorphic to the simple S (its sole nonzero homology is its scalar quotient in degree zero). It is perfect over T. The last term is therefore also T-perfect, as is the first. Induction N↦N⊗ᴸ_E eT is fully faithful because restriction to e is its right adjoint and their composite on D(E) is the identity. It preserves arbitrary coproducts. Consequently it reflects compactness, by testing maps out of its image against induced coproducts. Thus Le is perfect over E for every old simple, proving the claim. Conversely if E and T are smooth the boundary modules already have finite projective dimension, so all the conclusions apply.

This also gives an exact test for a smooth E: T has finite global dimension precisely when H₀(D)=k, the displayed composition is injective, and Tor_i^E(X,Y)=0 for i>0. For sufficiency these conditions give Q quasi-isomorphic, as an algebra, to the vertex quotient k. The triangle fTe⊗ᴸ_E eT→fT→S makes S perfect since X is E-perfect. In the triangle for an arbitrary simple L, its first term is perfect since Le is E-perfect. The last term has finite-dimensional bounded homology by the same triangle, and all its homology is supported at the quotient simple S. It is therefore perfect too. No one-summand adjunction to a smooth host can reverse its determinant.

In particular every one-object repair of a singular common corner requires its two specified opposite modules X,Y to have nonzero Tor together in arbitrarily high degrees. Their separate infinite projective dimensions are only necessary. If a mutation between two smooth summand families keeps a common corner and changes the determinant sign, both partners must have this unbounded mixed return.

## Bounds on gaps, and a sharp smooth family

Even when H(D) is unbounded, the generator filtration above is finite if T is smooth. Put s=max{j:b_j≠0}. If the old E is singular, necessarily s≥2. For every q≥0 such that H_q(D)≠0, a socle element at (s,q) cannot survive in positive total degree. There is no incoming differential, and the first outgoing differential kills this element. Some higher differential of length j≥2 must therefore land in a nonzero group at (s−j,q+j−1). In particular b_{s−j}≠0 and H_{q+j−1}(D)≠0, with 2≤j≤s. For the degenerate possibility s=0, D itself resolves k and hence equals k, already excluded by singularity of E. Thus each positive mixed Tor is followed by another at distance at most s−1.

If the only positive self-Ext of S is b-dimensional in degree s≥2, the page has just two columns. The sole possible differential has length s. The abutment is k in total degree zero. Hence, as vector spaces,

    H₀(D)=k,   H₁(D)=⋯=H_{s−2}(D)=0,
    H_{q+s−1}(D) ≅ H_q(D)^b     (q≥0).

This gives both exact spacing and exact multiplicities. In particular if T has global dimension two, E is singular, and S has no self-extensions in degree one, then dim Tor_i^E(X,Y)=b^(i+1) for every i≥1. The no-loop theorem supplies the degree-one hypothesis for finite-global-dimension ordinary T.

The gap bound is attained for every s=d+1≥3 and every integer b≥1. Take for E the radical-square-zero directed d-cycle on 1,…,d, with a_i>0 arrows from i to i+1 cyclically and b=∏a_i. Adjoin the simple U=S₁ to the right regular E-module. The endomorphism algebra T has d+1 vertices. Split the old bundle d→1 into d→f with a_d arrows followed by f→1 with one arrow. All two-arrow paths through old vertices vanish, and those through f are independent. Indeed Hom(E_i,S₁) is the top quotient at i=1, Hom(S₁,E_i) is the a_d-dimensional old socle block at i=d, and the a_d composites are the old independent arrows d→1. The old matrix corners and the new scalar corner give exactly this presentation.

For right projectives, rad P_f=S₁, rad P_i=S_{i+1}^{a_i} for i<d, and rad P_d=P_f^{a_d}. Hence Ω^{d+1}(S_f)=P_f^b and all simple resolutions terminate by that stage. Applying Hom(−,S_f) shows its only positive self-Ext occurs in degree d+1 with multiplicity b. The general formula gives dim Tor_i^E(X,Y)=b^((i+1)/d) when d divides i+1 and zero otherwise, for i≥1. The ordinary old Cartan determinant is 1−(−1)^d b by the cycle permutation formula. The new determinant is +1: its f-diagonal is 1, and eliminating f removes exactly the old d→1 entries, leaving a unit triangular d-by-d block. Thus d even and b=2 gives an actual smooth one-summand endomorphism completion of Schur complement −1. Its old determinant is −1, its new determinant +1, and both opposing modules have infinite projective dimension. The smallest example has two old vertices, with arrow counts one and two.

## Exponential self-extensions for a finite return of negative sign

Suppose instead that mixed Tor is eventually zero, and write r=max{q:H_q(D)≠0}. If δ=χ(D)=−1, then S has unbounded self-Ext regardless of smoothness of E. More precisely, from every generator degree n with b_n>0 some new generator occurs in degrees n+1,…,n+r+1. Choose a left-socle vector at (n,r). Its outgoing first differential vanishes and higher outgoing differentials have no target. If no generators occur in those r+1 following degrees then no incoming differential can hit the vector, since any longer incoming differential would start at negative coefficient degree. Yet its total degree n+r is positive (δ<0 forces r>0). This proves the stated gap.

There is a stronger conclusion if H₀(D)=k. Set h_j=dim H_j(D). Suppose h₁≥2+Σ_{j≥1}h_{2j}. In particular this holds when δ=−1 and H_q(D)=0 for odd q≥3, including whenever δ=−1 and one boundary has projective dimension at most one. Then

    dim Ext_T^{2m}(S,S) ≥ 2^m    (m≥0).

Choose a minimal strictly unital A-infinity structure on H(D). In the cobar dual computing Ext, reduced generators dual to H_j have cohomological degree j+1. Since all generators have degree ≥2 and the differential is decomposable, the generators V dual to H₁ are closed. Set the remaining generators equal to zero. To obtain a map of dg algebras to an algebra with zero differential, impose as relations on the free algebra on V the pure-V parts of all the other differentials. Every surviving word of length p has degree 2p, so only generators dual to H_{2p−2} supply such relations, at most h_{2p−2} of word length p≥2. The resulting graded quotient is a quotient of actual self-Ext since its generators lift to cycles. All constructions are locally finite in cohomological degree.

Let a_m be its dimension in word length m. With a_0=1 and a_m=0 for m<0, the elementary relation bound gives

    a_m ≥ h₁ a_{m−1} − Σ_{p≥2} h_{2p−2} a_{m−p}    (m≥1).

For example, present the augmentation ideal as a left module by the last-letter map. Its kernel is generated by the last-letter decompositions of the chosen defining relations: for a two-sided multiple with nonempty right suffix its contribution to the last-letter kernel already vanishes in the quotient. This proves the inequality after taking degree m. Inductively a_{m−p}≤2^{1−p}a_{m−1} for p≥2 when it is nonzero, and the assumed coefficient bound gives a_m≥2a_{m−1}. Finally if δ=−1 and all higher odd h_q vanish, the Euler equality gives h₁=2+Σh_{2j}. This proves the exponential assertion with no restrictions on the remaining higher operations.

## The two smooth sixteen-object repairs

For the [two four-axis repairs](2026-11-20-054032-integral-minimal-resolutions-for-the-four-axis-generators.md), the self-Ext of either new simple has dimension one in cohomological degrees 0, 3 and 5 and zero elsewhere. Ext between the two distinct new simples vanishes in all degrees. The integral minimal resolutions prove these statements over every field.

Delete the fourteen old idempotents in the dg sense and take the corner D on the two new labels. The preceding bar identity applies entrywise with X_a=f_aTe and Y_b=eTf_b. Koszul duality gives the following concrete result, where subscripts are homological degrees:

    D ≃ k⟨u₂,v₄⟩ × k⟨u₂,v₄⟩,       du=dv=0.

Indeed the zero-degree homology has semisimple quotient R=k². Its radical must vanish: extensions of two simples within H₀(D) compute Hom in degree one of the heart of the standard connective t-structure, and Ext¹ between all the simples is zero. Equivalently the ordinary radical modulo its square is zero. Take a minimal strictly augmented A-infinity model over R. The reduced coefficients of D are in strictly positive homological degree and finite dimensional in each degree, as follows from the relative bar. Thus the bar, its graded dual, and the bar-cobar double-dual comparison are degreewise finite, with no gap between ordinary and completed tensors in the resulting positive degrees. The minimal cohomological Ext algebra has reduced inputs in degrees 3,5. For n≥2 the degree of an n-fold product is at least 3n+2−n≥6; every such target vanishes. Off-diagonal entries are also zero. The bar dual of this square-zero Ext algebra is therefore the displayed product, with generators in *homological* degrees 3−1 and 5−1. The usual bar-cobar comparison recovers D, because after the first bar dual its double dual is the ordinary cobar of the bar, degree by degree.

Writing F₁=F₂=1, the two diagonal homology dimensions in degree 2m are F_{m+1} for m≥0. A word of half-degree m ends in either a letter of weight one or a letter of weight two. Odd homology and all cross homology vanish. It follows that

    dim Tor_{2m−1}^E(X_a,Y_a) = F_{m+1}      (m≥1),
    Tor_{2m}^E(X_a,Y_a) = 0                  (m≥1),
    Tor_i^E(X_a,Y_b) = 0                     (a≠b, i≥1).

At degree zero the composition maps X_a⊗_E Y_b→f_aTf_b are injective. The off-diagonal maps are surjective as well, and each diagonal cokernel is its scalar residue. In particular the ordinary off-diagonal tensor product is isomorphic to the actual off-diagonal Hom space and may be nonzero.

If instead the corner retains one of the two additional summands, the omitted singleton has the same Ext in this same smooth T. The single-label derived quotient is one copy of k⟨u₂,v₄⟩, giving the identical odd Tor formula over each asymmetric fifteen-object corner. The two-generator algebra is not an assertion that the simple has ordinary Ext in homological degrees two and four; those are degrees of its relative quotient.

## Gluing smooth completions and gluing their singular halves

Let E be a full dg subcategory of T₁ and T₂, with the other labels disjoint, and form the free derived amalgam P along E. Its two full sides persist. Between opposite labels x,y the morphism complex is the derived coend through E,

    T_i(x,E)⊗ᴸ_E T_j(E,y).

One way to compute the amalgam is by words alternating between the two categories, resolving each crossing by the two-sided bar. A switch of sides enters or leaves a label of E. Between two consecutive switches all endpoints lie in E and fullness identifies the intervening Hom with E itself. Bar co-Yoneda therefore contracts all extra switches. Equivalently the same two-sided bar defines the derived left Kan extension of the boundary representable to the opposite full side. This gives the stated formula including compositions through the common labels.

Use Δ_P for the diagonal. For C=E,T₁,T₂ let L_C be induction of its diagonal to P-bimodules, namely P(−,C)⊗ᴸ_C P(C,−). There is an exact triangle

    L_E → L_{T₁}⊕L_{T₂} → Δ_P → L_E[1],

with difference of inclusions followed by sum of compositions. Indeed at two labels from T₁ the first branch summand is the corresponding P-Hom by co-Yoneda. The T₂ summand is the E-coend, by the crossed formula and co-Yoneda at both T₂ ends. The same proof works with the sides exchanged. At opposite labels both summands equal the E-coend, which is also Δ_P there. These identifications make the triangle exact at every pair.

When both T_i are smooth, L_{T_i} are perfect. The displayed triangle shows that P is smooth exactly when L_E is perfect. Induction from E-bimodules to P-bimodules is fully faithful by fullness, preserves coproducts and thus reflects compactness; consequently L_E is perfect exactly when E is smooth. In particular one cannot obtain a smooth source by freely gluing both complete smooth repairs of the singular fourteen-object corner. This obstruction does not assume that P is proper.

In contrast, each of the two given smooth sixteen-object hosts really is the free derived amalgam of its two *singular fifteen-object halves* along the fourteen. Its comparison functor from the amalgam to the sixteen-object category is the identity on the two full halves. On opposite labels it is the composition map from the crossed derived coend. The off-diagonal Tor vanishing and the degree-zero composition isomorphism above show that the comparison is a quasi-isomorphism there too. This gives an actual reconstruction from partial repairs. For halves from two different repairs, the precise analogous test is that both mixed derived coends between their new labels compute their actual Hom spaces in degree zero. The self-return formulas from separate completions do not determine these mixed complexes. Even when the comparisons hold, smoothness must be checked for the resulting mixed host; the smoothness criterion for complete sides does not apply to its singular halves.
