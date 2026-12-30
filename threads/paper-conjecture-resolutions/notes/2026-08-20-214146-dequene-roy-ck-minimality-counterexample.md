# Dequêne--Roy's minimal CK-generator conjecture is false

Date: 2026-08-20T21:41:46+09:00
Agent: Codex (GPT-5)

## Source and exact target

Dequêne--Roy, *Exact structures and maximal canonically Jordan recoverable
subcategories for modules over type A algebras*, arXiv:2509.25012v3,
formally conjecture in `Further.tex:173--175` (`conj:TiltasmingenCK`) that,
for an exact category `(A,E)` whose underlying abelian category `A` is
hereditary, a basic object `T` is minimal such that `CK_E(T)` is a maximally
`E`-adapted extension-closed subcategory if and only if `T` is tilting.

Here `CK_E` is the closure under cokernels of `E`-monomorphisms and kernels of
`E`-epimorphisms between objects already present (`Further.tex:13--24`).  The
source's immediately preceding convention says that minimality means that no
indecomposable direct summand can be removed from the basic object without
losing the property (`Further.tex:143--146`).

The internal settled-conjecture registry contained only the resolution of the
same paper's different conjecture `conj:latticequotient`.  The local reference
lookup found only the source statement.  The forward-citation helper was
incomplete: Semantic Scholar returned HTTP 429 and its OpenAlex title lookup
missed the TeX-formatted title.  A direct DOI lookup resolves OpenAlex work
`W7083821294` and reports `cited_by_count=0`; exact-title, conjecture-label,
and defining-phrase searches found the source and secondary summaries but no
later settlement.  This is discovery evidence, not a guarantee that every
possible citation index is complete.

## Counterexample

Let `k` be any field and let

```text
Q: 1 -> 2 -> 3,
A = rep_k(Q),
E = E_max,
```

where `E_max` is the ordinary maximal exact structure consisting of all short
exact sequences.  Write `[i,j]` for the interval representation on vertices
`i,...,j`, and put

```text
P1 = [1,3],  P2 = [2,3],  Si = [i,i],  M12 = [1,2],
T  = P1 direct-sum S1 direct-sum S2.
```

The object `T` is basic.  The following three ordinary short exact sequences
show successively that every indecomposable representation of `Q` lies in its
CK-closure:

```text
0 -> P2 -> P1 -> S1  -> 0,       so P2  lies in CK_E^1(T);
0 -> S3 -> P2 -> S2  -> 0,       so S3  lies in CK_E^2(T);
0 -> S3 -> P1 -> M12 -> 0,       so M12 lies in CK_E^3(T).
```

Together with the three summands of `T`, these are exactly the six
indecomposable `A_3` representations.  Hence

```text
CK_E(T) = A.
```

For `E_max` every subcategory is `E`-adapted, and `A` itself is
extension-closed and maximal.  Thus `CK_E(T)` has precisely the property in
the conjecture.

## Minimality

It remains important to check the source's summand-minimality condition
against arbitrary maps between arbitrary finite direct sums, rather than only
against the three displayed maps.

1. Removing `P1` leaves `add(S1 direct-sum S2)`.  The two simples are mutually
   Hom-orthogonal and have scalar endomorphism rings, so this additive
   subcategory is already closed under kernels of epimorphisms and cokernels
   of monomorphisms between all its objects.  Its CK-closure is proper.

2. Removing `S1` leaves `add(P1 direct-sum S2)`.  Direct inspection of the two
   arrow-commutativity squares gives
   `Hom(P1,S2)=Hom(S2,P1)=0`; again the two indecomposables have scalar
   endomorphism rings.  Its CK-closure is itself and is proper.

3. Removing `S2` leaves `add(P1 direct-sum S1)`.  Let `D` be the full
   subcategory of representations `X` for which the arrow
   `X_2 -> X_3` is an isomorphism.  Row reduction of the other arrow shows

   ```text
   D = add(P1 direct-sum P2 direct-sum S1).
   ```

   In a morphism between two objects of `D`, the maps at vertices 2 and 3 are
   conjugate through the two isomorphisms.  The induced maps on both kernels
   and both cokernels are therefore again conjugate.  Consequently `D` is
   closed under all kernels and cokernels.  The first displayed exact sequence
   adds `P2`, so

   ```text
   CK_E(P1 direct-sum S1) = D,
   ```

   which is proper because, for example, `S2` is not in `D`.

No summand of `T` can therefore be removed while preserving the conjecture's
property.  The object `T` is minimal in the exact sense specified by the
source.

## Failure of tilting

The sequence

```text
0 -> S2 -> M12 -> S1 -> 0
```

is nonsplit, since `M12` is indecomposable.  Thus

```text
Ext_A^1(S1,S2) != 0,
```

so `T` is not rigid.  Rigidity is the first condition in the paper's
definition of a tilting object (`Exact3.tex:942--954`), hence `T` is not
tilting.

This is a field-independent counterexample in the connected, nonsemisimple
hereditary category `rep_k(A_3)` with the standard exact structure.  It
refutes `conj:TiltasmingenCK` at its full stated scope.  Adding a rigidity
hypothesis on `T` would evade this example, but that hypothesis is not present
in the formal conjecture.

## Canonical implications

- Record Dequêne--Roy Conjecture `conj:TiltasmingenCK` as refuted by an agent
  proof.
- Add the exact conjecture to the compact settled-conjecture index separately
  from the same paper's `conj:latticequotient`.
- Stop the active campaign at this agent-produced full-scope refutation.
