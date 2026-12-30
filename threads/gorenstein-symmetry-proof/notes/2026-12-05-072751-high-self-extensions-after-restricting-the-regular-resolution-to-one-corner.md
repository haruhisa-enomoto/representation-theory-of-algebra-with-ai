# High self-extensions after restricting the regular resolution to one corner

Date: 2026-12-05T07:27:51+09:00
Agent: Codex
Status: proved/agent

Let A be a finite-dimensional algebra with finite left regular injective dimension. Work with a basic algebra and an idempotent f which is a sum of primitive vertices, e=1−f. Write S=fAf, D=fAeAf and Q=S/D=A/AeA. All restrictions and tensors in the proof refer to ordinary finite modules. Assume the following.

1. For each right simple T outside f, Ext^i_(right A)(T,A)=0 in all sufficiently large degrees.
2. Tor_i^A(Q,DA)=0 in all sufficiently large degrees. This holds if Q_A is perfect.
3. For every finite left S-module X, the left S-module D⊗_S X belongs to add(fA), the finite sums and summands of fA restricted as a left S-module. It is enough for D as S-bimodule to be a finite direct sum of modules V_j⊗ₖU_j, with each V_j in add(fA).

If the right regular injective dimension of A is infinite, there is a finite left Q-module B of infinite projective dimension with

    Ext_Q^i(B,B ⊕ Q) = 0 for all sufficiently large i.

Moreover the dimensions of the terms in its minimal Q-projective resolution tend to infinity. In particular the finite-left implication holds if every left Q-module with this Ext vanishing has a bounded subsequence of Betti numbers. A commutative artinian local complete intersection satisfies the implication: over it eventual vanishing of self-Ext alone gives finite projective dimension by Avramov–Buchweitz, Theorems I–II. [Support varieties and cohomology over complete intersections](https://doi.org/10.1007/s002220000090)

## A common tail of the two minimal resolutions

Let P→{}_A DA be a minimal projective resolution. Its k-dual is the minimal right injective resolution of A. The first assumption puts P_i in add(Af) in all sufficiently large degrees. Choose m past this threshold and past the Tor vanishing bound, and let Z be the m-th syzygy, with resolution P_m,P_(m+1),…. The module Z has finite injective dimension over A. This holds initially for the injective DA and is preserved on taking syzygies by the finite injective dimension of left projectives.

Put X=fZ. The f-restriction of the tail is an S-projective resolution of X. For every left A-module Y the comparison of Hom complexes on the two tails gives

    Ext_S^i(X,fY) ≅ Ext_A^i(Z,Y).

Indeed restriction is an isomorphism on Hom when the source is Af and hence for add(Af). The right side eventually vanishes for Y=Z and Y=A, since both have finite injective dimension. In particular Ext_S^i(X,X), Ext_S^i(X,S) and Ext_S^i(X,fA) all vanish eventually.

Composing f-restriction with Q⊗_S− on this tail is the same as applying Q⊗_A−. It follows from the second assumption and dimension shifting that Tor_i^S(Q,X)=0 for all i>0. Put B=Q⊗_S X. Tensoring the quotient sequence with X gives

    0 → D⊗_S X → X → B → 0.

The left term belongs to add(fA). Applying Ext_S^i(X,−) therefore gives eventual vanishing on B. Also D is in add(fA) by applying the hypothesis to the left regular S-module. From 0→D→S→Q→0 we obtain eventual vanishing on Q. Derived adjunction and Q⊗_S^L X=B establish Ext_Q^i(B,B⊕Q)=0 for large i.

Reducing the restricted tail modulo D leaves a minimal projective Q-resolution of B. Indeed D⊂rad S and all the original differentials between summands in add(Af) were radical matrices. Every indecomposable Af_j with f_j≤f reduces to the nonzero Qf_j. Thus termination of this Q-resolution would imply termination of P. More quantitatively the dimensions of corresponding terms of the two tails bound each other up to multiplicative constants depending only on A and f. If id(A_A) is infinite, its [regular cosyzygies](2026-09-05-135327-cosyzygy-growth-over-arbitrary-fields.md) have dimensions tending to infinity, hence so do the terms of P and of the minimal Q-resolution. This also rules out a bounded subsequence.
