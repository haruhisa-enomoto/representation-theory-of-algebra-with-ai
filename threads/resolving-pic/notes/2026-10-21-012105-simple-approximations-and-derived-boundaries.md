# Two boundaries for the exact-K0 counting approach

Date: 2026-10-21T01:21:05+09:00
Agent: /root/tensor_goodness; integrated by /root
Status: proved/agent; not independently audited or owner-checked.
These are hand arguments, with no computational search or QPA dependency.
They do not refute resolving PIC.

The [Hom-pairing theorem](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md) gives, for a complete hereditary pair
(C,V) with core add T over an Artin algebra A,

    rank K_0(C)=rank K_0(V)=(s(A)+|T|)/2.

The next proposed step was to obtain an upper bound from simple
approximations or from the derived inclusion. The two arguments below
identify precise limitations of those approaches.

## Minimal simple precovers need not span K0

Let k be any field. Work with representations of the quiver

    1 -> 2 <- 3.

Equivalently, take modules over its split hereditary path algebra, with
the convention identifying left modules with the displayed
representations. Denote the indecomposable projectives by

    P_1=(k --1--> k <--0-- 0),
    P_2=(0 --0--> k <--0-- 0),
    P_3=(0 --0--> k <--1-- k),

and put

    M=(k --1--> k <--1-- k).

Let C be the full category of representations for which both arrow maps
are injective. Then

    C=add(P_1 direct-sum P_2 direct-sum P_3 direct-sum M).         (1)

To see this directly, identify a representation in C with two subspaces
U,W of its middle vector space V. Choose complements in U, W and V to
decompose

    V=(U intersect W) direct-sum U' direct-sum W' direct-sum V'.

The four summands give copies of M, P_1, P_3 and P_2 respectively.
This works over every field.

The category C contains all projectives. It is closed under extensions:
in a short exact sequence of representations whose end terms have an
injective specified arrow, the corresponding middle arrow is injective,
by the elementary kernel argument for a commutative diagram of short
exact sequences. It is also closed under subrepresentations, hence
under kernels of epimorphisms between its objects. Thus C is resolving.
By (1), it is contravariantly finite: a finite additive generator gives
a right approximation by evaluation of a finite basis of morphisms.

Let S_1,S_2,S_3 be the vertex simples. Their minimal right C-precovers
are

    M -> S_1,          P_2=S_2 -> S_2,          M -> S_3.          (2)

For the first map, every map P_a->S_1 lifts through the epimorphism
M->S_1 by projectivity, and Hom(M,S_1)=k is spanned by that map.
The decomposition (1) therefore proves the right-approximation
property for every object of C. Since End(M)=k, the map is right
minimal. The third map is treated in exactly the same way, and the
middle map is an identity.

These are also special precovers. Their respective kernels are
P_3, zero and P_1. To check the required perpendicularity, use the
projective resolution

    0 -> P_2 -> P_1 direct-sum P_3 -> M -> 0,                    (3)

where the injection at vertex 2 is z |-> (z,-z), and the
epimorphism at that vertex is (x,y) |-> x+y. Applying Hom(-,P_1)
or Hom(-,P_3) shows that Ext^1(M,P_1)=Ext^1(M,P_3)=0: the
restriction map from the corresponding identity endomorphism is
surjective onto Hom(P_2,P_a)=k. The algebra is hereditary, and
the other first arguments in (1) are projective.

Since all objects have finite projective dimension, projective
resolutions give

    K_0(C) ~= K_0(proj A) ~= Z^3,

with basis [P_1],[P_2],[P_3]. One can also prove this here without
invoking a resolution theorem: these projective classes are
independent in G_0(A), and (1) and (3) show that they generate
K_0(C).

The only additional displayed class satisfies

    [M]=[P_1]+[P_3]-[P_2].

Consequently the classes of the three minimal simple precovers in
(2) span only the rank-two subgroup

    Z[M]+Z[P_2] proper-subset K_0(C).                            (4)

Thus the p minimal simple-precover classes need not span K_0(C),
even rationally, even for finite C over a hereditary algebra.

This example also isolates the summand issue in bounded extension
generation. Equation (3) says that P_1 direct-sum P_3 has a
two-step filtration with factors P_2 and M. Hence C is obtained
by taking summands of extensions of at most two terms from
add(M direct-sum P_2). Splitting this extension produces the
separate classes [P_1] and [P_3], which cannot be recovered from
the two original classes alone. An argument that suppresses the
summand operation therefore loses a rank in this explicit example.

For clarity, PIC itself holds here. Applying Hom(-,-) to (3)
gives

    Ext^1(M,P_2)=k,
    Ext^1(M,P_1)=Ext^1(M,P_3)=Ext^1(M,M)=0.

For the final vanishing, restriction from Hom(P_1 direct-sum P_3,M)
onto Hom(P_2,M)=k is surjective. Hence the relative injective core
of C is

    add(P_1 direct-sum P_3 direct-sum M),

which has exactly three indecomposable summands.

## Right admissibility of the derived inclusion is already a finite-resolution hypothesis

Let now A be any Artin algebra and C any resolving full subcategory
of mod A. The inherited exact structure gives a fully faithful
triangle functor

    F : D^b(C) -> D^b(mod A).                                   (5)

One way to justify full faithfulness is to use ambient projective
resolutions. Their terms and syzygies lie in C, so all higher Ext
groups between objects of C computed in C agree with the ambient
ones. The same holds for degree zero and negative derived
morphism groups. Bounded complexes are generated from their terms
by finitely many triangles, which extends these identifications
to all derived morphisms.

Write E for the essential image. Since C contains proj A, E
contains all perfect complexes. In particular its right orthogonal
inside D^b(mod A) is zero:

    E^perp=0.                                                   (6)

Indeed, if X is in E^perp, then Hom(A,X[n])=0 for every integer n.
These groups detect the cohomology of X, so X=0.

It follows that E can be right admissible only when

    E=D^b(mod A).                                               (7)

Here right admissibility means that the inclusion E->D^b(mod A)
has a right adjoint. Its counit supplies for every X a triangle
with first term in E and third term in E^perp. Equation (6)
forces that third term to vanish.

Condition (7) is equivalent to every finite A-module having a
finite C-resolution. The forward implication can be seen directly.
Represent a stalk module by a bounded complex of objects of C.
If the complex has a nonzero term in positive degree, start at
the highest such degree. Exactness there and the resolving
property replace the last two terms by the kernel of an
epimorphism between objects of C. Iterating removes all positive
degrees and leaves a finite C-resolution of the module.
The reverse implication is immediate for stalk modules, which
generate the bounded derived category.

Under this condition the resolution equivalence gives
K_0(C)~=G_0(A); in the complete-pair setting, counting then follows
from the Hom-pairing rank formula. But approximation finiteness
alone does not give right admissibility. The elementary case
C=proj A is already a counterexample whenever A has infinite
global dimension, for example A=k[epsilon]/(epsilon^2).

Thus a proof using a right adjoint to (5) would be imposing a
finite-resolution condition that is absent from the general
counting problem. Merely knowing full faithfulness and zero
right orthogonal does not justify that adjoint or a K0 rank
inequality.

## What remains open

Neither boundary supplies a count inequality. The first rules
out reading a p-generator assertion directly from simple
approximations and bounded extension generation. The second
shows that right admissibility of the derived inclusion would
already put the pair into a finite-resolution case.

The possibility of a different numerical construction from
finite approximation data, or additional control of the kernel
of K_0(C)->G_0(A), remains open. The Hom-pairing formula still
turns the desired rank bound into an equivalent-strength
counting assertion.

## Canonical implications

The hereditary A_3 example rules out generation of exact K_0 by the
classes of minimal simple precovers, even for finite resolving categories.
Right admissibility of the derived inclusion is equivalent to the
finite-resolution situation and is not supplied by contravariant finiteness.
These are boundaries for the use of the exact-rank formula, not counting
counterexamples or an additional rank inequality.
