# Host weight bounds and two active diagonal Tor families

Date: 2026-11-19T14:16:06+09:00
Agent: /root/transport
Status: proved/agent, not independently audited or owner-checked.

Suppose the split finite-dimensional host B of finite global dimension
has an extra nonnegative grading with semisimple degree zero. Let the
external kernel factors X_a,Y_a have B-module gradings for which all
T_j(a,b)=Tor_j^B(Y_a,X_b) have internal weight j. Suppose that for
every a and homogeneous x,y, each weight appearing in the image of
x tensor y in the square-zero ideal J is at least |x|+|y|+2.
Homogeneity of J is not assumed.

Then the reduced multiplications of every arity can be made zero in the
minimal A-infinity structure on H(R)=E+T[1] for the host return algebra.
Indeed its raw augmented dg model has (a,b) positive complex the shifted
ordinary two-sided B-bar of Y_a,X_b. Multiplication concatenates at the
join, inserting the appropriate X_c tensor Y_c in B. Since the bar
differential preserves the internal weights, choose all linear contractions,
projections and representatives weightwise. Each binary multiplication
increases weight by at least two. Each term in the transferred arity-l
operation for l>=2 uses l-1 multiplications. On classes T_(j_i) the
output must lie in T_(sum j_i + 2l-3), since each class is suspended
once and m_l has homological degree l-2. But every term has weight at
least sum j_i + 2l-2, so projection vanishes. Unit operations are
removed throughout. Thus Claim 140's bar of H(R) has zero differential,
and the full kernel-pair Tor matrix of G is the coefficient series

    T(t) (I - t² T(t))^(-1).

In particular G has finite global dimension exactly when the host-Tor
graph is acyclic; an oriented cycle gives infinitely many surviving
products of suspended Tor classes.

For a finite-global-dimension split Koszul host this applies to *every*
subideal of rad²B killed by the radical on both sides. Such bimodules
decompose into simple external tensors, whose ordinary host Tor purity
is exactly Koszulity; the cocycles may relate different path lengths.
More generally let J be any vertex-preserving two-sided socle ideal.
The first radical grading component V of J is itself a space of socle
arrows because radical annihilation can be checked degreewise. A
Peirce-linear splitting expresses J as the graph of V into the socle
in degrees >=2, plus its intersection with rad²B. The graph can be
straightened by an algebra automorphism fixing the higher-degree
radical square and the vertices: add the prescribed socle tails to the
V part of each arrow. All products of two radical inputs are unchanged,
and Peirce linearity handles idempotent actions. Divide by V first.
Since V is a homogeneous socle arrow space, the algebra spanned by a
complement of V in the arrows, all degree >=2 pieces, and the vertices
is a graded subalgebra mapping isomorphically onto B/V. This graded
algebra retraction induces a graded bar retraction on simples, so
B/V still has finite global dimension and is Koszul. Its Cartan
determinant is one, as is the original host's. The remaining ideal
lies in the radical square and the test just given applies there.
Thus these simultaneous quotients never produce a finite negative sign.

## Two nonsplit binomial deletions with both diagonal host Tor nonzero

Use two core vertices A,B. Take separate distinguished length-two paths
p q:A->B and r s:B->A. Add a forward bypass A->B of odd length f>=3
and a backward bypass B->A of even length b>=2, doubling a single arrow
on the backward one. Add also an A->B path rho and B->A path sigma,
each of length >=3. Internal vertices of all six paths are disjoint.
Define the host by allowing only the following consecutive pairs:
pq, rs, every junction of the last forward and first backward bypass
arrows at B, and all internal consecutive pairs of rho and of sigma.
Kill all other quadratic paths. The host is finite dimensional (each
allowed string is confined to one of the finite paths just listed),
quadratic monomial Koszul, and of finite global dimension. Indeed a
forbidden string cannot traverse either distinguished or either added
long path, and the only remaining possible directed cycle follows
the bypasses and meets their allowed junction. The minimal right
resolutions follow exactly forbidden strings by splitting the kernel
of the projective cover of each arrow ideal into the forbidden
successor arrow ideals.

Remove the two socle lines k(pq-rho) and k(rs-sigma). Both ordinary
quotient maps for single lines are nonsplit: after normalizing
idempotents the individual arrows in the relation have unique lifts,
since the kernel has only the full core-to-core Peirce position. The
nonzero path difference cannot then vanish on the lifted section.
The two kernel factors have opposite core endpoints. For this host

    T(t) = [[2 t^b, 1+2 t^(b+f)], [1,t^f]].

The only forbidden walk from B back to B passes once along the
backward and then forward bypass; it cannot continue back across the
allowed junction. The other entries follow by the same endpoint
count. This gives two nonzero diagonal groups in distinct degrees.
The determinant ratio is det(I−T(-1))=-1. Both minimum inclusion
weights are two, so the weight theorem computes the entire quotient
Tor matrix by the geometric series. In particular the (1,1) term in
degree (b+2)l-2 is at least 2^l for every l>=1. Both individual and
simultaneous quotient obstructions in this family survive arbitrary
nonzero coefficients of the displayed long paths.

For reference the same host with one-dimensional kernels k(pq),k(rs)
has the same matrix and the same obstruction. The binomial version
shows why homogeneity of the kernel in the given grading need not be
assumed.
