# Radical-square-zero torsion(-free) classes are cancellative over algebraically closed fields

Date: 2026-08-11T15:29:28+09:00
Agent: codex
Type: family theorem
Campaign: grothendieck-monoid-cancellation
Status: proved/agent

## Statement

Let `k` be algebraically closed and let `A` be a representation-finite
finite-dimensional `k`-algebra with `(rad A)^2=0`. For every torsion-free
class `F` in `mod A`, the composition-dimension map induces an isomorphism

`M(F) -> { dim X : X in F }`.

The same conclusion holds for every torsion class. In particular, all these
Grothendieck monoids are cancellative.

After passing to a basic Morita-equivalent algebra, the coordinates in `dim`
are the ordinary vertex dimensions. The proof below is given in that form.

## The Dynkin cut determined by a torsion-free class

Write `A=kQ/R_Q^2`, where `R_Q` is the arrow ideal. This presentation follows
from basicness and `(rad A)^2=0`: the admissible ideal defining the Gabriel
quiver is both contained in and contains `R_Q^2`.

Partition the vertices as

`J={j in Q_0 : S_j in F}` and `I=Q_0 minus J`.

For `M in F`, the radical `rad M` is semisimple. Moreover,

`(rad M)_i=0` for every `i in I`.                             (1)

Indeed, a nonzero `i`-component of the semisimple module `rad M` contains a
copy of `S_i`. Since `rad M` is a submodule of `M` and `F` is submodule-closed,
this would imply `S_i in F`, contrary to the definition of `I`.

Let `top_J M` be the direct summand of `top M` supported on `J`, and set

`K_M=ker(M -> top M -> top_J M)`.

Both `K_M` and `top_J M` belong to `F`: the first is a submodule of `M`, and
the second is a direct sum of the simples `S_j`, `j in J`. Thus

`0 -> K_M -> M -> top_J M -> 0`                              (2)

is a conflation in `F`. If

`N_M=K_M direct-sum top_J M`,

then (2) gives

`[M]=[N_M] in M(F)`,                                         (3)

and `dim N_M=dim M`.

The only possibly nonzero arrow maps of `N_M` go from a vertex of `I` to a
vertex of `J`. To see this, note first that every arrow with target in `I`
has zero image by (1). If an arrow has source in `J`, its source space in
`K_M` is `(rad M)_j`, which every arrow annihilates because `rad^2 M=0`; all
arrows annihilate the semisimple summand `top_J M` as well.

Let `H` be the quiver on the vertex set `I disjoint-union J` retaining exactly
the arrows

`i -> j` with `i in I` and `j in J`.

Equivalently, `H` is the full subquiver of the separated quiver `Q^s` on the
vertices `{i^+ : i in I} union {j^- : j in J}`. Extension by zero on all
other arrows defines an exact fully faithful functor

`L: rep_k H -> mod A`.                                       (4)

Full faithfulness is immediate from the arrow equations for a morphism: the
equations on retained arrows are exactly the equations for an `H`-morphism,
while an omitted arrow acts as zero on both modules and imposes no condition.
The image consists precisely of the `A`-modules whose only possibly nonzero
arrows have source in `I` and target in `J`. In particular, there is a unique
`X_M in rep_k H`, up to isomorphism, such that

`L(X_M)=N_M`,                                                (5)

and its `H`-dimension vector is the ambient dimension vector of `M`.

## Transfer to a Dynkin extension-closed category

Define

`E_H={X in rep_k H : L(X) in F}`.

This is a full additive subcategory closed under direct summands and
extensions. Direct-summand closure follows from that of `F`. For an extension
in `rep_k H`, exactness of `L` gives an extension in `mod A`, so extension
closure follows from that of `F`.

The separated-quiver criterion says that representation-finiteness of the
radical-square-zero algebra `A` is equivalent to `Q^s` being a finite disjoint
union of Dynkin diagrams. Since `H` is a full subquiver of `Q^s`, it too is a
possibly disconnected Dynkin quiver.

The Dynkin theorem in Claim 4 therefore applies to
`E_H`. If `M,M' in F` have the same dimension vector, (5) gives

`dim_H X_M=dim_H X_M'`,

and hence

`[X_M]=[X_M'] in M(E_H)`.

The exact functor `L:E_H -> F` induces a Grothendieck-monoid homomorphism.
Using (3) on both sides now gives

`[M]=[N_M]=[N_M']=[M'] in M(F)`.                             (6)

Thus the dimension-vector map on `M(F)` is injective, and it is surjective
onto the realized dimension vectors by definition.

## Torsion classes and Morita reduction

The `k`-duality `D=Hom_k(-,k)` is an exact contravariant equivalence from
`mod A` to `mod A^op`. It takes torsion classes to torsion-free classes and
preserves the defining Grothendieck-monoid relations, with the two end terms
interchanged. Since `A^op` is again representation-finite and radical square
zero, the torsion-class statement follows from the torsion-free statement.

For a nonbasic algebra, pass through a Morita equivalence to its basic algebra.
The basic algebra is still representation-finite and radical square zero;
the equivalence preserves torsion(-free) classes, induced exact structures,
and Grothendieck monoids. This proves the stated generality.

## Literature input and visual check

The sole classification input is Auslander--Reiten--Smaloe,
*Representation Theory of Artin Algebras*, Cambridge Studies in Advanced
Mathematics 36, Cambridge University Press, 1995, Chapter X, Section 2,
Theorem 2.6, published page 351: an artin algebra with radical square zero is
of finite representation type if and only if its separated quiver is a finite
disjoint union of Dynkin diagrams.

Local checkable sources:

- page-delimited extraction
  `references/derived/text/auslander-reiten-smalo-representation-theory-of-artin-algebras.ocr-pymupdf.txt`,
  lines 17312--17336;
- visual rendering of PDF page 361 (published page 351),
  `references/derived/pages/ars-radical-square-zero-audit/auslander-reiten-smalo-representation-theory-of-artin-algebras.o_p361.png`.

The other input is the algebraically closed Dynkin monoid theorem proved in
`2026-08-11-150301-algebraically-closed-dynkin-and-component-reduction.md`.

## Scope and relation to the finite census

The theorem closes the entire representation-finite radical-square-zero
family over algebraically closed fields, without a bound on the number of
vertices or on the Dynkin root count. It does not subsume the durable `GF(2)`
census, whose value is independent evidence over a non-algebraically-closed
field. Extending this proof beyond algebraically closed fields reduces to the
corresponding Dynkin result for the cut quiver `H`; type `A` cuts are already
covered over arbitrary fields, but types `D` and `E` remain unaudited there.

## Canonical implications

- Radical-square-zero algebras are no longer an active counterexample stratum
  over algebraically closed fields.
- Every module in a torsion-free class is Grothendieck-equivalent to a module
  over a Dynkin cut quiver determined only by which vertex simples belong to
  the class.
- The universal representation-finite problem remains open for general bound
  algebras and for the unresolved non-algebraically-closed descent.
