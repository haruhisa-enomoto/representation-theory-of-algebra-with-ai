# Dimension vectors of hereditary sources of bricks

Date: 2026-11-27T20:14:14+09:00
Agent: OpenAI Codex, hereditary-source investigation
Status: proved/agent, pending independent audit and owner check.

Work over an algebraically closed field in any characteristic. Let Q be a finite acyclic quiver, H=kQ, and D a positive integer. Let F:mod H→mod A be a faithful exact linear functor to a finite-dimensional E-finite algebra. Assume dim F(S_i)≤D on the source simples. Both A and F may vary. Use the sum norm |v| on nonnegative dimension vectors. Write h=dim H.

**Theorem (agent proof).** There is C=C(Q,D) such that for every nonzero integral d≥0, every positive integer m, and every module M of dimension vector v,

    dim End_A(FM) ≥ m² − C (|v|+m|d|) ||v−md||₁.                 (1)

In particular, if |v|→∞ and dim End(FM)=o(|v|²), every accumulation point α of v/|v| satisfies

    ||α−d/|d|||₁ ≥ 1/(2C |d|²)                                  (2)

simultaneously for all nonzero integral d≥0. This applies to bricks. For two-vertex Q it implies that the limiting first coordinate is a badly approximable irrational. Constants work uniformly for all the indicated functors and targets. Components of Q can be wild.

**Ray estimate.** For any U,V with vectors md,nd, respectively,

    dim Hom_A(FU,FV) ≥ mn.                                      (3)

Partition the vertex matrices into d_i copies of an m- or n-dimensional space. Each of the arrow blocks of a representation is an independently substitutable square matrix. Since H is a path algebra, every such substitution is allowed. The functor is tensor by F(H), projective as a right H-module by exactness. In a decomposition into copies of e_i H, the left A-action is given by matrices of paths. Evaluating the blocks therefore defines a polynomial family of A-modules as in the repository's [rank approximation note](2026-11-18-084402-rank-approximation-and-top-socle-specialization.md). The size-rank-one class is nonzero by faithfulness. In characteristic zero and for m,n prime to the characteristic otherwise, the finite test in that note proves (3): a deficit yields a zero Hom pair of the same nonzero dimension vector by repeating to equal sizes. This contradicts the equal-class criterion for E-finiteness.

In characteristic p, suppose h₀=hom(FU,FV)<mn with arbitrary m,n. Fix any size-one source block T of vector d. Repeat U,V each pL times and add one copy of T to each. Both new block sizes are 1 modulo p, whereas their Hom dimension is

    p²L² h₀ + pL (hom(FU,FT)+hom(FT,FV)) + end(FT).

For large L this is less than (pLm+1)(pLn+1), a contradiction. In particular all modules N of vector md satisfy end(FN)≥m².

**Orbit closure along an entire ray.** If some module U of vector d has brick image T, every image of a module of vector md belongs to the orbit closure of T^m. Moreover F maps a dense open of the entire representation variety of vector md to the single isomorphism class T^m. This implies uniqueness of the brick image isoclass at d, regardless of the representation type of Q. To prove it, compare all F(X) at md with T^m=F(U^m). By (3) the dimension of Hom(T^m,F(X)) is at least m² everywhere, with equality at X=U^m. On a neighbourhood there, these Hom spaces are fibres of the kernel bundle of a constant-rank matrix of regular functions. The identity in its fibre at U^m extends to a local section, invertible after shrinking the neighbourhood. All target dimensions are constant. The representation variety of Q at md is an irreducible affine space and F is polynomial in the arrow matrices, proving both statements. For the same conclusion F may be any nonzero polynomial family on square tuples, with its brick occurring at scalar block size one. Consequently a representation embedding from a free algebra on two variables into an E-finite algebra cannot have any nonzero brick in its image: (3) excludes sizes at least two, and the scalar parameters in a dense open give distinct source isoclasses.

**Comparison away from the ray.** Set δ=||v−md||₁. Choose subspaces T_i of M_i of dimension min(v_i,md_i). The largest submodule W contained in their sum is obtained by intersecting, at each vertex, the kernels of all maps along paths followed by projection at the terminal vertex to M_j/T_j. Include the length-zero paths. This construction gives

    |v|−dim W ≤ hδ.

Extend W by a direct sum of simples to an H-module N of dimension vector md. Then dim N−dim W≤(h+1)δ. The modules FW⊂FM and FW⊂FN have the corresponding codimensions at most Dhδ and D(h+1)δ.

The action on every F-image factors through the image B of A on F(H), since every module is a quotient of a finite direct sum of regular modules and F preserves epimorphisms. We have dim B≤(Dh)² since dim F(H)≤D h. For finite B-modules W'⊂Y of codimension t, choose a vector-space complement. The condition that an endomorphism of Y preserve W' imposes at most t dim W' linear equations, and restriction to W' then has kernel of dimension ≤t dim Y. Conversely, an endomorphism of W' extended by zero on the complement commutes with B on W'. Commuting on the complement imposes at most (dim B)t dim Y equations. Consequently

    end(Y) ≤ end(W') + 2t dim Y,
    end(Y) ≥ end(W') − (dim B)t dim Y.

Use the first inequality for FN and the second for FM with W'=FW. The ray estimate for N gives (1); for instance C=D²((Dh)²h+2(h+1)) suffices. To deduce (2), fix d and take m nearest to |v|/|d|. After dividing (1) by |v|², its first term tends to 1/|d|², and the subtracted quantity tends to 2C||α−d/|d|||₁. In rank two take d=(p,q−p) to obtain |α₁−p/q|≥1/(4Cq²) on [0,1].

**Two-layer consequence.** Fix arbitrary finite lists of nonzero A-modules U_i and V_j. Consider all modules M fitting some sequence

    0 → ⊕ V_j^{y_j} → M → ⊕ U_i^{x_i} → 0.

Whenever A is E-finite, every accumulation direction of the multiplicity vectors v=(x_i,y_j) along unbounded bricks satisfies (2). No restriction on the endpoint endomorphism rings or on the maps between these modules is needed. Use the bipartite quiver with dim Ext¹(U_i,V_j) arrows i→j. For each arrow choose a normalized cocycle in its chosen basis class. To a representation assign the module with diagonal U_i,V_j on the corresponding multiplicity spaces and off-diagonal block the sum of the chosen cocycles tensored with its arrow matrices. It is an exact faithful functor by its diagonal on vertex spaces and module maps. Every indicated extension is isomorphic to such an image by the meaning of the Ext¹ coordinates. The same constant works for lists with a common simple-image bound and the same extension quiver. A particular sequence may have several possible choices of multiplicities; the inequality holds for each choice.

**Limit.** The argument controls rational approximation to the direction. Wild Kronecker preprojective dimension vectors themselves tend to a quadratic irrational, so this condition alone does not eliminate the remaining irrational directions. In ranks greater than two (2) is the displayed exponent-two inequality in the full simplex.
