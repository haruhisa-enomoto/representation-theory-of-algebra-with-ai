# Complete scan of Mattoo's explicit Extension candidates

Date: 2026-08-05T04:14:09+09:00
Agent: codex

## Status and conclusion

The geometric deductions and spectral-sequence calculations below are
`proved/agent`; the two large fat-point ranks used for the second exact
self-Ext vector are `verified-computationally` in the finite scope recorded
separately.

Every explicit object currently constructed by Mattoo in the Krah phantom is
now excluded as an unperiodized ordinary-simple counterexample to the
Extension Conjecture:

```text
projected O(E_i):             fails Golod--Shafarevich density;
projected skyscraper:         two-dimensional reduced hull;
two-cohomology family:        fails density or moves in a Picard family;
projected O(F), O(2F):        move in a ten-dimensional Picard family;
projected O:                  zero.
```

The last two entries were the untested summands of Mattoo's strong generator.
They pass the relation-density test, but their apparent rigidity as ambient
line bundles is destroyed by projection.

## 1. The two remaining generator summands

Write `P=i^*` for projection to the phantom and order the exceptional
collection as

```text
A=O(-2F), B=O(-F), C_j=O(-D_j), O=O_X.
```

The only internal forward Homs have degree two and weights

```text
A->B:3, A->C_j:5, A->O:6,
B->C_j:2, B->O:3, C_j->O:1.
```

For `K=O(F)`, the endpoint table is

```text
RHom(K,-):      A:C       B:0       C_j:C[-1]  O:0
RHom(-,K):      A:C^10[-2] B:C^6[-2] C_j:C^3[-2] O:C^3[-2].
```

Mattoo's projection spectral sequence degenerates: every `d_1` composition
lands in a zero endpoint group or in internal degree four, and the two
displayed bands admit no `d_r` for `r>=2`.  Weighted path counting gives

```text
dim Ext^*(P(O(F)),P(O(F)))=(1,10,216,387,180).       (1)
```

For `K=O(2F)`, the endpoint table is

```text
RHom(K,-):      A:C^3     B:C       C_j:C[-1]  O:0
RHom(-,K):      A:C^15[-2] B:C^10[-2] C_j:C^6[-2] O:C^6[-2],
```

and the same degeneration and path count gives

```text
dim Ext^*(P(O(2F)),P(O(2F)))=(1,55,1296,2322,1080). (2)
```

The two endpoint dimensions in (2) not supplied directly by Mattoo's
small-multiplicity lemmas reduce to jet-evaluation ranks.  The durable Sage
verification found

```text
|-2F-D_i|:       1036 x 1035, rank 1035, h^0=0;
|K_X-2F-D_i|:     897 x  903, rank  897, h^0=6.
```

A nonzero maximal minor modulo `32003` is a nonzero integral minor, so these
are the generic characteristic-zero dimensions.  The exact program, scope,
and output manifest are in
[`fat-point-jet-ranks.md`](../../../results/phantom-counterexample/fat-point-jet-ranks.md).

Both objects pass the necessary complete Golod--Shafarevich test:

```text
P(O(F)):       216 > 10^2/4;
P(O(2F)):     1296 > 55^2/4.
```

Thus relation density alone does not decide either formal hull.

## 2. The hidden Picard families

Mattoo proves that `|-3F|` has one reduced irreducible member `C`.  Its
arithmetic genus is ten.  The defining section gives exact sequences

```text
0 -> O(F)  -> O(-2F) -> O_C(-2F) -> 0,
0 -> O(2F) -> O(-F)  -> O_C(-F)  -> 0.
```

Since `P(O(-2F))=P(O(-F))=0`, projection gives

```text
P(O(F))[1]  ~= P(O_C(-2F)),
P(O(2F))[1] ~= P(O_C(-F)).                              (3)
```

For a line bundle `L` on this fixed Cartier curve, the local-to-global Ext
sequence contains

```text
0 -> H^1(C,O_C) -> Ext_X^1(O_C(L),O_C(L))
  -> H^0(C,N_{C/X}) -> 0.                              (4)
```

Uniqueness of `C` and `H^1(X,O_X)=0` imply `H^0(C,N_{C/X})=0`; hence (4)
is the ten-dimensional Picard tangent space.  In each projection spectral
sequence its `E_1^{0,1}` term survives: `E_1^{-1,1}=0`, and all possible
higher incoming terms vanish by degree.  For `P(O(F))` it is the whole
ten-dimensional tangent space in (1); for `P(O(2F))` it injects into the
55-dimensional tangent space in (2).

Varying the line bundle on `C` therefore gives actual formally unobstructed
directions through both objects.  A finite-dimensional local formal hull
cannot map with nonzero tangent map to the reduced power-series algebra of a
Picard family: its maximal ideal is nilpotent, whereas a reduced power-series
ring has no nonzero nilpotents.  Consequently

```text
dim H^0(RHom(P(O(F)),P(O(F)))^!)=infinity,
dim H^0(RHom(P(O(2F)),P(O(2F)))^!)=infinity.             (5)
```

This geometric argument, and hence (5), does not depend on the finite-field
rank computation used to obtain all of (2).

## 3. Closure of the published explicit list

Mattoo computes for a projected skyscraper `G_x`

```text
dim Ext^*(G_x,G_x)=(1,14,92,139,60).
```

It passes density, but for generic `x` its reduced deformation hull is
`C[[y_0,y_1]]`, so its noncommutative hull is infinite.

For Mattoo's two-cohomology object `P_n=P(iota_*L)`, put
`h=dim Ext_X^2(iota_*L,iota_*L)`.  His formula and
`chi(iota_*L,iota_*L)=-C^2=-n^2` give

```text
d=dim Ext^1=n^2+1+h,       r=dim Ext^2=4n^2+h.           (6)
```

For every `n>=4`, already at `h=0` one has

```text
4n^2 <= (n^2+1)^2/4,
```

and increasing `h` only worsens the inequality, so (6) fails the necessary
density test.  The smooth `n=3` member has `(d,r)=(10,36)` but moves in
`Pic^9(C)`, again giving an infinite hull.  Mattoo's deformation theorem
identifies the corresponding curve and Picard directions more generally.

The projected `O(E_i)` objects were closed in P21 by the exact vector
`(1,254,1735,1482)` and complete Golod--Shafarevich.  Finally `P(O)=0`.
There is no degree-zero map between `P(O(F))` and `P(O(2F))` in either
direction, so their most immediate cone construction does not exist.

## 4. Auxiliary objects cannot repair an infinite vertex hull

There is also a general multi-object obstruction.  Let `E` be a positive
minimal `A_infinity` category over `S=C^m`, so

```text
E^0(i,j)=0 for i!=j,       E^0(i,i)=C.
```

Its completed Koszul dual in degree zero has the quiver presentation

```text
H^0(E^!) = completed_T_S((E^1)^*) / (m^*((E^2)^*)).      (7)
```

Fix a vertex `i` and quotient (7) by the closed ideal generated by every
other vertex idempotent.  All paths through another vertex disappear.  The
remaining generators are exactly `(E^1(i,i))^*`, and the remaining parts of
the relations are exactly the duals of the operations

```text
m_n:E^1(i,i) tensor ... tensor E^1(i,i) -> E^2(i,i).
```

Therefore

```text
H^0(E^!) / H^0(E^!)(1-e_i)H^0(E^!)
  ~= H^0(RHom(E_i,E_i)^!).                              (8)
```

In particular, finite-dimensionality of the multi-object hull forces
finite-dimensionality of every individual vertex hull.  Equation (8) is
also the expected ordinary statement: for a finite-dimensional basic algebra
it is the quotient obtained by deleting all vertices except `i`.

Consequently none of the objects closed above can be rescued by adjoining
auxiliary objects and taking a joint Ext category.  Any ordinary-simple
Extension counterexample obtained from the phantom must start with a genuinely
new object whose individual completed Maurer--Cartan algebra is finite.

## Sources

- Mattoo, arXiv:2510.26107v1,
  `Arxiv-10.29.25-Submission.tex` lines 101--154, 251--297, 321--347,
  364--407, 488--520, 675--705, 795--824, and 858--892.
- Krah, arXiv:2304.01269v2, `phantom_on_rat_surface.tex` lines 440--487.
- The relation-density theorem is P21 and its cited Booth and Ershov sources.

## Canonical implications

- Close every object in Mattoo's present explicit list as a single-object
  unperiodized Extension candidate, and by (8) also as a marked vertex in a
  positive multi-object formal-hull realization.
- Retain (1) and (2) as exact self-Ext data for future constructions.
- The next credible Extension candidate must be a genuinely new object with
  finite individual hull; neither higher-product calculations nor auxiliary
  vertices can rescue the present list.
