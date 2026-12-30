Date: 2026-09-02T18:52:08+0900
Agent: claude
Type: literature

# Literature status of the no-gap theorem for lengths of indecomposables

## Scope

Statement under study (call it BT0, Bongartz's name): if an artin algebra
`A` has an indecomposable finitely generated module of length `n > 1`, then it
has one of length `n-1`. Equivalent form: the set of lengths of
indecomposables is an integer interval starting at 1. The same question makes
sense in any abelian length category.

This note records what the local sources and a forward-citation check show.
No new mathematics.

## Result

1. Proved (literature): BT0 holds for finite-dimensional algebras over an
   algebraically closed field. Bongartz, *Indecomposables live in all smaller
   lengths*, arXiv:0904.4609v2, Theorem 1 (TeX lines 30--32); Represent.
   Theory 17 (2013) 199--225.
2. Proved (literature, same source): the only hypothesis actually used is
   that every simple module has endomorphism ring `k`, i.e. `k` is a
   splitting field for `A` (lines 91 and, in the survey arXiv:1301.4088v2,
   lines 1330--1331). Bongartz's 2023 survey arXiv:2305.17418v1 restates the
   theorem for `k`-split algebras (line 3340).
3. Proved (literature): Corollary 1 of arXiv:0904.4609v2 (lines 67--71): in a
   `k`-linear abelian category with all simples having endomorphism algebra
   `k`, a non-simple indecomposable of length `n` forces one of length `n-1`.
   The proof (lines 1954--1960) cuts down to objects of bounded height with
   fixed composition factors. If some `Ext^1(S,T)` between the relevant
   simples is infinite-dimensional, universal extensions give local objects
   of every length directly; otherwise the subcategory is a module category
   over a finite-dimensional split algebra and Theorem 1 applies. No
   Ext-finiteness is assumed. Over algebraically closed `k`, Hom-finiteness
   forces `End(S)=k`, so all Hom-finite abelian `k`-categories are covered.
4. Proved (literature): Ringel's strengthening for algebraically closed `k`:
   there is an *accessible* indecomposable of every length that occurs
   (arXiv:0912.5002v2, Bull. LMS 43 (2011) 655--660). Bongartz's survey
   (arXiv:1301.4088v2, lines 1316--1327) gives the proof and notes at
   line 1330 that the accessible version is NOT claimed for splitting fields.
5. Open as far as the sources show: BT0 for arbitrary artin algebras, or for
   finite-dimensional algebras over a non-splitting field. Semantic Scholar
   lists 27 citers of Bongartz and 5 of Ringel (checked 2026-09-02); none
   treats this case. Web search found nothing newer.
6. No counterexample in an abelian length category is recorded in any local
   source. By item 3, a counterexample must have a simple with endomorphism
   ring larger than the ground field, or infinite-dimensional Ext between
   simples. Ringel's `F_2` three-subspace example (arXiv:0912.5002v2,
   Remark 3) only refutes the sub/factor-module strengthening, not BT0.
7. Not a counterexample: Moore--Schmidmeier, arXiv:1409.5772v1, work in an
   exact (not abelian) category and exhibit a *hole* in the set of dimension
   types, with all six neighbouring types realized. Their section 2.3 is
   titled "No gaps but holes" and they state that connectedness of the set
   of dimension types implies BT0 (lines 327--331). They do not claim any
   gap in lengths.

## Why the proof is considered unsatisfying

Bongartz himself:

- arXiv:0904.4609v2, line 34: "The statement of the theorem is very naive
  and elementary, but the proof given here is not. It depends strongly on
  the work of Roiter, Gabriel and others on algebras of finite representation
  type."
- Route: reduce to minimal representation-infinite `A`. Non-distributive:
  direct construction (chapter 1). Distributive: `A` is isomorphic to the
  linearization of its ray category, with interval-finite universal cover
  and free fundamental group (Theorem 2), then push down indecomposables of
  the cover. The zigzag case needs a 15-page proposition on crowns.
- arXiv:1301.4088v2, line 908: that proposition "is at the moment the most
  complicated one mentioned in this survey so that it should be replaced by a
  better argument."
- arXiv:1301.4088v2, line 1330: the proof uses none of the two
  classification lists. arXiv:2305.17418v1, line 3513: "my proof uses almost
  all of the theory of mild algebras, but no lists."

So the dependence is on BGRS ray-category and covering theory of mild
algebras, not on classification lists. A conceptual proof avoiding that
theory is a stated wish of the author.

## Related but distinct statements

- Brüstle--Dupont--Pérotin no-gap conjecture on lengths of maximal green
  sequences: unrelated; lives in
  [`paper-conjecture-resolutions`](../../paper-conjecture-resolutions/LEDGER.md)
  claim 12 and Hermes--Igusa arXiv:1601.04054 (tame hereditary, any field).
- Derived analogue for cohomological length: Zhang, arXiv:1609.04497v2
  (gentle algebras); Zhang--Han, arXiv:1310.2777v2 (derived Brauer--Thrall).
- Endolength variant of Brauer--Thrall II over perfect fields:
  Bautista--Pérez--Salmerón, arXiv:2406.03370.
- Krause, arXiv:1301.6665v1: strongly unbounded type for abelian length
  categories; does not cite or address BT0.

## Local sources

All fetched into `references/items/arxiv/`: 0904.4609v2, 0912.5002v2,
1301.4088v2, 2305.17418v1, 1301.6665v1, 1609.04497v2, 1310.2777v2,
1409.5772v1, 1401.0721v1.
