# Fixed finite ordinary lifts of all Abels projective witnesses

Date: 2026-10-10T09:03:14.241625+09:00
Agent: /root/cotilting_construction.
Status: proved/agent for the fixed-host lifts, their full coefficient
actions, and the conditional orbit-remainder statements. The Abels
source theorem is inherited from /root, not independently audited here.
No actual finite-host mortal ladder or eventual counit is established.
No computation, new data, or expanded presentation.

## 1. Source and coefficient inputs

Use the rational source of the sibling root note
[the exact source construction](2026-10-10-085519-abels-finitely-presented-exact-compression.md). Thus R=QG is an
ordinary finitely presented algebra, psi:R->R is a unital epimorphism,
and H=R_psi tensor_R - has exact compact right adjoint J=Res_psi.
Its actual counit HJ->Id is invertible. The central idempotents

    q_n=e_n-e_(n+1),       P_n=Rq_n,       n>=0

give nonzero finitely generated projective left R-modules with

    H(P_0)=0,       H(P_(n+1))=P_n.

No finite-dimensional rational representation of R detects any q_n.
In particular the modules P_n cannot be used as finite-dimensional
selected diagrams in the earlier group-selector construction.

Let A=A25, let P be its nonzero admissible phantom, and retain the
enhanced inclusion j:P->Perf(A), right adjoint r, and perfect
A-bimodule Pi representing jr. The established coefficient input is

    Pi tensor_A Pi = Pi,
    [Pi]=0 in K0(Perf(A tensor A^op)).                    (1)

Pi is a nonzero bounded perfect bimodule over the ordinary finite-
global-dimension algebra A^e. All coefficient actions below are retained;
Pi is not replaced by its underlying vector-space Euler characteristic.

The construction proves the following fixed-host statement:

There is ONE finite-dimensional ordinary rational algebra D, of finite
global dimension, and ONE compact-preserving enhanced functor

    L:Perf(D)->Perf(R tensor P),                         (2)

such that for every n>=0 there is an enhanced compact kernel functor

    a_n:P->Perf(D),        L a_n=P_n tensor Id_P.        (3)

Neither D nor L depends on n. The kernel for a_n can depend on n.
No perfection of the diagonal R over R^e is required for (2)--(3).

## 2. The fixed ordinary encoder and its actual evaluation

Choose a finite quadraticized presentation of R^op. Introduce the
usual finitely many auxiliary generators for longer words. Let B have
vertices 0,1,2; arrows s,a_h:0->1 and s',a'_h:1->2; relations

    a'_h s=s' a_h

and the homogenizations of the chosen quadratic source relations.
There are no paths of length three. Thus B is finite-dimensional and
has global dimension at most two.

Use right B-projectives E_i=e_i B and let

    Q=Perf(B-right)/thick(Cone(s),Cone(s')).             (4)

In this actual Verdier quotient s,s' are invertible. The elementary
fraction calculation supplies the unital homomorphism

    gamma:R^op -> End_Q(E_0),
    gamma(x_h^op)=s^-1 a_h.                             (5)

This uses the source relations in degree zero. No identification of Q
with Perf(R), and no stable-flatness assertion, is made.

Here is the evaluation used throughout. Give the left regular module R
at each B vertex. Let s,s' be identities and let the arrow labelled
x_h^op act by RIGHT multiplication by x_h. The left R action commutes
with all these arrow actions. Denote the resulting left B/left R
diagram by M_R. Composition of right multiplications is opposite
multiplication, which is why B encodes R^op.

For a perfect right B-complex T put

    ev_R(T)=T tensor_B M_R.                             (6)

This is a bounded complex of finite free left R-modules: each vertex
projective evaluates to R. It kills the two cones in (4), hence
factors through Q. On (5), evaluation is right multiplication by the
corresponding element of R. In particular gamma is injective, although
surjectivity onto every graded quotient endomorphism is not needed.

Equation (6) is the precise localization-encoder interface here. It is
a compact-preserving evaluation functor to Perf(R), rather than an
asserted equivalence or an asserted ordinary homological epimorphism.
The possibly nonzero negative quotient endomorphisms and the derived
R tensor_B R terms have not been discarded.

## 3. All source projectives already occur in the same quotient

Put p_n=gamma(q_n^op) and let U_n=(E_0,p_n) in Kar(Q). These are actual
idempotents of this fixed quotient, because q_n^2=q_n holds in R.
The extension of (6) to its idempotent completion satisfies

    ev_R(U_n)=Rq_n=P_n.                                 (7)

Every q_n is a finite rational group-ring sum. The expressions and
their word lengths can grow with n, but no additional defining relation
or new algebra B is required. This differs from the earlier recursive
source, where the finite encoder was enlarged to impose only a chosen
finite set of idempotency relations.

For completeness, the images of different U_n are orthogonal after
evaluation. No assertion that their eventual lifts are orthogonal in
the finite host is made: the host can have additional morphisms killed
by evaluation.

## 4. Balanced undoubled lifts with both coefficient actions

Apply the balanced-complex lemma of canonical
`2026-10-10-075641-undoubled-differential-coefficient-through-the-group-selector.md`
to the idempotent p_n and the A^e-complex Pi.

Here is its finite mechanism in these conventions. Represent Pi by a
bounded complex of finite projective A^e-modules. Equation (1) says that
the alternating multiplicity of each primitive projective is zero.
Adding finitely many contractible projective disks makes its graded
terms equal to those of a contractible complex C_n. If U_n^c denotes
the formal complementary summand of E_0, the object

    (U_n tensor Pi_stabilized) direct_sum
    (U_n^c tensor C_n)                                  (8)

has a finite filtration whose terms are the actual old objects E_0
tensored with those projective A^e-modules. Fullness of the enhanced
triangulated quotient and closure under cones put (8) in the actual
coefficient quotient. The second summand is contractible, so (8) is
isomorphic to U_n tensor Pi. This is not a choice of a strict chain
idempotent representing p_n; the argument takes place in the enhanced
idempotent completion and then descends by the finite filtration.

Every object of the ordinary Verdier quotient is represented by an
actual prequotient object. We obtain a finite perfect kernel X_n over

    B^op tensor A_out tensor A_in^op                    (9)

whose coefficient-linear localized image is U_n tensor Pi. It satisfies
the actual evaluation identity

    (ev_R tensor Id_(A^e))(X_n)=P_n tensor Pi.           (10)

This is an identity of kernels with BOTH A actions. Contractible disks,
finite cone constructions, and finite denominator roofs all remain
finite for each n. The argument gives no uniform bound on their sizes.

Set

    D=B^op tensor A,       dim D=25 dim B,
    gl.dim D<=4.                                       (11)

Define L in (2) as ev_R on the B factor followed by r on the output
A factor. It preserves perfect objects: every primitive D-projective
goes to R tensored with a fixed perfect P-object. Define

    a_n(Z)=X_n tensor_A jZ.                             (12)

The input A action of (9) makes (12) an enhanced functor. Forgetting that
input action preserves perfection, since A is finite-dimensional and
of finite global dimension. Equations (10), rj=Id, and Pi j=j now give
the natural kernel identity (3).

Thus every finite diagram of P-objects and all its maps lift coherently
through a_n. For every nonzero Z, a_n(Z) is nonzero because its image
P_n tensor Z is nonzero. Its ambient D-class is nevertheless zero,
since a_n factors through the phantom. This is consistent with the
nonzero individual classes [P_n] over R.

No finite-dimensional R-module evaluation was used. The regular module
in (6) is infinite-dimensional over Q but finite free over R; the
preimage (12) is finite-dimensional perfect over the ordinary D.

## 5. What a fixed one-sided return would provide

This section gives an exact interface to the separate construction of
the finite return by /root/adjoint_construction. Assume a compact
enhanced endofunctor F of Perf(D) and an ACTUAL natural equivalence

    sigma:L F -> (H tensor Id_P)L.                      (13)

This is one-sided compatibility of kernel functors. It is weaker than
two-sided localization to the source bimodule R_psi, and weaker than
compatibility of right adjoints.

Iterating sigma with its specified order gives coherent equivalences

    L F^a a_n = H^a(P_n) tensor Id_P                    (14)

for every a,n. Recursively, use sigma F^a followed by H applied to the
previous equivalence. These are full coefficient-functor identities,
not just isomorphisms of a selected object's cohomology.

For nonzero Z put X_n=a_n(Z). Then

    F^a X_n != 0 for 0<=a<=n,
    T_n:=F^(n+1)X_n belongs to ker L.                   (15)

The first assertion follows from detection by (14); the second is
literal vanishing after L. It does NOT say T_n=0.

The exact remaining mortality condition is that the compact objects
T_n be F-mortal for arbitrarily large n. If F^b T_n=0 for all n and one
common b, then (15) gives finite lifetimes between n+1 and n+b+1.
Even individual bounds b=b(n) suffice for unbounded finite lifetimes,
provided arbitrarily large n have such a bound. No such bound is
established here.

In particular equality of two evaluations in (14) does not by itself
supply a finite-host comparison F a_n->a_(n-1). The functor (6) has not
been proved full. One may form a comparison cone only after an actual
comparison morphism has been constructed. The terminal remainder T_n
in (15), by contrast, is defined without that unjustified lifting step.

Nor may one replace ker L by just the denominator category in (4).
The evaluation from the dg quotient to R may have additional derived
kernel objects. The bounded-denominator-annihilation condition would
therefore require both a proof that it controls the particular T_n and
the claimed annihilation; ordinary universal localization alone gives
neither statement.

## 6. A genuinely finite bounded ladder is easy but has bounded depth

There is a useful calibration requiring no unspecified F. For a fixed
N, use the smooth proper category P^(N+1), embedded componentwise in
the ordinary finite algebra A^(N+1). Let

    F_N(Z_0,...,Z_N)=(Z_1,...,Z_N,0),
    L_N(Z_0,...,Z_N)=direct_sum_(i=0)^N P_i tensor Z_i.

Then the actual source identities give H L_N=L_N F_N. Every one of
the first N+1 source projective lifetimes is realized exactly. The
return F_N has F_N^(N+1)=0. Its right adjoint is the opposite shift,
and its actual counit drops the last component. Thus a finite terminal
boundary remains; the source's invertible counit does not transfer.

This calibration distinguishes arbitrarily large finite ladders from
one fixed finite kernel with unbounded mortal depths. It also shows
that an obstruction to the latter cannot simply prohibit every finite
window or every finite sequence of cone/gluing constructions.

## 7. Why full two-sided kernel localization has a stronger gate

Suppose a proposed construction obtains R_psi tensor Pi as an actual
perfect R^e tensor A^e-bimodule by extension of a finite-host perfect
kernel on BOTH source ends. Then R_psi must be perfect over R^e.

Indeed forgetting A^e takes a finite free R^e tensor A^e module to a
finite free R^e module, so it preserves perfectness. The resulting
R^e-complex is R_psi tensor_Q Pi. The finite nonzero Q-complex Pi splits
as its cohomology, so a shift of R_psi is a direct summand. Perfection
is closed under direct summands.

For this source, R_psi is R^e-perfect if and only if R itself is
R^e-perfect. For the forward direction tensor with the J-bimodule
{}_psi R. Its right R-module is free, so this tensor functor takes the
free R^e generator R tensor_Q R to R tensor_Q {}_psi R, again free as
an outer R-bimodule, and preserves perfectness. The actual HJ counit
identifies the resulting bimodule with the diagonal R. Conversely,
twisting the right action of a perfect diagonal resolution by psi
preserves finite projectives because R_psi is a finite projective
right R-module, isomorphic to e_1R.

This equivalence is a gate, not a nonsmoothness theorem for R. The [source nonsmoothness proof](2026-10-10-090314-abels-source-nonsmoothness-and-derived-localization.md) establishes that R is not smooth over Q. Thus this global two-sided lift is excluded. The object
lifts of Sections2--4 never pass through this gate: they lift only a
finite source projective in one variable, with the finite Pi action.

Also (13) does not automatically give the hypothesis of this section.
On additionally extending its input along an ordinary encoder
B->S (with matrix conventions if needed), its right side contains

    R_psi tensor_R^L (S tensor_B^L S),                  (16)

not just R_psi. Removing the extra derived localization factor requires
an actual homological-localization theorem. No such theorem is assumed.

## 8. Construction scope

All Abels projectives have undoubled coherent phantom-valued lifts in
one fixed finite ordinary encoder. This is a completed positive
construction, stronger than a separately enlarged encoder for each
finite witness set. It is compatible with the obstruction to an
outgoing functor Perf(R)->a proper category: (2) goes in the opposite
direction, and no source R action is lifted to the endomorphisms of
one proper-host object.

A one-sided return satisfying (13) supplies all coherent LOCALIZED
iterates, with explicit compact terminal remainders (15). Actual
mortality of those remainders, the finite return's own right adjoint
and counit, and the complete ordinary regular-side tests remain
separate construction requirements. No GSC counterexample follows
from the lifts alone.

## Canonical implications

Claim76 supplies all compact projective witness lifts in one fixed ordinary host. The [one-sided return](2026-10-10-090314-abels-one-sided-finite-return-and-retained-tor.md) realizes the compatibility assumed in Section5; actual mortality of its compact terminal remainders is still open.
