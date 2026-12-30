# A cubic augmentation example and its first completion

Date: 2026-09-08T22:24:11+09:00
Agent: codex
Status: proved/agent

## Scope and correction to the quadratic examples

Claim 116 excludes every bicompact completion of the augmentation brick
in the 14-dimensional algebra of Claim 101, as well as in the Sklyanin
algebra of Claim 108. For Claim 101 the connected quadratic algebra is

    k<x,y>/(x^2,y^2).

The element x+y is not nilpotent: in every positive power its surviving
terms are the two distinct alternating words. Thus the hypothesis of
Claim 116 holds in every characteristic. The former assertion that
arbitrary additional labels might repair this particular example is no
longer open. No completion retaining its B on either canonical boundary
exists.

The construction below changes the graded algebra to one with cubic
relations, all of whose linear forms are nilpotent. It gives a new open
brick with an infinite homogeneous extension category. Its most immediate
completion again fails, by an explicit affine ten-parameter family of
upper labels. Completions with other labels have not been excluded.
None of the four full campaign conjectures is resolved here.

## An infinite cubic algebra with nilpotent linear forms

Over any field k, put

    S=k<x,y>/(x^3, y^3,
               x^2 y+x y x+y x^2,
               x y^2+y x y+y^2 x).                         (1)

The generators have degree one. Direct expansion gives
(a x+b y)^3=0 for every a,b in k, in every characteristic.
Nevertheless, S is infinite-dimensional. Indeed, set

         [ 0  1  0 ]             [ 0  0  0 ]
    X =  [ 0  0  1 ],       Y =  [ 1  0  0 ].
         [ 0  0  0 ]             [ 0 -1  0 ]

For C=aX+bY one has

         [ ab   0   a^2 ]
    C^2= [  0   0     0 ],       C^3=0.
         [-b^2  0   -ab ]

The identity holds over k[a,b], so its four coefficients verify every
relation in (1), including over finite fields and in characteristics
two and three. On the other hand,

    XY=diag(1,-1,0).

Sending x to tX and y to tY defines S -> M_3(k[t]). Each (xy)^n has
nonzero image t^(2n) diag(1,(-1)^n,0). These homogeneous elements have
distinct degrees, so S is infinite-dimensional.

This argument does not assert that S is a nil algebra. In fact xy is
nonnilpotent. Nor does it assert that all finite-dimensional S-modules
are augmentation-nilpotent: X,Y themselves give a finite-dimensional
representation in which xy is not nilpotent.

## The 38-dimensional encoding

Let R=S[e], with e central of degree one. Use left representations and
composition-of-maps products. Let A be the four-degree Beilinson
truncation of R: its vertices are 1,2,3,4, with arrows e,x,y at each
consecutive stage. Impose the e-commutation relations on both pairs
of consecutive stages, and the four cubic relations (1) from 1 to 4.

The dimensions of S in degrees zero through three are 1,2,4,4. The
four degree-three relations are independent: they have disjoint
word supports. Consequently the dimensions of R in those degrees are
1,3,7,11, and

    dim A=4+3*3+2*7+11=38,       rad(A)^4=0.             (2)

Let B have dimension vector (1,1,1,1), all e-arrows identities and
all x,y-arrows zero. The e-arrows force every endomorphism to be a
single scalar, so B is a brick. In the open chart of its representation
variety where all e-arrows are nonzero, normalize them to one. The
commutation relations identify the x-arrows and the y-arrows; the
remaining scalar equations include x^3=y^3=0. Thus x=y=0 at every
field-valued point. This reduced open chart is precisely the orbit of B.
In particular B has an open orbit over every algebraically closed k.

Writing P_i=A epsilon_i, there is a minimal projective resolution

    0 -> P_4^4 -> P_2^2 --(x_1,y_1)--> P_1 -> B -> 0.   (3)

The image of the middle map has dimension vector (0,2,6,10), the
kernel of P_1 -> B. The domain has vector (0,2,6,14). There are no
quadratic S-relations, so the only kernel is the four-dimensional
cubic relation space at vertex 4. This verifies exactness and
minimality directly. Both differentials after applying Hom(-,B)
are zero, since their entries have positive x,y-degree. Hence

    dim Ext^1_A(B,B)=2,       dim Ext^2_A(B,B)=4.         (4)

## The homogeneous wide category has neither approximation property

The full subcategory where all e-arrows are invertible is equivalent
to finite-dimensional S-modules: use the e-arrows to identify the
four spaces, then retain the two common operators X,Y. Its kernels,
cokernels and extensions have the same property.

Under this equivalence, W=Filt_A(B) is exactly the category of
finite-dimensional S-modules on which the augmentation ideal S_+
acts nilpotently. A B-filtration proves one direction. Conversely,
the filtration by powers of S_+ has augmentation-semisimple quotients.

Every fixed object Q of W has (S_+)^l Q=0 for some l. All subobjects
and quotients in W of finite sums of Q satisfy the same bound. Since
S is generated in degree one and is infinite-dimensional, S_n is
nonzero for every n. The finite jets J_n=S/S_{>=n} therefore have
augmentation nilpotence index exactly n. No Q can be a finite
generator or a finite cogenerator of W.

There is also a direct approximation obstruction. A map P_1 -> J_n,
viewing J_n as an A-module in W, can send the first-vertex generator
to 1 in J_n. If P_1 -> Q with Q in W were a left W-approximation,
choose l annihilating Q and n>l. A factorization through Q would send
1 to an element killed by (S_+)^l; the designated element 1 of J_n
is not killed by that ideal. This is impossible. Thus P_1 has no left
W-approximation. Apply the same argument to S^op and dualize to see
that I_4 has no right W-approximation. Word reversal preserves (1),
so this is the same encoding. In particular W is not functorially
finite. These assertions are categorical; no computational search is
used.

## The first compact completion

The set {B,S_2,S_3} is a semibrick. Identity e-arrows force both
Hom directions between B and either interior simple to vanish. Put

    T_0=T_A(B,S_2,S_3),       F_0=T_0^perp.

This torsion class is compact. We prove it is not cocompact.

Because B surjects onto S_1, its right Hom perpendicular already
excludes S_1 from the socle. Consequently F_0 consists exactly of
modules cogenerated at vertex 4 and receiving no map from B. Duality
and vertex reversal identify F_0 with the torsion class

    T'={Y generated at vertex 1 : Hom_A(Y,B)=0}          (5)

over the reversed opposite algebra, which is isomorphic to A.
The intersection description in (5) is a torsion class, since both
conditions are preserved by quotients and extensions.

The projective P_1 has dimension vector (1,3,7,11). Its standard
map pi:P_1 -> B induces on vertex 4 the linear functional

    lambda:R_3 -> k,       coefficient of e^3.

For c in ker lambda define the socle line and quotient

    L_c=k(e^3+c),       N_c=P_1/L_c.                    (6)

Here dim ker lambda=10 and dim N_c=(1,3,7,10). Since the restriction
of lambda to L_c is nonzero, applying Hom(-,B) to

    0 -> L_c -> P_1 -> N_c -> 0

gives Hom(N_c,B)=Ext^1(N_c,B)=0: the middle map k -> k is an
isomorphism. Thus N_c belongs to T'.

## Every displayed quotient is a canonical lower label

We verify the boundary property, rather than just Hom orthogonality.
Every nonzero map f:Y -> N_c with Y in T' is surjective. Indeed Y
is generated at vertex 1, so a map with zero first component is zero;
a nonzero first component surjects onto the one-dimensional first
space of N_c, which generates N_c.

Let H=ker f and let G be the submodule of H generated by H_1. The
quotient Y/G belongs to T', is generated at vertex 1, has first
space k, and surjects onto N_c. It is therefore a quotient P_1/K
with K contained in L_c. This follows also by lifting the surjection
from P_1 and using dim Hom(P_1,N_c)=1. The line L_c admits only
K=0 or K=L_c. The first would give Y/G=P_1, contradicting
Hom(Y/G,B)=0. Hence Y/G=N_c and H=G is generated at vertex 1.
The long exact Hom sequence, together with Hom(Y,B)=0 and
Ext^1(N_c,B)=0, now gives Hom(H,B)=0. Thus H belongs to T'.
For the zero map the kernel is Y, so this proves N_c is in alpha(T').

For clarity, the cover-label conclusion can be checked directly.
Every proper submodule of N_c has zero first space, hence lies in
F'=(T')^perp. Consider a nonsplit extension

    0 -> F -> E -> N_c -> 0,       F in F'.

If t'(E) were nonzero, its map to N_c would be nonzero (its kernel
cannot contain a nonzero torsion submodule of F) and therefore epic.
The kernel belongs to T' by the preceding alpha argument and to F'
as a submodule of F, so it is zero. This splits the extension, a
contradiction. Thus E lies in F'. These are exactly the minimal
coextending conditions for F', equivalently the canonical lower-label
conditions for T', as used in Claims 2 and 4.

Any nonzero map N_c -> N_d is epic; since their dimension vectors
agree, it is an isomorphism. Composing with P_1 -> N_c and using
dim Hom(P_1,N_d)=1 shows L_c=L_d, hence c=d. End(N_c)=k follows
from generation by its one-dimensional first space. Thus the N_c
form an affine ten-parameter semibrick of canonical lower labels.

Duality gives an affine ten-parameter semibrick of canonical upper
labels for T_0, all of dimension vector (10,7,3,1). Over an
algebraically closed field this is infinite, so F_0 cannot be finitely
generated as a torsion-free class. Therefore T_0 is not cocompact.

## Canonical implications

Claim 116 closes both earlier quadratic augmentation constructions
for bicompact completions. The cubic algebra (1) supplies a different
open-brick example with all linear forms nilpotent and an unbounded
extension category. Its completion by the two interior simples is
closed by (6). Arbitrary other completions of this new B remain open.
The first-completion argument uses only the displayed projective
quotients and kernel test, and does not classify the other open bricks
of A. No data artifacts were produced.
