# FDA23-047 over arbitrary fields

Date: 2026-08-24T23:59:56+09:00
Agent: codex
Type: proof
Evidence status: `proved/agent`

## Statement

Let `A` be a finite-dimensional algebra over an arbitrary field `K`, and let
`d >= 1`.  There are only finitely many isomorphism classes of
`d`-dimensional left `A`-modules `M` satisfying

`Ext^1_A(M,M) = 0`.

This is the exact frozen statement `FDA23-047`.

## Proof

If `K` is finite, the assertion is immediate: there are only finitely many
`K`-linear maps `A -> End_K(K^d)`, hence only finitely many `A`-module
structures on `K^d`.

Suppose from now on that `K` is infinite, and let `L` be an algebraic closure
of `K`.  Write `A_L = L tensor_K A` and `M_L = L tensor_K M`.

First, rigidity survives this scalar extension.  A finite-dimensional
`A`-module has a projective resolution by finitely generated projectives.
Scalar extension is exact, and for such projectives the usual Hom base-change
map is an isomorphism.  Taking cohomology therefore gives

`L tensor_K Ext^1_A(M,M) ~= Ext^1_{A_L}(M_L,M_L)`.

Thus every rigid `d`-dimensional `A`-module becomes a rigid
`d`-dimensional `A_L`-module.

Over the algebraically closed field `L`, consider the affine module variety
`mod^d_{A_L}(L)`.  It has finitely many irreducible components.  The standard
open-orbit consequence of Voigt's lemma says that if
`Ext^1_{A_L}(X,X)=0`, then the `GL_d(L)`-orbit of `X` is open and its closure
is an irreducible component.  Two distinct orbits cannot both be open in the
same irreducible component, because two nonempty open subsets of an
irreducible space intersect.  Consequently there are only finitely many
isomorphism classes of rigid `d`-dimensional `A_L`-modules.

It remains to show that scalar extension does not merge distinct
`K`-isomorphism classes.  Let `M` and `N` be `d`-dimensional `A`-modules and
suppose `M_L ~= N_L`.  The space `Hom_A(M,N)` is the kernel of a finite system
of `K`-linear equations inside `Hom_K(M,N)`, so flat base change gives

`L tensor_K Hom_A(M,N) ~= Hom_{A_L}(M_L,N_L)`.

Choose a `K`-basis `f_1,...,f_r` of `Hom_A(M,N)`.  Since `M_L ~= N_L`, there
are `c_1,...,c_r in L` for which `sum_i c_i f_i` is invertible.  Hence

`P(x_1,...,x_r) = det(sum_i x_i f_i) in K[x_1,...,x_r]`

is a nonzero polynomial.  Because `K` is infinite, some
`(a_1,...,a_r) in K^r` satisfies `P(a_1,...,a_r) != 0`.  Then
`sum_i a_i f_i` is an invertible `A`-linear map `M -> N`, so `M ~= N` over
`K`.

Scalar extension therefore injects the set of isomorphism classes of rigid
`d`-dimensional `A`-modules into the finite corresponding set over `L`.  This
proves the claim.

## Dependency and scope audit

- Crawley-Boevey--Schroer explicitly record the required algebraically closed
  open-orbit fact: vanishing `Ext^1_A(M,M)` makes the orbit open and its
  closure an irreducible component; see arXiv:math/0103100v3, source lines
  319--323.  Their setup allows arbitrary finitely generated associative
  algebras, hence applies to the finite-dimensional algebra `A_L`.
- The Ext base-change step uses only finite generation of the projectives and
  flatness of a field extension; it does not require `K` to be perfect or the
  algebra to be split or basic.
- The descent step is elementary and uses infinitude of `K` only to find a
  `K`-point off the zero locus of a nonzero determinant polynomial.  The
  complementary finite-field case was disposed of by literal finiteness.
- Scalar extension preserves total vector-space dimension `d`.  No dimension
  vector, algebraic-closedness, separability, or hereditary hypothesis is
  substituted for the frozen statement.

## Canonical implications

- `FDA23-047` is resolved with evidence status `proved/agent`.
- The remaining nonclosed frozen Atlas catalog has 65 entries.
