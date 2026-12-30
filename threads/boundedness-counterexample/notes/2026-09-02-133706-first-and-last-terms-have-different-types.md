Date: 2026-09-02T13:37:06+09:00
Agent: claude
Type: proof

# The first term of a rigid three-term complex avoids the top of its top cohomology

## Scope

`A` is a finite-dimensional algebra over a field and
`X=(P^{-2}->P^{-1}->P^0)` a minimal complex of finitely generated projective
right modules in degrees `-2,-1,0` (radical differentials) with
`N=H^0(X)`, so that `top N = top P^0`.

## Result

**Proposition P.**  If `Hom(X,X[2])=0`, then every homomorphism
`P^{-2}->N` has image in `rad N`; equivalently, no indecomposable summand
of `P^{-2}` has its simple top among the composition factors of `top N`.
In particular, over an algebra with two simple modules, a rigid three-term
complex with `P^0` in `add P_a` has `P^{-2}` in `add P_{1-a}`, and a
non-completable three-term presilting object has first and last terms that
are multiples of the two different indecomposable projectives.

**Proposition Q.**  If `Hom(X,X[1])=0`, then every homomorphism
`f:P^{-1}->N` with `f d^{-2}=0` has image in `rad N`.  Hence for every
indecomposable summand `Q` of `P^{-1}` whose top occurs in `top N` and
every `f:Q->N` not landing in `rad N`, the composite of `f` with the
component of `d^{-2}` into `Q` is nonzero.

## Evidence

### Proof of Proposition P

By claim 57, `Hom(X,X[2])=0` implies that `Hom(d^{-2},N)` is surjective:
every `g:P^{-2}->N` is `f d^{-2}` for some `f:P^{-1}->N`.  Since `d^{-2}`
is a radical map, its image lies in `rad P^{-1}`, and
`f(rad P^{-1}) = f(P^{-1}) J` lies in `N J = rad N`.  So every map
`P^{-2}->N` lands in `rad N`.  If an indecomposable summand `P_c` of
`P^{-2}` had `S_c` in `top N`, the composite `P_c -> N -> top N -> S_c`
would be a map not landing in `rad N`.  The rank-two statements follow with
claim 54.

### Proof of Proposition Q

By the proof of claim 57, `Hom(X,N[1])` is the space of `f:P^{-1}->N` with
`f d^{-2}=0` modulo the maps `h d^{-1}`, `h:P^0->N`, and it vanishes when
`Hom(X,X[1])=0`.  So each such `f` equals `h d^{-1}`, whose image lies in
`h(rad P^0)`, contained in `rad N`.  The second sentence is the
contrapositive applied to `f` extended by zero on the other summands.

## Canonical implications

- In rank two the first term of a non-completable three-term presilting
  object is a multiple of the projective *not* covering the top of its top
  cohomology; targeted enumerations may fix the first term's type.
