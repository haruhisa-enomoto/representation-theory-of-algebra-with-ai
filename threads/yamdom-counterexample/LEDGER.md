# Thread: counterexample to Yamagata's uniform dominant-dimension conjecture

Status: resolved (target `YamDom_k` refuted over every field by `hexagon:2612.03817v1` / `PALOMAR-2026-12-24-000158`; earlier external refutation 2026-10-07)
Active mode: none
Last updated: 2026-12-30 (all-field refutation sync)
Claim catalog: CLAIMS.md
Active state: none ([`ACTIVE.md`](ACTIVE.md) archived)

## All-field & audited external resolutions

`YamDom_k` is now refuted over **every field `k` (including all finite fields)** by [`hexagon:2612.03817v1`](https://hexagonmath.org/2612.03817v1) Theorem C and its Lean 4 formalization [`PALOMAR-2026-12-24-000158`](https://palomar-registry.org/entry.html?id=PALOMAR-2026-12-24-000158&version=1) (`Γ_k` has a connected non-self-injective block of infinite dominant dimension at a fixed finite simple count over every field `k`). Earlier (2026-10-07), the [OpenAI audit](../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md) refuted `YamDom_k` over `k = F₂(q,H₁,H₂)`, and `homological-implications:94` (`proved/agent`) gives unbounded *finite* dominant dimension at 9 simples over every field.

## Owner direction

On 2026-09-25 the owner explicitly resumed the full Yamagata refutation
campaign and requested an active goal. The goal is set. The renewed mandate
is in [`CAMPAIGN.md`](CAMPAIGN.md): obtain an unbounded family over one field
with a fixed number of simple modules. The former rank-two record hunt is a
benchmark, not a restriction on this campaign. Initial work investigates
long rigid resolutions over local self-injective algebras; other in-scope
constructions remain authorized.

Attack `YamDom_K` (Yamagata's uniform dominant-dimension conjecture) as a
dedicated counterexample campaign.  Owner approved the target and a new
thread on 2026-07-21, choosing it over other candidates after the
tau-Hochschild monomial round as the most search-friendly open hunt:
dominant dimension is a finite certified computation per candidate, with no
eventual-vanishing certificates needed at the discovery stage.

On 2026-08-07 the owner confirmed that the immediate frontier is the
**rank-two self-injective** case: find an indecomposable nonprojective module
rigid through degree three.  The `r=3` cyclic-cover module rigid through degree
four is a closed benchmark, not this target.  Exact temporary state is in
[`ACTIVE.md`](ACTIVE.md).

Later on 2026-08-07 the owner parked this campaign because the remaining
rank-two routes were hard relative to their expected value.  No witness was
found and the record remained `phi=3`. The September 25 instruction resumes
the campaign. The
precise final frontier is
[`notes/2026-08-07-203857-rank-two-hunt-parked-frontier.md`](notes/2026-08-07-203857-rank-two-hunt-parked-frontier.md).

### Campaign mandate

- **Exact target.**  Refute `YamDom_K` for some field `K`: exhibit, for a
  fixed number of simples `n`, connected nonselfinjective
  finite-dimensional `K`-algebras of arbitrarily large dominant dimension —
  a proven unbounded family, not a finite record list.  Exact formulation,
  scope, and known classes are owned by
  [`homological-implications:65`](../homological-implications/CLAIMS.md#65-yamagata-reduction-to-morita-algebras-and-uniform-finite-ext-tests):
  `d_K(n) = sup{domdim(A)}` over connected nonselfinjective algebras with
  `n` simples; `YamDom_K` asserts `d_K(n) < infinity` for all `n`.
- **Campaign shape.**  Record hunt first: search nonmonomial algebras with
  few simples (`n = 2, 3`) for dominant dimension beyond Marczinzik's
  optimal monomial bound `2n-2` (claim 65: monomial algebras satisfy the
  conjecture with that bound, so records must be nonmonomial).  Escalate
  records toward a parametric family with a proof of unboundedness.
  Uniform bounds proved for new classes are valuable progress, not
  completion.
- **Special event.**  A candidate whose dominant dimension exceeds every
  computational cutoff is an NC-relevant event: the Nakayama conjecture
  says infinite dominant dimension forces self-injectivity.  Treat such a
  candidate as a separate high-stakes object; certify (never assert from a
  cutoff) and report to the owner before any canonical claim.
- **Resolution standard.**  Refutation requires a family with a proof that
  `domdim` is unbounded at fixed `n` (or a certified single algebra with
  infinite dominant dimension, which would refute NC and supersede the
  target).  Records are `verified-computationally` with exact scope.  Use
  the canonical computational-counterexample package for durable records.
- **Resource and authority limits.**  Rust-QPA preferred, GAP/QPA oracle;
  established literature workflow.  Do not create another durable thread
  or broaden the target without owner approval.
- **Return conditions.**  Return on refutation, an NC-relevant certified
  event, a need for owner judgment, a precise obstruction after credible
  routes, or clearly diminishing expected value.

## Conventions

- `domdim(A) >= n` iff the first `n` terms of the minimal injective
  resolution of the regular module are projective; dominant dimension is
  left-right symmetric (claim 65, Marczinzik arXiv:1609.00588v1 lines
  130--151, 258), so either side may be computed.
- Candidates must be connected and not self-injective; both properties are
  part of the conjecture's scope and must be checked, not assumed.
- Primary sources: Marczinzik arXiv:1605.09634v3 (known classes, optimal
  monomial bound `2n-2` for `n >= 2`, Nakayama-corner and acyclic-corner
  classes; TeX locators in claim 65) and arXiv:1609.00588v1; Hu--Yin
  arXiv:2208.03464v1 lines 212--228 (still open).  1605.09634v3 and
  1609.00588v1 are already in `references/items/arxiv/`.

## Current theory map

At the September 25 handoff (prior to the October 7 external refutation and December 2026 all-field refutation above), the campaign's finite records stood as follows. [Claim 5](CLAIMS.md) now
exceeds the former two-simple-core target: a 24-dimensional symmetric
algebra over every field has a two-dimensional module with phi=5 and an
exact six-periodic resolution. Its endomorphism construction has three
simples, dimension 30, and dominant dimension six, so `d_k(3)>=6`.
A characteristic-two parameter family has the same profile. The attachment
adds a core vertex, which remains the obstacle to amplification at a fixed
simple count. The operation is a concrete reduced mirror-reflective
construction of Chen--Fang--Xi; its standard iteration has a provably
growing simple count, as audited in claim 5's supplementary source note.
[Claim 6](CLAIMS.md) also closes the proposed symmetric parity compression:
its natural endpoint module has first self-Ext in degree two, forced by
new minimal quadratic relations. A separate
[quadratic local construction](notes/2026-09-25-192712-quadratic-copoint-rigidity-and-twist-obstruction.md)
gives eight rigid modules over each of GF(5) and GF(17), with phi=3;
their nonzero degree-preserving third extension survives every graded
Zhang twist of every ordinary tensor product of these modules.

[Claim 3](CLAIMS.md) supplies
an explicit characteristic-two family of local symmetric cores of dimensions
`(a+1)(a+2)`, with rigid modules of dimension `a+2`, for every even `a>=2`.
Their endomorphism algebras have two simples and dominant dimension four.
The proof identifies isolated rank-drop parameters, but also an exact
four-periodic annihilator cycle. Increasing `a` does not lengthen rigidity.
[Claim 4](CLAIMS.md) also rules out cyclic tensor-permutation twists of
its two rigid phases: mixed phases acquire first self-Ext, and constant
phases retain first nonzero self-Ext in degree three.
[Claim 2](CLAIMS.md) closes all pure-power cyclic-cover modules in the stated
two-generator QCI family: `phi<=2r-1` at cover size `r`.

Boot state: claim 65 and its evidence note
(`threads/homological-implications/notes/2026-07-21-062422-idempotent-and-yamagata-branches.md`).
Known terrain from the audited sources: monomial algebras have
`domdim <= 2n-2` (optimal); Nakayama-corner and acyclic-corner classes are
bounded; high-domdim constructions in the literature grow the number of
simples.  No implication to or from FDC is verified beyond the common
consequence NC; refuting YamDom contradicts nothing else in the verified
graph.

Mueller reduction (the campaign's working frame; Mueller's theorem as
stated in Marczinzik arXiv:1609.00588v1, `domdim End_A(M) = phi_M + 1` for
a generator-cogenerator `M`, `phi_M = inf{ r >= 1 : Ext^r(M,M) != 0 }`).
Every algebra with `n = 2` simples and `domdim >= 2` is `End_B(N)` for a
local algebra `B` and a generator-cogenerator `N` of size two, so the
`n = 2` case of YamDom splits into exactly two cells:

- (a) `B` local self-injective, `N = B + M`, `M` indecomposable
  non-projective: window `phi_M = inf{ i : Ext^i_B(M,M) != 0 }`;
- (b) `B` local non-self-injective, `N = B + D(B)`: window
  `W(B) = inf{ i >= 1 : Ext^i_B(D(B),B) != 0 }` (the only surviving Ext
  block; finite-stage first Tachikawa data).

Literature frontier as of the May 2025 sources (session sweep 2026-07-21):
the published record at `n = 2` was `domdim = 3`, realized by
`End_A(A + D(A))` for the 6-dimensional local non-self-injective algebra
`A = KQ/(a^2, ab + b^2 + b^2a)` (char 0) of Geuenich--Marczinzik, with
`W(A) = 2`; found by machine search, no other example type known
(Marczinzik--Owens arXiv:2505.12915v1, Maintheorem and Section
"Remarks..."; TeX lines 204--215, 343--346).  Their Questions (TeX lines
369--399) leave open: (Q-i) `W(B) >= 3` for local non-self-injective `B`
(negative for radical cube zero by Asashiba); (Q-ii) commutative local
non-self-injective with `W >= 2`; (Q-iii) any rigid non-projective module
over a local self-injective algebra (negative islands: radical cube zero
(Hoshino; Ringel--Zhang arXiv:1912.02081 "short" = `J^3 = 0`), local Hopf
algebras (Marczinzik 1609.00588v1 Theorem 3.8), two-sided ideals of local
symmetric algebras).  Cell (a) at depth 1 and cell (b) at depth 3 were both
open in that source.
Rigidity-dimension program
(Chen--Fang--Kerner--Koenig--Yamagata arXiv:1706.08301): YamDom implies
`rigdim < infinity` for every non-semisimple algebra; `rigdim(kG) <= |G|`.
Erdmann arXiv:1511.01418 Cor. 4.3: the Liu--Schulz modules have
`Ext^1 != 0`, `Ext^{>=2} = 0` — windows never start at 1 on short local
algebras.

Computational picture (experiment
`experiments/yamdom-counterexample/dual-regular-window-rust-qpa`, Rust QPA
port, exact rationals unless noted):

- Calibration reproduces Marczinzik--Owens end to end: their algebra has
  `dim 6`, non-self-injective, `Ext^1(D(A),A) = 0`,
  `dim Ext^2(D(A),A) = 4`, and the port-built `End_A(A + D(A))` has 2
  vertices, dimension 22, certified `domdim = 3` (chars 0, 13, 101).
- `D(A)` there has constant Betti numbers 2, all syzygies 6-dimensional,
  and Ext-profile `Ext^i(D(A),A) = [0, 4, 4, 4, ...]` to depth 8.
- Sweeps of cell (b) so far (mo-cubic 486, deep-b 2916, quad-class ~4k,
  dimten ~4k, random broad partial): ~1400 `W = 2` presentations and no
  `W >= 3`.  They fall into exactly two basins: dimension 6 with
  `dim Ext^2 = 4` (periodic `D(A)`-resolution, the Geuenich--Marczinzik
  type) and dimension 10 with `dim Ext^2 = 8` (growing Betti numbers) —
  the latter apparently new; the altdeep sweeps found and certified basins
  at dimensions 14 and 18 over GF(5) (End dims 54 and 70, both domdim 3,
  witnesses `a^2, ab+ba+b^2+ab^2+4b^2a+babab+2abba` and
  `a^2, ab+ba+b^2+b^3ab+3ab^2aba`) — the basin ladder 6/10/14/18 has End
  dims 22/38/54/70 (arithmetic, step 16), every rung with window exactly
  2.  altdeep2 scope: 5,400 of 60,000 sampled before termination (rate
  too slow to justify completion; the sample located the dim-18 rung and
  no `W >= 3`).  GF(2) enumeration running: dim-10/14 basins exist in
  characteristic 2 as well.
  Semicontinuity
  note: on an irreducible parameter family the generic Ext-dimension is
  minimal, so coefficient perturbation inside a basin can never reach
  `W = 3`; the search must vary discrete shape (dimension, Betti/Loewy
  type, loop count).
- Cell (a) sweeps: all cyclic modules over quantum complete intersections
  `(x^a, y^b, yx - q xy)`, `(a,b)` up to `(5,2)/(4,3)/(3,3)`, six values
  of `q`, ~30 generator shapes each: `phi = 1` throughout.  Cyclic
  modules over commutative local self-injective algebras are excluded a
  priori: `Ext^1(M,M) ~ Ext^1(Omega M, Omega M)` and Marczinzik's
  two-sided-ideal theorem (1609.00588v1 Cor. 3.4) force `Ext^1 != 0`.
  The Gasharov--Peeva 2-generated pair modules over the Jorgensen--Sega
  algebra `A_alpha` (dim 12, verified self-injective in-engine) have
  self-Ext profile `[9, 8, 8, 8, ...]`, invariant under the twist and
  entry permutations tested: `phi = 1` there too.
- Erdmann arXiv:1511.01418 §4: the Liu--Schulz and Double Nakayama
  ext-finite modules have vanishing self-Ext exactly on `[2, infinity)`;
  the window start at 1 is the universal sticking point.
- Orbit-cover round (21:59 note, Python qpa boundary, GF(13)): cyclic
  homogeneous lifts over `Z_r` covers of QCIs are a closed stratum
  (1518 cases): pure-power lifts cap at `phi = 2r - 1` (cap-tie now
  VERIFIED at `r = 3`: base `x^4, y^2`, grading `(1,0)`, all six `q`
  orders — the family needs `s = r + 1`); binomial lifts realize
  q-twist orbits with Ext-support `i ≡ 0, 1 (mod p)`, `p` = twist
  order — arbitrarily deep internal gaps at fixed simple count,
  blocked only by one 1-dim class at `i = 1` (all 552 multi-term
  cases: `phi = 1`).  Structural reason recorded: the **modulus
  obstruction** — parameter families force `Ext^1 != 0` (Voigt), and
  the unbounded twist period lives on a modulus.  Exact `Ext^1`
  formula for cyclic `M = Lambda/wLambda` over local Frobenius bases
  proved (`{v : v·r-ann(w) ⊆ wLambda}/(Lambda w + wLambda)`).
  Triangular pair entanglements (736 cases): zero rigid.
- Trivial extensions of hereditary algebras are a closed cell (21:59
  note): windows of inflations obey the tau-orbit return formula
  `Ext^{2k} = Hom(M, tau^{-k}M)`, `Ext^{2k+1} = Ext^1(M, tau^{-k}M)`;
  wild Kronecker walls at `phi <= 2` (Euler form kills regulars,
  preprojective-diagonal Homs kill real roots); full Dynkin census
  (315 modules): max `phi` = `2s - 1` attained only by `A_s`
  (longest-arm law; D: `2(s-2)`; E6/E7/E8: 6/8/10), i.e. exactly the
  monomial optimum `2n - 2` — the known gendo-Nakayama attainers are
  `T(A_s)`-gendos in derived-orbit language.  Certified anchor:
  `End_{T(A_3)}(T ⊕ inflP_1)`: 4 simples, dim 19, domdim 6, gldim 6.
- Rank-two campaign checkpoint (2026-08-07, exploratory computation over
  `GF(2)`): no module rigid through degree three was found in the stated
  exact bounded cells of filtered parity covers, radical-cube-zero symmetric
  algebras, small Brauer configurations, or small dihedral/semidihedral/
  quaternion two-simple presentations; reproducible random samples over
  selected trivial extensions and quaternion cases were also negative.  The
  repeated best profile is `[0,0,*]`.  The generic trivial-extension
  converter, rather than the base construction, blocks the next Green/
  Kirkman--Kuzmanovich parameters.  Exact counts and non-exhaustive scope:
  `notes/2026-08-07-124756-rank-two-depth-three-hunt-checkpoint.md`.
- Kirkman--Kuzmanovich rank-two checkpoint (2026-08-07, `GF(2)`): for
  `Gamma=FiniteGlobalDimKirkKuz(GF(2),3)`, the connected symmetric algebra
  `T(Gamma)` has dimension `46`, two simples, and an indecomposable
  nonprojective module with verified self-Ext profile `[0,0,9,16]`.  A
  complementary base module with profile `[0,0,0,0]` inflates to profile
  `[0,75,25,1012]`, exposing the earlier Nakayama return.  The target remains
  open and the rank-two record remains `phi=3`.
  [`notes/2026-08-07-142007-kirk-kuz-rank-two-return-screen.md`](notes/2026-08-07-142007-kirk-kuz-rank-two-return-screen.md),
  [`results/yamdom-counterexample/kirk-kuz-rank2-phi3.md`](../../results/yamdom-counterexample/kirk-kuz-rank2-phi3.md).
- The Krah-surface trivial-extension sheaf stratum is also closed.  For the
  13-simple tilting algebra `Gamma` of `Bl_10(P^2)`, every indecomposable
  coherent sheaf gives a gradable module `X_E` over `T(Gamma)` whose first
  self-Ext occurs by degree 8.  Hence
  `End_{T(Gamma)}(T(Gamma) direct-sum X_E)` has 14 simples and dominant
  dimension at most 9; line bundles have the constant exact value 8.  This is
  a Riemann--Roch/Serre-orbit bound, not a finite census
  ([`phantom-counterexample:31`](../phantom-counterexample/CLAIMS.md#31-krah-surface-serre-orbit-return-bound)).

## Durable claims

- **Optimal-`2n-2` cover family (main result so far).**  The
  `Z_r`-covers of `K<x,y>/(x^{r+1}, y^2, yx - q xy)` (grading
  `deg x = 1, deg y = 0`) carry lifts `M_r = a_0 B_r` with
  `phi = 2r - 1`, giving connected non-self-injective algebras
  `C_r = End(B_r + M_r)` with `n = r + 1` simples and certified
  `domdim = 2n - 2`, `gldim` infinite — certified for `r = 2, 3, 4`
  (`n = 3, 4, 5`), fields as recorded; general `r` is now proved
  (`proved/agent`; the September 25 direct calculation repairs the old
  odd-degree sign gap and also proves the bound `phi<=2r-1` for every
  pure-power quotient, truncation exponent, and cyclic grading in this
  two-generator QCI family; see [claim 2](CLAIMS.md) and
  [the corrected proof](notes/2026-09-25-171708-pure-power-cover-bound-and-sign-correction.md))
  ([`notes/2026-07-21-145435-optimal-domdim-cover-family.md`](notes/2026-07-21-145435-optimal-domdim-cover-family.md),
  certificate `data/yamdom-counterexample/cover-family-optimal-domdim.json`).
  Concretely, at `r=3`, `q=1` over `GF(13)`, the 24-dimensional basic
  self-injective algebra `B_3` has three simples and the six-dimensional
  indecomposable nonprojective module `M_3=a_0B_3` has self-Ext profile
  `[0,0,0,0,2,2,...]`; hence it is rigid through degree four and first
  returns in degree five (`verified-computationally`;
  [`notes/2026-08-07-144639-rank-three-ext-four-goal-audit.md`](notes/2026-08-07-144639-rank-three-ext-four-goal-audit.md),
  [`../../results/yamdom-counterexample/rank3-ext1-4-witness.md`](../../results/yamdom-counterexample/rank3-ext1-4-witness.md)).
  Saturates the graded-cover cap at every `r`; novelty vs the
  gendo-symmetric Nakayama attainers not yet literature-checked.
- **Graded-cover rigid module (first find, now the `r = 2` member).**  The
  `Z_2`-cover `B` of `K<x,y>/(x^3, y^2, yx - q xy)` along
  `deg x = 1, deg y = 0` (dim 12, connected, self-injective, 2 simples)
  carries the indecomposable 4-dimensional module `M = aB` with
  `Ext^1(M,M) = Ext^2(M,M) = 0`, `Ext^3(M,M) != 0`, and
  `C = End_B(B + M)` is a 22-dimensional connected non-self-injective
  algebra with 3 simples, certified `domdim C = 4` and infinite `gldim`
  (`verified-computationally`: chars 0/13/101, `q = 1, 2, 3, 5` over `Q`;
  [`notes/2026-07-21-144459-graded-cover-rigid-module.md`](notes/2026-07-21-144459-graded-cover-rigid-module.md),
  certificate `data/yamdom-counterexample/cover-rigid-depth2-window.json`).
  Equals the monomial optimum `2n-2` at `n = 3` by a non-monomial,
  non-higher-Auslander mechanism; first depth-two window at two-simple
  self-injective bases.  Cover-cap heuristic: graded `Z_r`-covers give
  `phi < 2r`, so beating `2n-2` needs non-graded mechanisms (recorded in
  the note).
- `d_K(2) >= 3` for `K = GF(13), GF(101)` is witnessed by a second,
  structurally distinct local-base type: the 10-dimensional algebra
  `K<a,b>/(a^2, ab + ba + b^2 + b^2a + bab - ab^2)` with
  `Ext^1(D(A),A) = 0` and certified `domdim End_A(A + D(A)) = 3` at two
  simples (`verified-computationally`; exact scope and commands in
  [`notes/2026-07-21-135117-dim10-dual-regular-window-example.md`](notes/2026-07-21-135117-dim10-dual-regular-window-example.md),
  certificate in `data/yamdom-counterexample/dim10-dual-regular-window.json`).
  Over `Q` the same example still gives the older lower bound three, now
  subsumed by the Marczinzik cell-(a) record above.  The cell-(b) record
  target remains `W >= 3`.

## Current opportunities

The renewed campaign first seeks an isolated rank-drop construction whose
syzygies move through more than the two exceptional parameters of claim 3.
Finite extension fields can expose exceptional parameters missed over the
prime field. Nontrivial Nakayama automorphisms and genuinely nonperiodic
matrix resolutions remain candidates; no example with a longer initial
window has been established. Current probes and their limitations are in
[`ACTIVE.md`](ACTIVE.md). The earlier alternatives below remain available.

- **Extend the two-simple cell-(a) record.**  The next discriminating target is
  an indecomposable nonprojective module over a local self-injective algebra
  with `Ext^i(M,M)=0` for `1<=i<=3` (`phi_M>=4`), followed by a parametric
  mechanism with unbounded `phi_M`.  The explicit periodic resolution
  `x,yx,y,xy` identifies nonhomogeneous principal ideals as a new cell not
  covered by the earlier quantum-complete-intersection sweeps.
- **New primary theory target — the socle-defect conjecture for cell
  (b)**: for local non-self-injective `A` with `Ext^1(D(A),A) = 0`,
  conjecture `dim Ext^2(D(A),A) >= dim soc(_AA) * dim soc(A_A) > 0`
  (checked: dim-6 basin `4 = 2*2`, dim-10 basin `8 >= 4`; both basins
  have both socles 2-dimensional).  A proof gives `W <= 2` for ALL local
  algebras: answers Marczinzik--Owens Q-i negatively in full, forbids
  `n`-cluster tilting (`n >= 3`) over local algebras, and closes cell
  (b) at two simples (`domdim <= 3` for the `End(A + D(A))` family).
  Attack route: Auslander--Bridger (`W >= 3` iff `tau^{-1}(A)`
  reflexive) plus Hoshino's reflexivity theory — the Benson archive has
  `hi/hoshino/reflexive-modules-and-rings-with-self-injective-dimension-two.pdf`
  and `hi/hoshino/extension-closed-reflexive-modules.pdf`, plus his 1989
  rad-cube-zero methods.  Every future `W = 2` example is a test case.
- **Beat `2n-2` at `n = 3` (record target): `phi >= 4` over a
  2-simple self-injective base.**  The graded-cover mechanism achieves its
  cap `phi = 2r - 1 = 3` (certified; ties `2n-2`); every graded cover of
  every base tested (`x^s y^2` for `s = 3..6`, `x^3 y^3`) lands on the cap
  or below, all non-graded cyclic modules and ~450 relation deformations
  keep `phi in {1, 3}`.  Beating the bound needs a genuinely non-graded
  mechanism (Marczinzik--Owens beat it at `n = 2` exactly that way);
  the parked structured route is the general higher-preprojective/orbit
  construction.  Ordinary representation-finite two-simple self-injectives,
  the homogeneous trivial-extension shortcut, and periodic Green-hyperwalk
  mouth modules are uniformly obstructed; see `ACTIVE.md` and its linked
  notes.  Direct search should target non-cyclic entangled modules rather than
  repeat those closed families.
- **New primary route — the `nu`-return-time hunt at 2 simples.**
  By the 21:59 reduction, `phi` of a `T(A)`-gendo generator equals the
  Nakayama-orbit Hom-return time of an exceptional-type object in
  `D^b(mod A)`.  Hereditary `A` is walled (Dynkin longest-arm law
  `<= 2s - 1`; wild `<= 2`), but both walls are hereditary phenomena.
  Target: 2-simple algebras `A_g` of large finite `gldim` with
  exceptional objects whose `nu`-orbits stay Hom-clear for `~ gldim`
  steps; success gives unbounded `domdim` at `n = 3` = counterexample.
  A uniform return bound would instead prove this cell of `YamDom` at
  `n = 3`.  First test families: cyclic Nakayama with relation
  patterns of growing `gldim`, Green/Kirkman--Kuzmanovich-type
  2-simple examples.  Machine test is cheap (windows of inflations
  over `T(A)`, tooling in
  `experiments/yamdom-counterexample/orbit-cover-python-qpa/`).
  [`Z_r`-cover cap-tie at `r = 3` is resolved — verified, see the
  21:59 note; overshooting the cap within cyclic/pair cover lifts is
  excluded at the swept scope.]
- The Krah surface does not supply a shortcut to this return-time route:
  coherent sheaves are uniformly bounded by the cross-thread P11 theorem,
  and autoequivalences preserve the whole Serre-orbit profile.  Only a
  genuinely derived rigid family not generated from a fixed sheaf/object by
  autoequivalences remains unclosed there.
- **Literature novelty checks**: (i) the graded-cover rigid module and its
  `domdim = 4`, infinite-`gldim` End algebra (against Darpö--Iyama
  `n`-representation-finite self-injective classification and the
  gendo-symmetric literature); (ii) the dim-10 `W = 2` basin.  If new,
  these are two publishable observations.
- Cell (b) at two loops: walled at `W = 2` (two basins, ~25k candidates,
  chars 0/3); remaining routes are a `W <= 2` proof via the
  Auslander--Bridger reformulation (`W >= 3` iff `tau^{-1}(A)` reflexive)
  and Asashiba's 1991 paper (not on arXiv/Benson; his noncommutative
  rad-cube-zero example with `W = 2` predates Geuenich--Marczinzik per the
  zbMATH review).  Hoshino 1989 proves `W <= 2` for `rad^3 = 0`; the open
  territory is exactly `rad^3 != 0`.
- Earlier cell-(a) sweeps of cyclic modules over commutative bases remain
  excluded by proof (14:10 note), and the previously searched
  quantum-complete-intersection/pair cells gave `phi = 1`; the new
  noncommutative principal ideal has `phi=3` and lies outside those cells.
  The QF-ring
  escape (Schulz 1994's rigid module over `K<x,y>/(x^2,y^2,yx-rho*xy)`,
  `K = L((T))`) is blocked finite-dimensionally by centralizer-index
  finiteness — recorded as a mechanism obstruction.
- Structural addenda (this round): both `W = 2` basins share
  `(Betti_0, Betti_1) = (2, 2)` for `D(A)` and are non-gradable (no
  nontrivial grading makes their relations homogeneous) — exactly what
  evades the graded cap; and covers cannot serve cell (b): for a
  non-self-injective base the cover doubles the simple count through the
  injectives, so cover windows `< 2r` fall strictly below `2n - 2`.
  Cell (b) is irreducibly non-graded territory.
- Tensor products are a closed route (this round): by Kuenneth over a
  field, `Ext^n(D(A + A'), ...)` contains the `Hom`-corner terms
  `Hom(DA,A) tensor Ext^j(DA',A')`, and `Hom(DA,A) != 0` always over a
  local algebra (top-to-socle maps), so `W(A tensor A') =
  min(W(A), W(A'))`; likewise `phi(M boxtimes M') = min(phi, phi')` in
  cell (a) via the `End`-corner.  Windows can never be added by tensor
  constructions; the identity/Hom corner of Kuenneth is the conjecture's
  basic defense.  Complement: tensoring with a self-injective local
  factor `B` preserves the window exactly (`W(A tensor B) = W(A)`, all
  `Ext^{>=1}(D(B),B)` vanish), so the `W = 2` stratum propagates to
  every loop count and dimension `6m`/`10m` — the first three-loop
  `W = 2` hits of the mass3b sweep are exactly such tensors
  (`A_MO tensor k[c]/(c^m)`, `dim Ext^2 = 4m`), not new basins.
- Unboundedness (the actual target) requires windows growing faster than
  simple count; all known and newly found mechanisms are linear-capped.
  The structural question to attack: can the graded-cap argument be made
  into a THEOREM for general self-injective algebras (would prove
  YamDom-type bounds for large classes), or does its failure mode for
  non-graded algebras point at the counterexample?
- Housekeeping: random-broad-2 finished (20k candidates: 101 `W = 2`,
  96 dim-6 + 5 dim-10, no `W >= 3`; 1517 3-loop Groebner timeouts remain
  unresolved scope); rerun the 76 mass2 timeouts.
