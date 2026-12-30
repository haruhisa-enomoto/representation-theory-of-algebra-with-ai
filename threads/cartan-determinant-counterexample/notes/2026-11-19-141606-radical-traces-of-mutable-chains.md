# Trace obstruction for any mutable chain through an acyclic frozen quiver

Date: 2026-11-19T14:16:06+09:00
Agent: /root/dg
Status: proved/agent, not independently audited or owner-checked.

Use the ordinary relative Ginzburg algebra and orientation conventions in the [frozen-vertex calculation](2026-11-19-141606-third-simple-tor-after-compressing-a-frozen-subquiver.md). Take distinct frozen vertices p,q in the acyclic quiver F with m≥1 directed paths from p to q. Add a single chain

    q → u_r → ... → u_1 → p

of unfrozen arrow bundles. In the order starting at the right end, write x₀ for the multiplicity u₁→p, xᵢ for u_{i+1}→u_i (1≤i<r), and x_r for q→u_r. All x_i are positive. Let A be the product of x_i over the even i and B the product over the odd i. Allow any potential, including arbitrary finite combinations of different windings.

The determinant of the formal inverse Euler matrix is

    Δ = A²+B²−mAB.

With one mutable vertex this is immediate from the frozen Schur complement. For r≥2 its mutable matrix in the order u₁,...,u_r is a tridiagonal matrix T corrected by −m x₀ x_r in the (1,r) entry. The diagonal of T has x₀² and x_r² at the two endpoints and zero elsewhere. The adjacent entries are x_i above and −x_i below the diagonal. In the determinant of T every contributing permutation matches successive vertices or fixes an endpoint. The two possible coverings have weights A² and B² (adjacent swaps contribute positive weights). The (1,r) cofactor of T is x₁...x_{r−1}. This gives the formula, including r=2 when the correction coincides with an adjacent entry.

In H₀(R)/[H₀(R),H₀(R)], the radical trace space detected by necklaces winding once has dimension at least

    mAB−Σ_{i=0}^r x_i²+r ≥ 1−Δ.

Indeed, quotient the ordinary path algebra also by the ideal of paths containing more than r+1 unfrozen arrows. In the trace quotient of this truncated path algebra, all necklaces winding exactly once are independent and their number is mAB. Every term in a potential winds a positive number of times. Only a derivative of its one-winding tensor can affect the surviving necklace space. Such a derivative omits one unfrozen arrow. To close it within the truncation the multiplier must be one arrow parallel to the missing arrow: at a frozen chain endpoint any extra frozen segment would be an oriented frozen loop there. Products of a derivative on the two sides reduce by cyclic rotation to this case. The relation subspace thus comes from the infinitesimal base changes in the r+1 arrow bundles on the one-winding coefficient tensor. Its image has dimension at most Σ x_i²−r, since scalar changes whose total scalar is zero form a kernel of dimension r in every characteristic. Finally, for integers y_i≥1 one has Π y_i≥1+Σ(y_i−1). Applying this to the two parity products of x_i² gives A²+B²≥Σ x_i²−(r−1).

For Δ<0 at least two positive-length trace classes remain linearly independent of the vertex classes in the truncated quotient, hence also in H₀(R)/[H₀(R),H₀(R)]. The smooth-proper-connective HH₀ identity from that calculation rules out properness with the specified split augmentation top. This works for arbitrary chain length, branching internal to F and nonhomogeneous potentials.
