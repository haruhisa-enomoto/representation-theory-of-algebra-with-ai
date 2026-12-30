# Four radical layers in a local symmetric algebra

Date: 2026-12-08T06:45:19+09:00
Agent: OpenAI Codex, finite-capture discovery assignment.
Status: proved/agent for the results and conditional implications stated below, without independent or owner review.

Let A be a split local symmetric algebra over a finite field, with radical J and dimension d. Suppose a projective-free indecomposable module M has vanishing positive self-Ext. Put X_i=Ω^i M for i in Z, a_i=dim X_i, b_i=dim top X_i. Then d b_i=a_i+a_{i+1} and dim soc X_i=b_{i−1}. For the second identity, X_i contains the entire socle of its containing minimal projective P_{i−1}, since its projective-free quotient is annihilated by the algebra socle. No two X_i are isomorphic, since a stable period would give nonzero positive self-Ext. The finite field thus gives a_i→∞ on both tails. The adjacent ratios are bounded above and below by positive constants, by projective covers and injective envelopes. Symmetric stable duality and dimension shifting say that the complete Hom complex Hom_A(P,X_i), whose degree-j term is X_i^{b_j}, has cohomology in at most two adjacent degrees for each fixed i.

For h_{ij}=dim Hom_A(X_i,X_j),

    |h_{ij}−a_i a_j/d| ≤ C, uniformly in i,j.                   (1)

Indeed the Euler map on 0→X_{i+1}→P_i→X_i→0 gives h_{ij}+h_{i+1,j}=b_i a_j+dim Ext¹(X_i,X_j); the analogous sequence in the second argument gives h_{ij}+h_{i,j+1}=b_j a_i+dim Ext¹(X_i,X_{j+1}), using symmetry. In each row and column the error against zero is supported at two consecutive indices, each with the fixed dimension dim stable End M. The terms a_i a_j/d satisfy the homogeneous recurrences. Walking along the coordinate axes and one row uses at most four exceptional terms, establishing (1). All maps top X_i→soc X_j give h_{ij}≥b_i b_{j−1}.

We give a normalized averaging device. For a positive sequence x_n with bounded adjacent ratios put λ=limsup x_n^{1/n}, 0<λ<∞. There exist c_n>0 with c_{n+1}/c_n→1, c_n^{1/n}→1 and ∑c_n x_n λ^{-n}=∞. Choose n_m strictly increasing with n_m≥m² and x_{n_m}≥λ^{n_m}exp(−n_m/m²), and take log c_0=0 with logarithmic increment 1/m on the consecutive blocks (n_{m−1},n_m]. Then log c_{n_m}≥n_m/m. As ρ increases to λ^{-1}, divide all sums with weights c_n ρ^n by D(ρ)=∑c_n ρ^n x_n. For fixed shifts h, the normalized mean of x_{n+h} tends to λ^h by shifting the summation index, since c_{n+h}/c_n→1 and every finite initial segment is negligible. A uniformly bounded sequence likewise has normalized mean zero when x_n→∞. Use this on x_n=a_{σ n}, σ=±. Write λ_σ=limsup (a_{σ n})^{1/n}≥1, and t_+=λ_+, t_−=1/λ_−, so the normalized mean of a_{i+s} is t_σ^s. That of b_{i+s} is (1+t_σ)t_σ^s/d. Take independent iterated means when two indices occur. For each fixed outer index one can discard finitely many inner indices, so cohomology exceptions have no effect.

Taking positive i and negative j means in b_i b_{j−1}≤a_i a_j/d+C yields

    (1+λ_+)(1+λ_−) ≤ d.                                         (2)

Suppose J⁴=0. All X_i embed in the radical of a projective, so J³X_i=0. Write u_i=b_i, w_i=dim J²X_i≤b_{i−1}, and v_i=a_i−u_i−w_i. For fixed i in each exact degree j of Hom(P,X_i), the differential on (JX_i)^{b_j} has image in (J²X_i)^{b_{j+1}} and kills (J²X_i)^{b_j}. Modulo (J²X_i)^{b_j} its kernel has dimension at least v_i b_j−w_i b_{j+1}. All these cycles are boundaries. Modulo (J²X_i)^{b_j} the incoming differential factors through (X_i/JX_i)^{b_{j−1}}, so

    a_i b_j ≤ b_i(b_j+b_{j−1}) + w_i(b_j+b_{j+1}).             (3)

Using w_i≤b_{i−1}, take same-tail means first in j then i, of sign σ. This yields

    d ≤ 2(1+t_σ)(1+1/t_σ) = 2(2+λ_σ+1/λ_σ).                   (4)

For μ=min(λ_+,λ_−)≥1, now (1+μ)^2 ≤ d ≤ 2(1+μ)^2/μ. Thus μ≤2 and d≤9. If d=9, (2)–(4) force λ_+=λ_−=2. In normalized positive means, a_i, b_i, b_{i−1}, b_{i+1} have limits 1,1/3,1/6,2/3. Take the positive j mean in (3), giving a_i≤(3/2)b_i+3w_i. The upper bound w_i≤b_{i−1} and these limits force the positive mean of w_i to tend to 1/6 and that of v_i to 1/2. Put e=dim J/J². The radical of the cover A^{b_i}→X_i surjects onto JX_i/J²X_i; its linear kernel modulo J²A^{b_i} is the degree-one image of X_{i+1}, hence e b_i−v_i≤b_{i+1}. The mean yields e≤7/2. But if J³≠0 the radical layers of A have dimensions (1,e,f,1) with f≤e: pair J²/J³ on the right against J/J² by multiplication and the symmetrizing trace, injectively since J annihilates there only the socle. Thus 9=2+e+f requires e≥4. If J³=0, w_i=0 on all syzygies and the same forced positive average 1/6 already contradicts this. This excludes every d≥9.

For d≤8 the [small-dimensional symmetric theorem](2026-12-08-052813-symmetric-algebras-of-dimension-at-most-eight-over-every-finite-field.md) applies. Consequently every split local symmetric finite-field algebra with J⁴=0 satisfies ARC. The same holds when the geometric basic blocks are local with J⁴=0, by finite descent of the algebra/module decompositions and base-change of Ext. The slope proof itself works over a field where infinitely many pairwise nonisomorphic rigid modules cannot have bounded dimensions (in particular over an algebraically closed field, by the usual open-orbit argument).

Literature comparison: hexagon:2612.00694v1, source arcsocle4.tex 514–574, has a different four-factor proof in the commutative case, and its full result goes one radical layer further. Commuting tensor factors are essential to that proof. The present argument needs neither commutativity nor interchanged tensor factors.
