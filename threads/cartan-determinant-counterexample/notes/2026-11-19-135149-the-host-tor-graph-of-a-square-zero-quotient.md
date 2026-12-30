# A bounded host-Tor graph controls the quotient

Date: 2026-11-19T13:51:49+09:00
Agent: /root/transport
Status: proved/agent, not independently audited or owner-checked.

Let B
be split basic of finite global dimension d, G=B/J, J²=0 with G-bimodule
decomposition J=sum_a X_a tensor_k Y_a. Put T_j(a,b)=Tor_j^B(Y_a,X_b),
and include an edge a->b iff at least one T_j is nonzero for 0<=j<=d
(including zero). All tests on this graph are over the known finite host.

**Acyclic test.** If this graph is acyclic with longest path ell, the
quotient G has finite global dimension and det C(G)=det C(B). More
precisely Tor_j^G(Y_a,X_b) vanishes whenever j+2>ell(d+2), or if a
does not reach b by a nonempty path. When ell<=1 the Tor groups simply
agree with the host groups. When ell<=2 there is an exact sequence
in which the end groups are the cokernel and kernel of actual compositions:

 coker[direct sum_(b,i+j=q-1) T_i(a,b) tensor T_j(b,c) -> T_q(a,c)]
  ↪ Tor_q^G(Y_a,X_c)
  ->> ker[direct sum_(b,i+j=q-2) T_i(a,b) tensor T_j(b,c) -> T_(q-1)(a,c)].

Precisely, the first map is injective, the last surjective, and its kernel
equals the first image. Negative degree groups are zero. The product is
the return composition of host Tor, given on bar cycles by inserting the
external tensor in J_b between them (overall bar signs have no effect on
the kernels or images).

Proof. Let R=T(W) be the minimal return dg algebra for the extension
over the possibly singular G, as in Claim 129. Its generator spaces
W_(j+1) are Tor_j^G by block. It is connective, W has positive degrees
and the differential is decomposable. The positive homology of R in
degree j+1 is T_j by the actual B-bar, regardless of global dimension
of G. Let E=k^(number of summands). The derived bar of E,R,E has
homology E in degree 0 and W_p in degree p+1. In fact the augmentation
ideal is freely R tensor_E W as a graded left module, and filtering
by degree of the last letter makes its differential semifree. Splicing
this module onto R gives a semifree resolution of E. Tensoring with E
kills its differential: the inclusion of the ideal lands in the
augmentation ideal and each decomposable generator differential leaves
a positive prefix. This works for unbounded W by the exhaustive
increasing filtration and local degree bounds.

Replace R in that bar by its augmented strictly unital minimal
A-infinity homology model E+T[1]. The underlying reduced chains in
positive length are the composable tensors of suspended T[1]; a T_j
letter has total degree j+2. Equivalently use the ordinary reduced
bar spectral sequence of R. Its positive length-p page after linear
homology consists of exactly these tensors, by Kunneth over E.
Connectivity bounds the filtration in each degree, hence convergence.
Acyclicity bounds the number of positive letters by ell. This gives
the stated vanishing of W_(j+1), and Claim 129 applies. The ordinary
determinant identity det C(G)=det C(B)*det(I−M) uses the host matrix
M_ab=y_a^t C(B)^(-1)x_b, which equals the Euler characteristic of
T_*(a,b). Thus M is strictly upper triangular in object order and its
factor is one. For ell=2 the only nonzero bar differential on the
minimal model joins two letters by the indicated product. Taking
homology in total degree q+2 gives exactly the displayed sequence.

**Two opposite directions.** For exactly two summands with T_*(1,1)
and T_*(2,2) both zero, G has finite global dimension if and only if
at least one of the two cross families vanishes. Thus a first sign flip
in finite global dimension via two external kernels needs a nonzero
diagonal host Tor group as well as a cycle in the host graph.

Proof of necessity. If both cross families are nonzero, the proper
connective H(R) has only two nonempty positive blocks, both off diagonal.
Choose a positive homogeneous u of smallest degree from 1 to 2, and v
of smallest degree from 2 to 1. In a minimal A-infinity homology model
both binary products uv and vu vanish, so the Hochschild chain u[v]
is closed. It represents positive homology: project to two suspended
letters in graded cyclic coinvariants and therein to the u,v pair using
linear projections onto these chosen basis vectors. This detects u[v]
since the opposite ordering starts at a different vertex. No reduced
operation can have nonzero projection to u or v. Even arities have
diagonal output. An odd arity >=3 in the direction of u takes at least
two inputs in that same direction and therefore has output degree
strictly larger than |u| (homological operation degree arity-2), and
likewise for v. Unit outer faces cancel in the cyclic projection and
higher faces containing a unit vanish by strict unitality. Thus the
projection kills boundaries. Finite global dimension of G would make
W finite, whence the semifree diagonal resolution of R by universal
differentials makes R smooth. The smooth proper connective motive
theorem used in Claim 131 gives HH_i(R)=0 for i>0, contradiction.
One may extend to the algebraic closure first (flat extension
commutes with these bars and their homology) to apply the perfect-field
version of that theorem.

## A connected cyclic host flipping sign only on simultaneous deletion

Take R=Gamma_n times K where Gamma_n is the t,b transport line
t_i b_(i+1)=b_i t_(i+1), b_i b_(i+1)=0 on 0,...,n,
n even >=2, and K the hereditary two-Kronecker algebra. Write M for
the thin right Gamma_n-module t=1,b=0. Its minimal resolution has
projectives at the successive vertices, with successive covers given
by b_i of the remaining thin interval. Thus Tor_j(M,D_k M)=k for all
0<=j<=n. For K use the right preprojective P_r of vector (r,r+1)
whose two arrow maps are the two inclusions into consecutive coordinates.
Fix r>=2. Hom(P_r,P_(r+1)) has dimension two: the image of each next
basis vector in the top is the shift of the preceding image on the
overlap of the two inclusions, giving the two constant nonzero bands
as a basis of maps. The hereditary Euler form on these vectors is
r(r+1)+(r+1)(r+2)-2r(r+2)=2, hence Ext^1=0. Each P_r is a brick by
the same overlap calculation.

Over R choose Y_1=M, X_2=D_k M on the first factor, and Y_2=P_r,
X_1=D_k P_(r+1) on the second. All four are nonsimple indecomposable
and nonprojective on their indicated side. (In the Kronecker case
P_(r+1) is not injective, as is immediate from its dimension vector.)
Use the split two-vertex heredity host of Claim 132, with added vertex
ring F=k² and off-diagonal blocks U,V consisting of the respective
X_i,Y_i. Explicitly, write P=U tensor_F V and take upper-left block
R semidirect P, lower-right F, and off-diagonal U,V with UV the
canonical product into P and VU=0. This host B is connected via the
two bridges between the R factors and has finite global dimension.
Indeed the old quotient B->R is homological with kernel Bf tensor_F fB
left and right projective. Old simples have finite projective dimension
using their finite R-resolutions and pd_B R<=1. The radical of each
new right projective is the inflated right R-module Y_i and has finite
pd by the same argument. Every inflated module listed would be
projective over R if projective over B, so all four are also
nonprojective on their indicated sides over B.

The two reciprocal external subideals of P are square-zero. The complete
host Tor series for their ends is, by the homological quotient B->R,

   T(t) = [[0,1+t+...+t^n],[2,0]].

For either single summand the one-object graph is empty; the corresponding
partial quotient has finite global dimension and determinant one.
On simultaneously removing both, the determinant is
det C(B)*det(I-T(-1))=1-2=-1. The two-direction test proves the new
quotient singular. More precisely Claim 132 computes its actual kernel
Tor as the matrix series

   T(t) (I−t² T(t))^(-1).

Each copy of a kernel in the compressed split bar contributes two
suspensions, giving exactly this geometric series of composable
returns. Both diagonal entries are 2t²(1+...+t^n) divided by
1−2t⁴(1+...+t^n), exhibiting the recurrent Tor missed by the two
separate deletion tests. The original determinant is one by the
heredity-layer Schur complement and directedness of the two old factors.
