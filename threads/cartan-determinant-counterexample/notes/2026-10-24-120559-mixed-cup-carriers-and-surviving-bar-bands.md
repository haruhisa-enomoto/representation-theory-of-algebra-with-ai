# A mixed-cup extension compiler and an all-cocycle bar-band obstruction

Date: 2026-10-24T12:05:59+09:00
Agent: /root/field_reductions; record prepared by /root
Status: proved/agent; not independently audited or owner-checked.
Field: arbitrary. For scalar twists choose a field with suitable nonzero
parameters, for example Q(s,t). No computation is used.

The construction below gives actual ordinary finite-dimensional algebras
with determinant -1, a nonzero feedback cocycle, and two compatible weight
actions. The final theorem proves that the displayed carrier has infinite
global dimension for every cocycle. It is therefore a construction-stage
obstruction, not a CDC counterexample. The separate Euler-zero buffer is
not part of this completed theorem.

## 1. The mixed-cup compiler

Let Gamma_i be finite-dimensional split basic algebras, J_i finite
Gamma_i-bimodules, and delta_i:Gamma_i->J_i derivations vanishing on their
vertex algebras, for i=0,1. Put

    Gamma=Gamma_0 tensor_k Gamma_1,
    J=J_0 tensor_k J_1,

and define

    alpha(a tensor b,a' tensor b')
       = delta_0(a)a' tensor b delta_1(b').          (1)

Then alpha is a normalized Hochschild 2-cocycle. One proof is to expand
the four terms of the Hochschild differential and use the two Leibniz
identities; the terms with delta_0(aa') split into delta_0(a)a' and
a delta_0(a'), and those with delta_1(b'b'') split in the same manner,
so they cancel in pairs. Equivalently (1) is the cup product of the two
extended derivations, with the coefficient contraction

    (J_0 tensor Gamma_1) tensor_Gamma (Gamma_0 tensor J_1)
       -> J_0 tensor J_1.

Consequently

    A_alpha=Gamma direct_sum J,
    (g,u)(h,v)=(gh,gv+uh+alpha(g,h))                 (2)

is an associative finite-dimensional ordinary algebra with J^2=0.
Its vector space and ordinary Cartan matrix are independent of alpha.
This construction involves an actual multiplication, not a prescribed
Tor pattern or an unlifted dg object.

If both Gamma_i are directed, Gamma has finite global dimension. If
G_i=C(Gamma_i) and K_i(i,j)=dim e_i J_i e_j, then

    C_A=G_0 tensor G_1 + K_0 tensor K_1.             (3)

In the external tensor case J_i=X_i tensor_k Y_i, with X_i left and
Y_i right, write u_i=dim X_i as a column and v_i=dim Y_i as a column.
Then K_i=u_i v_i^T. The determinant lemma gives

    det C_A=det(G_0 tensor G_1)
       * (1+(v_0^T G_0^(-1)u_0)(v_1^T G_1^(-1)u_1)). (4)

All entries in (3) are actual Peirce dimensions. The inverse matrices in
(4) are only used to calculate their ordinary determinant.

## 2. Explicit factor modules and derivations

Use traversal products. Let Gamma_0 be the five-arrow Kronecker algebra
with arrows b,a,s,t,u:0->1. Its dimension is 7 and

    G_0=[[1,5],[0,1]].

Define a left module X_0 by

    (X_0)_1=kr,     (X_0)_0=kp direct_sum kq,
    br=p,   ar=p,   sr=q,   tr=ur=0.

Define a right module Y_0 with basis h_0,h_1 at the respective vertices,
where h_0 b=h_1 and every other arrow kills h_0. Thus

    u_0=(2,1)^T,   v_0=(1,1)^T,
    v_0^T G_0^(-1)u_0=-2.

Set J_0=X_0 tensor Y_0. Define delta_0(a)=p tensor h_1, and set delta_0
zero on the other arrows and the idempotents. This extends to a
derivation: no two arrows of Gamma_0 are composable.

It is not inner. A normalized inner derivation is determined by diagonal
components h_{00} in span(p,q) tensor h_0 and h_{11}=lambda r tensor h_1.
Its values on a and s are respectively lambda p tensor h_1 and
lambda q tensor h_1, since Y_0 a=Y_0 s=0. They cannot equal the prescribed
values p tensor h_1 and zero simultaneously.

Let Gamma_1 be the three-arrow Kronecker algebra with arrows P,Q,R:0->1.
Its dimension is 5 and G_1=[[1,3],[0,1]]. Define a left module X_1 with
one-dimensional components kx_0,kx_1, where P x_1=x_0 and Q,R act by zero.
Let Y_1=e_0 Gamma_1, with basis e,f_P,f_Q,f_R and actions

    eP=f_P,   eQ=f_Q,   eR=f_R.

Thus u_1=(1,1)^T, v_1=(1,3)^T, and

    v_1^T G_1^(-1)u_1=1.

Set J_1=X_1 tensor Y_1. An initial derivation is

    delta_1(Q)=x_0 tensor f_Q,
    delta_1(P)=delta_1(R)=0.                       (5)

This is not inner. For a normalized inner derivation the values on Q,R
have the form -lambda x_0 tensor f_Q and -lambda x_0 tensor f_R,
respectively. They cannot have the values (5).

For the balanced feedback variant use instead

    delta_1(Q)=x_0 tensor(f_P+f_R),
    delta_1(R)=x_0 tensor f_Q,
    delta_1(P)=0.                                 (6)

This is also a noninner derivation over every field, by the same formula
for inner values. All maps and coefficients are explicit.

The mixed class (1) is nonzero for either choice. The standard length-one
projective bimodule resolutions of the two path algebras tensor to a
length-two resolution of Gamma. Applying Hom into J_0 tensor J_1 gives
the tensor product of their two cochain complexes. Over a field its
degree-two cohomology is the tensor product of the two degree-one
cohomologies. The class of (1) is the product of the two nonzero classes
just proved, and is therefore nonzero. This also proves that (2) is a
genuinely nonsplit extension.

## 3. Ordinary sign and two compensating weight actions

Use lexicographic vertex order (0,0),(0,1),(1,0),(1,1). Then

    G=G_0 tensor G_1
     =[[1,3,5,15],[0,1,0,5],[0,0,1,3],[0,0,0,1]],
    u=u_0 tensor u_1=(2,2,1,1)^T,
    v=v_0 tensor v_1=(1,3,1,3)^T.

Therefore dim Gamma=35, dim J=48, and

    C_A=G+u v^T
       =[[3,9,7,21],
         [2,7,2,11],
         [1,3,2,6],
         [1,3,1,4]],
    dim A=83,    det C_A=1+(-2)(1)=-1.             (7)

There is a compensation grading Gdeg. Give every arrow of both base
algebras degree 1. On each X_i put the vertex-1 basis in degree zero and
the vertex-0 bases in degree one. On each Y_i put its vertex-0 basis in
degree zero and its vertex-1 bases in degree one. Each delta_i has degree
1. Shift the grading on J_0 tensor J_1 down by 2. Then alpha has degree
zero and (2) is a Z-graded algebra. The return generators have degree -2;
this is not a positive grading certificate.

For (5), a second grading Hdeg assigns degree 1 to Q and f_Q, and zero
to every other indicated base/module basis element. Both derivations
have degree zero for Hdeg, so it is compatible with alpha and independent
of Gdeg. It is nonnegative. Its degree-zero part deletes Q and f_Q and
has zero mixed cocycle. Projection to degree zero and its inclusion are
algebra maps. That part is a split square-zero extension with the same
return Euler eigenvalue -2, hence infinite global dimension. Functoriality
of the augmented bar complex makes its Tor(E,E) a direct summand of that
of A. Thus this first selector leaves a fatal algebra retract.

The balanced variant (6) supports a different Hdeg: every Gamma_0 arrow
has degree -1 and every Gamma_1 arrow degree +1. Give X_0,Y_0 their
corresponding module degrees (vertex-0 X_0 and vertex-1 Y_0 in degree -1),
and X_1,Y_1 the corresponding degrees +1. Then delta_0 has degree -1,
delta_1 degree +1, and alpha degree zero without an additional Hdeg shift
on J. Gdeg and Hdeg are independent.

Here a nonzero horizontal arrow and a nonzero vertical arrow have weights
-1 and +1 and a nonzero product in the tensor base. Projection onto total
Hdeg zero is consequently not an algebra homomorphism. The old deletion
of Q also fails to be a quotient map of (2): alpha with vertical input Q
has the retained f_P component in (6). These facts remove those particular
retract arguments; they do not prove finite global dimension or exclude
every other retract.

Both weight actions are actual algebra automorphisms: for lambda,mu in
k^*, multiply a homogeneous element of bidegree (g,h) by lambda^g mu^h.
The base action compensates the return scaling, as required by the
extension-lifting identity in 2026-10-24-115821-twist-lifting-and-bar-transgression-compatibility.md.

## 4. The derived middle tensor and endpoint amplitudes

Put X=X_0 tensor X_1 and Y=Y_0 tensor Y_1, so J=X tensor Y. The minimal
right Gamma_0-resolution of Y_0 is

    0 -> (e_1 Gamma_0)^4 -> e_0 Gamma_0 -> Y_0 -> 0,

with the four kernel generators a,s,t,u. Tensoring with X_0 gives the
map k^4->k^2 with columns p,q,0,0. It is surjective with kernel k^2.
Since Y_1 is projective and Y_1 tensor_(Gamma_1) X_1=k, it follows that

    V:=Y tensor_Gamma^L X ~= k^2[1].              (8)

The convention is cohomological: [1] places this vector space in degree
-1, or homological Tor degree 1.

Both X_0 and X_1 have projective dimension one. Their projective covers
are Gamma_0 e_1 and Gamma_1 e_1; their kernels are respectively three and
two copies of the projective left simple at vertex 0. The tensor product
resolution is minimal and has a nonzero degree-two term, so pd X=2.
The preceding resolution and projectivity of Y_1 give pd Y=1.

For E=Gamma/rad Gamma set

    L=E tensor_Gamma^L X,    R=Y tensor_Gamma^L E.

Their homology is supported in Tor degrees 0..2 and 0..1, respectively,
with all these degrees nonzero. The combined endpoint degree a in
H(L) tensor H(R) therefore ranges through 0,1,2,3, with no zero band.

## 5. All cocycles on this carrier have infinite global dimension

Theorem. For the Gamma,J of Sections 2–4, every square-zero extension
Gamma direct_sum_alpha J has infinite global dimension, for every
normalized 2-cocycle alpha and over every field.

Proof. Filter the bar complex computing Tor^A(E,E) by the number r of
return factors J. Its first page is the derived tensor decomposition
described in 2026-10-24-115821-nonsplit-cartan-negative-carriers.md, Section 2. For r>=1, external tensor factorization
over k and (8) identify the r-th layer with

    L tensor_k (k^2)^(tensor(r-1)) tensor_k R [2r-1]. (9)

Thus its nonzero groups lie in total homological degrees

    n=2r-1+a,      a=0,1,2,3.                     (10)

Every transgression has total homological degree -1 and increases return
count by some s>=1. If it connects the band a at return r to the band a'
at return r+s, equations (10) force

    a'=a-2s-1.                                   (11)

Only s=1 and a=3,a'=0 are possible. In particular no transgression enters
or leaves either band a=1 or a=2 at sufficiently large r. The r=0 layer
is Tor^Gamma(E,E), confined to homological degrees 0..2, so it cannot
alter this conclusion at large r. The nonzero a=1,2 groups therefore
survive to E_infinity for arbitrarily large r.

The filtration is bounded in each total bar degree, so its spectral
sequence converges to Tor^A(E,E), without a product-totalization issue.
That Tor is nonzero in unbounded degrees. Minimal resolutions over the
finite-dimensional split algebra then imply gldim A=infinity.

This proof uses only the actual Gamma-bimodule J and its finite module
resolutions. It covers the balanced variant (6), arbitrary other
cocycles, arbitrary compensating twists, and larger coefficient fields.
It is not an inference from the determinant or from finitely many
computed syzygies.

## 6. Parity and natural branch extraction

The FDC odd-paired output M(HY) direct_sum M(HY)[3] is zero in K_0 on
the encoded module. It cannot serve as the whole sign-bearing operation
here: (8) has Euler characteristic -2 and produces the negative factor
in (7). An Euler-zero correction can instead enlarge the homological
channels while leaving this value unchanged; that is the separate buffer
direction.

Objectwise splitting of an odd-paired output is not a natural branch
extraction. Such an extraction needs an idempotent in the degree-zero
endomorphism ring of the representing derived bimodule, compatible with
all actions. A compensated scalar twist is semilinear over a nontrivial
base automorphism; projecting onto its weight eigenspaces does not in
general commute with the base action and is not such an idempotent.

For this particular J the obstruction is concrete: End_(Gamma^e)(J)=k.
Indeed End(X_0)=k because b and s force a scalar map on both p,q;
End(Y_0)=k by b. End(X_1)=k by P, and End(Y_1)=e_0 Gamma_1 e_0=k.
External tensor Hom factorization gives the assertion. Since J is an
ordinary module, its derived degree-zero endomorphism ring is the same
Hom ring. Thus J has no nontrivial natural derived-bimodule projector.
This says nothing about idempotents of larger correcting complexes, but
it excludes extracting a missing selector branch directly from this J.
