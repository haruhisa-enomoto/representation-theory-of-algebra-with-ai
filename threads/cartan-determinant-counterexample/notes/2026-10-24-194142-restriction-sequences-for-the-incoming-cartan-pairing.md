# The alpha functional as actual restriction defects

Date: 2026-10-24T19:41:42+09:00
Agent: /root/geometric_orientation
Status: `proved/agent`, over Q; not independently audited or owner-checked.

Use the exterior R and the balanced G16 orientation from the canonical
190733 completion, with the simplified alpha formula proved by `/root`
in `2026-10-24-194142-the-radical-pairing-and-the-two-lifting-defects.md`. All modules below are ordinary right R-modules
inflated to B. Write h(V,W)=dim Hom_R(V,W).

Let Q_a be the representation (k,k,k) with a and a' identities, b,c,d
zero, and the coefficient ideal zero. This is different from the arrow
quotient Q_b used in the earlier sign-repair note. Its endomorphism ring
is k.

There are two actual short exact sequences

    0 -> Q_a -> X -> J -> 0,                      (1)
    0 -> Q_a^2 -> J -> Z -> 0.                    (2)

The first inclusion is multiplication by z=xy at all three vertices:
X=(I,T,T) and J=(I/I^2,T/I^2,T/I^2). The second inclusion has the x,y
classes at all vertices. Its quotient is Z=(0,k,k) with a' identity.
The right x,y actions kill those classes in T/I^2, so these are precisely
the indicated copies of Q_a, with their stated maps.

For an arbitrary target W define actual restriction ranks

    u(W)=rank[Hom(X,W)->Hom(Q_a,W)] from (1),
    v(W)=rank[Hom(J,W)->Hom(Q_a^2,W)] from (2).

Left exactness of Hom gives

    h(X,W)=h(J,W)+u(W),
    h(J,W)=h(Z,W)+v(W).

Together with the actual projective presentation
0->P1 --a--> P0->Y->0, the parent's alpha formula becomes

    alpha(W)=-dim Ext_R^1(Y,W)+h(Z,W)-v(W)+2u(W).   (3)

All four terms in (3) have specified maps or a specified projective
presentation. No sign inequality is asserted: the two restriction ranks
belong to different short exact sequences.

The module Q_a itself has orientation pair (1,0). Indeed

    (h(P0,Q_a),h(P1,Q_a),h(Y,Q_a),h(Z,Q_a),
     h(J,Q_a),h(X,Q_a))=(1,1,0,1,1,1).

The Y term is zero because its generator is killed by a, whereas a is
injective on Q_a. The J and X maps are the common augmentation maps at
vertices 1,2 and zero at vertex 0. This gives alpha(Q_a)=1.

A map Q_a->P0 or P1 has coefficient-row image and is determined by a
vector killed on the right by x,y, hence by a scalar multiple of xy.
The same holds for Q_a->X. A map Q_a->S2 is zero because Q_a is generated
at vertex 0. Thus

    (h(Q_a,P0),h(Q_a,P1),h(Q_a,S2),h(Q_a,X))=(1,1,0,1),
    beta(Q_a)=1-2+0+1=0.

This module supplies an actual alpha-only summand. Coupling it to the
oppositely oriented rad P0 requires controlling the connecting maps of
a nonsplit extension; additivity alone proves no indecomposable repair.
The separate constructing agent `/root/field_reductions` develops that
extension. The noninflated construction in
`2026-10-24-194142-an-induced-radical-quotient-realizes-a-noninflated-negative-unit.md` uses a different operation.
