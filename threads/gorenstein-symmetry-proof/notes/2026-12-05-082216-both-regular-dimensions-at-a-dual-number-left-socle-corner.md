# Both regular dimensions at a dual-number left socle corner

Date: 2026-12-05T08:22:16+09:00
Agent: Codex
Status: proved/agent

Let A be split basic over any field with primitive vertices e,f. Assume the left regular socle is supported at e and eAe=k[z]/(z²). Then the two regular injective dimensions are finite together whenever Q=A/AeA is any of the following:

* a split local Frobenius algebra with radical cube zero,
* a commutative local complete intersection with residue field k,
* a local Hopf algebra with residue field k.

The socle hypothesis is on the left in both implications. Only the finite-right implication remains after the [short Frobenius quotient theorem](2026-12-05-081801-a-dual-number-socle-corner-with-any-short-frobenius-quotient.md) and the [complete-intersection and Hopf arguments](../CLAIMS.md#93-high-self-extensions-over-a-quotient-of-the-surviving-projective-corner). In particular the theorem allows arbitrarily many loops at the quotient, arbitrary field characteristic, and arbitrary finite regular dimension.

Use the [ordinary corner diagram](2026-12-05-075333-reconstructing-a-dual-number-socle-corner-from-quotient-modules.md) with D denoting k-duality, S=fAf, N=fAe, M=eAf, H=DN, U=zM, K=ker(M→H), C=M/U, E=K/U and W=ker(C→U). Write b=dim N, u=dim U, w=dim W, P=zeA, and T_e for the right e-simple. Assume id(A_A)<∞, so all finite left injectives are perfect. The triangular case N=0 gives symmetry. If K=0, eA is projective-injective, so its dual supplies a left projective-injective summand and the [last-projective theorem](2026-12-04-164806-the-last-projective-of-infinite-injective-dimension.md) gives the result. Thus b>0 and K≠0. The dual of 0→K→eA→D(Ae)→0 makes DK a nonzero perfect left A-module supported on Q. All the specified Q are Frobenius, so DQ≅Q on either side.

## When the left quotient is perfect

Suppose first that the left module Q is A-perfect. Dualizing 0→P^b→fA→Q→0 makes DP left-perfect. The right module P therefore has finite injective dimension. Its right projective cover eA→P has kernel containing P with quotient W. If w=0 this gives a nonsplit 0→P→eA→P→0: P has simple top at e and has smaller e-component than eA. Periodicity and finite injective dimension of P force Ext¹_A(P,P)=0, a contradiction. Hence w>0.

The sequence 0→(Ae)^u⊕(DT_e)^w→Af→{}_A Q→0 now makes DT_e left-perfect. The dual of 0→U→P→T_e→0 then makes DU left-perfect. Thus the right modules T_e and U have finite injective dimension over A.

Suppose id(_A A) were infinite. A high tail of a minimal right projective resolution of DA consists entirely of sums of fA, since T_e has finite injective dimension. Write Z for a sufficiently high syzygy in this resolution and X=Zf. Every such Z has finite right injective dimension, by the short exact sequences of the resolution and finite right injective dimension of all projectives. Restriction gives a minimal S-projective resolution of X and identifies Ext_S^i(X,Yf) with Ext_A^i(Z,Y) for each finite right A-module Y. Taking Y=Z,A,U gives eventual vanishing on X,S,U. Left perfection of Q gives Tor_i^S(X,Q)=0 for i>0 after choosing Z sufficiently high. This follows by comparing the restricted and original projective tails termwise and dimension shifting over A.

Put B=X⊗_S Q. In 0→X⊗_S (NM)→X→B→0 the first term is a sum of copies of U since NM=N⊗ₖU as bimodule. The same holds for NM as a right S-module. Thus Ext_S^i(X,B⊕Q)=0 eventually, first using the displayed sequence and then the sequence of the ideal NM in S. Change of rings gives Ext_Q^i(B,B⊕Q)=0 eventually. Reducing the original tail modulo NM gives a minimal Q-projective resolution of B, whose term dimensions tend to infinity by [regular cosyzygy growth](2026-09-05-135327-cosyzygy-growth-over-arbitrary-fields.md). This contradicts the [short Frobenius test](2026-12-05-073620-eventually-vanishing-self-extensions-and-the-four-dimensional-frobenius-quotients.md), the [complete-intersection test](2026-12-05-072751-a-dual-number-socle-corner-with-a-complete-intersection-quotient.md), or the [local Hopf test](2026-12-05-072944-eventual-self-extension-vanishing-over-a-local-hopf-quotient.md), on the indicated side. In the complete-intersection and Hopf cases, the nonzero inflated perfect DK already implies left perfection of Q by [virtual smallness](2026-12-05-071747-the-betti-numbers-of-modules-inflated-from-a-local-complete-intersection.md) or the [Hopf tensor argument](2026-12-05-071747-a-perfect-inflated-module-over-a-local-hopf-quotient.md) on the opposite algebra.

## When the short Frobenius quotient is imperfect on the left

Write J=rad Q and h=dim J/J². For J²=0 a local Frobenius Q is a truncated polynomial algebra or k, already covered. Assume J³=0≠J² and left Q is imperfect over A. In a finite-right failure the left A-Betti numbers B_i of the residue simple T at f are unbounded by [corner approximation](2026-12-05-070319-a-one-loop-deletion-over-a-corner-of-finite-cohen-macaulay-type.md) applied to the opposite algebra. Here left Betti numbers β_i are dimensions of Ext from the indicated left module to the left semisimple module A/rad A. By the [syzygy ratio and universal maps](2026-12-05-080909-stable-syzygies-of-the-regular-quotient-and-both-simples.md) for DK, ΩT≅T^d and ΩQ≅T^m in the left singularity category, with 2≤d<h and m=d(h−d)−1.

The dual module diagram is given by

    0 → DU → DC → DW → 0,     0 → DE → DK → DU → 0,
    0 → DH → DC → DE → 0.

Thus its roles C,K,E,U,H,W are played by DC,DK,DU,DE,DW,DH, respectively. The module DC⊕DK is faithful on the left. An element killing both left duals kills C and K on the right. Among DC,DK only DC can contain a Q-summand, and both DE and DU are annihilated by soc Q, using injectivity and projectivity of Q. Denote the free multiplicity in DC by l. Then 1≤l≤min(b,w) by the rank of multiplication by the socle. In particular w>0.

The corner sequences give the left singular isomorphisms ΩQ≅(DT_e)^w and (DP)^b≅Q[1]. Dualizing 0→P→rad(eA)→C→0 gives

    β_i(DC) ≤ β_i(D(rad eA))+β_(i+1)(DP)
            = β_(i−1)(DT_e)+β_(i+1)(DP)
            = (1/w+1/b)β_i(Q)

in high degrees. The first equality uses perfection of D(eA). Thus l=1 and b=1, w=1 or b=w=2. In the last case the complement of Q in DC is left-perfect. The (2,2) exclusion in the [multiplicity argument](2026-12-05-075602-multiplicities-at-an-imperfect-frobenius-quotient.md) applies to the three displayed left Q-sequences: it uses only the perfect middle DK, the decomposition DC=Q⊕(perfect complement), the radical-top slope d and the two multiplicities two. In particular it does not require an identification of the dual diagram with an ordinary algebra having left socle supported at e. Thus b=1 or w=1. Both simple classes in the left singularity category are annihilated by d+1 in its Grothendieck group, since (DT_e)^w≅T^m and high syzygy cancellation gives ΩDT_e≅(DT_e)^d there. The left Cartan matrix is the transpose of the right one; the determinant is nonzero since the pure f-vector of the nonzero DK lies in its lattice. Its cokernel is cyclic as b=1 or 2u+w is odd with w=1. Consequently |2(h+2)−bw| divides d+1 and bw≥2h+3−d.

Write DC=Q⊕C₀. We need the left singular isomorphism C₀^(bw)≅Q. Here is the transfer of the [direct-summand calculation](2026-12-05-081552-a-direct-summand-of-the-crossing-module-in-the-singularity-category.md). Work first in the quotient of the bounded derived category of right A-modules by thick(A,DA). The map C^w→DQ in that calculation is an ordinary split epimorphism: C has one free right Q-summand by duality and its socle lies in W because U has no free summand. The composite from (rad eA)^w is an isomorphism in this quotient. Its proof uses the lifts through I_f and the preimage of T_e^w in I_f; that preimage belongs to thick(DA), and eA belongs to thick(A). The calculation gives C^(bw)≅Q^(b+w) in this quotient without an assumption on which regular dimension is finite. Under the present hypothesis k-duality identifies its opposite with the left singularity category, since left DA is perfect. Dualize and cancel free copies after taking sufficiently many syzygies to obtain C₀^(bw)≅Q. In particular

    β_i(C₀)=m B_i/(bwd),        β_i(DP)=m B_i/(bd²).

If b=1 then the kernel DH of DC→DE has dimension one and contains the socle of the free summand. Thus DE contains C₀ as a summand and embeds in DK. Since 0<m/(wd)<1, C₀ has no simple summand. The same inclusion-on-tops argument as in [the one-dimensional kernel proof](2026-12-05-081801-a-dual-number-socle-corner-with-any-short-frobenius-quotient.md#the-one-dimensional-kernel) shows its connecting map is surjective in all high degrees. Therefore β_i(C₀) is an integral multiple of B_i, contradicting the formula.

If w=1, dualize 0→P→ΩP→T→0, with the right T in this sequence. Since D(eA) is perfect and DΩP is its quotient by DP, this gives

    B_i ≤ β_i(DΩP)+β_(i+1)(DP) = β_(i−1)(DP)+β_(i+1)(DP).

Hence b≤(h−d−1/d)(1+1/d²)<2h+3−d, contradicting the lower bound on b. This excludes an imperfect left Q in a failure and proves the theorem.
