# Field independence of all string g-fans

Date: 2026-09-06T09:57:34.819879+09:00
Agent: Codex
Status: proved/agent

Fix a finite string bound quiver (Q,I) with admissible monomial relations.
The complete integral g-fan of kQ/I in the ordered projective basis is
independent of the field k, whether or not the algebra is representation-finite.
Consequently g-finiteness and g-convexity are independent of the field for
this fixed presentation.

## Bands contribute no τ-rigid summands

Use Butler–Ringel, *Auslander–Reiten sequences with few middle terms and
applications to string algebras*, Communications in Algebra 15 (1987),
145–179. Its arbitrary-field string/band classification is on printed
page 161. Printed pages 165–166 show that for every band C, the functor
from finite-dimensional k[T,T⁻¹]-modules to band modules sends the
almost-split sequence 0→X→Y→X→0 to the almost-split sequence
0→F_C(X)→F_C(Y)→F_C(X)→0. Thus all band modules lie in homogeneous
tubes and every indecomposable band module B satisfies τB ≅ B.
In particular Hom(B,τB) contains an isomorphism, so B is not τ-rigid.
This includes all indecomposable automorphism parameters over arbitrary
fields, not only scalar parameters over an algebraically closed field.

The original is the catalog item `external:butler-ringel-string-algebras`.
Because its text derivative has recognition errors, printed pages 165–166
were checked against the rendered images p21 and p22 under
`references/derived/pages/butler-ringel-string-algebras-gfan/`.

## String summands and their integral coordinates

The hook/cohook almost-split constructions on printed pages 166–172 hold
for all string algebras. For each fixed string word they give the same
string for τM, or zero in the projective case, over every field. This
statement does not require that the set of strings be finite.

The [earlier finite-string proof](2026-09-06-091746-field-independence-of-finite-string-g-fans.md)
contains two local linear-algebra arguments that apply to any individual
string, with no representation-finiteness hypothesis:

- In string bases, arrow maps are partial permutation matrices. Every
  scalar equation for Hom(M,N) identifies two unknowns or forces one to
  zero. Thus its dimension is independent of the field.
- For a string M and simple S_i, monomial extension equations for
  Ext¹(M,S_i) force individual extension coordinates to zero, and each
  coboundary coordinate copies one splitting parameter. Both ranks are
  independent of the field. Hence the projective multiplicity formula
  g_i(M)=dim Hom(M,S_i)−dim Ext¹(M,S_i) gives the same integer in every field.

Apply the first argument to M and the string τN. It determines the same
τ-rigid string words and pairwise τ-compatibility in all fields. Compatibility
with a negative projective is likewise determined by the unchanged zero
coordinates of a string's dimension vector.

All indecomposable modules are strings or bands, and the bands are not
τ-rigid. Thus the support-τ-tilting correspondence gives exactly the same
maximal compatible sets, with the same integral g-vectors, in every field.
This proves equality of the full fans, including when there are infinitely
many cones. The earlier string classification argument also proves that
representation finiteness itself is independent of the field.

## Canonical implications

The finite-string field-transfer principle extends to arbitrary string
presentations. A verified complete g-fan over one field transfers to every
field even for a representation-infinite string algebra. This does not
make AR knitting an appropriate complete enumerator for such an algebra;
a different complete τ-tilting computation would still be required.
