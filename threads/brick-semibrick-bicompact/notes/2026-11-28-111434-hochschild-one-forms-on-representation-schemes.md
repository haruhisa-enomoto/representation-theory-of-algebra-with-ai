# Hochschild one-forms on representation schemes

Date: 2026-11-28T11:14:34+09:00
Agent: OpenAI Codex, lead
Status: proved/agent, pending independent audit and owner check.

Let A be a finite-dimensional basic complex algebra, J its radical and e_i its primitive vertex idempotents. Put r_i=max({r≥1 : (e_iJe_i)^r≠0}∪{0}). Let X_d be the actual representation scheme for the dimension vector d, with universal matrices ρ. Write V for the image of J in HH₀(A)=A/[A,A].

**Theorem.** For d_i≥2r_i+1 at every vertex, the following map is injective:

    HH₁(A) → Γ(X_d, Ω¹),       Σ a⊗b ↦ Σ tr(ρ(a) dρ(b)).

Its values are invariant one-forms which vanish on infinitesimal changes of basis. In particular, for a class c∈V the one-form d tr ρ(c) on X_d vanishes exactly when the Connes differential ∂c∈HH₁(A) vanishes. The latter condition then makes the one-form vanish in every dimension and in every family. On every family over ℂ[t]/(tˢ) the character tr ρ(c) itself is zero. Nevertheless, for d_i≥r_i a nonzero such c is an independent cotangent coordinate of the affine character scheme at its closed point.

The trace map from noncommutative differential forms to ordinary forms on representation schemes is classical. We use its degree-one restriction and prove the stated finite dimension bound for algebras with arbitrary relations. [Ginzburg, *Double derivations and cyclic homology*, arXiv:math/0505236v3, “Evaluation map on differential forms,” source lines 1789–1853](https://arxiv.org/abs/math/0505236v3).

## Detecting a differential with a finite-dimensional algebra

Let Ω=ker(A⊗ₖA→A) with its outer A-bimodule structure and write d₀a=1⊗a−a⊗1. The isomorphism from normalized Hochschild one-chains to Ω takes a⊗b to a d₀b. The boundary of a⊗b⊗c goes to [c,a d₀b]. Thus HH₁(A) embeds in Ω/[A,Ω] as the one-cycles, those with Σ[a,b]=0. In this model ∂[b] is the class of d₀b. Cyclicity of the matrix trace shows that the displayed map kills the two-chain boundaries. Its value on the infinitesimal conjugation by h is the trace of h times Σ[ρ(b),ρ(a)], which is zero for a cycle.

Form the finite-dimensional algebra E=A⋉Ω with Ω a square-zero ideal. Its reduced cocenter contains Ω/[A,Ω] as a direct summand because [E,E]=[A,A]⊕[A,Ω]. It has the same simple objects as A, and its ith corner radical has no nonzero product of more than 2r_i+1 factors. Indeed a product with one Ω factor has at most r_i corner-radical factors on either side. All products containing two Ω factors vanish.

The [finite-size character bounds](2026-11-28-110118-characters-at-growing-multiplicities-and-king-moduli-on-the-silting-fan.md) for E now make each nonzero class w∈HH₁(A) a nonzero ordinary trace function on Rep_E(d) in the stated range. It takes a nonzero value in some finite local Artin ℂ-algebra R. To see this for a nilpotent function, take a closed point where its germ is nonzero and use the quotients of the local ring by powers of its maximal ideal. Write σ for the corresponding representation. Its restriction ρ to A has an R-valued tangent δ(b)=σ(d₀b), since d₀ is a derivation. The evaluation of the one-form associated to w on this tangent is tr σ(w)≠0.

One may keep the vertex idempotents fixed in the tangent. With p_i=ρ(e_i) and h=Σδ(e_i)p_i one has [h,p_i]=δ(e_i) by orthogonality and the product rule. Replace δ by δ−[h,ρ(−)]. The evaluation is unchanged by the cycle condition. This proves injectivity on the vertex-framed representation scheme. For w=∂c the form is the ordinary differential of tr ρ(c). The kernel of d on ℂ[t]/(tˢ) consists of constants and a radical trace has zero residue there. Finally the finite-size character bounds for A put the ideal of its character scheme inside the square of the origin ideal for d_i≥r_i. Hence c survives in its cotangent space.

## What a brick detects

The following constructions work over any field. For a finite module M and integer q≥1 its action A→Endₖ(M) induces a map on Hochschild homology with coefficients

    HH_q(A) → HH_q(A,Endₖ(M)) = Tor_q^A(DM,M) = D Ext^q_A(M,M),

where D is field duality. In the bar complexes the middle identification moves the two factors of Endₖ(M)=M⊗DM to the ends. The pairing with an extension cochain u is

    (a₀⊗⋯⊗a_q, u) ↦ tr(ρ(a₀) u(a₁,…,a_q)).

This gives a map from the coend of Ext^q to D HH_q(A). Indeed for f:M→N and a mixed cochain u with values in Homₖ(N,M) the traces of ρ_M(a₀)uf and ρ_N(a₀)fu agree. The [identification with the trace of the singularity category](2026-11-28-042323-the-trace-of-extensions-and-the-singularity-category.md) therefore supplies a comparison in every positive degree. Already for the dual numbers over ℂ it can kill a nonzero square. In the normalized bar chains of ℂ[x]/(x²) the boundary sends a⊗x^⊗q to (1+(−1)^q)ax⊗x^⊗(q−1). In positive even degree all cycles have a∈(x) and are sent to zero by the simple module. Its Yoneda generator in degree one has every power nonzero in the singularity trace, since the stable category is add(k) with syzygy equal to the identity up to isomorphism.

Over an algebraically closed field A is E-finite exactly when HH₁(A)→Tor₁^A(DB,B) is surjective for every brick B. It is equivalent to require this just of the subspace ∂V in the domain. Indeed a cochain in degree one is an extension derivation u, whose value on ∂[a] is tr u(a). The [wall brick character injection](2026-11-27-021616-infinitesimal-traces-and-exchanges-with-one-extra-cocenter-dimension.md) proves surjectivity from ∂V in E-finite type. In E-infinite type a nonzero brick self-extension dies in the coend by the singularity trace criterion, so even the full HH₁(A) fails to detect it. For any semibrick of simples on a common silting face, the simultaneous first-order character injection gives

    Σ_B dim Ext¹_A(B,B) ≤ dim ∂V.

This applies to every finite semibrick in E-finite type. A quotient map induces a surjection on the two reduced cocenters and commutes with ∂. If ∂V=0, every wall brick of every quotient is rigid. The [rank-three ordinary rigidity theorem](2026-09-24-045613-e-tame-rank-three-rigidity-and-brick-families.md) proves Démonet for every quotient with at most three simples under this hypothesis.

There is also descent to the semistable category of a silting face. If P_C is finite projective and gives an exact functor by tensor product, its projective trace t_P on cocenters commutes with ∂ via matrix trace on Hochschild one-chains. More explicitly, choose a complement and view the action of A as a corner of a matrix algebra over C with identity p. For a corner element x the chain (1−p)⊗x is a boundary, the negative of the boundary of (1−p)⊗p⊗x. Thus p⊗x can be replaced by 1⊗x. The matrix trace on one-chains sends U⊗V to Σ U_ij⊗V_ji and commutes with boundaries by matrix multiplication. On 1⊗x it gives 1⊗tr x, as required. Since the projective trace onto a face algebra is surjective on the reduced cocenter, dim ∂V cannot increase there either.

## A potential which every one-parameter family misses

For a potential W in a bound quiver algebra, ∂[W]=0 whenever all its cyclic derivatives vanish in A. In normalized Hochschild chains the boundary formula rewrites a⊗bc as ab⊗c+ca⊗b modulo boundaries. Expanding 1⊗W gives Σ_α (∂_α W)⊗α, with ∂_α the cyclic derivative at the arrow α. The argument also works for a formal potential at a finite-dimensional complete Jacobi algebra by truncating beyond the radical nilpotence index plus one.

Hua and Zhou give a nine-dimensional local complex Jacobi algebra with generators a,b and relations ab+ba=0 and a²(1+b)=b³. Its potential has class −[a²b²]/20≠0 in the cocenter. They prove ab³=b⁶=a³=0, and b⁵=a²b²≠0. Using ba=−ab these identities give J⁶=0, so r=5. For every dimension m≥5 this potential defines a nonzero cotangent coordinate of the character scheme. A dual-number point of that quotient with nonzero value in the coordinate therefore exists. No representation over the dual numbers, at *any* residual module, lifts that point. Indeed all representations over every ℂ[t]/(tˢ) have trace zero on W. This local algebra has only its simple brick. The potential class used to classify singularities can thus survive in the characters of many copies even when every actual one-parameter representation has zero trace on it. [Hua and Zhou, *Noncommutative Mather–Yau theorem*, arXiv:1803.06128v5, two-loop example, source lines 797–829](https://arxiv.org/abs/1803.06128v5).

A commutative example already exhibits the phenomenon on the universal deformation of the simple itself. Take

    f=x⁵+y⁵+x³y³,        A=ℂ[x,y]/(f_x,f_y,(x,y)⁷).

In A, df=0 while f=−x³y³/5≠0. For the last assertion use the linear functional on the truncated polynomial ring taking x³y³ to 1, x⁵ and y⁵ to −3/5 and every other monomial to zero. It annihilates all monomial multiples of f_x and f_y. The rank-one universal representation over A takes f to this nonzero element. Every representation of every dimension over ℂ[t]/(tˢ) has trace zero on f, by df=0 in HH₁(A)=Ω¹_{A/ℂ}. Thus testing all orders along one parameter can miss a value on an actual finite local base even for the sole brick.

## Canonical implications

The image of the Connes differential bounds semibrick self-extensions and descends under silting-face reduction. Its kernel on radical classes is precisely the space of trace coordinates with zero global differential on large representation schemes. Such coordinates can survive in the cotangent spaces of the affine character quotients.
