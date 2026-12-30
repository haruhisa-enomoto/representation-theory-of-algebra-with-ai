# An original first syzygy splits in every finite full enlargement

Date: 2026-10-24T04:23:01+09:00
Agent: /root/field_reductions (proof); /root (candidate and record)
Candidate provenance: /root proposed the one-point extension of the
Kronecker algebra by its rational regular block of length two.
Status: proved/agent, without independent audit or owner check.

## The algebra and the conclusion

Let k be any finite field. Let H be the Kronecker path algebra, with
representations of the quiver 1 --a,b--> 2, and let

    R_2=(T,T; a=1,b=t),       T=k[t]/(t^2).

Let A=H[R_2] be the one-point extension adding a source c whose
indecomposable projective P_c has radical R_2. Explicitly, A has quiver

    c --u,v--> 1 --a,b--> 2

and relations

    ub=va,       vb=0.

Paths in these displayed relations are read from left to right. We work
with representations having arrow maps in the displayed direction.
This convention specifies the algebra independently of conventions for
left multiplication of paths. The basis of nonzero path classes consists
of three vertex identities, four arrows, and ua,va, so dim A=9.

Write P_0 for the simple projective at vertex 2 and P_1 for the old
projective at vertex 1. Their dimensions on (c,1,2) are (0,0,1) and
(0,1,2), while P_c has dimension (1,2,2). If S_c is the new simple, then

    Omega_A S_c=R_2,
    0 -> P_0^2 -> P_1^2 -> P_c -> S_c -> 0          (1)

is its minimal projective resolution. In the map P_1^2->R_2, the two
vertex-1 generators map to 1 and t. Its kernel is generated at vertex 2
by b in the first copy minus a in the second, and b in the second copy.
Thus R_2 has projective dimension one, S_c has projective dimension two,
and gldim A=2. The other two simples have projective dimensions one and
zero. The endomorphism ring of R_2 is T, so R_2 is indecomposable.

For N>=5, let C_N be the full additive subcategory on all indecomposable
A-modules of total k-dimension at most N, with finite additive generator
M_N. Put

    Gamma_N=End_A(M_N)^op,
    Lambda_N=gr_rad Gamma_N,
    B_N=e Lambda_N e,
    X#=e Lambda_N epsilon_X,

where e selects P_0,P_1,P_c. The cap contains all projectives and all
injectives: the indecomposable injective dimensions are 1,3,5.

For every N>=5, R_2# splits as a direct sum of two graded shifts of the
same regular simple supported on vertices 1 and 2. The shifts differ by
at least two. This is therefore a failure of indecomposable-label
preservation on the original simple-syzygy list itself, for every full cap
large enough to contain all projectives.

The proof below includes all new-vertex indecomposables. It does not
assume that the old Kronecker radical depths survive the extension. The
algebra B_N remains directed, and gldim B_N<=2. Thus this result does not
obstruct finite global dimension of the corner, or Claim 75's more flexible
use of decomposed sharp objects and different target resolutions.

In fact the same splitting holds over any field for every finite full
additive subcategory containing A and R_2. In that generality the two
shifts differ by at least one; including R_1 forces a difference of at
least two. This stronger consequence is proved after the cap calculation.

## A radical identity that includes every new-vertex module

Let i_a,i_b:P_0->P_1 send the generator at vertex 2 to the basis vectors
a,b of rad P_1. Set

    g=(i_a,i_b):P_0 -> P_1 direct_sum P_1.

This is a left almost split map in the full category mod A. Here is a
direct proof which does not classify the new-vertex indecomposables.

For any representation X, the quotient space

    X_2/(aX_1+bX_1)

defines an A-module quotient consisting of copies of P_0. There are no
other arrows entering vertex 2. Since P_0 is projective, this quotient
splits. Consequently, if X is indecomposable and X is not P_0, then

    X_2=aX_1+bX_1.                                  (2)

A map P_0->X is specified by a vector in X_2. By (2), it is a sum of
maps obtained by precomposing P_1->X with i_a and i_b. For X=P_0 the
radical Hom space is zero. The same factorization holds for arbitrary
radical maps P_0->X by decomposing X into indecomposables. Thus

    rad(P_0,X)=Hom(P_1,X)i_a+Hom(P_1,X)i_b.

The two maps i_a,i_b are radical and g is not a split monomorphism,
since Hom_A(P_1,P_0)=0. This proves the asserted left almost split
property. In particular it remains valid inside every C_N under
consideration. Equation (2) applies to modules with any dimension at c;
no restriction on such modules was made.

Write J for the intrinsic categorical radical of C_N. The preceding
factorization implies, for every integer r>=0 and every Y in C_N,

    J^(r+1)(P_0,Y)
      =J^r(P_1,Y)i_a+J^r(P_1,Y)i_b.                 (3)

Here J^0 means Hom. In a composite of r+1
radical maps starting at P_0, factor its first map through g. The
remaining r radical maps, composed with an arbitrary map out of P_1,
belong to J^r(P_1,Y), since a power of the radical is an ideal. This
gives one inclusion. The other follows because i_a and i_b are radical.
Taking sums gives equality. Hence (3) also includes any factorizations
through new-vertex modules in C_N.

## The two filtrations on the regular syzygy

Identify both

    Hom_A(P_1,R_2)=T,       Hom_A(P_0,R_2)=T.

The parameter in the first Hom is the image of the vertex-1 generator;
the parameter in the second is the image of the vertex-2 generator.
Precomposition with i_a is the identity between these copies of T, and
precomposition with i_b is multiplication by t. Set

    F^r=J^r(P_1,R_2),       G^r=J^r(P_0,R_2),

viewed as subspaces of T. Each F^r is invariant under postcomposition
by End_A(R_2)=T. Hence F^r is an ideal of T. Applying (3) gives the
exact identity

    G^(r+1)=F^r+tF^r=F^r       for every r>=0.       (4)

The finite category C_N has nilpotent radical. The only ideals of T are
T, kt and 0. Consequently there are finite integers d_0,d_1 such that

    F^r=T       for 0<=r<=d_0,
    F^r=kt      for d_0<r<=d_1,
    F^r=0       for r>d_1.                         (5)

The middle range is nonempty, as follows from the next observation.

Let R_1=(k,k; a=1,b=0). Both R_1 and R_2 are in C_N. The nonzero
endomorphism t:R_2->R_2 factors as the canonical quotient R_2->R_1
followed by the canonical embedding R_1->R_2. Both maps are radical, so

    t in J^2(R_2,R_2),       tF^r subset F^(r+2).

In particular

    d_1>=d_0+2.                                    (6)

We do not need the exact values of d_0,d_1. New-vertex factorizations
may change them. Identities (4)-(6) hold for their actual intrinsic
values in the full cap.

## The projective corner action and the splitting

The maps i_a,i_b have radical depth exactly one in C_N. Indeed every
non-retraction to the indecomposable projective P_1 has image in
rad P_1=P_0^2. For an indecomposable X other than P_0, any map X->P_0
is zero: a nonzero map onto the simple projective would split and force
X=P_0. Since End(P_0)=k, no nonzero map P_0->P_1 is a composite of
two radical maps. Thus

    J(P_0,P_1)=k i_a+k i_b,       J^2(P_0,P_1)=0.

The old projective corner of B_N is therefore the Kronecker algebra
with its two arrows in degree one. Moreover

    Hom_A(P_c,R_2)=(R_2)_c=0,

so R_2# has no component at c. Every additional arrow or relation of
B_N involving c consequently acts trivially on this module.

By (4)-(5), the vertex-1 part of R_2# has one basis vector in degree
d_0 and one in degree d_1. Its vertex-2 part has the corresponding
basis vectors in degrees d_0+1 and d_1+1. Precomposition with i_a
identifies the corresponding associated graded pieces by (4), so the
arrow a acts invertibly between these two vertex spaces.

The arrow b acts by zero. To see this in every homogeneous degree,
take v in F^r. Its precomposition with i_b has parameter tv. By (6)
and its ideal-level proof,

    tv in F^(r+2)=G^(r+3).

Its class in G^(r+1)/G^(r+2), where the degree-one action of b is
defined, is therefore zero.

Let E be the B_N-module supported on vertices 1,2 with one-dimensional
spaces, a=1 and b=0, graded in degrees 0 and 1. If <d> increases every
degree by d, we obtain the graded decomposition

    R_2# = E<d_0> direct_sum E<d_1>,
    d_1-d_0>=2.                                    (7)

This proves splitting for every N>=5 without bounding or enumerating
new-vertex indecomposables. It also proves failure of the endomorphism
comparison on this selected syzygy: its source has dimension two and
its target End_B_N(R_2#) has dimension four. Among degree-zero maps the
dimensions are one and two. No assertion about faithfulness on all
other source labels is needed.

## No finite enlargement preserves this syzygy label

Now let k be an arbitrary field, and let C=add M be any finite full
additive subcategory containing A and R_2. Form Gamma, Lambda, e and B
as above. All arguments through (4) remain valid. In particular, g is a
left almost split map already in mod A, and its middle term belongs to C;
its factorization property does not require image closure or a dimension
cap. The radical of the finite-dimensional algebra End_A(M) is nilpotent.

Even when R_1 is absent from C, multiplication by t is a noninvertible
endomorphism of the indecomposable R_2, so

    t in J(R_2,R_2),       tF^r subset F^(r+1).

Thus (5) holds with d_1>=d_0+1. Equation (4) still proves that a acts
invertibly on the sharp module. To compute b, the weaker containment
already suffices:

    tv in F^(r+1)=G^(r+2),

so the degree-one action again vanishes. Hence

    R_2# = E<d_0> direct_sum E<d_1>,
    d_1-d_0>=1,

for every such finite full category. The source endomorphism comparison
again has dimension two, while its target has dimension four. Therefore
no finite enlargement containing this original first syzygy can make
the radical-corner functor fully faithful on its endomorphism block or
preserve its indecomposability. Adding arbitrary generator-cogenerator or
approximation summands cannot repair this particular label under this
construction. Including R_1 recovers the stronger separation in (7).

## The remaining scope of the obstruction

All projective Hom blocks of B_N have the same total dimensions as those
of A. Their support is directed: besides diagonal copies of k, only
Hom(P_0,P_1), Hom(P_1,P_c) and Hom(P_0,P_c) can be nonzero. Associated
grading cannot create a new Peirce block. Thus B_N is a split directed
algebra on three vertices, so it has global dimension at most two and
Cartan determinant one.

The counterexample is therefore to preservation of original
indecomposable syzygy labels by a finite full enlargement. In this example R_2 is
not an unrelated regular object added to the family: it is precisely
Omega_A S_c. A stronger transport construction requiring this label to
remain indecomposable cannot be achieved by taking a larger finite full
category in this radical-corner construction. The flexible finite criterion
in Claim 75 can still decompose R_2#, form actual B_N-syzygies, or select
different objects. This calculation supplies no obstruction to those alternatives
or to CDC itself.

## Canonical implications

No universal finite full enlargement can preserve the original indecomposable
simple-syzygy labels in this radical-corner construction, over any field.
The obstruction applies already to an endomorphism block on the necessary
source probe list, not merely to extraneous modules in a full cap. The
conditional Hom and tau transport criteria remain valid where satisfied,
but cannot be imposed on all original syzygy labels in a universal proof.
The decomposition-aware finite criterion and new target resolutions remain
available. No computation or data output is used.
