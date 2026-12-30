# Frozen FD Atlas question catalog

Source snapshot: December 29, 2023  
Source catalog ID: `book:schroer-fd-atlas-2023`  
Source SHA-256: `d2d23a244ca50ac47cc527cff8b34df7f4f8a80842d04af6854b1d56094a067d`  
Catalog frozen: 2026-08-24T08:29:56+09:00  
Last source audit: 2026-08-24T08:29:56+09:00  
Last literature-status review: 2026-08-24T09:32:26+09:00<br>
Agent: codex  
Verification: full PDF-level magenta-box scan, independent full-text cue scan,
and visual checking against the rendered source pages  
Current-status information: excluded; see the later `STATUS.md` and `status/`
dossiers

## Scope and reading convention

This file freezes every mathematically actionable conjecture, problem, question,
or explicit unknown presented by Jan Schröer's *Atlas of Finite-Dimensional
Algebras* in the PDF snapshot dated December 29, 2023. It contains all 65
explicitly numbered items and five sufficiently precise prose-embedded open
statements, in source order. The atlas uses magenta boxes for conjectures and
open problems; 64 numbered entries are magenta-boxed, while Question 5.18 is
numbered but unboxed.

The statements below are normalized mathematical transcriptions rather than
verbatim quotations. They preserve the source hypotheses, quantifiers, module
side, and mathematical scope. “Atlas conjecture,” “atlas problem,” and
“atlas-reported unknown” describe the 2023 source presentation only. They do not
assert that the item remained open after 2023. Citations and known cases in
this file likewise report what the atlas says; independently checked current
results belong in the status dossiers.

Throughout, `K` is a commutative field, algebras are associative unital
`K`-algebras, and modules are left modules unless stated otherwise. The atlas
normally uses `A` for a finite-dimensional algebra, `mod(A)` for its
finite-dimensional modules, and `ind(A)` for representatives of its
finite-dimensional indecomposable modules.

The handles `FDA23-001`--`FDA23-070` are repository coordinates for this exact
snapshot; they are not labels used by the atlas.

## Compact index

| ID | Source type | Atlas label or source description | Short title | Page |
|---|---|---|---|---:|
| `FDA23-001` | Problem | Problem 1.1 | Representation-finite algebras over arbitrary fields | 24 |
| `FDA23-002` | Conjecture | Conjecture 1.5 | Enough large indecomposable modules | 26 |
| `FDA23-003` | Question | Question 1.7 | Bounded Loewy lengths of endomorphism rings | 26 |
| `FDA23-004` | Conjecture | Conjecture 1.8 | Second Brauer--Thrall | 26 |
| `FDA23-005` | Conjecture | Conjecture 2.1 | Linear versus polynomial growth | 38 |
| `FDA23-006` | Conjecture | Conjecture 2.3 | `tau`-tame implies tame | 38 |
| `FDA23-007` | Conjecture | Conjecture 2.6 | Generic modules over arbitrary fields | 39 |
| `FDA23-008` | Conjecture | Conjecture 2.7 | Generic tameness over arbitrary fields | 39 |
| `FDA23-009` | Conjecture | Conjecture 2.9 | Tame repetitive algebra implies derived tame | 40 |
| `FDA23-010` | Conjecture | Conjecture 2.10 | Wildness, controlled wildness, and controlled endo-wildness | 41 |
| `FDA23-011` | Conjecture | Conjecture 2.11 | Strict wildness versus endo-wildness | 42 |
| `FDA23-012` | Conjecture | Conjecture 4.43 | Twisted fractional Calabi--Yau periodicity | 114 |
| `FDA23-013` | Prose unknown | Section 4.13 | Reconstruction of a 2-Calabi--Yau category | 117 |
| `FDA23-014` | Question | Question 4.55 | Finite-dimensional non-degenerate potentials | 123 |
| `FDA23-015` | Conjecture | Conjecture 5.17 | Donovan conjecture | 138 |
| `FDA23-016` | Question | Question 5.18 | Derived equivalence of blocks | 138 |
| `FDA23-017` | Conjecture | Conjecture 5.29 | Twisted periodic implies periodic | 145 |
| `FDA23-018` | Conjecture | Conjecture 6.5 | Gorenstein symmetry | 151 |
| `FDA23-019` | Conjecture | Conjecture 6.13 | Infinite Gorenstein conditions imply Iwanaga--Gorenstein | 154 |
| `FDA23-020` | Conjecture | Conjecture 6.14 | Finite projective dimensions in the injective resolution | 154 |
| `FDA23-021` | Problem | Problem 8.4 | Minimal algebras without multiplicative Cartan bases | 173 |
| `FDA23-022` | Prose problem | Section 8.2 | Intrinsic characterization of monomial algebras | 175 |
| `FDA23-023` | Problem | Problem 10.5 | Minimal wild algebras with more than ten simples | 204 |
| `FDA23-024` | Problem | Problem 10.7 | Classification of Nagase-minimal wild algebras | 205 |
| `FDA23-025` | Prose problem | Section 10.5 | Tits-form criteria for tameness | 217 |
| `FDA23-026` | Prose unknown | Section 10.6 | Intrinsic characterization of tree algebras | 219 |
| `FDA23-027` | Prose problem | Section 11.5 | Basic module data for modular symmetric-group algebras | 231 |
| `FDA23-028` | Conjecture | Conjecture 13.5 | Cartan determinant | 239 |
| `FDA23-029` | Conjecture | Conjecture 13.6 | Finitistic dimension | 240 |
| `FDA23-030` | Conjecture | Conjecture 13.7 | Left--right finitistic-dimension symmetry | 240 |
| `FDA23-031` | Conjecture | Conjecture 13.10 | Nakayama conjecture | 242 |
| `FDA23-032` | Conjecture | Conjecture 13.11 | Infinite dominant dimension | 242 |
| `FDA23-033` | Conjecture | Conjecture 13.13 | Generalized Nakayama conjecture | 242 |
| `FDA23-034` | Conjecture | Conjecture 13.16 | Nonvanishing for simple modules | 243 |
| `FDA23-035` | Conjecture | Conjecture 13.18 | Strong Nakayama conjecture | 243 |
| `FDA23-036` | Conjecture | Conjecture 13.20 | No-loop conjecture | 243 |
| `FDA23-037` | Conjecture | Conjecture 13.22 | Strong no-loop conjecture | 243 |
| `FDA23-038` | Conjecture | Conjecture 13.24 | Very strong no-loop conjecture | 244 |
| `FDA23-039` | Conjecture | Conjecture 13.29 | Global dimension from the radical | 245 |
| `FDA23-040` | Problem | Problem 13.33 | Quivers realizing a prescribed global dimension | 245 |
| `FDA23-041` | Conjecture | Conjecture 13.36 | Finite global-dimension bound forces finite dimension bound | 246 |
| `FDA23-042` | Conjecture | Conjecture 13.37 | Universal finiteness of `g(Q)` and `d(Q)` | 246 |
| `FDA23-043` | Conjecture | Conjecture 13.38 | Global dimension bounded by algebra dimension | 246 |
| `FDA23-044` | Question | Question 13.40 | Interpolation of global dimensions under derived equivalence | 247 |
| `FDA23-045` | Question | Question 13.41 | Bounded global-dimension spread in a derived class | 247 |
| `FDA23-046` | Conjecture | Conjecture 13.43 | Weighted-projective-line global-dimension bound | 247 |
| `FDA23-047` | Conjecture | Conjecture 13.44 | Finitely many rigid modules of fixed dimension | 248 |
| `FDA23-048` | Conjecture | Conjecture 13.45 | Number of summands of a selforthogonal module | 248 |
| `FDA23-049` | Conjecture | Conjecture 13.46 | Finite-projective-dimension summand bound | 249 |
| `FDA23-050` | Problem | Problem 13.48 | Infinite maximal Ext-orthogonal family | 249 |
| `FDA23-051` | Question | Question 13.49 | Tachikawa selforthogonality question | 249 |
| `FDA23-052` | Conjecture | Conjecture 13.50 | Selforthogonal generator-cogenerators | 249 |
| `FDA23-053` | Conjecture | Conjecture 13.52 | Selforthogonal generators | 249 |
| `FDA23-054` | Conjecture | Conjecture 13.55 | Maximal selforthogonal modules are tilting | 250 |
| `FDA23-055` | Conjecture | Conjecture 13.56 | Complements of projective almost-complete tilting modules | 250 |
| `FDA23-056` | Conjecture | Conjecture 13.58 | Complements of almost-complete tilting modules | 251 |
| `FDA23-057` | Conjecture | Conjecture 13.60 | The dual regular module as a tilting module | 251 |
| `FDA23-058` | Conjecture | Conjecture 13.61 | Wakamatsu tilting conjecture | 251 |
| `FDA23-059` | Conjecture | Conjecture 14.28 | One AR component forces finite type | 267 |
| `FDA23-060` | Conjecture | Conjecture 14.29 | Infinite type gives infinitely many AR components | 267 |
| `FDA23-061` | Conjecture | Conjecture 14.30 | Exponential AR-orbit growth forces wildness | 267 |
| `FDA23-062` | Problem | Problem 14.37 | Components of 1-domestic algebras | 270 |
| `FDA23-063` | Problem | Problem 14.38 | Non-tube regular components of tame algebras | 271 |
| `FDA23-064` | Conjecture | Conjecture 14.40 | Stable components with infinitely many equal-length modules | 271 |
| `FDA23-065` | Conjecture | Conjecture 14.43 | Five terms in the middle | 271 |
| `FDA23-066` | Question | Question 15.8 | Virtual versus Hom order | 296 |
| `FDA23-067` | Conjecture | Conjecture 15.45 | Tame representation type is open | 309 |
| `FDA23-068` | Problem | Problem 15.46 | Openness of bounded domesticity | 309 |
| `FDA23-069` | Conjecture | Conjecture 15.48 | Representation complexity under degeneration | 310 |
| `FDA23-070` | Problem | Problem 15.50 | Deformations of special biserial algebras | 311 |

## Part 1: classes of finite-dimensional algebras

### FDA23-001. Representation-finite algebras over arbitrary fields

**Source classification:** atlas Problem 1.1.  
**Source locator:** §1.1.1, p. 24.  
**Frozen statement:** Develop the representation theory of
representation-finite `K`-algebras when `K` is an arbitrary field.  
**Atlas context:** The request follows a discussion of covering theory and an
explicit call for an up-to-date treatment beyond the best-developed field
hypotheses. The atlas points to Bongartz's survey `[Bo13]` and to `[BG81, G81]`
for covering theory.

### FDA23-002. Enough large indecomposable modules

**Source classification:** atlas Conjecture 1.5, attributed to Simson `[Si03]`.  
**Source locator:** §1.1.3, p. 26.  
**Frozen statement:** If `A` is representation-infinite, then for every infinite
cardinal `lambda` there is an indecomposable `A`-module of cardinality at least
`lambda`.  
**Atlas context:** Presented as a generalization of the first Brauer--Thrall
conjecture that still seemed open in 2023.

### FDA23-003. Bounded Loewy lengths of endomorphism rings

**Source classification:** atlas Question 1.7.  
**Source locator:** §1.1.3, p. 26.  
**Frozen statement:** Suppose there is an integer `b_A >= 1` such that

`Loewy(_B B) <= b_A`

for every `B = End_A(M)` with `M in ind(A)`. Must `A` be
representation-finite? Here `Loewy(_B B)` is the Loewy length of the left
regular `B`-module.  
**Atlas context:** Schröer reports that Sverre Smalø said in a 2016 email that
the question still seemed open. The preceding Smalø--Venås theorem `[SV98]`
uses bounded composition length of `_B B`, rather than bounded Loewy length.

### FDA23-004. Second Brauer--Thrall conjecture

**Source classification:** atlas Conjecture 1.8.  
**Source locator:** §1.1.3, p. 26.  
**Frozen statement:** Let `K` be infinite and let `A` be
representation-infinite. Then there are infinitely many positive integers `d`
for which there are infinitely many isomorphism classes of indecomposable
`A`-modules of length `d`.  
**Atlas context:** Smalø `[S80]` reduces the conclusion to finding one such
length. Bautista `[B85]` proves the conjecture when `K` is algebraically closed;
the atlas also points to `[BGRS85, Bo13, Bo17]`.

### FDA23-005. Linear versus polynomial growth

**Source classification:** atlas Conjecture 2.1.  
**Source locator:** §2.1.2, p. 38.  
**Frozen statement:** A finite-dimensional algebra `A` is tame of linear growth
if and only if it is tame of polynomial growth.  
**Atlas context:** The notions use the growth of the number of one-parameter
families needed to cover the indecomposables in each dimension.

### FDA23-006. `tau`-tame implies tame

**Source classification:** atlas Conjecture 2.3.  
**Source locator:** §2.1.3, p. 38.  
**Frozen statement:** If `A` is `tau`-tame, then `A` is tame.  
**Atlas context:** Here `tau`-tame means that, in every dimension, all but
finitely many indecomposable modules `M` satisfy `tau(M) ~= M`. Crawley--Boevey
`[CB88]` proves the converse implication. The atlas points to `[BCBLZ00]`.

### FDA23-007. Generic modules over arbitrary fields

**Source classification:** atlas Conjecture 2.6.  
**Source locator:** §2.1.4, p. 39.  
**Frozen statement:** For a finite-dimensional algebra over an arbitrary field,
the following are equivalent:

1. `A` is representation-infinite.
2. There exists a generic `A`-module.

A generic module is indecomposable, has infinite ordinary length, and has finite
length over its endomorphism ring.  
**Atlas context:** Crawley--Boevey `[CB91]` proves the equivalence over an
algebraically closed field.

### FDA23-008. Generic tameness over arbitrary fields

**Source classification:** atlas Conjecture 2.7.  
**Source locator:** §2.1.4, p. 39.  
**Frozen statement:** For a finite-dimensional algebra over an arbitrary field,
`A` is not wild if and only if `A` is generically tame.  
**Atlas context:** Generically tame means that, for each `d`, there are only
finitely many generic modules of endolength `d`, up to isomorphism.
Crawley--Boevey `[CB91]` proves tame if and only if generically tame over an
algebraically closed field.

### FDA23-009. Tame repetitive algebra implies derived tame

**Source classification:** atlas Conjecture 2.9.  
**Source locator:** §2.1.5, p. 40.  
**Frozen statement:** Over the algebraically closed field used in §2.1.5, if
the repetitive algebra `widehat(A)` is tame, then `A` is derived tame.  
**Internal source issue:** The sentence immediately before the conjecture says
that implication `(ii) => (i)` of Theorem 2.8 holds without the finite-global-
dimension assumption, but `(ii) => (i)` is exactly the boxed conjecture as the
atlas labels `(i)` and `(ii)`. At least one of those two source passages must be
mistyped. This catalog freezes the boxed conjecture and does not silently
choose a repair. Geiß--Krause `[GK02]` prove the equivalence when
`gl.dim(A) < infinity`; `[P98]` uses tameness of `widehat(A)` as a definition of
derived tameness.

### FDA23-010. Wildness and controlled wildness

**Source classification:** atlas Conjecture 2.10.  
**Source locator:** §2.2, p. 41.  
**Frozen statement:** The following are equivalent:

1. `A` is wild.
2. `A` is controlled wild.
3. `A` is controlled endo-wild.

**Atlas context:** The atlas records that wild local algebras are controlled
wild `[H01]`, while wild path algebras are strictly wild.

### FDA23-011. Strict wildness versus endo-wildness

**Source classification:** atlas Conjecture 2.11.  
**Source locator:** §2.2, p. 42.  
**Frozen statement:** A finite-dimensional algebra `A` is strictly wild if and
only if it is endo-wild.

### FDA23-012. Twisted fractional Calabi--Yau periodicity

**Source classification:** atlas Conjecture 4.43, called the Periodicity
Conjecture and attributed to `[CDIM20, Question 1.4]`.  
**Source locator:** §4.11, p. 114.  
**Frozen statement:** If `gl.dim(A) < infinity` and `A` is twisted fractionally
Calabi--Yau, then `A` is fractionally Calabi--Yau.  
**Atlas context:** `[CDIM20]` relates periodicity of the trivial extension
`T(A)` to the untwisted condition and twisted periodicity of `T(A)` to the
twisted condition under a separability hypothesis.

### FDA23-013. Reconstruction of a 2-Calabi--Yau category

**Source classification:** prose-embedded atlas unknown.  
**Source locator:** §4.13, p. 117.  
**Frozen statement:** Let `C` be a 2-Calabi--Yau category with a
2-cluster-tilting object `T`. Does the 2-Calabi--Yau tilted algebra
`End_C(T)^op` determine `C` in general?  
**Atlas context:** The atlas says this is not known in general and cites
`[KR08]` for partial results. Keller--Reiten `[KR07]` prove that
`C/add(T[1])` is equivalent to `mod(End_C(T)^op)`.

### FDA23-014. Finite-dimensional non-degenerate potentials

**Source classification:** atlas Question 4.55.  
**Source locator:** §4.14.4, p. 123.  
**Frozen statement:** With `K = C` as in the subsection, does every 2-acyclic
quiver `Q` admit a non-degenerate potential `S` for which the Jacobian algebra
`P(Q,S)` is finite-dimensional?  
**Atlas context:** Derksen--Weyman--Zelevinsky `[DWZ08]` prove existence of a
non-degenerate potential, without guaranteeing finite-dimensionality of its
Jacobian algebra. Labardini-Fragoso `[LF09, LF10]` handles most quivers of
finite mutation type.

### FDA23-015. Donovan conjecture

**Source classification:** atlas Conjecture 5.17.  
**Source locator:** §5.3, p. 138.  
**Frozen statement:** Let `K` be algebraically closed of characteristic `p > 0`
and fix a finite `p`-group `D`. There are only finitely many Morita-equivalence
classes of blocks of finite group algebras over `K` having defect group `D`.

### FDA23-016. Derived equivalence of blocks

**Source classification:** atlas Question 5.18; explicitly numbered but not
magenta-boxed.  
**Source locator:** §5.3, p. 138.  
**Frozen statement:** Let `B_1` and `B_2` be blocks of finite group algebras
`KG_1` and `KG_2`, respectively. When are `B_1` and `B_2` derived equivalent?  
**Atlas context:** Chuang--Rouquier `[CR08]` answer this for blocks of symmetric
groups: derived equivalence is equivalent to isomorphism of defect groups.

### FDA23-017. Twisted periodic implies periodic

**Source classification:** atlas Conjecture 5.29, called the Periodicity
Conjecture and attributed to `[ES08]`.  
**Source locator:** §5.5, p. 145.  
**Frozen statement:** Every twisted periodic finite-dimensional algebra is
periodic as a module over its enveloping algebra.

### FDA23-018. Gorenstein symmetry

**Source classification:** atlas Conjecture 6.5, attributed to `[ARS97]`.  
**Source locator:** §6.3, p. 151.  
**Frozen statement:** For a finite-dimensional algebra `A`, the following are
equivalent:

1. `proj.dim(D(A_A)) < infinity`.
2. `inj.dim(_A A) < infinity`.

### FDA23-019. Infinite Gorenstein conditions imply Iwanaga--Gorenstein

**Source classification:** atlas Conjecture 6.13.  
**Source locator:** §6.4, p. 154.  
**Frozen statement:** If `A` is `n`-Gorenstein for every `n >= 1`, then `A` is
Iwanaga--Gorenstein.  
**Atlas context:** For the minimal injective resolution
`0 -> _A A -> I_0 -> I_1 -> ...`, being `n`-Gorenstein means
`proj.dim(I_i) <= i` for `0 <= i <= n-1`. The atlas says the Nakayama
conjecture is a special case.

### FDA23-020. Finite projective dimensions in the injective resolution

**Source classification:** atlas Conjecture 6.14.  
**Source locator:** §6.4, p. 154.  
**Frozen statement:** Let `0 -> _A A -> I_0 -> I_1 -> ...` be the minimal
injective resolution of the left regular module. If `proj.dim(I_i) < infinity`
for every `i >= 0`, then `A` is Iwanaga--Gorenstein.  
**Atlas context:** Presented as more general than `FDA23-019`.

### FDA23-021. Minimal algebras without multiplicative Cartan bases

**Source classification:** atlas Problem 8.4, attributed to `[R02, Problem 1]`.  
**Source locator:** §8.1, p. 173.  
**Frozen statement:** Determine all minimal algebras that do not possess a
multiplicative Cartan basis.  
**Atlas context:** A multiplicative Cartan basis is a basis closed under
multiplication up to zero, whose intersection with the radical is a radical
basis and which contains a complete set of primitive pairwise orthogonal
idempotents. `[BGRS85]` proves that every representation-finite algebra over an
algebraically closed field has such a basis.

### FDA23-022. Intrinsic characterization of monomial algebras

**Source classification:** prose-embedded atlas open problem.  
**Source locator:** §8.2, p. 175.  
**Frozen statement:** Find a characterization of monomial algebras that is
independent of the choice of generators and relations.  
**Atlas context:** The atlas cites Bardzell--Green `[BG99]` as an attempt and
raises the possibility that no such characterization exists.

### FDA23-023. Minimal wild algebras with more than ten simples

**Source classification:** atlas Problem 10.5, attributed to `[R02, Problem 2]`.  
**Source locator:** §10.2.1, p. 204.  
**Frozen statement:** Does there exist a minimal wild algebra `A` with more
than ten isomorphism classes of simple modules, that is, with `s(A) > 10`?  
**Atlas context:** Here minimal wild means wild while no nonzero proper factor
algebra remains wild. The atlas notes classifications in certain two-vertex
cases.

### FDA23-024. Classification of Nagase-minimal wild algebras

**Source classification:** atlas Problem 10.7, attributed to `[R02, Problem 3]`.  
**Source locator:** §10.2.3, p. 205.  
**Frozen statement:** Determine all Nagase-minimal wild algebras.  
**Atlas context:** For a property `P`, a `P`-Nagase-minimal algebra `A` is
`P`-minimal and has the property that whenever a `P`-algebra `B` admits a full,
faithful, exact functor `mod(B) -> mod(A)`, one has `s(B) >= s(A)`. The box
prints “Nagasa”; the surrounding definition and references `[N02, R02]` use
Nagase.

### FDA23-025. Tits-form criteria for tameness

**Source classification:** prose-embedded atlas problem.  
**Source locator:** §10.5, p. 217.  
**Frozen statement:** With `K` algebraically closed as in the surrounding
section, identify classes of basic triangular algebras `A = KQ/I` for which
weak non-negativity of the Tits form `q_A` implies that `A` is tame.  
**Atlas context:** The atlas states that tame triangular algebras have weakly
non-negative Tits form, while the converse fails in general.

### FDA23-026. Intrinsic characterization of tree algebras

**Source classification:** prose-embedded atlas unknown.  
**Source locator:** §10.6, p. 219.  
**Frozen statement:** With `K` algebraically closed as in the surrounding
discussion, is there a homological or geometric characterization of the class
of tree algebras?  
**Atlas context:** A basic algebra `KQ/I` is called a tree algebra when the
underlying unoriented graph of `Q` is a tree. The atlas says that an intrinsic
homological or geometric characterization remained unclear.

### FDA23-027. Basic module data for modular symmetric-group algebras

**Source classification:** prose-embedded atlas problem and unknown.  
**Source locator:** §11.5, p. 231.  
**Frozen statement:** Let `K` be algebraically closed and let `G = S_n`, with
`char(K)` dividing `|G|`. The atlas identifies two successive missing pieces of
the basic algebra of `KG`:

1. determine the `K`-dimensions of the simple `KG`-modules in general;
2. once the simples `S(i)` are known, compute
   `dim_K Ext^1_(KG)(S(i),S(j))` in general.

**Atlas context:** The atlas says that the simples can be parametrized but their
dimensions are unknown in the modular case; it calls the first-extension
dimensions the “next challenge” and says that their general computation appears
close to impossible.

## Part 2: fundamental conjectures and techniques

### FDA23-028. Cartan determinant

**Source classification:** atlas Conjecture 13.5.  
**Source locator:** §13.1, p. 239.  
**Frozen statement:** If `A` has finite global dimension, then its Cartan matrix
`C_A` has determinant `1`.  
**Atlas context:** Eilenberg `[E58]` gives `det(C_A) = +/-1`; the atlas says the
positive-sign conjecture is still wide open, attributes its first explicit
formulation to Zacharia `[Z83]`, and points to `[FZH86]`.

### FDA23-029. Finitistic dimension

**Source classification:** atlas Conjecture 13.6, attributed to Bass `[Ba60]`.  
**Source locator:** §13.2, p. 240.  
**Frozen statement:** For every finite-dimensional algebra `A`,

`fin.dim(A) = sup { proj.dim(M) | M in mod(A), proj.dim(M) < infinity }`

is finite.  
**Atlas context:** The atlas reports many class-specific confirmations and
points to `[ZH95]` for an overview.

### FDA23-030. Left--right finitistic-dimension symmetry

**Source classification:** atlas Conjecture 13.7.  
**Source locator:** §13.2, p. 240.  
**Frozen statement:** For every finite-dimensional algebra `A`,
`fin.dim(A) < infinity` if and only if `fin.dim(A^op) < infinity`.  
**Atlas context:** The atlas displays examples where the two finite values are
unequal, so the conjecture concerns simultaneous finiteness rather than
equality.

### FDA23-031. Nakayama conjecture

**Source classification:** atlas Conjecture 13.10, attributed to `[N58]`.  
**Source locator:** §13.3, p. 242.  
**Frozen statement:** Let

`0 -> _A A -> I_0 -> I_1 -> ...`

be the minimal injective resolution of the left regular module. If every `I_i`
is projective, then `A` is selfinjective.  
**Atlas context:** The atlas records `FDA23-029 => FDA23-031` for a fixed `A`.

### FDA23-032. Infinite dominant dimension

**Source classification:** atlas Conjecture 13.11.  
**Source locator:** §13.3, p. 242.  
**Frozen statement:** If `dom.dim(A) = infinity`, then `A` is selfinjective.  
**Atlas context:** Presented as an immediate reformulation of `FDA23-031`.

### FDA23-033. Generalized Nakayama conjecture

**Source classification:** atlas Conjecture 13.13, attributed to
Auslander--Reiten `[AR75]`.  
**Source locator:** §13.3, p. 242.  
**Frozen statement:** In the minimal injective resolution
`0 -> _A A -> I_0 -> I_1 -> ...`, every indecomposable injective `A`-module is
isomorphic to a direct summand of some `I_j`.  
**Atlas context:** The atlas records that this conjecture implies
`FDA23-031`.

### FDA23-034. Nonvanishing for simple modules

**Source classification:** atlas Conjecture 13.16.  
**Source locator:** §13.3, p. 243.  
**Frozen statement:** For every simple `A`-module `S`, there is an `i >= 0`
such that `Ext^i_A(S,_A A) != 0`.  
**Atlas context:** Proposition 13.17 identifies this with `FDA23-033` for the
fixed algebra `A`.

### FDA23-035. Strong Nakayama conjecture

**Source classification:** atlas Conjecture 13.18, attributed to `[CF90]`.  
**Source locator:** §13.3, p. 243.  
**Frozen statement:** For every nonzero `M in mod(A)`, there is an `i >= 0`
such that `Ext^i_A(M,_A A) != 0`.  
**Atlas context:** The atlas records that the finitistic-dimension conjecture
for `A^op` implies this conjecture for `A`.

### FDA23-036. No-loop conjecture

**Source classification:** atlas Conjecture 13.20.  
**Source locator:** §13.4, p. 243.  
**Frozen statement:** If a simple module `S` satisfies
`Ext^1_A(S,S) != 0`, then `gl.dim(A) = infinity`.  
**Atlas context:** Igusa `[I90]` and Lenzing `[L69]` prove the statement when
`K` is algebraically closed.

### FDA23-037. Strong no-loop conjecture

**Source classification:** atlas Conjecture 13.22.  
**Source locator:** §13.4, p. 243.  
**Frozen statement:** If a simple module `S` satisfies
`Ext^1_A(S,S) != 0`, then `proj.dim_A(S) = infinity`.  
**Atlas context:** Igusa--Liu--Paquette `[ILP11]` prove the statement when `K`
is algebraically closed.

### FDA23-038. Very strong no-loop conjecture

**Source classification:** atlas Conjecture 13.24, attributed to Liu--Morin
`[LM04]`.  
**Source locator:** §13.4, p. 244.  
**Frozen statement:** If a simple module `S` satisfies
`Ext^1_A(S,S) != 0`, then `Ext^i_A(S,S) != 0` for infinitely many `i`.

### FDA23-039. Global dimension from the radical

**Source classification:** atlas Conjecture 13.29, attributed to Marczinzik
`[M18]`.  
**Source locator:** §13.5, p. 245.  
**Frozen statement:** Every finite-dimensional algebra satisfies
`gl.dim(A) = inj.dim_A(J(A))`, where `J(A)` is its Jacobson radical.

### FDA23-040. Quivers realizing a prescribed global dimension

**Source classification:** atlas Problem 13.33.  
**Source locator:** §13.5, p. 245.  
**Frozen statement:** Given a quiver `Q` and an integer `d >= 1`, find a
necessary and sufficient condition on `Q` for the existence of an admissible
ideal `I` with `gl.dim(KQ/I) = d`.

### FDA23-041. Finite global-dimension bound forces finite dimension bound

**Source classification:** atlas Conjecture 13.36, promoted from a
problem/question in `[HZ13]`.  
**Source locator:** §13.5, p. 246.  
**Frozen statement:** Define

`g(Q) = sup { gl.dim(KQ/I) | I admissible, gl.dim(KQ/I) < infinity }`

and

`d(Q) = sup { dim_K(KQ/I) | I admissible, gl.dim(KQ/I) < infinity }`.

If `g(Q) < infinity`, then `d(Q) < infinity`.  
**Atlas context:** Over an algebraically closed field, Schofield `[S85]` gives
a global-dimension bound in terms of algebra dimension, hence `[HZ13]` records
`d(Q) < infinity => g(Q) < infinity`.

### FDA23-042. Universal finiteness of `g(Q)` and `d(Q)`

**Source classification:** atlas Conjecture 13.37.  
**Source locator:** §13.5, p. 246.  
**Frozen statement:** For every quiver `Q`, both `g(Q)` and `d(Q)` defined in
`FDA23-041` are finite.  
**Atlas context:** Presented as stronger than `FDA23-041`.

### FDA23-043. Global dimension bounded by algebra dimension

**Source classification:** atlas Conjecture 13.38.  
**Source locator:** §13.5, p. 246.  
**Frozen statement:** If `I` is an admissible ideal and
`gl.dim(KQ/I) < infinity`, then

`gl.dim(KQ/I) <= dim_K(KQ/I)`.

### FDA23-044. Interpolation under derived equivalence

**Source classification:** atlas Question 13.40, attributed to a 2016 private
communication from Martin Kalck `[K16]`.  
**Source locator:** §13.5, p. 247.  
**Frozen statement:** Let finite-dimensional algebras `A` and `B` be derived
equivalent and suppose
`gl.dim(A) <= m <= gl.dim(B)`. Is there a finite-dimensional algebra `C`
derived equivalent to `A` with `gl.dim(C) = m`?

### FDA23-045. Bounded spread in a derived-equivalence class

**Source classification:** atlas Question 13.41, attributed to a 2016 private
communication from Martin Kalck `[K16]`.  
**Source locator:** §13.5, p. 247.  
**Frozen statement:** For every finite-dimensional algebra `A`, is there a
constant `b_A >= 0` such that every finite-dimensional algebra `B` derived
equivalent to `A` satisfies

`|gl.dim(A) - gl.dim(B)| <= b_A`?

### FDA23-046. Weighted-projective-line global-dimension bound

**Source classification:** atlas Conjecture 13.43, attributed to Kalck `[K16]`.  
**Source locator:** §13.5, p. 247.  
**Frozen statement:** Let `K` be algebraically closed, let `X = X(p,lambda)` be
a weighted projective line of weight sequence `p = (p_1,...,p_t)`, and suppose

`D^b(coh(X)) ~= D^b(mod(A))`

for a finite-dimensional algebra `A`. Then
`gl.dim(A) <= max {p_i | 1 <= i <= t}`.

### FDA23-047. Finitely many rigid modules of fixed dimension

**Source classification:** atlas Conjecture 13.44, attributed to Krause's
unpublished note `[K]`.  
**Source locator:** §13.6, p. 248.  
**Frozen statement:** For each `d >= 1`, there are only finitely many
isomorphism classes of `d`-dimensional rigid `A`-modules, where rigid means
`Ext^1_A(M,M) = 0`.  
**Atlas context:** The atlas reports a geometric proof when `K` is algebraically
closed and a proof for hereditary `A` over arbitrary `K`, but did not locate a
general reference.

### FDA23-048. Summands of a selforthogonal module

**Source classification:** atlas Conjecture 13.45, attributed to `[H, H95]`.  
**Source locator:** §13.6, p. 248.  
**Frozen statement:** If `M in mod(A)` is selforthogonal, meaning
`Ext^i_A(M,M) = 0` for every `i >= 1`, then `sd(M) <= n(A)`, where `sd(M)` is
the number of isomorphism classes of indecomposable direct summands of `M` and
`n(A)` is the number of simple `A`-modules.

### FDA23-049. Finite-projective-dimension summand bound

**Source classification:** atlas Conjecture 13.46, attributed to `[H, H95]`.  
**Source locator:** §13.6, p. 249.  
**Frozen statement:** If `M` is selforthogonal and `proj.dim(M) < infinity`,
then `sd(M) <= n(A)`.  
**Atlas context:** The atlas calls this weaker than `FDA23-048` and records
Bongartz's theorem `[Bo81]` for `proj.dim(M) <= 1`.

### FDA23-050. Infinite maximal Ext-orthogonal family

**Source classification:** atlas Problem 13.48, attributed to Iyama's
unpublished note `[I]`.  
**Source locator:** §13.6, p. 249.  
**Frozen statement:** Find a finite-dimensional algebra `A` and an `A`-module

`M = direct_sum_{i in I} M_i`

such that `I` is infinite, the finite-dimensional modules `M_i` are pairwise
nonisomorphic and indecomposable, and:

1. `Ext^1_A(M,M) = 0`;
2. if an indecomposable `N in mod(A)` satisfies `Ext^1_A(M,N) = 0`, then
   `N ~= M_i` for some `i`;
3. if an indecomposable `N in mod(A)` satisfies `Ext^1_A(N,M) = 0`, then
   `N ~= M_i` for some `i`.

### FDA23-051. Tachikawa selforthogonality question

**Source classification:** atlas Question 13.49, attributed to Tachikawa.  
**Source locator:** §13.6, p. 249.  
**Frozen statement:** If `A` is selfinjective and `M in mod(A)` is
selforthogonal, must `M` be projective?

### FDA23-052. Selforthogonal generator-cogenerators

**Source classification:** atlas Conjecture 13.50, attributed to
Auslander--Reiten `[AR75]`.  
**Source locator:** §13.6, p. 249.  
**Frozen statement:** Every selforthogonal generator-cogenerator of `mod(A)` is
projective.  
**Atlas context:** Müller `[M68]` identifies the universal validity of this
conjecture with the Nakayama conjecture.

### FDA23-053. Selforthogonal generators

**Source classification:** atlas Conjecture 13.52, attributed to `[AR75]`.  
**Source locator:** §13.6, p. 249.  
**Frozen statement:** Every selforthogonal generator of `mod(A)` is
projective.  
**Atlas context:** `[AR75]` identifies its universal validity with the
generalized Nakayama conjecture.

### FDA23-054. Maximal selforthogonal modules are tilting

**Source classification:** atlas Conjecture 13.55.  
**Source locator:** §13.6, p. 250.  
**Frozen statement:** If `M` is selforthogonal,
`proj.dim(M) < infinity`, and `sd(M) = n(A)`, then `M` is a tilting module.

### FDA23-055. Complements of projective almost-complete tilting modules

**Source classification:** atlas Conjecture 13.56.  
**Source locator:** §13.6, p. 250.  
**Frozen statement:** A projective almost-complete tilting module has only
finitely many complements, up to isomorphism.  
**Atlas context:** Happel--Unger `[HU98]` identify its universal validity with
the generalized Nakayama conjecture.

### FDA23-056. Complements of almost-complete tilting modules

**Source classification:** atlas Conjecture 13.58.  
**Source locator:** §13.6, p. 251.  
**Frozen statement:** Every almost-complete tilting module has only finitely
many complements, up to isomorphism.  
**Atlas context:** `[HU89, RS90]` prove that an almost-complete classical
tilting module has at most two complements; the atlas points to `[HU98]` for
the general conjecture.

### FDA23-057. The dual regular module as a tilting module

**Source classification:** atlas Conjecture 13.60.  
**Source locator:** §13.6, p. 251.  
**Frozen statement:** If `D(A_A)` is selforthogonal and has finite projective
dimension as a left `A`-module, then `D(A_A)` is a tilting module.

### FDA23-058. Wakamatsu tilting conjecture

**Source classification:** atlas Conjecture 13.61, attributed to `[W88]`.  
**Source locator:** §13.6, p. 251.  
**Frozen statement:** Let `T in mod(A)` be selforthogonal with finite projective
dimension. Suppose there is an exact sequence

`0 -> _A A -> T_0 -> T_1 -> T_2 -> ...`

whose terms lie in `add(T)` and such that every successive image `Im(f_i)`
belongs to

`{ M in mod(A) | Ext^j_A(M,T) = 0 for every j >= 1 }`.

Then `T` is a tilting module.  
**Transcription note:** The displayed source sequence labels the arrow out of
`T_3` by `f_4`; the normalized transcription uses the intended consecutive
indexing already required by the phrase “for all `i >= 0`.”

## Part 3: Auslander--Reiten quivers and geometry

### FDA23-059. One AR component forces finite representation type

**Source classification:** atlas Conjecture 14.28, taken from `[ARS97]`.  
**Source locator:** §14.9, p. 267.  
**Frozen statement:** If the Auslander--Reiten quiver `Gamma_A` has only one
connected component, then `A` is representation-finite.  
**Atlas context:** The preceding Auslander theorem says, for connected `A`,
that a finite component—or even a component on which module lengths are
bounded—already forces finite representation type.

### FDA23-060. Infinite type gives infinitely many AR components

**Source classification:** atlas Conjecture 14.29, taken from `[ARS97]`.  
**Source locator:** §14.9, p. 267.  
**Frozen statement:** If `A` is representation-infinite, then its
Auslander--Reiten quiver `Gamma_A` has infinitely many connected components.

### FDA23-061. Exponential AR-orbit growth forces wildness

**Source classification:** atlas Conjecture 14.30, found in Butler's
unpublished note `[Bu]`.  
**Source locator:** §14.9, p. 267.  
**Frozen statement:** Let `K` be algebraically closed. If there is an
`X in ind(A)` such that

`lim_(n -> infinity) length(tau_A^n X)^(1/n) > 1`

or

`lim_(n -> infinity) length(tau_A^(-n) X)^(1/n) > 1`,

then `A` is wild.

### FDA23-062. Components of 1-domestic algebras

**Source classification:** atlas Problem 14.37, attributed to Ringel
`[R02, Problem 6]`.  
**Source locator:** §14.9, p. 270.  
**Frozen statement:** If `A` is 1-domestic, are all but finitely many connected
components of `Gamma_A` homogeneous tubes?

### FDA23-063. Non-tube regular components of tame algebras

**Source classification:** atlas Problem 14.38, attributed to Ringel
`[R02, Problem 5]`.  
**Source locator:** §14.9, p. 271.  
**Frozen statement:** Let `A` be tame and let `C` be a regular connected
component of `Gamma_A` which is not a stable tube. Must

`C ~= Z A_infinity^infinity`

or

`C ~= Z D_infinity`?

### FDA23-064. Stable components with infinitely many equal-length modules

**Source classification:** atlas Conjecture 14.40, attributed to Liu
`[L96, Problem 2]`.  
**Source locator:** §14.9, p. 271.  
**Frozen statement:** If a stable connected component `C` of `Gamma_A`
contains infinitely many modules of one common composition length, then
`C ~= Z A_infinity`.  
**Atlas context:** Liu's preceding theorem proves the conclusion under the
stronger hypothesis that one `tau`-orbit contains infinitely many modules of
that length.

### FDA23-065. Five terms in the middle

**Source classification:** atlas Conjecture 14.43, attributed to Brenner;
special cases are cited to `[PT99]`.  
**Source locator:** §14.9, p. 271.  
**Frozen statement:** Let

`0 -> tau_A(M) -> direct_sum_(i=1)^t E_i -> M -> 0`

be an Auslander--Reiten sequence with every `E_i` indecomposable, and set its
summand degree to `sd(eta) = t`. If `A` is tame, then `sd(eta) <= 5`; moreover,
if `sd(eta) = 5`, then at least one `E_i` is projective-injective.

### FDA23-066. Virtual versus Hom order

**Source classification:** atlas Question 15.8, attributed to Bongartz
`[B96, Section 1]`.  
**Source locator:** §15.1, p. 296.  
**Frozen statement:** Do the virtual-degeneration order `<=_virt` and the Hom
order `<=_hom` coincide for all pairs of finite-dimensional modules of the
same dimension over a finite-dimensional algebra over an algebraically closed
field? Here

`M <=_virt N`

means that `M direct_sum Z <=_deg N direct_sum Z` for some module `Z`, while

`M <=_hom N`

means that `dim Hom_A(M,X) <= dim Hom_A(N,X)` for every module `X`.  
**Atlas context:** Bongartz proves coincidence with the extension and ordinary
degeneration orders for directed algebras; Riedtmann and Zwara prove the
relevant coincidences for representation-finite algebras.

### FDA23-067. Tame representation type is open

**Source classification:** atlas Conjecture 15.45, attributed to Geiss
`[G95, G96]`.  
**Source locator:** §15.8, p. 309.  
**Frozen statement:** Let `K` be algebraically closed. For every `d`, the set of
tame `d`-dimensional `K`-algebras is an open subset of the affine variety
`alg(d)`.  
**Atlas context:** Gabriel's theorem gives the analogous openness of finite
representation type. The atlas points to `[H05, K02b, K07]` for related
partial results.

### FDA23-068. Openness of bounded domesticity

**Source classification:** atlas Problem 15.46, attributed to Ringel
`[R02, Problem 15]`.  
**Source locator:** §15.8, p. 309.  
**Frozen statement:** Let `K` be algebraically closed and `n,d >= 1`. Is the
class of `d`-dimensional `K`-algebras which are `m`-domestic for some `m <= n`
open in `alg(d)`?

### FDA23-069. Representation complexity under degeneration

**Source classification:** atlas Conjecture 15.48, attributed to Geiss.  
**Source locator:** §15.8, p. 310.  
**Frozen statement:** Let `K` be algebraically closed and let `A,B in alg(d)`.
If `B` is a degeneration of `A`, meaning `B` belongs to the Zariski closure of
the `GL_d(K)`-orbit of `A`, then the representation type of `B` is at least as
complex as that of `A` in the atlas hierarchy

`representation-finite < domestic < tame linear < tame polynomial`

`< tame exponential < wild < controlled wild < strictly wild`.

**Atlas context:** Geiss `[G96, Theorem 4.4]` proves the contrapositive
deformation statement at two levels: a deformation of a tame algebra is tame,
and a deformation of a representation-finite algebra is
representation-finite.

### FDA23-070. Deformations of special biserial algebras

**Source classification:** atlas Problem 15.50, attributed to Ringel
`[R02, Problem 16]`.  
**Source locator:** §15.8, p. 311.  
**Frozen statement:** Describe the deformations of special biserial algebras.  
**Atlas context:** Crawley--Boevey `[CB95]` proves that every biserial algebra is
a deformation of a special biserial algebra. The atlas also notes the role of
such deformations in the classification of tame Jacobian algebras
`[GLFS16, Sections 6 and 7]`.

## Extraction boundary

The catalog was formed by combining two independent whole-document searches:

1. a PDF drawing-object scan found all 64 numbered magenta boxes;
2. a page-delimited text scan found the unboxed Question 5.18 and the five
   precise prose items `FDA23-013`, `FDA23-022`, and `FDA23-025`--`027`.

Every included page was then rendered and checked visually against the PDF.
Generic invitations to study a subject, historical conjectures already stated
as theorems in the atlas, rhetorical questions answered in the surrounding
text, and statements merely described as difficult were excluded. In
particular, broad remarks asking for a deeper understanding of the tame--wild
dichotomy, what can be said about a construction, or future additions to the
atlas do not define a proposition or bounded classification problem and hence
do not receive catalog IDs.

The five prose entries satisfy a stricter rule: the atlas must identify a
specific mathematical object or class and a definite missing determination,
characterization, converse, or reconstruction. This keeps the frozen boundary
auditable without pretending that every aspirational sentence is a separate
open problem.
