# The phantom-socle obstruction in the large HRS heart

Date: 2026-08-10T17:52:37+09:00
Agent: codex

## Result

Let `(T,F)` be a bicompact torsion pair in `mod A`, let

```text
H = F * T[-1]
```

be its small HRS heart, and let `G=Ind(H)` be the corresponding large HRS
heart. Then:

1. every simple object of `G` is finitely presented and belongs to the
   finite canonical list of simple objects of `H`;
2. `T` is functorially finite if and only if every nonzero finitely
   generated object of `G` has a simple subobject;
3. consequently, if `T` is not functorially finite, then `G` contains a
   nonzero finitely generated object with zero socle, although every
   nonzero finitely presented object has a simple subobject;
4. dually, `Ind(H^op)` contains a nonzero finitely generated object with
   zero socle, or equivalently the pro-completion of `H` contains a
   nonzero finitely cogenerated object with zero top;
5. for every simple `S` of `G`, the second socle of its injective hull
   `E(S)` has finite length.

Thus the remaining obstruction is not an uncontrolled supply of simple
objects or an infinite second socle. It is a genuinely non-finitely-
presented boundary object: a finitely generated quotient whose entire
socle has disappeared in the filtered limit. This is the large-heart form
of the Reiten--Ringel tower obstruction.

## Every large simple is small

By the bicompact HRS characterization, `H` has finitely many simple
objects, say `S_1,...,S_r`, and every nonzero object of `H` has a simple
quotient. The category `G` is locally coherent and `fp(G)=H`.

We first prove a slightly stronger assertion: every nonzero finitely
generated object `X` of `G` has an epimorphism to one of the `S_j`.
Choose an epimorphism

```text
P -> X
```

with `P` finitely presented, and write its kernel as the directed union of
finitely presented subobjects `K_lambda`. This is possible because `G` is
locally coherent. Each nonzero finitely presented quotient
`P/K_lambda` has a simple quotient. For every `j`, put

```text
V(lambda,j) = { f in Hom(P,S_j) | f(K_lambda)=0 }.
```

For every `lambda`, at least one of the spaces `V(lambda,j)` is nonzero.
For fixed `j` these form a descending directed family of subspaces of the
finite-dimensional vector space `Hom(P,S_j)`. If all intersections
`intersection_lambda V(lambda,j)` were zero, finite dimensionality and the
finiteness of the list `S_1,...,S_r` would give one index at which all the
spaces vanish, a contradiction. Hence some nonzero map `P->S_j` kills
the full kernel and descends to `X->S_j`.

A simple object of a Grothendieck category is finitely generated. Applying
the preceding paragraph to a simple object `X`, the resulting nonzero map
`X->S_j` is an isomorphism. Thus there are no additional phantom simple
objects in `G`.

## Atom-spectrum extraction of the phantom

The large heart `G` is locally noetherian if and only if the small heart
`H` is a length category. Under bicompactness the latter is equivalent to
functorial finiteness of `T`; this is the large-heart criterion in claim 9.

Assume that `T` is not functorially finite. Then `G` is not locally
noetherian. Sazeedeh, *Classifying localizing subcategories of a
Grothendieck category*, arXiv:2507.13749v1, source lines 917--964, proves
that for a locally coherent Grothendieck category

```text
ASpec(fp(G)) = ASpec(G)  =>  G is locally noetherian.
```

Its contrapositive gives an atom `alpha` of `G` which is not represented by
a finitely presented monoform object. Choose a monoform representative
`L` and then a nonzero finitely generated subobject `X` of `L`. If `X`
had a simple subobject `S`, the preceding section shows that `S` belongs to
`H`. Since every nonzero subobject of a monoform object represents the
same atom, `S` would represent `alpha`, contradicting the choice of
`alpha`. Therefore `soc X=0`.

Conversely, if `T` is functorially finite, then `G` is locally noetherian.
Its finitely generated objects are finitely presented, hence belong to the
length category `H` and have nonzero socle. This proves the equivalence in
the result. Applying the same argument to `H^op` gives the dual phantom.

## The second socles are already finite

Let `S` be a simple object and `E(S)` its injective hull in `G`. Essentiality
of `S` in `E(S)` implies

```text
soc E(S) = S.
```

For another simple `R`, applying `Hom(R,-)` to

```text
0 -> S -> E(S) -> E(S)/S -> 0
```

shows that

```text
Hom(R,E(S)/S) is isomorphic to Ext^1_G(R,S).
```

Indeed every map from a simple object to `E(S)` has image in the essential
simple subobject `S`. Extensions of finitely presented objects in `G`
remain finitely presented, so

```text
Ext^1_G(R,S) = Ext^1_H(R,S),
```

which is finite-dimensional because `H` is a Hom-finite heart in
`D^b(mod A)`. There are only finitely many simple `R`, and the multiplicity
of each one in `soc(E(S)/S)` is bounded by this Hom dimension. Hence
`soc_2 E(S)` has finite length.

This resembles the finiteness hypothesis in Clark--Smith, *On
semi-artinian modules and injectivity conditions*, Proc. Edinburgh Math.
Soc. 39 (1996), Theorem 5. It does not by itself prove finite length here:
bicompactness controls subobjects and quotients inside `fp(G)=H`, whereas
the object extracted above is finitely generated but not finitely
presented. Applying the module theorem without eliminating this phantom
would therefore be circular.

## Canonical implications

- A bicompact counterexample has no new large simple objects; its failure is
  carried by a finitely generated, non-finitely-presented, socle-free
  quotient in the large HRS heart and by the dual top-free pro-object.
- The second socles of all simple injective hulls are finite, so a proof of
  Asai's conjecture can focus specifically on excluding phantom socles.
- The bounded Reiten--Ringel towers of claim 9 are the module-theoretic
  mechanism by which such phantom boundary objects can arise.
