Date: 2026-07-16T14:04:25+09:00
Agent: codex
Type: correction
Campaign: representation-directed-op
Strand: framed-tau-transport
Related strands: one-point-extension, hammocks, source-deletion

# Correction: the source wall uses a four-adjoint chain, and Scheuer pairs exactly the crossed translations

## Correction to the preceding note

The final proposed discriminator in
`2026-07-16-140003-codex-full-hammock-positive-ldu-and-wall-defect.md`
described both maps

```text
t(Y) -> Y -> q(Y)
```

as Scheuer restriction unit/counit maps.  This is inaccurate.  The first map
is the counit of induction/restriction, while the second is the unit of the
adjunction between the largest old quotient and inflation.  Scheuer's other
restriction adjoint is coinduction, whose unit is a different map
`Y -> g(tY)`.  The LDU theorem and all formulas through (5.1) of the preceding
note are unaffected; only the attribution in the last proposed next step is
corrected here.

The correction exposes a more precise wall mechanism.  For a source
one-point extension `A=B[M]`, the functors form the chain

```text
q  left-adjoint  i  left-adjoint  r  left-adjoint  g,  (0.1)
```

where `i` is inflation, `r` is restriction to `B`, `q` is largest old
quotient, and `g` is coinduction.  The largest old submodule is `i r(Y)`.
Scheuer's Theorem 5.1 says that if a full-hammock vertex `X` lies on the
projective boundary, equivalently

```text
X in R,  X not projective,  tau_A X in O,              (0.2)
```

then the canonical hammock boundary reversal is

```text
gamma(X) = g(tau_A X),                                 (0.3)
```

and the almost-split sequence ending in `X` is the pullback of the canonical
coinduction extension of the simple injective.  Thus the translations which
cross the full-hammock wall are not arbitrary unmatched terms: Scheuer pairs
them canonically with coinduced injective-boundary objects.  What remains is
to propagate this pullback, rather than only the object map `gamma`, through
the state-dependent factor mesh.

## 1. The four functors in the triple model

Write an `A=B[M]` module as

```text
Y=(V,X,phi),              phi:V tensor M -> X.
```

For `W in mod B`, define

```text
i(W)=(0,W,0),
r(Y)=X,
q(Y)=coker(phi),
g(W)=(Hom_B(M,W),W,ev).                                (1.1)
```

The morphism rule for triples gives natural isomorphisms

```text
Hom_B(qY,W) = Hom_A(Y,iW),
Hom_A(iW,Y) = Hom_B(W,rY),
Hom_B(rY,W) = Hom_A(Y,gW),                              (1.2)
```

which prove (0.1).  The three associated maps at `Y` are

```text
i rY -> Y,                  the largest-old-submodule monomorphism,
Y -> i qY,                  the largest-old-quotient epimorphism,
Y -> g rY,                  the coinduction unit.       (1.3)
```

For an indecomposable mixed `Y` other than the new simple injective, the
adjoint map

```text
hat(phi):V -> Hom_B(M,X)
```

is injective.  Hence the last map in (1.3) is monic and its cokernel is a
sum of copies of the new simple injective.  Explicitly,

```text
0 -> Y -> g(rY) -> S^c -> 0,
c=dim Hom_B(M,X)-dim V.                                 (1.4)
```

The first two maps in (1.3) instead give

```text
0 -> iX -> Y -> S^(dim V) -> 0,
Y -> i(coker phi) -> 0.                                (1.5)
```

Thus `U` in the positive LDU theorem records `rY=X`, `V` records
`qY=coker(phi)`, while Scheuer's map uses the coinduced object `g(rY)`.
Conflating the latter with `i(qY)` loses the extension class and would repeat
the already refuted support-only collapse.

## 2. Scheuer identifies the crossed wall exactly

For the ordinary source vertex `a`, put `e=1-e_a`, so `eAe=B` and restriction
is `r(Y)=Ye`.  Scheuer's Proposition 2.2 and Theorem 5.1 apply to the
one-point-extension sector.  On the projective hammock boundary (0.2), they
give

```text
gamma_A(X) isomorphic to g(tau_A X).                    (2.1)
```

The proof constructs a pullback diagram

```text
0 -> tau X -> Z       -> X -> 0
       ||       |        |p
0 -> tau X -> g(tau X) -> S -> 0,                      (2.2)
```

where the upper row is the almost-split sequence and `p` is the unique
nonzero map to the simple injective, up to scalar.  Applying restriction to
the upper row makes it split:

```text
0 -> tau X -> rZ -> rX -> 0,
rZ isomorphic to tau X direct-sum rX.                  (2.3)
```

This is precisely the map-level datum attached to the mesh identity

```text
K_(O,R)(-,X)=K_(O,O)(tau X,-)^T
```

from the preceding note.  The old-wall row at `tau X` is restored to the
hammock by coinduction, and the pullback (2.2) supplies the extension map
which the bare boundary-poset isomorphism forgets.

The published statement and pullback proof are in Tobias Scheuer,
*The Canonical Decomposition of the Poset of a Hammock*, Theorem 5.1.  The
permanent text is
`references/derived/text/scheuer-canonical-decomposition-hammock-layout-check.txt`,
lines 347--429; the visually checked theorem and diagram are also at
`references/derived/pages/the-canonical-decomposition-of-the-poset-of-a-hammock_p7.png`
and `_p8.png`.

## 3. Remaining transport, stated without circularity

Scheuer's object assignment (2.1) by itself is already known to be too weak:
direct use of `gamma` as a boundary permutation has deficient rank on the
crossing, hereditary `D_5`, and commutative-square controls.  The new
full-hammock synthesis says exactly what must be retained instead:

1. the old restriction object `tau X` at every crossed translation;
2. the coinduction extension (1.4);
3. the pullback square (2.2) identifying its lift with the ambient AR mesh;
4. the quotient shadow `qY`, through the separate adjunction `q left-adjoint i`;
5. the position of these maps in the state-dependent factor ladder.

The first three items are now identified canonically and number-freely.  The
open lemma is to show that, after deleting an arbitrary coordinate state and
minimalizing the finite Iyama ladder, the pullback data transpose to the dual
pushout data without changing the number of retained coordinates.  This is
the earlier interior coordinate-realization gate in the exact special frame
forced by simple-source deletion; it is not being counted as a proof or an
independent reduction of OP-strength.

Correctness status:

- the correction, four adjunctions, and triple-model exact sequences are
  `proved/agent`;
- Scheuer's boundary formula and pullback are `proved/literature` in the
  stated representation-directed one-point-extension sector;
- the state-dependent ladder transport remains open.

## Proposed ledger changes

1. Correct the map attribution in the preceding positive-LDU note: use the
   four-adjoint chain `q left-adjoint i left-adjoint r left-adjoint g`.
2. Identify every crossed translation `X -> tau X in O` with Scheuer's
   coinduced boundary object `g(tau X)` and retain the pullback AR square.
3. State the active wall problem as transport of these pullback squares
   through factor ladders, together with the separate quotient shadow; do not
   identify coinduction with the largest old quotient.
