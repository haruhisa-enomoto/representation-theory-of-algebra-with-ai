# A three-vertex supplement forces another terminal label

Date: 2026-09-23T13:55:18+09:00
Agent: /root
Status: proved/agent

## Result

Work over C with the branching bypass algebra A_b and its thin brick B.
Let C be its old 36-dimensional suffix on z,x,y and put

    N=I_y^C/S_y,       dim N=(21,6,0)

on that suffix, with zero prefix components. In a bicompact torsion
pair having B as a lower canonical label, if every other lower label
has zero y-component, then N does not belong to the torsion class.

As an application, define a rigid brick D on {o,z,x}, of dimensions
(1,6,36), as follows. Identify D_x with six copies of C^6. The six
arrows z->x are the inclusions into these copies, and d:o->x sends
one to the vector whose j-th block is the j-th coordinate vector.
All other components and maps are zero. Then {B,D} is a semibrick,
but T(B,D) is not cocompact. More generally, any bicompact lower
completion containing B,D needs a further label with nonzero
y-component. D is not excluded individually when such labels are added.

This closes a concrete three-vertex supplement that evades both the
preceding two-vertex exclusion and its sink-quotient test. It does
not close larger crossing supports or settle a full conjecture.

## Open partners cannot receive rad B injectively

Write V=rad B. Suppose U has an open orbit and satisfies

    Hom(B,U)=Ext^1(B,U)=0.

There is no map V->U whose component at x is nonzero. Indeed the
[formal path-ratio theorem](2026-09-23-105317-formal-path-ratios-and-uniserial-canonical-labels.md)
applies at x, using the path p e_1 from o to x. The complete local
model Lambda of Filt(B) is an infinite domain. The ratios for
p s_1,p t_1,p u_1,p v_1,p z_1 relative to p e_1 would all have
nilpotent zero-residue coefficients. They must therefore vanish.
But these are the generators of the old filtered model; the prefix
is normalized to identities and d=s^2. This would make Lambda=C,
contradicting its infinite dimension.

In particular, no such U can contain V as a submodule. This use
of the full path-ratio assertion is stronger than looking only at
first-order self-extension directions.

## The terminal injective quotient test

Take the member Y=Y_0 of the
[injective-kernel family](2026-09-23-114948-infinite-upper-labels-for-the-branching-bypass.md):

    Y=ker(I_y^(A_b) -> S_o),
    q=p e_1 e_2+d s_2.

It has simple socle S_y, dimensions (25,21,21,21,21,21,6,1), and
Hom(B,Y)=Ext^1(B,Y)=0. Also V embeds into Y. To see the last
assertion, embed B into its injective hull I_y^(A_b). Evaluation on
q is nonzero on B, since B(q)=1, so its kernel on B is precisely
rad B.

Suppose all the other lower labels E have E_y=0. Since Y is a
submodule of I_y^(A_b),

    Hom(E,Y)=0,

and hence Y belongs to the torsion-free class. Inside Y/S_y, the
full z,x submodule is N. Its quotient is

    (E_0/S_z)^21 direct-sum S_o^4,

where E_0 is the constant prefix quotient of B. Thus if N were
torsion, Y/S_y would be torsion as well. Since Y has simple essential
socle, every nonzero proper quotient of Y would then be torsion.

Let U range over the finite canonical upper labels. Some nonzero
map Y->U must exist: otherwise Hom(Y,-) would vanish on every
submodule of every U and then on their entire extension closure,
contradicting Y in F(U). Every such nonzero map is monic, because
a proper quotient of Y cannot be a nonzero torsion-free submodule.
This would embed V into an open upper label U satisfying the cross
Hom--Ext vanishings from B, contradicting the preceding section.
Therefore N is not torsion, as asserted.

No Ext-vanishing from the additional lower labels to Y is needed
here. Those Ext spaces were exactly why the earlier simple-socle
upper-label criterion did not settle this supplement.

## The explicit supplement generates N

The displayed D is a module: every relation either uses a zero
prefix space or ends at y. Its old z,x part is six copies of the
z-projective P of the six-arrow hereditary algebra H. An endomorphism
of that part is determined by a matrix on D_z, with its induced
action on the six x-blocks. Preserving d forces that matrix to be
the scalar acting at o. Thus End(D)=C. The hereditary fork on
{o,z,x} has quadratic value

    1^2+6^2+36^2-1*36-6*6*36=1,

so D is rigid. Extensions with this support are the same over A_b.

A map B->D vanishes at z and x by the identity prefix and e_1;
injectivity of D(d) then makes it vanish at o. A map D->B vanishes
at o by the outgoing prefix arrows, at x by e_2, and at z by e_1.
Hence B,D are Hom-orthogonal bricks.

Quotient D by its submodule generated at o. The resulting H-module
is

    P_2=P^6/S_x,

where S_x embeds by the vector with j-th block equal to the j-th
coordinate vector. Its dimensions are (6,35). A map P_2->N is
specified by six vectors n_j in N_z satisfying

    sum_j N(a_j)(n_j)=0,                               (1)

where the a_j are the six arrows z->x. Both N(e_1) and N(z_1)
are surjective, by the elementary path calculation in the
[preprojective exclusion](2026-09-23-133509-crossing-preprojective-companions-are-excluded.md).
In (1), any one vector can be prescribed arbitrarily: use a different
surjective arrow to cancel its image. Consequently the sum of the
images of all maps P_2->N equals N at z. Surjectivity of N(e_1)
makes that sum equal N at x too. A finite number of these maps
therefore gives an epimorphism from a finite sum of P_2 onto N.

Thus N belongs to Fac(P_2), hence to T(D). The terminal injective
quotient test now excludes T(B,D), and every enlargement whose
other lower labels still have zero y-component.

## Canonical implications

The earlier theorem still forces at least one additional crossing
label with at least three support vertices. The present explicit
supplement does not provide a completion: if it is retained, another
lower label must meet y as well. That label cannot be supported
entirely on the tail, by the previous tail-support exclusion.

This is an application of Claims 99 and 130 and the existing
injective-kernel construction, not a new catalog mechanism. The
proof is independent of the exploratory rational QPA calculations;
no computation or data file is promoted. All full targets remain
unresolved and the campaign goal remains active.
