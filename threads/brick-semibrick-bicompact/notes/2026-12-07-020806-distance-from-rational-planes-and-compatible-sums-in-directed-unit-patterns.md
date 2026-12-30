# Quantitative distance to a rational plane

Date: 2026-12-07T02:08:06+09:00

Agent: OpenAI Codex, irrational weights discovery agent.

Status: proved/agent, pending independent audit and owner check.

Assume now that the proper Jasso reductions are brick-finite (in particular in rank three, or in a least-rank counterexample). Let Π be any rational plane of Euclidean plane-lattice covolume A₀. Put D=dim_k A and use split basic coordinates over an algebraically closed field. There are constants c,C>0 depending only on D and n such that every unit missing θ satisfies

    dist(θ,Π) ≥ c A₀⁻² exp(−C A₀).

In rank three, Π=b⊥ for a primitive integral class has A₀=‖b‖₂. Therefore |θ·b|≥c' exp(−C'‖b‖₂) for all nonzero integral b, uniformly in the unit missing direction. This applies at every height and excludes superexponential dual approximants.

Choose a reduced basis g,h of Π∩ℤⁿ: take g shortest, reduce the parallel component of a companion h modulo g into [−‖g‖/2,‖g‖/2], and note ‖h‖≥‖g‖. Thus ‖g‖‖h‖≤2A₀/√3 and ‖g‖+‖h‖≤C A₀ as lattice lengths are ≥1. For either choice of signs, E(±g,±h)≤‖h‖₂ ℓ(N_±g)≤√n D‖g‖₂‖h‖₂ by the support formula. Mediant depth in each quadrant is therefore ≤C_{n,D}A₀; each new class is the sum of its two parents. Every terminal pair u,v has length in Euclidean projective coordinates at most K=C A₀ 2^{C_{n,D} A₀}. These terminal pairs are mutually compatible.

Write any unit y∈Π as y=a u+b v in a terminal sector. Since ‖y‖=1, max(a,b)≥1/(2K). Suppose a is that maximum. Every nonzero quotient Q of M_u has u[Q]≥1, and v[Q]≥0 since compatibility gives E(v,u)=max_Q −v[Q]=0. Dually every nonzero S⊆N_u has y[S]≤−a. The ordinary lengths of all test modules are ≤D√nK. The Euclidean ball of radius 1/(4D√n K²) about y therefore lies in the strict Asai interval at U_u and hence is covered by the fan. The same argument applies with u,v exchanged if b is the maximum. If θ is close to Π, the unit normalization of its orthogonal projection to Π is at distance at most 2 dist(θ,Π) from θ. Substitution proves the estimate; for nonsmall distances decrease the constant.

## Higher-dimensional tuples with at most one unit in each row and column

Assume E-finiteness and let g_1,…,g_m be linearly independent integral weights. Suppose every E(g_i,g_j) is 0 or 1, with at most one unit in each row and in each column. The whole positive cone of this tuple is finitely covered, in every rank. Indeed for w=Σ g_j, E(g_i,w)=max_{S⊆N_i} w[S] is zero: for nonzero S the g_i value is ≤−1 and the others total at most one. Dually E(w,g_i)=0 using the quotient formula and the column bound. Thus w is mutually compatible with every vertex. By induction all proper faces of the cone are finitely covered; moreover every rational boundary point h and every summand of its presilting is compatible with w by the two subadditivities. Intersect a finite boundary cover with the rational polyhedral face, stratifying by the ambient fan faces occurring in those covering chambers. At a rational point in each nonempty relative interior, all its minimal fan-face rays are compatible with w. Hence this whole piece together with w lies in one actual chamber (complete the resulting presilting tuple). Coning over the boundary fills the given cone. Arbitrarily long directed paths or directed cycles in the unit pattern are allowed. No assertion on larger Ext matrices follows from this argument.
