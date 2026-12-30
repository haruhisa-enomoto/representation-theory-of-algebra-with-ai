# Complete outgoing maps cannot finish the old-injective boundary

Date: 2026-09-23T14:53:07+09:00
Agent: /root
Status: proved/agent

## Result and scope

Use the branching bypass algebra A_b, its thin brick B, and the old
injective J=I_y^C of dimensions (21,6,1) on z,x,y. For any module X
write

    G_X:X_x -> (X_y)^6

for the combined map of its six arrows from x to y, ordered
e_2,s_2,t_2,u_2,v_2,z_2.

There is no bicompact torsion pair with B,J as lower canonical labels
such that every further lower label E with E_y nonzero satisfies

    support(E) contained in {o,z,x,y},       G_E invertible.      (1)

There is no dimension bound in this statement. Further y-zero labels
are arbitrary; the [preceding theorem](2026-09-23-143124-opposite-extensions-obstruct-old-injective-completions.md)
already confines them to the four middle prefix vertices. Thus any
completion retaining B,J must have a further positive-y label that
either meets those middle vertices or has noninvertible G_E.

The proof has two general ingredients useful beyond (1): an open-orbit
test for an individual finite torsion generator, and an injective
hyperplane construction when S_z,S_x are torsion. It does not classify
the remaining labels or settle a full campaign target.

## An open-orbit test without an image semibrick

Let C_0 be a brick, let M be a finite module, and suppose

    T=T(C_0,M) is cocompact,       Hom(M,C_0)=0.                 (2)

Then C_0 has an open orbit. Indeed, write T=^perp U with U finite.
In the representation variety of C_0, impose the open conditions

    Hom(X,U)=0,       Hom(M,X)=0,       dim Hom(C_0,X)<=1.

They hold at C_0. Every nonzero object of T receives a nonzero map
from C_0 direct-sum M, since T consists of quotient filtrations of
that generator. Therefore Hom(C_0,X) has dimension exactly one on
this neighborhood. The line-bundle argument in the
[open-orbit proof](2026-09-08-110730-bicompact-labels-have-open-orbits.md)
makes the orbit of C_0 open.

In particular, delete the sink y by the exact quotient q, and put
B_0=qB. Its orbit is nonopen: vary s_1 while fixing its identity
prefix and e_1 maps. If a bicompact pair has B as a lower label,
some other lower label E must satisfy

    Hom(E,B_0)!=0.                                              (3)

Otherwise the restricted torsion class is T(B_0,qE: E!=B), with
all the other generators Hom-orthogonal to B_0 on this side.
Adjunction, Claim 82 and (2) contradict the nonopen orbit of B_0.
The qE need not be bricks or form a semibrick.

## The hereditary chart for labels in (1)

For modules supported on {o,z,x,y}, the bypass relation is d e_2=0.
On the chart where G_X is invertible, use it to identify X_x with
(X_y)^6. The fifteen old quadratic relations leave twenty-one free
maps X_z->X_y, one for each independent old path z->y. The bypass
d has five free components X_o->X_y; its e_2 component is zero.
Thus this exact category is the representation category of the
hereditary quiver Q with

    twenty-one arrows z->y,       five arrows o->y.

This is also a chart description of the representation varieties:
the outgoing invertible matrix supplies a general-linear-group factor,
and the remaining matrices are the free Q-arrow matrices. Consequently
an open brick orbit in the original variety gives a rigid Q-brick.
Hom and Ext^1 agree: extensions of modules in this chart remain in
the chart, and extensions of modules with this support have the same
support.

The old J corresponds to the injective of the twenty-one-arrow arm,
of Q-dimensions (0,21,1). Let E be a further positive-y canonical
label satisfying (1), and write its Q-dimensions as

    (n,a,c)=(dim E_o,dim E_z,dim E_y),       c>0.

Since E,J are Hom-orthogonal, the hereditary Euler form gives

    dim Ext^1(E,J)=5n-c,
    dim Ext^1(J,E)=440c-21a,                                   (4)
    n^2+a^2+c^2-5nc-21ac=1.                                  (5)

Both Ext numbers in (4) cannot be positive. For a hereditary quiver,
choose nonzero cocycles in the two directions and insert t times
both sets of off-diagonal arrow matrices into E direct-sum J.
There are no relations to obstruct this family. Lift it through the
fixed outgoing chart to A_b. The
[simultaneous-deformation obstruction](2026-09-23-143124-opposite-extensions-obstruct-old-injective-completions.md)
excludes the two labels from a bicompact boundary. Therefore every
such E has one of the following properties:

    (L) c=5n;
    (R) 21a=440c.

For example, the natural bypass injective with original dimensions
(5,0,6,1) on o,z,x,y is a rigid brick Hom-orthogonal to B,J.
Its two Ext dimensions against J are 24 and 440, so it is excluded
immediately.

## Type L generates S_x

If c=5n, then n>0. Equations (4)--(5) give

    n^2+a^2-105na=1,       a/n<=2200/21.

The polynomial t^2-105t+1 is negative throughout [1,2200/21].
Hence a<n. Since dim E_x=6c=30n, while the combined images of
the incoming arrows at x have dimension at most 6a+n,

    dim Hom(E,S_x) >= 30n-6a-n > 0.                            (6)

A nonzero map to the simple S_x is epic, so any torsion class
containing E contains S_x.

## Type R has no maps to B_0

For type R, restrict E to the twenty-one-arrow arm. It lies in the
Hom--Ext perpendicular of J there. This perpendicular is add V,
where V is the rigid brick of arm dimensions (440,21). One can
obtain this from the finite rank-one perpendicular theorem of
Claim 136 in the hereditary two-vertex category: its finite model
is hereditary with one simple and therefore semisimple. The Euler
equation 21a=440c and rigidity give the displayed primitive dimensions.

In its original C-module description, V has dimensions (440,126,21).
Its old arrow z_1:z->x is surjective. Here is a direct open-locus
verification. The same arrow of J is surjective by the
[path calculation](2026-09-23-133509-crossing-preprojective-companions-are-excluded.md).
Choose a hyperplane in J_z on which this map remains surjective,
and let K be the submodule of J obtained by restricting only that
z-space. Then K has original dimensions (20,6,1), and

    J^20 direct-sum K

has the same arm dimensions as V and has surjective z_1. Surjectivity
is open. The affine arm variety has the dense rigid orbit of V,
so that orbit meets this open set. Thus V, and every sum of V,
has surjective z_1.

It follows that E(z_1) is surjective. Since B_0(z_1)=0, every
map E->B_0 vanishes at x. But B_0 has essential socle S_x, so
the entire map is zero. This proves

    Hom(E,B_0)=0 for every type-R label.                       (7)

The same vanishing holds for J, and for every middle-supported
y-zero label. Therefore, if there were no type-L label, the
open-orbit test (3) would give a contradiction. A hypothetical
completion satisfying (1) must contain a type-L label, and hence
must contain S_x in its torsion class. It also contains S_z,
a quotient of J.

## A hyperplane obstruction when S_z,S_x are torsion

The following argument has a broader hypothesis than (1).
Suppose B is lower canonical, S_z and S_x belong to T, and every
other lower label E with E_y nonzero has surjective G_E. Then
the pair cannot be bicompact.

Let I=I_y^(A_b), with I_x=C^6 in the coordinates of the six
arrows to y. Take the hyperplane

    U=ker(t_2) inside I_x.

It contains the x-component of the distinguished embedding B->I.
Let Z_U be the subspace of J_z whose images under all six arrows
z->x lie in U, and put h=dim Z_U. Since J_z has dimension 21
and at most six scalar conditions are imposed, h>=15. It contains
the z-component of B.

The following submodule M of I contains B. Set M_x=U, M_y=C,
and put Z_U at z and at all four middle prefix vertices, using
the identity prefix identifications in I. At o the admissible
space has dimension h+4. Explicitly, the old-path coordinates
give Z_U; the five extra coordinates are the paths d a_2 for
a=s,t,u,v,z; and the condition M(d) in U kills only the d t_2
coordinate. The relation determines the e_2 coordinate of d
from the old s_1 s_2 path.

Cut M at o by the functional

    q=p e_1 e_2+d s_2,

and write Y=ker(M->S_o). Its old and middle components are
unchanged. The source dimension is h+3, and its projection to
the common middle space Z_U is still onto: the free d s_2
coordinate can satisfy the single cutting equation. Therefore

    (Y/S_y)/(its old z,x submodule)
       = Q_0^h direct-sum S_o^3,                              (8)

where Q_0 is the constant quotient of B on o,u1,u2,v1,v2.
The old submodule in (8) is supported on z,x. Since S_z,S_x
are torsion, that entire old submodule is torsion. The remaining
terms in (8) are quotients of sums of B, so

    Y/S_y belongs to T.                                       (9)

On the other hand, Y belongs to F. A y-zero label has no nonzero
map to the injective I. For a label E with surjective G_E, any
nonzero map E->I is determined by a nonzero functional on E_y.
Its x-component is surjective onto I_x: compose the surjection
G_E with six copies of that functional. Its image cannot lie in
the proper hyperplane U=Y_x, so Hom(E,Y)=0. Finally
Hom(B,I) is one-dimensional and q evaluates to one on its
distinguished copy of B. Hence Hom(B,Y)=0 too.

The same cutting equation gives B intersect Y=rad B. Also Y
has simple essential socle S_y, since it is a submodule of I.
By (9), every nonzero proper quotient of Y is torsion.

A finite canonical upper semibrick must receive a nonzero map from
Y in F. Every such nonzero map is monic: otherwise its image
would be a nonzero torsion object inside a torsion-free module.
It would therefore embed rad B into an open upper canonical label.
The [formal path-ratio obstruction](2026-09-23-135518-a-three-vertex-supplement-forces-another-terminal-label.md)
excludes precisely such an embedding. This contradiction proves
the hyperplane obstruction.

## Completion of the argument and canonical implications

Under (1), a type-L label was forced and gives S_x in T; J gives
S_z in T. Every further positive-y label, including J, has invertible
and hence surjective G_E. The hyperplane obstruction now applies,
proving the stated exclusion in all dimensions.

The previous result still confines all y-zero companions of B,J
to the middle vertices. The present result removes every attempt
to finish that boundary using only additional positive-y labels
on the four remaining vertices with invertible combined outgoing
map. The remaining alternatives genuinely include noninvertible
outgoing maps and middle-vertex support; neither is excluded here.

This is a further application of Claims 82, 99, 130 and 136.
The two open-orbit and hyperplane mechanisms are recorded in the
proof without adding a campaign-milestone catalog entry. No numerical
computation or data output is needed. All full campaign nodes remain
unresolved.
