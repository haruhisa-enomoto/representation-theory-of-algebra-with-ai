# Wide supercategories are determined in the perpendicular

Date: 2026-09-23T16:05:20+09:00
Agent: /root
Status: proved/agent

## Result

Let A be finite-dimensional over any field, and use finite left modules.
Let W be a nonzero wide subcategory with a finite projective generator P
of ambient projective dimension at most one. Put

    E={X : Hom_A(P,X)=Ext_A^1(P,X)=0}.

For every wide subcategory V containing W,

    V=wide_A(W union (V intersect E)).                         (1)

In particular intersection with E is an order embedding

    [W,mod A] in wide(A)  ->  wide(E).                          (2)

Claim 136 supplies a finite algebra model for E, of rank n-r if A
has n simple classes and W has r. If that model is brick-finite,
there are only finitely many wide subcategories containing W.
There is a dual result using a finite injective cogenerator I of W
with id_A I<=1 and the left Hom--Ext perpendicular to I.

The argument applies to all wide supercategories, without requiring
W to be part of a canonical torsion boundary. It does not assert
that the embedding (2) is onto.

## The derived projection has two cohomology objects

Write C=End_A(P)^op and let Phi:mod C->mod A be the exact fully
faithful inclusion with image W and Phi(C)=P. The
[finite-wide reduction](2026-09-23-130504-removing-finite-canonical-wide-subcategories.md)
proves that Phi extends to a fully faithful derived functor with
bounded right adjoint

    R=RHom_A(P,-):D^b(mod A)->D^b(mod C).

Here is the part of that proof needed below. Since W is wide and P
is projective in W, Ext_A^1(P,Phi(N))=0 for each finite C-module N.
The projective-dimension bound kills all higher Ext groups. The unit
N->R Phi(N) is therefore an isomorphism on modules and, by bounded
truncation, on all bounded complexes. Thus R Phi is the identity.

For a finite A-module X take the counit triangle

    Phi R(X) -> X -> Q_X -> Phi R(X)[1].                       (3)

Applying R shows R(Q_X)=0. The complex R(X) has cohomology only
in degrees zero and one. Exactness of Phi implies that Q_X has
cohomology only in degrees minus one and zero. Write

    K_X=H^(-1)(Q_X),           Y_X=H^0(Q_X).

Both K_X and Y_X belong to E. Indeed, the hyper-Ext spectral
sequence Ext_A^p(P,H^q(Q_X)) has only columns p=0,1 and therefore
degenerates. Since its abutment is R(Q_X)=0, every Hom and Ext^1
term is zero.

The ordinary cohomology sequence of (3) gives the finite exact sequence

    0 -> K_X -> Phi Hom_A(P,X) -> X -> Y_X
      -> Phi Ext_A^1(P,X) -> 0.                               (4)

The Hom and Ext groups carry their natural C-module structures.
Both Phi terms are objects of W. The sequence does not require X
to be Hom-orthogonal to W and does not assume that a torsion
decomposition stays inside an arbitrary V.

## Reconstruction of a wide supercategory

Fix a wide V containing W. If X belongs to V, let M be the image
of Phi Hom(P,X)->X in (4). The kernel K_X, image M, and cokernel
X/M belong to V, since this is a map between V-objects. The remaining
short exact sequence

    0 -> X/M -> Y_X -> Phi Ext^1(P,X) -> 0

puts Y_X in V too. Thus K_X,Y_X lie in V intersect E.

Conversely, suppose a wide category contains W,K_X,Y_X. The object
M in (4) is the cokernel of K_X->Phi Hom(P,X), and X/M is the
kernel of Y_X->Phi Ext^1(P,X). Both therefore belong to that wide
category. Their extension X belongs to it as well. We have proved

    X in V  iff  K_X,Y_X in V intersect E.                    (5)

In particular each X in V lies in the right side of (1), and the
opposite inclusion is immediate. This proves (1). If
V_1 intersect E is contained in V_2 intersect E, equation (1) gives
V_1 contained in V_2; hence (2) reflects order as asserted.

Intersections with E are wide, since E is wide by Claim 136.
A brick-finite finite algebra has only finitely many wide categories,
each determined by a semibrick in its finite brick set. This proves
the finiteness assertion. Vector-space duality proves the version
with an injective cogenerator.

## Consequence for the positive all-wide proof attempt

Assume a brick-infinite algebra with every wide category functorially
finite exists, and choose the basic minimum-rank algebra A used in
Claim 91. For any fixed nonzero W as in the theorem, the finite
model of E inherits the all-wide approximation hypothesis and has
strictly fewer simple classes. Rank minimality makes it brick-finite.
Hence only finitely many wide categories contain this W.

Every proper such category is itself brick-finite by the same Claim 91.
The union of their brick sets is consequently finite. Outside this
finite set, every brick B satisfies

    wide_A(W union {B})=mod A.                                (6)

The finite exceptional set may depend on W. For any fixed finite
collection of qualifying W, the corresponding finite exceptional sets
can of course be combined. No uniform finiteness statement for the
union over all W is established. The injective version gives the
same conclusion.

The earlier [ordinary-simple interval correspondence](2026-09-23-155035-wide-intervals-and-generation-with-an-ordinary-simple.md)
gives (6) when W=Filt(S_i), without a projective- or injective-dimension
assumption. The present argument covers additional finite wide
subcategories using their generators rather than their ambient supports.

These finite intervals do not yet cover the whole wide poset. To finish
the induction by this route one would need to show that only finitely
many bricks can generate mod A with every member of a suitable finite
collection of these W. Neither the dimension bound on generators nor
such a collection is automatic from the all-wide hypothesis. This is
the remaining global step, not a resolved conjecture.

## Canonical implications

Strengthen Claim 136 by the order embedding (2), and Claim 91 by (6)
for each fixed qualifying wide category. The finite perpendicular model
and derived inclusion were proved in the cited reduction; (4)--(5)
are the new reconstruction argument. No construction-specific exclusion,
computation, data output, or manuscript edit is used. All full campaign
targets remain unresolved.
