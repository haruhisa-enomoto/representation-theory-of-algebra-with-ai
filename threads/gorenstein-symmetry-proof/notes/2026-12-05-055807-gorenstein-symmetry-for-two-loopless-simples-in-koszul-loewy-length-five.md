# The two-vertex Koszul case in Loewy length five

Date: 2026-12-05T05:58:07+09:00
Agent: length_five
Status: proved/agent. Independent audit deferred. Owner check pending.

Every split basic path-length Koszul algebra A on two vertices without loops, with J⁵=0, satisfies Gorenstein symmetry over its ground field. No restriction is made on the finite regular dimension. We give ordinary graded Cartan obstructions first and then use Koszul duality.

Assume id(_A A) is finite and positive. If J⁴=0 the previous radical-fourth-power theorem applies. Strong connectivity and the unique left socle vertex e can therefore be assumed. Put f=1−e. Since fJ⁴=0 the graded Cartan matrix, with rows the right projectives and the entries their vertex Hilbert series, is

    H(t) = [1+r t²+w t⁴    a t+u t³]
           [b t+v t³         1+s t² ].

Here a,b count arrows in the two directions. Every quartic product is a return at e, and a surviving quartic forces w,u,v,r,s>0. The elementary path counts give r,s≤ab. Put z=t² and d(z)=det H(t), with constant coefficient 1 and highest possible coefficient [z³]d=ws−uv. Finite projective dimension of the right injectives gives a Laurent polynomial matrix K(t)=H(t⁻¹)ᵀH(t)⁻¹, recording their graded projective Euler rows. Indeed the regular dual has its natural grading, and the minimal graded projective resolutions of its summands recover the ordinary ones when the grading is forgotten. The determinant of K is a unit in ℤ[t,t⁻¹], since det K(t) det K(t⁻¹)=1. Thus the leading coefficient of d is ±1 and d is reciprocal up to that sign.

## The determinant of degree three

If ws−uv≠0, compare the possible orders of K at zero and infinity in its displayed formula. At zero H(t)⁻¹=1+O(t), and its off-diagonal entries vanish to first order. The orders of K there are at least −4,−3,−3,−2 in its four entries in row order. At infinity the degrees of the four entries of H(t)⁻¹ are at most −4,−3,−3,−2, respectively, by the adjugate formula and degree six of the determinant. Multiplying by H(t⁻¹)ᵀ on the left retains the same bounds. Each entry of K is therefore a single Laurent monomial or zero. Reading its coefficient at zero gives

    K(t) = [w t⁻⁴     (v−aw) t⁻³]
           [u t⁻³      (s−au) t⁻²].

Write B=v−aw and D=s−au. From KH=H(t⁻¹)ᵀ one obtains

    w²+Bv=1,     u²+Ds=1,    uw+Dv=0,
    wu+Bs=b,     ur+Db=a.

In particular the pairs (w,v) and (u,s) are primitive, since w²+v²−awv=u²+s²−aus=1. The third identity gives (v,w)=(u,au−s), using positivity and primitivity of (u,au−s). Hence ws−uv=−1, the fourth identity gives b=wu+(u−aw)s=a(u²−ws)=a, and the fifth gives r=a(w+1)/u. In particular

    a=b,   u=v,    s+w=au,    ws−uv=−1,    ur=a(w+1).

This part is valid without Koszulity for path-length graded A under the same one-sided finiteness assumption.

## Determinants of smaller degree

Assume A Koszul and let Γ=A^!, a standard graded algebra with two perfect simple augmentations and maximal simple projective dimension four. In path conventions the inverse Hilbert matrix of Γ is P(t)=H(−t), up to transpose. This transpose interchanges a with b and u with v and fixes the diagonal matrices, so every use below is unchanged. In particular (H_Γ)ₑₑ=(1+sz)/d(z).

If d is constant, has degree one, or has degree two with leading coefficient −1, reciprocity gives d=1, d=1±z, or d=1−z², respectively. The adjugate therefore gives a uniform bound on all homogeneous dimensions of Γ. Its Gelfand–Kirillov dimension is at most one. Proof claim 20 excludes asymmetry for such a finite-dimensional Koszul dual A.

If d has degree two with leading coefficient +1, use the same order comparison at zero and infinity for the (1,1)-entry. The explicit inverse by adjugation gives

    K₁₁=w t⁻⁴+(s−bv)t⁻²,         [t⁻³] K₁₂=v−aw.

Indeed at infinity the contribution from H(t)⁻¹₁₁ to K₁₁ is s t⁻² and the contribution from H(t⁻¹)ᵀ₁₂H(t)⁻¹₂₁ is −bv t⁻². The low terms are obtained by H(t)⁻¹=1+O(t). The coefficient of t⁻² in (KH)₁₁=H(t⁻¹)₁₁ thus gives wr+s−ab w=r. Equivalently s=ab+(w−1)(ab−r), so s=ab by r,s≤ab. Now d(z)=1+rz+z². The z² coefficient of the series (1+sz)/(1+rz+z²) equals −r(s−r)−1<0, contrary to the Hilbert series of Γ. This excludes the case.

## The pure regular dual at f

In the surviving case of degree three we claim that no nonzero finite-dimensional graded Γ-module on either side has projective dimension at most two. For a right module M let h be its highest internal degree. As the left simple augmentations have linear resolutions, Tor_i^Γ(M,k²) has no internal weight greater than h+i. Therefore if pd M≤2, all coefficients of H_M(t)P(t) above degree h+2 are zero and all coefficients in degree h+2 are nonnegative: only the positive second projective term can contribute there. Here H_M is its row Hilbert vector. The same fact holds for left modules using columns.

If M_e is nonzero in weight h the e-column has a positive coefficient of weight h+4, supplied by its quartic term. Otherwise M_f is nonzero in weight h and its term −v t³ in that column gives a negative coefficient of weight h+3 unless M_e reaches weight h−1. Denote by c_f,c_e>0 the dimensions at these respective top weights h and h−1. Vanishing in degree h+3 gives w c_e=v c_f. In the f-column the coefficient at h+2 is s c_f−u c_e=(ws−uv)c_f/w<0. This is impossible. The same argument for columns exchanges u and v, both nonzero, and uses the same determinant. This proves the claim.

Over Γ, the simple S_f has projective dimension three, on either side, since the dual has surviving cubic paths starting and ending at f but every quartic starts and ends at e. Consider the regular dual Y=RHom_Γ(S_f,Γ) on the side corresponding to id(_A A) in the Koszul-duality identification of proof claim 19. This is a nonzero complex with finite-dimensional total cohomology concentrated in degrees zero through three. Nonvanishing follows also by perfect biduality. Let q be its bottom nonzero cohomological degree. In the bidual spectral sequence for S_f, the terms Ext³(H^qY,Γ) and Ext⁴(H^qY,Γ) both survive. No differential enters the bottom cohomology row and a differential out of these columns would exceed the simple projective dimension bound four, which bounds the projective dimensions of all finite graded modules. If q<3, both total degrees 3−q and 4−q are positive and hence absent in the bidual S_f. Both Ext groups then vanish. A finite graded module has nonzero regular Ext in its last projective degree by the radical image in its dual minimal projective resolution. Thus pd H^qY≤2, contradicting the preceding paragraph. Consequently Y is concentrated in cohomological degree three.

Finally, graded Koszul duality as in the previous length-four note identifies the projective Euler shifts of the right A-injective I_f with the internal weights in the Euler series of this regular dual (the Koszul signs independently change coefficient signs). One can see the row convention explicitly: in the dual Ext convention of that note the Euler matrix is P(t)⁻¹P(t⁻¹)ᵀ; taking P(t)=H(−t)ᵀ puts this matrix equal to K(−t)ᵀ. The scalar path dimensions transpose because right A-projective classes are rows whereas the dual regular Ext is tabulated by columns. Equivalently one can use the bidegree refinement of Ext_A^n(I_f,T_j)=⊕_{q+w=n} H^q(RHom_Γ(S_f,P_j))_w. With a single cohomological degree q=3 there is no Euler cancellation at any weight. The f-row of K, computed above, has weights −3 and −2 only, while their actual ordinary A-projective degrees are 3−3=0 and 3−2=1. Thus pd I_f≤1. Proof claim 38 requires two distinct primitive right injectives of projective dimension at least two in any asymmetry. This contradiction proves the assertion. The opposite orientation follows by applying the result to Aᵒᵖ.
