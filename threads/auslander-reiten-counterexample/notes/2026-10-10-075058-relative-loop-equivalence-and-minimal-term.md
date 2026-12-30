# The two relative loops give the same quotient data

Date: 2026-10-10T07:50:58+09:00
Agent: /root
Status: proved/agent, using the specified exact rational finite calculation

The rational ARC dimension remains **7708**. This note closes a continuous
family of changes to the relative complex used in that construction. Among
dual-number subalgebras of eCe on which Ce and eC are free, there are only
two possibilities up to inner conjugation. They give the same coefficient
modules and the same arrow extension up to isomorphism. Consequently the
known compatible quotient still removes 1980 dimensions, and its mixed
socle row is still the 106-dimensional module W.

The result concerns the symmetric replacement L_r tensor L_r in the
existing construction. It does not classify other relative complexes,
non-product kernels, or other ARC algebras. Independent audits remain
deferred. The [finite manifest](../../../results/auslander-reiten-counterexample/relative-loop-equivalence.md)
gives the exact scope and regeneration command.

## 1. All free dual-number choices in the seed corner

Work over Q with the ten-dimensional seed C, whose arrows and relations are

    x:e→e, u:e→f, t:f→e;
    x²=0, utu=3xu, tut=6tx.

Put y=ut−2x and z=yx. The corner eCe has basis e,x,y,z and satisfies

    x²=y²=0, xy=2yx=2z, rad(eCe)³=0.

Every embedded dual-number algebra with identity e has the form
R_r=Qe+Qr, where r is a nonzero square-zero radical element. Write
r=ax+by+cz. Then

    r²=3abz.

Thus either a=0 or b=0. If a is nonzero, scaling r gives x+dz, and
conjugation by the unit e−dy in eCe sends x to x+dz. If b is nonzero,
conjugation by e+dx sends y to y+dz. Extend these units by f to obtain
units of C. Scaling a generator does not change its subalgebra.

The remaining case r=cz has multiplication rank one on each of the
six-dimensional modules Ce and eC. A free module of dimension six over
the dual numbers would have rank three. In contrast x and y both have
rank three on both sides. The finite program verifies these ranks by
native QPA module calculations. Therefore the free choices are exactly

    R_x=Q[x]/(x²),       R_y=Q[y]/(y²),

up to inner conjugation. For a unit g in eCe, the map

    Ce tensor_(gR_xg^(-1)) eC → Ce tensor_(R_x) eC,
    a tensor b ↦ ag tensor g^(-1)b

is an isomorphism compatible with multiplication into C. Hence it also
identifies the associated relative complexes. Applying the same conjugation
in both factors respects interchange of the factors.

## 2. The relative term has no smaller side-projective quotient

For r=x or y define

    Q_r=Ce tensor_(R_r)eC,       L_r=[Q_r→C],

with multiplication as differential in homological degrees 1 and 0.
Both modules used in the tensor product are free of rank three over R_r.
Thus Q_r has dimension eighteen and is a sum of three copies of Ce on
the left and three copies of eC on the right.

More generally let U be a nonzero C-bimodule belonging to add(Ce) on the
left and add(eC) on the right. Write its left multiplicities at right
vertices e,f as a,b, and its right multiplicities at left vertices e,f
as c,d. The corner-dimension matrix must have both expressions

    [[4a,4b], [2a,2b]] = [[4c,2c], [4d,2d]].

It follows that a=c=2b and d=b. In particular dim U=18b≥18.

If a quotient of Q_r is projective on both C sides, its kernel is a
direct summand on each side, hence is such a U or is zero. Since dim Q_r=18,
there is no proper nonzero quotient of Q_r that remains projective on
both sides. This is a constraint on this relative term, not a lower bound
for an arbitrary ARC algebra.

## 3. The simple coefficient modules are unchanged

Both L_x and L_y act as the identity on the f-simple. For the right
simple at e, their evaluations are

    [eC/r eC → S_e].

The map is the top projection. For r=x its kernel has basis u,y with
ut=y. For r=y its kernel has basis u,x with ut=2x. These kernels are
isomorphic: send u to u and x in the second kernel to y/2 in the first.
Denote their common two-dimensional module by M. Thus for both choices

    S_e tensor_C^L L_r = M[1],
    S_f tensor_C^L L_r = S_f.

The isomorphism can be used in both tensor factors, so it respects the
interchange signs. The four coefficient modules and the equivariant traces
in the [periodic-quotient construction](2026-10-09-160349-arc-below-ten-thousand.md)
are consequently unchanged. Projective-free uniqueness identifies their
actual finite representatives, using the same simple-row lemma as there.
The connecting corner F' still has dimension 9308, before the compatible
quotient.

## 4. The arrow extension is unchanged up to scalar

Use the five-vertex basic seed B_0, of dimension 116, with vertices
0,1,m,p,q and the arrow names from the
[compatible-quotient proof](2026-10-09-222659-arc-7708-compatible-quotients.md).
At the mixed vertex the two loops are

    x_m=a10,
    y_m=a11 a13−a12 a14−2a10.

The coefficient of a10 is two. The earlier disposable expression with
coefficient one is not the image of y and is not square-zero.

Let K have top S_q, radical S_m and a14 acting as the identity. Set

    T_r=e_m B_0/(a8 B_0+a9 B_0+r_m B_0).

The map T_r→K is its top projection followed by the radical inclusion.
Its kernel N_r gives the exact two-extension

    0→N_r→T_r→K→S_q→0.

For both loops the finite module vectors are

    dimvec T_r=(0,0,2,1,1),       dimvec N_r=(0,0,1,1,1).

The program identifies N_y with N_x and computes

    dim Ext²_(B_0)(S_q,N_x)=1,
    [T_x→K]=1,       [T_y→K]=−2

in its displayed native Ext basis. Only their nonzero proportionality is
invariant under changing the chosen basis and the kernel isomorphism.

Induction to the 232-dimensional Frobenius algebra A and the relevant
shifts preserve this proportionality. With G_m=S_m tensor_A V and
G_q=S_q tensor_A V, the resulting boundary determines the actual extension

    0→G_m→K tensor_A V→G_q→0.

Here Ext¹_A(G_q,G_m) identifies with the corresponding stable Hom group.
Rescaling its first term therefore gives isomorphic exact sequences for
the two loops. This retains the inclusion, rather than just comparing the
dimensions of the middle modules. In particular their top kernels and
nonzero corner-socle actions agree up to invertible changes of coordinates.

The existing compatible quotient D of dimension 1980 is therefore available
for both choices. The argument for the
[actual socle row](2026-10-10-071749-quotient-socle-row-and-product-obstructions.md)
uses precisely this extension, the other simple coefficient rows, and the
fixed core. It applies unchanged: Hom_R(S_m,F'/D) is the same module W of
dimension vector (28,20,40,18), uniformly in the normalized branches and
the compatible embedding. The previously proved restrictions on product
quotients consequently persist throughout this loop family.

## Canonical implications

Changing the free dual-number subalgebra inside the fixed seed corner,
using the same choice in both tensor factors, supplies no smaller row data
or larger quotient by the recorded compatible construction. Its known
ordinary ARC realization remains 2·190+9308−1980=7708. This does not assert
that every possible quotient of every member of this family has that size.

The eighteen-dimensional relative term cannot itself be compressed by a
proper nonzero quotient while retaining separate projectivity. A further
improvement must change some other part of this route, use a different
relative complex, or use another construction. The active goal remains
strictly below 7708.
