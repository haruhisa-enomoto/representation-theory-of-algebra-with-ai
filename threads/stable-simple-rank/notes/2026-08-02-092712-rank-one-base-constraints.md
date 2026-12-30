# Constraints on the rank-one base case

Date: 2026-08-02T09:27:12+09:00
Agent: codex

## Scope and status

This note isolates the first unresolved base case suggested by the
simple-minded-system descent. It proves necessary constraints on a
selfinjective algebra triangle-stably equivalent to a local selfinjective
algebra. It does not prove that the target is local and therefore does not
resolve the Auslander--Reiten conjecture.

Throughout, `k` is algebraically closed. Algebras are basic,
finite-dimensional, selfinjective, and have no semisimple direct summands.
Write `nu` for the Nakayama functor and `C_A` for the Cartan matrix.

## Proposition

Let `A` be local and let

`F: stmod A -> stmod B`

be a triangle equivalence. Let `S` be the unique simple `A`-module, put
`T=F(S)`, let `d=dim_k A`, and let `n` be the number of simple `B`-modules.
Then:

1. `B` has only one block.
2. `{T}` is a `nu_B`-stable one-object simple-minded system in `stmod B`.
3. `coker(C_B) ~= Z/d`, and the Smith normal form of `C_B` is
   `diag(1,...,1,d)`, with `n-1` unit entries.
4. If `A` is symmetric, then `B` is weakly symmetric.

If, in addition, `F` is induced by a stable equivalence of Morita type and
`A` is symmetric, then `B` is symmetric and

`n=1` if and only if `dim_k Z(B)=dim_k Z(A)`.

## Proof

The canonical simple set `{S}` is a simple-minded system. Triangle
equivalences preserve simple-minded systems, so `{T}` is a one-object
simple-minded system. This also follows from the invariance result of
Koenig--Liu at
`references/items/arxiv/1009.1427v1/source/arxiv-source.tex:693-697`.

The Nakayama permutation of a local selfinjective algebra fixes its unique
simple, so `nu_A(S) ~= S`. A triangle equivalence between Hom-finite stable
categories commutes with their Serre functors and suspensions, and hence with
their Nakayama functors. Consequently

`nu_B(T) ~= F(nu_A(S)) ~= T`.

This proves assertion 2.

For assertion 1, suppose that `B` were a product of at least two
nonsemisimple blocks. Its stable category would be the corresponding
nontrivial product of stable block categories. The indecomposable object `T`
belongs to one factor, and taking extensions, direct sums, and summands cannot
leave that factor. This contradicts the generating condition for the
simple-minded system `{T}`. The assumption excluding semisimple summands is
needed because those summands are invisible in the stable category.

For a selfinjective algebra, the Grothendieck group of the triangulated stable
category is the stable Grothendieck group

`G_0^st(A) = coker(C_A)`.

The equivalence `F` therefore identifies the stable Grothendieck groups; see
the discussion and Proposition 4.1 in
`references/derived/text/liu-zhou-zimmermann-higman-stable-hochschild-ar-conjecture.txt:880-906`.
Since `A` is basic and local over an algebraically closed field, its unique
simple is one-dimensional and `C_A=[d]`. Hence

`coker(C_B) ~= coker([d]) ~= Z/d`.

Because this cokernel is finite cyclic, `C_B` is nonsingular and its Smith
normal form has exactly one nonunit invariant factor, namely `d`; all other
`n-1` factors are `1`. This proves assertion 3. Notice that these unit factors
are precisely why the stable Grothendieck group alone does not force `n=1`.

Now suppose that `A` is symmetric. Then `nu_A` is naturally isomorphic to the
identity, so the same Serre-functor argument shows that `nu_B` is isomorphic to
the identity on `stmod B`. In particular, every nonprojective simple
`B`-module is stably isomorphic to its image under `nu_B`. Stable isomorphism
between indecomposable nonprojective modules over a selfinjective algebra
implies ordinary isomorphism by Krull--Schmidt cancellation after adjoining
projectives. Thus the Nakayama permutation of `B` is the identity, which says
that `B` is weakly symmetric. This proves assertion 4.

Finally, assume that the equivalence is of Morita type. Symmetry is preserved
under such an equivalence, so `B` is symmetric. Liu--Zhou--Zimmermann prove
that, for symmetric algebras related by a stable equivalence of Morita type,
equality of the numbers of simple modules is equivalent to equality of the
dimensions of the ordinary centers; see Corollary 5.2 at
`references/derived/text/liu-zhou-zimmermann-higman-stable-hochschild-ar-conjecture.txt:978-986`.
Since `A` has one simple, their equivalence gives the final assertion.
`square`

## What remains in rank one

The exact base theorem needed by the campaign is:

> Under the hypotheses of the proposition, prove that `n=1`.

Equivalently, rule out a one-block selfinjective algebra with at least two
simples which admits the particular `nu`-stable singleton simple-minded system
arising from a triangle stable equivalence with a local algebra.

The proposition substantially narrows a possible counterexample, but none of
its numerical conditions alone proves locality. For example, a cyclic Cartan
cokernel can hide arbitrarily many unit Smith factors. In the Morita-type
symmetric subcase, the center criterion is an exact reformulation, not a
solution: invariance of the ordinary center dimension is itself the missing
statement.

## Canonical implications

- The local rank-one theorem is the base case for the proposed
  alignment/descent induction and is a concrete next target independent of
  the general alignment step.
- Any rank-one counterexample in the selfinjective core must be a single
  nonsemisimple block and have Cartan Smith form `diag(1^(n-1),d)`.
- A symmetric local source forces a weakly symmetric target under an abstract
  triangle equivalence; symmetry of the target is available under the
  stronger Morita-type hypothesis.
