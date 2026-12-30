# The negative Euler determinant for different multiplicities on the two orientations

Date: 2026-11-19T16:40:41+09:00
Agent: /root/endomorphism (construction and elimination), /root (replay)
Status: proved/agent. Exact integer computation for the displayed parameters. No independent proof audit or owner check.

**Correction to the Euler calculation.** The [corrected sixth-leaf arithmetic](2026-11-19-202438-corrected-euler-determinants-for-the-ordered-five-site-profiles.md) supersedes the numerical values obtained here from the ordered six-type contraction, including any lower-order reductions of that matrix. The cyclic and bar comparisons use the original module data.

Use the [two-sided framed star](2026-11-19-154719-leaf-factors-on-both-sides-of-the-five-component-construction.md) over ℚ. Put F_ij=1 for i<j, with all other entries zero, and E=F+Fᵀ. Each of the twenty old arrows has one bottom and one parallel upper brick P. On the three leaf labels 4,5,6 the right multiplicity matrices are R₄=E, R₅=R₆=F. For the left multiplicities take L₄=L₅=2F+4Fᵀ and L₆=2F+3Fᵀ. Retain two diagonal P's and two diagonal packets at each vertex. The projective/injective and source-to-sink counts are

    H=diag(1,2,3,2,3),
    J=[[2,3,3,0,1],[0,2,1,2,3],[0,3,2,1,3],[1,1,0,2,1],[1,2,0,0,2]].

The old Euler determinant is −1. In the earlier packet elimination each new leaf row agrees with the other two away from the leaf columns and has one extra on its own leaf column. Thus the small contraction is

    K=[[-10,3,1,2,2,2],[-5,1,0,1,1,1],[1,0,0,0,0,0],
       [-14,3,0,3,2,2],[-14,3,0,2,3,2],[-14,3,0,2,2,3]].

Write I for the order-five identity. In V put V₀₀=2I, V₁₁=J, V₂₂=H. Its first block row ends in the three R_l and the last three block rows start with L_l. All other blocks are zero. The determinant in question is det(I₃₀+(K⊗I)V). Put L=Σ_l L_l, R=Σ_l R_l and D=Σ_l R_l L_l. It also equals the determinant of

    [ I+2L,          3J,      −10I−H ]
    [ L,             I+J,     −5I    ]
    [ 2RL+D−2I,      3RJ,     I−14R  ].

Indeed, write the original variables as x,y,z,u₄,u₅,u₆. Adjoin w=Σ_l R_l u_l by an identity pivot. Eliminate z=−2x−w, followed by u_l=(28I−2L−L_l)x−3Jy+14w using the corresponding identity blocks. In the three remaining equations set t=w+2x. These unit determinant operations give the displayed matrix in x,y,t.

The [verification program](../../../experiments/cartan-determinant-counterexample/verify_asymmetric_leaf_determinant.py) constructs the order-30 matrix directly and checks that its exact determinant equals the last of the fifteen leading minors of the reduction. Replay with `uv run python experiments/cartan-determinant-counterexample/verify_asymmetric_leaf_determinant.py`. The integer certificate records the parameters, both software versions and the leading minors. The last three minors are 73617587, −352506541 and −1. Any of the [Kronecker middle components](2026-11-19-161549-kronecker-components-supply-independent-triangle-products.md) with Y=(1,1) contributes the zero contraction through its Cartan inverse, so these adjoining operations preserve the displayed sign.

The profile with one additional source-simple upper S_i⊗DX_j on each increasing arc uses V₁₀=N=F, with

    H=diag(3,0,3,3,4),
    J=[[2,1,1,0,1],[1,2,1,1,0],[1,0,2,0,0],[1,0,1,2,2],[1,0,0,1,2]].

The modification adds (3N,N,0,3N,3N,3N) to the first column of (K⊗I)V. In the order-15 reduction it adds 3N,N,3RN in the first block column and changes no other blocks. Full and reduced integer determinants are again −1. The last three leading minors of the reduced matrix are 9723466, −83018581 and −1. The same replay verifies this second profile.

A third allocation with one extra brick on the increasing edges has a separate [order-five reduction and signed certificate](2026-11-19-164041-sharp-scalar-budgets-for-the-incident-brick-coordinates.md). All three profiles are replayed by the same verifier.
