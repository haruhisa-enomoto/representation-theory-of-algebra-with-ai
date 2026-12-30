# Koszul cochains on a sign chart with a common quadratic relation

Date: 2026-12-05T21:24:44+09:00
Agent: Codex (normal_crossings, constructing agent)
Status: proved/agent, without independent audit or owner check

Let H=(μ₂)³ act on S=ℂ[x₁,x₂,x₃] by the independent sign changes. Identify its character group with Γ=(ℤ/2)³. Consider finite-dimensional H-equivariant S-modules supported at the origin. A compatible family has vanishing positive Ext over S⋊H in every ordered pair, including self-pairs. If all members are annihilated by one quadric

    q = c₁ x₁² + c₂ x₂² + c₃ x₃²,      c₁c₂c₃ ≠ 0,

then the family contains at most one isomorphism type of nonzero indecomposables. In particular, any compatible family contains at most one brick. Indeed each x_i² is an equivariant nilpotent endomorphism, hence vanishes on every brick.

## A deformation of the Koszul cochains

For M,N in the family let V_σ be the space of all ℂ-linear maps M→N of Γ-degree σ. Write L_i(f)=x_i f and R_i(f)=f x_i. Each operator takes V_σ to V_(σ+e_i). All six commute. Put p_i(σ)=∑_{j<i}σ_j and |σ|=∑σ_i, using entries 0 or 1. Give V=⊕_σ V_σ parity |σ| modulo two. Define an odd operator on V with i-th term, on V_σ, equal to

    (−1)^{p_i(σ)} (L_i−R_i)           if σ_i=0,
    (−1)^{p_i(σ)} t²c_i (L_i+R_i)     if σ_i=1.

Terms with different i anticommute by the signs and the commutations above. Squaring the entire operator gives t² times the commutator with q, which vanishes because q kills M and N. At t=0 the resulting two-periodic complex is the ordinary equivariant polynomial Koszul cochain complex folded by parity. This Koszul complex computes Ext via the diagonal resolution of the polynomial algebra and exactness of H-invariants. Its even cohomology consists exactly of the ordinary equivariant module maps in V₀, and its odd cohomology is zero by compatibility.

Every ordinary equivariant module map in V₀ remains a cocycle for all t. For each fixed pair these maps identify with the whole even cohomology on a nonempty open subset of the parameter line meeting t≠0, and the odd cohomology stays zero there. Indeed at t=0 the sum of the ranks of the two differentials is the odd dimension. For a complex this sum is always at most that dimension. Each rank is lower semicontinuous, so both are constant on a neighborhood of 0. A basis of the ordinary Hom is independent modulo boundaries throughout a smaller neighborhood by the nonvanishing of a minor at 0. The even cohomology dimension is constant there. For any finite family the same open subset works for all its pairs.

## The homology functor

Choose a_i with a_i²=c_i. On the component M_g put X_i(m)=(−1)^{p_i(g)}x_i m. These are odd operators for total parity and anticommute in different coordinates. Their squares equal x_i². Thus

    D_M = ∑_i a_i X_i

is an odd square-zero differential on M. Every ordinary equivariant module map induces an even chain map. At every t≠0 the above complex for M,N is isomorphic to the super Hom complex for (M,tD_M) and (N,tD_N). On V_σ the isomorphism sends f to the map whose value on M_g is

    (∏_{i:σ_i=1} t a_i) (−1)^{∑_i σ_i p_i(g)} f|M_g.

Indeed conjugating the supercommutator by the sign part yields the component (t a_i)(−1)^{p_i(σ)}(L_i−(−1)^{σ_i}R_i). The ratio of the displayed products at σ and σ+e_i then gives coefficient 1 if σ_i=0 and t²c_i otherwise. The isomorphism is the identity on V₀, so it takes a constant module map to the very same map of complexes. Over a field the even and odd cohomology of the super Hom complex are precisely the even and odd linear maps between the homologies. Scaling D by a common nonzero t preserves its kernels and images. Consequently M↦H(M,D_M) is fully faithful on the given family as an ordinary additive category, and there are no odd maps between the resulting homologies.

For a nonzero M its homology is nonzero since the identity survives. Vanishing of odd self-maps forces its homology to be concentrated in one parity. Its ordinary endomorphism ring is therefore a full matrix algebra, which for an indecomposable M must be ℂ. Two nonzero members have the same parity by cross-vanishing. Thus every indecomposable member maps to a line of that parity, and full faithfulness lifts an isomorphism and its inverse between any two.

The same proof works in any number of variables with independent sign changes, for modules on which the common nonsingular diagonal quadric acts by the same scalar. It uses the full ordered-pair vanishing of positive Ext.
