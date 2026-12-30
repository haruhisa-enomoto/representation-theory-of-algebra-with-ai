# A nonsplit sign-flipping extension with an eventual Tor-independent pair

Date: 2026-11-19T13:51:49+09:00
Agent: /root/transport
Status: proved/agent, not independently audited or owner-checked.

This concerns ordinary algebras and uses traversal-order paths.

**Single-kernel obstruction.** Let B have finite global dimension, let
G=B/J, and suppose J²=0 and J=X tensor_k Y as a G-bimodule. Any
qualifying Tor gap in Claim 129 implies G has finite global dimension.
Applying Claim 84 to the same extension, now over the finite base G,
gives Y tensor_G^L X=0 and det C(B)=det C(G) when split basic.
In particular an eventually Tor-independent single pair in a negative
quotient cannot flip the sign relative to a positive finite host.
For finite hosts, vanishing eventually implies vanishing in every
degree (including zero). The two cited equivalences concern opposite
starting hypotheses; both are available only after applying the gap.

**Example with indecomposable infinite-dimensional resolutions on both
sides.** Write Gamma for the directed chain on 0..4 with arrows a_i,b_i
at each step, imposing b_i b_(i+1)=0 and no other relations. The right
thin module M_p has each a_i the identity, b_1=p and all other b_i zero.
Put X'=D_k M_1, Y'=M_0. The Euler pairing of these dimension vectors
is -1 (sum of inverse Cartan entries = 5−8+3−2+1).
Indeed the successive syzygies of the b_i right ideals are the next
b-ideal, and the a_i right ideals are projective. Hence gldim Gamma=4.
The class in HH²(Gamma,X' tensor Y') taking b_0 b_1 to its nonzero
Peirce basis element exists and is nonzero: the adjacent overlaps
agree since right b_2 acts by zero, and any arrow-lift coboundary
projects to zero since left b_0 and right b_1 both act by zero.
This is the component from the 90-dimensional construction.

Let C be the radical-square-zero algebra on 1,2 with a,b:1->2 and
c:2->1. Let D have the same presentation with the additional sink 3,
one arrow 1->3, and all paths of length two zero. They are connected,
have Cartan determinants -1 and ranks 2 and 3. Thus
G=Gamma tensor C tensor D has 30 simples and

 det C(G)=(+1)^6 (-1)^15 (-1)^10 = -1.

It has infinite global dimension: the resolution of the right simple
at vertex 1 over C follows paths in the oriented two-cycle in every
degree. Inflating it by tensoring with nonzero right Gamma- and
D-projectives gives an infinite-pd module, by restriction to C
(G is free on this factor).

Let M be the right C-module with vertex spaces k² at both vertices,
a=identity, b a single nilpotent length-two Jordan block and c=0.
Let V be the right D-module with dimensions (1,1,0), a=1 and all
other arrows zero. Take

 X = X' tensor D_k M tensor D e_1,
 Y = Y' tensor e_2 C tensor V.

Here D e_1 is the left projective over the algebra D. Both modules
are nonsimple and indecomposable: Hom on exterior products over fields
tensor-factorizes, End(M)=k[epsilon]/epsilon², End(V)=k, and the
remaining projective corners and thin-module endomorphism rings are k.
D_k M is not projective over C (its dimension vector (2,2) and
indecomposability exclude the two projectives). Its first syzygy is a
nonzero semisimple left C-module; both vertices lie on an oriented cycle,
so its resolution continues indefinitely. V is generated at 1 with
projective cover e_1 D and has a copy of the nonprojective simple S_2
in its kernel (the b-arrow), so its resolution likewise goes on.
Restriction from G to these factors proves infinite left pd of X and
infinite right pd of Y.

Projectivity on complementary sides gives, by tensoring projective
resolutions and the Kunneth isomorphism,

 Tor_j^G(Y,X) = Tor_j^Gamma(M_0,D_k M_1)
                 tensor e_2(D_k M) tensor V e_1.

The last two terms have dimensions 2 and 1. Thus all these Tor groups
vanish for j>=5 independently of any host. The ordinary numerical
pairing y^t C(G)^(-1) x is (-1)·2·1 = -2 by Kronecker factorization:
on C, y is the second projective row of the Cartan matrix, and on D,
x is its first projective column. For EVERY ordinary square-zero
extension B by X tensor Y this gives

 det C(B)=det C(G)(1+y^t C(G)^(-1)x)=+1.

There really are nonsplit B. Over C, Hom_right(M,e_2 C) is nonzero
by mapping its top at 1 to the socle of e_2 C at 1. Over D,
Hom_right(D_k(D e_1),V) is nonzero: the injective's top at 2 maps
to the socle at 2 in V. These are Hochschild degree-zero classes with
respective external coefficient modules, by the canonical cochain
isomorphism HH^n(R,U tensor W)=Ext^n_right(D_k U,W).
Their exterior product with the degree-two class on Gamma is nonzero
in HH²(G,X tensor Y), by Kunneth applied to tensor products of
projective resolutions of the bimodule diagonals. Choose its ordinary
square-zero extension. Claim 129 excludes finite global dimension for
this and every other coefficient class, since a finite host together
with the tail vanishing already displayed would make G finite.

Thus the numerically correct det +1 host, negative quotient,
nonsimple infinite-pd pair, eventual Tor vanishing, and genuine
nonsplit Hochschild class can coexist. Finite global dimension of
the host is the exact incompatible requirement here.
