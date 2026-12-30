# Terminal coefficient rows have full covers with the same head kernel

Date: 2026-10-25T05:48:13+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.

Work over Q or GF(7), with the kernel-three coefficient input and the
shared evaluators using the common ordinary projective domain D=R.
Write H=Hom_B(G,-), and B01=ker(P0->(k,k,0;a=1)). The constructing
graded agent in `2026-10-25-054813-the-projective-domain-has-finite-head-and-one-point-row-prefixes.md` supplies a full projective presentation of H(B01), with
projective dimension one. This note constructs the next two covers;
it does not recheck that supplied presentation.

Let v=j or k be a terminal coefficient vertex, and set lambda=3 or4,
respectively. The coefficient-row module J_v has one basis vector v_i
at each ordinary vertex i=0,1,2. Its a and a' maps are identities,
its b map is zero, and its c,d maps are lambda and1. The coefficient
ideal acts by zero. In particular right multiplication by y is invertible
on its coefficient row, while the simultaneous x,y annihilator is zero.

Define q_v:P0+S2->J_v by e0->v0 and the simple generator->v2.
It is epic. The ordinary projective sources lift. Z maps are zero
because their image would be annihilated by x and y. A maps kill its
row because the target coefficient ideal acts trivially; its two terminal
heads therefore factor through the S2 summand. S2 maps likewise lift.

For R0 maps, the source row is killed, the a head may have arbitrary
image, and the b head is killed by the x,y equations. These maps lift
through the displayed P0. For T' maps, its row is killed by the b'J
equation and the invertibility of x on the complementary coefficient
corner. Its b' image must belong to ker R_y on kv, hence is zero.
Only its terminal omega head can have a nonzero image; this factors
through S2. These are all the first-quotient maps. Since D is ordinary
projective, every second-domain map lifts the ordinary epimorphism q_v.
Thus q_v is a full add(G) approximation.

The kernel has coefficient row T at all three vertices, the b head at
vertex one, and four terminal heads. Explicitly the directed heads in
P0+S2 are

    b,  aa'-s,  ac-lambda*s,  ad-s,  ba'.

The coefficient ideal annihilates s, so their coefficient products are
exactly those of b,aa',ac,ad,ba' in P0. All other products agree as
well. This identifies ker q_v literally with B01. Consequently

    0 -> H(B01) -> H(P0)+H(S2) -> H(J_v) -> 0

is exact. Since pd H(B01)=1, its nonprojective first kernel implies
pd H(J_j)=pd H(J_k)=2. No minimality assumption is needed for this
conclusion. The argument makes no assertion about J_e or fX, whose
right-y kernel and omitted vertex-zero augmentation vector create
additional first-source maps.

## Canonical implications

The [nonsplit row return](2026-10-25-054813-retained-inflated-domains-have-an-infinite-nonsplit-row-return.md) proves infinite global dimension
for every nonzero common domain in add(R+Z+S2+A), including D=R.
The exact constructions above remain valid; none proves finite global
dimension for the whole algebra.
