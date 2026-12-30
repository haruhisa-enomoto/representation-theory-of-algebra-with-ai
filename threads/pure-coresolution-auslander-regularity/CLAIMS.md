# Claims: pure coresolutions and Auslander regularity

### 1. Purity orders injective composition factors by simple grade

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra of finite global dimension
whose minimal injective coresolution of the regular right module is pure. Put
`p(S)=pd S=grade S` for every simple `S`. If a simple `T` is a composition
factor of `I(S)`, then `p(T)>=p(S)`. Equivalently, if `S` is a composition
factor of `P(T)`, then `p(S)<=p(T)`.

Evidence:

- [Top-support matching and first exact strata](notes/2026-08-05-172606-top-support-matching-and-first-exact-strata.md)
- [`pure-injective-lattice-distributivity:1`](../pure-injective-lattice-distributivity/CLAIMS.md)

Dependencies: long exact Ext sequences and the perfection of every simple
forced by purity

### 2. A perfect matching among grade-image tops forces Auslander regularity

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra of finite global dimension
such that every simple right module `S` is perfect. Put
`E_S=Ext_A^{grade S}(S,A)`. Form the bipartite graph on two copies of the
simple isomorphism classes with `S--U` when `U` is a simple quotient of
`D E_S`. If this graph has a perfect matching, then `A` is Auslander regular.

Evidence:

- [Top-support matching and first exact strata](notes/2026-08-05-172606-top-support-matching-and-first-exact-strata.md)
- Klász--Kleinau--Marczinzik--Marquardt, arXiv:2608.03856v1, TeX lines
  385--446 and 365--376

Dependencies: the endpoint-evaluation and top-degree Ext epimorphism lemmas,
and the Auslander--Reiten-map characterization of Auslander--Gorenstein
algebras, from arXiv:2608.03856v1

### 3. Full grade-image composition supports always have a perfect matching

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra of finite global dimension
such that every simple right module `S` is perfect, and put
`E_S=Ext_A^{grade S}(S,A)`. Form the bipartite graph on two copies of the
simple isomorphism classes with `S--U` when `U` is a composition factor of
`D E_S`. This graph has a perfect matching.

Evidence:

- [Composition support and the parallel-arrow boundary](notes/2026-08-05-174529-composition-support-and-parallel-stratum.md)

Dependencies: derived biduality for finite-global-dimension algebras and the
Grothendieck-group bases given by right and left simple modules

### 4. First exact acyclic counterexample strata are empty

Status: verified-computationally

Statement: Over `GF(2)` there is no non-Auslander algebra with a pure regular
injective coresolution among the 190 presentations consisting of every
admissible ideal on every connected simple acyclic quiver with at most four
vertices, nor among the 245 presentations consisting of every admissible
ideal on every connected three-vertex forward quiver with at most two
parallel arrows per vertex pair. Separately, all 70 non-Auslander survivors of the prior
356,751-presentation sparse acyclic terminal-map census fail purity inside a
single indecomposable injective summand of `I^1`: 60 summands have the wrong
grade and the remaining 10 contain a proper grade-two submodule.

Evidence:

- [Computation manifest](../../results/pure-coresolution-auslander-regularity/first-exact-strata.md)
- [Parallel-arrow computation manifest](../../results/pure-coresolution-auslander-regularity/parallel-three-vertex-stratum.md)
- [Top-support matching and first exact strata](notes/2026-08-05-172606-top-support-matching-and-first-exact-strata.md)
- [Composition support and the parallel-arrow boundary](notes/2026-08-05-174529-composition-support-and-parallel-stratum.md)

Dependencies: source-faithful QPA Python binding at port commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`, right modules over `GF(2)`

### 5. Terminal-grade submodules occur throughout the exact simple-perfect boundary

Status: verified-computationally

Statement: Over `GF(2)`, in the 190-presentation exact census from Claim 4,
every one of the 188 indecomposable-injective occurrences belonging to an
algebra whose simple right modules are all perfect contains a nonzero
submodule `N` satisfying `grade N=pd I`, where `I` is the host injective.

Evidence:

- [Terminal-grade submodule computation manifest](../../results/pure-coresolution-auslander-regularity/terminal-grade-submodule-n4.md)

Dependencies: the presentation census of Claim 4 and the source-faithful QPA
Python binding at port commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`
