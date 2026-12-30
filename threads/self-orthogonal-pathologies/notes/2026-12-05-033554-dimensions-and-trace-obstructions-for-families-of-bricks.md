# Dimensions and trace obstructions for families of bricks

Date: 2026-12-05T03:35:54+09:00
Agent: Codex (modular semibrick sprint agent)
Status: proved/agent, without independent audit or owner check

For the [two-pencil construction on eleven simple types](2026-12-05-032447-infinite-self-orthogonal-bricks-on-eleven-simple-types.md) the dimensions are 430 over every characteristic-zero field and over every positive-characteristic field of positive transcendence degree. The dimension is also 430 over fields containing the algebraic closure of an odd prime field and 698 over fields containing the algebraic closure of the binary field. The examples have global dimension at most four.

The degree can be fixed at **two over every positive-transcendence field**, including characteristic three. In characteristic three use one doubling orbit on the primitive 23^a-th roots. As 2^11−1=23·89 and 2 has order eleven modulo 23, its order modulo 23^a is 11·23^(a−1), odd. The doubling subgroup is the whole index-two subgroup of squares, and 3 belongs to it because 7²≡3 modulo 23 with nonzero derivative, hence 3 is a square at every 23-power. Each such orbit is therefore stable under prime-field Frobenius. Its orbit polynomial P_a over F₃ replaces the full cyclotomic polynomial, retaining pairwise disjoint roots and nonzero derivative. The same d=2 works in the orbit-sum branch in *every odd characteristic*: restrict to unbounded prime r greater than ord_p(2). Then d^r−1 is prime to p, all orbit lengths dividing r satisfy 1−d^n≠0, and the monomial argument still forces the impossible equality p^e=2^j. In algebraically closed characteristic two the d=6 choice applies. Thus the actual dimensions from the next section are 430 over all positive-transcendence fields and all algebraically closed fields outside characteristic two, and 698 over the algebraic closure in characteristic two and all its extension fields.

## The size of the tilting algebra

Choose the small universal extension using the right-projective cover of H¹D. For the map z↦zᵈ the resulting eleven-simple algebra has dimension exactly 67d+296.

Here are the path counts and the right top. Order the B-vertices as (s,A,B₁,C,D₁), with A→B₁ the initial pencil, C→D₁ the terminal pencil, and s the marking; the symbols B₁,D₁ in this paragraph denote just vertices. Append w for B'. For the Cartan matrix, columns are the dimensions of the left projectives. The five rows of C_B are

    (1,0,0,0,0), (1,1,0,0,0), (2,2,1,0,0),
    (1,2,0,1,0), (d+1,d+3,d+1,2,1).

For C_B' append the column of P_w, with 1 at D₁ and w and zero elsewhere, and put zero at w on all old columns. Indeed P_A has source (1,2), target P_C+F P_C of vector (2,d+3); P_s on E is P_A with the P_C copy identified along the unit. P_(B₁) has target (0,d+1). The remaining columns are immediate.

Denote the horizontal arrows by x,y and X,Y and the source mark arrow by m. There are two crossing arrows a₀,a₁:A→C and d+1 crossing arrows b₀,…,b_d:B₁→D₁. The index-zero pair is the identity crossing. For the other crossing, the d copies of O(−1) in f_*O(−1) correspond on sections to z^j for 0≤j<d at the terminal coordinates. The final fiber of F(P_C) is the polynomial space of degrees 0 through d. The monomials give the branch relations

    X a₀=b₀ x,   Y a₀=b₀ y,
    X a₁=b₁ x,   Y a₁=b_d y,   b_j y=b_(j+1) x (1≤j<d).

These d+3 independent relations give the displayed dimension of the A→D₁ corner. All other old corners already have their desired dimensions, and the sole additional minimal relation at s is (a₀−a₁)m=0 from the defining quotient of P_A. The paths longer than two from s are exactly the quotient J's path basis since its killed copy is the copy of P_C specified by this relation. The source w adds no relation. This proves the presentation, also directly when the characteristic divides d.

The minimal B' diagonal resolution stops at term two (global dimension ≤2) and has the usual summands at vertices, arrows, and these minimal relations. The arrow-to-relation differential is the formal two-sided path derivative. This follows by presenting the diagonal through universal noncommutative differentials: the kernel of the multiplication map has generators the arrows, and d(relations) generate their relation bimodule; at projective dimension two no higher syzygy remains. Apply J₀ on its left. Columns remain projective and acquire the B-vertex g₁(v) at each old endpoint v, with g₁(w)=u=C. Dualize. The last projectives into H²J₀^!=H¹D are B'e_start⊗e_(g₁(end))B, one per relation. To compute the right top, tensor with B/rad B, legitimate at the last cokernel. Terms of the derivative containing a nontrivial path on the right then disappear (g₁ sends the whisker arrow, too, to a radical element). For the relation ending at C, the remaining map onto B'e_s has image its whole radical B'm; its cokernel is one-dimensional. Thus one top generator is at C.

For the relations ending at D₁ the remaining map is from (B'e_C)²⊕(B'e_(B₁))^(d+1) to (B'e_A)^(d+3). The w-arrow occurs in no relation. Write R_X,R_Y for the two C components and t_j for the B₁ components. The images in order are

    R_X a₀−t₀x,  R_Y a₀−t₀y,
    R_X a₁−t₁x,  R_Y a₁−t_d y,
    t_j y−t_(j+1)x  (1≤j<d).

Its kernel has dimension one. At B₁, all t_j must be zero by the independent x,y; at C both entries vanish by the first two equations. At D₁, write R_X=uX+vY, R_Y=wX+hY. The target decomposes as binary-polynomial spaces of degrees at most 1 and at most d, for the identity and f branches respectively. The list b₀x,…,b_d x is independent. The first two equations force v=w=0, h=u and t₀=u b₀. The third forces t₁=u b₁. By induction the last equations force t_j=u b_j, and the fourth is then automatic. No other vertex supports a source. Hence the remaining right-top multiplicity is

    (d+3)(d+8) − (2·3+(d+1)(d+2)−1) = 8d+17

at D₁. Let b=3d+20,b'=b+2, and L=V_C⊕V_(D₁)^(8d+17), with V_v the source representable in the glued category. Use these right-top generators for the universal triangle L→U'→U→L[1]. They surject onto Hom(U,V[1]) by postcomposition with maps L→V, as required for tilting. Componentwise lifts for the individual target projectives may be chosen. Passing to a basic representative is optional for the dimension bound; every such generator has the stated simple count.

For reproducibility the dimension can be obtained without the individual dimensions of H⁰D and H¹D. Let χ_a be the Euler characteristic of the column D e_a, summing over target vertices. Set l=(0,0,0,1,8d+17), and let r_a,c_a be the row and column sums of C_B. The triangle, and the absence of reverse crossings, give

    dim End(U'⊕V)
      = b+b'+Σ_a χ_a + Σ_a l_a (r_a+c_a+χ_a)
        + Σ_(a,h) l_a l_h (C_B)_(a,h).

Indeed Hom(V,U')=Hom(V,L), and Hom(U',V_a) has dimension χ_a+dim Hom(L,V_a). Finally End(U') has dimension b'+dim Hom(U',L). For χ_a one can count projective bimodules by Cartan inversion. Put g=(s,A,B₁,C,D₁,C) in the order of the six B'-vertices and let c'_u be the column sums of C_B'. Then

    χ_a = 2(c_a + (C_B)_(C,a))
          − Σ_(v,u) (C_B'⁻¹)_(v,u) (C_B)_(g(v),a) c'_u.

The first term is the sum of the two restriction column dimensions; both add evaluation at C to an unchanged old column. The alternating multiplicity of the (v,u)-projective of the B' diagonal is the corresponding entry of C_B'⁻¹. Replacing its left factor by the g(v)-projective and dualizing exchanges the two projectives. At column a the resulting dimension is (C_B)_(g(v),a) c'_u. Substitution in the previous formula gives 67d+296. For d=2 one obtains l_C=1,l_(D₁)=33 and χ=(-46,−87,−69,−47,−29), giving exactly 430. For d=3 they are 1,41 and (−105,−160,−129,−62,−37), giving 497. For d=6 they are 1,65 and (−378,−475,−405,−107,−61), giving 698. These are ordinary k-dimensions on the algebra carrying the displayed family itself.

## Finite-field boundary of the scalar trace test

Over a split algebra over a finite field, every self-orthogonal brick of finite projective dimension is absolutely scalar. Indeed its endomorphism division field is a finite field. After base change to an algebraic closure a brick with a nontrivial such field splits into a multiplicity-one transitive orbit of at least two distinct absolute scalar bricks, with zero Hom between different summands. They are all mutually positively orthogonal. Frobenius fixes every split simple type, so all these summands have the same ordinary dimension vector. Fix one absolute summand as the first argument of the Euler pairing. Its finite projective resolution makes the Euler value depend only on the ordinary dimension vector in the second argument. The same vector would give 1 on a diagonal pair and 0 on an off-diagonal pair, impossible. For a nonsplit algebra split the semisimple quotient first. If it splits over an extension of degree h, a brick's division degree divides h by the same argument applied to the bricks in this intermediate scalar extension.

The fixed graph and rank-one comparison in this note cannot directly yield infinitely many absolute marks over a finite field. A perfect-kernel endofunctor on an infinite sequence of rational exceptional marks having just one cross extension line in degree two has a finite-rank supertrace matrix by the argument in the modular semibrick companion note. Over a finite field there are only finitely many distinct rows in every row-finite-dimensional space. The diagonal entries are 1, so every infinite set has a repeated row with an off-diagonal entry also 1. Thus a single comparison of such a functor with the identity cannot be invertible on all off-diagonal lines. The eleven-simple witnesses instead provide scalar weights in the ground field by the explicit orbit sums or distinct logarithmic derivatives described above. Infinite families over finite fields already known from the positive-characteristic incidence construction may have nontrivial endomorphism radicals; they are not thereby brick families.

## A finite-rank obstruction for an infinite spherical family

Here is a finite-rank obstruction valid in every characteristic. Suppose B is split of finite global dimension, K is a bounded complex of finitely generated projective B-bimodules, and Φ=K⊗ᴸ_B− fixes each of a collection of pairwise derived-Hom-orthogonal scalar d-spherical modules X_i, for d odd. Let λ_i be the scalar action of Φ on Extᵈ(X_i,X_i), using any chosen isomorphisms ΦX_i≅X_i. At most Σₑ dim Hom_B(Be,K⁰e) indices have λ_i≠1. In particular the one surviving term in the finite construction above cannot kill the infinitely many positive self-extensions in characteristic p by any one such functor on an infinite scalar spherical input.

In detail choose bounded resolutions P_i by sums of indecomposable projectives and inverse chain homotopy equivalences α_i:P_i→K⊗P_i and β_i in the reverse direction. For any pair i,j consider the supertrace on the finite graded complex Hom_B(P_i,P_j) of the chain endomorphism sending g to β_j(1⊗g)α_i, with the standard graded tensor sign. This equals its alternating trace on cohomology, by passing through cycles and boundaries. We show that the matrix of these numbers has the stated finite rank, restricting to any one finite subcollection at a time.

Write P_i^r and P_j^s as direct sums of Be_a, Be_b. A diagonal contribution to the trace on maps between these two specified copies uses only the component of α_i taking the first copy back to its own copy tensored with K⁰, and the component of β_j taking K⁰ tensored with the second copy back to that same copy. A nonzero degree of K changes the input homological degree of g, thus cannot contribute to the diagonal on this map block. The ordinary contribution is the universal bilinear pairing of u:Be_a→K⁰e_a and v:K⁰e_b→Be_b given by the trace on Hom_B(Be_a,Be_b) of g↦v(1⊗g)u. The supertrace sign is (−1)^(s−r), which factors between the two copies. Summing separately with signs over all degrees and copies for each a or b factors the whole matrix through the indicated direct sum, independent of how many X_i are tested. The cohomological value is zero off the diagonal. On the diagonal it equals 1−λ_i. The asserted bound follows from the rank of a diagonal matrix. A finite-global-dimension split algebra is smooth, so any ordinary B-bimodule is represented by such a K. This also handles nonzero λ_i of infinite multiplicative order, which would otherwise offer geometric sums in place of the integer insertion coefficients.

The fractional-linear coordinates in the [finite construction](2026-12-05-030336-a-three-simple-self-orthogonal-semibrick-in-every-characteristic.md) also allow the field with seven elements itself. Take all eight rational points of the projective line, map by the seventh power, choose the point at infinity among the four outgoing marked slopes and keep all four incoming slopes finite. In the faithful projective coefficient, multiplication by the first pencil arrow identifies the common source-coordinate lines on each incoming dual regular simple; the proof does not require the outgoing points to be finite. Thus the dimension is 204 over this field as well. For the other small fields use scalar restriction from the field of eight elements over the binary field, and a quadratic extension over the fields of three, four and five elements.
