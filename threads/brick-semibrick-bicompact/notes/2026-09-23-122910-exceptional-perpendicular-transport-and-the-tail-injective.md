# Exceptional perpendicular transport and the tail injective

Date: 2026-09-23T12:29:10+09:00
Agent: /root
Status: proved/agent

## Result

Let A_b, B and J be the branching bypass algebra, its thin brick and
the six-arrow tail injective in the
[preceding note](2026-09-23-114948-infinite-upper-labels-for-the-branching-bypass.md).
Over C, no bicompact torsion pair has both B and J in its canonical
lower semibrick. In particular T(B,S_z,J) is not cocompact. This closes
the explicit enlargement that absorbed all three preceding upper-label
families. It does not classify other possible lower companions of B.

The proof uses a general transport theorem: remove a rigid lower label
of projective dimension at most one by passing to its Hom--Ext
perpendicular category, and replace the other lower labels by universal
extensions. In this example the resulting finite algebra has free arrows
that make the transported B fail the open-orbit condition.

## Transport through a rigid label

Let A be finite-dimensional over a field k. Suppose

    End_A(J)=k,    Ext_A^1(J,J)=0,    pd_A J<=1.

Put

    E={X: Hom_A(J,X)=Ext_A^1(J,X)=0}.

This is a wide subcategory: the long exact sequences for Hom(J,-),
together with Ext^2(J,-)=0, show closure under kernels, cokernels and
extensions. Suppose E is exactly equivalent to mod Gamma for a
finite-dimensional algebra Gamma.

**Transport theorem.** Let (T,F) be bicompact, with canonical lower
semibrick D containing J and canonical upper semibrick U. Its restriction
to E is bicompact. Its upper semibrick is still U, viewed in E. Its
lower semibrick consists of the modules D^+ for D in D other than J,
where

    0 -> D -> D^+ -> J^(dim_k Ext^1(J,D)) -> 0             (1)

is the universal extension: its connecting map
Hom(J,J^(dim Ext^1(J,D)))->Ext^1(J,D) is an isomorphism.

Moreover this extension construction defines an exact fully faithful
functor on the extension-closed category

    C={X: Hom_A(J,X)=Hom_A(X,J)=0}.

It therefore injects Ext^1 between objects of C into Ext^1 between
their images in E. This assertion does not claim surjectivity on Ext.
The dual theorem holds for an upper label of injective dimension at
most one and universal coextensions.

### Restriction of the torsion pair

For X in E, take 0->tX->X->fX->0. Since J belongs to T,
Hom(J,fX)=0. Also Hom(J,tX)=0 because tX is a subobject of X.
The long exact sequence and pd J<=1 now give

    Ext^1(J,tX)=Ext^1(J,fX)=0.

Thus the torsion decomposition stays inside E. The
[finite-category restriction lemma](2026-09-23-105317-formal-path-ratios-and-uniserial-canonical-labels.md)
already gives bicompactness. The boundary calculation below also gives
its finite generators explicitly.

### Universal extensions and the lower boundary

For any X with Hom(J,X)=0, form (1) with X in place of D. Applying
Hom(J,-), using the specified connecting isomorphism and Ext^1(J,J)=0,
shows that X^+ belongs to E. For Y in E, applying Hom(-,Y) gives
a natural isomorphism

    Hom(X^+,Y) = Hom(X,Y).                                (2)

The unit X->X^+ consequently defines a functor on this Hom-perpendicular
category. For X,Z in C, use also Hom(X,J)=0 in the extension for Z:

    Hom(X^+,Z^+) = Hom(X,Z^+) = Hom(X,Z).                  (3)

For a short exact sequence in C, Hom(J,-)=0 and pd J<=1 make
Ext^1(J,-) a short exact sequence of vector spaces. Naturality of the
units and the connecting isomorphisms gives a commutative diagram of
the universal extensions whose left and right columns are short exact.
The middle column is therefore short exact. This proves exactness;
(3) proves full faithfulness and hence injectivity on Ext^1, since a
splitting in E lifts to a splitting in C.

Every D other than J lies in C, by the semibrick property. Thus the
modules D^+ are nonzero bricks and pairwise Hom-orthogonal. For X in E,
equation (2) gives

    X in F  iff  Hom(D^+,X)=0 for every D other than J.

Hence the restricted torsion class is generated in E by this semibrick,
which is its canonical lower semibrick. On the upper side every U in U
already belongs to E, by the canonical cross Hom--Ext vanishings.
Since T=^perp U, its restriction is ^perp_E U, so the restricted
torsion-free class is F_E(U). This retains the upper canonical semibrick.
This proves the theorem. Duality proves the stated upper version.

## The perpendicular of the tail injective

Return to A_b. Its tail algebra H has vertices x,y and six arrows

    e_2,s_2,t_2,u_2,v_2,z_2:x->y.

Let J=I_y^H, inflated to A_b. It has dimensions (6,1), with the six
coordinate columns as arrow matrices. Because the tail is successor
closed, its projectives are the ambient projectives P_x,P_y. Thus J
has ambient projective dimension one, is rigid, and has End(J)=C.
Both Hom(J,-) and Ext^1(J,-) over A_b are computed on tail restrictions.

We describe its right perpendicular in mod H explicitly. For N there,
Hom(J,N)=0 implies Hom(S_x,N)=0, since S_x is a quotient of J.
Its injective envelope is consequently J^b, where b=dim N_y, and
its cokernel is S_x^r for some r. Applying Hom(J,-) to

    0 -> N -> J^b -> S_x^r -> 0

gives an isomorphism C^b -> C^(6r), because both Hom(J,N) and
Ext^1(J,N) vanish. After changing the basis of J^b this map is the
universal evaluation map, repeated r times. Therefore

    N is isomorphic to V^r,
    V=ker(J^6 -> S_x),    dim V=(35,6).                  (4)

In (4), the six components J->S_x form a basis of Hom(J,S_x).
For completeness, any map V^r->V^s extends between their injective
envelopes J^(6r) and J^(6s), and induces a map S_x^r->S_x^s.
Compatibility with the evaluation maps determines the extension from
that induced map, and conversely every such map occurs. This identifies
Hom(V^r,V^s) with Mat_(s by r)(C). In particular End(V)=C, and the
right perpendicular of J in the tail is exactly add V.

One convenient matrix realization is

    V_x={6-by-6 matrices of trace zero},   V_y=C^6,

with the six arrows extracting the six rows. In particular V(e_2)
is surjective, with kernel dimension 29: any first row can be extended
to a trace-zero matrix by adjusting a different diagonal entry.

## A finite model with 29 free bypass arrows

For an object of E over A_b, write its tail as W tensor V. The six
old arrows from z to x, together with the old relations ending at y,
amount to a linear map

    X_z -> W tensor H_z,
    H_z=Hom_H(rad P_z^old,V).

Here P_z^old is the projective of the old 36-dimensional encoding;
its radical is supported on the tail. Choosing a basis of the finite
space H_z gives m=dim H_z independent arrows z->w, where the new
vertex w has space W. The precise value of m is unnecessary.

Fix a right inverse sigma:V_y->V_x for V(e_2). The sole mixed relation
of A_b is d e_2=p s_1 s_2. Consequently the new variable

    h = d - (p s_1 s_2) sigma

takes values in W tensor ker V(e_2), and conversely any such h defines
a unique d satisfying the relation. Thus h supplies 29 independent
arrows o->w. This change is natural in module maps. All remaining
relations are precisely the prefix incidence relations.

We have obtained an exact equivalence E=mod Gamma, where Gamma has
vertices

    o,u1,u2,v1,v2,z,w,

the same incidence prefix, m arrows z->w and 29 free arrows o->w.
There are no additional relations involving these new arrows. This is
a finite-dimensional acyclic bound-quiver algebra. Exactness follows
componentwise: add V is a semisimple category equivalent to vector spaces,
and all prefix components are retained. Fullness follows from (4).
This verifies the finite-model hypothesis of the transport theorem.

## The transported brick cannot have an open orbit

The bricks B,J are Hom-orthogonal, as checked in the preceding note.
The tail restriction of B has dimensions (1,1). The six-arrow hereditary
Euler form gives

    dim Hom(J,B)-dim Ext^1(J,B)
      =6*1+1*1-6*6*1=-29.

Therefore dim Ext^1(J,B)=29. Its universal extension B^+ has unchanged
one-dimensional spaces at all six prefix vertices. Its tail dimensions are

    (1,1)+29(6,1)=(175,30)=5(35,6).

Under E=mod Gamma, it is a brick with dimension vector

    (1,1,1,1,1,1,5).                                    (5)

Suppose B and J both belonged to a bicompact lower canonical boundary.
The transport theorem would make B^+ a canonical lower label of a
bicompact pair over Gamma. Its orbit would be open, by
[Claim 99's geometric proof](2026-09-08-110730-bicompact-labels-have-open-orbits.md).

This is impossible directly on the representation variety. At (5), fix
every prefix map and every z->w arrow at its value on B^+, and vary
the 29 free arrows o->w arbitrarily. This is an affine space of
dimension 29*5=145 through B^+, contained in the reduced representation
variety. On the other hand its base-change group has dimension

    6*1^2+5^2=31.

Brickness makes the stabilizer one-dimensional, so the orbit dimension
is 30. An open orbit through B^+ would meet that affine space in an
open neighborhood of dimension 145, contradicting dimension 30.
No inference from infinitesimal self-extensions to genuine deformations
is used: the free-arrow family is explicit. This proves the exclusion.

## Scope and canonical implications

Claim 136 records the general perpendicular transport and its exact
fully faithful universal-extension functor. The tail calculation and
the 145-versus-30 argument are an application, not a new catalog milestone.
They exclude any lower canonical boundary containing both B and this J,
with no bound on other labels or upper dimensions.

The 64 ordinary-simple supplements were already excluded. The particular
non-simple enlargement T(B,S_z,J) is now excluded too, despite absorbing
all three preceding upper-label families. Other additional lower labels
remain unclassified. The full Asai assertion and the other seven campaign
nodes remain open; the full-resolution goal is not achieved.

All essential steps above are proofs over C. Exploratory QPA calculations
of small tail modules are not needed as evidence for this argument.
