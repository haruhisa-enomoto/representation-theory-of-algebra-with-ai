# Alternating bar cycles under operations of arbitrary arity

Date: 2026-11-19T14:16:06+09:00
Agent: /root
Status: proved/agent, not independently audited or owner-checked. Any field. This extends the variable-successor argument of /root/transport in the [two-head construction](2026-11-19-141606-two-diagonal-products-and-an-anisotropic-ternary-return.md).

Let R be a proper connective augmented dg algebra over a split vertex algebra E. Suppose H₀(R)=E. Use a strictly unital minimal homological model on H=H_*(R). Let Q be the reduced vector space H_+ modulo the span of the outputs of all reduced operations on positive inputs, including the binary product. Fix two different vertices 1 and 2, homogeneous U⊂(H_p)_12 and v∈(H_q)_21, p,q≥1, such that U projects injectively to Q and v has nonzero image there. Write h_ij(n)=dim(e_i H_n e_j) and D=p+q+2. Set

    c = sum_{k≥1} (h_11(kD−2)+h_22(kD−2)
                   +h_12(kD+p−1)+h_21(kD+q−1)).
    b = dim U − c.

If b≥1 then for each t≥1 the (1,1) simple bar has at least b^t independent classes of total degree tD. Finite total simple Tor therefore requires dim U≤c. The condition uses only the indicated possible output degrees; any other homology and operations remain unrestricted. In a coefficient return algebra these classes give endpoint Tor in degree tD−2 by bar comparison.

Indeed construct words u₁|v|...|u_t|v with u_i∈U. Require every consecutive block of at least two letters to have zero higher product (including its binary product). Suppose a valid prefix has been chosen. Appending u,v adds blocks ending at the new u or at the final v. Each such block contains the new u exactly once, so its zero condition is linear in u for the fixed prefix. For length 2k the two possible output Peirce blocks are diagonal and their degrees are k(p+q)+2k−2. For length 2k+1, k≥1, they are off-diagonal in degrees kD+p−1 and kD+q−1 respectively. Hence all new conditions together have rank at most c, uniformly in the prefix. Choose b independent extensions at each prefix. The resulting tensors are independent by induction: separate distinct old prefixes by dual linear functionals and then use independence among the chosen successors. These words are cycles in the reduced two-sided bar. Project every tensor letter to Q; each face of a reduced boundary has at least one output of a reduced operation and maps to zero. Our selected tensors survive independently under projection, proving the bound.

Here is its determinant consequence allowing arbitrarily high arities. Suppose there are just two vertices, p,q even, and the only positive homology allowed is U=(H_p)_12, kv=(H_q)_21, the two diagonal blocks in degrees kD−2, and the forward (1,2) blocks in degrees kD+p−1, k≥1. Suppose U,v satisfy the preceding hypothesis. Write a,b′ for the total dimensions of the two higher diagonal families and w for the total of the forward higher family. Then

    det Euler(R) = (1+a)(1+b′) − (dim U−w).

If this determinant is −1 then dim U−c=ab′+2. Thus the simple Tor dimensions are at least (ab′+2)^t in degrees tD, for every possible choice of the higher operations. In the relative bar construction from a two-stage L of determinant +1 the sign of the ordinary realization agrees with this determinant for the homology of R: H_(i+1)(R_+)=Tor_i^L(Y,X), so its Euler matrix is the identity minus the matrix of pairwise Euler characteristics. In particular activating higher operations at more positions of these same degree families cannot repair a negative example.
