# Faithful wide generators can have nonabelian perpendiculars

Date: 2026-09-29T03:01:51+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked

## Result and scope

Let W be a wide subcategory of finite modules over a finite-dimensional
algebra A, with finite intrinsic projective generator P. Write

    E={X:Hom_A(P,X)=Ext_A^1(P,X)=0}.

The [finite reflection theorem](2026-09-29-022547-finite-wide-reflections-without-projective-dimension-bounds.md)
gives a finite left adjoint L to the inclusion of E. Two conclusions
sharpen the boundary of that result.

1. With its inherited exact structure, E always has the finite
   projective generator G=L(A). The functor Hom_A(G,-) identifies E
   with a full resolving subcategory of a finite module category.
   Also dim End_A(G)=dim G<=c(P) dim A.
2. E need not be abelian, even abstractly, when P is a faithful
   rigid brick and A is brick-finite. In the example below, the
   natural map K_0(E)->K_0(mod A) is surjective. Thus even the
   Grothendieck group of this exact category does not have the
   expected smaller rank.

The counterexample uses the existing 19-dimensional algebra and
faithful eleven-dimensional brick of
[Claim 89](../CLAIMS.md#89-faithful-singular-minimum-rank-contractions-occur-over-brick-finite-algebras).
The new assertions concern the Hom--Ext perpendicular of add(B),
not the two-sided Hom intersection from the earlier witness test.
All module assertions below hold over every field. Over an
algebraically closed field, A is brick-finite, satisfies finite-size
semibrick uniqueness, and has every wide subcategory functorially
finite. This is a refutation of a reduction shortcut, not a
counterexample to any of those full conjectures.

## What the finite reflector always supplies

Use right modules in this note. E is extension-closed and closed
under kernels of maps between its objects. Give it the exact
structure consisting of its ambient short exact sequences. For
G=L(A), adjunction gives a natural isomorphism

    Hom_A(G,X)=Hom_A(A,X),             X in E.                (1)

The right side is exact on those short sequences. Hence G is
projective for this exact structure. Any ambient epimorphism
A^m->X with X in E factors through G^m->X; the latter remains
surjective, and its kernel is in E. This proves the generator
assertion. Evaluation at X=G in (1) gives the dimension identity,
and the earlier reflection bound gives the inequality.

Set Gamma=End_A(G), using right Gamma-modules with the
precomposition action on H(X)=Hom_A(G,X). The functor H is exact
and fully faithful. Indeed, choose for X a presentation

    G^b -> G^a -> X -> 0

by two successive epimorphisms in E. A Gamma-map H(X)->H(Y)
lifts from the free module H(G^a), and fullness on add(G)
lifts it to G^a->Y. Its vanishing on the preceding map makes
it factor uniquely through X. Faithfulness follows from the
epimorphism G^a->X.

The image contains all finite projective Gamma-modules: E is
closed under direct summands, and H identifies add(G) with
proj Gamma. It is also closed under extensions. For a sequence
0->K->G^a->X->0 in E, the two projective-presentation calculations
identify

    Ext_A^1(X,Y)=Ext_E^1(X,Y)=Ext_Gamma^1(H(X),H(Y)).

Here the first equality uses extension closure, and
Ext_A^1(G,Y)=0 follows from projectivity in E because every such
extension has its middle term in E. Every Gamma-extension is
therefore represented by an extension in E.

Finally, an epimorphism H(X)->H(Y) lifts to X->Y. By (1), H on
maps is naturally identified with the underlying vector-space
functor, so that map is an ambient epimorphism. Its kernel lies
in E, and H preserves it. Thus the image is resolving.

Projectivity here refers to the inherited exact structure.
It does not assert that Hom_A(G,-) preserves every categorical
epimorphism in E. In particular it does not make E a module
category. The next example separates these assertions.

## The faithful example

Use vertices 0,1,2,3,4,5, arrows

    a:0->2, c:0->4, u:1->0, b:2->0,
    v:3->2, d:4->0, w:5->4,

and relations, in traversal order,

    ab+cd=0,          ba=bc=da=dc=0.                          (2)

The [original construction](2026-09-05-125216-faithful-brick-finite-singular-contraction.md)
proves that A has dimension nineteen, is a quotient of the Dynkin
E_6 preprojective algebra, and is brick-finite over every
algebraically closed field. It also proves the following B is
faithful and has End_A(B)=k and Ext_A^1(B,B)=0:

    B_0=<x,y,t>,    B_1=<p,q>,    B_2=<e_2,f_2>,
    B_3=<l_3>,     B_4=<e_4,f_4>, B_5=<l_5>,

with nonzero actions

    x a=e_2,       y a=f_2,      x c=-e_4,      y c=f_4,
    p u=x,         q u=y,
    f_2 b=t,       f_4 d=-t,
    l_3 v=-e_2-f_2,              l_5 w=-f_4.                 (3)

Unspecified actions are zero. Set W=add(B), whose intrinsic
projective generator is the faithful brick B, and
E=B^{perp 0,1}. Put S=S_0 and P_i=e_i A.

A projective cover of B is P_1^2+P_3+P_5, with generators sent
to p,q,l_3,l_5. Label these four summands P,Q,V,W, respectively.
Its kernel has at vertex 0 the basis

    r=P uab,       s=Q uab+V vb,       t'=Q uab-W wd,

at vertex 2 the basis vector P ua+Q ua+V v, and at vertex 4
the basis vector Q uc+W w. The two latter vectors act by b,d
as r+s and -t', respectively. The actions a,c on the kernel
vanish. Consequently

    Omega B = P_2 + P_4 + S,                                 (4)
    Hom(B,S)=0,              Ext^1(B,S)=k.                   (5)

For (5), Hom(P_1^2+P_3+P_5,S)=0, and only the S summand of (4)
maps nontrivially to S.

## The reflection of a simple splits into two nonzero objects

Define Y and Z as follows. Each has at vertex 0 a basis <z,t>,
and one-dimensional spaces at vertices 1,2,4 with bases p,e,f.
Both have actions

    p u=z,    z a=e,    z c=f,    e b=t,    f d=-t.           (6)

Y additionally has a one-dimensional space at 5 with l_5 w=-f,
and has zero space at 3. Z instead has a one-dimensional space
at 3 with l_3 v=-e, and zero space at 5. Thus

    dimvec Y=(2,1,1,0,1,1),
    dimvec Z=(2,1,1,1,1,0).                                 (7)

Let j:S->Y+Z send its basis vector to -t_Y+t_Z.
Its cokernel is B. Explicitly, the quotient map sends

    z_Y |-> y,      t_Y |-> t,      z_Z |-> x+y,   t_Z |-> t,
    p_Y |-> q,                     p_Z |-> p+q,
    e_Y |-> f_2,                   e_Z |-> e_2+f_2,
    f_Y |-> f_4,                   f_Z |-> -e_4+f_4,

and is the identity on the respective spaces at 3 and 5.
These formulas verify exactness over every field:

    0 -> S --j--> Y+Z -> B -> 0.                            (8)

The extension is nonsplit. Otherwise the indecomposable module
B of dimension eleven would be a direct summand of Y+Z.
Each of Y,Z has dimension six, so all its indecomposable
summands have dimension at most six. Krull--Schmidt rules out
such a summand B.

By (5), the connecting map
Hom(B,B)->Ext^1(B,S) for (8) is an isomorphism.
Together with Hom(B,S)=0 and Ext^1(B,B)=0, the long exact
sequence proves Y+Z belongs to E. Thus Y,Z belong to E.
For any E-object X, applying Hom(-,X) to (8) gives

    Hom(Y+Z,X)=Hom(S,X).

Therefore j is the reflection unit of S, and

    L(S)=Y+Z.                                               (9)

## An E-object surjects onto S

The projective P_0 has basis e_0,ab at vertex 0 and a,c at
vertices 2,4. Its top is S. Every map Omega B->P_0 has image
in rad P_0: this follows directly from (4), since the images
of P_2, P_4 and S lie in rad P_0. Hence the top projection
pi:P_0->S induces the zero map

    Ext^1(B,P_0) -> Ext^1(B,S).                              (10)

Also Hom(B,P_0)=0. This follows from
Hom(P_1^2+P_3+P_5,P_0)=0.
By (4), dim Ext^1(B,P_0)=3. The universal extension is

    0 -> P_0 --eta--> G_0 -> B^3 -> 0,     G_0=L(P_0).       (11)

The pushout of (11) along pi is split by (10). Thus pi extends
to a map h:G_0->S. It is surjective because h eta=pi. In fact
Hom(G_0,S)=k, since Hom(B,S)=0. Notice

    dimvec G_0=(11,6,7,3,7,3).

The source G_0 is in E whereas its simple quotient S is not.

## A coimage map in E has a nonzero kernel

Let p_Y:Y+Z->Y be the projection and form

    f:G_0 --h-->> S --j--> Y+Z --p_Y--> Y.                  (12)

The nonzero map p_Y j is a socle inclusion, up to sign.
Thus the ambient image of f is S. Its kernel K lies in E,
because both G_0 and Y lie there and E is kernel-closed.

The categorical cokernel in E of K->G_0 is L(S)=Y+Z:
the ambient cokernel is S, and (9) is its reflection.
More explicitly, the coimage quotient is j h:G_0->Y+Z.
Its canonical map to the target of f is p_Y, by (12).
This canonical coimage-to-target map has kernel Z, a nonzero
object of E.

In an abelian category the canonical map from the coimage of
any morphism to its target is a monomorphism. Consequently E
is not abelian. This argument uses the categorical coimage,
not merely failure of an ambient cokernel to belong to E.
It therefore excludes even a nonexact equivalence of E with
a module category.

## Its exact Grothendieck group retains all ambient ranks

Let G_i=L(P_i) and write brackets for classes in K_0(mod A).
The projective-cover calculation (4) gives

    Hom(B,P_i)=0,     (dim Ext^1(B,P_i))_(i=0,...,5)
                         =(3,1,2,1,2,1)=:(e_i).

For the Hom vanishing, if i is not 1 the target has zero space
at 1. Compatibility with u first kills x,y and then a,c kill
the images at 2,4; b kills t, and v,w kill the remaining
values. For target P_1, the zero spaces at 3,5 instead force
both coefficients of the images of p,q to vanish. Each P_i
has a one-dimensional S_0 socle. Thus the Ext dimensions are
also obtained directly by subtracting
2 dim(P_i)_1+dim(P_i)_3+dim(P_i)_5 from
dim(P_i)_2+dim(P_i)_4+1.

Hence [G_i]=[P_i]+e_i[B]. The projective dimension vectors are

    P_0: (2,0,1,0,1,0),      P_1: (2,1,1,0,1,0),
    P_2: (1,0,1,0,0,0),      P_3: (1,0,1,1,0,0),
    P_4: (1,0,0,0,1,0),      P_5: (1,0,0,0,1,1).

In particular [P_0]=[P_2]+[P_4], so

    [G_0]-[G_2]-[G_4]=-[B].

Thus the integral span of the E-objects contains [B] and all
[P_i]. It contains [S_1]=[P_1]-[P_0],
[S_3]=[P_3]-[P_2] and [S_5]=[P_5]-[P_4]. Finally,

    [S_0]=2[P_2]+2[P_4]+2[S_1]+[S_3]+[S_5]-[B],
    [S_2]=[P_2]-[S_0],       [S_4]=[P_4]-[S_0].

This proves the asserted surjectivity from the Grothendieck
group of the inherited exact category E. In particular its
rank is at least six, although W has one simple object and
A has six. There is no rank-five conclusion without the
additional wide hypothesis.

## Exact computation and evidence boundary

The fixed construction was checked with the source-faithful QPA
Python binding over Q, F_2 and F_3. The verifier constructs (11)
by three nonsplit pushouts, with Ext dimensions 3,2,1,0;
it does not enumerate indecomposables or search for a witness.

- Program: [verify_faithful_nonabelian_perpendicular.py](../../../experiments/brick-semibrick-bicompact/verify_faithful_nonabelian_perpendicular.py).
- Command: `uv run python experiments/brick-semibrick-bicompact/verify_faithful_nonabelian_perpendicular.py`.
- Local output: `data/brick-semibrick-bicompact/faithful-nonabelian-perpendicular.json`.
- Manifest and decisive invariants: [computation record](../../../results/brick-semibrick-bicompact/2026-09-29-faithful-nonabelian-perpendicular.md).

The finite checks have exactly those three fields as their scope.
The displayed algebraic argument, together with the cited original
brick-finiteness and faithfulness construction, supplies the
all-field and algebraically closed assertions. No independent
mathematical audit was commissioned.

## Canonical implications

This strengthens the boundary in Claim 136. A finite wide generator
does give a finite projective generator for an exact category and
a resolving realization, but neither faithfulness nor the global
brick-finite/all-wide hypotheses makes that category abelian or
forces a rank drop. The earlier theorem with an explicitly wide
perpendicular is unchanged.

A successful descent for the campaign must impose a further condition
or use additional information from an unbounded family of bricks.
This finite example supplies no such family. The finite-size
semibrick conjecture and the other authorized full targets remain open.
