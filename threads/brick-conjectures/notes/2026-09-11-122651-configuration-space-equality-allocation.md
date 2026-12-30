# Configuration-space equality: allocation and first obstruction

Date: 2026-09-11T12:26:51.545176+09:00
Agent: /root
Status: open; union allocation 53

The owner requested a fresh free-choice goal after the wide-duality resolution.
The goal is to resolve one further eligible problem, with free pivots and all
recorded exclusions preserved. Initial screening considered Enomoto's strongly
Sperner and real-rootedness questions; these were screens, not numbered
allocations. Claim 34 supplies a finite Sperner boundary but no resolution.

## Selected source and exact target

N. Arkani-Hamed, H. Frost, P.-G. Plamondon, G. Salvatori and H. Thomas,
*Configuration Spaces of Finite Representation Type Algebras*,
[arXiv:2512.24870v2](https://arxiv.org/abs/2512.24870v2), revised August 31,
2026. This was found in the forward citations of the Aoki et al. source.
The exact local source is
`references/items/arxiv/2512.24870v2/source/uplusu-new.tex`.

The formally labelled Conjecture `U=F`, lines 177–179, asks for every
finite-dimensional representation-finite C-algebra Λ whether
`Ũ_Λ = M̃_Λ`. This is a representation-theoretic configuration-space
question governed by two-term projective presentations, g-vectors, Hom
spaces and τ-tilting reduction, included as a neighboring question in the
broader brick pool. No other thread owns an allocation or resolution of it.

Let K_Λ be the homotopy category of two-term projective complexes. Its
indecomposable objects are the minimal projective presentations of all
indecomposable modules and the shifted indecomposable projectives. Introduce
one coordinate u_X for each. Define

`c(X,Y)=dim Hom_K(X,Y[1])+dim Hom_K(Y,X[1])`.

The u-equations are `u_X + product_Y u_Y^c(X,Y) = 1`; their affine scheme
is Ũ_Λ. For a module M define

`F̂_M = sum_d χ(Gr_d(M)) product_X u_X^[dim Hom(H⁰X,M) − g(X)·d]`.

Here g(X) is the difference of the projective multiplicity vectors in degrees
zero and minus one, and Gr_d(M) is the quiver Grassmannian of submodules of
dimension d. The equations F̂_M=1 define M̃_Λ. The exact definitions are at
lines 611–619 and 721–755; the module formula for c is at 765–777.
The source proves M̃⊆Ũ. It proves equality when the AR quiver of K_Λ has no
oriented cycles, at 938–972. Its computed examples at 986–998 include
C[x]/x^d for d≤9, a two-cycle with one quadratic zero relation, and the
radical-square-zero four-cycle. These are not new campaign results.

The source defines the spaces by Spec of the respective quotient rings.
An ideal-equality proof would therefore settle the stated equality, and an
explicit complex point in Ũ outside M̃ would refute both its scheme and
set formulations. The current negative search deliberately requires such a
point, rather than treating a nonzero Gröbner remainder as a refutation.
The target is over C; a finite-field point alone does not count.

The current version and exact Conjecture were checked. Internal ledger,
claim, note and settled-index searches found no prior allocation or closure.
Focused current public searches found no matching settlement. Forward-citation
coverage for this paper is incomplete: Semantic Scholar returned HTTP 429;
OpenAlex found no exact title record. These failures are preserved in
`data/brick-conjectures/configuration-space-equality.citations.json`.
They do not certify publication priority. The Aoki-source citation search
completed both provider lists (22 and 5 records, 23 merged); it is only the
discovery route, not a resolution of the new target.

## First finite-point obstruction

For an indecomposable module M with simple top S_i, F̂_(S_i) has only two
monomials. More generally this holds for every simple S_i independently
of uniseriality. Their exponents are given directly by the Hom columns at
S_i and the g-vectors. This permits a cheap necessary test for membership
in M̃. It cannot test all F̂_M equations.

The first scratch search restricted every u-coordinate to {1/2,2,−1}.
Valuations at 2 and the sign convert the u-equations to bounded integer
linear constraints. It looked for failure of at least one simple F̂ equation.
Seven initial gentle-catalog cases and a further 170 cases with at most
24 indecomposables returned unsatisfiable; the larger continuation was
stopped when solver time increased. These are exploratory finite-domain
exclusions, not a test of all complex solutions or even of all F̂ equations.

A separate Nakayama probe used the 21 rational values q with q and 1−q
supported on the primes 2 and 3 inside a displayed finite numerator and
denominator range. It checked a modular necessary condition for a simple
F̂ equation to be one. The completed rows, including two-simple Kupisch
series through (6,7), produced no candidate. The next larger case was
interrupted. No coverage or algebraic-geometry conclusion follows beyond
these exact finite-domain checks.

The remaining obstruction is substantial: a counterexample could have
coordinates outside these finite domains, or satisfy all simple F̂ equations
while violating a nonsimple one. Enlarging the same rational grid has
poor expected value. The next discriminating method is exact elimination
and saturation on a small algebra with oriented AR cycles: if f=F̂_M−1,
the ideal generated by the u-equations and z*f−1 must be proper to yield
a complex counterexample. An ordinary nonzero remainder does not suffice.

An initial exact elimination probe finished for cyclic Nakayama Kupisch
series (2,2), (2,3), and (3,3). In each case every indecomposable F̂_M−1
reduced to zero modulo the u-equations. These are preliminary rational
polynomial checks using exponents from QPA over F5; no characteristic
transfer or new theorem over C is claimed. The (3,4) Gröbner calculation
was stopped after more than five minutes without a basis. Its smaller
completed results survive in `elimination-results.json` beside the script.
No computation from this allocation remains running. A next pass should
seek structure in the equations or a better elimination order before
scaling this same calculation.

## Preserved scratch and closed screens

Scratch files are not canonical evidence. They are retained solely to avoid
repeating these exploratory computations:

- `.research-scratch/brick-conjectures/configuration/`: source citation log,
  sixth-root, rational and Nakayama point probes and their logs; `eliminate.py`
  records the three completed elimination checks and the interrupted case.
- `.research-scratch/brick-conjectures/sperner/`: the initial Sperner probe;
  rank-polynomial screens on the old gentle catalogs; numerical Nakayama
  quotient screens through ten simples; exact root counts for commutative
  ladders of lengths 2–4 and their trivial extensions. None found a nonreal
  root. Only the separate 268-case Sperner certificate is promoted here.

## Canonical implications

Allocation 53 is open. Totals are 53 allocations and 37 resolutions
(16 positive, 21 negative). Claim 34 is finite progress and adds no
resolution. The fresh goal remains active, target and method pivots remain
free, and every parallel-pool, dedicated-campaign and source exclusion persists.
