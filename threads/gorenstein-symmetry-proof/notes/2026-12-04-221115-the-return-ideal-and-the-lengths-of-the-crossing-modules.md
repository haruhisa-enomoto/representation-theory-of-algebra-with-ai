# Return products of greater Loewy length at one deleted vertex

Date: 2026-12-04T22:11:15+09:00
Agent: Codex subagent cubic_rows
Status: proved/agent

We retain B,C,e,f,X,Y and the split conventions of [the Frobenius-socle proof](2026-12-04-220335-a-local-frobenius-complement-with-socle-valued-return.md). The deleted corner D is split local of dimension h≥2, and K=XY is now any nonzero ideal in rad D. Write r_i for the dimension of Q_i, the image of Y_i→Hom_D(X_i,D) under multiplication. All modules on which Hom_D is evaluated in its first argument are left D-modules.

If X, as a left D-module, is the direct sum of a free module and a module annihilated by K, then B is symmetric in its regular injective dimensions. Here D need not be Frobenius and K need not be in the socle.

There is a different case allowing K to act on nonfree summands of X. Suppose D=k[ε]/(ε^h), K=ε^(h−g)D has length g, and all Q_i are free over D/(ε^g); zero is allowed. A failure then requires h to divide g². In particular the case h=3, g=2 is excluded under this assumption even if ε acts nontrivially on length-two summands of X. A possible failure must have at least one Q_i with a simple direct summand, and a length-two direct summand in some X_j. The separate calculation at the end gives the additional term when both lengths occur among the pairing images.

## A product of two dimension vectors

In a failure all the parts of the preceding proof up to the evaluation rank computation remain valid. In particular RHom_B(C,B)=L, y:L_s→L_q is an isomorphism and z L_q=0. The image J of L in C is concentrated in row t and does not contain e_t. In the deletion proof the inclusion X_t⊆KX_t⊆rad(D)X_t suffices. Thus M'=Cartan(C/J) is one of the same three triangular matrices of determinant one, and the generic core vector d₀=(1,1,0,0)ᵗ is outside the rational Cartan row space.

For each i,j let A_ij be the dimension of the image of e_i I e_j→Hom_D(X_i,fB e_j) by multiplication. Its kernel is e_i(I∩L)e_j. Suppose there are integers b_i≥0, a_j≥0 and g≥1 such that

    A_ij=b_i a_j (i old, j old or f),        a_f=g.

Write γ=b_q−b_s. At the deleted column r_i=g b_i; balance on L∩I gives

    p_q−p_s=d₀ᵗ+γ(a_s,a_q,a_t,g).

As before n_i=dim e_t(YX)e_i, c_i=dim X_i, l_j=dim e_s L e_j=dim e_q L e_j, w_j=dim e_t L e_j, ν_j=χ_B(S_f,B e_j), and y_t=dim Y_t. The s,q difference of Y is now gγ. Evaluating the Euler functional of B on Be_i and Bf exactly as in the preceding proof gives

    M'_{ij}+b_i a_j = n_i w_j + γ a_i(l_j−w_j)+c_i ν_j,
    g b_i           = n_i w_f + γ a_i(l_f−w_f)+c_i ν_f,
    c_j             = y_t w_j + gγ(l_j−w_j)+hν_j,
    h               = y_t w_f + gγ(l_f−w_f)+hν_f.

In particular M'=TR with T=[n,γ a,c] and row matrix R having rows

    w−(w_f/g)a,      l−w−((l_f−w_f)/g)a,       ν−(ν_f/g)a.

All rows here are indexed by the three old labels. The rational correction to the integral matrix with rows w,l−w,ν has rank at most one. Multilinearity of the determinant therefore gives g det R∈Z, irrespective of the size of the other coefficients. As det M'=1, this shows det T is a nonzero integer divisor of g and γ≠0.

Put v=c−(h/g)a. The last two displayed Euler identities give vᵗ as the linear combination of the three rows of R with coefficients (y_t,gγ,h). Multiplying by M'⁻¹T yields

    vᵗM'⁻¹a=g,        vᵗM'⁻¹c=h,        vᵗM'⁻¹v=0.

If v is nonnegative, the three explicit quadratic forms for M' in the preceding proof give v=k(1,1,0)ᵗ for a positive rational k. The deleted projective row is p_f=(h/g)(a_s,a_q,a_t,g)+(v_s,v_q,v_t,0). Since d₀ is outside the rational Cartan row space, subtracting (gγ/h)p_f from p_q−p_s forces gγk=h. Furthermore

    det T = γ det[n,a,v]=(h/g) det[n,a,(1,1,0)ᵗ].

The last determinant is a nonzero integer. Since g/det T is an integer, h divides g². These deductions need both the primitive Euler equations and the regular-perpendicular cone.

For the first asserted class, decompose each X_j=D^(a_j)⊕T_j with K T_j=0. This decomposition exists for each primitive component under the assumption on X, by Krull–Schmidt for finite modules over the local D. Each functional in Q_i has image in K, so all its evaluations on T_j vanish. Its evaluation on each free summand contributes exactly the dimension of Q_i. Thus A_ij=r_i a_j with a_f=1. Also v_j=c_j−ha_j=dim T_j≥0. The divisibility with g=1 contradicts h≥2.

For the second asserted class, let b_i be the rank of Q_i over D/(ε^g) and a_j=dim ε^(h−g) X_j. In a cyclic summand of X_j of length p, the evaluation image consists exactly of the functions in Q_i reduced modulo ε^p. Its dimension is dim ε^(h−p)Q_i because a D-valued function takes values in ε^pD precisely when ε^(h−p) kills it. This is b_i max(0,p+g−h). The same maximum is the rank of ε^(h−g) on that summand. Independent choices in the distinct summands give A_ij=b_i a_j and a_f=g. The contribution to v_j from a summand of length p is p−(h/g) max(0,p+g−h), which is nonnegative for p≤h and vanishes only at p=h. The divisibility applies, and v_t=0 also requires X_t to be free.

## The two lengths in the first mixed return

Let g=2, and write Q_i≅k^(s_i)⊕(D/ε²)^(b_i). Let a_j and b'_j be the multiplicities of summands of lengths h and h−1, respectively, in X_j. The cyclic reduction just used gives, with r_i=s_i+2b_i,

    A_ij = r_i a_j + b_i b'_j.

A shorter summand in X_j receives zero evaluation. At the f column a_f=1 and b'_f=0. Write ρ=r_q−r_s and α=b_q−b_s. The Cartan row correction becomes ρa+αb' on old labels. In the three Euler identities the role of M' in the factorization is now played by

    M''=M'+b (b')ᵗ = [n,ρa+αb',c] R,

where R has rows w−w_f a, l−w−(l_f−w_f)a, ν−ν_f a. Put v=c−ha≥0. As before vᵗ is the combination of these rows with coefficients y_t,ρ,h. Even if M'' is singular the adjugate identity gives

    vᵗ adj(M'') (ρa+αb') = ρ det M'',
    vᵗ adj(M'') c        = h det M'',
    ρ vᵗ adj(M'') v      = h α vᵗ adj(M'') b'.

Indeed R adj(TR) T=det(TR)·1 for any square T,R. These formulas retain the two distinct contributions of a genuinely mixed pairing image. They do not imply the isotropy of v for M' in general. This leaves the case where K acts on length h−1 summands of X and the images Q_i include length-one as well as length-two summands open here.

## A determinant with every return length

Continue with D=k[ε]/(ε^h). Let β_ip and μ_jq be the multiplicities of the cyclic summands of lengths p in Q_i and q in X_j. The cyclic reduction calculation gives

    A_ij = Σ_(p,q) β_ip μ_jq max(0,p+q−h).

Write r_i=dim Q_i, c_j=dim X_j and let β,μ in the next display contain only lengths 1,…,h−1. The constant h-dimensional summands give zero in the difference

    A−rcᵗ/h=−β K μᵗ,       K_pq=pq/h−max(0,p+q−h).

In fact K_pq is the (p,h−q) entry of the inverse Cartan matrix of the Dynkin diagram A_(h−1), as follows at once from its elementary formula min(i,j)−ij/h. Write Δ=(−1,1,0)ᵗ, δ=AᵗΔ and ρ=Δᵗr. The ordinary Euler calculations before factoring A are

    M'+A=n wᵗ+δ(l−w)ᵗ+cνᵗ,          r=n w_f+δ(l_f−w_f)+cν_f,
    c=y_t w+ρ(l−w)+hν,               h=y_t w_f+ρ(l_f−w_f)+hν_f.

Subtract the second equation times cᵗ/h from the first. In the resulting outer-product expression the coefficient of c is a linear combination of the other two target rows by the last two equations. This proves

    rank(M'−β K μᵗ)≤2,              det(1−K μᵗ M'⁻¹ β)=0.

The second follows from Sylvester's determinant identity and det M'=1. Neither bound assumes invertibility of the perturbed matrix M'' above. These are exact constraints on the full Loewy profiles over a fixed deleted ring. No realization of the genuinely mixed case is claimed.
