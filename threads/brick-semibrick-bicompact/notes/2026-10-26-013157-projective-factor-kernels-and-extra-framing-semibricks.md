# Projective-factor kernels create extra framing semibricks

Date: 2026-10-26T01:31:57+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked

Use finite left modules over an algebraically closed field k of arbitrary
characteristic. The representable covers in Claim 157 can be used without
choosing lifts: taking full preimages gives a fully faithful embedding
of framing categories. However, choosing smaller lifts creates an affine
family of pairwise Hom-orthogonal bricks over the auxiliary algebra,
all projecting to one original framed object. A nonzero projective-factor
kernel is therefore a concrete source of extra semibricks.

In a hypothetical minimal counterexample, at any loopless regular-socle
simple of injective dimension greater than one, these extra families have
parameter dimension at least a positive constant times the square of the
original brick dimension. An explicit nine-dimensional auxiliary algebra
already has an infinite semibrick when its original eight-dimensional
algebra has only five bricks. This explains why the unrestricted version
of Claim 158's ordinary one-point-extension construction does not preserve U.

## 1. Full preimages preserve every Hom space

Let C be finite-dimensional, let F_1,...,F_r be k-linear covariant
functors from mod C to finite-dimensional vector spaces, and fix
natural surjections

    pi_(i,Q):Hom_C(R_i,Q) -> F_i(Q).

Write I_i(Q)=ker pi_(i,Q). No exactness of the F_i is required.
Define the framing category Fr(F) to have objects

    (Q,(N_i)),            N_i subset F_i(Q),

and morphisms f:Q -> Q' satisfying F_i(f)(N_i) subset N_i' for all i.
Put R=direct-sum_i R_i, as a C-k^r bimodule, and

    Lambda=[ C   R  ].
           [ 0  k^r ]

A Lambda-module is (Q,(V_i),(alpha_i)), with
alpha_i:V_i -> Hom_C(R_i,Q). The functor

    Phi(Q,(N_i))
       =(Q,(pi_(i,Q)^{-1}(N_i)),(inclusion))              (1)

is fully faithful. Indeed a Lambda-map between these objects is
uniquely determined by its C-component f; the source-vertex maps must
be its restrictions to the indicated subspaces. Naturality of pi gives

    Hom_C(R_i,f)(pi_(i,Q)^{-1}(N_i))
        subset pi_(i,Q')^{-1}(N_i')
    if and only if F_i(f)(N_i) subset N_i'.               (2)

Thus its image consists exactly of the modules with every alpha_i
injective and I_i(Q) contained in im alpha_i.

There is a left adjoint P to Phi, defined on all Lambda-modules by

    P(Q,(V_i),(alpha_i))=(Q,(im(pi_(i,Q) alpha_i))).       (3)

For a target Phi(Q',(N_i')), a module map is determined by a C-map f,
and its existence says exactly that F_i(f) sends the subspace in (3)
into N_i'. This proves the adjunction directly. One has P Phi=id.
The composite Phi P replaces im alpha_i by

    im alpha_i + I_i(Q).                                (4)

We call (4) saturation. The adjunction does not make P exact or make
it preserve bricks. Those properties are not asserted.

## 2. All linear sections of a brick framing are Hom-orthogonal

Suppose (Q,(N_i)) is a brick in Fr(F); explicitly,

    {f in End_C(Q): F_i(f)(N_i) subset N_i for every i}
       =k id_Q.                                        (5)

Put a_i=dim N_i and p_i=dim I_i(Q). Choose, independently for each i,
a linear section

    sigma_i:N_i -> pi_(i,Q)^{-1}(N_i).

Viewed as maps into Hom_C(R_i,Q), these define a Lambda-module

    X_sigma=(Q,(N_i),(sigma_i)).                         (6)

The space of choices is an affine space of dimension

    sum_i a_i p_i.                                     (7)

Every X_sigma is a brick, and any two distinct choices give
Hom-orthogonal modules in both directions. To see this, a map
X_sigma -> X_sigma' consists of f in End_C(Q) and g_i in End_k(N_i)
with

    Hom_C(R_i,f) sigma_i=sigma_i' g_i.

After applying pi, one gets F_i(f)|_(N_i)=g_i. Equation (5) makes
f=lambda id_Q and all g_i=lambda id_(N_i). If sigma!=sigma', the
displayed equality forces lambda=0. If sigma=sigma', its solutions
are precisely the scalar endomorphisms. This proves both assertions.

All these modules have the same dimension vector, project under P
to the same brick, and saturate to the same Phi(Q,(N_i)). Moreover the
adjunction unit is a monomorphism fitting into

    0 -> X_sigma -> Phi(Q,(N_i))
      -> direct-sum_i S_(new,i)^{p_i} -> 0.              (8)

Thus a single fixed auxiliary brick contains this whole semibrick
of submodules. If any a_i p_i is positive, (6) is an infinite
semibrick, so Lambda fails finite-size uniqueness. The construction
is algebraic: after fixing bases, its action matrices depend linearly
on the section parameters.

Consequently a nonzero kernel on an active framing component is not
merely a possible nuisance in the representable-cover construction.
It necessarily creates an infinite auxiliary semibrick over a single
brick of Fr(F). Full preimages preserve Hom, but they do not make the
rest of mod Lambda subject to U of the original category.

## 3. The projective-factor kernel grows in a minimal counterexample

Assume A is a minimal counterexample under Claim 58, and fix a
simple S=S_i in soc(_A A) with

    Ext_A^1(S,S)=0,          id_A S>1,                   (9)

where infinite injective dimension is included. Set

    L_i=e_i soc(_A A),       C=A/L_i,       T=tau_A^{-1}S.

Claim 152 excludes injective S. A minimal injective presentation of
S shows that the projective cover of T has S_j-multiplicity
dim Ext_A^1(S_j,S). Hence the first condition in (9) gives

    Hom_A(T,S)=0.

The same presentation gives

    Hom_A(T,A)=D coker(I(S) -> I_1)!=0,                 (10)

using the second condition in (9).

For a faithful nonsimple brick B, let S^m=soc_S B and Q=B/S^m.
Then

    ann_A Q=L_i.                                       (11)

Indeed a kills Q exactly when aB is contained in soc_S B. This is
equivalent to JaB=0 and (1-e_i)aB=0, where J=rad A. Faithfulness of
B turns these into Ja=0 and (1-e_i)a=0, namely a in L_i.

The AR cover on mod C is

    Hom_C(T/L_iT,Q)=Hom_A(T,Q)
       -> D Ext_A^1(Q,S).                              (12)

Its kernel consists of maps through A-projectives; denote its
dimension by p(B). There is a constant eta>0 depending only on A
and S such that

    p(B)>=eta dim B                                    (13)

for every faithful B as above.

To prove this, choose a fixed nonzero u:T -> A using (10). Its image
is not contained in L_i: that ideal is a sum of copies of S, whereas
Hom_A(T,S)=0. Choose t in T with a=u(t) outside L_i. There is b in A
annihilating S with ba!=0. If (1-e_i)a!=0 use b=1-e_i; otherwise
Ja!=0 and one can choose b in J.

For every q in Q, the composite

    T --u--> A --(x |-> xq)--> Q

belongs to the kernel in (12). Evaluation at t therefore maps that
kernel onto a subspace containing aQ. Consequently

    p(B)>=rank(a:Q -> Q).                              (14)

Since a preserves S^m and b annihilates S^m, multiplication by ba on
B factors through multiplication by a on Q. Claim 59's action-rank
bound for the fixed nonzero element ba gives

    rank(a:Q -> Q)>=rank(ba:B -> B)>=eta dim B.

This proves (13).

Let a(B) now denote the single isotypic defect

    dim ker[Ext_A^1(B,S) -> Ext_A^1(S^m,S)].

Claim 157 gives a(B)>=epsilon dim B outside a finite set. Claim
155's completion expresses B by a scalar-stabilizer subspace of
D Ext_A^1(Q,S) of dimension a(B). Applying Section 2 to (12) produces,
over the fixed auxiliary algebra

    Lambda=[ C  T/L_iT ],
           [ 0     k  ]

an affine semibrick of parameter dimension a(B)p(B), all above this
one B. In particular this dimension is at least
epsilon eta (dim B)^2 outside a finite set.

This is a theorem about the auxiliary Lambda. It supplies no new
A-bricks, since the entire affine family projects to B. In the case
id_A S=1, the kernel (10) vanishes, which is exactly the distinction
used by Claim 158.

## 4. An explicit eight-dimensional original and nine-dimensional cover

Here is a complete symbolic example of the failure of unrestricted
U transfer. Use the d=3 algebra from
[the infinite-injective-dimension boundary](2026-10-26-010801-uniqueness-with-infinite-injective-dimension-at-the-socle.md).
Write

    R=k I_3 + strictly upper triangular matrices,
    a=E_12,       b=E_13,       c=E_23.

The only nonzero product of radical basis elements is ac=b.
Let M be the natural row right R-module, generated by m_1=(1,0,0),
and put

    A=[ R  0 ].
      [ M  k ]

Thus dim A=8, A has exactly five bricks, U(A) holds, and
Hom_A(DA,A)=0. These facts and the faithful injective brick I_s
are established in the cited note and its inherited full-triangular
classification. Let S=S_s be the sink simple.

The right-module presentation R -> M, x |-> m_1 x, has kernel kc.
Dualizing it gives the first two injective terms for S, and applying
the inverse Nakayama equivalence gives

    0 -> P_s -> P_r -> T=tau_A^{-1}S -> 0,

where P_s -> P_r sends 1 to m_1 in the sink component M. Hence

    T=(R,M/k m_1),             e_r T=R.

For an R-module Q viewed as (Q,0) over A, one has

    Hom_A(T,Q)=Q,
    [projectives](T,Q)=cQ,
    D Ext_A^1(Q,S)=M tensor_R Q=Q/cQ.                    (15)

For the middle equality, a map T -> P_r is induced by right
multiplication by x in R with m_1 x=0, so x belongs to kc.
There is no map T -> P_s. Composing with P_r -> Q gives exactly
cQ. Alternatively, the tensor presentation gives the quotient
in (15) directly.

Ignoring the kernel in (15) gives the ordinary one-point extension

    Lambda=[ R  R ],
           [ 0  k ]

of dimension nine. This is the auxiliary cover algebra, not the
endomorphism algebra of the BB tilt asserted under Claim 158's
additional hypothesis.

For t in k and also t=infinity, take the left ideals

    L_t=k(a+t b),             L_infinity=k b,

and define Lambda-modules

    Q_t=R/L_t,       X_t=(Q_t,k,1+L_t).                 (16)

Here the last entry specifies the source vector in Q_t, under
Hom_R(R,Q_t)=Q_t. A morphism X_t -> X_s has a scalar lambda at
the source. Its R-component is forced to send 1+L_t to
lambda(1+L_s). If lambda!=0, it is well-defined only when
L_t subset L_s, hence only when t=s. If lambda=0, it is zero,
because 1+L_t generates Q_t. Thus

    End_Lambda(X_t)=k,
    Hom_Lambda(X_t,X_s)=0 for t!=s.                     (17)

This is an infinite semibrick of dimension vector (3,1). In
particular U(Lambda) fails, although U(A) holds.

## 5. Saturation collapses the displayed family

In (15), saturation replaces the source line in (16) by

    N_t=k(1+L_t)+cQ_t=span(1+L_t,c+L_t).                (18)

For finite t, right multiplication by 1-tc induces an R-module
isomorphism Q_t -> Q_0, because

    (a+t b)(1-tc)=a.

It takes the plane N_t onto N_0. Hence all finite-t saturations
are isomorphic.

The correspondence with A is especially direct here. An A-module
B=(Q,V,f) has Hom_A(B,S_s)=0 exactly when
f:M tensor_R Q -> V is onto. Since M tensor_R Q=Q/cQ,
its kernel lifts to a subspace N of Q containing cQ. Thus the
saturated object (Q,N) reconstructs

    B=(Q,Q/N, quotient Q/cQ -> Q/N).                    (19)

For t=0, the identification

    Q_0 -> DM,        1 |-> v_3, c |-> v_2, b |-> v_1

is R-linear, and (19) becomes I_s=(DM,k,evaluation).
Consequently all finite-t objects in (16) project to the same
faithful injective A-brick I_s.

At t=infinity, the nonzero endomorphism given by right multiplication
by c on R/kb preserves N_infinity and has square zero. Its saturation,
and its reconstructed A-module, are not bricks. Thus projection
can both identify infinitely many auxiliary bricks and turn an
auxiliary brick into a nonbrick.

Sections 4--5 require no QPA calculation: the displayed multiplication,
maps and Hom equations prove the assertions in every characteristic.

## Canonical implications

Strengthen Claim 157's representable-cover description by the full-preimage
embedding and the affine semibricks of linear sections. The linear bound
on original brick dimension remains valid; auxiliary brick-infinitude
cannot be transferred back by these covers. Under (9), the unwanted
section parameters even grow quadratically along a minimal-counterexample
family.

Add the explicit failed transfer to Claim 158's boundary evidence. Its
injective-dimension-one theorem is unchanged. The full finite-size
uniqueness conjecture remains open. No new data output or independent
audit is used.
