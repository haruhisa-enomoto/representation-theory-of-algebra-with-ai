# A central square-zero corner and a noncentral complementary residue

Date: 2026-12-03T00:52:23+09:00
Agent: /root/descent (proof), /root (integration)
Status: proved/agent, without independent audit or owner check.
Scope correction: The decomposition and bounds using a semisimple complementary quotient require that hypothesis. [Corrected hypotheses](2026-12-03-023952-the-complementary-quotient-in-the-nonsplit-two-simple-results.md)

Let A be a basic algebra with two simples, finite global dimension over a perfect field. Suppose the e-residue is central division and the radical of eAe is square-zero with n≤3 copies of that division algebra. After geometric splitting and taking a basic representative the e-corner is O=k⊕X with X²=0, dim X=n (hereafter k denotes the algebraic closure). There are r labels f_i given by embeddings of the other residue center. The Galois group acts transitively, the ordinary quotient deleting e is semisimple, and the diagonal dimensions of Y=H₁(Q) for Q=A//e sum to n by the localization calculation. Thus r|n and for noncentral f the only cases with n>0 are n=r=2 or 3, with dim Y_ii=1. The n=0 case is the semisimple-corner deletion. All statements about the folded sign below hold independently of the two Schur indices, which act by positive basis rescalings.

## Necessary Cartan shape for negative sign

There is one e-label, and by transitivity the cross entries are constants u,v. The f×f block F acts on the augmentation lattice of the f-labels. Its determinant on that lattice is a unit, since the entire geometric matrix and the orbit quotient are unimodular. For r=2 this implies its diagonal and off-diagonal entries differ by one. For r=3 the transitive Galois permutation image contains a 3-cycle; hence F is circulant. Its augmentation determinant is the norm in Z[ω] of α+βω+γω², where (α,β,γ) gives its first row. The norm is a positive unit, whose six solutions are ±1,±ω,±ω². Thus F differs from a constant matrix by a sign times a cyclic permutation P. The folded determinant modulo r is congruent to the row sum of F since n+1=r+1, so a negative sign forces F=bJ−P. For r=2 use the complementary permutation to obtain this expression whenever needed. In both cases

    C_geo=((r+1,u 1ᵀ),(v 1,bJ−P)),       uv=(r+1)b−1.

When r=3, the geometric determinant is itself negative, since −P on the augmentation plane has determinant one. A doubly transitive action forces P=I.

Write V_i,W_i for the O-projective-cover kernels of N_i=f_iAe and M_i=eAf_i, of constant dimensions v₀,w₀ (distinct from the displayed cross entries), with top dimensions p,q. Set t_ij=dim Tor₁^O(N_i,M_j), t=t_ii, and let k_ij=dim Y_ij. The square-zero tensor formula gives

    F_ij=δ_ij+(r+1)pq−v₀q−pw₀+t_ij−k_ij.

Also u=(r+1)q−w₀ and v=(r+1)p−v₀. Put ε=1 if P=I and zero otherwise. Since k_ii=1, comparison of the diagonal with the preceding Cartan shape gives

    v₀w₀=(r+1)(t+ε)−1,        t_ij=t+k_ij+ε−P_ij   (i≠j).            (1)

For any i, every nonzero diagonal relation a_i∈Y_ii has nonzero square in H₂(Q). Indeed the cyclic trace ⊕Y_ii→X is onto by the diagonal commutator argument from the split proof, and therefore isomorphic by the equality of dimensions. The trace of a_i is nonzero, while a vanishing square forces all coordinates tr(h_i μ_ia) to vanish via the top projection and tr of a square-zero matrix. The argument on the one f_i block is unchanged by the other f_j: all reverse contractions between different f-labels vanish. In the trace-surjectivity proof f-corner commutators are lifted modulo the semisimple diagonal residue algebra with primitive scalar labels (commutators with that algebra have zero diagonal); the remaining commutators of radical f-blocks lift from products of N_i⊗M_j and have zero reverse trace by cyclicity.

## A necessary off-diagonal kernel and a reference tensor algebra

If Y is supported only on the diagonal, the normalized complex computing HH₂(Q) and HH₃(Q) through all incoming differentials splits into isomorphic contributions from the r f-labels. Indeed all cyclic tensors entering these terms use only diagonal Y and at most one H₂ outside it; to close such an H₂ it must also be diagonal. An incoming one-bar suspended H₃ commutator with an identity is zero. In particular both dimensions are multiples of r. For n=r=2, HH₂(Q)=HH₁(O) has dimension 3 or 5. For n=r=3, HH₃(Q)=HH₂(O) has dimension 14 or 17. The exact values follow from cyclic differences on square-zero bar chains, where the second value is in characteristic two. Thus there is always off-diagonal Y.

Suppose now k_ij=1 for every i,j. Let T be the free graded tensor algebra on this Y over the diagonal semisimple vertex algebra, with Y in homological degree one. A based closed walk of length m in the complete directed quiver with loops is uniquely specified by an m-word in its vertex labels; cyclic permutations agree under this bijection. The two-term tensor algebra bimodule resolution therefore gives the same HH_m(T) as for a free one-vertex algebra on n=r degree-one generators when m≥2. The square-zero bar calculation identifies these dimensions with HH_(m−1)(O), hence with HH_m(Q). The free quadratic block of T has dimension r at each pair, and the cubic has dimension r² at each pair.

Let Z=ker(Y⊗_{k^r}Y→H₂(Q)); write S for the dimension of Z on closed words invariant under cyclic swapping of a quadratic pair. Let C be the dimension of cyclically invariant closed cubic tensors lying in Y⊗Z. The length-zero contribution to HH₃(Q) is the diagonal H₃ modulo brackets [Y,H₂]; the one-bar contribution exceeds that of T by S, exactly as in the split note. More explicitly the one-bar chains involve the suspended diagonal H₂ and composable cyclic Y pairs; the rank of the differential to H₂ changes by exactly the change in its diagonal dimension by equality of HH₂. The incoming one-bar boundary from the identity and two degree-one inputs has kernel the swap-invariant closed part of Z, versus zero freely. In the cubic bracket, the loss in [Y,Y²] caused by relations is at least dim Z−C: there is exactly one closing Y-arrow for every matrix component of Z, and kernel of the cyclic commutator is the invariant tensors. The total number of extra quadratic generators is dim Z+Δ(total H₂), each closing with exactly one Y-arrow. Therefore

    C ≥ S + Δ(diagonal H₃) − Δ(total H₂),                            (2)

where Δ compares Q with T. Higher multiplications do not alter these computations: incoming chains of total degree four involving three factors necessarily have a strict unit first. These arguments use cyclic word spaces in all characteristics.

## The quadratic residue center with one-dimensional off-diagonal relations

When r=2 and all four Y_ij are one-dimensional, equality of HH₂ gives t=2. Indeed the quadratic bracket rank b' is 2t−1 in characteristic unequal to two and 2t−3 in characteristic two. In the first case 2≤b'≤3, since there are two independent nonzero diagonal squares and one cross pair. In the second case 0≤b'≤1, since only that cross pair contributes. The asserted value follows in each case. If P is the swap, (1) gives H₂ dimension matrix 2J and v₀w₀=5. Then the right of (2) is S+2. If P=I, the H₂ dimensions are two on the diagonal and four off it, and v₀w₀=8; hence (2) gives C≥S+4.

Write a,d for the two loops and b,c for opposite arrows. There are two pure cyclic cubic necklaces a³,d³ and two mixed ones cyc(abc),cyc(dcb). Projection of the space counted by C to the two mixed coefficients is injective: if both vanish, contraction at a or d would force the corresponding square into Z, which is impossible. Hence C≤2. This rules out P=I. For the swap it forces C=2,S=0. In that case there is a cyclic relation tensor with only the first mixed coefficient one and the second zero. Its pure d³ coefficient vanishes by the nonvanishing of d², and contraction at the a-arrow gives A aa+bc∈Z for some A∈k. A tensor lifting the second mixed coordinate similarly gives D dd+cb∈Z. Their sum is a nonzero swap-invariant closed quadratic relation, contradicting S=0. Therefore a negative sign is impossible when k_12=k_21=1. Together with the preceding necessary off-diagonal kernel, every negative example for r=2 must have dimension at least two in each off-diagonal component.

## One cubic residue-center case

Suppose r=3 and all k_ij=1. The diagonal H₂ dimension is t=2 or 3. Indeed its free comparison has t=3 and maximal possible bracket rank (six away from characteristic two and three in characteristic two), while HH₂ equality gives the indicated lower bounds using the three nonzero diagonal squares or respectively nonnegative rank. By (1), (2) reduces to

    C≥S+3(t+ε−2).

Contract any cyclic cubic in Y⊗Z against the sum of the three loop functionals. The diagonal quadratic tensor is a relation. Its swap invariance imposes at most three scalar conditions, one for each unordered pair of different vertex labels. Its kernel sees only the two necklaces with three distinct vertex labels. Therefore C≤S+5. This excludes t=3 and P=I, hence t=3 for doubly transitive Galois action. Further cases remain open.
