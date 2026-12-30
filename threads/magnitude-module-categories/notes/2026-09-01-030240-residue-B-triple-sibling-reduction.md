# Residue (B) reduces to the no-triple-sibling lemma

Date: 2026-09-01T03:02:40+09:00

Agent: Claude (Fable 5)

## Scope and status

Residue `(B)` of the rebuilt degree audit (at most two adjacent
sibling covers at a `(0,3)` mesh, counting both polarities) is
reduced to a single mesh-local lemma and its dual.  Reduction
`proved/agent`; the lemma itself is open, unobserved in all 9,978
three-middle meshes (the sibling census found only single pairs).

## Consolidated status (2026-09-01T05:29)

Six passes accumulated below.  Current state of Lemma B':

```text
CLOSED   Case II, both charges simple: impossible (Claims 95+98:
         forced dim Ext^1(C,D) >= 2 vs quiver rigidity <= 1).
CLOSED   twist-3 danger stratum: sibling-free (Claim 96).
PLATFORM (P4)/(P5) direct-sum identities; Case I/II dichotomy;
         Case II two-letter rigidification (D, D+D, C, C+C, all
         middles in one Ext-pencil line); common-W factoring
         (unconditional for nonsimple charges, Claim 97-supported
         for simple); Aut-lifting along minimal right a.s. epis;
         injective-charge multiplicity law
         mult_S(top tau X) = 2 mult_S(top X) - 3; local-end
         vacuity; top-multiplicity bound.
OPEN     Case I (independent hyperplanes, mult >= 3).
OPEN     Case II nonsimple branch (corridor lever REFUTED:
         branching is generic at depth one).
OPEN     pair-charge simplicity (both real pairs measure simple
         extremal; no proof).
REFUTED  shortcuts: tau-shift anchor identities; sibling anchors
         as owned one-meshes; top-injectivity anchor invariant;
         projective-target exclusivity; boundary-pair route;
         corridor lever; unanchored-singleton (Conjecture U).
```

Measured witnesses remain exactly two sibling pairs (both s5,
strict, simple extremal charges); triples unobserved in ~10^4
three-middle meshes over all strata.

## Reduction

Claim 31's factor orders are TOTAL, so cover pairs among a mesh's
same-charge arms are adjacencies in a chain: three same-charge arms
yield at most two covers, and two covers on one polarity force ALL
THREE arms of that side to carry one charge (two cover pairs among
three arms share an arm, so the charges coincide).  Hence per
polarity the cover count is at most 1 unless the side is a full
triple.  Consequently:

**Lemma B' (open).**  At a `(0,3)` mesh, the three monic lower arms
cannot have pairwise isomorphic cokernels.  (Dual: the three epic
upper arms cannot have pairwise isomorphic kernels.)

Lemma B' and its dual give at most one sibling cover per polarity,
so at most TWO total — exactly the audit's requirement.  The
observed sibling meshes (two in scope, each with one lower pair and
one upper pair, type `(0,3)`) sit on the allowed boundary.

## Platform facts (proved tonight)

Let `0 -> T -> B_1+B_2+B_3 -> X -> 0` be a `(0,3)` mesh: all uppers
`a_i` epic with kernels `K_i`, all lowers `b_i` monic with images
`B_i <= X`.

1.  `B_i + B_j = X` for every pair (the column identity
    `X/(B_i + B_j) ~ coker(a_l)` vanishes since `a_l` is epic), and
    `K_i ∩ K_j = 0` (the identity `ker(b_l) ~ K_i ∩ K_j` with `b_l`
    monic).
2.  **Intersection identity.**  `t |-> b_i a_i(t)` induces a
    canonical isomorphism `K_l ~ B_i ∩ B_j` ({i,j,l} = {1,2,3}):
    it lands in the intersection by the mesh relation, is injective
    because `K_l ∩ K_i = 0`, and dimensions match by exactness.
    In particular `B_j` is an extension of `C_i := coker(b_i)` by
    `K_l` in two ways (`B_j/(B_i ∩ B_j) ~ X/B_i`).
3.  Under the triple-sibling hypothesis (all `coker(b_i) ~ C`): all
    `dim B_i` and all `dim K_i` coincide, and the three occurrences
    are consecutive in `C`'s total mono order, giving
    `q_2 = q_1 s`, `q_3 = q_2 t` with `s, t` NON-UNITS of `End X`
    (units would identify order elements).  Since `X` is the end of
    an almost split sequence, every non-unit of `End X` factors
    through the minimal right almost split map: `s = sum_i b_i g_i`
    with `g_i : X -> B_i`.  Composing with `q_1 b_1 = 0` yields

    ```text
    q_2 = (q_1 b_2) g_2 + (q_1 b_3) g_3,
    ```

    where `q_1 b_j : B_j ->> C` are epis with kernels `~ K_l` by
    item 2.  The candidate contradiction: iterate through
    `q_3 = q_1 s t` with `s t` in `rad^2`, against the boundedness
    of the radical filtration of `Hom(X, C)` and the three arms'
    irreducibility.  Not closed tonight.

## Strictness verified, and the local-end vacuity proposition

The two sibling meshes in scope both live in the `s5` stratum (probe
`pair_relations`): `s5_S5_11.12.32_rad3` mesh 10 carries one lower
pair, `s5_S5_11.21.23_rad3` mesh 28 one upper pair, and BOTH pairs
are strictly one-way comparable (`(True, False)` factorizations) —
same-target sibling occurrences are genuinely ordered, through a
radical endomorphism of `X`, not tied.  Item 3's framing is
confirmed by data.

**Proposition (local-end vacuity).**  If the end `X` of a `(0,3)`
mesh has simple top (equivalently `End`-local image behavior:
every non-unit endomorphism lands in `rad X`), then no sibling
cover exists at the mesh at any distance.  *Proof.*  A strict
relation gives `q_2 = q_1 s` with `s` a non-unit endomorphism of
`X`.  A non-unit endomorphism of a finite-length module is not
epi, and if `s(X) + rad X = X` then `s(X) = X` by Nakayama; with
`top X` simple every proper submodule lies in `rad X`, so
`s(X) <= rad X`.  Since epimorphisms map radicals onto radicals,
`C = q_2(X) = q_1(s(X)) <= q_1(rad X) = rad C`, forcing `C = 0`.  ∎

So residues `(B)` and `(C)` are vacuous at local-topped mesh ends;
the surviving cases (like the two `s5` witnesses) have `X` with
decomposable top, and there `s(X)` covers `C` through a proper
submodule.  Lemma B' should therefore be attacked through the
top-decomposition of `X` against the three-fold sum structure
`B_i + B_j = X`.

## Top-multiplicity corollary

At any `(0,3)` mesh with a sibling pair (i, j): passing
`B_i + B_j = X` to tops gives subspaces `Bbar_i` of the semisimple
`top X` with `top X / Bbar_i ~ top C` and `Bbar_i + Bbar_j = top X`,
so every simple `S` in `top C` (multiplicity `c`) appears in
`top X` with multiplicity at least `2c`.  In particular a
sibling-bearing end `X` always has decomposable top — re-deriving
the local-end vacuity — and the triple-sibling case adds NO further
top constraint (three pairwise-summing subspaces are as free as
two), so Lemma B' cannot be settled on tops alone; the order chain
`q_3 = q_1(st)` with `st` in `rad^2 End X` is the remaining lever.

## Direct-sum quotient identities and the triple-case dichotomy

Appended 2026-09-01T04:22 after a second structural pass.

**General identities (any `(0,3)` mesh, charges `C_i = coker(b_i)`,
`K_i = ker(a_i)`, no sibling hypothesis).**

4.  `X/(B_i ∩ B_j) ~ C_i + C_j` (direct sum): the images
    `B_i/(B_i ∩ B_j)` and `B_j/(B_i ∩ B_j)` intersect trivially and
    sum to `X/(B_i ∩ B_j)`, and `B_i/(B_i ∩ B_j) ~ X/B_j = C_j`.
5.  `T/(K_i + K_j) ~ C_l` for `{i,j,l} = {1,2,3}`: `a_i` induces
    `T/K_i ~ M_i`, carries `K_j` onto the submodule of `M_i`
    matching `B_i ∩ B_l` under `b_i` (mesh relation), and
    `B_i/(B_i ∩ B_l) ~ X/B_l = C_l`.  Dimension check is exact:
    `dim T - k_i - k_j = c_l` from `dim T = 2 dim X - (c_1+c_2+c_3)`
    and `k_i = dim X - (c_1+c_2+c_3) + c_i`.  So EVERY arm cokernel
    of a `(0,3)` mesh is canonically a quotient of `tau X`, with
    kernel the direct sum of the other two upper kernels.  (Note
    `K_i ∩ K_j = 0` makes the sum direct.)

**Triple-sibling dichotomy.**  Assume all `C_i ~ C` and set
`Phi = (q_1, q_2, q_3) : X -> C^3`, `D = ker Phi = B_1 ∩ B_2 ∩ B_3`.
Each pair `(q_i, q_j) : X -> C^2` is onto (item 4), so
`dim D >= dim X - 2c` is forced down to the window
`dim X - 2c - c <= ... `; precisely `k >= dim D >= k - c` where
`k = dim X - 2c` is the common pairwise-intersection dimension.

- **Case II (`dim D = k`).**  Then `D` EQUALS every pairwise
  intersection `B_i ∩ B_j`, `X/D ~ C + C`, the three images `B_i/D`
  are pairwise-complementary `C`-lines, and
  `q_3 = phi q_1 + psi q_2` with `phi, psi` AUTOMORPHISMS of `C`
  (the image of `Phi` is the graph of `(phi, psi) : C^2 -> C`).
  Pushing the mesh relation `sum b_i a_i = 0` into `X/D` gives
  `iota_1 p_1 + iota_2 p_2 + iota_3 p_3 = 0` where
  `p_i : T ->> C` are the item-5 quotients and `iota_i` the line
  inclusions; reading coordinates in `X/D = L_1 + L_2` yields
  `p_1 = -phi p_3`, `p_2 = -psi p_3`.  Hence the three quotients
  are `Aut(C)`-proportional with a COMMON kernel
  `N = K_2 + K_3 = K_1 + K_3 = K_1 + K_2` (`dim N = 2k`): all three
  `K_i` lie inside one submodule `N`, pairwise intersecting `0` and
  pairwise summing to `N`, and `T/N ~ C`.  The almost split
  sequence is then a layered extension of the `C`-level sequence
  `0 -> C -> C^3 -> C^2 -> 0` (Euler shape, maps `(delta_i)` and
  `(iota_i)`) by the `K`-level sequence `0 -> N -> D^3 -> D -> 0`.
- **Case I (`dim D < k`).**  Then simultaneously for every labeling
  `q_l(B_i ∩ B_j) ~ (B_i ∩ B_j)/D != 0`: each pairwise
  intersection (a copy of `K_l`) maps onto a nonzero submodule of
  `C` under the third quotient.

Neither case is closed tonight, but Case II is now maximally rigid:
one submodule `N < T` carrying three interchangeable `K`-lines, one
submodule `D < X` under three interchangeable `C`-lines, and all
three middles isomorphic to extensions of `C` by the SAME `D`
(`M_i ~ B_i`, `B_i/D ~ C`).  The remaining lever candidates: (a)
the middles `M_1, M_2, M_3` are pairwise NON-isomorphic vertices of
the AR quiver while all being extensions of `C` by `D` inside the
`Ext^1(C, D)`-pencil — a multiplicity/rigidity clash if the AR
quiver of a representation-finite algebra admits no double arrows
in scope; (b) a Claim-92-style scalar-line argument on the pencil
`B_lambda = ker(gamma q_1 + delta q_2)`, all of quotient `C` and
dimension `dim M`.

## Second pass: the two-letter shape of Case II

Appended 2026-09-01T04:38 after importing Claim 31's
indecomposability into the dichotomy.

1.  **Both charges are indecomposable.**  Krause's kernel theorem
    (Claim 31) makes every arm cokernel and kernel indecomposable.
    In Case II the common upper kernel `D ~ K_i` is therefore
    indecomposable, so `N = K_i + K_j ~ D + D` (direct), and the
    configuration collapses to a self-dual two-letter shape:

    ```text
    X:  0 -> D   -> X -> C + C -> 0   (three C-lines lift to B_i)
    T:  0 -> D+D -> T -> C     -> 0   (three D-lines are the K_i)
    M_i: 0 -> D  -> M_i -> C   -> 0   (indecomposable extensions)
    ```

    The three lines on each side are three DISTINCT points of the
    projective line over the residue field.  (Over GF(2) the line
    has exactly three points, so a Case II mesh would use up the
    whole pencil on each side.)
2.  **Ext-class relation.**  Writing `E = (f_1, f_2)` for `X` in
    `Ext^1(C + C, D)`, the middle classes are `e_1 = f_1`,
    `e_2 = f_2`, `e_3 = f_1 phi + f_2 psi`, all NONZERO (a zero
    class would decompose the middle).  On the `T`-side all three
    classes come from the single class of `T` in `Ext^1(C, D + D)`
    via the three line projections `D + D -> D`.
3.  **Case II violates the dual lemma at the same mesh**: the three
    epic uppers have pairwise isomorphic kernels `~ D`.  So Lemma
    B' and its dual jointly reduce to killing Case I and one
    self-dual double-triple configuration.
4.  **Anchor fork (Claim 31) on the shared charges.**  Either the
    mesh ending at `C` is a one-mesh (`alpha(C) = 1`), or `C` is
    simple, cotorsionless, and ALL THREE quotient maps `q_i` factor
    through injectives.  Dually for `D`: either the mesh starting
    at `D` has one middle, or `D` is simple, torsionless, and all
    three kernel inclusions `K_i -> T` factor through projectives.
    These are the same one-mesh anchor objects as Claim 93's radeq
    mechanism — residues (A) and (B) share their machinery.
5.  **(0,3)-specificity is essential.**  In the 3-Kronecker algebra
    the preprojective meshes `0 -> P_0 -> P_1^3 -> P_2 -> 0` are
    `(3,3)` triples: three literally equal middles (a triple
    arrow), isomorphic cokernels by the `GL_3` symmetry.  Types
    `(3,3)`/`(0,0)` thus admit sibling triples over rep-infinite
    algebras, and any proof of Lemma B' must use the mixed
    polarity of `(0,3)` (epic tops against monic bottoms), not the
    sibling structure alone.
6.  **Sub-case split via multiplicity.**  Case II splits into IIa
    (two middles isomorphic — a multiple arrow in the AR quiver)
    and IIb (pairwise non-isomorphic middles on one Ext-pencil
    line).  IIa is excluded by multiplicity-freeness of rep-finite
    AR quivers (Bautista; IMPORT AUDIT PENDING — candidate
    cover-free proofs: Happel-Preiser-Ringel subadditive functions
    or Liu degrees; empirically 0 repeated middles in 482 meshes
    of the two cyclic families and none in the acyclic corpus).

Remaining open kernel of Lemma B': Case I (`q_l(B_i n B_j) != 0`
for all labelings) and Case IIb.

## Third pass: the witnesses' charges are simple-extremal, and Case II falls for simple charges

Appended 2026-09-01T04:46 after the discriminator probe
(`verify_sibling_pair_discriminators.py`).

**Measured (both in-scope sibling pairs, algebra AND terminal
level).**  Lower pair (S5_11.12.32_rad3, mesh end dim 9): shared
charge `C` is SIMPLE INJECTIVE with `alpha(C) = 1`; the pair's
intersection is NOT inside the third arm's kernel
(`dim(Bx n By) = 7`, triple `= 4`) and maps ONTO the third charge
(dim 3).  Upper pair (S5_11.21.23_rad3, mesh end dim 13): shared
kernel charge is SIMPLE PROJECTIVE; `dim(Kx + Ky) = 2`, triple
`= 5`.  Pattern: sibling charges are simple and extremal (injective
on the mono side, projective on the epi side), and both real pairs
sit in the Case-I-like position relative to their third arm.

**Proposition A (no parallel non-loop arrows).**  A rep-finite
bound path algebra `kQ/I` (`I` admissible) has no two parallel
arrows `u -> v` with `u != v`.  *Proof.*  On a representation
supported on `{u, v}` with every arrow except the two parallel ones
acting by zero, every path of length >= 2 acts by zero (two
consecutive arrows from the parallel pair would need
`v = target = source = u`), so every relation vanishes and the full
Kronecker module category embeds — infinitely many isoclasses.  ∎
(CORRECTED in the fifth pass: the claim that loops can double in
rep-finite algebras was wrong — `k[x,y]/(xy, yx, x^2, y^2)` is the
TAME dihedral algebra, representation-infinite, as its
never-exhausting knitting run confirms.  Proposition A' below
closes the loop case too.)

**Proposition B (two-generator collapse).**  Over a rep-finite
bound path algebra there is NO indecomposable `X` with
`rad X ~ S_v` simple and `X/rad X ~ S_u + S_u`, for `u != v`.
*Proof.*  `rad^2 X = 0` (Nakayama on the 1-dim radical), so
`rad X = g_1 A' + g_2 A'` through arrows at `u` landing in the
`v`-component: only the single `u -> v` arrow `alpha` (Prop A) can
act nonzero.  If `g_1 alpha = 0` then `k g_1` splits off (every
other arrow lands outside `rad X`); otherwise
`g_2 alpha = lambda g_1 alpha` and `g_2 - lambda g_1` spans a
splitting simple summand.  Either way `X` decomposes.  ∎

**Corollary (Case II with simple charges, distinct vertices, is
vacuous).**  In Case II with `C` and `D` both simple and
`C !~ D`: `X/D ~ C + C` semisimple forces `rad X <= D`, and
`rad X = 0` would make `X` semisimple decomposable, so
`rad X = D` and `X` is exactly Proposition B's shape —
contradiction.  No mesh input beyond the Case II module shape is
used.  ∎

**Consequences.**

- Combined with the second pass (Case II forces the upper kernels
  into an isomorphic triple of charge `D`), Case II is CLOSED
  conditional on one open item: sibling-pair shared charges are
  always simple (the witnesses agree; Claim 31's fork is the
  natural lever: a nonsimple charge has a one-mesh anchor and all
  three quotients factor through its single arm).  The loop
  subcase `C ~ D` was closed by the fifth pass (Proposition A').
- With `C` simple, the whole triple lives in `top X`: every
  `B_i` contains `rad X`, the three columns are hyperplanes `H_i`
  of the `S`-isotypic part of `top X`, and the dichotomy becomes
  linear algebra — Case II iff the three hyperplanes lie in a
  pencil (forced when the multiplicity is 2), Case I iff they are
  independent (multiplicity >= 3).  Case I with `C` simple
  injective is the surviving configuration to attack; the s5
  witnesses realize its pair-shadow.

## Fifth pass: no double loops either — simple-simple Case II closed outright

Appended 2026-09-01T04:57, correcting a pass-three error.

**Proposition A' (no double loops).**  A representation-finite
bound path algebra has no vertex with two loops.  *Proof.*  Let
`x, y` be loops at `u` and pass to the quotient
`Lambda_u = Lambda / <e_v : v != u>` (kill all other vertices; the
loops survive as independent radical generators since every path
through another vertex dies).  `Lambda_u` is local; quotient
further by `rad^2` and by a complement of `span(x, y)` in the
radical (any subspace of a square-zero radical is an ideal) to
reach `k<x,y>/(x,y)^2`.  That algebra carries the classical
infinite family `M_lambda` (dim 2: `x` acts by `[[0,1],[0,0]]`,
`y` by `[[0,lambda],[0,0]]`), pairwise non-isomorphic
indecomposables — representation-infinite.  Module categories of
quotients embed fully, so `Lambda` is representation-infinite.  ∎
(The pass-three aside claiming `k[x,y]/(xy, yx, x^2, y^2)` is a
rep-finite string algebra was WRONG: dihedral zigzag strings are
unbounded, the algebra is tame — its knitting run does not
exhaust.  Nothing else relied on it.)

**Corollary.**  With Proposition A: `dim Ext^1(S, S') <= 1` for
ALL pairs of simples over a rep-finite bound path algebra.
Combined with Proposition C (`Case II => dim Ext^1(C, D) >= 2`):
**Case II with both charges simple is impossible — no residual.**

An alternative mesh-level route to the same corollary, recorded
because the technique is new and reusable: in the loop-vertex case
every term of the Case II almost split sequence is supported at
`u` alone, the support-`u` subcategory is exactly
`mod Lambda_u` (support is a dimension-vector condition, so it is
closed under extensions), and a Lambda-almost-split sequence all
of whose terms lie in `mod Lambda_u` is almost split THERE (the
factoring maps of the right- and left-almost-split tests are maps
between `Lambda_u`-modules).  So a Case II mesh at a loop vertex
would hand a local rep-finite algebra a three-middle almost split
sequence.  **Proposition D (a.s. restriction to idempotent-cut
quotients)** is this middle step, independent of Case II.

## Fourth pass: the Ext bound and the corridor connection

Appended 2026-09-01T04:50.

**Proposition C (Case II needs a 2-dimensional Ext space).**  In
Case II write the class of `0 -> D -> X -> C + C -> 0` as
`(f_1, f_2)` in `Ext^1(C, D)^2`.  If `f_1, f_2` were k-linearly
dependent, an automorphism of `C + C` would kill one coordinate
and split off a direct summand `C` of `X` — contradicting
indecomposability.  Hence `dim_k Ext^1(C, D) >= 2`.  (The T-side
class in `Ext^1(C, D + D)` gives the same bound dually.)  For
simple charges this recovers the double-arrow residual at once:
`dim Ext^1(S_u, S_v) >= 2` means parallel arrows, impossible for
`u != v` (Proposition A), leaving only the double-loop vertex.  ∎

**Census extension.**  The lightweight sibling scanner found ZERO
sibling sides in: hereditary `E6` (two orientations), `E7`, `E8`,
`D5`, `D6` (37 three-middle meshes — the E-series had been missed
by the earlier timeout-shortened Dynkin run, and it is exactly
where `dim Hom >= 2` phenomena live), the nonstandard family
m = 2..5, its standard partner, and the twist-3 crowns s = 1..4.
Every sibling known remains one of the two s5 pairs, both with
simple extremal charges.

**Corridor connection (nonsimple branch).**  By the AR formula
`Ext^1(C, D) ~ D Hombar(D, tau C)`, Proposition C demands two
independent stable maps `D -> tau C`.  If `D` is nonsimple, Claim
31 makes the almost split sequence STARTING at `D` a one-mesh, so
every non-split-mono map out of `D` factors through its single
irreducible `D -> W'`; if `C` is nonsimple, the mesh ending at `C`
is a one-mesh and every map onto `C` factors through `W ->> C`.
Two independent maps `D -> tau C` must therefore navigate a ladder
of single arrows until it BRANCHES — a mesh with two or more
middles on the corridor between `D` and `tau C`.  Case II's
nonsimple branch is thus a statement about the same tau-corridors
as `(L4)`'s thin-orbit law: no branching corridor, no Case II.
This is the designated lever for the nonsimple branch.
CORRECTED (same morning, anchoring-note corridor probe): the
corridor from an upper kernel branches after exactly ONE one-mesh
step in all 72 in-scope cases, so the branching requirement is
generically satisfied and obstructs nothing; the nonsimple branch
remains open with no corridor lever.

## Injective-charge multiplicity law (toward Case I)

Appended 2026-09-01T05:07.  When the shared charge is a simple
INJECTIVE `S` (the witness pattern), applying `Hom(-, S)` to the
almost split sequence is exact (`Ext^1(X, S) = 0`), giving the
exact law

```text
mult_S(top tau X) = 2 mult_S(top X) - 3
```

at any triple-sibling `(0,3)` mesh with charge `S`, and
`mult_S(top M_i) = mult_S(top X) - 1` for each middle.  Case I
demands `mult_S(top X) >= 3` (three independent hyperplanes),
Case II is the pencil case `mult_S(top X) = 2` — where the law
forces `mult_S(top tau X) = 1`, consistent with the Case II
structure `T/N ~ C`.  The Case I kill should play these
multiplicities against the strict order chain `q_3 = q_1 s t`; not
closed tonight.

## Scope caution: the twist-3 stratum (RESOLVED same night)

The order-3 symmetry that a triple sibling imitates is realized
globally by self-injective algebras of Riedtmann type
`(D_4, s, 3)`.  Those algebras are outside Claim 30/31 scope (they
have nonsimple projective-injectives), but their DK-terminal states
are IN scope, and no stratum searched so far contained them.
RESOLVED (note 2026-09-01-043038): for s = 1..4 the crown
presentations have NO sibling pair or triple at any 3-middle mesh,
at either level — the admissible twist acts at tau-distance `5s`,
never identifying same-mesh charges.  Lemma B' stands unthreatened
in its danger stratum.

## Canonical implications

- `(L3)`'s residue `(B)` is now one lemma (plus duality) instead of
  a four-case count.  Its shape — three isomorphic-quotient
  submodules pairwise summing to `X` with pairwise-trivially
  intersecting complements — is a close cousin of Claim 92's Lemma
  B configuration (isotypic sections), suggesting the End-action
  analysis as the common engine.
- The intersection identity (item 2) holds at EVERY `(0,3)` mesh
  and should feed the `(NS)` lower-arm analysis as well: the
  bridges `B_i -> C_j` of Claim 74 have kernels `~ K_l`.
