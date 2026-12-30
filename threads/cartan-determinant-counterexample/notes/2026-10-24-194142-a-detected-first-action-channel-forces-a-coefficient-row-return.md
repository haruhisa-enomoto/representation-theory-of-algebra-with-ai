# A detected first action channel forces a coefficient-row return

Date: 2026-10-24T19:41:42+09:00
Agent: /root
Status: `proved/agent`, over Q; not independently audited or owner-checked.
No computation is used.

This is a new homological continuation of `/root/geometric_orientation`'s
actual module W* in `2026-10-24-194142-an-induced-radical-quotient-realizes-a-noninflated-negative-unit.md`. The source, quotient maps,
annihilator and negative Cartan determinant proved there are constructing
inputs, not independently audited here. The full old approximations are
the constructing input of `/root/graded_realization` in
`2026-10-24-194142-the-balanced-completion-retains-a-two-periodic-coefficient-row.md`.

Write R0=rad P0, N*=X^3_a plus L_b with
L=Z^2 plus S2^2 plus X, and W*=R0 plus N* as R-modules. Put
G*=G16 plus W*, Lambda*=End_B(G*), H=Hom_B(G*,-).

## 1. The two actual changed-cover kernels

Every map from W* to an inflated target factors through W*/W*M=R0.
The map q_J:P0 plus X->J1 remains full for G*: every R0->J1 has
vertex-0 image zero and hence factors X. Indeed a map is specified on
the generators a,b of R0, and their coefficient-ideal images map to zero
in J1. Its kernel is still R0. Thus

    0->H(R0)->H(P0) plus H(X)->H(J1)->0.           (1)

For p=(a,b):P1^2->R0, the new-source defect is one-dimensional.
The actual values h(R0,R0)=6, h(R0,P1)=5, h(R0,J1)=5 and
h(R0,S2)=0 show that the liftable endomorphisms have dimension
2*5-5=5. The identity is not liftable, because R0 is nonprojective.
Therefore its class spans the defect, and the quotient pi:W*->R0
supplies the complete new-source defect. The corrected full map is

    (p,pi):P1^2 plus W*->R0.                      (2)

As an R-module its kernel is P1^2 plus N*, via

    (t,n) |-> (t,(-p(t),n)).

Its M action is (t,n)m=(0,-p(t)m). Negating N* removes the minus
sign. The two action channels are independent, so the kernel is
the actual B-direct sum E_a plus E_b, where

    E_a=(P1 tensor_R B)/K = P1 plus X^3,
    E_b=(P1 tensor_R B)/preimage(J1 in A/IA)
       =P1 plus L.                               (3)

Here the first quotient uses K=ker(U->X) inside e1M=A, and the
second quotient uses the kernel of A->A/IA->L. These submodules
are annihilated by M, so both are actual B-quotients. Their actions
are respectively the first and second action channels already specified
for W*. Their dimensions are 49 and 33. Hence applying H to (2) gives

    0->H(E_a) plus H(E_b)
      ->H(P1)^2 plus H(W*)->H(R0)->0.             (4)

## 2. The first channel has an invisible action quotient

The exact annihilator of E_a is

    ann_M E_a=J1 plus X^3.                        (5)

Indeed the quotient P1/J1 has e1 at vertex 1 and a',c,d at vertex 2.
The former acts on the root X buffer by the identity. The three latter
vectors act respectively by 1,x,y on the index module T/I^2 of X^3.
These three operators have independent root and child outputs. Thus
none of their nonzero linear combinations annihilates all M. This proves
(5); the coefficient row and the action image are plainly annihilated.

Every map G*->E_a has image in (5). For inflated summands this follows
immediately from their zero M action. For a balanced F_i, an arbitrary
B-map induces an R-map

    F_i/ann_M F_i=X_i -> E_a/ann_M E_a=P1/J1.

Every such R-map is zero. The a' map of X_i is an isomorphism, so
its vertex-2 image must lie in the a' line of P1/J1. On the other hand
the c equation says that a nonzero vertex-1 image would have nonzero
image in the independent c line. Therefore the vertex-1 map is zero,
and the a' equation then kills the vertex-2 map. The target has no
vertex-0 space. This proves the assertion for all five F_i.

Finally a map W*->E_a induces an R-map on M-quotients

    R0 -> P1.

Every such map has coefficient-row image in J1, by the explicit radical
source equations in `2026-10-24-194142-the-radical-pairing-and-the-two-lifting-defects.md`: its generator images are
p=t and q=zeta xy. Consequently the original W* map also has image
in the preimage J1 plus X^3, which is (5).

Inclusion in (5) therefore gives an actual natural isomorphism

    H(E_a)=H(J1) plus H(X)^3.                     (6)

This equality concerns the represented Hom functor. The B-module E_a
itself is not asserted to split into its annihilator constituents.

## 3. The surviving recurrence

The middle terms in (1) and (4) are Lambda*-projective. Equations
(1),(4),(6) imply that the stable second syzygy of H(J1) has H(J1)
as a direct summand:

    Omega^2 H(J1) is stably isomorphic to
      H(J1) plus H(E_b).                          (7)

The projective H(X)^3 term has been omitted from (7).

The module H(J1) is nonprojective. Restriction to the old inflated R
summand sends it to the indecomposable R-module J1, of dimension 12.
For an old noninflated F_i the same restriction is its annihilator,
of dimension greater than 12. For W* it is J0 plus N*, of dimension
62. Hence none of these projectives can occur in a decomposition of
H(J1). The remaining projectives restrict to the old inflated modules,
none isomorphic to J1. Krull--Schmidt then excludes projectivity.

A nonprojective module with finite projective dimension cannot occur
as a stable direct summand of its second syzygy: finite positive
projective dimension would have to drop by two. Thus (7) proves

    pd_(Lambda*) H(J1)=infinity,
    gldim Lambda*=infinity.                       (8)

The actual noninflated adjunction has Cartan determinant -1, but its
first changed approximation contains a channel whose entire represented
Hom functor remains the full coefficient row plus projectives.

## 4. An obstruction for all quotients with a detected first channel

The argument gives a larger exact scope. Keep the actual balanced B and
G16, but choose arbitrary right-R quotient maps

    q:A->N_a,       t:A/IA->N_b.

They need not split, and no left-T stability of their kernels is required.
Form the actual B-module

    W_(q,t)=(R0 tensor_R B)/(ker q in channel a plus ker t in channel b).

Assume the following three linear maps from A to N_a are linearly
independent over Q:

    q,       q composed with L_x,       q composed with L_y.  (9)

Here L_x,L_y are the actual left-T operations on A, applied before its
right-R quotient q. Condition (9) is meaningful without a left-T action
on N_a. Under exactly this condition,

    gldim End_B(G16 plus W_(q,t))=infinity.        (10)

To prove (10), its M-quotient is again R0 and its M-image is N_a plus N_b.
Thus the full q_J approximation is unchanged, while the defect of p is
one-dimensional and supplied by W_(q,t)->R0, exactly as in Section 1.
The corrected kernel is now E_a(q) plus E_b(t), with underlying R-modules
P1 plus N_a and P1 plus N_b and the two quotient action channels.

Condition (9) says precisely that the a',c,d vectors of P1 are all
detected in E_a(q); it also detects its e1 vector. Therefore

    ann_M E_a(q)=J1 plus N_a,
    E_a(q)/ann_M E_a(q)=P1/J1.

The source argument of Section 2 applies without any change: every
X_i->P1/J1 is zero, and every R0->P1 has coefficient-row image. All
G16 plus W_(q,t) maps into E_a(q) thus land in its annihilator. It follows
that H(E_a(q))=H(J1) plus H(N_a), and the two full approximations give

    Omega^2 H(J1) is stably isomorphic to
      H(J1) plus H(N_a) plus H(E_b(t)).            (11)

No projectivity assertion about H(N_a) is needed.

For completeness, W_(q,t) is a new split indecomposable. Its M-quotient
is the split indecomposable R0, and its whole remaining submodule is its
M-image; the same nilpotent-kernel argument as for W* proves locality.
It has nonzero M action by (9), and cannot equal F_i: its M-quotient is
indecomposable R0, whereas F_i/F_iM has the displayed nontrivial direct
decomposition. The old inflated summands have zero M action.

The restriction of H(W_(q,t)) to R has dimension greater than 12, since
its annihilator contains J0 plus N_a plus N_b and N_a is nonzero. The
restriction argument of Section 3 therefore still proves H(J1)
nonprojective. Equation (11) forces its infinite projective dimension,
proving (10).

The specified W* satisfies (9) through the root and two child X buffers.
More generally, changing either quotient within this operation while
retaining (9) cannot remove the return. A further construction must
change that detection condition, the separation of the two channels,
or another hypothesis used in the actual approximation argument.
