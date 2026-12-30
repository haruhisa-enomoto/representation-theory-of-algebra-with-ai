# The bilinear orthogonals contain no two-term presilting objects

Date: 2026-09-13T15:14:49+09:00
Agent: /root
Status: proved/agent

Let H and M_i be as in the
[six-brick maximality theorem](2026-09-13-144239-six-maximal-self-orthogonal-bricks.md).
Neither total one-sided orthogonal to M_i contains a nonzero presilting
object which, up to shift, is a two-term complex of projective H-modules.
All fields and all projective multiplicities are allowed.

More generally, for any split bound-quiver algebra whose quiver has
three vertices ordered 0<1<2 and arrows only in the increasing direction,
every indecomposable two-term presilting complex is pretilting.

To prove this, replace a two-term complex P→Q by a minimal representative.
If an indecomposable projective occurs in both P and Q, an identity on
those copies defines a degree-one self-map. It cannot be null-homotopic:
all such boundaries factor through the radical differential, whereas
the identity has nonzero image modulo the radical. Thus the projective
supports of P and Q are disjoint for a presilting complex.

If the complex is an indecomposable stalk, it is already pretilting.
Otherwise a P_0 in the first term has zero differential and splits off,
and a P_2 in the last term has no incoming differential and splits off.
The first support is therefore contained in {P_1,P_2}, and the last in
{P_0,P_1}. Disjointness forces either the first support to be {P_2}, or
the last support to be {P_0}, or a further subset of these cases.
In every case Hom(Q,P)=0, by the vertex order. This kills degree-minus-one
self-Hom at the chain level; all other negative degrees vanish by the
two-term amplitude. Presilting now implies pretilting.

A nonzero two-term presilting object in an orthogonal would have an
indecomposable summand with the same properties. The preceding argument
makes that summand pretilting, contradicting the earlier Euler-form
exclusion of every nonzero pretilting object in either total orthogonal.

## Canonical implications

The derived attack on these orthogonals must use at least three terms
in a minimal projective representative, up to shift. This is an
amplitude restriction, not a proof that the orthogonals contain no
presilting objects. It does not address arbitrary complexes compatible
with M_i but outside its total orthogonals.
