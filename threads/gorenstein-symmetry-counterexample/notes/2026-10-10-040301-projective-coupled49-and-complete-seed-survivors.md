# A projective-coupled49-dimensional mirror and its complete seed survivors

Date: 2026-10-10T04:03:01+09:00
Agent: /root/cotilting_construction
Constructing agent: /root/cotilting_construction
Status: proved/agent; not independently audited or owner-checked.
No QPA computation or endomorphism expansion is required. The displayed
integer matrix arithmetic was performed with SymPy; its complete inputs
and identities appear below.

## 1. A non-brick ordinary module with finite-global-dimension end algebra

Let A=A10, with QPA traversal relations b_j a_i=0, and retain the
two-dimensional right module X with a1=1 and a2=b1=b2=0. Let P=P_U
be the right projective of dimension vector(5,2), and set

    M=P direct_sum X,      dim(M)=9.

The exact ordinary Hom dimensions are

    End(P):5,   End(X):1,
    Hom(P,X):1, Hom(X,P):4.

The map f:P->X is the projective cover. Each map g:X->P kills X_V
and takes X_U into the four-dimensional socle spanned by the paths
a_i b_j. Thus the four products g_j f span rad End(P), and every
f g_j is zero. These statements specify all multiplication: products
of three radical maps vanish.

Consequently E=End_A(M), with ordinary composition, is the11-dimensional
two-object algebra with one arrow f:P->X, four arrows g_j:X->P, and
all relations f g_j=0 in functional order. The only surviving
length-two paths are the four g_j f loops at P.

This algebra has global dimension2. For right representable modules,
the radical of the projective at P is four copies of the projective
at X; the radical of the projective at X is the simple at P.
Thus the two simple projective dimensions are1 and2. This is a direct
resolution argument, not an inference from the Cartan determinant.

By contrast, adjoining P_V instead gives a five-dimensional
radical-square-zero algebra with one arrow in one direction and two in
the other. Both pairings vanish. Its simples have infinite projective
resolutions, so it does not meet the finite-global-dimension end-algebra
hypothesis. The viable projective attachment is P_U.

## 2. The ordinary mirror and a genuine cancellation

The mirror

    R49=End_(T(A))(T(A) direct_sum M)

has dimension20+18+11=49 and four simples. By the arbitrary inflated
mirror theorem (canonical note2026-10-09-215456), its finite base and
square-zero ideal are

    B=[[A,0],[M,E]],   X0=[[DA,DM],[0,0]].

All subsequent tests refer to this actual ordinary realization. Write
a for top restriction, J for top inflation, and S_B,S_A for Serre
functors. Its return and complete seed objects are

    Q=cone(DM tensor_E^L M -> DA) tensor_A^L -,
    W=a S_B^2(Bf),
    Z=J^R S_B^-1(Bf).

Here Bf is the sum of both bottom projectives, so each displayed seed
has two generating columns. The regular sides are finite exactly when
some power of Q kills W, respectively some power of Q^R kills Z.

There is a genuine finite cancellation: Q(Ae_U)=0. Indeed
M tensor_A Ae_U=M e_U=Hom_A(P_U,M) is the E-projective selected by the
P_U summand. The resulting evaluation

    DM tensor_E M e_U -> DA e_U

identifies both sides with D(P_U) and is an isomorphism. Its derived
tensor has no extra Tor because the E-module just displayed is
projective. Thus this attachment kills the nonexceptional projective
Ae_U, whose endomorphism corner is the local five-dimensional
radical-square-zero algebra.

## 3. Exact classes of all regular seeds

Use left-module dimension vectors, ordered U,V for A and P_U,X for E.
The Cartan columns of A and E, and the component matrix of M, are

    C_A=[[5,2],[2,1]],
    C_E=[[5,4],[1,1]],
    N  =[[5,2],[1,1]].

Therefore the left Cartan matrix of the triangular base is

    C_B=[[5,2,0,0],
         [2,1,0,0],
         [5,2,5,4],
         [1,1,1,1]].

The Euler matrix on left modules is C_B^(-t). The Serre matrix is
S_B=C_B^t C_B^-1, because it sends each projective column to the
corresponding injective column. Explicitly,

    S_B=[[-18,45,4,-15],
         [-4,10,1,-3],
         [-19,45,4,-15],
         [-14,33,3,-11]].

Let P_f denote the last two columns of C_B. Top restriction a selects
the first two rows, while J embeds the first two coordinates. Since
C_A is symmetric, S_A is the identity on K0. The adjunction identity
J^R S_B=S_A a therefore gives all four actual seed classes:

    [Q]=a S_B J=[[-18,45],[-4,10]],
    [W]=a S_B^2 P_f=[[-40,16],[-7,4]],
    [Z]=a S_B^-2 P_f=[[40,29],[-128,-94]].

In particular [Q] C_A has first column zero and second column(9,2),
consistent with the actual cancellation in section2.

The right-adjoint matrix follows from the Euler pairing:

    [Q^R]=C_A [Q]^t C_A^-1=[[0,0],[5,-8]].

Direct multiplication now gives

    [Q]^2=-8[Q],       [Q^R]^2=-8[Q^R],
    [QW]=[[405,-108],[90,-24]],
    [Q^R Z]=[[0,0],[1224,897]].

Every column in each of the last two matrices is nonzero. At every
further positive power, the relevant matrix is multiplied by a power
of -8. K0(A)=Z^2, so these integer vectors remain nonzero over every
coefficient field, including characteristics dividing8.

## 4. Ordinary-algebra conclusion and scope

An object with nonzero Grothendieck class cannot vanish. Therefore
neither complete regular seed orbit terminates. The exact ordinary
mirror criteria prove

    id((R49)_R49)=infinity,
    id(_R49 R49)=infinity.

The calculation concerns the actual W,Z of the49-dimensional ordinary
mirror, not only a necessary test on a guessed intrinsic seed. It also
shows why adjoining a projective was a meaningful but unsuccessful
finite-side construction: Q really kills Ae_U, while the two complete
regular seeds still survive at every power. No larger End presentation
or further module-resolution prefix is needed.

## Canonical implications

The explicit49-dimensional non-brick mirror has two infinite regular
dimensions over every field. Its nonzero killed projective does not
annihilate either complete regular seed. The general non-brick mirror
construction remains open beyond this input.
