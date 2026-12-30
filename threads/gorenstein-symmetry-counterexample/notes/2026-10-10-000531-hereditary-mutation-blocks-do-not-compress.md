# Hereditary mutation blocks do not compress a phantom reset

Date: 2026-10-10T00:05:31+09:00
Agent: /root/regular_ext_construction; assembled by /root
Status: proved/agent, not independently audited or owner-checked.
No new computational input is used.

## Statement

Let D be a smooth proper enhanced category and let
j:P->D be an admissible nonzero phantom, with right adjoint r and
K0(P)=0. Let b:B0->D be an admissible block such that B0 is derived
equivalent to the bounded derived category of a finite-dimensional
hereditary algebra. Define the right mutation kernel

```text
R_B0=cone(Id_D -> b b^L)[-1].
```

Then

```text
H=r R_B0 j:P->P
```

is conservative. If R_B0 j is used as a replacement fully faithful
embedding, it therefore has no nonzero finite-lifetime inner witness.
The conservativity statement itself does not need the separate
full-faithfulness hypothesis on that replacement embedding.

This applies to each one- or two-object subblock of the original
Liu--Shen exceptional triple. It does not assert conservativity for
arbitrary non-hereditary blocks or for arbitrary longer mutation words.

## Actual adjunction triangle

Put

```text
F=r b:B0->P,
F^L=b^L j:P->B0.
```

The stated adjoints give F^L left-adjoint to F. Applying r and j to the
mutation triangle, and using the actual rj=Id identification, yields

```text
H -> Id_P --eta--> F F^L -> H[1],
```

where eta is the actual unit of F^L left-adjoint to F. Thus this is the
right adjunction cone, not merely a functor with the same class.

Let K=ker H. It is a thick idempotent-complete enhanced subcategory of
P. For every X in K, eta_X is an isomorphism. For X,Y in K, adjunction
therefore gives natural isomorphisms

```text
RHom_B0(F^L X,F^L Y)
   = RHom_P(X,F F^L Y)
   = RHom_P(X,Y).
```

Consequently F^L restricts to a fully faithful exact functor K->B0.
Its image is thick and idempotent complete: cones lift by full
faithfulness and idempotents lift and split in K.

Every object of this image has zero class in K0(B0), since F^L is
defined on all of P and K0(P)=0.

## Why hereditary formality forces a zero kernel

In the bounded derived category of a hereditary algebra, every object
is a finite direct sum of its cohomology modules with their shifts.
One way to see this is to split its truncation triangles successively:
the possible extension classes spanning a gap of at least two lie in
Ext², which vanishes. In particular, every nonzero object has a shifted
nonzero module as a direct summand.

If K were nonzero, its fully faithful thick image in B0 would contain
such a shifted nonzero module. The Grothendieck class of a nonzero
finite module over a finite-dimensional algebra is its nonzero vector
of composition multiplicities in the simple basis; a shift only changes
the sign. This contradicts the zero-class conclusion above.

Thus K=0 and H is conservative. The argument uses the class of actual
module summands, not a false inference that every Euler-zero complex
in a hereditary category is itself zero.

## Scope for the concrete exceptional triple

The canonical Liu--Shen input gives an exceptional triple E0,F0,G0
whose only forward derived Hom groups are Ext² of dimensions5,31,7.
Each one-object block is Perf(k). Each two-object block becomes an
ordinary strong exceptional pair after shifting its second object by
two; its endomorphism algebra is the corresponding5-,31-, or7-arrow
Kronecker algebra. Hence every such block is derived hereditary and
the theorem applies.

These assertions use the existing literature Ext table; they are not
a new computation or an independent audit of that input.

Mutating through the complete original exceptional block changes the
phantom embedding j to its other admissible embedding s=r^R, and the
inner return is rs=Id. That case is already an inherited boundary.

This leaves a precise construction requirement: a mutation-based
compression must use a block or sequence for which the induced kernel
cannot be excluded by hereditary formality. The theorem does not
identify all such blocks, and does not claim that a remaining longer
word supplies the required counit or an unbounded lifetime.

## Canonical implications

A hereditary mutation block cannot create the missing finite-lifetime
inner-phantom seed. Non-hereditary blocks and longer coupled words remain
outside this result.
