# The exact two-stage obstruction to the canonical double-cosyzygy map

Date: 2026-09-09T08:47:19+09:00
Agent: /root/gsc_n2 and /root/gsc_n2/tau_orbit_transport_audit; checked and finalized by /root
Status: proved/agent; independently audited.
Origination: /root requested an exact canonical image obstruction;
the two-stage sequence and injective-trace description were derived here.

All modules below are finite right A-modules. Use the canonical
injective coresolution, written as two short exact sequences,

    epsilon_0: 0->A --a--> I0 --pi--> Z1->0,
    epsilon_1: 0->Z1 --i--> I1 --c--> Z->0,

where Z=Z2, b=i pi:I0->I1, and

    xi=epsilon_0 epsilon_1 in Ext_A^2(Z,A).

Put T=D A. The canonical double-cosyzygy map has target

    alpha:End_A(A)->S=End_A(Z)/[add T].

The earlier identification with the stable endomorphisms of W may
be applied afterward. These calculations use the displayed injective
coresolution itself; heredity of S is not needed.

## 1. Endomorphisms of Z realize every class in Ext^2(Z,A)

Let H=Ext_A^2(Z,A). The map

    kappa:End_A(Z)->H,    z |-> z^*xi,

is surjective, with kernel

    {c h : h in Hom_A(Z,I1)}.

Indeed the connecting map Hom(Z,Z)->Ext^1(Z,Z1) for epsilon_1
is onto because I1 is injective. Its kernel is exactly the displayed
set. The connecting map Ext^1(Z,Z1)->Ext^2(Z,A) for epsilon_0 is
an isomorphism because I0 is injective.

For a0 in End_A(A), injectivity allows a0 to be extended through
I0 and then I1, inducing an endomorphism z of Z. Naturality gives

    kappa(z)=(a0)_*xi.

Conversely an endomorphism z admits an actual endomorphism of the
entire displayed two-step coresolution if and only if

    kappa(z) belongs to { (a0)_*xi : a0 in End_A(A) }.

The two explicit lifting stages below also prove this converse.

## 2. The two-stage obstruction group

Define

    D=H/{(a0)_*xi : a0 in End_A(A)}.

There is a natural short exact sequence of k-vector spaces

    0 -> coker[ b^*:Ext_A^1(I1,A)->Ext_A^1(I0,A) ]
      -> D
      -> ker[ i^*:Ext_A^2(I1,A)->Ext_A^2(Z1,A) ] -> 0.    (1)

To obtain it, apply Hom_A(-,A) to epsilon_1:

    Ext^1(I1,A) --i^*--> Ext^1(Z1,A)
      -> Ext^2(Z,A) --c^*--> Ext^2(I1,A)
      --i^*--> Ext^2(Z1,A).

Applying the same functor to epsilon_0 gives

    End(A) -> Ext^1(Z1,A) --pi^*--> Ext^1(I0,A) -> 0,

where surjectivity uses Ext^1(A,A)=0. The composite of the first
connecting maps is a0 |-> (a0)_*xi, and pi^*i^*=b^*. Taking the
indicated quotient gives (1).

Here is the concrete lifting meaning of both stages.

For z in End_A(Z), its rightmost obstruction in (1) is

    c^*(z^*xi)=(z c)^*xi in Ext_A^2(I1,A).              (2)

It vanishes exactly when there is v1:I1->I1 with

    c v1=z c.

This follows from the Hom(I1,-) sequence for epsilon_1 and the
isomorphism Ext^1(I1,Z1)=Ext^2(I1,A) given by epsilon_0.

Choose such a v1. Its restriction to Z1 gives h:Z1->Z1. The
remaining obstruction is

    [ pi^*(h^*epsilon_0) ]
      in coker[ b^*:Ext^1(I1,A)->Ext^1(I0,A) ].          (3)

A change of v1 has the form v1 |-> v1+i t with t:I1->Z1. It changes
(3) by b^*(t^*epsilon_0). Conversely every element of Ext^1(I1,A)
is t^*epsilon_0 for some t, because I0 is injective. Thus (3) is
independent of the choice and vanishes precisely when v1 can be
adjusted so that h pi lifts through pi to v0:I0->I0. Such a v0
preserves A=ker pi and induces the required a0:A->A.

This proves that (2) alone is only the lift to I1, not the complete
backward-lifting criterion.

## 3. Passing to the quotient by all injective factorizations

Set Delta=Ext_A^2(T,A), with right End_A(T)-action by precomposition.
Let J_T be the following explicit subspace of H:

    J_T=im[ Delta tensor_(End T) Hom_A(Z,T) -> H ],
             delta tensor h |-> h^*delta.               (4)

Then

    kappa([add T])=J_T.                                 (5)

For one inclusion, a factorization z=v h through T satisfies
kappa(z)=h^*(v^*xi). Conversely the connecting construction of
Section 1, with T in place of Z, gives a surjection

    Hom_A(T,Z)->Ext_A^2(T,A),    v |-> v^*xi.

Hence every generator h^*delta in (4) is kappa(vh) for an injective
factorization. Finite sums and add(T) give exactly (5).

Since ker kappa already factors through I1, kappa induces a natural
vector-space identification

    S=End_A(Z)/[add T] = H/J_T.

Under this identification alpha is a0 |-> (a0)_*xi modulo J_T.
In particular the exact stable image obstruction is

    coker alpha = H/( {(a0)_*xi} + J_T )
                = D / image_D(J_T).                    (6)

Equivalently, the stable class of z lies in im alpha if and only if
z^*xi belongs to {(a0)_*xi}+J_T. This is the precise criterion
modulo injectives. The raw class (2) need not be invariant under
changing z by an injective factorization; its change is exactly
c^*J_T. It should not be used as the entire stable obstruction.

## 4. When Ext^2(I1,A) vanishes

If Ext_A^2(I1,A)=0, every endomorphism z lifts to I1. Formula (1)
then identifies

    D=coker[ b^*:Ext_A^1(I1,A)->Ext_A^1(I0,A) ].

The stable cokernel of alpha is this space modulo the explicitly
transported image of J_T. Thus restriction vanishing removes the
second-stage group but leaves a precise first-stage obstruction.

In particular, if b^* is onto, then alpha is onto. The stronger
condition Ext_A^1(I0,A)=0 is sufficient. Without one of these
conditions, the remaining question is exactly whether the image of
the injective trace (4) fills that cokernel; no vanishing is inferred
merely from the hypothesis Ext_A^2(I1,A)=0.

These formulas are actual canonical module and Ext statements. They
do not supply a nonzero canonical defect, force W=0, or infer that
heredity of S annihilates the displayed cokernel.

## 5. The surviving second-stage obstruction is a source Tor group

Added: 2026-09-09T08:24:59+09:00.
Origination: /root/gsc_n2 proposed the evaluation-kernel quotient;
this audit verified it and identified the kernel with Tor below.

Put R=End_A(T) and write the natural evaluation maps as

    Psi_X:Delta tensor_R Hom_A(X,T)->Ext_A^2(X,A),
          delta tensor h |-> h^*delta.

For X in add(T) these are isomorphisms. Applying Hom_A(-,T) to
epsilon_1 gives a short exact sequence, since T is injective.
Right exactness of tensor and the isomorphism Psi_I1 therefore give

    Delta tensor_R Hom(Z,T) -> Ext_A^2(I1,A)
      --r--> Delta tensor_R Hom(Z1,T) -> 0.

Its first image is precisely c^*J_T by naturality. Moreover

    i^*=Psi_Z1 r.

As r is onto, this identifies

    ker[i^*:Ext^2(I1,A)->Ext^2(Z1,A)] / c^*J_T
      =ker Psi_Z1.                                    (7)

Let F1 denote the leftmost term of (1), viewed as a subspace of D,
and let Jbar=image_D(J_T). Quotienting (1) by this trace image gives
the exact sequence

    0 -> F1/(F1 intersect Jbar)
      -> coker alpha -> ker Psi_Z1 -> 0.               (8)

The rightmost term has a further description using epsilon_0.
Applying Hom_A(-,T) to it gives

    0 -> Hom_A(Z1,T) -> Hom_A(I0,T) -> T -> 0,

where Hom_A(I0,T) is projective as a left R-module. Tensoring with
the right R-module Delta gives

    0 -> Tor_1^R(Delta,T)
      -> Delta tensor_R Hom_A(Z1,T)
      -> Delta tensor_R Hom_A(I0,T)
      -> Delta tensor_R T -> 0.

Evaluation identifies the third term with Ext_A^2(I0,A). On the
other hand pi^*:Ext_A^2(Z1,A)->Ext_A^2(I0,A) is an isomorphism,
because A is projective. Naturality of evaluation consequently
identifies the preceding sequence as

    0 -> Tor_1^R(Delta,T)
      -> Delta tensor_R Hom_A(Z1,T)
      --Psi_Z1--> Ext_A^2(Z1,A)
      -> L=Delta tensor_R T -> 0.                      (9)

In particular

    ker Psi_Z1=Tor_1^R(Delta,T),
    coker Psi_Z1=L.

Combining (8)--(9) yields the sharpened canonical obstruction

    0 -> F1/(F1 intersect Jbar)
      -> coker alpha -> Tor_1^R(Delta,T) -> 0.          (10)

Thus alpha-surjectivity forces this source Tor group to vanish;
its vanishing alone leaves the displayed first-stage quotient.
All Hom, tensor and Tor actions here are the actual source
End_A(T)-actions. Formula (10) is a vector-space obstruction
sequence, not a ring structure on the cokernel or a claim that
heredity of S kills either term.

## 6. A single exact sequence of source tensor and Tor groups

Added: 2026-09-09T08:27:51+09:00.
Origination: /root/gsc_n2 proposed the final simplification;
independently checked here.

Write Gamma=Ext_A^1(T,A), with the same right R-action by
precomposition as Delta. Define

    V=Hom_A(Z,T),
    P1=Hom_A(I1,T), P0=Hom_A(I0,T).

The dualized coresolution is exact:

    0 -> V -> P1 -> P0 -> T -> 0,                      (11)

and P0,P1 are projective left R-modules. Evaluation on add(T)
identifies Gamma tensor_R Pj with Ext_A^1(Ij,A). Right exactness
of tensor therefore identifies

    F1=coker[Ext_A^1(I1,A)->Ext_A^1(I0,A)]
      =Gamma tensor_R T.                              (12)

Dimension shifting in (11) also gives the natural identification

    Tor_2^R(Delta,T)
      =ker[Delta tensor_R V -> Delta tensor_R P1].       (13)

Define d_2 as the composite

    Tor_2^R(Delta,T) -> Delta tensor_R V
      --Psi_Z--> H -> D,

whose image lies in F1=Gamma tensor_R T. The assertion about its
image follows because applying c^* gives, by naturality, evaluation
on Delta tensor_R P1, and the initial element lies in the kernel
(13). This defines d_2 directly; no separate spectral-sequence
identification is needed.

Its image is exactly Jbar intersect F1. Indeed every element of
Jbar has a representative Psi_Z(v), v in Delta tensor_R V. If its
class in D belongs to F1, then c^*Psi_Z(v)=0. Since Psi_I1 is an
isomorphism, naturality forces v into the kernel (13). Conversely
every such v defines a trace element in F1. Thus

    im d_2=Jbar intersect F1.

Combining (10)--(13) gives the final exact obstruction sequence

    Tor_2^R(Delta,T) --d_2--> Gamma tensor_R T
      -> coker alpha -> Tor_1^R(Delta,T) -> 0.          (14)

In particular alpha is onto if and only if Tor_1^R(Delta,T)=0 and
d_2 is onto Gamma tensor_R T. The map d_2 need not be injective.
This is an exact criterion for the canonical alpha, not a deduction
that either condition holds when its target algebra is hereditary.

No algebra computation or data output was used.

## Canonical implications

Claim 99 records the exact source tensor--Tor criterion for the actual
canonical map. Neither the source Tor vanishing nor surjectivity of the
evaluation map d_2 follows from the hereditary target alone. The
[dual and evaluation comparison](2026-09-09-084719-the-full-canonical-evaluation-cokernel.md) identifies both obstructions
in the canonical dimension-two setup. No conjecture is resolved.
