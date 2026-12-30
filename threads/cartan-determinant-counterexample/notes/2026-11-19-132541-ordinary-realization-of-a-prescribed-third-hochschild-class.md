# An ordinary algebra for a prescribed third Hochschild class

Date: 2026-11-19T13:25:41+09:00
Agent: /root
Status: proved/agent, not independently audited or owner-checked.

Let O be a finite-dimensional split basic algebra over k, let N be a
finite O-bimodule and choose a class kappa in HH³(O,N). We construct
an ordinary algebra G with determinant det(C(O)-[N]); here brackets
denote the matrix of Peirce dimensions. Its finite-global-dimension
test is bounded Tor on the simples in the two-stage minimal algebra
with homology O in degree 0, N in homological degree 1, and ternary
class kappa. The construction requires no initial cover of finite
global dimension. In the example below the cover is also explicit and
has finite global dimension.

## Dimension shifting and the multiplication

Embed N as an O-bimodule into a finite-dimensional injective J. We may
take a finite direct sum of copies of the dual of the enveloping algebra.
This is a cogenerator and, as a bimodule, is a direct sum of external
tensors X_a tensor_k Y_a. Write I=J/N and pi:J->I. The two vanishing
positive cohomology groups of the injective coefficient in the long exact
sequence give an isomorphism HH²(O,I) -> HH³(O,N). Choose a cocycle
alpha representing the inverse image of kappa, normalizing relative to
the split vertex algebra. Use the sign of the connecting map in the
chosen transfer convention. Form the square-zero extension Delta of
O by I with cocycle alpha. Inflate X_a,Y_a through O. More generally
the construction works with any external-tensor J and any alpha
whose connecting class is the desired kappa.

Put D=k^m and use a column U and row V with entries X_a,Y_a, so that
U tensor_D V = J. The ordinary algebra has blocks

    G = [[Delta,U],[V,D]],    UV -> I inside Delta by pi,    VU=0.

The actions on U,V factor through O. Associativity follows since the
image of pi annihilates both U and V, and pi is O-bilinear. The radical
is the preimage of zero under the projection onto the old and new vertex
algebras (project the diagonal Delta further onto its semisimple top).
Indeed off-diagonal pairs give only I or zero and I²=0; all sufficiently
long radical products vanish. The Schur complement of the new identity
block gives

    det C(G) = det(C(Delta)-[J]) = det(C(O)-[N]).

There is also a finite-dimensional host B surjecting onto G with kernel
the external bimodule J. In the same block construction replace Delta by
C=Delta semidirect J (the split extension with actions through O), and
let UV map identically to this extra J. The top-left map to G is
(d,p) |-> d+pi(p); the kernel is the graph {(-pi(p),p)} and is annihilated
by U and V. The new vertices of B generate a split heredity ideal with
quotient Delta. In particular if Delta has finite global dimension then
so does B (the old simple Ext groups are those of Delta and the new ones
shift through U and V, giving gldim B <= gldim Delta+2). The graph crosses
this heredity layer whenever I is nonzero. The argument of
[the single-layer theorem](2026-11-19-131833-quotients-inside-a-heredity-layer.md)
illustrates the distinction: the image in Delta now supplies a possibly
nonzero third Hochschild class.

## The homological test

Use the homological dg algebra K=(J --pi--> Delta), with J in degree one,
zero J-by-J product, and actions through O. Its homology is O,N.
For old simple modules T,T', the reduced two-sided bar over G identifies
with the reduced bar over K. Every excursion through a new vertex in the
first complex is exactly U|V. Compress it to one suspended J in the
second; it has total degree two in both. Contracting the middle of
U|V gives the differential pi, contracting at its ends gives the
actions, and adjacent excursions have zero middle face since VU=0.
This gives the chain identification with the usual suspension sign.
Thus Tor^G(T,T')=Tor^K(T,T'). Boundedness for all old pairs also
implies boundedness for every pair of simples of G: the radical of
a new right projective is the inflated Y_a, and that of a new left
projective is the inflated X_a. Filter these by old simples and use
the exact sequences of their projective covers to shift. The converse
is immediate.

For clarity, choose a linear splitting I->J and lift the section defect
alpha of O->Delta to a two-cochain b in J. Associativity gives delta b
in N. In homotopy transfer the homotopy on I is this splitting, so the
two binary trees for the ternary product project a b(b',c) and
b(a,b') c with opposite signs into N. The two middle terms in the
Hochschild coboundary of b lie in the chosen complement of N, and
vanish under projection. Hence the ternary class is precisely the
connecting class, up to the conventional overall sign fixed when
choosing alpha. All higher products vanish by homological degree, as
do ternary products with an N input. Altering b by an N-valued
two-cochain changes the ternary operation by a coboundary. This
identifies the K-bar test with the advertised two-stage test. In
particular a smooth such source would certify finite global dimension
of the ordinary G, since its finite-dimensional augmentation simples
are then perfect. A nonzero connecting class alone does not ensure this.

## A negative nonformal instance

Use the radical-square-zero algebra O with vertices 0 through 4 and arrows

    0 -> 1 => 2 => 3 -> 4,        0 -> 4,

where each double arrow is a pair of independent arrows. Denote the
middle pairs b_1,b_2 and c_1,c_2. Let X=D_k(e_0 O) on the left and
Y=D_k(O e_4) on the right. Each has dimension three. Set J=(X tensor
Y)^2, and map its two copies onto I=(S_1 tensor S_3)^2 by taking the
head at 1 in X and the head at 3 in Y. Let N be the kernel. The
cocycle alpha takes b_1 c_1 and b_2 c_2 to the corresponding basis
elements of I and is zero on other pairs. These are independent
components of HH²: all triples evaluate to zero in the cocycle equation
and a relative coboundary evaluates to zero on both pairs, since the
base radical squares to zero and annihilates I. The connecting class
in HH³(O,N) is therefore nonzero by injectivity of J as coefficient.

Delta is directed. Its Cartan matrix T has diagonal one, adjacent
entries 1,2,2,1, additional entries T_04=1,T_13=2, and all other
entries zero. With x=(1,1,0,0,1)^t and y=(1,0,0,1,1)^t, back substitution
gives T^(-1)x=(1,-1,2,-1,1)^t and y^t T^(-1)x=1. The determinant of
G is det(T-2xy^t)=1-2=-1. Its dimension is 14+6+6+2=28. Its host B
has dimension 46.

This G is positively graded. Put all arrows of O in degree one, I
in degree two, and the tops of X_a and Y_a in degree one and their
radicals in degree two. Multiplication UV->I uses only the selected
top pair. All the other nonzero maps preserve degree. Its degree-zero
algebra is semisimple. Since det C(G)=-1, the graded Cartan argument
rules out finite global dimension.

More generally, take any radical-square-zero O and semisimple I, any
surjective pi from external J, and any alpha. Grade each X_a and Y_a
by its top in degree one and radical in degree two, choosing vertexwise
complements. Alpha on normalized radical pairs is homogeneous into
degree two. Pi kills the bimodule radical of J, so its entire nonzero
pairing is in degree two. The same grading on G rules out a negative
finite-global-dimension instance throughout this class.

## Canonical implications

The reverse construction can cross a heredity layer, retain a strictly
nonformal two-stage structure, and prescribe its third Hochschild
class. In this construction radical-square-zero O with semisimple I
is exhausted; varying the class with those inputs cannot repair the
negative example.
