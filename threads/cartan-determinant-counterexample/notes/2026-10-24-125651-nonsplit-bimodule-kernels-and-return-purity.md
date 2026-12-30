# A nonsplit kernel compiler and its exact return-purity obstruction

Date: 2026-10-24T12:56:51+09:00
Agent: /root/field_reductions (constructing agent); /root (recording)
Status: proved/agent. Not independently audited or owner-checked.
No computation. Arbitrary coefficient field.

This note constructs a genuine non-outer-product bimodule, two nonsplit
outer-product filtrations, a negative Cartan matrix, and a nonzero ordinary
square-zero extension class. It also proves that every extension with the
specified kernel bimodule has infinite global dimension. The obstruction
uses the full bar complex, not a bounded resolution prefix.

The construction and purity argument are new constructing work. The
request to test whether a tensor cohomology carrier leaves a diagonal
survivor came from /root. The actual auxiliary bimodule has backward
Peirce support, so that particular triangular argument does not apply;
the stronger purity argument below does.

All path products are in traversal order. Write G_ij=dim(e_i Gamma e_j).
For a bimodule J write (K_J)_ij=dim(e_i J e_j). These are the left-module
Cartan and bimodule dimension matrices. Homological shifts [a] raise
homological degree by a.

## 1. The ordinary kernel operation and its Cartan formula

Let Gamma be finite-dimensional split basic of finite global dimension.
Let X be a finite left module, Y a finite right module, and P_X -> X,
P_Y -> Y projective covers. Put

    P=P_X tensor_k P_Y,  U=X tensor_k Y,  J=ker(P -> U).

There are actual exact sequences

    0 -> Omega X tensor P_Y -> J -> X tensor Omega Y -> 0,   (1)
    0 -> P_X tensor Omega Y -> J -> Omega X tensor Y -> 0.   (2)

For (1), apply P_X -> X in the first tensor factor. Its restriction to J
has image X tensor Omega Y and kernel Omega X tensor P_Y. The other
sequence is symmetric. Inside P the two kernels intersect in
Omega X tensor Omega Y.

Let p,x be left dimension columns of P_X,X and q,y the transposes of
right dimension rows of P_Y,Y. Then K_J=p q^T-x y^T. Set

    a=q^T G^-1 p,  b=q^T G^-1 x,
    c=y^T G^-1 p,  h=y^T G^-1 x.

Every square-zero extension A=Gamma direct_sum_alpha J satisfies

    det C(A)=det G * ((1+a)(1-h)+bc).                       (3)

Indeed C(A)=G+K_J, and the determinant lemma with two-column matrix
[p,-x] and two-row matrix [q,y]^T gives det[[1+a,-b],[c,1-h]].
Formula (3) tracks an actual kernel, not virtual prescribed Tor groups.
Finite global dimension of A is not implicit.

## 2. A five-dimensional indecomposable kernel

Let Gamma_0 have vertices 0,1,2, arrows a,b:0 -> 1 and c:1 -> 2,
and relations ac=bc=0. Its six basis elements are the idempotents and
arrows. Its global dimension is two: the right simple at 0 has resolution

    0 -> P_2^2 -> P_1^2 -> P_0 -> S_0 -> 0,

the right simple at 1 has projective dimension one, and S_2 is
projective. Its Cartan matrix is

    G_0 = [[1,2,0],[0,1,1],[0,0,1]].

Take X=S_2 on the left, Y=S_0 on the right. Their covers are Gamma_0 e_2
and e_0 Gamma_0. The kernel J_0 of their tensor product onto
U=S_2 tensor S_0 has basis

    r=c tensor e_0     in position (1,0),
    s=e_2 tensor a     in position (2,1),
    t=e_2 tensor b     in position (2,1),
    u=c tensor a       in position (1,1),
    v=c tensor b       in position (1,1).

The complete nonzero radical-action list is

    c s=u,    c t=v,    r a=u,    r b=v.                    (4)

Hence

    K_0 = [[0,0,0],[1,2,0],[0,2,0]],
    G_0+K_0 = [[1,2,0],[1,3,1],[0,2,1]],
    det(G_0+K_0)=-1.                                      (5)

The sequences (1)--(2) are

    0 -> S_1 tensor e_0 Gamma_0 -> J_0
      -> S_2 tensor S_1^2 -> 0,                           (6)
    0 -> Gamma_0 e_2 tensor S_1^2 -> J_0
      -> S_1 tensor S_0 -> 0.                             (7)

In (6) the submodule is span(r,u,v). Every nonzero lift of a quotient
vector in span(s,t) has nonzero left c-action, so it cannot split. In
(7) the submodule is span(s,t,u,v); every lift of r has the nonzero
right a- and b-actions u,v, so it cannot split.

Moreover End_(Gamma_0^e)(J_0)=k. A bimodule endomorphism is scalar lambda
on kr, a matrix M on span(s,t), and a matrix N on span(u,v). The right
actions in (4) force N=lambda I and the left actions force M=N.
Consequently there is no nontrivial bimodule projector, also in
degree-zero derived endomorphisms. The Peirce matrix K_0 has rank two,
so J_0 cannot be a single external tensor product.

## 3. The exact tensor-power calculation in arbitrary size

Suppose an ordinary exact sequence of Gamma-bimodules

    0 -> J -> P -> U -> 0                                 (8)

satisfies, in the derived category of bimodules,

    P tensor^L P=0,  P tensor^L U=0,  U tensor^L P=0,
    U tensor^L U ~= U^m[d],                               (9)

where m>=1, U is nonzero and ordinary, and d>=2. Tensoring the triangle
of (8) first by P gives P tensor^L J=J tensor^L P=0. Tensoring by U
and then J gives

    U tensor^L J ~= U tensor^L U[-1],
    J tensor^L U ~= U tensor^L U[-1],
    J tensor^L J ~= U tensor^L U[-2].

Induction with these triangles yields

    J^(tensor^L r) ~= U^(tensor^L r)[-r]
                   ~= U^(m^(r-1))[d(r-1)-r]    (r>=2).    (10)

The condition d>=2 is forced if (8)--(9) hold with U tensor^L U pure
and nonzero: at r=2 a smaller d would give nonzero negative homology
for the derived tensor product of two ordinary modules.

For Section 2, P=Gamma_0 e_2 tensor e_0 Gamma_0. The first three
vanishings follow from

    e_0 Gamma_0 e_2=0,   e_0 S_2=0,   S_0 e_2=0,

using the projective factors. Tensoring the resolution of right S_0
with left S_2 gives S_0 tensor^L S_2=k^2[2]. Thus m=d=2, and

    J_0^(tensor^L r) ~= U^(2^(r-1))[r-2]       (r>=2).     (11)

This calculates actual derived tensor powers. Their survival in a
nonsplit extension requires the additional argument of Section 5.

## 4. A nonzero ordinary extension class on a larger carrier

For Gamma_0 alone HH^n(Gamma_0,J_0)=0 for n>0. Use the length-two
bimodule resolution indexed by vertices, arrows, and relations ac,bc;
there are no relation overlaps. Its Hom complex has zero arrow and
relation terms since e_0 J_0 e_1=e_1 J_0 e_2=e_0 J_0 e_2=0.
Its degree-zero cohomology is span(u,v). Thus a nonzero extension
class requires a different cohomology carrier.

Let D be the three-Kronecker path algebra with P,Q,R:0 -> 1. Let L
be the left module of dimension (1,1), with P acting as the identity
and Q,R as zero; write P x_1=x_0. Let M=e_0 D have basis
e,f_P,f_Q,f_R, with e P=f_P, e Q=f_Q, e R=f_R. Put K=L tensor M.
Then

    dim D=5,  gldim D=1,  dim K=8,
    End_(D^e)(K)=k,  M tensor^L_D L=k.

The last equality follows from right projectivity and e_0 L=k. The
endomorphism assertion follows from End(L)=End(M)=k.

There is a normalized derivation eta:D -> K given by

    eta(Q)=x_0 tensor f_Q,
    eta(P)=eta(R)=eta(e_0)=eta(e_1)=0.                      (12)

It is not inner. An inner derivation vanishing on idempotents comes
from a diagonal element of K; its Q and R values are respectively
-lambda x_0 tensor f_Q and -lambda x_0 tensor f_R with the same
lambda. They cannot equal (12), over any field.

Put Lambda=D tensor D and H=K tensor K. Then

    dim Lambda=25,  gldim Lambda=2,  dim H=64,
    End_(Lambda^e)(H)=k,  H tensor^L_Lambda H ~= H.          (13)

More explicitly H=X_hat tensor Y_hat, with X_hat=L tensor L and
Y_hat=M tensor M, and Y_hat tensor^L X_hat=k. The mixed cup

    beta(d tensor e,d' tensor e')
        =eta(d)d' tensor e eta(e')                        (14)

is a normalized Hochschild 2-cocycle. The derivation identities verify
the cocycle identity directly. Its class is nonzero: the tensor
product of the length-one bimodule resolutions of D identifies it
with [eta] tensor [eta] in
HH^1(D,K) tensor HH^1(D,K).

There is a bimodule map rho:Gamma_0 -> J_0,

    rho(e_1)=u,  rho(e_0)=rho(e_2)=0,
    rho(a)=rho(b)=rho(c)=0.                               (15)

Indeed u is central, radical-annihilated on both sides, and rho(g)=gu=ug.
Take

    Gamma=Gamma_0 tensor Lambda,       J=J_0 tensor H,
    alpha(g tensor h,g' tensor h')=rho(gg') tensor beta(h,h'). (16)

This is a normalized 2-cocycle because rho is a bimodule map and beta
is a cocycle. Its class is nonzero in
HH^0(Gamma_0,J_0) tensor HH^2(Lambda,H). Therefore

    A=Gamma direct_sum_alpha J,
    (g,j)(g',j')=(gg',gj'+jg'+alpha(g,g'))                 (17)

is an actual nonsplit ordinary extension, with

    dim Gamma=150,  gldim Gamma=4,
    dim J=320,      dim A=470.

The finite Hom tensor formula gives End(J)=End(J_0) tensor End(H)=k,
so the outer-product filtrations obtained by tensoring (6)--(7) with H
remain nonsplit. The Peirce matrix of J has rank two, so J is not a
single external product.

Write C_H=x_hat y_hat^T. Since y_hat^T C_Lambda^-1 x_hat=1, Sylvester's
determinant lemma applied to the Kronecker-product matrices gives

    det C(A)
      =det(C_Gamma+K_0 tensor x_hat y_hat^T)
      =det(I_3+G_0^-1 K_0)
      =-1.                                               (18)

Here det C_Gamma=det G_0=det C_Lambda=1. The cocycle is relative to
primitive idempotents, so they lift literally and the Cartan calculation
uses their actual Peirce dimensions.

The carrier is not triangular in the auxiliary factor vertices:
K has Peirce matrix [[1,3],[1,3]], with a nonzero backward block.
The singularity proof below does not use restriction to a diagonal
split extension.

## 5. The all-cocycle return-purity theorem

Theorem. Under (8)--(9), every normalized square-zero extension
A=Gamma direct_sum_alpha J has infinite global dimension.

Proof. Inflate Gamma on both sides along A -> Gamma. Expand
Bar_k(Gamma,A,Gamma) using A=Gamma direct_sum J and filter it
decreasingly by the number r of J-factors. Every bar face preserves r
or raises it by one. Faces multiplying two J-factors, or letting J
act on an endpoint, vanish. A product of two Gamma-factors has its
ordinary part and its alpha part, the latter raising r by one.

On the associated graded complex, the Gamma bar blocks between
successive J-factors calculate their derived tensor products. Thus

    E_1 at return r = J^(tensor^L_Gamma r)[r],              (19)

with r=0 interpreted as Gamma. By (10), its occupied total homological
degrees and groups are

    r=0: degree 0,       value Gamma;
    r=1: degree 1,       value J;
    r>=2: degree d(r-1), value U^(m^(r-1)).                (20)

These degrees strictly increase with r. Every spectral-sequence
differential raises r by a positive integer and lowers total degree
by one. All differentials therefore vanish. The filtration has at
most n+1 steps in chain degree n, which gives degreewise finite
convergence; no completion is involved. There is a single surviving
filtration piece in each occupied degree, so

    Tor^A_1(Gamma,Gamma) ~= J,
    Tor^A_(d(r-1))(Gamma,Gamma) ~= U^(m^(r-1))  (r>=2),     (21)

and all other positive homological degrees vanish. The arbitrarily
high nonzero groups prove the theorem. QED.

For (17), set P'=P tensor H and U'=U tensor H. Equation (13) shows
0 -> J -> P' -> U' -> 0 satisfies (9) with m=d=2. Thus

    Tor^A_1(Gamma,Gamma) ~= J,
    Tor^A_(2r-2)(Gamma,Gamma) ~= (U tensor H)^(2^(r-1))
                                                        (r>=2),

and every odd degree >=3 vanishes. The even positive Tor dimensions
are 128,256,512,... . These statements hold for every cocycle into J,
not just (16).

Thus rho is nonzero in Hochschild cohomology but cannot act on the
persistent return bands. The precise obstruction is (20); changing
the cocycle while retaining this bimodule cannot repair the tails.

## 6. The next operation must change the tensor-power square

For any exact kernel sequence (8), J tensor^L J is the total
homotopy fiber of the naturally commuting square

    P tensor^L P  --->  P tensor^L U
         |                    |
         v                    v
    U tensor^L P  --->  U tensor^L U.                      (22)

The closed family sets all three upper/left terms to zero and leaves
U tensor^L U[-2]. A successor must alter (22), supplying actual
nonzero maps from P tensor^L U or U tensor^L P, or replacing (8) by
an interacting pullback with a non-pure fiber. A new cocycle alone
cannot do this.

For a possible return differential r -> r+s, the required first-page
degrees are explicit: a class in H_q(J^r) can map forward only if

    H_(q-s-1)(J^(r+s)) != 0.                              (23)

Merely adding adjacent internal Tor degrees is insufficient unless
the shift by s added return factors is included. One must then
exhibit the alpha insertion, or its transferred higher homotopy,
inducing a nonzero map between the spaces in (23). No successor or
uniform contraction is claimed in this note.

The reusable outputs are the ordinary nonsplit kernel operation,
formula (3), the exact derived triangles, and the all-cocycle purity
obstruction. They do not supply a CDC counterexample.


## Canonical implications

Claim 95 records the all-cocycle return-purity obstruction. The bimodule-kernel operation and its determinant formula are reusable, but the constructed negative extension is singular for every multiplication cocycle. The next operation must change the actual tensor-power fiber, not merely the cocycle.
