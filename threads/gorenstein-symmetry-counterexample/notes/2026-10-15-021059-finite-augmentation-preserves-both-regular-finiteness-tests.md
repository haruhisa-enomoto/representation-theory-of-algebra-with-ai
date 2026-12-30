# Finite augmentation preserves both regular finiteness tests

Date: 2026-10-15T02:10:59+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.
Scope: scalar-left split extensions over any field, and descent of
Frobenius-source flags to smaller algebras. No counterexample is constructed.

The [finite-augmentation and restriction theorem](2026-10-15-013919-finite-augmentation-and-the-reduced-frobenius-gap-test.md)
by assistant (pi) is used at its recorded evidence level. Its criterion
implies more than preservation of finite finitistic dimension: it preserves
each of the two regular finiteness conditions separately. Consequently a
projective source addition satisfying that criterion can produce a GSC
counterexample only when its smaller flag is already a counterexample.

## 1. Setup and the right-module restriction theorem

Let B be a finite-dimensional k-algebra with augmentation ε:B→k. Choose a
primitive idempotent f with ε(f)=1 and put e=1-f. Let V be a finite right
B-module, and form the actual split algebra

    A=B⋉Z,             Z={}_εk⊗_k V,
    (b,v)(b',v')=(bb', vb'+ε(b)v').                 (1)

The augmentation of A is ε(b,v)=ε(b). Assume

    pd((k_ε)_A)<∞.                                 (2)

The cited theorem gives finite pd(k_B) and a finite projective resolution
of V using only add(eB). In particular

    Tor_i^B(V,{}_εk)=0 for every i≥0.              (3)

It also proves, for every finite right A-module M,

    pd(M_A)<∞  iff  pd(M_B)<∞.                     (4)

All restrictions in this note use the actual section B→A. Inflation uses
the quotient A→B; the two operations are not interchanged. For V=0 the
conclusions below are immediate, so the proofs may assume V≠0.

## 2. The left augmentation and restriction of left modules

The projective dimension of the LEFT augmentation is unchanged, including
the possibility of infinity:

    pd(_A k_ε)=pd(_B k_ε).                         (5)

For a simple right B-module U, the coefficient bar formula in the cited
note expresses Tor_*^A(U,k) as Tor_*^B(U,k) together with terms whose last
factor is Tor_*^B(V,k). All of the latter terms vanish by (3). Every simple
right A-module is inflated from B, so these Tor groups detect precisely
the projective dimensions in (5). This assertion does not require the
other simple modules to be split over k.

Suppose additionally that the two quantities in (5) are finite. Then for
every finite LEFT A-module L,

    pd(_A L)<∞  iff  pd(_B L)<∞.                   (6)

Restriction proves the forward implication: as a left B-module,

    _B A≅{}_B B⊕({}_εk)^(dim V)

has finite projective dimension. To prove the reverse implication, first
consider an inflated left B-projective Bj. There is an exact sequence

    0→Zj→Aj→Bj→0.                                 (7)

The kernel is a direct sum of copies of the left augmentation k_A, and
is therefore perfect. Thus each inflated B-projective is A-perfect, and
so is every inflated B-perfect module.

For a general L, the submodule ZL is a direct sum of copies of k_A: the
left B-action on Z is scalar and Z²=0. Both ZL over A and its restriction
over B are perfect. If L_B is perfect, the exact sequence

    0→ZL→L→L/ZL→0

makes (L/ZL)_B perfect. Its A-action is inflated, so (7) makes L/ZL
perfect over A, and then L is perfect. This proves (6).

## 3. Each regular finiteness condition is invariant

Under (2),

    id(_A A)<∞  iff  id(_B B)<∞,
    id(A_A)<∞  iff  id(B_B)<∞.                     (8)

This is an assertion about finiteness, not equality of the numerical
injective dimensions.

For the first equivalence, the restriction of the right module DA is

    (DA)_B≅DB⊕(k_ε)^(dim V).                      (9)

Since k_B is perfect, (4) makes DA right A-perfect exactly when DB is
right B-perfect. These are the first two regular conditions in (8).

For the second equivalence, use the elementary fact that if id(C_C)<∞,
then every finite right C-module of finite projective dimension has finite
injective dimension. Indeed the projectives have finite injective dimension,
and a finite projective resolution and its successive short exact sequences
give the assertion. No opposite regular finiteness assumption is used.

Suppose first that id(B_B)<∞. Both k_B and V_B have finite projective
dimension by Section 1. The elementary fact makes them finite-injective-
dimension right B-modules. Hence the left modules k_B and DV are perfect.
Equation (5) makes k_A left-perfect, so (6) applies. Now

    {}_B(DA)≅DB⊕DV                                (10)

is left B-perfect. Here DB is perfect by id(B_B)<∞. Equation (6) makes
DA left A-perfect, proving id(A_A)<∞.

Conversely, suppose id(A_A)<∞. The right augmentation is perfect by
(2), so the same elementary fact makes it finite-injective-dimensional.
Duality makes the left augmentation perfect over A. Equation (5) makes
it perfect over B, and hence _B A is perfect. Restrict a finite left
A-projective resolution of DA to B. Its terms have finite B-projective
dimension, so (10) is B-perfect. Its direct summand DB is B-perfect,
giving id(B_B)<∞. This completes (8).

In particular,

    under (2),  GSC(A) iff GSC(B).                 (11)

The conclusion applies regardless of the right finitistic dimension of B.
It is strictly stronger than requiring that dimension to be infinite in a
successful construction.

## 4. Descent of the Frobenius unitizer construction

Let R be finite-dimensional Frobenius, and let a right ideal have a
decomposition

    X=N⊕Q,          R=P_0⊕Q,          N⊂P_0,
    P_0=E⊕J,        J=I_R(N),

where N is nonzero and projective-free and Q is projective. Set T=E⊕J/N.
The [source-projective splitting](2026-10-15-005457-nakayama-support-and-weakly-symmetric-unitizers.md)
identifies the unitizer with the actual algebra in (1):

    A=k·1_R+Ann_left,R(X),
    B=F(R,N,E),       V=Hom_R(T,Q).                (12)

Here F is the ordinary endomorphism flag, and V acts on the right by
precomposition. Thus if p=pd((k_ε)_A)<∞, each regular condition for A is
equivalent to that for B. If the finite-gap test also supplies

    p<q=pd(ν^(-1)(X)_A)<∞,

then B ITSELF satisfies

    id(_B B)<∞,          id(B_B)=∞.                (13)

The convention for ν is τ(ab)=τ(bν(a)). The finite-gap theorem supplies
the two properties for A, and (8) transfers each to B. If V≠0, B has
strictly smaller vector-space dimension; if V=0, A=B. No source module
or twist is changed in making this deduction.

In particular, a finite-augmentation projective addition cannot repair
the regular-side asymmetry of a smaller flag satisfying GSC. The smaller
flag in (12) need not itself be a unitizer inside a Frobenius algebra:
End_R(P_0) need not be self-injective when the retained support is not
Nakayama-stable. Thus (13) does not iterate automatically through the same
Frobenius unitizer construction.

## 5. When the envelope is retained, descend again to the old corner

There is a second reduction for a full-envelope flag over a Frobenius
source. Let S be Frobenius, 0≠N a finite right S-module, J=I_S(N), and
let E be a finite projective right S-module with J∈add(E). Put

    B=End_([[S,0],[N,k]])((E,0)⊕(J,k,i)),
    C=End_S(E),       U=Hom_S(N,E),                (14)

where i:N→J is the envelope embedding and multiplication is ordinary
composition. U is a LEFT C-module by postcomposition. Then B is
derived-equivalent to

    T_C=[[C,U],[0,k]].                             (15)

For completeness, the tilting calculation extends the recorded
[full-envelope mutation](2026-10-14-094056-minimal-coefficient-kernels-and-full-envelope-flag-mutation.md)
without using symmetric trace duality. Let a,f select the old and new
summands of B. The right augmentation has the actual sequence

    0→Hom((E,0)⊕(J,k,i),(J,0))→fB→k_ε→0,          (16)

whose kernel belongs to add(aB). Its self-Ext in positive degrees is
zero, and Hom_B(k_ε,aB)=0 because maps E→J generate J. Restriction
along N→J gives

    Ext_B^1(k_ε,aB)
      =coker(Hom_S(J/N,E)→Hom_S(J,E))
      =Hom_S(N,E)=U.                              (17)

The last surjection uses injectivity of E, which holds because S is
Frobenius. All maps from aB to shifts of k_ε vanish. Thus
aB⊕k_ε[-1] is a tilting complex; (16) gives generation, and (17) gives
its ordinary endomorphism algebra (15). One must keep U in this form:
the symmetric formula D(Ne) is not valid for an arbitrary Frobenius S.

The two regular finiteness tests for (15) are

    id(_{T_C}T_C)<∞
      iff id(_C C)<∞ and pd((DU)_C)<∞;

    id((T_C)_{T_C})<∞
      iff id(C_C)<∞ and pd({}_C U)<∞.              (18)

Here is a direct argument with the sides specified. A right T_C-module
is a triple (L,W,L⊗_C U→W). It has finite projective dimension exactly
when L_C does: restriction sends projectives to C-projectives;
(0,W) is projective; and for a C-projective L the sequence

    0→(0,L⊗_C U)→(L,L⊗_C U,id)→(L,0)→0

makes (L,0) perfect. Inflate a finite C-projective resolution and then
use 0→(0,W)→(L,W,α)→(L,0)→0 for the converse direction. The right
injectives are the old (D(Cj),0) and the new (DU,k,evaluation). Testing
their C-components proves the first line of (18).

For the second line, the embedding L↦(L,0) preserves injectives and
their injective dimensions. This follows from the exact right adjoint
to restriction to the C-component, or by applying Hom from modules
(X,0) to the embedded injective resolution. The new projective has an
exact sequence

    0→(0,k)→(DU,k,evaluation)→(DU,0)→0.            (19)

Its injective dimension is finite exactly when id((DU)_C)<∞, equivalently
pd({}_C U)<∞. For each old projective there is also

    0→(0,jU)→(jC,jU,id)→(jC,0)→0.                 (20)

Once (0,k) has finite injective dimension, (20) identifies finiteness of
the old projectives' injective dimensions with finiteness of those of
jC. This proves the second line of (18).

Derived equivalence preserves each regular finiteness condition separately,
as explained in the cited full-envelope note: they are the two inclusions
between bounded projective and bounded injective complexes. Thus (18) is
also a test for the corresponding regular conditions of B.

It follows that

    GSC(C) implies GSC(B).                          (21)

If both regular dimensions of C are infinite, both lines of (18) fail.
If both are finite, a finite C-module has finite projective dimension
exactly when it has finite injective dimension: one implication uses a
finite projective resolution, and the other a finite injective
coresolution, since the appropriate projectives and injectives have the
opposite finite dimension. Consequently pd((DU)_C)<∞ is equivalent to
pd({}_C U)<∞. Both lines of (18) then hold or fail together.

In particular a full-envelope flag counterexample forces a counterexample
in C, with the same finite-side orientation. C has one fewer isomorphism
class of simple modules than B. If the finite side is the left one,
the first line of (18) makes id(_C C) finite; if id(C_C) were also finite,
the argument just given would make the right side of B finite as well.
The opposite orientation is identical with sides exchanged.

## 6. A quantitative consequence for full-envelope unitizers

Return to (12), and suppose J∈add(E), V≠0, and p=pd(k_A)<∞. Put
r=pd(V_B). The smaller augmentation has pd one and no positive
self-Ext by (16). The exact augmentation formula in the smaller-flag
note therefore gives

    p=r+1.                                         (22)

Let C=End_R(E), and let a be the old idempotent of B. Restrict the finite
add(aB)-resolution of V to a. It gives

    pd_C Hom_R(E,Q)≤r.                              (23)

Write Nak_R for the Nakayama functor on right R-projectives. Since
R=E⊕J⊕Q and J∈add(E), one has Nak_R(E)∈add(E⊕Q). The usual natural
Nakayama duality for projectives gives an isomorphism of RIGHT C-modules

    DC≅Hom_R(E,Nak_R(E)).                          (24)

The right-hand side belongs to add(C⊕Hom_R(E,Q)). Equations (23)--(24)
therefore prove

    id(_C C)≤r=p-1.                                (25)

If A were a counterexample with its left regular dimension finite, (8)
and (21) would force

    id(_C C)≤p-1,        id(C_C)=∞,                 (26)

with one fewer simple module. When V=0, the same argument makes C
self-injective, and (21) excludes a counterexample. Thus the
full-envelope construction cannot supply a first counterexample from
an old corner already known to satisfy GSC.

## Canonical implications

Under finite right augmentation pd, projective source additions preserve
each regular-side finiteness condition, not merely finite right findim.
The smaller flag required by the Frobenius strict-gap test must therefore
already be a GSC counterexample. If its envelope is retained, its old
corner must itself be a counterexample with one fewer simple module.

These implications close the proposed use of a GSC-symmetric smaller
flag as a finite-augmentation starting algebra. They do not exclude
proper flags whose envelopes are not retained, nor the independent dg
and actual-counit constructions. No claim that all Frobenius flags
satisfy GSC is made. A construction of the required finite regular side
and opposite infinitude is still missing.

The proof uses no computation and produces no data/ file.
