# Terminal multiplicative negative extensions have the 2n bound

Constructing author: `/root/homological_candidates`, 2026-09-27.
Status: proved/agent **conditional lemma**, not a proof of GNP Conjecture5.41.
No independent audit or review of another constructing agent's argument.

## Exact conditional statement

Let C be a k-linear extriangulated category over a field k. Suppose
E^bullet is a mixed-compatible bivariant delta-functor with

    E^0=Hom_C; E^i=0 for i>n,

and the prescribed canonical positive terms. Suppose it is genuinely
terminal among bivariant delta-functors with those fixed nonnegative
terms: maps fixing those terms exist uniquely.

Assume in addition that E has unital graded composition

    E^r(U,X) tensor E^s(X,V) -> E^(r+s)(U,V)

compatible with the covariant and contravariant connecting morphisms.
More precisely, it is enough to require that for each homogeneous
x in E^(-m)(X,Y), the evaluations

    a tensor b |-> b composed with x composed with a

are natural and commute with both families of connecting operations.
A unital associative graded composition whose connecting operations are
composition by the positive extension classes satisfies this requirement.

Then E^(-m)=0 for every m>2n.

## Proof

Fix X,Y and m>2n, and define

    G^d(U,V) = direct sum over r+s=d+m of
               E^r(U,X) tensor_k E^s(Y,V).

Terms with r>n or s>n vanish. For each fixed d, the nonzero indices satisfy

    d+m-n <= r <= n,

so the sum is finite (and it is empty if d>=0). In particular G^d=0
for all d>=0.

The contravariant connecting map acts on the first factor, raising r by1;
the covariant connecting map acts on the second factor, raising s by1.
They commute because they act on separate tensor factors. Naturality
follows from that of E.

For a fixed V, the long sequence associated to a conflation in the first
argument is the direct sum, indexed by s, of the exact E-sequences tensored
with the vector space E^s(Y,V), with their degree shifts. Tensoring over k
is exact, and direct sums are exact; hence the G-sequence is exact. The
same argument in the other variable proves that G is a bivariant
delta-functor. Although the full indexing set is Z, each individual term
has only the finite range displayed above.

The assumed composition assigns a morphism of bivariant delta-functors

    mu_x: G -> E,
    a tensor b |-> b composed with x composed with a.

Now E direct sum G is another delta-functor with exactly the fixed
nonnegative part. It has two morphisms to the terminal object E:
projection onto E, and projection plus mu_x. Both are the identity in
nonnegative degrees, so uniqueness makes them equal. Therefore mu_x=0.
At degree -m and the pair (X,Y), its summand r=s=0 contains
id_X tensor id_Y. Unitality sends this element to x. Thus x=0. Since X,Y
and x were arbitrary, the asserted vanishing follows.

The same proof works over a commutative ground ring if all tensor factors
used above are flat and the required composition is linear over that ring.
No such flatness is automatic in the general stated GNP setting.

## What this does and does not solve

The lemma avoids quotienting by the kernel of all raising operations.
There is no claim that this invisible kernel is delta-exact. The proof
also needs no projective or injective objects or morphisms, and no
inductive effacement argument.

The remaining step is exactly **negative composition** (or the stated
fixed-element evaluation maps). A bivariant delta-functor, as defined by
GNP, supplies actions by positive extension classes. It does not itself
supply products involving negative classes. Terminality alone has not
been shown here to construct those products.

The proposed derived-convolution construction E_(<=0) tensor^L_C E_(<=0)
would require an additional coherence argument. Treating E's graded
terms as a zero-differential complex does not automatically turn its
conflation long exact sequences into distinguished triangles in the
derived category of C-modules. The long exact sequences alone do not
identify the middle complex with the required cone. Thus delta-exactness
of the derived convolution cannot be silently inferred from ordinary
exactness of derived tensor on distinguished triangles.

If an enhanced realization of E by morphism complexes were independently
constructed and shown to carry the required composition, this lemma would
apply immediately in the field-linear scope. A topological enhancement of
the source category does not by itself identify the given terminal E
with that enhanced Hom theory.

## Source and collaboration interface

Recorded target: Gorsky--Nakaoka--Palu, arXiv2103.12482v1,
`Extensions_in_extriangulated_categories-arXiv.tex`, ConjNegGlobDim at
3379--3382; published Conjecture5.41, DOI10.1007/s00209-026-04051-2.
The root checked that published Definition4.1(3) adds the mixed commuting
square absent from v1. The left-extension universality definition is
interpreted as genuine terminality, despite its omission of the word
'unique'; no weak-terminal counterexample is pursued.

`/root/paper_candidates` owns the separate right-Kan/double-satellite
exactness construction. `/root/fresh_candidates` owns the separate
terminality-to-composition attempt. This note supplies the complete
conditional convolution-detection step for either successful construction;
it does not inspect or recheck either attempt.

No computation, canonical edit, or new data/ output was produced.
