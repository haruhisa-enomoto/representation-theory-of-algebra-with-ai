# The per-mesh leak bound: reduction to arm-charge anchoredness

Date: 2026-08-31T22:25:39+09:00

Agent: Claude (Fable 5)

## Scope and status

This note attacks the observed leak formula: a three-middle mesh of type
`(p,q)` loses at most `p + (3-q) = 2 - s` ports to nonleaf components,
where `s = q - p - 1` is its surplus contribution.  The formula is
reduced, with complete proofs, to one local algebraic lemma, here called
arm-charge anchoredness `(NS)`:

> **(NS)** The cokernel of a monic lower arm of a three-middle mesh
> never has a monochromatic attached mesh; equivalently, its attached
> mesh is one-middle.  Dually, the kernel of an epic upper arm of a
> three-middle mesh never has a monochromatic attached mesh.

The reduction `(NS) => formula` is `proved/agent` (Sections 1--3).
`(NS)` itself is open; Section 4 proves partial results toward it,
including a new unconditional stable-nontriviality lemma, and Section 5
records the exact computational anatomy supporting both `(NS)` and the
formula.  For nonsimple charges `(NS)` is Claim 31; the open content is
exactly the simple-cokernel case, where Claim 31 allows the
monochromatic alternative.

Conventions follow Claim 88's note: occurrences, factor orders, strips,
and the escape forests of Claim 80.  Nearer means dividing.

## 1. Smoothing direction and strip anatomy

**Lemma 1 (direction rule).**  In a smoothing cover, the nearer
occurrence sits at a lower arm and the farther occurrence at the
opposite upper arm of the registering two-middle mesh.

*Proof.*  Claim 73 registers the cover at the mesh ending at the nearer
source `N_1` and identifies the two monomorphisms with opposite arms of
that mesh.  The nearer monomorphism ends at `N_1`, so it is a lower arm;
the opposite arm in a two-middle mesh is the complementary upper arm,
and exactness of the mesh identifies their cokernels.  ∎

**Lemma 2 (strip anatomy).**  Let `Sigma = {w_0 < w_1 < ... < w_m}` be
the strip containing the near extremum `w_0` of a fixed mono-charge
order, and write `N_i` for the source and `K_i` for the kernel of
`w_i`.  Then:

1. for `0 <= i < m` the cover between `w_i` and `w_{i+1}` is the
   smoothing at the mesh ending at `N_i`, which has two middles; `w_i`
   sits at its lower arm, `w_{i+1}` at the opposite upper arm, and
   `N_{i+1}` is a middle of that mesh with `K_{i+1} = tau N_i`;
2. every arrow is a lower arm of exactly one mesh and an upper arm of
   exactly one mesh (when its target is nonprojective, respectively its
   source noninjective), so the role-`L` incidences of `w_0,...,w_{m-1}`
   and the role-`U` incidences of `w_1,...,w_m` all sit at two-middle
   meshes;
3. if an occurrence exists above `w_m`, the cover to it is nonlocal and
   `w_m` sits at a monic lower arm of a three-middle mesh whose
   cokernel is the charge; otherwise `w_m` is the far extremum;
4. the only possible three-middle arm incidences of nodes of `Sigma`
   are the role-`L` incidence of `w_m` in case 3, and the role-`U`
   incidence of `w_0` at the mesh ending at `tau^(-1)K_0` (when `K_0`
   is noninjective and that mesh has three middles).

*Proof.*  1 is Lemma 1 plus Claim 32 (smoothings are covers) and strip
maximality.  2 is the uniqueness of the meshes ending at the arrow's
target and at `tau^(-1)` of its source.  For 3: a cover above `w_m` is
not a smoothing (maximality); by Claim 88's dichotomy its nearer
occurrence `w_m` has nonprojective source of `alpha in {2,3}` at a
lower arm; `alpha = 2` would make it a smoothing by Claim 73.  4
collects 1--3: all other incidences are pinned to two-middle meshes.  ∎

The dual statements hold for epi charges with upper and lower arms and
injectivity exchanged.

## 2. The reduction theorem

**Theorem 3.**  Assume `(NS)`.  Then in either escape forest of Claim
80:

1. the minimum strip of every monochromatic-simple charge contains no
   monic lower arm (dually, no epic upper arm) of any three-middle
   mesh;
2. every nonleaf component is a single isolated strip;
3. each nonleaf component contains at most one three-middle arm
   incidence, located at its minimum occurrence, at an upper monic arm
   on the mono side and a lower epic arm on the epi side;
4. a three-middle mesh of type `(p,q)` has at most `p + (3-q) = 2 - s`
   ports on nonleaf components, `s = q - p - 1` its surplus
   contribution.  In particular a mesh of nonnegative surplus keeps at
   least four of its six ports on leaf components, minus port
   collisions.

*Proof.*  1: by Lemma 2 the only candidate is the top `w_m` with a
cover above it, which by Lemma 2.3 would put `w_m` at a monic lower arm
of a three-middle mesh with monochromatic-simple cokernel, violating
`(NS)`; so no cover exists above `w_m` and no role-`L` three-middle
incidence occurs in the strip.

2: nonleaf sinks are exactly the minimum strips of
monochromatic-simple charges (Claim 88).  A forest edge into a strip
lands on the escape node selected at the registered cover, which by
Claims 74--75 and Claim 80's construction is a lower monic port of the
registering three-middle mesh for epi-side covers and an upper epic
port for mono-side covers.  A mono-order strip contains only monic
occurrences, so only epi-side covers could enter it, and by 1 the
minimum strip contains no lower monic port.  Hence no in-edge; being a
sink, the strip is isolated, and the component equals it.

3: by 2 and Lemma 2.4 the only possible three-middle incidence in the
component is the role-`U` incidence of `w_0`, which is an upper monic
arm when it exists.  Dually on the epi side.

4: by 2 and 3 every leaked port of a mesh `M` is an upper monic arm of
`M` that is the minimum of a monochromatic-simple mono order, or dually
a lower epic arm that is the extremum of an epi order.  `M` has `p`
upper monic and `3-q` lower epic arms.  ∎

Theorem 3 converts the dynamic routing loss into a static count.  With
Claim 80's demand of two copies per mesh, a surplus-zero mesh retains
exactly the four leaf ports it needs, matching the observed minimum
joint Hall slack.

## 3. What (NS) says

Fix an almost-split sequence

```text
0 -> A --(a_1,a_2,a_3)-> B_1 + B_2 + B_3 --(b_1,b_2,b_3)-> X -> 0
```

with `b_3` monic and `C = coker(b_3)`.  If `C` is nonsimple, Claim 31
makes its attached mesh one-middle and `(NS)` holds.  So assume `C`
simple.  By Claim 56 (with each non-`3` index as the remaining one),
both `a_1` and `a_2` are epic: a monic `a_i`, `i != 3`, would exhibit a
proper nonzero submodule of `C`.  Claim 74's escape exactness gives,
unconditionally,

```text
0 -> ker a_2 -> B_1 --q b_1-> C -> 0,
0 -> ker a_1 -> B_2 --q b_2-> C -> 0,
```

using `b_3 a_3 = -(b_1 a_1 + b_2 a_2)` for surjectivity and `b_3` monic
for exactness.  `(NS)` asserts: the mesh ending at `C` is not
monochromatic all-epic, i.e., not the `alpha_C in {2,3}` alternative of
Claim 31.  By Claim 31 that alternative forces every occurrence
quotient of `C` to factor through an injective module.

## 4. Partial results toward (NS)

**Lemma 4 (stable nontriviality).**  For any monic lower arm `b_j` of
any almost-split sequence ending at `X`, the quotient `q: X -> C` does
not factor through a projective module.  Dually, the kernel inclusion
of an epic upper arm never factors through an injective module.

*Proof.*  Write `eps` for the class of the almost-split sequence in
`Ext^1(X, A)`, `A = tau X`.  The pullback of `eps` along `b_j` splits,
because `b_j` lifts through the right almost-split epimorphism onto
`X`.  The contravariant long exact sequence of `0 -> B_j -> X -> C ->
0` in `Ext(-, A)` then yields `eta` in `Ext^1(C, A)` with `q^* eta =
eps`.  The Auslander--Reiten formula `Ext^1(M, A) ~ D underline-Hom(X,
M)` is natural in `M`; write the pairing as `< , >`.  For noninvertible
`v` in `End(X)`, `v^* eps = 0` since `v` is not a split epimorphism,
so `<eps, [v]> = <v^* eps, [id]> = 0`; as `End(X)` is local with
residue field `k`, nondegeneracy and `eps != 0` force `<eps, [id]> !=
0`.  Naturality gives `<eps, [id]> = <q^* eta, [id]> = <eta, [q]>`,
so `[q] != 0` in `underline-Hom(X, C)`: `q` does not factor through a
projective.  ∎

Lemma 4 holds at every `alpha` and is new, but it obstructs the
projective side while Claim 31's monochromatic alternative lives on the
injective side; the two stabilizations are exchanged by `tau`, and
pairing against the same `eta` in the co-realization only reproduces
the same statement for `tau q`.  So Lemma 4 does not close `(NS)` by
itself.

**Lemma 5.**  `B_3` is not isomorphic to `tau C` when the mesh ending
at `C` is monochromatic.

*Proof.*  All irreducible maps out of `tau C` are epic (they are the
upper arms of the monochromatic mesh), while `b_3: B_3 -> X` is an
irreducible monomorphism.  ∎

Now suppose the mesh ending at `C` is all-epic with arms
`d_l: D_l -> C`, `l <= alpha_C`, and quotient `q: X -> C`.
[Withdrawn 2026-08-31 late evening, RESTORED 2026-09-01: the
dichotomy below is a theorem — the into-cokernel form of the
factorization dichotomy, proved by pullback in
[`2026-09-01-004429-dichotomy-audit-resolution.md`](2026-09-01-004429-dichotomy-audit-resolution.md).]
Each `d_l` satisfies

```text
(i)  d_l = q t_l    for some t_l: D_l -> X,      or
(ii) q = d_l v_l    for some v_l: X -> D_l.
```

**Lemma 6 (escape square).**  In case (i), the square with `t_l` and
`b_3` is bicartesian and yields the exact sequence

```text
0 -> ker d_l -> B_3 + D_l --(b_3, t_l)-> X -> 0.
```

*Proof.*  `t_l^(-1)(B_3) = ker(q t_l) = ker d_l` gives the pullback;
`q t_l = d_l` epic gives `im t_l + B_3 = X`, the pushout.  ∎

**Proposition 7 (all-lift rigidity).**  If case (i) holds for every
arm, then `(b_3, t_1, ..., t_{alpha_C})` is right almost split, so
`B_1 + B_2` is a direct summand of `D_1 + ... + D_{alpha_C}`.  For
`alpha_C = 2` this forces `B_1 + B_2 ~ D_1 + D_2`, and then `length(A)
= length(tau C)` and `[top B_r : C] >= 2` for `r = 1, 2`.

*Proof.*  For `r = 1, 2` the map `q b_r` is epic (Section 3) and not a
split epimorphism (`B_r ~ C` would decompose `X`), so it factors
through the minimal right almost-split `sum d_l`: `q b_r = sum_l d_l
rho_{r,l} = q (sum_l t_l rho_{r,l})`.  Hence `b_r - sum_l t_l rho_{r,l}`
lands in `ker q = B_3`, giving `b_r = b_3 c_r + sum_l t_l rho_{r,l}`.
Thus the minimal right almost-split map factors through `Theta = (b_3,
t_1, ..., t_{alpha_C})`, so `Theta` is right almost split and contains
the minimal one as a summand; cancel `B_3` by Krull--Schmidt.  For
`alpha_C = 2`, counting lengths in both meshes gives `length(B_1) +
length(B_2) = length(A) + 1 = length(tau C) + 1`.  If `[top B_r : C] =
1` then `q b_r` and the irreducible `d_r` would be proportional,
factoring an irreducible map through two noninvertible maps.  ∎

Proposition 7 does not yet contradict `alpha(X) = 3` — the failing
mechanism of Claim 72's proof, where the two-summand right almost-split
map was the contradiction, produces here a map with `1 + alpha_C >= 3`
summands.  The remaining obstructions to `(NS)` are therefore:

- close the all-lift case: the rigid configuration `B_r ~ D_r` with
  its doubled arrow structure (`A` and `tau C` both irreducibly epic
  onto each `B_r`, `A` not isomorphic to `tau C` by length one of `C`,
  yet `length A = length tau C`) must be shown impossible in the
  terminal category;
- the mixed case, where some arm satisfies only (ii) with `v_l`
  noninvertible;
- the middle case `X ~ D_l` (then `tau C` is a middle of the mesh
  ending at `X` and the analysis localizes to two adjacent meshes);
- the case `C` injective, where Claim 31's injective-factoring
  condition is vacuous and a different contradiction is required.

The dual statements cover the epi side of `(NS)`.

## 5. Exact anatomy in the corpora

The `--leak-load-probe` and `--leak-local-probe` of
[`verify_factor_order_escape_leaf_routing.py`](../../experiments/magnitude-module-categories/verify_factor_order_escape_leaf_routing.py)
verify, on every algebra of the five-point (29), six-point (102), and
seven-point (328) incidence families:

```text
nonleaf components                          6 / 50 / 224
component length always                     1 (isolated strips)
three-middle incidences per component       exactly 1
port equals the order extremum              always
port role                                   upper monic or lower epic only
criterion (extremal + monochromatic-simple) exact, 0 failures
        on ports checked                    300 / 24,594 / 11,466
criterion ports per mesh                    at most 2
```

The `s5` layer, realizable relation corpus, and all Dynkin `D4`--`D8`,
`E6`--`E8` orientations have no nonleaf components at all, so the
formula is vacuous there.  Every observed leak matches Theorem 3's
conclusions, and no lower monic arm of any three-middle mesh has a
monochromatic-simple cokernel anywhere in the probed scope.  In the
leak-free families no monochromatic-simple charge occurs at all (its
minimum strip would be a nonleaf sink), and an arm cokernel is always
an occurring charge, so `(NS)` holds across the entire 1,076 + 328
state evidence base.

## Canonical implications

- Record Theorem 3 as the conditional claim: `(NS)` implies the
  per-mesh leak bound `2 - s` and the isolated-single-port anatomy of
  nonleaf components.
- Record Lemma 4 as an unconditional new tool: lower-arm quotients are
  stably nontrivial modulo projectives; dually upper-arm kernel
  inclusions modulo injectives.
- `(NS)` is the designated next target: four enumerated sub-cases,
  with the all-lift rigidity of Proposition 7 as the main lever.
