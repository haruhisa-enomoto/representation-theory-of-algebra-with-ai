# Derived-pathology amplifier checkpoint

Date: 2026-08-24T20:38:40+09:00
Agent: codex

Status: mixed.  The `tau^2(S0)` candidate is exactly refuted; the two most
literal one-point-extension amplifiers have precise obstructions; the broader
mutation and multi-phantom-object routes remain open.

## 1. The large Auslander--Reiten candidate is not rigid

For the rank-two, dimension-`11`, three-forward/one-return algebra recorded in
the ledger, put

```text
X=tau(S0),       Z=tau^2(S0),
```

and let `I1` be the second indecomposable injective.  Both `X` and `Z` have
injective dimension one.  Exact calculation from their injective
coresolutions gives the first-Ext matrix

```text
        X   I1   Z
X       0    0   3
I1      0    0   5
Z       0    0  18.
```

Thus the former timeout is resolved negatively: `Z` is not self-orthogonal.
The verifier and complete manifest are in
[`rank2-three-forward-tau2.md`](../../../results/boundedness-counterexample/rank2-three-forward-tau2.md).

## 2. Repeating the Chang--Tang boundary at one source does not add defect

Let `M` be self-orthogonal and let `g:U->M^0` be the minimal left
`add(M)`-approximation used by Chang--Tang.  Any other left
`add(M)`-approximation of the same `U` is, after an isomorphism of its target,
of the form

```text
(g,0): U -> M^0 direct-sum M'.
```

For the one-point-extension module this gives

```text
C_(g,0) = C_g direct-sum iota(M').
```

Consequently, replacing the one-dimensional new-vertex space by several
copies, or choosing a nonminimal approximation, produces copies of the same
new indecomposable together with old `iota(M)` summands.  It cannot produce
two new basic boundary summands while paying for only one new simple.  A
successful amplifier therefore needs genuinely different boundary data, not
just multiplicity in the existing construction.

## 3. The source--sink gluing has a positive shift cycle

A more promising proposal was to glue a new-source construction to its
new-sink mirror at the new vertex.  The rank would then be one less than the
sum of the two ranks, while the two boundary modules could remain distinct.

The smallest exact model is

```text
L2 -> L1 -> f -> R1 -> R2,
```

with the mixed length-two path through `f` killed.  The two natural
two-object blocks are individually presilting.  In the glued category their
graded Hom graph contains

```text
L_old --degree 2--> R_old
      --degree 0--> R_boundary
      --degree 0--> L_boundary
      --degree 0--> L_old.
```

If the objects are shifted by integers `s_i`, every edge of degree `d`
requires `s_target-s_source>=d`.  The four inequalities around this cycle sum
to `0>=2`.  Hence neither a uniform block shift nor independent shifts can
make the collection presilting.  The exact profiles, verifier, and manifest
are in
[`source-sink-gluing-cycle.md`](../../../results/boundedness-counterexample/source-sink-gluing-cycle.md).

This finite model does not prove that every source--sink gluing fails.  It
does identify the load-bearing issue: killing mixed paths produces a
degree-two relation, while letting the mixed path survive creates lower-degree
cross morphisms.  Any viable bridge must destroy the resulting positive cycle,
probably by mutating a boundary object or by using more than one genuinely
different phantom projection.

## 4. A phantom presilting object must have negative self-Homs

Let `X` be a nonzero presilting object in a proper triangulated category whose
Euler form factors through `K_0`, and suppose `[X]=0`.  Then

```text
chi(X,X)=0.
```

If all negative self-Homs also vanished, presilting would leave only degree
zero, giving

```text
chi(X,X)=dim End(X)>0,
```

a contradiction.  Hence `Hom(X,X[i])` is nonzero for some `i<0`.  In
particular, every nonzero presilting object in a phantom must carry negative
self-Hom.  This is an effective search gate: exceptional objects, sheaves,
and generators known to have no negative self-Homs cannot solve claim 42.

## 5. Mattoo's co-connective generator has the wrong sign

Mattoo's strong generator `Q` of the Krah phantom does not supply the missing
presilting object.  In the paper's cohomological notation,

```text
Hom^i(Q,Q)=0 for i<0,
```

and the derived endomorphism algebra is therefore called co-connective.
Presilting requires the opposite vanishing, namely `Hom^i(Q,Q)=0` for `i>0`.
Since `Q` is nonzero in a phantom, `[Q]=0`, so `chi(Q,Q)=0`; its identity in
degree zero and the absence of negative self-Homs force some positive
self-Hom.  Thus the advertised co-connective dg model is not a shortcut to
claim 42.  The relevant source is Mattoo, arXiv:2510.26107v1, TeX lines
311--350.

## 6. Live construction route

The derived-pathology strategy remains the right organizing idea, but the
next object should be obtained by semiorthogonalization rather than by direct
sum.  There are two concrete versions:

1. mutate one side of the source--sink gluing through the degree-two mixed
   class and test whether the resulting cone remains indecomposable without
   consuming the one-summand defect;
2. in the MXY/Krah phantom, use linear combinations and iterated cones between
   distinct wall projections.  The single wall cell and its entire thick
   closure are closed by claim 45, but the multi-object dg category is not.

The first discriminator is summand count after the universal mutation: the
mutated object must remain nonzero, indecomposable, and distinct from the
retained block, or the one-summand defect disappears.  The second
discriminator is the exact positive self-Hom profile of a generic, rather
than basis-class, cone between distinct wall projections.  By Section 4, a
hit must retain at least one negative self-Hom.

## Canonical implications

- The `tau^2(S0)` opportunity is closed by a nonzero `18`-dimensional first
  self-Ext.
- A single Chang--Tang one-point source has only one new basic approximation
  summand; multiplicity does not amplify the rank defect.
- Direct source--sink vertex gluing is not formally presilting: already the
  smallest model has an unavoidable positive weighted Hom cycle.
- Every nonzero phantom presilting object must have a negative self-Hom.
- Mattoo's co-connective phantom generator vanishes in negative, not positive,
  self-Hom degrees and therefore is not the object required by claim 42.
