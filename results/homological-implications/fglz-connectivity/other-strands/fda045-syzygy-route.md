# FDA23-045: a syzygy construction boundary

Date: 2026-09-28. Constructing agent: `/root/fresh_candidates`.
Status: bounded route obstruction; no resolution of FDA23-045.
No independent audit, computation, canonical edit, or manuscript edit.

## Existing target and scope

The target is recorded in
`threads/fd-atlas-problem-resolution/QUESTIONS.md`, FDA23-045, and
`status/FDA23-045.md`: for a fixed finite-dimensional algebra A of finite
global dimension, are the global dimensions of its finite-dimensional
derived-equivalent algebras uniformly bounded? This is Atlas Question
13.41, printed p.247, attributed to Martin Kalck.

The lead confirmed that the question is available. The existing dossier
has a bound for quadratic monomial representatives and several finite
mutation diagnostics. This strand did not repeat those computations.
No current literature-status certification has been added; the lead owns
that task if a concrete candidate emerges.

The proposed new mechanism was to fix a self-injective algebra R and vary
a generator R⊕M by syzygies, using endomorphism-algebra derived
equivalences. Two elementary restrictions prevent the naive construction.

## Simultaneously moving all summands preserves the resolution problem

Let R be a finite-dimensional self-injective algebra, G=R⊕M, and
H=R⊕ΩM. Projective summands in ΩM are harmless. Then the relative
resolution dimensions of finite R-modules satisfy

    resdim_add(H)(ΩX) = resdim_add(G)(X),

where resolutions are required to remain exact under Hom from the indicated
generator. Consequently the global dimensions of End_R(G) and End_R(H)
are equal.

Here is the relative argument, including why passage to stable morphisms
does not discard an approximation condition. A short exact sequence
0→K→G₀→X→0, with G₀∈add G, is G-exact precisely when the last map is a
right add G-approximation. Surjectivity on Hom(G,−) is equivalent to
surjectivity on stable Hom(G,−): any missing difference factors through a
projective, and its map from that projective lifts through G₀→X.

The syzygy autoequivalence of the stable module category transports the
associated triangle to a triangle with middle object ΩG₀∈add ΩM modulo
projectives. The stable approximation condition is preserved. Realize
this triangle by a short exact sequence, adding projective summands to
its middle and outer terms when necessary. Its middle then lies in
add H, and the preceding lifting argument shows that it is H-exact.
Thus Ω transports relative syzygies modulo add H. Iteration transports
finite relative resolutions; applying Ω⁻¹ gives the reverse inequality.
Adding projective direct summands does not change either resolution
dimension. Since Ω permutes stable isomorphism classes, the suprema of
these relative dimensions agree.

For a generator-cogenerator, Auslander's resolution criterion says that,
for d≥0, gldim End_R(G)≤d+2 exactly when all finite R-modules have
G-resolution dimension≤d. Both G and H are generator-cogenerators because
R is self-injective. This proves equality when R is nonsemisimple;
the semisimple case is immediate. This route obstruction does not need
the separate assertion that the endomorphism algebras are derived equivalent.

## A finite-dimensional fixed core makes selective syzygies terminate

Let G be any finite generator over a finite-dimensional algebra R, and
assume Γ=End_R(G)^op has finite global dimension. Suppose a proposed
selective-mutation chain uses exact sequences

    0 → X_(i+1) → G_i → X_i → 0,

with G_i∈add G and G_i→X_i a right add G-approximation. Applying
Hom_R(G,−) gives successive projective syzygy sequences over Γ.
After at most gldim Γ steps the resulting module Hom_R(G,X_i) is
projective. Since G is a generator, Hom_R(G,−) is fully faithful on
finite R-modules and reflects membership in add G when its value is
projective. Thus X_i∈add G at that stage. With minimal approximations,
the next relative kernel is zero; without minimality the remaining
terms are confined to add G. This cannot produce an infinite family of
new complements.

A surviving selective-syzygy construction therefore needs a fixed core
whose endomorphism algebra has infinite global dimension, while adding
each moving complement must yield finite global dimension. Neither that
property nor a growing finite-resolution mechanism has been constructed.

## Supporting literature boundaries

The local catalog contains Fang–Hu–Koenig, arXiv:1607.03513v1,
`source/FHK-20160712.tex`. Its proposition
`prop:almost nu-stable preserve dimensions`, lines1218–1223, records
global-dimension invariance under iterated almost ν-stable derived
equivalences. Its second invariance theorem, lines311–321, gives equal
global dimensions for derived-equivalent split algebras admitting
anti-automorphisms fixing simples. These are further restrictions on
standard endomorphism/cellular constructions, not solutions to FDA23-045.

No wider mutation search, new conjecture discovery, source fetch, provider
query, numerical certificate, or data output was made. The main unresolved
task remains an actual fixed derived class with unbounded finite global
dimensions, or a uniform theorem for all representatives. This handoff
does not claim either.
