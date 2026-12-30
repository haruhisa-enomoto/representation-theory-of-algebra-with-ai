# Sklyanin bicompact labels have both homological dimensions two

Date: 2026-09-08T17:41:34+09:00
Agent: codex
Status: proved/agent

## Result

Let A and B be the algebra and brick of Claim 108. If a bicompact
torsion class has B as a canonical lower label, every other canonical
lower label Q satisfies

    pd_A Q = id_A Q = 2.                              (1)

The same equalities hold for B itself. In particular, no additional
label of projective or injective dimension at most one can occur,
even in a larger finite lower semibrick containing other modules.
Every additional label also has dim Q_1>=2 and dim Q_3>=2.

There is a useful rank consequence. For such an additional Q, the
combined first four-arrow row and last four-arrow column satisfy

    Q_1^4 -> Q_2       has a nonzero kernel,
    Q_2 -> Q_3^4       has a nonzero cokernel.          (2)

This closes both ten-arrow Kronecker constructions of sincere rigid
labels, beginning in dimensions (10,40,1) and (1,40,10). These are
actual Hom-orthogonal companions of B; their exclusion does not rest
on a failure to find candidates.

The proof uses a neighboring bicompact class and the necessary
dimension inequality for an open brick. It does not require a
classification of the remaining modules of homological dimensions
two, and it does not settle any full campaign conjecture.

## The quadratic obstruction after removing a rigid label

We use two previously proved facts with their precise scopes. Claim 100
makes every canonical brick of a bicompact class an open orbit in the
ordinary reduced representation variety. Claim 93 transfers
bicompactness across a cover labelled by a brick whose homogeneous
wide category is functorially finite. Its
[universal-extension proof](2026-09-08-084624-bicompact-cover-transfer.md)
also identifies the new canonical labels.

Here is the portion of that construction needed below. Suppose T is
bicompact and B,Q are distinct canonical lower labels, with Q rigid.
Then Filt(Q)=add(Q) is a functorially finite wide category. Put

    m = dim_k Ext^1_A(B,Q).

Choose the universal extension whose m coordinates form a basis:

    0 -> Q^m -> E -> B -> 0.                          (3)

The lower cover at Q is

    T' = T intersect {}^perp Q,

where {}^perp Q means Hom_A(-,Q)=0. In particular, this is the
left Hom-perpendicular, not Q^perp. Claim 93 makes T' bicompact,
and E is one of its canonical lower labels.

For clarity, the relevant orientation also follows from the heart
construction. In H=T^perp*T[-1], the objects B[-1],Q[-1] are simple.
Tilting at add(Q[-1]) replaces B[-1] by the universal extension
E[-1] of B[-1] by copies of Q[-1]. It is still a shifted module,
so it is a lower label of the neighboring torsion class.

One can check directly that E is a brick. Hom(E,Q)=0 follows by
applying Hom(-,Q) to (3): the connecting map
Hom(Q^m,Q)->Ext^1(B,Q) is an isomorphism. Hom(E,B)=k follows
from Hom(Q,B)=0 and End(B)=k. Applying Hom(E,-) now embeds
End(E) into Hom(E,B), and the identity gives End(E)=k.
The canonical-label assertion, rather than just brickness, is what
allows Claim 100 to imply that E has an open orbit.

Write b and q for the dimension vectors of B and Q. The Euler form
of A and its quadratic form are

    <x,y> = sum_i x_i y_i - 4x_1 y_2 - 4x_2 y_3 + 6x_1 y_3,
    q_A(u,v,w) = u^2+v^2+w^2-4uv-4vw+6uw.

As A has global dimension at most two, this is also the alternating
Hom--Ext form. Its representation variety in dimension (u,v,w)
is cut out by 6uw equations in affine space of dimension
4uv+4vw. The component-dimension estimate and the brick orbit
dimension therefore give

    q_A(dim M) >= 1       for every open brick M.      (4)

This estimate, also used in the
[simple-top classification](2026-09-08-170248-open-bricks-with-simple-top-in-the-sklyanin-encoding.md),
uses reduced dimensions and does not equate openness with rigidity.
Applying it to E gives the necessary condition

    q_A(b+m q)
      = q_A(b)+m(<b,q>+<q,b>)+m^2 q_A(q) >= 1.       (5)

This condition applies to any rigid Q among the lower labels;
there is no assumption that B and Q are the only lower labels.

## Excluding projective dimension at most one

Suppose Q is another canonical lower label and pd_A Q<=1. It is a
brick with an open orbit. Since Ext^2_A(Q,Q)=0, the Euler identity
and (4) give

    1 <= q_A(q) = 1-dim Ext^1_A(Q,Q) <= 1.

Thus Q is rigid and q_A(q)=1. Write q=(u,v,w). Hom-orthogonality
to B in both directions is part of the lower semibrick property.
Set

    r = dim Ext^1_A(Q,B) = 3v-3u-w >= 0,
    e = dim Ext^2_A(B,Q),
    m = dim Ext^1_A(B,Q) = 3v-u-3w+e.                (6)

The resolution

    0 -> P_3^3 -> P_2^3 -> P_1 -> B -> 0

from Claim 108 gives e<=3w. We next locate v on the larger root
of q_A(u,v,w)=1. Regard this quadratic as a polynomial in v.
At v_0=u+w/3 its value is

    q_A(u,u+w/3,w) = -2(u-w/3)^2 <= 0.

The inequality r>=0 says v>=v_0. Since q_A(u,v,w)=1, v must be
the larger root, and therefore

    v = 2(u+w)+sqrt(3u^2+2uw+3w^2+1) > 2(u+w).      (7)

These are ordinary inequalities between integer dimension entries;
the use of rational numbers here imposes no condition on the field.
Equations (6)--(7) imply

    m>0,
    r-e >= 3v-3u-4w > 0.                            (8)

Now q_A(b)=1, <b,q>=-m+e, and <q,b>=-r. Formula (5) for the
universal extension becomes

    q_A(b+m q) = 1+m(e-r) < 1.

This contradicts openness of the neighboring canonical label E.
Hence pd_A Q<=1 is impossible.

## Excluding injective dimension at most one

Suppose instead that id_A Q<=1. Once again Ext^2_A(Q,Q)=0 and
(4) show that Q is rigid and q_A(q)=1. This time
Ext^2_A(B,Q)=0, so

    m = dim Ext^1_A(B,Q) = 3v-u-3w >= 0.             (9)

At v_0=u/3+w one has

    q_A(u,u/3+w,w) = -2(w-u/3)^2 <= 0.

Equation (9) forces v>=v_0. As before v is the larger root and
v>2(u+w). Consequently

    m>0,            <q,b>=3u-3v+w<0.

Here <b,q>=-m, so (5) gives

    q_A(b+m q) = 1+m<q,b> < 1,

the same contradiction. No vanishing of Ext^2_A(Q,B) is assumed
in this case.

This proves (1) for every other label, since gl.dim A<=2.
For B itself, applying Hom(-,B) to its displayed resolution has
zero differentials and gives Ext^2_A(B,B)=k^3. Thus its projective
and injective dimensions are both two as well.

## The two arrow-rank consequences

Let epsilon=epsilon_1+epsilon_3. The corner epsilon A epsilon is
the ten-arrow Kronecker algebra K, whose arrows are the ten
independent length-two paths of A. Restriction is the exact functor

    R(M)=(M_1,M_3; the ten path maps).

It has an exact left adjoint L and an exact right adjoint J. For
a K-module Z=(U,W;T), they have spaces

    L(Z)=(U,U^4,W),       J(Z)=(U,W^4,W).             (10)

The first four arrows of L(Z) are the block inclusions; its second
arrows apply the appropriate path maps to those four blocks.
For J(Z), the second four arrows are the coordinate projections;
its first arrows collect the corresponding four path values.
The six defining relations of A hold because the path maps are
indexed by the quotient space of length-two paths.

The adjunctions follow directly from the arrow equations: the
middle component of a map from L(Z), or into J(Z), is uniquely
determined by its endpoint components. Both functors are exact,
as is clear on the three vertex spaces. The functor L sends the
two K-projectives to P_1 and P_3; J sends the two K-injectives
to I_1 and I_3. Heredity of K therefore gives

    pd_A L(Z)<=1,       id_A J(Z)<=1.                 (11)

The adjunction maps L(R(M))->M and M->J(R(M)) are the identity
at vertices 1 and 3. At vertex 2 they are precisely the first
four-arrow row and the last four-arrow column.

If the first row is injective, there is an exact sequence

    0 -> L(R(M)) -> M -> S_2^c -> 0.

Since pd_A S_2<=1, this implies pd_A M<=1. If the last column
is surjective, there is an exact sequence

    0 -> S_2^c -> M -> J(R(M)) -> 0.

Since id_A S_2<=1, this implies id_A M<=1. Applying (1) gives
both assertions in (2). These rank assertions are necessary
conditions, not converses to the homological-dimension conditions.

## Additional labels have larger endpoint spaces

We first record a deformation observation. For any A-module M, let
G(M) be its submodule generated by the whole vertex-1 space. If
M has an open orbit, then G(M) has an open orbit as well.

To see this, put N=G(M) and choose vector-space decompositions

    M_1=N_1,       M_2=N_2+V,       M_3=N_3+W.

The first arrows of M are those of N followed by inclusion. Each
second arrow has a block matrix

               [ Y_N  A ]
               [  0   R ].

Keep A and R fixed and vary N in the representation variety of
its dimension vector. All six relations involve a first arrow,
so this gives an A-module M(N') for every nearby N'. Restrict
to the open subset where N' is generated at vertex 1: the first
four-arrow row and the ten-path row have maximal target rank.
Then G(M(N'))=N'. The inverse image of the open orbit of M is
an open neighborhood of N, and every N' there is isomorphic to
N because G is intrinsic. Thus the orbit of N is open.

Now let Q be an open brick Hom-orthogonal to B in both directions,
and suppose dim Q_1=1. Its submodule N=G(Q) has simple top and
is a brick, since its single generator determines every endomorphism.
The simple-top classification in Claim 112 and the observation above
give exactly four possibilities:

    N=S_1,       Q_12,       P_1,       or B.

The possibility N=B contradicts Hom(B,Q)=0. If N=S_1, Q has
both a quotient S_1 and a submodule S_1. Their composition is
a nonzero endomorphism, so brickness forces Q=S_1, which is
not Hom-orthogonal to B.

If N=Q_12, its middle space consists of copies of S_2 in the
socle. Brickness of Q then forces Hom(Q,S_2)=0: otherwise a
map Q->S_2->Q is a nonzero endomorphism and would force Q=S_2.
Thus the first four-arrow row of Q is surjective, and Q_2=N_2.
All arrows from this space have zero image because N_3=0.
A nonzero Q_3 would consequently be a direct summand at the
sink, contradicting brickness. Hence Q=Q_12, whose first row
is an isomorphism and whose projective dimension is at most one.

Finally, if N=P_1, its first four arrows are independent, so
the first four-arrow row of Q is injective. The preceding
rank argument again gives pd_A Q<=1. We have proved

    Q open, Hom(B,Q)=Hom(Q,B)=0, dim Q_1=1
      implies pd_A Q<=1.                            (12)

Duality reverses the vertices and exchanges the Sklyanin parameters
a,b, preserving the hypotheses used in the simple-top classification.
It gives the corresponding assertion that dim Q_3=1 implies
id_A Q<=1. Together with (1), this proves that every additional
canonical lower label has both endpoint dimensions at least two.
The requirement Q!=B is essential here.

## Concrete sincere rigid labels that are excluded

The first examples in (10) use the ten-arrow injective
Z=(k^10,k; coordinate projections) and projective
Z'=(k,k^10; basis inclusions):

    D=L(Z),       dim D=(10,40,1),
    C=J(Z'),      dim C=(1,40,10).

The adjunctions are fully faithful, and exact projective or
injective resolutions identify self-Hom and self-Ext^1 with
those over K. Thus D and C are rigid bricks. Neither has simple
top or simple socle.

Both are Hom-orthogonal to B in both directions. Recall the
direct identities

    Hom_A(B,M)=ker(X_x,X_y,X_z),
    Hom_A(M,B)=D coker[Y_x,Y_y,Y_z].

For D, the first non-e arrows are block inclusions. Its last
non-e row is surjective: among its blocks are nonzero coordinate
functionals of the ten paths. For C, the last non-e row consists
of coordinate projections. Its first non-e column is injective:
the path maps of Z' are basis inclusions, and a nonzero non-e
path occurs among the displayed components. This proves the
two Hom vanishings for each module.

Consequently {B,D} and {B,C} are semibricks, but neither module
can occur beside B in the lower canonical semibrick of any
bicompact class. The same exclusion applies to every module in
the entire first-row-isomorphism or last-column-isomorphism
subcategory, whenever it is proposed as an additional canonical
label. Larger preinjective or preprojective choices in the corner
do not evade it.

## Canonical implications

The remaining Sklyanin completion problem requires additional
canonical lower labels with both homological dimensions equal to
two and with both endpoint dimensions at least two. Claim 112 already
requires an additional label, excludes
simple top and simple socle, and Claim 111 excludes the whole
point-filtered class. The new restriction applies to every
additional label, irrespective of the other chosen generators.

It does not assert that every rigid brick is excluded: a rigid
brick can have both homological dimensions two. Nor does it
assert that a quotient of an arbitrary module of projective
dimension one has projective dimension one. The result concerns
the canonical labels themselves.

This is a direct proof. No QPA computation or data files are
used in its evidence. All four full campaign targets remain open.
