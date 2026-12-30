# Uniserial blocks of canonical heart simples have finite extension type

Date: 2026-09-08T11:58:04+09:00
Agent: codex
Status: proved/agent

## Theorem

Let T be a bicompact torsion class over a finite-dimensional algebra A
over an algebraically closed field k, and let H=T^perp*T[-1] be its
HRS heart. Let S be any subset of the simple objects of H. Suppose

    sum_(C in S) dim Ext^1_H(B,C) <= 1    for every B in S,
    sum_(B in S) dim Ext^1_H(B,C) <= 1    for every C in S.       (UC)

Then Filt_H(S) has only finitely many indecomposables. The sums include
self-extensions. There is no condition on extensions to simples outside
S. In particular:

1. If S consists entirely of shifted lower labels, or entirely of upper
   labels, its underlying ordinary wide category is functorially finite.
2. If (UC) holds for all the simples of H, then H has finite representation
   type and T is functorially finite.
3. More generally, if (UC) holds separately within each strongly connected
   component of the heart's Ext^1 quiver, then T is functorially finite.
   Arrows between different components are unrestricted in this assertion.

The theorem includes cycles crossing between the two kinds of heart
simples. It is a positive case of Asai's assertion, not its full scope.

## Conventions and ingredients

The simples of H are D[-1] for canonical lower labels D and U for
canonical upper labels U (Claim 2). Call these negative and positive,
respectively. For a simple B in degree zero or shifted by -1,
Ext^1_H(B,B) equals the self-Ext^1 of its underlying A-module.

For a finite semibrick S in any k-linear abelian category, its extension
closure is an abelian length category with simple objects S. We use
Eriksen's uniserial classification, audited in
[Claim 102's evidence](2026-09-08-114446-one-self-extension-direction-and-open-orbits.md).
Its precise source is Eivind Eriksen, *Iterated Extensions and Uniserial
Length Categories*, arXiv:1804.03405v2, `source/main.tex`, lines
484–493, 570–586, and 753–784. It gives the following facts:

- (UC) is equivalent to every indecomposable in Filt(S) being uniserial.
- An indecomposable's top-to-socle word follows a path in the Ext^1 quiver,
  and at most one indecomposable realizes a specified word.

All uses below concern this exact full extension category, so its Ext^1
agrees with the ambient heart's Ext^1. Direct summands remain inside
such a wide category, since they are images of idempotent endomorphisms.

We also use Claim 93's explicit lower-cover move. If a negative heart
simple Q has rigid underlying module, tilting at add(Q) produces the
HRS heart of a bicompact lower neighbor. It replaces Q by Q[1]; each
other old simple L is replaced by its universal extension

    0 -> Q^(dim Ext^1_H(L,Q)) -> L' -> L -> 0.                (1)

Here add(Q) has no self-extensions, so this is the ordinary vector-space
universal extension. All new simples are again modules or modules
shifted by -1. Formula (1) is valid even if H is not a length category.

The duality X |-> D(X)[-1] takes this situation to the HRS heart of
the dual bicompact torsion pair over A^op. It interchanges positive
and negative simples and reverses the Ext^1 quiver. Thus duality may
be used whenever the chosen cycle has only positive vertices.

## Induction on the number of selected simples

We prove the theorem for S by induction on its cardinality, uniformly
over all finite-dimensional algebras and their bicompact pairs. All
canonical simple sets are finite.

For one simple, (UC) gives self-Ext^1 dimension at most one. Its
underlying brick has an open orbit by Claim 100. Claim 102 shows that
its ordinary homogeneous extension category has finite representation
type. Shifting identifies this category with Filt_H(S), proving the
base case. The empty set is immediate.

Now assume the statement for smaller sets and suppose Filt_H(S) has
infinitely many indecomposables. By (UC), its finite Ext^1 quiver is
a disjoint union of oriented paths and cycles, with loops allowed.
A path gives only finitely many words. A loop is excluded by the
one-simple case. Therefore a cycle of length r>=2 has indecomposables
of unbounded length. Passing to this cycle's simple subset, call its
extension category C.

Unbounded lengths and taking subquotients show that every finite word
around this cycle occurs. Indeed one starting point has unbounded
lengths; radicals move the starting point to any other vertex, and
quotients give every shorter length. In particular every complete
period, repeated any number of times, is realized by an indecomposable.

After duality if necessary, choose a negative vertex Q on this cycle
and call its predecessor P. The only nonzero Ext^1 from a cycle simple
to Q is Ext^1_H(P,Q)=k. The absence of a loop at Q says its underlying
module is rigid. Take the bicompact lower-cover move at Q described
above. In the new heart H', the cycle simples other than P,Q remain
simple, and P is replaced by the nonsplit extension

    0 -> Q -> E -> P -> 0.                                  (2)

Let S' consist of E and these other r-2 cycle simples. Thus S' has
r-1 elements, all canonical simples in the new bicompact heart.

## Contraction preserves the unbounded uniserial category

Regard the objects of S' first as objects in the old heart H. The object
E is the uniserial of word P,Q and is a brick: the image of a nonzero
endomorphism could only be a subobject and quotient simultaneously,
and the two distinct simple factors exclude a proper such image.
Every other cycle simple has zero Hom to and from E, since it is
absent from E's composition factors. Hence S' is a semibrick in H
as well as a subset of simples in H'.

Its extension closures in H and H' coincide as full subcategories of
D^b(mod A). Both hearts contain S' and are closed under extensions,
and a triangle with all three terms in either heart is the corresponding
short exact sequence. Write C' for this common extension category.

The category C' is a full wide subcategory of C. Every indecomposable
of C' is indecomposable in C, because idempotent images belong to C'.
Its subobjects in C' are among its subobjects in C. Thus C' is uniserial.
The necessity direction of Eriksen's criterion gives (UC) for S' in
H': Ext^1 in C' and H' agree by extension closure.

Nevertheless C' has unbounded indecomposable lengths. Choose the
periodic words in C to start with P,Q. Group each occurrence of the
consecutive pair P,Q into the factor E from (2), and keep all other
cycle factors as single simples. This is a filtration by S'. The
object with n old periods has n(r-1) factors in C', and remains
indecomposable because its endomorphism ring has not changed.

This contradicts the induction hypothesis for S' in the bicompact
heart H'. Notice that the argument does not require E to retain the
sign of P or Q. It is a simple in an intermediate HRS heart, hence
has one of the two allowed signs; the induction covers both. This
is what permits a cycle crossing the two groups of heart simples.

The contradiction proves that every cycle is bounded. The path-and-word
classification then gives only finitely many indecomposables in
Filt_H(S), completing the induction.

## Consequences and gluing the components

For simples all on one side, Filt_H(S) is the corresponding ordinary
wide category, possibly shifted. Finite representation type makes it
add(G) for a finite direct sum G. Bases of Hom(G,X) and Hom(X,G)
give right and left approximations in mod A, proving consequence 1.

For consequence 2, take S to be all the simples of H and put
L=Filt_H(S), the Serre subcategory of finite-length objects. The
theorem gives a finite additive generator G of L. For any X in H,
the image rX of the evaluation map

    G^(dim Hom_H(G,X)) -> X

belongs to L and contains every L-subobject of X. If X/rX were
nonzero, bicompactness would supply a simple subobject of this quotient
(Claim 2). Its preimage would be an extension of rX by a simple,
hence an L-subobject strictly larger than rX. Therefore X=rX and
H=L. In particular H has finite representation type.

The HRS t-structure is bounded, so H thickly generates D^b(mod A).
Since H is a length category, its simples do so as well. The canonical
simple-minded criterion of Claim 4 now gives functorial finiteness
of T. This proves consequence 2.

For consequence 3, each component's Serre category is uniserial and has
finite representation type by the theorem. It is in fact a finite
module category. For each simple choose an indecomposable P of greatest
length with that top. In any epimorphism X -> P, decompose X into
uniserials. Their images in P are linearly ordered, so one summand maps
onto P. That summand has the same top and, by maximality, length at most
that of P; it maps isomorphically. Thus P is projective. Uniqueness of
the allowed word from a fixed top shows that every indecomposable is a
quotient of the corresponding P. The sum of these projectives is a
finite projective generator.

The strongly-connected-component gluing lemma proved in
[Claim 94's evidence](2026-09-08-090516-finite-serre-block-gluing.md)
therefore applies. It constructs a projective generator of the full
finite-length part by universal extensions along a topological order
of the components. The final trace argument gives H=L, hence T is
functorially finite. Unlike consequence 2, this does not assert that
the whole heart has finite representation type: unrestricted arrows
between components can already give a Kronecker module category.

## Canonical implications and limits

A bicompact counterexample to Asai must have an incoming or outgoing
Ext^1 total multiplicity at least two inside a strongly connected
component of its heart's simple-object quiver. The corresponding
row-or-column restriction holds within either canonical side if
that side's wide category is not functorially finite. Merely requiring
an oriented cycle is insufficient: all uniserial cycles, including
mixed ones, have now been excluded as infinite extension blocks.

This does not establish Asai in the presence of branching or parallel
Ext^1 directions. Finite-dimensional module categories can themselves
have such quivers, so branching alone is not an obstruction or a
counterexample certificate. No computation or data files were used.
