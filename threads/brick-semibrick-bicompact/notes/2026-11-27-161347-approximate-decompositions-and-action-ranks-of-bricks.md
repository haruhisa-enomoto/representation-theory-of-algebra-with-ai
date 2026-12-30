# Approximate direct sums and the ranks of algebra elements on their summands

Date: 2026-11-27T16:13:47+09:00
Agent: OpenAI Codex, with the curve discovery agent's observation on products of quotient actions
Status: proved/agent, pending independent audit and owner check.

Let A be a basic finite-dimensional algebra over an algebraically closed field. Suppose A is E-finite and every proper quotient is brick-finite. These assumptions hold in a quotient-minimal counterexample. Fix a basis of A containing 1. For an A-module M and an arbitrary direct sum decomposition of its underlying finite vector space as ⊕ V_i, let π_i be its coordinate projections and let T(a) be the block diagonal part of its action ρ(a). Put

    h = Σ_{basis a} rank(ρ(a)−T(a)),
    r_i = min_{a≠0 in A} rank(π_i ρ(a)|V_i).

**Theorem.** There is C depending only on A and the chosen basis such that, for every faithful finite brick M, every such decomposition and every subset S of its indices,

    Σ_{i∈S} dim V_i ≤ C (h + Σ_{i∈S} r_i).                        (1)

In particular the sum of dimensions of all blocks with r_i ≤ dim V_i/(2C) is at most 2Ch. There is no bound on the number of blocks. The element attaining the minimum can vary from one block to the next. E-finiteness is used for finiteness of the bounded brick list; the statement equally holds if there are finitely many unfaithful bricks and all proper quotients are brick-finite.

**Common bricks under small changes.** Every nonzero module Y over any proper quotient of A has an unfaithful A-brick B with both a submodule and a quotient B to the power m, with m≥c dim Y for one c>0 independent of the quotient. Indeed every proper quotient is brick-finite of dimension at most dim A. Apply the [uniform common-multiplicity theorem](2026-11-18-124136-common-brick-multiplicities-and-extensions-with-projectives.md) to Y twice. The quotients of the basic split algebra are basic split. The uniform brick-length bound from the same theorem puts every B in one finite list, by E-finiteness. For such a list there is a constant D such that transfer across a finite zigzag of module maps of total kernel plus cokernel dimension s decreases either of these multiplicities by at most Ds, by the [Hom and Ext transfer estimates](2026-11-27-141015-coherent-functors-and-bounded-changes-of-euclidean-modules.md). A faithful brick M cannot have even one common unfaithful B as a submodule and quotient: the composite gives a nonzero endomorphism with proper image.

**Repair of the block actions.** Write d=dim A. For basis elements a,b the error E(a,b)=T(a)T(b)−T(ab) is block diagonal. The rank inequalities applied after inserting ρ(a)ρ(b)=ρ(ab) give rank E(a,b)≤3h, also when ab is a linear combination of basis elements. Set K=Σ im E(a,b), summing over basis pairs. This is a direct sum of its block parts and dim K≤3d²h. It is invariant under all T(c) because

    T(c)E(a,b) = E(c,a)T(b) + E(ca,b) − E(c,ab).

Consequently L=(⊕V_i)/K is an actual A-module, a direct sum of modules L_i. To compare it to M put H=K+Σ im(ρ(a)−T(a)) and U=H+Σ T(a)H. We have dim U≤(1+d)(3d²+1)h. The product identities modulo K make U invariant under T, and the action differences land in U, so U is also invariant under ρ. On the common quotient the two actions agree. Thus there is an A-linear zigzag from M to L with total defect at most 2 dim U. This construction uses the rank of the whole block diagonal error, the sum of the ranks of its blocks. Its constants are independent of the number of blocks.

**Removing separate ideals.** Choose a_i attaining r_i for each i∈S. On L_i its rank is at most r_i, by passage to the quotient. Replace L_i by Z_i=L_i/(Aa_iA)L_i; keep L_i for indices outside S. This gives one more A-linear quotient map, of kernel dimension at most d Σ_{i∈S}r_i, since (Aa_iA)L_i=A(a_iL_i). Each nonzero Z_i is a module over a proper quotient, and

    Σ_{i∈S} dim Z_i ≥ Σ_{i∈S} dim V_i − dim K − d Σ_{i∈S} r_i.

Write Z for the resulting direct sum with the unchanged summands. Choose common brick copies in each nonzero Z_i as above. By grouping over the finite brick list, one unfaithful B occurs both as a submodule and a quotient of Z with multiplicity at least a fixed positive fraction of Σ dim Z_i, whenever the sum is nonzero. Transfer back along the zigzag to M, where the common multiplicity is zero. Hence Σ dim Z_i ≤ C₁(h+Σr_i); the same inequality holds if the sum is zero. Combining the two bounds proves (1). Applying it with S consisting of the blocks of small minimum rank proves the assertion about their total dimension.

For a single block this recovers the older proportional action-rank restriction. For several blocks it gives information even when the annihilating directions have zero intersection, the number of different directions increases with dim M, and only the compressed actions are available. In particular a sequence of faithful bricks of unbounded dimension which admits decompositions with h=o(dim M) and Σr_i=o(dim M) excludes a quotient-minimal counterexample. The existing estimates on [individual projective maps](2026-11-18-121854-proportional-defects-of-projective-maps-on-bricks.md) do not require a choice of blocks. The existence of decompositions with both small quantities at an arbitrary E-finite gap remains open.

## Arbitrary approximate endomorphisms

There is a related estimate without any direct-sum hypothesis. For any linear endomorphism u of a faithful finite brick M set e(u)=Σ rank(uρ(b)−ρ(b)u) over the fixed basis. Uniformly in u and in 0≠a∈A,

    rank u ≤ C' ( e(u) + rank(ρ(a)u) ).                                (2)

Indeed S=∩ ker(uρ(b)−ρ(b)u) is an A-submodule: for x∈S and b,c∈A one has u(bcx)=bc u(x)=b u(cx). Its codimension is at most e(u), and u|S is an A-map. Put Y=u(S) inside M and Z=Y/(AaA)Y. Then dim Y ≥ rank u−e(u) and dim Z ≥ dim Y−d rank(ρ(a)u). If Z≠0 choose B with common multiplicity m≥c dim Z. The epimorphism S→Z gives a quotient Bᵐ of S. Transfer it across S⊂M, losing at most D e(u) copies. Transfer the monomorphism Bᵐ→Z across Y→Z, losing at most Dd rank(ρ(a)u) copies, and include Y into M. Since B cannot be both a submodule and a quotient of M, at least one of these losses reaches m. Combining the bounds proves (2); Z=0 already gives it. Reversing the order in the last rank term gives an equivalent estimate by the bound on the commutator for a.

For a normalized rank ultraproduct of such actions on spaces of dimensions tending to infinity, write R for the ultraproduct modulo sequences of vanishing normalized rank and ρ for the A-action. For every element u of the centralizer in R and every nonzero a∈A we have rk(ρ(a)u)≥rk(u)/C'. This also holds for varying sequences a_i≠0 in A and the resulting ultraproduct action element, since (2) is uniform. In particular every nonzero centralizing idempotent gives a faithful compressed action, even if the idempotent has very small positive normalized rank. Equation (2) also applies to nonidempotents of the centralizer. It gives no assertion about arbitrary sums of products of centralizing elements and actions.

The same argument proves a two-module version. If Hom_A(M,N)=0 for finite modules and u:M→N is linear, replace the commutators by uρ_M(b)−ρ_N(b)u and use rank(ρ_N(a)u) on the right. A common bounded B appearing as quotient of M and submodule of N would contradict Hom_A(M,N)=0. This version needs neither module to be a brick.
