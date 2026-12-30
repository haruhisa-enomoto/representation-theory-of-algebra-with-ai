# Localization encodings and short boundary completions

Date: 2026-09-23T05:04:42+09:00
Agent: /root
Status: proved/agent for the constructions and exclusions below, with
verified-computationally finite hypotheses in the last exclusion

## The input and its finite-dimensional encoding

Work over C, with right modules and traversal-order path products. Use
the [checked cubic Sklyanin algebra](2026-09-23-023558-a-generic-cubic-sklyanin-augmentation-input.md)

    S=C<x,y>/(y^2 x+x y^2+3yxy+2x^3,
               x^2 y+y x^2+3xyx+2y^3).

The input note proves that S is an infinite-dimensional connected graded
domain and has only the augmentation finite-dimensional simple module.
In particular every finite-dimensional S-module is annihilated by a
power of its augmentation ideal.

Adjoin v with

    v-y-yv=0.                                               (1)

This is the right-inverse relation (1-y)(1+v)=1. One can either use
S^+=S<v>/(v-y-yv), or impose the second inverse identity too, giving
S^±=S^+/(vy-yv). For finite-dimensional modules these have the same
effect. On any finite-dimensional S-module, y is nilpotent, so

    v=(1-y)^(-1)y=y+y^2+...                                  (2)

is uniquely determined. The sum terminates on each module and commutes
with every S-homomorphism. Forgetting v consequently gives exact
equivalences

    fd S^+ = fd S^± = fd S.                                 (3)

No claim that the two inverse relations are equivalent as abstract
algebraic relations is made. Their augmentation-adic completions agree
by formal elimination of v, and both completions agree with that of S.

Define A^+ on vertices 1,2,3,4 with e_i,x_i,y_i,v_i:i->i+1 for
i=1,2,3. Impose

    e_i a_(i+1)-a_i e_(i+1)=0,        a=x,y,v, i=1,2,
    v_i e_(i+1)-y_i e_(i+1)-y_i v_(i+1)=0,       i=1,2,       (4)

and the two cubic relations of S across the three successive steps.
Let A^± be its quotient imposing

    v_i y_(i+1)-y_i v_(i+1)=0,                 i=1,2.          (5)

Both are finite-dimensional because their quivers are acyclic. The
following statements apply to either algebra, denoted A. Let B have
dimension (1,1,1,1), with e_i=1 and x_i=y_i=v_i=0.

The locus of modules where all three e_i are invertible is exactly
Filt_A(B). Indeed, identify the four vertex spaces using the e_i.
The commutation relations identify the three x-actions, the three
y-actions and the three v-actions. The remaining relations are the
presentation of S^+ or S^±. Equation (3) says that every such module
has a filtration by the augmentation simple, corresponding to B.
The converse follows because invertibility of each e_i is preserved
under extensions. Thus Filt_A(B) is a wide category with open membership
in every dimension vector.

It has no finite projective generator and no finite injective cogenerator.
Every fixed finite collection of objects is annihilated by some common
power S_+^r. Its finite sums, quotients and submodules have that same
bound, whereas the modules S/S_+^n have unbounded nilpotence length.
Consequently Filt_A(B) is not functorially finite. This construction
preserves the infinite augmentation category while introducing an
inhomogeneous generator relation. It does not itself produce a
bicompact pair or establish that the earlier obstruction has no extension.

## Hom from the augmentation brick is determined at the first step

For an A-module Y, a map B->Y is determined by its vector w in Y_1.
Its subsequent components are w e_1, w e_1 e_2 and w e_1 e_2 e_3.
The commutation relations in (4) show that all required positive-arrow
equations follow from the first three. Hence, naturally in Y,

    Hom_A(B,Y)=ker(Y_1 --(x_1,y_1,v_1)--> Y_2^3).             (6)

This is a Hom statement; it does not say that Ext or the module category
is determined by those two vertices.

Let C be the corner on vertices 1,2,3, let E be restriction, and put
B_C=E(B). If D is supported on vertices 1,2, then

    Hom_A(D,Y)=Hom_C(D,EY),
    Hom_A(B,Y)=Hom_C(B_C,EY).                                (7)

The first equality follows by checking the arrow equations: maps from D
also impose equations at arrows 2->3, but none involving vertex 4.
The second follows from (6). We inflate D to C with zero third component
in the first expression on the right.

Suppose {B} union D is a finite semibrick, with every member of D
supported on vertices 1,2. Then {B_C} union D is a C-semibrick, by (7)
in both directions. Its perpendicular satisfies

    ({B} union D)^perp = E^(-1)(({B_C} union D)^perp).         (8)

The dual of Claim 129 reflects bicompactness through this inverse image
of a torsion-free class. Therefore, if T_A(B union D) were bicompact,
T_C(B_C union D) would be bicompact with B_C a canonical lower label.

But B_C is not open. Its three-vertex corner has only relations (4)--(5)
within those vertices, and the modules

    e_1=e_2=1, x_1=x_2=t, y_1=y_2=v_1=v_2=0               (9)

form an affine-line family of pairwise nonisomorphic thin bricks.
At t=0 this is B_C. The preimage of its orbit under this family is
the single point {0}, which is not open. This contradicts the open-orbit
property of every canonical label of a bicompact class, Claim 99.

We have proved, without a dimension bound on D:

> No lower canonical boundary containing B can have all of its other
> labels supported on the first two vertices.

For example, the projective at vertex 1 of the quotient on vertices 1,2,
inflated to A, is a brick P_[1,2] Hom-orthogonal to B in both directions.
Thus {B,P_[1,2]} is a canonical lower semibrick of a compact torsion
class, but that class is not cocompact. This closes that completion by
(8), without relying on the exploratory Ext calculations.

## Ordinary simple partners cannot complete B either

Only S_2 and S_3 among the ordinary simples can belong to a semibrick
with B: B has a quotient S_1 and a submodule S_4. Let Z be any subset
of {2,3}, delete those vertices, and write E_Z for restriction to the
remaining corner C_Z. The endpoints 1 and 4 remain. The intermediate
extension of B_Z=E_Z(B) is B: every nonzero submodule of B meets
vertex 4, and every nonzero quotient meets vertex 1.

The lower-boundary argument of Claim 129 uses only compactness on that
side and therefore gives

    T_A(B union {S_i:i in Z}) = E_Z^(-1)(T_(C_Z)(B_Z)).      (10)

Explicitly, the inverse-image torsion class is generated by L(B_Z)
and the modules killed by E_Z. The counit L(B_Z)->B is surjective
because B has no quotient killed by E_Z, and its kernel is killed by
E_Z. Thus these generators lie in the left side of (10). The opposite
inclusion follows by restriction. No cocompactness is assumed for (10).

Thus bicompactness of the left side would imply bicompactness of the
singleton-generated torsion class on the right.

Here is a further restriction which rules out the latter. Let j be the
second remaining vertex, and let K be the corner of C_Z on vertices
1,j. It is the path algebra of a multiple-arrow Kronecker quiver:
with only those two vertices there are no composable nonidentity arrows.
Let R be restriction from C_Z to K, and put B_K=R(B_Z).
We claim that

    Hom_(C_Z)(B_Z,Y)=Hom_K(B_K,RY).                          (11)

Choose the e-path from 1 to j as one element of a basis of its path
space. Every other basis vector can be chosen in the augmentation
kernel, the span of paths containing at least one of x,y,v. A map from
B_K is a vector at vertex 1 killed by these positive paths; its value
at j is determined by the e-path. These data extend uniquely along the
later e-paths. To check a later positive path p, commute the preceding
e-arrows past the first positive letter of p. The resulting total path
factors through a positive path from 1 to j. Its value on the starting
vector is zero. This proves all positive-path equations and hence (11).
All equalities used hold in the quotient A by (4).

Consequently B_Z^perp=R^(-1)(B_K^perp). The torsion-free inverse-image
reflection of Claim 129 implies that T_K(B_K) would be bicompact.

There are at least two arrows in K. In fact the e-path and the path
with one x and the remaining letters e are linearly independent.
To verify this without an algebra-dimension computation, represent A
with C^2 at every vertex, all e_i=I, all x_i equal to one nonzero
square-zero matrix N, and y_i=v_i=0. This satisfies (4)--(5) and both
cubic relations. The two paths act as I and N and are independent.

In this Kronecker algebra the thin brick B_K, with only its e-path
arrow nonzero, is not open: assign the independent x-path arrow a
scalar parameter while keeping the e-path arrow equal to one. Distinct
parameters give nonisomorphic bricks. Since {B_K} is the canonical
lower semibrick of T_K(B_K), Claim 99 again contradicts bicompactness.
Thus none of the four choices of Z gives a bicompact completion in (10).

This argument also explains why deleting an ordinary simple cannot be
treated as an arbitrary quotient operation on B: we used intermediate
extension and the precise corner boundary formula.

## The truncated-projective completion is also excluded

Let P_1 be the indecomposable projective of A at vertex 1 and set

    D_*=P_1/(P_1 e_4 A),        T_*=T_A(B direct-sum D_*).    (12)

Here e_4 denotes the vertex idempotent, not one of the arrows e_i.
The module D_* is the projective of the quotient on vertices 1,2,3,
inflated to A. Its endomorphisms are scalar because it is generated
by its one-dimensional first component. A map D_*->B is zero:
the equation at the last e-arrow forces its third component to vanish,
and the earlier e-equations then force the preceding components to
vanish. A map B->D_* is zero because D_* has a nonzero first x-arrow,
whereas B has zero x-arrow. Hence {B,D_*} is a semibrick and is the
canonical lower semibrick of the compact class T_*.

This T_* is not functorially finite. If it were, its canonical wide
category Filt(B,D_*) would be equivalent to mod H for a finite-dimensional
algebra H. Its Serre subcategory with sole simple B would then have a
finite projective generator, contradicting the unbounded augmentation
nilpotence proved above. The finite algebra model for a left-finite
wide category is Asai, *Semibricks*, arXiv:1610.05860v5, source lines
274--287 and the subsection beginning at line 1971. Those passages were
checked directly. This argument does not assume that every subset of a
left-finite semibrick is left finite; that distinct assertion is false,
as the same source states at lines 754--755.

For (12), the cocompactness question is whether

    F_*={Y:Hom_A(B,Y)=Hom_A(D_*,Y)=0}

is generated as a torsion-free class by a finite module. The following
argument proves that it is not, for both A^+ and A^±. It allows arbitrary
dimensions of a proposed finite generator.

### Reduction to three vertices

Let C be the corner on vertices 1,2,4, with restriction E. In this
subsection retain these vertex names; S_2 is its middle simple. Write
B_C=E(B) and D_C=E(D_*). All paths from 1 to 4 factor through vertex 2.
The Hom formulas are

    Hom_A(B,Y) = Hom_C(B_C,EY),
    Hom_A(D_*,Y) = Hom_C(D_C,EY).                           (13)

The first is (6). The second follows because either side is the
subspace of Y_1 killed by every path from 1 to 4. Indeed D_* is the
quotient of P_1 obtained by killing its fourth component. Thus

    F_*=E^(-1)((B_C direct-sum D_C)^perp).                   (14)

The pair {B_C,D_C} is a semibrick: D_C is the projective on vertices
1,2, and the first-positive-arrow and last-path tests above still
give Hom-orthogonality. The dual of Claim 129 implies that bicompactness
of T_* would give a bicompact class T_C(B_C,D_C).

Put

    a=dim e_1 C e_2, p=dim e_1 C e_4, q=dim e_2 C e_4,
    I=D(C e_4),

where D is vector-space duality. Thus I is the last indecomposable
injective right C-module, of dimension (p,q,1). The finite inputs needed
below are as follows.

| Algebra | dim A | a | p | q | top I | r=ap-q |
| --- | ---: | ---: | ---: | ---: | --- | ---: |
| A^+ | 71 | 4 | 31 | 12 | S_1^31 | 112 |
| A^± | 64 | 4 | 26 | 11 | S_1^26 | 93 |

These data are checked over Q by the
[closed QPA verification](../../../results/brick-semibrick-bicompact/localized-sklyanin-boundary.md).
Restriction of the last injective of A gives I, since both are the
duals of the corresponding path spaces ending at vertex 4. The checked
top of that A-injective is S_1^p, which implies the displayed top in C:
every path from vertex 1 to a retained vertex belongs to C. Exact
rational computations of these finite path spaces and arrow maps
commute with base change to C. No positive-characteristic conclusion
is inferred from this computation.

Both I and S_2 are bricks and

    Hom_C(I,S_2)=Hom_C(S_2,I)=0,
    dim Ext_C^1(I,S_2)=r.                                  (15)

The first Hom vanishes because I is generated at vertex 1; the second
because its socle is S_4. Its projective cover is P_1^p. The kernel
has zero first component and middle component of dimension ap-q, all
of which is in its top. Applying Hom(-,S_2) gives the Ext formula.

We shall also use

    Hom_C(B_C,S_2)=0,  dim Ext_C^1(B_C,S_2)=3,
    dim Hom_C(B_C,I)=1,  Ext_C^1(B_C,I)=0.                  (16)

The first two facts follow from the first component of B_C and its
four first arrows: the kernel of P_1->B_C has zero first component
and a three-dimensional middle component. Possible generators at
vertex 4 cannot contribute to Ext(-,S_2). The last two facts follow
from injectivity and Hom(-,I)=D((-)_4).

### The shape forced on every upper label

Assume T_C(B_C,D_C) is bicompact, and let U be any canonical upper
brick. Cross-boundary Hom and Ext vanish by Claim 4. Since

    0 -> P_4^p -> P_1 -> D_C -> 0,

is a projective resolution, Hom(D_C,U)=Ext^1(D_C,U)=0 says that the
combined path map

    U_1 -> U_4^p

is an isomorphism. Set w=dim U_4. The canonical evaluation U->I^w is
therefore an isomorphism at vertices 1 and 4. Since I is generated at
vertex 1, evaluation is surjective at vertex 2 as well. Its kernel is
supported only at that middle vertex. Consequently, for some s>=0,

    0 -> S_2^s -> U -> I^w -> 0.                            (17)

Apply Hom(B_C,-). By (16) and cross-boundary Hom--Ext vanishing, the
connecting map

    C^w -> C^(3s)

is an isomorphism. Hence w=3s.

There must be at least one upper label with s>0. Indeed S_2 lies in
(B_C,D_C)^perp. If Hom(S_2,U)=0 for every upper label, the same would
hold for the torsion-free class they generate: the condition is closed
under submodules and extensions. This is impossible because that class
contains S_2 itself. In (17), every map from S_2 factors through the
kernel, since Hom(S_2,I)=0. Thus Hom(S_2,U) has dimension s.

### Such an upper label cannot have an open orbit

Fix s>0 and w=3s. All extension classes in (17) form the affine space

    Ext_C^1(I^w,S_2^s), of dimension rws=3rs^2.             (18)

Choose a linear section from this Ext space to the vector space of
arrow-matrix extension cocycles. The resulting block matrices give
an algebraic family of C-modules on a fixed dimension vector, with
one representative for each class in (18).

In every middle term, the submodule S_2^s in (17) is intrinsic: it is
the entire S_2-isotypic part of the socle, because Hom(S_2,I)=0.
Therefore an isomorphism between two middle terms induces automorphisms
of S_2^s and I^w. The parameters giving a fixed middle-term isomorphism
class are exactly an orbit of

    GL_s(C) times GL_w(C)

on (18). Such an orbit has dimension at most s^2+w^2=10s^2. For the
two algebras in the table, (18) has dimension 336s^2 and 279s^2,
respectively, both strictly larger than 10s^2. Hence the inverse image
of any module orbit in this affine parameter space cannot be a
nonempty open set.

If the orbit of the proposed upper label U were open in its reduced
C-representation variety, its inverse image under this algebraic
family would be a nonempty open set. This contradiction rules out
an open orbit for U. Claim 99, however, requires every canonical upper
label of a bicompact class to have an open orbit. Thus T_C(B_C,D_C),
and hence T_*, is not bicompact.

This dimension argument uses actual algebraic families. It does not
infer non-openness merely from a nonzero self-Ext space; that inference
would be invalid in the present setting.

## Canonical implications

The localization encodings preserve an infinite open augmentation wide
category. For both choices of inverse relations, all completions using
only ordinary simple partners, all completions with every partner
supported on vertices 1,2, and the specific truncated-projective
completion (12) are excluded in all dimensions. These applications of
Claims 4, 99 and 129 do not exclude every other completion retaining B,
or every bicompact class of either finite algebra.

Only the finite table in the last exclusion uses computation. The
exploratory Ext values and prior translate diagnostics remain in scratch
and are not proof evidence here. No full conjecture is resolved; the
eight-node campaign remains active.
