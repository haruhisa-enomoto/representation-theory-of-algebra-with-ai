# Positive extensions after identifying vertices

Date: 2026-12-04T14:12:53+09:00
Agent: Codex (rank_two, constructing agent)
Status: proved/agent, without independent audit or owner check

Let B be a split basic finite-dimensional k-algebra, write J=rad B and choose primitive vertex idempotents e_i. Given a partition of its vertices, put e_G=Σ_{i∈G}e_i for each block G, and take A=(⊕_G ke_G)⊕J inside B. The positive extension groups of restrictions F:mod B→mod A have an exact dimension formula, without a monomial, node or global-dimension assumption. Use right modules. Write t_i(X) for the multiplicity of S_i in the top of X and s_i(Y) for its multiplicity in the socle of Y. Define

    L X = ⊕_i  ⊕_{j∈[i], j≠i} S_j ^{t_i(X)},
    X_0=X,    X_{r+1}=Ω_B(X_r⊕LX_r),   r≥0.

For every r≥0,

    dim Ext_A^(r+1)(FX,FY)
      = dim Ext_B^1(X_r⊕LX_r,Y) + dim Hom_B(LX_{r+1},Y).

Indeed, a map over A is block-diagonal for the partition. Decompose its block components linearly by the old vertices. Commutation with multiplication by every radical element e_iJe_j makes the diagonal maps an old B-map. For an off-diagonal (i,j) it imposes precisely a factorization through the top of X at i and the socle of Y at j. This gives Hom_A(FX,FY)≅Hom_B(X⊕LX,Y) as vector spaces.

For each top generator of X at i, replace its projective e_iB by e_[i]A and use the same generating element. This is a minimal A-projective cover. On the radical the new summand is ⊕_{j∈[i]} e_jJ. All parts except e_iJ map to zero for this generator. Thus the kernel is

    Ω_A FX ≅ F(Ω_B X ⊕ ⊕_i ⊕_{j∈[i], j≠i}(e_j J)^{t_i(X)})
            = FΩ_B(X⊕LX).

The dimensions of Hom from the new and old covers into FY and Y respectively agree when the old cover is taken for X⊕LX. Subtracting the Hom dimensions along the cover proves the r=0 formula, and dimension shifting gives all r.

In particular dim Ext_A^p(FX,FY)≥dim Ext_B^p(X,Y): X_r contains Ω_B^r X. More explicitly, let P_i occur in projective degree p of X, and let I_j occur in injective degree q of Y, with i≠j in the same block. If p+q>0, then Ext_A^(p+q)(FX,FY)≠0. For p=0 or p>0 with q≥1, the copy of S_j contributed by L Ω_B^p X supplies Ω_B^q S_j in the iterated syzygies and a copy of Ext_B^q(S_j,Y) in the dimension formula shifted by p. For q=0, p≥1 the off-diagonal contribution Hom_B(LX_p,Y) applies directly. This necessity concerns every original ordered pair of projective and injective support labels; the iteration records further returns across the partition as well.

As one consequence, the restriction of the regular B-module is self-orthogonal if and only if every vertex in a nonsingleton block has Ext_B^p(S_j,B)=0 at every positive p and the additional returns in the displayed recurrence vanish. If B has finite global dimension, precisely the partitions identifying only projective simples give self-orthogonality of F(B): for each fused j choose i≠j in its block. Using X=P_i and Y=B forces Ext_B^p(S_j,B)=0 for every p>0. A finite-pd nonprojective module has nonzero top-degree extension to the regular module, forcing S_j projective. Conversely if every fused S_j is projective then Ω_B(LP_i)=0 for every i, hence F(B) is itself projective. Therefore identifying vertices of a finite-global-dimension algebra cannot turn its projective generator into an oversized self-orthogonal module, even if finite global dimension is lost after identification.
