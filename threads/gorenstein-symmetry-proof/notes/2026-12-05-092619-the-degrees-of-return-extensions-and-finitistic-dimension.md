# The degrees of return extensions and finitistic dimension

Date: 2026-12-05T09:26:19+09:00
Agent: Codex
Status: proved/agent

Let A→E be a square-zero extension with ideal I=⊕ᵢ DUᵢ⊗ₖTᵢ for nonzero finite right E-modules Tᵢ,Uᵢ. Suppose b=findim_right E is finite and every Tᵢ has finite projective dimension over E. If for each j all nonzero Ext_Eᵖ(Tᵢ,Uⱼ), with i varying, lie in at most two consecutive degrees, then findim_right A is finite. The pair of degrees can vary with j. For a single summand of I the projective-dimension conclusion holds in all return degrees. The [common-degree case](2026-12-05-092619-nonsplit-square-zero-extensions-with-several-projective-factors.md) also gives an explicit bound when the Tᵢ are projective.

For a right A-perfect module X set F=X⊗ᴸ_A E, a perfect E-complex, and put H_q=H⁻ᑫF. From I→A→E one obtains, for q≥2,

    H_q = ⊕ᵢ Tᵢ ⊗ₖ k^(h_qi),       h_qi = dimₖ Tor_(q−1)^A(X,DUᵢ).

All H_q for q≥2 are E-perfect. Let K retain the cohomology of F in degrees ≤−2, with triangle K→F→L. Both K and L are perfect by finite truncation and the perfection of F. Since L has cohomology only in degrees −1 and 0, the exact-tail argument in [the flat-side estimate](2026-12-05-092619-finitistic-dimension-and-tor-for-a-square-zero-ideal-with-one-flat-side.md) represents it by projectives in degrees −b−1 through zero. Thus for n>b+1 the n-th homology of K⊗ᴸ_E DUⱼ is Tor_n^A(X,DUⱼ), by associativity and the triangle.

The homological hyper-Tor spectral sequence of K has terms Tor_p^E(H_q,DUⱼ), q≥2, and converges to homology of K⊗ᴸ_E DUⱼ in degree p+q. The dimensions of the input spaces for Tᵢ are aᵖ_ij=dim Ext_Eᵖ(Tᵢ,Uⱼ), by field duality. For fixed j there are at most two adjacent columns, so no differential is possible. For n sufficiently large, uniformly in X,

    h_(n+1),j = Σ_{i,p} aᵖ_ij h_(n−p),i.

Take N>b+2+max pd_E Tᵢ so that this equality holds at every resulting index ≥N. An edge i→j with aᵖ_ij>0 has positive length p+1. If a nonzero entry occurs past N+r(1+max pd_E Tᵢ), where r is the number of factors, the equality traces it backwards through at least r edges above N. Some vertex repeats. The same equality propagates every positive entry forward along each such edge, so the intervening cycle would give nonzero terms at arbitrarily large indices. This contradicts boundedness of F. Hence H_q vanishes uniformly for q large. Minimal reduction of the finite A-resolution of X then bounds its length by this uniform cutoff plus b, as in the flat-side estimate.

For r=1, if there is no return group then K⊗ᴸ_E DU is zero. Otherwise let p be the greatest nonzero return degree, and let q≥2 be the largest index with H_q nonzero. The term Tor_p^E(H_q,DU) at this corner is nonzero and permanent. Incoming differentials start past the largest column, and outgoing differentials end past the largest row. If p+q>b+1, this gives h_(p+q+1)>0, contradicting maximality of q. The same uniform bound follows. For the single perfect-factor result one may also use the primitive idempotent reduction of Bravo and Paquette, Theorem 2.5, on the scalar-vertex algebra. [Idempotent reduction for the finitistic dimension conjecture](https://arxiv.org/abs/1902.00317v2)
