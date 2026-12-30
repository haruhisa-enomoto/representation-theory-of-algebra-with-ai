# The F-preserving retraction has no killed phantom object

Date: 2026-10-10T07:34:40+09:00
Agent: /root; constructing agent /root/adjoint_construction
Constructing agent: `/root/adjoint_construction`; the retraction family
was proposed by `/root` as a possible nonzero-kernel ingredient.
Status: `proved/agent`; not independently audited or owner-checked.
Field: Q. No new computation is needed for this argument.

The explicit rank-(1,1) retraction below preserves the exceptional
module F, so the previous common killed-arrow detector does not apply.
Nevertheless its projected return is conservative. The obstruction is
an actual top-Ext calculation on every possible local cohomology module.

## 1. Exact retraction and ordinary factorization

Use the fixed A25 presentation and left-module convention. The recorded
ordinary exceptional F has scalar arrow actions

    (a1,a2,a3,a4)=(-2,-1,0,0),
    (b1,b2,b3,b4,b5)=(-1,-2,0,0,0).

Take v=-a2 and w=-b1, so both act as1 on F. Define rho by fixing
the vertex idempotents and setting

    rho(a1)=2a2, rho(a2)=a2, rho(a3)=rho(a4)=0,
    rho(b1)=b1, rho(b2)=2b1, rho(b3)=rho(b4)=rho(b5)=0.       (1)

The first defining relation maps to
(-2+2+4-4)b1a2=0, the second to(2+4-6)b1a2=0, and the other
five relations map to zero term by term. Thus rho is an algebra
endomorphism. It fixes its image and is idempotent.

Its image S is the ordinary path algebra k(1→2→3), with generating
arrows a2,b1. The path b1a2 is nonzero, since it acts as1 on F.
Hence dim S=6. Write i:S→A for inclusion and pi:A→S for the
retraction, so rho=i pi. Define ordinary restriction functors

    a=i*:Db(A)→Db(S),      b=pi*:Db(S)→Db(A).

Then Res_rho=b a is the ACTUAL ordinary restriction functor. For
N={}_rho A and F_bridge=D_k N, the ordinary shortcut has unshifted
phantom return

    U=l Res_rho j=(l b)(a j).                              (2)

The actual bridge return is U[4]. All functors in(2) have compact
adjoints, since A and S have finite global dimension. No assertion
about a lifted localization adjunction is needed.

## 2. The kernel condition is exactly two quasi-isomorphisms

If the maps a2,b1 on jX are quasi-isomorphisms, then a(jX) is a bounded
S-complex whose cohomology modules are direct sums of the interval
module supported at all three vertices with both arrows invertible.
The hereditary category Db(S) splits its objects into shifted
cohomology modules. Inflating that interval gives F (after rescaling
the vertex bases). Thus Res_rho jX is a direct sum of shifts of F,
and l Res_rho jX=0.

Conversely, suppose U X=0. Then Y=Res_rho jX lies in B0. The common
augmentation-fiber description from the vertex-detection theorem
represents its vertex complexes using three finite complexes V_E,
V_F,V_G. Every ordinary arrow acts as the direct sum of its maps on
E,F,G tensored with these complexes. The higher components of these
degree-zero transformations vanish because all nonidentity arrows
of the formal exceptional dg category have degree2.

By(1), a4(Y)=a3(Y)=0. The recorded source matrices satisfy

    a4(E)=[[-2,0,0],[0,0,2]]≠0, a4(F)=a4(G)=0;
    a3(G)=[[0],[-1]]≠0, a3(E)=a3(F)=0.

Hence V_E=V_G=0. The a2 and b1 maps on the remaining F-fiber are
invertible, so they are quasi-isomorphisms on Y. Since rho fixes
a2,b1, they are also quasi-isomorphisms on jX. Therefore

    U X=0 iff a2,b1 act by quasi-isomorphisms on jX.         (3)

The source maps of E,F,G are those recorded in the original rational
phantom input, for example the existing phantom-projector evidence
and its source-faithful verifier. No new matrices are being chosen.

## 3. Hom(E,M) vanishes whenever a2 is invertible

Let M be any ordinary A-module on which a2:M1→M2 is invertible.
Use that isomorphism to identify M1=M2=V. Write an arbitrary
morphism E→M at vertices1 and2 as three vectors u1,u2,u3∈V and
two vectors z1,z2∈V, respectively.

The exact source matrices are

    a2(E)=[[0,1,0],[-2,0,0]],
    a4(E)=[[-2,0,0],[0,0,2]],
    b1(E)=[[-1,0]].

Compatibility with a2 gives

    u1=-2z2,       u2=z1,       u3=0.

Writing T for the a4 action after the identification M1=M2, its third
column gives T u3=2z2. Hence z2=0 and u1=0. Its first column then
gives T u1=-2z1, so z1=0 and u2=0. Thus the morphism is zero at
vertices1 and2. Since b1(E) is surjective, compatibility with b1
forces its vertex3 component to vanish too. Consequently

    Hom_A(E,M)=0                                          (4)

for every such M. No condition on the b1 map of M was used in(4).

## 4. A positive top-Ext detector rules out all bounded local objects

Suppose both a2 and b1 are invertible on a nonzero ordinary M. Its
dimension vector is(n,n,n), with n>0. The A25 Euler formula is

    chi(x,y)=x1y1+x2y2+x3y3-4x1y2-5x2y3+7x1y3.

With dim E=(3,2,1), this gives

    chi(E,M)=5n.

Together with(4) and gl.dim A≤2, it follows that

    dim Ext²_A(E,M)-dim Ext¹_A(E,M)=5n,

so Ext²_A(E,M) is nonzero.

Now let Z be a nonzero bounded derived object on which a2,b1 are
quasi-isomorphisms. Let d be its highest nonzero cohomology degree
and M=H^d(Z). Both maps are invertible on M, so the preceding
paragraph gives Ext²(E,M)≠0. The ordinary truncation triangle and
gl.dim A≤2 give the actual top-degree isomorphism

    Hom_Db(A)(E,Z[d+2])≅Ext²_A(E,H^d Z)≠0.               (5)

Indeed the lower truncation has cohomology only through d-1, so its
RHom from E has cohomology only through d+1. This is also the
top-degree term of the hyper-Ext spectral sequence; no cancellation
from another cohomology degree is possible.

Every phantom object jX is E-orthogonal. Thus(5) proves

    X∈P and a2,b1 quasi-isomorphisms on jX ⇒ X=0.          (6)

Combining(3),(6), U is conservative. There is no nonzero killed
phantom object for this F-preserving retraction.

This is a bounded finite-cohomology orthogonality argument. It does
not assert that the ordinary universal localization is flat, nor that
the derived localization of E is an ordinary module or a free object.
Its possible Tor and unbounded modules play no role in(5).

## 5. Complete bridge consequences from the actual Dynkin factor

The factorization(2) also gives an independent bound on both mortal
filtrations. Put A0=a j, B0'=l b, and H=A0 B0' on Db(S). There are
six indecomposable S-modules, and every indecomposable derived object
is a shift of one of them. For any exact endofunctor H, form the
finite directed graph with an edge i→j whenever some shift of the
j-th indecomposable occurs in H of the i-th. Iteration has no
cancellation: exact functors preserve direct sums and shifts. An
indecomposable is mortal precisely when no directed cycle is
reachable, and every mortal indecomposable dies by the sixth power.
The same argument applies to H^R.

If U^n X=0 for some n, applying A0 gives H^n A0X=0. Hence
H^6 A0X=0 and U^7 X=B0' H^6 A0X=0. The analogous argument for
adjoints gives a uniform bound for U^R. This does not invoke an
unproved bounded-kernel theorem for wild categories.

For the complete ordinary shortcut, cotilting's recorded ordered
evaluation is D rho:{}_rho(DA)_rho→DA. Its cone is nonzero because
rho is singular, while its third vertex vanishes because rho fixes
A e3=k e3. Vertex detection on B0 makes the projected cone nonzero.
The complete disk seed contains its projected tensor with DA and
therefore is nonzero. By conservativity of U it survives every
forward power, proving an infinite RIGHT regular dimension.

The established complete bounded-mortality transfer, applied to the
actual factorization(2), makes the two full regular tests equivalent.
Thus the LEFT regular dimension is infinite as well. The fixed
reverse seed and all ordered evaluation defects remain part of that
full interface. No ordinary mirror is expanded here; the purpose of
this ticket was the kernel question, which(6) settles negatively.

## Recorded inputs

[Original phantom source and rational E,F,G data](2026-10-09-233740-phantom-projectors-and-two-serre-twist-boundaries.md);
[ordinary-heart and ordered-evaluation seed criterion](2026-10-10-070708-ordinary-heart-and-nonideal-compulsory-seeds.md);
[complete shortcut and bounded-factor transfer](2026-10-10-063836-ordinary-bimodule-shortcut-and-complete-return-tests.md).

The source matrices are also recorded in the [phantom seed-map manifest](../../../results/gorenstein-symmetry-counterexample/liu-shen-phantom-seed-maps.md), from Liu–Shen draft5.tex lines167–298. Its verifier records the transpose from paper-left columns to QPA right rows.
