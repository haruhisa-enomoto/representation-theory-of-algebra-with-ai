# Brüstle reduction gives a global normal-form algorithm for the separated bimodule

Date: 2026-08-25T17:01:39+09:00
Agent: codex

## Purpose

Claims 11 and 12 were obtained by decomposing individual correction carriers
into Dynkin blocks. That route proves discreteness but introduces choices of
normal form object by object. Thomas Brüstle's independent reduction theorem
works instead on an entire matrix-finite bimodule. At each step it removes
one simple bimodule layer and replaces the ambient aggregate by the aggregate
which remembers the already reduced matrix.

This is a better global framework for the separated correction bimodule `C`:
the transformations, new glued objects, and later morphism spaces are carried
forward in one reduction sequence. The theorem does not by itself distinguish
collision labels from zero-product labels, so it does not finish the
normalization campaign. It does show exactly where a forbidden affine family
appears: a simple correction supported from an object back to the same object
with zero translation form.

## Independent source

Thomas Brüstle, *Matrix-finite bimodules: an algorithm*, Comptes rendus de
l'Académie des sciences, Série I, Mathématique 319 (1994), 1141–1145.

The page-delimited derivative is
`references/derived/text/bruestle-matrix-finite-bimodules-algorithm.txt`.
The general reduction step is on published pages 1143–1144, the three simple
subquotient cases are on page 1144, and termination for a matrix-finite
bimodule is on pages 1144–1145. The article is independent of BGRS's
normalization and contour classification; its input is an arbitrary
matrix-finite bimodule.

## The reduction data

Let `B` be a bimodule over a finite aggregate `𝒜`, let `B̄` be a quotient of
`B`, and suppose that a functor

`F:𝒜→mat B̄`

embeds `𝒜` as the already reduced matrices. The current matrix problem is the
inverse image of this subcategory under `mat B→mat B̄`.

Choose a further subbimodule so that the next quotient layer is simple. The
new aggregate `𝒜′` is the inverse image of `𝒜` under the corresponding matrix
projection. The unreduced remainder pulls back to a bimodule over `𝒜′`.
Brüstle proves that the new inverse-image matrix problem is isomorphic to the
old one. Thus reduction loses no objects or morphisms.

Starting with `B̄=0` and `F(X)=(X,0)`, iteration gives a sequence of
bimodules and aggregates. If `mat B` has finite type, the unreduced bimodule
becomes zero after finitely many steps and the final aggregate is `mat B`.

## Proposition 95 — Simple-layer trichotomy

At one reduction step, suppose the selected simple layer is `k` at the
ordered pair of indecomposable objects `(a,b)` and zero at all other endpoint
pairs. Let `f_a,f_b` denote the already reduced matrices at the endpoints.
The linear form

`L:𝒜(a,b)→k`,  `γ↦γf_a-f_bγ`                      `(95.1)`

controls the reduction.

1. If `L≠0`, every value of the new simple coordinate is eliminated by a
   radical morphism. The indecomposable objects do not change; the new
   morphism space from `a` to `b` is `ker L`.
2. If `L=0` and `a≄b`, one new indecomposable object is created, represented
   by the rank-one matrix on `a⊕b`. All matrices in that simple layer reduce
   to direct sums of old objects and this new glued object.
3. If `L=0` and `a=b`, the matrices

   `(a,f_a+λ)`,  `λ∈k`,

   form an affine family. Consequently this case cannot occur during the
   reduction of a matrix-finite bimodule.

For a matrix-finite initial bimodule, repeating cases 1 and 2 terminates and
constructs its complete spectroid.

**Status:** `proved/literature`.

### Exact match to the source

Published page 1144 defines `(95.1)` and treats the cases `L≠0`, `L=0` with
`a≠b`, and `L=0` with `a=b`. In the last case the source explicitly obtains
the infinite family indexed by `λ∈k`. Section 5 on published pages 1144–1145
states that, when the starting bimodule has only finitely many indecomposable
matrices, some finite reduction stage has zero unreduced bimodule and the
terminal aggregate is the original matrix category.

## Application to the campaign

The correction bimodule in claim 8 has two endpoint aggregates, `𝒜` and
`𝒴`. To put it literally in Brüstle's form, take their disjoint additive sum
`𝒟=𝒜⊕𝒴` and define the `𝒟`-bimodule `C̃` to equal `C(Z,Y)` on a source
`Z∈𝒜` and a target `Y∈𝒴`, and to be zero on the other three endpoint types.
Then

`C̃(Z⊕Y,Z⊕Y)=C(Z,Y)`,

and the matrix morphism equation is exactly

`βh=h′α`.

Thus `mat C̃` is the element category `El(C)`, including the zero source or
target summands. Claim 8 proves that this matrix category has finite type.

Apply Proposition 95 to `C̃`. Only the following two operations occur:

- **translation elimination** (`L≠0`); and
- **rank-one gluing of distinct blocks** (`L=0`, `a≄b`).

This is a global version of the translation and Dynkin-gluing mechanisms in
claims 11 and 12. It processes the whole bimodule and carries every earlier
choice into the next aggregate, so no independent normal form is selected for
each correction matrix.

The diagonal affine-family case gives a precise boundary. A repeated block
cannot survive as an ordinary simple layer of a matrix-finite bimodule. The
characteristic-two fold must therefore use additional identification of two
uses of the same variable—the signed or involutive return which is absent
from an ordinary bimodule endpoint pair. This agrees with claim 9's negative
loop and claim 10's loop square.

## What this does and does not solve

The algorithm resolves the global **matrix reduction** issue for separated
corrections, but the algebra basis problem has labels which Brüstle's theorem
does not remember:

- a surviving rank-one gluing may represent a permitted nonzero zero-product
  value;
- the same unlabelled gluing is unacceptable if it represents a collision;
  and
- the action-cocycle formula of claim 13 is needed to trace those labels
  through every reduction step.

The next theorem can therefore be stated precisely:

> enrich Brüstle's reduction by the collision/zero labels of the action
> cocycle and prove that every case-2 gluing chain either reaches a
> zero-product boundary or closes as one tied diagonal return.

If a chain closes as an ordinary diagonal layer, case 3 gives an affine
family and contradicts finite type. The only potentially permitted closure
is the tied order-two fold. This is a considerably more concrete target than
an unspecified compatibility cocycle.

There is one essential warning. For a fixed binary multiplication table,
claim 5 splits its kernel into zero columns and differences inside nonzero
output fibres. That vector-space splitting is not automatically a
subbimodule splitting. Whiskering a relation by another basis morphism can
move a collision label into a zero-product label, or conversely expose the
first zero subpath of a collision. Brüstle reduction may therefore take
linear combinations with mixed label ancestry. Proving that the only
primitive mixing patterns are the open boundary patterns and the tied square
return is exactly the remaining analogue of the classical singular-path and
contour structure theorem. It cannot be replaced by unlabelled matrix
finiteness alone.

## Computational significance

Brüstle's algorithm is already phrased as exact linear algebra and was
implemented for subspace problems. It suggests the correct certified
computation if the remaining tied reductions require exhaustion:

1. keep the aggregate, unreduced bimodule, and action-cocycle labels;
2. choose a simple subquotient;
3. record `L`, and apply case 1 or case 2 exactly;
4. reject an ordinary case-3 closure by its explicit affine certificate; and
5. enumerate only tied diagonal closures, whose local endpoint corner is the
   truncated polynomial ring of claim 14.

The human completeness proof would be the preservation of the labelled
inverse-image problem at every step. The machine part would only exhaust the
finite tied local states after a separate bound is proved.

## Canonical implications

- The complete separated correction bimodule has one global reduction
  sequence; objectwise Dynkin choices are not the only available framework.
- Every simple separated layer is either eliminated or creates one rank-one
  gluing between distinct blocks.
- An ordinary diagonal zero-translation layer is an explicit affine-family
  certificate and is impossible in finite type.
- The remaining proof must trace collision/zero labels through this global
  reduction and classify tied, rather than ordinary, diagonal closure.
