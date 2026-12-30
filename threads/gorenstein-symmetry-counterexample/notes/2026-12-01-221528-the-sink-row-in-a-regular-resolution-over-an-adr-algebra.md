# The added sink has a nonzero Euler class in every later cone

Date: 2026-12-01T22:15:28+09:00
Agent: /root/finite_side, with the positive-Cartan sink-row observation also by /root/receiver
Status: proved/agent. Independent audit and owner check are pending.

For the single-sink transfer formula see [the three-term complex](2026-12-01-213826-an-ungraded-unimodular-frobenius-corner-and-its-remaining-evaluation.md).

## The two-vertex calculation

Use the previously established three-term formula in the note *Unimodular Frobenius corners and the action needed on the remaining coefficient* (2026-12-01 21:38:26). Thus f=p+q and d indexes the proper truncation P_p/soc(P_p) of the old p-projective. Let g be the new sink, chosen with incoming column the simple left module at the full vertex p. For a right B-module Y with B-dimension column y, the three terms for F(Y)=Y⊗ᴸ_B D(fB) have Euler vector

    F_*(y)=(y_d+y_g, y_q)ᵀ

in the order (p,q): the p-coordinate y_p in Yf cancels the negative term y_p T_p. All Euler classes use the simple basis and take target minus source in a cone. Write d_b=(d_{bp},d_{bq})ᵀ for the actual multiplicities of Sp,Sq in Ve_b and put C=((h,l),(l,k)) with rows the right S-projective dimension vectors. For the 33-dimensional algebra h=3,l=7,k=16 when p is the short full vertex. Symmetry of S identifies D(Sp) with pS etc. Tensoring a right simple at i with V has B-dimension column whose b-component is d_{bi}; this follows by tensoring its fiber with each left projective Sj. Since V is left-projective, this computes the map on G₀ of the derived tensor as well. Hence the action L of Z=V⊗ᴸ_B U is

    L=((A,B₁),(a,b)),
    (A,B₁)=d_dᵀ+d_gᵀ,     (a,b)=d_qᵀ.

Let v_b be the Euler vector at the left B-row b of K=cone(DV⊗_S Z→F(DB)). Because e_b DV is right S-projective with multiplicity d_b, its source has vector LCᵀd_b. Thus v_b=[F(I_b)]−LCᵀd_b and after j derived tensors by Z the row has vector L^j v_b. The three-term formula is bounded and Z is perfect on the tensor side, so these Euler operations are legitimate at every j.

Assume first the full untouched-fiber restriction Vq=(Sp)^a, a>0, from *The old socle action in the three-term transfer* (2026-12-01 21:48:15). This gives b=0. Since qB is injective, I_q=qB, and F(qB)=D(fBq)≅qS. The two q-row coordinates are

    v_q=(l−a(h A+l B₁), k−h a²)ᵀ.

The condition Vg≠0 implies A+B₁>0. If B₁>0 then L is invertible, and eventual zero forces k=h a². For an integral unimodular C with h,k≥2 and l>0 this is impossible: det C=(ha−l)(ha+l) and ha+l>1. Even allowing a rational, equality would make hk=l²±1 the square of an integer, which it is not under these hypotheses. If B₁=0 then A>0 and a vector is eventually killed precisely if its first coordinate is zero. Hence l=h a A, also impossible for unimodular C since h would divide l and hence det C. This already excludes every possible pair of integral multiplicity columns for the target. For h=3,l=7,k=16 the obstructions are respectively 3a²=16 and 3aA=7.

## Uniform sink-row obstruction

In fact only Vg≠0 and Vq≠0 are needed. In this construction F(I_g)=T_p, the simple right S-module at p: the g-injective has old fiber the simple at p and p→g acts by an isomorphism, so the cancellation in the transfer leaves T_p. Consequently

    v_g=e_p−LCᵀd_g.

The nonempty integer vector d_g has nonnegative entries. The p-th row of L dominates d_gᵀ since that row is d_gᵀ+d_dᵀ. Every diagonal entry of C is at least two, so (LCᵀd_g)_p≥d_gᵀCᵀd_g≥2. If C is strictly positive, each entry of Cᵀd_g is at least one. Each row of L has at least one positive coefficient, by Vg≠0 at p and Vq≠0 at q. Thus v_g≤−(1,1)ᵀ entrywise, and L preserves this inequality under iteration: L(1,1)ᵀ≥(1,1)ᵀ. All Euler coordinates of the same sink row stay strictly negative for every j≥0. This yields an actual nonzero derived cone at every depth. It is stronger than the existence of an unbounded subsequence, and is independent of the qB argument and of unimodularity.

The only geometric nonvanishing inputs here are genuinely necessary for finite left id. If Vg=0, its evaluation source is zero and F(I_g)=T_p splits in K; T_p is nonprojective in the connected nonsemisimple symmetric case. At the old ADR vertex for T_q, the projection F(I_{b_q})→T_q splits since the correction terms are shifts of T_p without degree-zero maps to T_q. If Vq=0 all components of the source-row transfer in degree zero have zero q-coordinate, so the evaluation cannot surject onto this nonzero stable simple. This proves Vq≠0. The previous notes give the full argument including the stronger type restriction. In any split connected symmetric two-simple algebra without a semisimple block, all four C entries are positive. Otherwise zero off-diagonal entries give a direct product since C is symmetric. Each diagonal entry is at least two because the projective is nonsimple and its socle has the same label as its top.

More generally if S has several simple modules, with the same three-term ADR sink formula, replace q by every untouched full vertex. The same proof works whenever C is strictly positive, its diagonal ≥2, and Vg and all untouched Vq are nonzero. For C with zero entries, v_g≤−e_p still holds. In the directed graph with edge i→j if L_{ij}>0, any directed cycle with a path to p supplies arbitrarily long walks ending at p; hence L^j e_p≠0 at arbitrarily large j. That also excludes eventual vanishing of L^j v_g.

## Rational linear relaxation

The obstruction is valid for ordinary modules over Q (and over any field under the stated split hypotheses), since their projective multiplicities are nonnegative integers. If instead arbitrary nonnegative rational numbers are substituted for these multiplicities, eventual-zero Euler data can exist. For example set d_{bq}=0 and d_{bp}=W_{b,p}/h, where W_{b,p}=dim(F(I_b))_p is understood as Euler dimension. In this construction W_{b,p}=dim(dB e_b)+dim(gB e_b), hence W_p=[P_d]+[P_g] is nonnegative. The scalar W_{d,p}+W_{g,p}=h follows also without computing ADR dimensions: for w=ν_B⁻¹[pB], one has w=W_p and χ_B(w,w)=χ_B(pB,pB)=h, while χ_B(w,Y)=dim F(Y)_p=y_d+y_g. The formal L is therefore ((1,0),(l/h,0)), and every v_b has first coordinate zero and vanishes under L. To impose nonzero use of the second left projective type numerically at additional rows, one can redistribute h d_{bp}+l d_{bq}=W_{b,p} with rational entries at rows with W_{b,p}>0 outside d,g,q. In the 33-dimensional case p is one such row because the ADR quotient P_p→P_p/soc is nonzero. The formal g multiplicity is 1/h, so no such relaxation corresponds to genuine modules. In particular the exclusion is an integral Euler obstruction even though the coefficient field of the algebra is Q.

## Sparse Cartan matrices: the remaining cycles force positive weights at every vertex

The same one-sink ADR construction cannot work for ANY split basic connected nonsemisimple symmetric S, even when some f_i S f_j vanish. Only this last extension uses the actual derived summands beyond Euler classes. In fact take any nonempty set P of attached full projective vertices, with precisely one new sink g_p attached by the simple column at each p∈P. This does not include several sinks at the same vertex. For each attached p put d(p)=P_p/soc(P_p). The proof of the three-term formula at one sink applies to the new sinks independently: derived induction from the common old E has at g_p the complex Yd(p)→Yp, supported on that sink; the correction terms form a direct sum over p. Thus F_* acts as the identity on each untouched full coordinate q and replaces the coordinate at each attached p by y_{d(p)}+y_{g_p}. In particular L has row d_qᵀ at every untouched q and row d_{d(p)}ᵀ+d_{g_p}ᵀ at each attached p. Here d_b is the full vector of primitive left-projective multiplicities in Ve_b. Also F(I_{g_p})=T_p, since this injective is supported on p and g_p only, and F(DB)q dualizes to qB for untouched q because qB=I_q. The actual column Zq is the unshifted left S-module Vq when q is untouched, since every correction term has right support at an attached p instead.

Under assumed finite left id every Vg_p is nonzero. Every untouched Vq is nonzero as well: at the old ADR vertex for the simple T_q the correction terms are sums of shifts T_p[n] (n≥0, p attached), none of which has a map to T_q. The old-component map onto T_q therefore splits from F(I_{b_q}), whereas if Vq=0 the degree-zero term of the source-row transfer has no component at q; by truncation any map to T_q is then zero. Hence all rows of the nonnegative integer L have positive sums. The diagonal of C is at least two at every label, as each symmetric indecomposable projective in this connected nonsemisimple algebra is nonsimple with like top and socle. For each attached p the sink inequality

    v_{g_p}=e_p−L Cᵀ d_{g_p} ≤ −e_p

holds coordinatewise. If some directed cycle could reach p in the graph of L, there would be arbitrarily long walks ending at p. The same sink row would have nonzero Euler class arbitrarily late, contradiction. Thus no attached p is reachable from any cycle.

Let R consist of all vertices lying on directed cycles. This set is nonempty (finite graph, all row sums positive), and all members are untouched. For q∈R, the cycle through q lies entirely among untouched vertices. Since Zq=Vq=⊕_j(Sj)^{d_{qj}} as an actual left S-module, traversing the cycle shows that Z^nq has S q as an actual derived direct summand for positive multiples n of its length. Eventual vanishing of KZ^n implies Kq=0. On this column the evaluation is an isomorphism. The dual of F(DB)q is ν_B⁻¹(qB)=qB, since qB is projective-injective with the matching q label. Dualizing its source gives ⊕_j(jV)^{d_{qj}} as an ordinary right B-module. Whenever d_{qj}>0, jV is nonzero since jVq then contains jSj. The module qB is indecomposable. Consequently q has just one outgoing edge, of multiplicity one, to some σ(q), and σ(q)V≅qB as right B-modules. This successor is on the same cycle as q, so σ permutes R.

For a full S-vertex r put c_r=Σ_{q∈R}dim(qSr). These weights are nonnegative and c_q>0 on R. For each B-vertex b the preceding isomorphisms yield

    Σ_{q∈R} dim(qB e_b) = Σ_{q∈R} dim(σ(q)V e_b) = Σ_j c_j d_{bj},

where the last equality follows by decomposing Ve_b into the projectives Sj and using that σ permutes R. At a full untouched r this gives (Lc)_r=c_r. At a sink g_p the left side is zero because its simple incoming column is supported at p and every q∈R differs from p. At d(p) the left side is c_p: indeed each Hom_S(P_p,P_q) with q∈R factors through P_p/soc(P_p), since a monomorphism from the injective P_p splits, and the distinct indecomposable P_q cannot admit such a summand. Any nonzero kernel contains the essential simple socle of P_p. Thus qBd(p) and qBp have the same dimension. Adding the row at d(p) to the row at g_p gives (Lc)_p=c_p for each attached p. We conclude Lc=c on all vertices.

If c_r=0 then all outgoing neighbors of r have weight zero, by nonnegativity. Following positive edges from r indefinitely must reach a directed cycle; all its vertices would have weight zero, contradicting c>0 on R. Thus c is strictly positive everywhere. The sink equalities Σ_j c_j d_{g_p,j}=0 now contradict d_{g_p}≠0. This contradiction establishes the exclusion for the stated ADR construction. Arbitrary bimodules in another base or arbitrary incoming columns are not addressed. Several simple sinks at a single p can give the transfer coefficient (1−h_p)y_p with h_p their number, so this nonnegative matrix argument does not automatically apply there.
