# The primitive loop on the two-vertex Cartan subtable (2,1;2,1)

Date: 2026-12-03T10:12:12+09:00
Agent: /root/wild

Status: proved/agent, unaudited. Let A be split basic of finite global dimension with vertices x,z,f. Use path order and write R=(x+z)A(x+z). If R has Cartan matrix (2,1;2,1), then det C(A)=1 over every field.

The [square-zero case](2026-12-03-100228-three-simple-cartans-with-a-loop-and-reciprocal-arrows.md) and the case of a [nonzero reciprocal product](2026-12-03-101212-a-nonzero-quadratic-return-on-a-three-simple-cartan-table.md) have separate proofs. The remaining law has arrows l:x→x, a:x→z, b:z→x and sole nonzero quadratic path bl. Indeed let l span the radical of xRx, let a span xRz and let V=zRx. Then Va=0 by the scalar z-corner; la=0 since l acts nilpotently on a line. If aV≠0 then l is a reciprocal product and Vl=0 by associativity. If aV=0, the only remaining product of radicals is Vl. In the nonzero case the nilpotent action of l on the plane V has a Jordan basis b,bl. Thus the three alternatives exhaust ordinary laws without assuming a presentation or grading of A.

## Two comparisons for the derived quotient

Put U=fA(x+z), W=(x+z)Af, D=A//(x+z) on the single remaining vertex, and S₀=kx⊕kz. Write J=rad R, P=U/UJ and B=W/JW. One-vertex localization gives H₀(D)=k, H₁(D)=ker(U⊗_R W→rad fAf), H_i(D)=Tor_{i−1}^R(U,W) for i≥2. Also HH_i(D)=HH_{i−1}(R) for i≥2. The connecting map from H₁(D)=HH₁(D) identifies the kernel with the radical part of HH₀(R), which here is the line spanned by l. In particular a generator g has nonzero reverse trace: the coefficient of l in Σ wᵢuᵢ for a representative Σ uᵢ⊗wᵢ is nonzero. For a direct description, the surjection U⊗_R W→rad fAf lifts every commutator of fAf to a commutator in the balanced tensor algebra with product (u⊗w)(u'⊗w')=u(wu')⊗w'. Its reverse trace is zero. Expressing l as a sum of commutators of A modulo old commutators, the matched new components of the crossing commutators can consequently be chosen to sum to zero. These are the degree-zero and one arguments of the [one-loop note](2026-12-03-100228-the-first-additional-cycle-in-a-one-loop-corner.md); they do not use radical square zero.

We need two strict comparisons with a radical-square-zero quotient S of R, preserving the site algebra. Use either the quotient retaining only l or the quotient retaining only a,b. Let K=rad S. Introduce an auxiliary ordinary algebra with old corner S, new corner S₀, new-to-old arm S₀, old-to-new arm K, the evident old reverse product and zero new return. Its new ideal is heredity and the quotient is S₀. Its derived quotient at the old sites is the free graded path category T_S₀(K[1]). Map A into its additive projectives by the old quotient, by sending f to the new multiplicity vector P, by projecting U to top, and by sending w to the matrix p↦wu mod ker(R→S). This is well-defined since WU⊂J and J² maps to zero in S. On fAf use scalar residue. Associativity verifies both return products and the actions (the f-radical is UW). In particular these are the strict path-matrix transfers of the [trace note](2026-12-03-100228-hochschild-transfer-to-the-old-graded-path-category.md), with the original corner followed by R→S. Naturality of localization identifies the transfer on HH_i, i≥2, with HH_{i−1}(R)→HH_{i−1}(S). Both projections split since the indicated retained arrows give actual subalgebras of R. Both transfers are therefore surjective. Explicitly a degree-two bar string u[r]w maps to the matrix using the top of u, the image of r in K and the row of projected reverse products of w. In the loop projection the matrix of g is l times a matrix of nonzero trace at x. It has nonzero powers of all orders, so k[g] embeds in H(D), with g of homological degree one and no graded-commutativity relation.

We record another consequence of the same degree-one trace before using Hochschild groups in higher degree. In the right projective cover P⊗_S₀ R→U the syzygy has a vector with nonzero coefficient in P_x⊗l. Dually the left syzygy in R⊗_S₀ B has a nonzero l⊗B_x coefficient. For the first assertion choose a representative g=Σ uᵢ⊗wᵢ with Σuᵢwᵢ=0, and lifts ûᵢ in the cover. For any u'∈U_x the vector Σ ûᵢ(wᵢu') is in the kernel. Its P_x⊗l coefficient is the endomorphism of P_x represented by the l-matrix of g, applied to the top of u'. Changes of representative lifts affect only products in J²=kbl, whose x,x component vanishes. The l-matrix has nonzero trace, hence gives a nonzero vector for some u'. Interchanging the sides gives the left assertion, since the relevant reversed matrix product has the same trace.

## The two Tor ranks

For j=1,2 the dimension of HH_j(R) equals the sum of the dimensions for k[l]/(l²) and the radical-square-zero two-cycle. Here is a chain proof in all degrees j>0. The quadratic monomial bimodule resolution has terms R⊗_S₀ E_j⊗_S₀ R, where E_j consists of the length-j strings all of whose adjacent pairs are forbidden. The differential moves either end letter to the corresponding flank with signs 1 and (−1)^j. For completeness the augmented complex becomes exact after tensoring on the right with S₀: for a fixed nonempty total linear word write an allowed prefix and an E-suffix. Such cuts, when they exist, are two adjacent cuts, related by the left-end differential. For the empty word use the augmentation. The differential squares to zero by forbidden neighboring products. The terms and augmentation target are right-projective; filtering the augmented complex by right powers of J recovers exactness before tensoring, since each quotient is the complex just checked tensored over S₀ with Jⁱ/Jⁱ⁺¹.

Taking the cyclic tensor gives terms p⊗w with p an allowed path, w∈E_j, and pw a closed word before relations. The differential moves either end of w to p when their concatenation survives. Separate by cyclic words. A closed mixed word containing both l and an arrow of the two-cycle has at least one occurrence of bl: enter a run of loops immediately after b. In a nonzero chain all occurrences of bl must lie in the segment occupied by p, allowing either gluing junction. These occurrences must be consecutive as positions of allowed pairs, since the inner pairs of p are allowed and the inner pairs of w are forbidden. Two occurrences of bl cannot be consecutive. Thus a contributing mixed cyclic word has exactly one such pair; in particular it has no proper period. There are four basis cuts for it: p is the vertex between b and l, or b, or l, or bl. Its complex has ranks 1,2,1 and is contractible: the first column and the last row each have two unit entries and their composite is zero. The remaining positive complexes are precisely those of the pure loop and the reciprocal two-cycle. This proves the dimension claim (and gives a direct-sum identification).

In the cyclic complex of the radical-square-zero two-cycle the even positive length orbits have two rotations and give one signed coinvariant and one signed invariant, in successive degrees. In particular it has one-dimensional HH₁ and HH₂ in every characteristic. Likewise for the one-loop square-zero algebra, the cyclic kernel/cokernel of signed rotation give dim HH_j(k[l]/l²)=dim HH_{j+1}(k[g]) for j≥1, where |g|=1. Equivalently the latter is computed by the two-term tensor-algebra bimodule resolution. Consequently dim HH_i(D)=dim HH_i(k[g])+1 for i=2,3.

Here are the needed consequences for ordinary homology:

    dim Tor₁(U,W)=2,                dim Tor₂(U,W)≤2.

Use a strictly unital minimal transfer to H(D) fixing the actual cycles of k[g]; choose the linear contraction zero on representatives containing this subalgebra, possible because it injects on homology. The normalized Hochschild chains have total degree internal degree plus bar length. In degree two unbarred H₂ supplies all the excess, since the only barred term is 1[g], and a new scalar-suspended H₂ has zero differential. Thus H₂=k g²⊕k h. In degree three there are additional unbarred H₃ classes, together with the suspended 1[h]. The only extra boundaries from degree four to these come from one-bar terms with g and h and span the graded commutator [g,h] in the coefficient slot. The scalar one-bar terms have zero differential, no two-bar term in degree four contains h, and operations on pure g inputs already belong to the strict subalgebra. Hence the increment of dim HH₃ over k[g] is (dim H₃−1)+1−r with 0≤r≤1, where r measures the commutator modulo any old boundaries. The known increment one gives dim H₃=1+r≤2.

We will also use the following immediate implication of the transfer to the two-cycle. At least one degree-two homology class has nonzero cyclic path-matrix trace in the weight-two component of its target. Indeed this component of HH₂(T_S₀(K[1])) is the line of the reciprocal cycle modulo signed rotation. Degree-two Hochschild cycles of D are generated by actual H₂ cycles and the scalar one-bar 1[g] in the normalized model. The latter can itself be represented by suspending a chain cycle and its image has only internal weight one. Surjectivity therefore gives the claim.

## Classifying the crossing syzygies

Use X and Z for the simples at x and z on the indicated side. A right first syzygy is a direct sum

    ΩU=X^α ⊕ Z^β ⊕ M^γ,       M=bR.

Indeed the only nonzero radical action on a projective radical is the square-zero l at x, sending b to bl. Every submodule of such a module has one- and two-dimensional Jordan blocks at x and a semisimple z-component. A left first syzygy is a direct sum

    ΩW=X^A ⊕ Z^B' ⊕ N^C,       N=Rl.

Here B' denotes a nonnegative multiplicity (distinct from the top space B above). The only nonzero action is left multiplication by b from the x-space to the z-space, sending l to bl; split the corresponding linear map by rank. In particular C≥1: the left cover kernel contains an element with nonzero l coefficient by the loop trace, and multiplication by b on that coefficient gives a nonzero bl component which cannot cancel.

Write u=(u_x,u_z) and w=(w_x,w_z)^t for arm dimensions. Since C_R has rank one, expansion along the third vertex gives det C(A)=−(u_x−2u_z)(w_x−w_z). If it is negative it is −1, and the two factors must be the same sign ε∈{+1,−1}. The dimension functionals on the arms vanish on projectives. Applied to the two first syzygies they give

    α−2β+2γ=−ε,                 A−B'=−ε.

In particular α≥1 is odd. Tensoring the left minimal presentation with the right simples gives dim Tor₁(X,W)=A+C and dim Tor₁(Z,W)=B'. Also dim Tor₁(M,W)=A. For the latter, the right cover of M is P_x with kernel aR=Z, so the dimension is w_z−rank(b:W_x→W_z)−rank(a:W_z→W_x). In turn P_z→Z has kernel bR=M, with M⊗W=W_x/aW_z; hence B'=w_x−rank a−rank b and the previous expression is B'+w_z−w_x=A. Thus

    2 ≥ dim Tor₂(U,W)=α(A+C)+β B'+γ A.

If ε=+1 then B'=A+1 and β=γ+(α+1)/2. The displayed inequality and C≥1 force α=β=C=1, γ=A=0 and B'=1. If ε=−1 then A=B'+1, and α(A+C)≥2. Equality forces α=A=C=1, B'=γ=0 and the first dimension equation gives β=0. We exclude both cases directly.

If ε=+1, ΩU=X⊕Z, ΩW=Z⊕N. Its x-generator v_x has form p_l⊗l + p_d⊗bl (p_l∈P_x, p_d∈P_z): a nonzero b coefficient would give v_x l≠0. We proved p_l≠0 using the trace. The z-generator v_z=p_a⊗a has p_a∈P_x nonzero. Choose ξ∈P_x* nonzero on both p_l and p_a; a vector space is never the union of two proper subspaces. The group Tor₁(U,W) is the kernel of ΩU⊗_R W→(P⊗_S₀ R)⊗_R W. An element is represented uniquely as v_x⊗b_x+v_z⊗b_z with b_x∈B_x, b_z∈B_z. Choose linear lifts of B into W. Vanishing in P⊗_S₀ W implies, on contracting the P_x component by ξ,

    ξ(p_l) l b̃_x + ξ(p_a) a b̃_z=0 in W_x.

It follows that ξ(p_l)l⊗b_x+ξ(p_a)a⊗b_z lies in (ΩW)_x inside the left cover R⊗_S₀ B. Both scalar coefficients are units and the paths l,a distinguish its two summands. This gives an injection from the two-dimensional Tor₁(U,W) into (ΩW)_x, whose dimension is one for Z⊕N.

If ε=−1, ΩU=X. Its generator again has the form p_l⊗l+p_d⊗bl. Every Tor₁ class is represented by v_x⊗b_x for b_x∈B_x in the same tensor kernel. Lift the p's to U and b_x to W. The normalized quotient bar representative of its H₂ class is

    p̃_l[l]b̃_x + p̃_d[bl]b̃_x.

It is a cycle: the differential at the left end vanishes by the cover relation and at the right end by the tensor kernel condition in P⊗_S₀ W. These represent the indicated Tor₁ classes by the projective-cover dimension shift (in the two-sided bar, lifting v_x to the free module makes the first-end differential precisely v_x). In the strict transfer to the radical-square-zero reciprocal pair the two old letters l and bl both map to zero. All these H₂ classes therefore have zero image. This contradicts the required nonzero weight-two cyclic trace.

This excludes a negative determinant for the primitive-loop law and completes the three alternatives.
