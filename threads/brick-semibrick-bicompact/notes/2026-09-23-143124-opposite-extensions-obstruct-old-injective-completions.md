# Opposite extensions obstruct old-injective completions

Date: 2026-09-23T14:31:24+09:00
Agent: /root
Status: proved/agent

## Result

Work over C with the 195-dimensional branching bypass algebra A_b and
its thin brick B from the [input note](2026-09-23-113413-projective-injective-prefixes-and-a-branching-bypass.md).
Let C be the old 36-dimensional suffix on z,x,y, and put

    J=I_y^C,       N=J/S_y.

Their old-suffix dimensions are (21,6,1) and (21,6,0), respectively;
all their prefix components vanish. Here J is different from the
injective on the smaller x,y tail used in the earlier reduction.

The following statements hold.

1. N is a brick, and {B,J} is a semibrick.
2. If B,J are lower canonical labels of a bicompact torsion pair,
   every other lower label E with E_y=0 is supported on
   {u1,u2,v1,v2}.
3. Such a completion must have a further lower label with nonzero
   y-component. In particular T(B,J) is not cocompact, and adding
   only y-zero labels cannot make it cocompact while retaining B,J
   as canonical labels.

Statement 2 permits arbitrary additional labels with nonzero
y-component. It excludes, in particular, placing J together with
the [rigid supplement of dimensions (1,6,36)](2026-09-23-135518-a-three-vertex-supplement-forces-another-terminal-label.md)
on {o,z,x}. The proof uses simultaneous opposite extensions, rather
than a bound on dimensions. The remaining positive-y labels are not
classified, and no full campaign target is settled.

## A simultaneous-deformation obstruction

Let S be the finite lower canonical semibrick of a bicompact torsion
pair (T,F) over an algebraically closed field. Suppose two distinct
members E,J occur in an algebraic family X_t with

    X_0=E direct-sum J,
    Hom(E,X_t)=Hom(J,X_t)=0 for generic t.             (1)

This is impossible. Write F=F(U) for a finite cogenerator U. Then
T is the class defined by Hom(-,U)=0, so membership in T is open
in each fixed-dimension representation variety. It holds at X_0.
For every other member L of S, Hom(L,X_0)=0 by the semibrick
condition; each of these finitely many vanishings persists on an
open neighborhood. Intersect these open sets with (1). A nonzero
X_t there belongs both to T and to S^perp=F, a contradiction.

Here is a sufficient condition for the generic vanishings in (1).
Suppose the first-order off-diagonal blocks of the family represent
nonzero classes

    alpha in Ext^1(E,J),       eta in Ext^1(J,E).      (2)

If a nonzero map E->X_t existed over the rational function field,
rescale its matrix by a power of t to obtain a map over the local
ring at zero with nonzero specialization. Since
Hom(E,E direct-sum J) is one-dimensional, that specialization is a
nonzero scalar multiple of the inclusion of E. The J-component of
its first-order morphism equations says exactly that alpha is a
coboundary. This contradicts (2). The same argument with J uses eta.
Thus an actual family integrating both classes in (2) suffices.
This argument concerns actual modules, not merely two tangent vectors.

## The quotient of the old injective is a brick

Write W for the 21-dimensional space of paths from z to y in C,
and L_2 for the six-dimensional arrow space from x to y. Dualizing
N gives the representation whose six maps L_2->W are left
multiplication by e_1,s_1,t_1,u_1,v_1,z_1. An endomorphism is
therefore a pair of linear maps g:L_2->L_2 and f:W->W with

    f(a_1 b_2)=a_1 g(b_2).                            (3)

In particular, applying the identity on the first tensor factor and
g on the second preserves the relation space of C.

Use the complete domain Lambda in the
[singular elliptic input](2026-09-23-090422-singular-elliptic-inputs-and-primitive-tail-corners.md).
Evaluation e->1 and z->s/(1-s) identifies the six arrow letters
linearly with

    L=span_C{1,s,t,u,v,z} inside Lambda.

These six elements are independent: compare degree zero, then
degree one, in the homogeneous completion. The only possible
remaining relation is a scalar multiple of z-s; its degree-two
term is s^2, which is nonzero in the domain.

Apply (3) to e_1 a_2-a_1 e_2 for each positive letter a, and
evaluate in Lambda. With w=g(e), this gives

    g(a)=a w,       a in {1,s,t,u,v,z}.

Consequently Lw is contained in L. Since 1 belongs to the finite-
dimensional space L, the element w is algebraic over C. In a domain
over an algebraically closed field every algebraic element is scalar:
factor an annihilating polynomial into linear factors and use absence
of zero divisors. Thus g is scalar, and (3) makes f the same scalar
because the products a_1 b_2 span W. This proves End(N)=C.

The old injective J is itself a brick. We have Hom(B,J)=0, since
the identity prefix of B forces a map to vanish successively at
z,x,y. Also Hom(J,B)=0. Its image would lie in the proper old-
suffix submodule B_C of B. That submodule embeds in its injective
hull J, so a nonzero map J->B_C would give a nonzero, hence invertible,
endomorphism of J with image in a proper submodule. This is impossible.

## Integrating opposite extensions when E_y=0

Let E be any brick with E_y=0 and

    Hom(E,J)=Hom(J,E)=0.

If both Ext^1(E,J) and Ext^1(J,E) are nonzero, E,J cannot occur
together in a bicompact lower canonical semibrick.

Indeed, an extension of E by J splits after restriction to C,
because J is C-injective. Choose a cocycle alpha with zero old-
suffix blocks. Since J is zero on the other vertices, its only
possible blocks are on the boundary arrows

    c_j:v_j->z,       d:o->x.

An extension of J by E has cocycle eta only on the six arrows
z->x: all prefix source spaces of J vanish, and E_y=0. Every such
choice satisfies the old quadratic relations. These representatives
also describe the ambient Ext space, since projectives supported
on the successor-closed old suffix are the ambient projectives.

On E direct-sum J, keep the two diagonal representations fixed,
put t alpha on the boundary arrows, and put t eta on the old
arrows z->x. This defines an A_b-module for every t. The prefix
relations are linear in alpha. The old relations have no alpha
blocks and their eta terms end in E_y=0. The only possible mixed
term in the bypass relation

    d e_2=p s_1 s_2

passes from a prefix space of E into J_z, then into E_x, then
into E_y=0. It too vanishes. There are no other defining relations.
Thus the two nonzero extension classes integrate simultaneously.
The preceding deformation obstruction proves the assertion.

## Eliminating all y-zero crossing labels beside B,J

Suppose now that B,J are lower canonical labels of a bicompact pair,
and let E be another such label with E_y=0 and E_x nonzero. Put

    a=dim E_z,       b=dim E_x>0.

First the restriction E_H to the hereditary six-arrow algebra H on
z,x is rigid, even if it is decomposable. The representation variety
at the dimension vector of E is a product of the prefix relation
variety, the free H-arrow matrices, and the free d-matrix: all old
and mixed relations end at y and vanish. Projection to the affine
H-variety is open and carries the orbit of E onto the orbit of E_H.
Claim 99 makes the former open, hence the latter open. Heredity gives

    a^2+b^2-6ab=dim End_H(E_H)>0.                      (4)

The old Euler form, Hom(J,E)=0, and E_y=0 give

    dim Ext^1_(A_b)(J,E)=120b-21a.                   (5)

For clarity, C has global dimension at most two, with every second
projective term supported at y. Thus Ext^2(J,E)=0, and its Euler
form at dim J=(21,6,1) is 21a-120b when E_y=0. Its projective
resolution is also an A_b-resolution.

The number in (5) is positive. If it were zero, a=40m and b=7m
for a positive integer m, and the left side of (4) would be
-31m^2. Therefore the simultaneous-deformation obstruction forces

    Ext^1(E,J)=0.                                    (6)

Let I=I_y^(A_b). The old suffix is a submodule J of I, and

    I/J=Q_0^21 direct-sum S_o^5,                     (7)

where Q_0 is the constant module on o,u1,u2,v1,v2 and zero
elsewhere. To see (7), the common old prefix paths give 21 independent
paths to y at each middle vertex and a common 21-dimensional
subspace of paths from o. The other five paths are d a_2 for
a=s,t,u,v,z; the relation eliminates d e_2. Dualizing gives the
common projection C^26->C^21 on the a-arrows and identity maps
on the b-arrows.

Because E_y=0, Hom(E,I)=0. Applying Hom(E,-) to (7) gives

    Ext^1(E,J)=Hom(E,Q_0^21 direct-sum S_o^5).

Thus (6) implies E_o=0 and Hom(E,Q_0)=0. It also forces both
maps E(c_j) to vanish. Otherwise choose a functional ell on E_z
with ell E(c_j) nonzero. The maps

    at v_j: ell E(c_j),
    at u_i: ell E(c_1)E(b_i1)=ell E(c_2)E(b_i2)

define a nonzero morphism E->Q_0; the displayed equality is the
prefix relation. This contradicts Hom(E,Q_0)=0.

Now E_o=E_y=0 and E(c_j)=0 split E as its middle-vertex part
and its H-part. Since E is a brick and b>0, the middle part is
zero. Hence E is a rigid H-brick and

    a^2+b^2-6ab=1,       21a<=120b.

If a>=b, the ratio a/b lies in [1,40/7], throughout which
t^2-6t+1 is negative. This is impossible. Thus b>a. The
[preprojective crossing exclusion](2026-09-23-133509-crossing-preprojective-companions-are-excluded.md)
already rules out every such lower companion of B, including a=0.
This contradiction proves that every y-zero E beside B,J has E_x=0.

Then Hom(J,E)=0 forces E_z=0: any linear map from J_z to E_z
defines a morphism when E_x=E_y=0. Finally Hom(B,E)=0 forces
E_o=0. With E_z=E_x=E_y=0, a morphism B->E is specified by
an arbitrary vector at o and propagated along the prefix identities;
the prefix relations give the required compatibility. Therefore E
is supported only on u1,u2,v1,v2, as asserted.

## Deleting y rules out the remaining y-zero completion

Let q delete the sink y, and let B_0=qB. Suppose every other lower
label beside B,J has zero y-component. By the preceding result all
of them are middle-supported. Their images, together with B_0,N,
form a semibrick in mod(A_b/A_b e_y A_b).

Indeed B_0,N are bricks. Hom(B_0,N)=0 follows directly from the
identity prefix and e_1 of B_0: a map vanishes first at z and then
at x. For the reverse vanishing, every map N->B_0 lands in its
H-submodule R of dimensions (1,1), with e_1=1 and all other
arrows zero. Both N(e_1) and N(z_1) are surjective by the
[path calculation](2026-09-23-133509-crossing-preprojective-companions-are-excluded.md).
Commutation with z_1 forces a map N->R to vanish at x, and
commutation with e_1 then forces it to vanish at z.
Middle-supported labels are Hom-orthogonal to N by disjoint support.
They have no maps to B_0, whose socle is S_x; maps from B_0 to
them vanish by adjunction and the original semibrick condition.

The exact quotient q sends quotient filtrations to quotient filtrations,
so the restricted torsion class is generated by this image semibrick.
Claim 82 preserves bicompactness on the vertex quotient. Hence B_0
would be an open canonical lower label by Claim 99. But keeping its
identity prefix and e_1 maps fixed and setting s_1=lambda gives
pairwise nonisomorphic modules through B_0. All relations ending
at y have disappeared. The preimage of the orbit of B_0 in this
line is just zero, so that orbit is not open. This contradiction
proves the required additional positive-y label.

## Canonical implications

The old terminal injective is not by itself a repair of the bypass
boundary. Every completion retaining it and B requires a further
positive-y label, and no y-zero label outside the four middle
vertices can occur with them, regardless of the other labels.
In particular the two explicit supplements cannot be combined.

These are applications of Claims 82 and 99 and the existing crossing
exclusion, with the simultaneous-deformation test recorded here as
its proof mechanism. No new catalog entry is needed. The proof is
independent of exploratory rational QPA checks. No computation or
data output is promoted. All full campaign nodes remain unresolved.
