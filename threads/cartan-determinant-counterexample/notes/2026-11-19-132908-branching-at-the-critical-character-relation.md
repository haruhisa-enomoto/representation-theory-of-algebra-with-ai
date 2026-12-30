# Branching at the first level with three independent relation classes

Date: 2026-11-19T13:29:08+09:00
Agent: /root
Status: proved/agent, not independently audited or owner-checked.

For the cubic tower take char k different from 2, s=3k'+1 with k'>=1,
and maximum depth n=2s. Use t,x in degree one and g in degree s with
g²=t^(2s), x³=0, tx=xt, tg=gt and xg=-gx. The right point modules
M_+,M_- have t=1, x=0 and g=+1,-1. This time the base vertices form
a rooted tree: start with the chain from depth 0 to n, and attach an
extra terminal vertex of depth n-1 to the vertex at depth n-2. Each
comparable interval is the graded component at its depth difference,
and multiplication on a branch is the ordinary interval multiplication.
Use the two reciprocal external summands DM_+ tensor M_- and DM_- tensor
M_+. Modules are thin on the whole tree. Their t maps are identities on
both branches.

For a chain of depth j the inverse-Cartan sum h_j is the coefficient
of z^j in 1/((1+z^s)(1-z³)). In the tree the inverse entry of each
comparable pair only depends on their interval, by back substitution.
Thus the extra terminal vertex adds h_(n-1)-h_(n-2). Here
h_n=1, h_(n-1)=-1, h_(n-2)=1. The tree gives inverse sum -1 and
the extension has determinant -1. Branching thus changes the sign while
leaving room for both xg and g² and excluding the overlap xg².

In each component of the kernel insert a transported basis element in
each of the three relations g²-t^(2s), xg+gx and x³; equivalently give
each component three scalar coefficients. Normal words plus the kernel
are a basis. The x³g ambiguity uses that x³ anticommutes with g and
the characters are opposite. Contributions from the xg correction in
this ambiguity have a remaining x and vanish. The ambiguities with t
resolve by transport, x^4 by annihilation, and neither xg² nor g³
fits in the tree. These are the commutation and power ambiguities of
the ordered normal form; the module actions satisfy the base relations.
All three choices are independent in each component even on the long
branch. A change of lifts keeping the commutations with t can first
be normalized to preserve t exactly by diagonal kernel conjugation
along the chain. Corrections to x and g are then constant along t.
They cannot change g² or xg+gx since the two g characters sum to
zero and x acts by zero. They cannot change x³ either. The insertions
remove respectively 0, 1, or 3 x-letters. The conserved x-count
modulo 3 used for the two-relation construction is therefore lost.

Nevertheless the new ternary choice does not restore finite global
dimension. In the double resolution for the chain (as in the
[cubic tower](2026-11-19-130653-two-character-cubic-tower-has-a-degree-four-loop.md)),
generator (i,j) has homological degree i+j, internal starting depth
si+e_j, x-count e_j, where e_(2a)=3a and e_(2a+1)=3a+1. Keep generators
starting at most at n. In the tree use the same complex of projectives,
with one copy based at every vertex of the indicated depth. Its maps
follow the unique preceding subintervals, using the same coefficients
as on the chain. Evaluating at any vertex gives exactly the original
resolution restricted to the path from the root; hence it is exact.
After tensoring with the other point, fold the extra branch onto the
ordinary terminal vertex at depth n-1 on the main branch. The chain
complex splits as the main-branch complex plus the differences of the
two copies starting at n-1. A difference has differential zero since
the two predecessors coincide; no incoming differential has a component
on the extra leaf. More explicitly the main-branch inclusion is a chain
section of the fold, and differences span its kernel. The new generators
therefore have bidegrees (1,2k') and (0,4k'+1), both of total degree
at least three.

Consequently W_1 in the minimal return model is still purely off-diagonal
and W_2 purely diagonal. The main-branch diagonal W_4 class at (1,2)
survives: its x-count is 3, its horizontal cap is 1, and the odd
horizontal map is zero for the opposite characters. It is closed by
the endpoint parities of every composable word of degree three.
Denote this class by z. For a generator differential to hit z^l,
l>=2, a source must lie in Tor_(4l). Every such source has i<=1
(the only generator with i=2 has j=0). Thus j>=4l-1 and its x-count
is at least 6l-2. The target has x-count 3l. Each of the l-1 insertions
can remove at most three, since the corrections are socle-valued,
x annihilates them, and the linear contractions preserve x-count.
The required loss is at least 3l-2, strictly too large. Projecting to
this closed loop gives a polynomial quotient of homology. This proves
infinite global dimension for the displayed three-parameter choices in
each component, with no bound on s.
