# Joint Jordan types for nilpotent pairs on projectives

Date: 2026-12-20T08:02:43+09:00
Agent: Codex /root/cyclic
Status: proved/agent, without independent or owner review.

Use the hypotheses, notation and image calculation of [Claim 82](2026-12-20-073316-trace-cancellation-and-socle-restrictions-for-nilpotent-projective-endomorphisms.md). In particular ψ is a nontrivial additive character over the finite field k of order q and characteristic p. The two directions of the biadjoint stable equivalence are F from B to A and G from A to B. A reduced pair is one from which all external projective Jordan blocks have been removed. The last section gives the simultaneous formula, within its coefficient range.

For clarity start with a primitive-zero symmetrizing trace t_A and any such trace t′_B. The duality adjunctions give t_A(F b)=t′_B(b ε_Bη_B) for any endomorphism b of a B-projective. The factor ε_Bη_B is a central unit as in Claim 72, so t_B defined by transfer along F is symmetrizing. Then t_B(Gx)=t_A(x) by FG=1⊕Q and the zero trace on external Qx. The adjoints induced by t_A,t_B give t_{GP}(b)=t_P(ε_A F b η_A).

## Full top types and simultaneous gradings

The vanishing before deleting externals holds with y nilpotent if desired, and even after fixing the entire reduction of x modulo soc End X. In fact for fixed y, fix x₀ modulo the socle with [x₀,y]=0 for one lift. Any allowed lift is x₀+s with s in soc End X commuting with y, and all lifts are nilpotent if one is. The socle is dual to the top by the trace, so t_X(s) vanishing on that space would force the identity on the top to be a commutator with the image of y. This again fails whenever a multiplicity of X is nonzero modulo p.

Consequently the top Jordan type can be marked by independent variables z_{i,r} for every length r and vertex i. In degrees with total multiplicity less than p the series without external summands is

    ∏_{i,r}∏_{s≥0}(1−q^{-s}z_{i,r}).

Full top Jordan types are permitted in the joint Burnside support assertion. For k≥1 the rank vector of the k-th power on top is the projective multiplicity vector of im x^k. This follows by splitting the projective part of that image, which embeds split monically and is reached split epimorphically. The remaining image is projective-free, hence radical in X. All these modules for k≥1 are determined by (M,u), namely they are im u^{k−1}. The same applies to G before removing externals, so after the fixed removal of external blocks of lengths ≥2 only the top dimension varies. This allows recording simultaneously all top lengths on both reduced objects, as well as the unreduced transferred object.

For later use, if the underlying indecomposable labels are restricted, the graded Euler powers can be extracted directly by scalar extension. For a finite coefficient range, let D_d(α) be the sum of the characters ψ∘Tr_{k_d/k} over absolutely indecomposable pairs of fixed degree α over k_d=F_{q^d}, where one may keep the nilpotent condition. For a Galois-orbit additive grading with constant degree on geometric conjugates, the coefficient series has logarithm

    ∑_{d≥1} ∑_α D_d(α) z^{dα} / (d(1−q^{-d})).

This follows by classifying indecomposables by Frobenius orbits of absolutely indecomposables. An orbit of size e supplies one rational indecomposable of residue degree e and trace equal to the field trace from k_e. Its m-th logarithmic term has scalar ψ(t)^m/(m(1−q^{-me})). On the right it contributes its e points over k_{me}, each weighted by ψ(t)^m. The finite-field descent assertion involved here can also be seen by decomposing after scalar extension, since a finite-dimensional endomorphism ring with residue k_e has semisimple quotient k_e⊗k̄ after extension, and by restriction followed by uniqueness of the orbit (isomorphism after extension descends by restriction of scalars and Krull–Schmidt).

For existence in the orbit description, restrict an absolutely indecomposable defined over a finite extension and pick an indecomposable summand over k. Its residue field k_e gives exactly one orbit of size e after extension. The original absolute indecomposable belongs to that orbit by Krull–Schmidt and the decomposition of restriction followed by scalar extension.

## Full series and the Weyl relation

Without the nilpotence condition on x, there is an exact expression for the p-divisible correction. By the same Burnside argument and summing x first one obtains

    ∑_{[(X,x)]} ψ(t_X x)/f(X,x)
       = |Aut X|^{-1} # {(y,z)∈End_A X² : [y,z]=1}.

Indeed for fixed y the solution set of z is empty unless t_X vanishes on the centralizer of y, and then is a coset of that centralizer.

Over any finite field k of characteristic p the right side equals the unweighted sum ∑1/f over all endomorphism pairs on X/p, interpreted as zero if X is not p-divisible. Here is a direct form of the splitting argument. The k-algebra W on generators y,z with [y,z]=1 is free of rank p² over its central polynomial algebra C=k[y^p,z^p]. One may take y^i z^j for 0≤i,j<p, using the ordered monomial basis of the differential Ore extension. At a closed point of C with residue field L and scalars a,b, the fiber is Mat_p(L). Indeed on L[t]/t^p take y=d/dt+a^{1/p}, z=t+b^{1/p}. The operators t,d/dt generate all matrices, since t(d/dt) distinguishes the p basis labels and the adjacent forward and backward coefficients are nonzero. Dimension gives equality. On each finite local thickening C/𝔪^N lift a primitive rank-one idempotent e from that fiber. For instance the usual iteration e↦3e²−2e³ squares the idempotence error and terminates over the nilpotent ideal. Then We is free of rank p over the thickening by direct-summand freeness over a local ring. Left multiplication W→End_C(We) on the thickening is an isomorphism by reduction modulo 𝔪 and equal free ranks. Hence finite W-modules with commuting A-action, supported on the chosen thickening, correspond to C-modules with commuting A-action, with ordinary A-module replaced by its p-fold sum. A common finite set of thickenings works for fixed X by finiteness, or by bounding the dimensions and hence degrees and exponents of central primary factors. The commuting pairs on X/p describe precisely the C-modules on X/p. The groupoid masses agree by this equivalence. Applying the same Burnside formula without a character finishes the assertion.

Writing Z_A(z;ψ) for the full unsigned-or-signed series, with z tracking just ordinary projective multiplicity, this gives

    Z_A(z;ψ)=Z_A(z^p;1).

The same follows for the nilpotent condition by primary decomposition of x. Indeed over each finite extension every primary part for an irreducible polynomial of degree d is a nilpotent pair over the degree-d extension with semisimple scalar added. The latter is obtained by lifting the field in the primary algebra, or by the commuting semisimple-nilpotent decomposition over a perfect field. Projectivity over the extended A follows by separability from projectivity over A. The semisimple part has trace zero, by scalar extension and the primitive-idempotent condition, and the nilpotent part has the corresponding field trace. Distinct primary summands have multiplicative weights. If equality for the two nilpotent series first failed at a nonzero least total multiplicity n (across all finite extensions), all primary factors of degrees ≥2 would already agree in total multiplicity n by induction. The factors of degree one are identical copies indexed by k, so the equality for the full series forces the degree n difference times |k| to be zero, a contradiction.

After removing external nilpotent blocks the precise relation is therefore

    Z_A^red(z;ψ)=Z_A^red(z^p;1) ∏_{i=1}^n ∏_{r≥1,p∤r} ∏_{s≥0}(1−q^{-s}z_i^r).

Equivalently the absolute-indecomposable signed counts with projective grading on all pairs equal the unsigned counts in degree α/p and are zero away from p-divisible degrees, by logarithmic inversion across finite extensions. For pairs with external indecomposables removed, subtract the one external label on each projective coordinate axis of positive length prime to p.

## Square-zero pairs and a framed commutator equation

Restrict to x²=0 and remove all external summands. The image M is projective-free, u=0, and the orbit space above is that of δ∈D E for E=stableEnd_A M under the coadjoint action. The trace is δ(1). Its transfer has image the projective-free part of G M, and the transferred coadjoint functional corresponds by stable equivalence. This follows directly from the affine construction and the cyclic trace transfer, since the removed projective summands contribute nothing to the stable pairing. Both multiplicities α,β are calculated by the same rule, for R a simple in S or a transported simple in T,

    d_R(M,δ)=dim stableHom(M,R)
                + dim {i∈stableHom(R,M): δ(i·stableHom(M,R))=0}.

Indeed dim stableHom(M,R) is the cover multiplicity when R is an ordinary simple, and the second term is the socle multiplicity of the kernel by the perfect pairing.

For nonnegative integer framings λ_R and U=⊕ R^{λ_R}, the weighted contribution of all such pairs with fixed M, at joint multiplicity parameters q^{λ_R}, is exactly

     # {c,z∈E, i:U→M, j:M→U in the stable category : [c,z]+ij=1_M} / |E^×|.

To prove this let V=stableHom(U,M), W=stableHom(M,U). The degree weight equals |W| times the number of i∈V such that δ(iW)=0. Burnside gives q-weights by imposing in addition δ([c,E])=0. For fixed i,c summing ψ(δ(1)) over these δ yields either zero or |E|/|[c,E]+iW|, according as 1 is outside or inside [c,E]+iW. Multiplication by |W| gives precisely the number of lifts (z,j).

In dimensions below p this expression factors along the ordinary indecomposable summands of U, provided these have split residue field. First it is zero unless M belongs to add U by the same matrix trace argument. Put R₀=stableEnd(U⊕M) and filter by radical powers. For a label a let m_a,u_a be its multiplicities in M,U. The reduced equations are independent commutator equations on k^{m_a} with framing k^{u_a}. In each, no proper invariant subspace for c_a,z_a contains im i_a, since on the quotient 1 would be a commutator. To lift across a radical layer, each direction from label b to label a carries a copy of the matrix differential on four independent variables

    (C,Z,I,J) ↦ C z_b−z_a C + c_a Z−Z c_b + I j_b + i_a J.

This is onto. Its transpose kernel consists of H:k^{m_a}→k^{m_b} intertwining the two c,z pairs and with H i_a=0 and j_b H=0. Since ker H is invariant and contains im i_a, H=0. The radical layer decomposition into such matrix copies follows from the simple bimodules over the split semisimple quotient of R₀. Thus every reduced solution lifts at every step, with fiber size the domain size divided by the range size. The End(M) radical contributions cancel after division by |E^×|. If D_a is the count divided by |GL_{m_a}| for the ordinary matrix equation with framing u_a, the resulting expression is

    q^{dim V+dim W−2∑_a m_a u_a} · ∏_a D_a.

Since V,W depend linearly on the framings, interpolation at infinitely many q-powers shows a separation of the joint multiplicity polynomial into factors for individual simple labels times monomials from their Hom dimensions. In particular the separate rank information in the two coordinate specializations of the square-zero series does not force equality.

## Ordinary coadjoint calculation for all nilpotent lengths

Let an A pair be reduced fully (no external summands). Write α for its projective multiplicities and β° for the projective multiplicities of its G-transfer after removing only the length-one external summands. Assume split A and B, no simple projective, and simple systems S={S_i}, T={F L_j} projective-free and disjoint on the A side. Write G also for the matrix taking A-projectives to B-projectives. Let R_{kj} be the multiplicity of the k-th projective in P L_j, with GF=1⊕P. The matrix R is symmetric by the two adjunctions. Put

    V_{ij}=dim Hom_A(S_i,T_j)+dim Hom_A(T_j,S_i).
    K(z,t)=∑_{m≥0} t^m ∑_{[D]⊂Mat_m(k)} ψ(tr D) z^{m+corank D}/f(D),

where [D] denotes ordinary conjugacy classes and f(D) uses the endomorphism ring of the one-operator vector space. With c_X=ψ(t_X x)/f(X,x) the identity is

    ∑_{fully reduced pairs} c_X z^α w^{β°}
      = ∏_i K(z_i,w^{V_{i,*}}) ∏_j K(w_j,z^{V_{*,j}} w^{2R e_j})
          · ∏_{i,r≥2,s≥0}(1−q^{-s} z_i^r w^{r G e_i}).

Here w^{V_{i,*}} uses the i-th row as exponent vector. It suffices to work coefficientwise in total degrees with p large, for instance whenever both underlying projective dimensions are below p. The reversed identity, marking the B degree β and the A degree α° after deleting just the length-one summands, uses the same V. The 2R corrections disappear on the T factors and are replaced by 2Q corrections on the S factors.

For the proof first allow all A pairs with no (P′,0) summand. Fix the isomorphism class of M=im x, without fixing u=x|_M. Then the parameter of minimal lifts is

    Hom_A(M,P_M)/[proj](M,Ω M) ≅ D End_A M,

with p:P_M→M a projective cover and δ(b)=t_{P_M}(a b p). This is the ordinary duality argument used above before restricting the lift a to land in Ω M: precomposing by p embeds End_A M in Hom(P_M,M), and the annihilator is exactly [proj](M,Ω M). The functional determines u=p a since the ambiguity lands in the kernel of p. The action of Aut_A M is coadjoint by cyclicity. Its Lie stabilizer is the endomorphism image of (X,x), by the preceding lifting proof, now without needing to impose separately that c commutes with u. Indeed coadjoint stabilization by c says that ĉ a−a c lies in the ambiguity space, which already forces commutation after composing with p. The trace is δ(1).

For each A-simple S_i the degree α_i is

    dim Hom_A(M,S_i) + dim {i:S_i→M : δ(i·Hom_A(M,S_i))=0}.

This follows from the projective cover property and the ordinary trace duality with a projective argument. The same formula with T_j in place of S_i gives β°_j. Indeed after transfer and choice of projected cover, the functional on End_B G M evaluates b as t_{G P_M}(G a·b·G p) by the block projection formula for the trace. It is δ(ε_A F b η_A) by the symmetric transfer identity and naturality. For b=i j via a B-simple the operator ε_A F b η_A is the product of the two adjoints through T_j. These vary independently over all such products.

For fixed c∈End_A M in Burnside's sum, if M has a projective summand then the additive character sum vanishes. Write M=P′⊕M₀ with P′ projective and M₀ projective-free. Vary δ by a functional from the matrix top of one projective label of End M. The equations involving factorizations through S and T are unchanged since none of their labels is projective. This variation is represented by adding a socle map on the corresponding projective block of P_M, and therefore also preserves nilpotence of u: in End M the addition is radical. Choose it via a matrix commuting with the corresponding top block of c and having nonzero trace, possible by taking the identity for multiplicity below p. Then the coadjoint stabilizer condition for c is preserved and the character sum is zero.

If M is projective-free, u factors through projectives and hence is automatically nilpotent. Thus the preceding framed commutator argument applies verbatim in the ordinary module category, with E=End_A M. It kills all labels outside add(S,T), and yields the same product of ordinary one-label coadjoint counts K times the cross monomials. The split multiplicity multiplicative identities follow by interpolation at q-powers of the framings. The S-to-S Hom dimensions are Kronecker deltas, the S-to-T plus T-to-S dimensions give V, and the T-to-T dimensions are δ_{jk}+R_{jk} by adjunction. This gives the two K-products. Finally, discarding the remaining A external pairs amounts to multiplying by the last product since G transports a length-r block on P_i to the same length on G P_i. This proves the identity.

In particular, before the last removal the expression is exactly what the square-zero computation gives at these same markings, since on a projective-free image M in add(S,T) the transfer has projective image part of multiplicity R b for the vector b of T multiplicities. Its length-two ambient contribution is 2 R b. Cancellations among higher-nilpotent pairs are not seen at these markings.

One can mark also the top types on both sides before transfer removal beyond length one as far as the projective-M cancellation is concerned. A socle variation on the projective block of M changes u without changing its top projective-block action. After G it has radical image in the projective block since G sends simple modules to projective-free modules. The top power-ranks on both sides, for powers ≥1, depend on the induced maps between projective parts of M and G M, because compositions through projective-free objects vanish on projective tops, and im x^k=im u^{k−1}. The degree data therefore remain fixed in this cancellation.

## The full two-sided Jordan grading separates into pure rays

This strengthens the preceding one-sided statement and exhibits a precise obstruction to counting by this character. Keep the disjoint hypotheses and suppose G sends A-simples to projective-free B-modules as well. Mark the multiplicities of the length-r top blocks after full removal of externals on both sides by z_{i,r},w_{j,r}. Write w_r^{V_{i,*}}=∏_j w_{j,r}^{V_{ij}} and analogously z_r^{V_{*,j}}. For both underlying projectives of dimension below p, the sum of ψ(t_X x) over absolutely indecomposable nonexternal pairs of fixed joint type is the corresponding coefficient of

    ∑_{r≥1,a≥1} [
         ∑_i (z_{i,r}^{a+1}−z_{i,r}^a) (w_r^{V_{i,*}})^a
        +∑_j (w_{j,r}^{a+1}−w_{j,r}^a) (z_r^{V_{*,j}})^a ].

The formulas below are coefficientwise. A term extending beyond the stated bound need not be assigned its indicated value. In particular a telescoping specialization w=1 leaves exactly the negative coordinate letters z_{i,r}, and the other specialization z=1 leaves exactly the negative coordinate letters w_{j,r}. A common truncation can retain boundary terms. Independent telescoping does not compare n and m.

First, mark also the projective-free isomorphism class of M=im x, its multiplicities recorded by Krull–Schmidt variables. One may use multiplicities on geometric labels for this marking. The joint support proved above applies unchanged: fixing M imposes no further linear conditions on a. Thus in the weighted series all coefficients with any geometric M label outside add(A,S,T) vanish in the stated range. The same holds for the logarithm, because the permitted support is closed under sums. The absolute-indecomposable version follows using the scalar-extension formula for the logarithm inductively on total multiplicity, since the same support statement holds over every finite extension. When marking geometric labels constant on conjugates one can use just their total outside add(A,S,T), avoiding individual orbit variables. Thus in the absolute-indecomposable sum it suffices to consider M∈add(A,S,T).

Suppose first that M has positive multiplicity h of an A-simple L=S_i. In the ordinary coadjoint description fix M and let τ:E=End M→k be the matrix trace on this simple-label factor. Translation δ↦δ+λτ, λ∈k, preserves the coadjoint stabilizer algebra, since τ vanishes on commutators. It preserves u since τ annihilates maps through projectives. Explicitly if the difference in lift is a′, then t_P(a′ p b p)=0 for every b:M→P, forcing p a′=0 by ordinary trace duality. Hence nilpotence, higher external summands on both sides, and all projective-image ranks in positive powers are unchanged. The transfer degree after deleting length-one blocks is unchanged because τ annihilates all composites through T, and all A degree entries except the one for L are similarly unchanged. The resulting translations act on isomorphism classes, as τ is invariant under conjugation. They preserve absolute indecomposability of minimal lifts, since the stabilizer algebra is fixed and is the endomorphism algebra modulo a radical ideal, also over an algebraic closure.

The only varying rank is the rank of a matrix pencil on U=Hom(L,M), W=Hom(M,L):

    D_λ: U→W*,     (D_λ i)(r)=δ(i r)+λ r i,     D_λ=D+λD₀.

If a finite regular block occurs in the Kronecker decomposition over an algebraic closure, then the pair decomposes unless the entire M is a sum of copies of L. Indeed let U₁,W₁* be this summand and U₂,W₂* its complement, with D₀:U₁→W₁* an isomorphism. Choose a basis I₁,…,I_l of U₁ and the dual basis R₁,…,R_l in W annihilating W₂*, dual to D₀ I_j. Thus R_i I_j=δ_{ij}. If C is the matrix of D:U₁→W₁* in the chosen bases, one has

    δ(I_j r)=∑_l C_{lj} r I_l,           δ(i R_l)=∑_j C_{lj} R_j i.

The first identity uses the expansion in D₀ I_l. The second uses that both D and D₀ map U₂ into W₂*. It follows that e=∑ I_j R_j is an idempotent in the coadjoint stabilizer: for every b∈E,

    δ(e b)=∑_{l,j} C_{lj} R_j b I_l=δ(b e).

It is nonzero with image L^l, so unless e is the identity the pair is not absolutely indecomposable. Thus whenever M is not a sum of copies of L, absolute indecomposability ensures no finite regular block. The remaining Kronecker blocks all have constant rank at all finite λ. This argument can use the decomposition over the algebraic closure even though the subsequent sums are rational.

Consequently for all absolutely indecomposable pairs with h>0 and M not a sum of copies of L, translation preserves the entire joint type. Since the trace changes by λ h with 0<h<p, the character sum cancels. If M has no ordinary simple summand but contains some transported T_j, the same argument on the B side applies to its transferred image N=im y, whose projective-free part is the stable image of M. This is true since the image of any external Jordan summand is projective. Thus the only primitive surviving possibilities (those with M not projective) are either M=S_i^a or N=L_j^a.

For M=S_i^a one has u=0, δ an ordinary a×a matrix D, and absolute indecomposability is precisely that of D up to conjugacy. Such a D is one Jordan block with eigenvalue λ∈k. The trace equals aλ, the A-degree equals a+1 for λ=0 and a otherwise, and the B degree equals a V_{i,*} since the B-socle pairing vanishes and G S_i is projective-free. Both tops have zero induced operator, because im x and im y are projective-free. Summing over λ gives the first displayed term for r=1. The calculation for N=L_j^a gives the other one.

Finally the minimal lift of a projective pair (M,u) is unique, since stableHom(M,ΩM)=0. It is (M⊕I(ker u),x) with x the column (u,j) followed by the projection, in the conventions above. The process is inverse to taking the image pair among nonexternal pairs whose image is projective. It preserves absolute indecomposability and trace. It increases each top Jordan length by one: positive powers of x have projective-image ranks equal to the previous top ranks of u and the extra ambient rank is the number of top Jordan blocks of u, since I(ker u) has precisely those multiplicities. The process commutes with transfer after removing externals, because taking images does and external lengths decrease by one. Iteration therefore produces all the r>1 terms and no others.

The corresponding weighted joint Euler series is obtained by replacing each signed term v−u in the displayed formula by ∏_{s≥0}(1−q^{-s}u)/(1−q^{-s}v). In particular the directional ambiguity of the square-zero rays persists for the full top Jordan grading, with independent terms at every length.
