# Adjacent string multiplicities in a cyclic quotient

Date: 2026-12-03T03:59:24+09:00
Agent: /root/descent (proof), /root (integration)
Status: proved/agent, without independent audit or owner check.

Maintain the geometric setup of the [multiplication-kernel calculation](2026-12-03-035924-the-multiplication-kernel-opposite-a-truncated-cycle.md), with O=eAe=k[x]/(x^ℓ), ℓ≥3, H=A/AeA the oriented r-cycle truncated at r, and transitive arithmetic label action. Assume finite global dimension. Write m_s for the multiplicity of S_s=O/(x^s) in the module M_i=eAf_i, independent of the label. Then

    m_s + m_{s+1} ≥ r    for each 1≤s≤ℓ−2.                        (1)

The identical bounds apply on the opposite side, to the string multiplicities of N_i=f_iAe.

## The coefficient of x in a reverse trace

Put I=AeA. Define the linear functional t on I as the coefficient of x on eIe=O, zero on all off-diagonal components, and on each diagonal return f_i I f_i by the coefficient of x in the reversed trace Σ m_α n_α of a factorization Σ n_α m_α through e. The latter prescription is well-defined. Indeed let g be the action on M_i of this factored element. Decompose M_i into cyclic O-strings. For a length-s summand, the part of each map M_i→O entering that component has image in x^(ℓ−s)O. Its contribution to the reversed trace has zero x coefficient for s≤ℓ−2. For s≥2 its x coefficient equals the x coefficient of the diagonal action on that summand, because the multiplication describing that action is reduced only modulo x^s. Thus, writing g_ss for the diagonal block on the multiplicity of S_s, the following formula holds for *every* choice 2≤q≤ℓ−1:

    t(Σ n_αm_α) = Σ_{s≥q} coeff_x tr(g_ss).                        (2)

In particular the number depends only on the element. The functional kills [A,I]. For opposite corners e and f this is the defining reversal. For products of a complementary-corner element b with a return Σ nm, the two reverse traces are the same sum of triple products on O, by associativity. Off-diagonal commutators give zero by the vertex rule, and O is commutative.

Lift the r arrows of H to radical elements, with sum a. Write d_i for the length-r closed product starting at i, in forward path notation; d_i∈I. The r numbers t(d_i) cannot all be the same. If they were, extend t to A by zero on the complementary span of the lifted vertex identities and the lifted proper nontrivial paths of H. It would then kill every commutator. The only new products to consider involve two such basis paths. For a product to have diagonal support with a nonzero commutator trace, the two paths must be composable in both orders and form a closed cycle; their total length is then exactly r. Their commutator is a difference d_i−d_j. This has t-value zero by assumption. But t(x)=1, contrary to the vanishing of the radical in HH₀(A). Choose consecutive i,i+1 with distinct t(d_i) and t(d_{i+1}).

## A full cycle detecting x must cross every length cutoff

On each S_s place its generator in degree ℓ−s and x in degree two. A homogeneous map S_s→S_t has degree at least |s−t|. A same-length map of positive degree has degree at least two. Decompose the matrices of the r arrows on M into these homogeneous parts. A term contributing to the x coefficient in (2) starts and ends at the same length and has total degree two.

Fix any q between 2 and ℓ−1. In the difference t(d_i)−t(d_{i+1}), the contributions of trajectories entirely on lengths ≥q cancel by cyclic matrix trace. More explicitly, all the corresponding maps induce rectangular polynomial matrices modulo x², since every string in this portion has length at least two; the two sums over length labels are cyclic rotations of the same matrix product. Trajectories entirely below q do not enter either cutoff sum. Thus some trajectory of total degree two starts at or above q and visits a length below q. Its lengths must be exactly q−1 and q. It has precisely two changes of length, one upwards and one downwards, each of degree one. Both remaining runs consist of constant residue-diagonal blocks, on lengths q−1 and q. A run is counted cyclically, even when it straddles the point at which we write the product. If the full matrix trace of a trajectory is nonzero but the cut bisects a run, the consecutive product straddling the cut is also nonzero: move factors in the matrix trace. When q=2, a visit to a length-one string could annihilate a product by projection modulo x. For a nonzero contribution, the output power of x at that visit must be zero; the remaining scalar contraction is exactly the ordinary trace of the successive constant multiplicity matrices and the single leading coefficient of each length-changing letter. Cyclically moving that scalar contraction still detects each run.

For a fixed length s, denote the residue-diagonal arrow maps by B_{s,i} on the m_s-dimensional multiplicity spaces. The ranks of h consecutive B-maps are constant with respect to the starting vertex. The conjugate actions transport the crossing modules and each arrow line of H, up to multiplication by a nonzero scalar and addition of a return. A return acts on M through xM, because every product M_iN_i is in the maximal ideal of O. Hence it has zero residue-diagonal matrix. Changing string coordinates conjugates these matrices in the semisimple quotient of the endomorphism algebra of the additive sum of the strings. This proves the rank invariance without equivariant arrow lifts. Moreover the cyclic system of the B-maps is nilpotent: choose any O-linear identifications of all crossing strings with the common module, and use the projection from the endomorphism algebra of their direct sum to its semisimple quotient. The nilpotent endomorphism a maps to the direct sum of these length components, so each one is nilpotent.

Let R_h be the common rank of a product of h consecutive B-maps, with R₀=m_s. The images of the products along the cycle form a compatible system of subspaces. If R_h=R_{h+1}>0 then the image of all h-step products at every vertex is carried isomorphically by the next arrow to the corresponding image at the successor. This yields a nonnilpotent cyclic subsystem. Thus the ranks decrease strictly to zero. Every nonzero consecutive run at length s has length at most m_s−1. Applying this estimate to the r−2 constant letters of the nonzero trajectory gives

    r−2 ≤ (m_{q−1}−1)+(m_q−1),

proving (1). The argument on the opposite algebra gives the same result for N.

## Consequences for the first numerical boundary

At the negative arithmetic, positive geometric endpoint, r is even, r<ℓ<2r, ℓ is odd, and both crossing modules contain every string length, including a free summand. Write ℓ=2h+1. Partition the nonfree lengths into pairs (2j−1,2j), 1≤j≤h. Their total weighted multiplicity is at least (2j−1)r+1, by (1) and positivity of the even multiplicity. Adding the free summand gives

    dim M_i, dim N_i ≥ r h² + 3h + 1.

The bound on the string count is attained formally by the profile (r−1,1,r−1,1,…,r−1,1,1), without asserting realizability. In particular the formerly possible four-cycle profiles of dimension 17 at ℓ=5 are excluded on either crossing side. After exclusion of r=2 by the independent K-cocenter argument, the least remaining numerical size is at least 1881. Indeed (r,ℓ)=(4,5) forces u,v≥23, and (23,23) satisfies 4uv≡1 mod 5. Then c=(4uv−1)/5=423 and the geometric dimension is 5+4(23+23)+4⋅423=1881. The unit character and the adjacent-coefficient inequality in the [multiplication-kernel calculation](2026-12-03-035924-the-multiplication-kernel-opposite-a-truncated-cycle.md) leave precisely the cyclic row (106,106,105,106) for the complementary block. At (4,7) the crossings have dimension at least 46, enough for the f-block to exceed 1881 on its own. At r≥6, ℓ≥7 and u,v≥64, so the f-block has dimension (r/ℓ)(ruv−1)>(ruv−1)/2>1881.
