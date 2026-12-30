# Line universality, shifted resets, and complete copied-block seeds

Date: 2026-10-10T05:51:29+09:00
Agent: /root (recording; constructing provenance retained below)
Constructing agent: /root/adjoint_construction.
The general image-generation extension in Section4 is /root's
constructing argument, incorporated with its provenance.
Status: proved/agent; not independently audited or owner-checked.
No QPA computation.

## 1. Any bounded finite kernel has a shifted ordinary realization

Let A be split finite-dimensional of finite global dimension and W
a bounded finite A-bimodule complex supported in [−n,0].
Let Lambda_n be the traversal-order line 0→1→...→n with every
length-two path zero. Its right simple S0 has resolution

    0→e_n Lambda→...→e_1 Lambda→e_0 Lambda→S0→0.

Put B=A⊗Lambda_n and L_T=A⊗DS0 as a (B,A)-bimodule.
Make an ordinary (B,A)-bimodule Y with vertex i component W^(−i)
and arrow action the differential W^(−i)→W^(−i+1).
The relations hold because d²=0. The displayed resolution gives
the actual complex, including its maps:

    DL_T⊗_B^L Y ≅ DA⊗_A^L W.                                (1)

In the ordinary triangular encoder of claim61 take

    I0=0, M=L_T, T=L_T⊕Y, phi the inclusion,
    D=[[A,0],[L_T,B]],
    N=(A,L_T⊕Y,phi)=De⊕j_B Y,
    L=(0,L_T)⊆De⊆N,
    C=[[A,0],[N,D]], I=[[0,0],[L,0]], E=C/I,
    R=End_(T(C))(T(C)⊕DE).                                   (2)

All these algebras/modules are ordinary; A,B,D,C,E have finite
global dimension. The actual evaluation calculation gives

    K≅DL_T⊗_B^L Y[1]≅DA⊗_A^L W[1].                          (3)

For a given perfect A-bimodule Q, choose a bounded finite model of
nu_A^-1 Q. A sufficiently positive s makes
W=nu_A^-1 Q[s−1] supported in [−n,0]. Then K≅Q[s], as enhanced
bimodule functors.

Suspension preserves finite lifetimes and both intrinsic eventual
adjunction tests: (Q[s])^R=Q^R[−s], so the shifts cancel in unit
and counit. It does not remove the complete ordinary seeds.
Thus (2) is a positive ordinary realization theorem with additional
regular tests, not an automatic transfer of a finite regular side.

## 2. The150-dimensional phantom encoding still lacks a finite lift

Claim29 gives L:Perf(D150)→Perf(graded P⊗E) and the target reset
T_E. Its evidence, Section4, explicitly lists the finite source
endofunctor Q as missing. The known unbounded lifetimes occur
after L; they are not already an endofunctor of Perf(D150).

The direct pullback L^R T_E L is not compact. The source projective
X0=C6e0⊗A maps to P_E=P⊗E, and T_E P_E=P_E². Adjunction gives

    RHom(X0,L^R T_E L X0)=RHom(P_E,P_E²),

which contains two copies of R⊗H*(E), taking internal degree zero.
R is infinite-dimensional and E is non-acyclic, so some cohomology
group is infinite-dimensional. This cannot be a Hom group between
perfect objects over the finite algebra D150. The ambient derived
right adjoint exists, but this value is not compact.

A shift must also be retained. Every inner return
Cone(phi)⊗_A^L DL_T[1] from ordinary encoder data has cohomology
at most−1, so its nth power on a module lies in degrees at most−n.
L has bounded upper external amplitude. Hence an unshifted global
identity L H=T_E L would contradict T_E^n P_E=P_E^(2^n), whose
top nonzero external degree is fixed. Replacing T_E by T_E[1]
removes this amplitude obstruction and preserves its lifetimes
and actual adjunction tests.

Finite amplitude is therefore solvable by Section1 once a finite
lift exists. The missing D150 input remains a compact finite lift
of the shifted reset with controlled localization remainders.

## 3. Correct pure-off-diagonal lower seeds

For general C=[[A,0],[N,D]], I=[[0,0],[L,0]], put U=DL⊗_D^L−.
Let j be lower inflation and b=j^L its derived cokernel restriction.
Then Q=J U b, with J top A-inflation. For Cf=j(Df), the corresponding
common-injective summand of DE has right seed W_f=nu_C(Cf).
The actual formula is

    b nu_C j(D)=cone(N⊗_A^L DN→DD)=:Q_D,
    QW_lower=J U Q_D.                                        (4)

The map is evaluation. It cannot be replaced by U applied to a
Serre generator. The valid identity is
b nu_C^-1=nu_D^-1 j^R; the shortcut b nu_C=nu_D j^R is false.

For A=D=k,N=L=k, Q_D=0 and the12-dimensional mirror has both
regular dimensions2 although K=k[1] is not nilpotent. The
field-independent proof is /root's constructing note
[2026-10-10-055129-pure-offdiagonal12-and-nonnilpotent-finite-return.md](2026-10-10-055129-pure-offdiagonal12-and-nonnilpotent-finite-return.md).
No general I0=0 nilpotence criterion is asserted.

## 4. The split-inclusion encoder has an extra generator seed

Specialize to (2), allowing arbitrary finite-global-dimension B
and arbitrary ordinary (B,A)-module L_T. Write U=DL_T⊗_B^L−.
The decomposition N=De⊕j_B Y and inclusion L=j_B L_T⊆De
give more information than (4) alone.

Take the lower D-projectives De_i in its copied A block. Their
complete seeds are W_e=nu_C(Cf_e), summed over those vertices.
The corresponding evaluation in (4) is

    N⊗_A^L DA→J_D DA.

It is the identity on the top DA component and zero on the lower
(L_T⊕Y)⊗_A^L DA component. Its cone is consequently

    j_B((L_T⊕Y)⊗_A^L DA)[1].

Thus the actual seed image is the direct sum

    aQW_e≅U(L_T)⊗_A^L DA[1] ⊕ K(DA).                        (5)

This uses the split-inclusion data, not a false Serre identity.

In the line construction U(L_T)=DA, since
S0⊗_Lambda^L DS0=k. Hence the first term of (5) is the generator
nu_A²(A)[1]. If some Q power kills W_e, a K power kills this
generator and K is tensor nilpotent.

More generally, /root's adjunction argument gives the same result.
Let V0=L_T⊗_A^L−. Then U=nu_A V0^L. The triangle identity makes
V0^L(B) a retract of V0^L V0 V0^L(B). Since V0^L(B) is perfect,

    thick(V0^L V0(A))=thick(V0^L(B)),
    thick(U L_T)=thick(U B).

Replacing A by the Serre generator DA leaves the thick image
unchanged. Thus mortality of the first term in (5) gives K^n U=0,
and K^(n+1)=0 because K factors through U.

For this split-inclusion encoder, therefore,

    finite RIGHT regular dimension ⇒ K tensor nilpotent
      ⇒ both regular dimensions finite.                     (6)

Conversely K^m=0 gives Q^(m+1)=0 and F^(m+2)=0.
This does not assert that finite left dimension forces nilpotence.

## 5. The actual opposite unit descends to the prescribed return

Let F be the full mirror functor. The relation
FJ_C=J_CQ, with J_C fully faithful, gives

    Q^R J_C^R=J_C^R F^R,
    eta_Q=J_C^R eta_F J_C

under J_C^R J_C=Id. Therefore an eventual (F^R)^a eta_F
implies the actual eventual (Q^R)^a eta_Q. Repeat the argument
for QJ=JK to obtain an eventual (K^R)^a eta_K.

Thus finite LEFT regular dimension forces the intrinsic eventual
unit for K. This retains the actual corrected opposite seed

    Zopp=J_C^R nu_Bmirror^-1(Bmirror f_E)

via the full ordinary criterion. It does not replace Zopp with
an uncorrected lower object.

## 6. The existing finite P1 selector fails the opposite unit

The bounded three-vertex kernel P1 from claim5 is an existing
finite input to Section1. It has unbounded finite lifetimes and

    P1^a M(Y) in degrees [−a,0],
    H0(P1^a M(Y))=M(H^aY).

The following general unit discriminator applies. If
(K^R)^a eta_K is invertible, then (K^R)^a kills every K-mortal X:
along K^j X the units give isomorphisms

    (K^R)^(a+j) K^j X
       →(K^R)^(a+j+1) K^(j+1) X,

which telescope to zero once K^m X=0.

Now put K=P1[s], for any external shift s. For each a choose
Y with exact lifetime a+1 and set X=M(H^aY). This is nonzero
and K-mortal. The canonical top-cohomology projection

    P1^a M(Y)→X

is nonzero. After shifting,

    Hom(K^a M(Y),X[as])≠0.

Adjunction gives (K^R)^a X≠0, contradicting the necessary
uniform annihilation of mortal objects. Hence every eventual
intrinsic unit fails for every shift of P1.

Section5 proves that the complete corrected opposite seed Zopp
of the universal realization is nonmortal: its left regular
dimension is infinite. P1 is not nilpotent, so (5)–(6) give
infinite right regular dimension as well.

This closes the new universal line realization of the finite P1
selector through different actual obstructions from its old line
simulator. Its unbounded finite lifetimes remain valid and are
the input to the argument.

## 7. Current construction boundary

Any finite perfect kernel can be realized after suspension by
ordinary data. The split-inclusion implementation has a compulsory
copied-block right seed, and its left test descends to the prescribed
intrinsic unit. These statements accompany the positive universality.

The known finite P1 input is closed here. D150 supplies a different
phantom-valued encoding but still no finite selector kernel.
A continuation needs a changed coupling removing the copied-block
seed, or a finite kernel with different intrinsic unit behavior;
increasing the line length alone cannot do either.


## Canonical implications

Claim61 gains a shifted realization of every perfect finite kernel, with
the stated complete-seed obstruction for split inclusion. Claim5 gains
failure of every intrinsic eventual unit for every shift of P1. The
D150 finite selector lift remains missing. The12-dimensional benchmark
prevents extending the special nilpotence obstruction to arbitrary
pure-off-diagonal data.
