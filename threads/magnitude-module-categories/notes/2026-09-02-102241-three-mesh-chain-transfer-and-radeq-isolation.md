# Occurrence-chain top transfer and radeq leak isolation at (3,3) meshes

Date: 2026-09-02T10:22:41+09:00

Agent: Claude (Fable 5.1)

## Scope and status

Structure theory for the columns of a `(3,3)` mesh whose upper
cokernel is simple, aimed at residue `(A)` (three leaks at one
`(3,3)` mesh).  Propositions 1--3 and Theorem 5 are `proved/agent`
under the stated hypotheses; Proposition 4 is `proved/agent`;
the censuses are `verified-computationally` on the 153-algebra audit
strata, the 75-algebra GF(2) relation corpus, and all 328
positive-definite seven-point incidence algebras.  Lemma Y' is an
exact empirical law (not proved) that would close residue `(A)`.
Nothing uses coverings, hammocks, or von Hoehne.

Notation.  `h_c(M) = dim Hom(M, S_c)`, the multiplicity of `S_c` in
`top M`; `s_c(M) = dim Hom(S_c, M)`.  For a vertex `x`, `T_x` is the
multiset of targets of arrows starting at `x`, `n_c^{(x)}` the number
of arrows `x -> c`, `n_x = |T_x| = length(top rad P_x)`.  A *column*
`(a: A -> B)` is a monic upper arm of an almost split sequence with
simple cokernel `S_x`; it is *radeq* when `B = P_x`.

## Proposition 1 (two-mesh cokernel transfer)

*Let `0 -> M' -(alpha,beta)-> M (+) N' -(a,e)-> N -> 0` be almost
split with `a` a monomorphism.  Then `beta` is a monomorphism and
`coker beta ~ coker a`.*

Proof.  `a alpha = -e beta`; if `beta(t) = 0` then `a alpha(t) = 0`,
so `alpha(t) = 0`, and `t = 0` since `(alpha, beta)` is mono.  The
square is a pushout, and parallel arrows of a pushout square have
isomorphic cokernels.  QED

## Proposition 2 (two-mesh top transfer)

*In the setting of Proposition 1, for every simple `S_c`:*

```text
h_c(M) - h_c(N) = h_c(M') - h_c(N')       if M' !~ S_c,
h_c(M) - h_c(N) = h_c(M') - h_c(N') - 1   if M' ~ S_c.
```

Proof.  Apply `Hom(-, S_c)`: `0 -> Hom(N,S_c) -> Hom(M (+) N', S_c)
-> Hom(M', S_c)`.  The last map is surjective when `M' !~ S_c`
(every map `M' -> S_c` is then not a split mono and factors through
the left almost split map) and is zero when `M' ~ S_c` (a nonzero
map `S_c -> S_c` is an isomorphism, and the source map is never a
split mono).  QED

## Proposition 3 (occurrence chains and chain transfer)

Let `(a: A -> B)` be a column with cokernel `S_x` and `B`
nonprojective.  Put `M_0 = A`, `N_0 = B`.  While `N_k` is
nonprojective and `alpha(N_k) = 2`, let `M_{k+1} = tau N_k` and let
`N_{k+1}` be the middle summand of the mesh at `N_k` other than
`M_k`.  By Proposition 1, `M_{k+1} -> N_{k+1}` is a column with
cokernel `S_x` (the *chain* of occurrences of `S_x`).  `alpha(N_k) = 1`
is impossible (the sink map would be the proper mono `M_k -> N_k`).
*If the chain reaches a projective `N_m`, then `N_m = P_x`,
`M_m = rad P_x` is indecomposable, and for every `c != x`:*

```text
h_c(A) - h_c(B) = n_c^{(x)} - #{ 1 <= k <= m : M_k ~ S_c }.
```

*In particular, if no rung `M_k` (`k >= 1`) is a simple in `T_x`,
then `top A` contains `top rad P_x` with multiplicities and the map
`psi: rad P_x -> A` describing the extension `B` induces an injection
`top rad P_x -> top A`.*

Proof.  A projective `N_m` with `N_m / M_m ~ S_x` simple is local
with top `S_x`, so `N_m = P_x` and `M_m = rad P_x`.  Iterate
Proposition 2 from `h_c(rad P_x) - h_c(P_x) = n_c^{(x)}`.  QED

## Proposition 4 ((3,3) socle and cosyzygy structure)

*At a `(3,3)` mesh `0 -> A -> B_1 (+) B_2 (+) B_3 -> X -> 0`:*

1. *`soc B_j ~ soc A` for each `j`, `soc X ~ soc A (+) soc A`, and each
   `A -> B_j` is an essential extension; hence `B_j` embeds in `I(A)`
   over `A`.*
2. *Writing `pi: I(A) -> Omega^{-1}A`, the middles are
   `B_j = pi^{-1}(gamma_j)` for the three submodules
   `gamma_j = coker(a_j)` of `Omega^{-1}A`, and the mesh is the
   pullback of `0 -> A -> I(A) -> Omega^{-1}A -> 0` along the map
   `f: X -> Omega^{-1}A` with `f b_j = pi|_{B_j}`.*
3. *If column 1 has simple cokernel `S_x`: `X / b_1 a_1(A) ~ S_x (+) c_1`
   with `c_1 = X/B_1`; `dim Ext^1(S_x, A) = h_x(X)`; and when
   `h_x(X) = 1`, `Ext^1(S_x, B_1) = 0`, so `S_x` is not in
   `top(tau^- B_1)`, while `S_x` lies in `top(tau^- B_2)` and
   `top(tau^- B_3)`.*

Proof.  (1) `s_c(X) = sum_j s_c(B_j) - s_c(A)` by the right almost
split property, and `s_c(X) >= s_c(B_i) + s_c(B_j)` for `i != j`
because the middle images intersect trivially in `X` (Claim 93);
hence `s_c(B_j) <= s_c(A)`, with equality as `A` embeds in `B_j`.
(2) The non-split mono `A -> I(A)` factors through the left almost
split map, giving a map of extensions with identity on `A`, so the
mesh is a pullback; the induced `B_j -> I(A)` is injective by (1).
(3) `X = B_1 + (B_2 (+) B_3)` with `B_1 cap (B_2 (+) B_3) = b_1 a_1(A)`
gives the splitting.  `Ext^1(S_x, A) ~ D Hombar(A, tau S_x) ~
D Hom_underline(X, S_x) = D Hom(X, S_x)` since `tau` is an
equivalence of stable categories and no map `X -> S_x` factors
through a projective unless `X ~ P_x`.  The long exact sequence of
`0 -> A -> B_1 -> S_x -> 0` then gives `Ext^1(S_x, B_1) =
Ext^1(S_x, A) / k[B_1] = 0`, and `Ext^1(S_x, B_1) ~ D Hom(tau^- B_1,
S_x)` by the same argument.  `Ext^1(S_x, B_2) != 0` because
`0 -> B_2 -> X/B_3 -> S_x -> 0` is nonsplit (`X/B_3` indecomposable,
Claim 31).  QED

## Theorem 5 (radeq leak isolation)

*Let a `(3,3)` mesh have a radeq column `B_1 = P_{x_1}` (so
`A = rad P_{x_1}`) and a second column with simple unanchored
cokernel `S_{x_2}`, `x_2 != x_1`, whose occurrence chain reaches
`P_{x_2}` with no rung isomorphic to a simple in `T_{x_2}`.  Then
`Lambda` is representation-infinite.  Consequently a `(3,3)` mesh of a
representation-finite algebra never carries both a radeq leak and a
second leak satisfying the chain hypothesis.*

Proof.  Theorem 1 of Claim 106 gives `n_{x_2} >= 2`.  By Proposition 3,
`h_c(A) >= n_c^{(x_2)}` for every `c != x_2`.  Since
`top A = top rad P_{x_1}` is multiplicity free (no parallel arrows,
Claim 98), `T_{x_2}` is contained in `T_{x_1}`; so `x_1 != x_2` have
arrows to two common distinct targets `c != d`.  Then the separated
quiver of `Lambda` contains the four-cycle `x_1 - c' - x_2 - d' - x_1`,
so `Lambda/rad^2 Lambda`, and hence `Lambda`, is representation-infinite
(radical-square-zero algebras are of finite type exactly when the
separated quiver is a disjoint union of Dynkin diagrams;
Auslander--Reiten--Smalo, Chapter X, Section 2 — locator not yet
verified against the source).  When `c, d` are not among `x_1, x_2`
the quotient argument of Claim 106 applies directly.  QED

## Consequence for residue (A)

Residue `(A)` is three leaks at one `(3,3)` mesh.  All three
cokernels are simple with out-degree at least two.  By Claim 106 at
most one middle is projective; by Theorem 5 (under the chain
hypothesis, which holds in scope, see below) none is.  Residue `(A)`
is therefore reduced to:

**Lemma Y' (open; exact law in scope).**  *At a `(3,3)` mesh, a column
with simple cokernel `S_x` and nonprojective middle has `n_x = 1`.*
Equivalently, out-degree at least two forces `B = P_x`.  By Claim 106
Theorem 1 the nonprojective-middle columns are then anchored, so any
leak column at a `(3,3)` mesh is radeq, and Theorem 5 leaves at most
one leak per `(3,3)` mesh — the observed anchoredness law.

Counting in the all-nonprojective case (Proposition 3 for all three
columns, `x_j` not in `top A`): `|top X| = 3 + 2|top A| - (n_1+n_2+n_3)`,
`rad X` lies in `A_2 (+) A_3 ~ A (+) A`, and `V_1 cap V_2 cap V_3 = 0`
for the images `V_i` of `top rad P_{x_i}` in `top A`.  A cycle in the
bipartite arrow graph on `{x_i} cup supp(top A)` (hence
representation-infiniteness) follows exactly when
`n_1+n_2+n_3 >= 3 + |supp top A|`; the path-shaped configuration
`T_1 = {a,b}, T_2 = {b,c}, T_3 = {c,d}` is not excluded by counting
alone, so Lemma Y' needs a structural input beyond top transfer.

## Censuses

`verify_occurrence_chain_transfer.py` (153 audit algebras, 75 corpus
algebras, 328 seven-point algebras): every column with nonprojective
middle at a three-middle mesh has a two-middle chain reaching `P_x`
with all intermediate cokernels `S_x`; the transfer identity of
Proposition 3 holds exactly, and simple rungs occur only when
`n_x = 1` (153-stratum: 28 columns with a simple rung, all `n_x = 1`;
21 columns with `n_x >= 2`, none).  Radeq columns: 174 + 389, transfer
exact.  Seven-point results with the out-degree key are recorded in
the addendum below.

`verify_three_mesh_middle_outdegree.py` (481 algebras): at `(3,3)`
meshes, nonprojective middle implies `n_x = 1` (76/76) and
`n_x >= 2` implies projective middle (6/6, one of them anchored).
At types `(1,2)`, `(1,3)`, `(2,3)` nonprojective middles with
`n_x >= 2` occur (17 in the 153-stratum), so Lemma Y' is specific to
the all-monic type.

`verify_three_mesh_column_invariants.py` (481 algebras): at every
`(3,3)` column with simple cokernel, `A` is a brick,
`dim Hom(rad P_x, A) = 1`, `h_x(X) = 1`, `h_x(B_2) = h_x(B_3) = 0`,
`dim_x A = 0`, and `S_x` has multiplicity one in `soc(Omega^{-1}A)`.

## Canonical implications

- Record Propositions 1--4 and Theorem 5 as Claim 107.
- Residue `(A)` is now Lemma Y' (exact in scope, open), with the
  one-projective-middle case closed by Theorem 5.
- The reduction `B_j = pi^{-1}(gamma_j)` inside `I(A)` is a general
  tool for `(3,3)` meshes and may serve `(NS)` and residue `(B)`.

## Addendum (2026-09-02T10:23:31+09:00): seven-point chain census with the out-degree key

All 328 seven-point incidence algebras, columns with nonprojective
middle at three-middle meshes: every chain is two-middle, reaches
`P_x`, and has all intermediate cokernels `S_x`.  Columns with
`n_x >= 2`: 97, no simple rung, transfer identity exact (97/97).
Simple rungs: 112 columns, all with `n_x = 1`.  Radeq columns: 389,
transfer exact.  Combined with the 153-stratum and the corpus, the
chain hypothesis of Theorem 5 holds for every unanchored column in
scope (118/118), so Theorem 5 applies to every observed leak.
