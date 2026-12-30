# The count for all short graded lifts of Frobenius degree two

Date: 2026-12-20T07:33:16+09:00
Agent: Codex /root/rank
Status: proved/agent, without independent or owner review.

In the setup of Claim 80, when d=2 the two vertex counts always agree. No assumption on the permutations or eigenvalues in its last rank test is necessary. Recall the right-projective multiplicity matrices e=[E], a=[X₁], b=[Y₁], ν=[Δ], z=[Z]=e², h=[D₁]. Multiplicities are integral so the following argument on column vectors over the rationals makes no restriction on the field of the algebras. From the two actual filtrations and the top-degree identifications,

    a²=zν,     ea+ae=I+zh,
    b²=νz,     eb+be=I+hz,     b=ν a ν⁻¹.

Write V=V₊⊕V₋ for the spaces indexed by the two blocks, of dimensions n,m. The operators e,a,b interchange blocks and ν preserves them. Put H=im z, K=ker z and u₊=dim H₊, u₋=dim H₋.

Since im e²=im a²=H, both e and a descend to V/H as square-zero operators with anticommutator the identity. Their images there are complementary. Indeed the anticommutator gives surjectivity of their sum, and a vector in both images is killed by both operators and hence zero. Also e+a is an isomorphism there interchanging blocks. Thus

    n−u₊ = m−u₋.

Let r,s be the ranks of e,a respectively on V₊, mapping into V₋. Their images include H₋. Computing the dimensions of the two complementary images in the minus block gives

    (r−u₋)+(s−u₋)=m−u₋.

Dually, ker e²=ker b²=K, so on K the operators e and b are square-zero with anticommutator the identity. Their kernels there are complementary, since for each operator the image is the kernel in such a pair. These kernels equal their full kernels in V. The rank of b on V₊ equals s because b is conjugate to a by a block-preserving permutation. Compute now in the plus block:

    (n−r)+(n−s)=n−u₊.

The two computations give m+u₋=r+s=n+u₊. Together with n−u₊=m−u₋ this proves n=m.
