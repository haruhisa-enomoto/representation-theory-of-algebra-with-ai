# Endomorphism Tor and all relative-cover obstructions

Date: 2026-09-12T21:00:36+09:00
Agent: /root
Status: proved/agent; checked directly below, not independently audited
Scope: finite-dimensional algebras over every field, id(_A A)=2

The first relative-cover obstruction is part of a derived evaluation
defect whose entire left regular dual vanishes. Its later cohomology
groups are Tor groups over the actual endomorphism algebra of the
canonical top. This identifies the successive obstructions to repeating
the covers. No vanishing theorem for those groups, or GSC resolution,
is asserted.

## 1. Conventions and statement

Use the actual canonical bimodules of claims 112 and 113:

    T=DA, V=Ext_right-A^2(T,A), Q=V tensor_A T,
    E=End_left-A(V)^op, W=Hom_left-A(V,Q).

If e in E corresponds to f_e in End_A(V), put v e=f_e(v) and
e w=w composed with f_e. Thus V is an A-E bimodule and W is an
E-A bimodule. The original right A action on V defines lambda:A->E.
The left A action on W is the restriction along lambda. Write

    G2={H in A-mod : Hom_A(H,A)=Ext_A^1(H,A)=0}.

The term V-generated means a quotient of a finite direct sum of V.
The prior results give V,Q in G2 and, naturally for finite left H,

    Tor_2^A(T,H)=Hom_A(V,H),
    Ext_A^2(H,A)=D Hom_A(V,H).                         (1)

In particular V is projective in the inherited exact structure of G2.
The ordinary endomorphism-balanced evaluation is split and has kernel

    O_Q=ker[V tensor_E W -> Q],

which belongs to G2 and is V-generated. These facts, including the
actual section, are proved in [the action comparison](2026-09-10-191201-canonical-action-cokernel-and-the-relative-quotient.md).

Let epsilon be derived evaluation and put

    B=V tensor_E^L W,
    L=cone[epsilon:B->Q][-1],
    M_0=O_Q, M_i=Tor_i^E(V,W) for i>=1.

Then L is bounded above with finite cohomology in each degree, and

    H^(-i)L=M_i for i>=0,       H^(>0)L=0,
    RHom_left-A(L,A)=0.                                (2)

For all i>=0 there are natural right A-module statements

    Ext_A^1(M_i,A)=0,
    Ext_A^2(M_i,A)=Hom_A(M_(i+1),A),
    Hom_A(M_0,A)=0.                                    (3)

Consequently

    O_Q=0 iff Hom_A(Tor_1^E(V,W),A)=0
          iff Tor_1^E(V,W) belongs to G2.               (4)

Starting at K_0=Q, take epimorphic right add(V)-approximations
P_i->K_i and let K_(i+1) be their kernels whenever K_i is
V-generated. Every constructed kernel belongs to G2. The exact
successive tests are

    K_1 is V-generated iff O_Q=0;
    K_(i+1) is V-generated iff Tor_i^E(V,W)=0,          (5)

where the second assertion for i>=1 assumes O_Q=0 and
Tor_j^E(V,W)=0 for 1<=j<i. In particular the covers can be
continued with every kernel V-generated exactly when all positive
Tor groups vanish: (4) then already removes O_Q. This is also
equivalent to derived evaluation B->Q being an isomorphism.
These conditions are independent of the choices of covers and are
not asserted equivalent to GSC.

## 2. The derived evaluation retains the entire regular dual

For H in G2, duality and the bound pd(T_A)=2 imply

    T tensor_A^L H=Hom_A(V,H)[2].                       (6)

The shift is cohomological: the right-hand module occurs in degree
-2. At H=V, (6) is the following A-E bimodule identity:

    T tensor_A^L V=(_lambda E_E)[2].                    (7)

Here the right E action on Hom_A(V,V) is postcomposition with
f_e, and its left A action is precomposition with right
multiplication on V. Under the vector-space identification
e<->f_e these are right multiplication by e and left
multiplication by lambda(a), respectively. This verifies the
actions in (7); replacing them by an unrelated regular action
would not suffice.

Associativity of derived tensor now gives

    T tensor_A^L B=Res_lambda(W)[2].                    (8)

At Q, (6) identifies T tensor_A^L Q with the same module W[2].
Under these two identifications, T tensor_A^L epsilon is the identity.
To check the map, choose a finite projective presentation at the start
of an E-projective resolution P_bullet->W. A map
V tensor_E P_0->Q is specified by the corresponding map
P_0->Hom_A(V,Q)=W. Naturality of (1) identifies its degree -2
Tor map with that same map P_0->W. After passage to the cokernel
of P_1->P_0 the induced endomorphism of W is the identity.
Both source and target of (8) have only degree -2 cohomology,
so this proves the asserted isomorphism of complexes.

For completeness, epsilon can be constructed from the natural map
W[0]->RHom_A(V,Q) and derived tensor-Hom evaluation. Equivalently
it is the chain map V tensor_E P_bullet->Q obtained from P_0->W;
the image of P_1 is killed, so it is indeed a chain map. These
descriptions induce the ordinary evaluation in degree zero.

It follows that T tensor_A^L L=0. Finite-dimensional tensor-dual
adjunction, with DT=_A A, gives the second line of (2).
The cohomology sequence of L->B->Q gives the first line, because
ordinary evaluation onto Q is surjective.

A finite right-projective resolution of T has width two. Its tensor
totalizations therefore have only finitely many summands in every
degree even when the E-projective resolution is infinite. One can
retain the right A action on W using its free E-bar resolution,
whose individual terms remain finite-dimensional. Thus these are
actual bimodule constructions, with no assumed finite E-resolution.
For (3) only their underlying left A-complexes are needed.

## 3. The adjacent Tor groups exchange their regular duals

Take a left injective resolution of A in degrees 0,1,2. The
hyper-Ext spectral sequence for L has

    E_2^(p,q)=Ext_A^p(M_q,A),
    0<=p<=2, q>=0,

and converges to zero by (2). Every total diagonal has at most
three terms, so there is no unbounded convergence issue. The only
possible nonzero differential is

    d_2:Hom_A(M_(q+1),A) -> Ext_A^2(M_q,A).             (9)

No differential meets column p=1; all its entries therefore vanish.
Every map (9) is injective and surjective because both its source
and target must disappear at the limiting page. The unmatched
entry Hom_A(M_0,A) also vanishes. This proves (3).

By (1), Ext_A^2(O_Q,A)=D Hom_A(V,O_Q). Since O_Q is V-generated,
Hom_A(V,O_Q)=0 forces O_Q=0. Conversely O_Q=0 makes its second
regular Ext zero. Combining this observation with (3) at i=0 gives
the first equivalence in (4). The second uses the unconditional
first-Ext vanishing for M_1.

In particular, nonzero O_Q forces the first Tor group to have a
nonzero map to A. That Tor group cannot then be V-generated,
since Hom_A(V,A)=0. This is a necessary feature of a nonzero
obstruction, not a reason it is impossible.

## 4. Kernels of successive actual approximations

We first record a general left-module comparison. Let H in G2
be V-generated, let p:P->H be an epimorphic right add(V)-approximation,
and write K=ker p and W_H=Hom_A(V,H). Define ordinary evaluation

    epsilon_H:V tensor_E W_H -> H.

It is surjective. The regular Ext sequence first gives Hom_A(K,A)=0.
It identifies Ext_A^1(K,A) with the kernel of
Ext_A^2(H,A)->Ext_A^2(P,A). By (1) the dual of this last map
is Hom_A(V,P)->Hom_A(V,H), which is onto by the approximation
property. Thus K belongs to G2.

Applying Hom_A(V,-) to p gives an exact sequence

    0->Hom_A(V,K)->Hom_A(V,P)->W_H->0,                 (10)

whose middle term is projective over E. Tensor (10) with V and
use the evaluation isomorphism
V tensor_E Hom_A(V,P)=P. The image of the first resulting map
inside P is exactly trace_V K. Comparing its cokernel with p gives

    0->trace_V K->K->ker epsilon_H->0.                 (11)

No right A action on P or K is required or asserted. At H=Q,
(11) is precisely the first test in (5).

Suppose now that O_Q=0. Set Z_1=ker[Hom_A(V,P_0)->W].
Equation (10) identifies Z_1 with Hom_A(V,K_1). Tensoring this
short exact sequence and using epsilon_Q as an isomorphism gives

    0->Tor_1^E(V,W)->V tensor_E Z_1
      --epsilon_(K_1)-->K_1->0.                      (12)

The indicated map is ordinary evaluation: its composition with
K_1->P_0 is the tensor of the inclusion Z_1->Hom_A(V,P_0).
Thus (11), now at H=K_1, says

    K_2/trace_V K_2=Tor_1^E(V,W).                     (13)

If the right side is zero, epsilon_(K_1) is an isomorphism.
Repeat with an epimorphic right add(V)-approximation of K_1.
Equation (10) supplies the next projective step over E, and ordinary
dimension shifting identifies the new evaluation kernel with
Tor_2^E(V,W). Continuing proves (5) by induction. Since (4) shows
that vanishing of Tor_1 already implies O_Q=0, the complete
continuation criterion is simply Tor_i^E(V,W)=0 for every i>=1.
By (2), the same condition is equivalent to epsilon being an
isomorphism in the derived category. Nonminimal
covers only change the E-syzygies by projective summands and do
not change any of these positive Tor groups.

## 5. What this leaves to prove

The splitting of the original evaluation does not eliminate O_Q.
It places O_Q at the top of the explicit regular-orthogonal complex
L. The next coefficient supplies exactly the regular dual needed to
cancel its second Ext. A proposed proof that every such Tor group
is V-generated would eliminate the whole defect: Hom_A(M_i,A)
would vanish for i>=1, so (3), (1), and generation would force
M_i=0 for all i>=0. That generation statement has not been proved.

Even simultaneous vanishing of O_Q and all these Tor groups proves
only that derived evaluation B->Q is an isomorphism and that the
specified relative resolutions exist. No argument here turns that
fact into Q=0. The unrestricted dimension-two symmetry target
therefore remains open at this checkpoint.

## Canonical implications

Claim 114 records the derived regular-dual annihilation, the Tor
comparison, and the exact higher-cover tests. Claim 113 retains the
specific finite balancing quotient and canonical action information
on which this result depends. No computation or data output was used.
