# Recollement superadditivity and quotient monotonicity of the surplus

Date: 2026-08-22T01:41+09:00 (Claude, Fable 5)
Status: `numerical` for the two conjectures below; `proved/agent` for the
bookkeeping identities (Prop. 3 and Prop. 4), which are elementary.
Scope: cover-free campaign (Goal 2). Nothing here uses coverings.

Notation. `A` basic connected representation-finite over algebraically closed
`k`, rank `n`, `chi(A) = 1^T H^{-1} 1` (`H` = Hom matrix on `ind A`),
surplus `S(A) = chi(A) - n = 2E - Ar`. For an idempotent `e`: `B = A/AeA`
(`mod B` = modules with no composition factor at the vertices of `e`, a Serre
subcategory), `eAe` (`mod eAe` = the Serre quotient `mod A / mod B`).
`eAe` is again representation-finite (`ind(eAe) ⊆ {Xe}`).

## 1. Conjecture R (recollement superadditivity)

**Conjecture R.** For every idempotent `e` of `A`,

    chi(A) >= chi(A/AeA) + chi(eAe),   equivalently   S(A) >= S(A/AeA) + S(eAe).

Two special cases give induction chains on the rank, with base case the
local algebras `k[x]/(x^m)` (`S = 0`; a local representation-finite algebra
is of this form since `k<x,y>/(x,y)^2` is representation-infinite):

* `e` primitive: R reads `Delta_E := S(A) - S(A/AeA) >= 0` (the primitive
  deletion inequality of the cover-free deletion framework note).
* `e = 1 - e_a` of corank one: R reads `S(A) >= S((1-e_a)A(1-e_a))`, the
  Serre quotient by the modules supported at the single vertex `a`
  (the uniserial modules of `k[x]/(x^m)` at `a`).

Either chain, if proved, gives the inequality of Conjecture A without
coverings. Conjecture R for general `e` is strictly stronger than the chain
of primitive steps (the chain gives `chi(A) >= chi(A/AeA) + rank(e)` only).

### Computing `chi(eAe)` inside `mod A`

`ind(eAe)` is in bijection with the *saturated* indecomposables
`X ≅ Hom_{eAe}(eA, Xe)`, i.e. `Hom(S_v, X) = 0 = Ext^1(S_v, X)` for all
vertices `v ∉ e`, and `Hom_A(X, Y) = Hom_{eAe}(Xe, Ye)` for saturated `X, Y`
(the section functor is fully faithful). The `Ext^1` condition is tested
without syzygies: `Ext^1(S_v, X) = 0` iff every map `rad P_v → X` extends to
`P_v`, iff `sum_{Y | rad P_v} dim Hom(Y, X) = dim X_v` (given
`Hom(S_v, X) = 0`). Hence `chi(eAe) = 1^T (H|_{sat})^{-1} 1` and
`chi(A/AeA) = 1^T (H|_{ind B})^{-1} 1`.

### Evidence

Script: `.research-scratch/magnitude-module-categories/claude-layer-hammock/recollement_check.py`
(results in `recollement_check.json`). All 48 census algebras (the 24 hammock
algebras and the broad cyclic strata S1, S2, S3, S4 of the deletion-framework
note), every nonempty proper idempotent `e` (all `2^n - 2` vertex subsets):

    tests 640, violations 0.
    slack chi(A) - chi(A/AeA) - chi(eAe):
      0: 228, 1: 157, 2: 162, 3: 2, 4: 25, 5: 4, 6: 4, 8: 8, 9: 2, 10: 48.
    chi(eAe) >= rank(e) in all 640 cases (no violation of Conjecture A for eAe).

Comparison of the two chains at the 154 (algebra, vertex `a`) pairs with
`n >= 2` (`Delta_a` = primitive deletion drop, `Delta'_a = S(A) - S((1-e_a)A(1-e_a))`):

    (Delta_a, Delta'_a): (0,0): 81, (1,1): 26, (2,2): 30, (4,4): 2, (5,5): 4,
                         (10,10): 2, (2,1): 2, (3,2): 2, (4,2): 1, (8,6): 4.

So `Delta'_a <= Delta_a` in all 154 pairs, equality in 145. Since
`A/Ae_aA` is a quotient algebra of `(1-e_a)A(1-e_a)` (kill the paths through
`a`), this is an instance of the next conjecture.

## 2. Conjecture M (quotient monotonicity) and its one-path form

**Conjecture M.** `S(A) >= S(A/I)` for every two-sided ideal `I` of `A`.

`A/I` is representation-finite, and `mod(A/I) = {X : XI = 0}` is the full
subcategory of `mod A` closed under submodules and quotients. `I = Ae_aA`
gives `Delta_a >= 0`; `I = (paths through a)` inside `(1-e_a)A(1-e_a)` gives
the comparison above.

Every ideal is reached by a chain of one-dimensional steps: if `I ≠ 0` then
`I ∩ soc_{A^e}(A) ≠ 0` (the two-sided socle of the bimodule `A`), so `I`
contains an element `w` with `w·rad A = rad A·w = 0`, `w ∈ e_i A e_j`, and
`(w) = kw` is a two-sided ideal. Hence

**Conjecture M1.** `chi(A) >= chi(A/(w))` for every `w` spanning a
one-dimensional two-sided ideal (ranks agree, so this is `S(A) >= S(A/(w))`).

M1 implies M by induction on `dim I`, and M with `I = rad A` gives
`S(A) >= S(A/rad A) = 0`, i.e. the inequality of Conjecture A, by a chain of
`dim rad A` one-path steps. (Equality: special biserial algebras are closed
under quotients, so all steps of a chain starting at a special biserial `A`
have zero drop; the converse needs an equality statement for M1 at the first
non-special-biserial algebra of a chain.)

### Prop. 3 (drop identity for arbitrary quotient algebras)

Let `B = A/I` be any quotient algebra, `D = ind A \ ind B`, `K = H^{-1}`,
`a_Y = (1^T K)_Y = 1 - indeg(Y) + [Y nonprojective]`,
`b_Y = (K 1)_Y = 1 - outdeg(Y) + [Y noninjective]` (degrees in `Γ_A`), and
`h = (K|_{D×D})^{-1}`. Then

    chi(A) - chi(B) = a|_D^T h b|_D,

and `h_{XY} = dim Hom_A(X, Y) - dim Hom_A(X/XI, Y_I)` with `Y_I = {y : yI = 0}`,
i.e. `h` is the Hom matrix of the factor category `(mod A)/[mod B]` on `D`.

Proof. The inclusion `mod B → mod A` has the right adjoint `R(Y) = Y_I`
(sub-closure) and the left adjoint `L(X) = X/XI` (quotient-closure). A map
`X → Y` factoring through some `Z ∈ mod B` factors as `X → L(X) → R(Y) → Y`,
and `Hom(L X, R Y) → Hom(X, Y)` is injective (epi on the left, mono on the
right), so `dim [mod B](X, Y) = dim Hom(LX, RY)`. With `K^B = (H|_B)^{-1}`,
`sum_{Z,Z'} H_{X,Z} K^B_{Z,Z'} H_{Z',Y} = sum_{Z'} [LX : Z'] H_{Z',Y} =
dim Hom(LX, Y) = dim Hom(LX, RY)`, using `Hom(X, Z) = Hom(LX, Z)` for
`Z ∈ mod B` and `K^B H^B = I`. So `H|_{D×D} - H_{D,B}(H|_B)^{-1}H_{B,D}` is the
Hom matrix of the factor category, and it equals `(K|_{D×D})^{-1}` (Schur
complement). The formula for `chi(A) - chi(B)` is the block inversion
identity `1^T K 1 - 1^T (H|_B)^{-1} 1 = (1^T K)|_D (K|_{D×D})^{-1} (K 1)|_D`.
This is the same computation as Claim 16 of `CLAIMS.md`; there it was stated
for `I = AeA`, but only sub- and quotient-closure of `mod B` are used. ∎

Consequently M1 is the statement `a|_D^T h b|_D >= 0` for `D = D_w`, with
`h >= 0`; the `-1` of the primitive case is absent because the rank does not
drop.

### Prop. 4 (the deleted set of a one-path step)

For `w ∈ e_i A e_j` as in M1, let `F_w := im(Hom(P_i, -) → Hom(P_j, -))` be
the image of the map of representable functors induced by left multiplication
`P_j → P_i`, `a ↦ wa` (whose image is `kw ≅ S_j ⊂ soc P_i`). Then
`F_w(X) = Xw ⊆ soc_j(X) = Hom(S_j, X)`, `D_w = supp F_w = {X : Xw ≠ 0}`, and
`d_w(X) := dim F_w(X) = dim Xw` satisfies `d_w(X) <= dim Hom(S_j, X)`.
`F_w` is right exact and preserves monomorphisms, but on a short exact
sequence `0 → X' → X → X'' → 0` the middle homology is `(Xw ∩ X')/X'w`, so
`d_w` is only subadditive. `P_i ∈ D_w` always. If `P_i` is projective-injective
with `soc P_i = kw`, then `D_w = {P_i}` and the drop is `0`
(`a_{P_i} = 0 = b_{P_i}`), the classical socle deletion.

Equivalently, `D_w` is the set of modules through which some map
`P_i → I_j` not vanishing on `w` factors (maps `P_i → I_j` correspond to
linear forms on `e_i A e_j`; those killing `w` are `Hom(P_i/kw, I_j)`).

### Census of M1 (2026-08-22T02:10+09:00)

Script `socle_deletion_check.py` (same scratch directory; `.json`, `.log`).
All 48 census algebras; the two-sided socle was computed inside the qpa
algebra (every block `e_i soc(A) e_j` has dimension `<= 1`, 134 socle
elements in total; the relators were checked to act as zero on every
indecomposable under the chosen path convention).

    M1: 134 tests, 0 violations.  Delta_w = chi(A)-chi(A/(w)):
        0: 98, 1: 21, 2: 13, 3: 2.
    (|D_w|, Delta_w): (1,0):71 (2,0):8 (3,0):10 (4,0):7 (5,1):18 (6,0):2
        (6,1):2 (7,1):1 (7,2):6 (9,2):6 (11,2):1 (16,3):2.
    P_i and I_j lie in D_w always; the 71 cases with |D_w|=1 are exactly the
    cases with P_i projective-injective.
    d_w = 1 on D_w except in 3 records (one or two modules with d_w = 2).
    d_w is additive on every mesh except the mesh ending at X0 = P_i/(w)
    (defect +1), and X0, tau X0 are never in D_w (134/134); this is the
    functor identity d_w = dim Hom(P_i,-) - dim Hom(P_i/(w),-).
    Loewy truncations: chi(A) >= chi(A/rad^m) in all 99 tests (m = 1..LL-1),
    drops 0:65, 1:8, 2:16, 3:2, 4:2, 5:4, 8:1, 10:1, non-increasing in m.

So M1 and M are `numerical` on the whole census; M1 is the single
inequality that remains to be proved for the cover-free inequality of
Conjecture A.

## 3. Why this is a different handle

* The primitive deletion step removes the large set `H_E` (all modules with
  composition factor `E`) and has a rank drop; the one-path step removes the
  support `D_w` of a single (non-representable) functor `F_w` and has no rank
  drop. `D_w` is typically much smaller and is the cover-free avatar of a
  single hammock side.
* The argument never leaves `mod A`: `R`, `L`, `F_w`, the factor category and
  `h` are all intrinsic. No grading, no Galois group, no mesh category of a
  cover.
* Open: a structural description of `Γ_{A/(w)}` from `Γ_A` (the relative
  AR theory of RV §3 applies verbatim since `mod A/(w)` is closed under
  submodules and quotients: `B`-sink maps `R(V_X) → X`, `B`-source maps
  `M → L(W_M)`, `tau_B X` a direct summand of `R(tau_A X)` when `X` is
  `B`-nonprojective), and the sign of `a^T h b` on `D_w`.

## 4. Closed forms for the one-path drop (proved)

**Prop. 5.** Let `B = A/I` be any quotient algebra, `D = ind A \ ind B`,
`R(X) = {x : xI = 0}`, `L(X) = X/XI`, `rho(M)` the number of indecomposable
summands of `M`, and `K_D = (K|_{D×D})` with `K = H^{-1}` (so `K_D = h^{-1}`,
`h` the Hom matrix of `(mod A)/[mod B]` on `D`).  Then

    chi(A) - chi(B) = sum_{X in D} (rho(R X) - 1) (outdeg(X) - 2 + [X injective])      (F1)
                    = sum_{Y in D} (rho(L Y) - 1) (indeg(Y) - 2 + [Y projective])      (F2)
                    = (rho∘R - 1)|_D^T  K_D  (rho∘L - 1)|_D.                            (F3)

Proof.  Prop. 3 gives `chi(A)-chi(B) = a^T h b` with `a = (K^T 1)|_D`,
`b = (K 1)|_D`.  Put `abar = h^T a`, `bbar = h b`, so `a^T h b = abar^T b =
abar^T K_D bbar`.  For `X in D`,
`abar_X = sum_{Z in ind A} (K_{Z,D} h)_{Z,X} = 1 + sum_{Z in ind B} (K_{B,D} h)_{Z,X}`,
and the block-inverse formula `K_{B,D} h = -(H_{B,B})^{-1} H_{B,D}` together
with `Hom_A(Z', X) = Hom_B(Z', R X)` and `(H_{B,B})^{-1}` times the Hom row
of `R X` = multiplicity vector of `R X` give `abar_X = 1 - rho(R X)`.  Dually
`bbar_X = 1 - rho(L X)`.  Finally `b_X = 1 - outdeg(X) + [X noninjective]`
and `a_Y = 1 - indeg(Y) + [Y nonprojective]`. ∎

For `I = (w)`: `R(X) = X_w := ker(w: X_i -> X_j)` (a submodule with
`X/X_w ≅ S_i^{d_w(X)}`, `soc X_w = soc X`) and `L(X) = X/Xw` with
`Xw ≅ S_j^{d_w(X)} ⊂ soc X`; both are nonzero, so
`rho_w := rho∘R - 1 >= 0` and `lam_w := rho∘L - 1 >= 0` on `D_w`.  Moreover
`rho_w(X) > 0` forces `soc X` non-simple, hence `X` noninjective, and
`lam_w(Y) > 0` forces `Y` nonprojective, so

    Delta_w = sum_{X in D_w} (rho(X_w) - 1)(outdeg(X) - 2)
            = sum_{Y in D_w} (rho(Y/Yw) - 1)(indeg(Y) - 2)
            = rho_w^T K_D lam_w.

Compare `S(A) = sum_X (rho(soc X) - 1)(outdeg(X) - 2 + [X inj])`
(the `(u-1)^T K (t-1)` identity): the one-path drop has the same shape with
the socle replaced by the `w`-kernel `X_w ⊇ soc X`, and
`rho(X_w) <= rho(soc X)`.

Verification (`socle_drop_formula.py`, `.json`, `.log`): F1, F2, F3 and the
identities `h^T a = 1 - rho(X_w)`, `h b = 1 - rho(X/Xw)` hold in all 134
records (405 pairs `(w, X in D_w)`; `X_w` and `X/Xw` were built as qpa
modules and decomposed).  Distributions: `rho_w`: 0:230, 1:140, 2:34, 3:1;
`lam_w`: 0:230, 1:152, 2:23.

**Termwise positivity fails.**  F1 has 42 terms equal to `-1` (modules
`X` with `rho_w(X) = 1`, noninjective, `outdeg(X) = 1`) in 18 records, F2
has 34 such terms in 19 records; one record (`onepoint_D4_S1`, `w = a`) has
negative terms on both sides.  All negative terms are `-1` and all positive
terms come from modules of out/in-degree 3.  Typical picture: hereditary
`D_n`, `w` an arrow from the branch source: fork-orbit modules contribute
`-rho_w`, branch-orbit modules `+rho_w`.

**Hereditary reformulation.**  For `A = kQ` Dynkin, the socle elements are
the arrows `w: i -> j` with `i` a source and `j` a sink, `A/(w) = k(Q-w)`
with `Q - w = Q_1 ⊔ Q_2`, and by BHK Theorem (`chi(kQ) = h_Q - 1`), M1 reads

    h(Q) >= h(Q_1) + h(Q_2) - 1

for Dynkin trees glued along an edge (e.g. `D_4 = A_3 + A_1`: `6 >= 5`).
True case by case, but it shows M1 is not a formal consequence of mesh
bookkeeping: it encodes Coxeter-number superadditivity.

## 5. Supermodularity (numerical) and a conditional reduction

Script `socle_supermod.py`.  For the 157 unordered pairs `{w, w'}` of socle
elements of the same algebra put
`sigma(w,w') = S(A) - S(A/(w)) - S(A/(w')) + S(A/(w,w'))`.

    sigma: 0: 124, 1: 25, 2: 8;  no negative value.
    sigma > 0 only when D_w ∩ D_{w'} ≠ ∅ (overlap,sigma): (no,0):102,
    (yes,0):22, (yes,1):25, (yes,2):8.
    Equivalently Delta_w(A) >= Delta_w(A/(w')) in all 314 ordered pairs.
    With J_w = the ideal generated by all other socle elements:
    Delta_w(A/J_w) = 0 in all 126 cases where another socle element exists;
    the only algebras with simple bimodule socle in the census are the two
    `x3only` algebras (`Delta_w = S(A) = 3`).

If supermodularity holds in general, then M1 follows by induction on
`dim A` from M1 for algebras whose two-sided socle is simple, `soc(A) = kw`:
there every nonzero ideal contains `w`, so `D_w` is exactly the set of
faithful indecomposables and M1 reads `S(A) >= S(A/soc A)`.  Both halves
are open.

## 6. Equality case, assuming M

BHK prove `chi = n` for every representation-finite special biserial
algebra without coverings (string combinatorics, their Theorem on special
biserial algebras).  Special biserial algebras are closed under quotients.
Conversely, if `A` is not special biserial then either some vertex has
in- or out-degree `>= 3` in the Gabriel quiver, and then `A/rad^2` is a
representation-finite radical-square-zero algebra that is not a string
algebra, which has `chi > n` by BHK's radical-square-zero theorem; or every
vertex has valency `<= 2` but some arrow `alpha` has two arrows
`beta ≠ beta'` with `alpha beta ≠ 0 ≠ alpha beta'` (or dually).  In the
second case kill every arrow other than `alpha, beta, beta'`, every path of
length 2 other than `alpha beta, alpha beta'`, and `rad^3`; the quotient is
one of finitely many algebras on `<= 4` vertices (a `D_4`-quiver with two
nonzero length-2 paths, possibly with identified vertices), each of which
has `S >= 1` (to be listed and checked by knitting; the acyclic case is
hereditary `D_4`, `S = 1`).  With M, `S(A) >= S(quotient) >= 1`.  So M (or
the chain form M1) gives both halves of Conjecture A without coverings.

## 7. Scratch files

`.research-scratch/magnitude-module-categories/claude-layer-hammock/`:
`recollement_check.py/.json`, `socle_deletion_check.py/.json/.log`,
`socle_drop_formula.py/.json/.log`, `socle_supermod.py/.json/.log`,
`dump_case.py <algebra> <w>` (prints `Gamma_A` with `D_w`, `rho_w`,
`lam_w`, F1/F2 terms).

## 8. Stratum S5 (closed 2026-08-22T02:28+09:00)

Script `s5_census.py` (`.json`, `.log`).  Stratum: all connected quivers on
exactly 3 vertices with 3 or 4 arrows (loops and parallel arrows allowed)
having a vertex of valency `>= 3`, up to quiver isomorphism: 13 + 57 = 70
quivers; relation kinds `rad2`, `rad3`, and `rad3` plus one extra length-2
monomial (one algebra per automorphism orbit of length-2 paths, 209 orbits);
349 distinct monomial algebras over GF(2).  Skipped: 168 with an unkilled
parallel pair (all confirmed representation-infinite by qpa), 116 more with
`finite_type_decision() = False`; 0 knitting failures at cap 400.  Tested:
65 algebras (3 overlap the earlier census, 62 new), `N` up to 53.

    M1: 217 (algebra, w) tests, 0 violations.
    Delta_w: 0:111, 1:32, 2:32, 3:16, 4:1, 5:14, 6:1, 8:4, 10:6.
    Largest: a:1->1, b:1->2, c:3->2 with rad^3 = 0, w = ab: |D_w| = 41,
    Delta_w = 10 (chi 13 -> 3), d_w up to 3.
    Supermodularity: 272 pairs, sigma in {0:152, 1:58, 2:26, 3:20, 5:8,
    8:6, 10:2}, none negative; sigma = 0 whenever D_w, D_w' are disjoint.
    All socle blocks one-dimensional.

Together with §§4--5: M1 holds on 351 (algebra, w) tests over 110 algebras
and supermodularity on 429 pairs.

## 9. Fac-shelling telescoping: exact, but not termwise positive (closed)

Along any chain `ind A = C_1 ⊃ ... ⊃ C_{N+1} = ind B` removing one module
`X_t` of `D_w` at a time, `Delta_w = sum_t q_t p_t / K^t_{X_t X_t}` with
`K^t = (H_{C_t})^{-1}`, `q_t = (1^T K^t)_{X_t}`, `p_t = (K^t 1)_{X_t}`.
For a Fac-shelling (every `C_t` quotient-closed, `X_t` a splitting
projective; such chains exist by Enomoto, arXiv:2608.18024 Cor. on finite
intervals of quotient-closed subcategories, and Claims 18--19):
`K^t_{X_tX_t} = 1`, `q_t = 1 - rho(tr_{C_{t+1}} X_t) <= 0` (the trace
contains the nonzero `B`-module `(X_t)_w`), and

    p_t = 1 - rho(Y'_t) + rho(Y'_t / im g_t),

where `g_t: X_t -> Y'_t` is the minimal left `C_{t+1}`-approximation.  If
`X_t` is not cogenerated by `C_{t+1}` then `g_t` is the epi
`X_t -> X_t/rej` and `p_t <= 0`; the only possibly negative curvatures are
at cogenerated splitting projectives.  The forced first step is `X_1 = P_i`
(the only splitting projective of `mod A` in `D_w`), cogenerated unless
`P_i` is injective, with curvature `(1 - m)(2 - outdeg P_i)`,
`m = rho(rad P_i)`.

**Lemma (proved).** If `P_i` contains a two-sided socle element `w` and is
not injective, then `outdeg(P_i) = indeg(P_i) = rho(rad P_i)`: no
projective `Y` has `P_i` as a summand of `rad Y` (an arrow `beta` with
`P_i ≅ beta A ⊂ rad Y` would give `beta w ≠ 0`), and a radical has no
injective summands, so every arrow out of `P_i` is `P_i -> tau^- U` for a
summand `U` of `rad P_i`, with the same multiplicity as `U -> P_i`.  Hence
the first curvature is `(m-1)(m-2) >= 0`.  Dually for `I_j`.  (Observed:
`(rho_w(P_i), outdeg P_i) in {(0,1),(1,2),(2,3)}` in all 63 records.)

**Census (`socle_shelling.py`, `.json`, `.log`; 63 records with
`|D_w| >= 2`; the full DAG of Fac- and Sub-shellings was enumerated, at
most 34 reachable subsets per record).**  All predictions above verified
on every edge (591 Fac, 656 Sub edges; traces and `X/rej` built and
decomposed).  But: 843 Fac-shellings, only 183 termwise nonnegative;
**18 records have no termwise-nonnegative Fac-shelling** (all `D_5`,
`D_6`, `E_6` quotients, `onepoint_D4_S1`, `S2_L1+a_rad3`,
`S2_L1+a_x3only`), 19 have none of Sub type, and `onepoint_D4_S1` (`w = a`)
has neither.  Nonnegativity is a property of the record (all orders or
none).  Negative steps are always `q = -1, p = +1` at cogenerated
`X` with indecomposable left approximation and indecomposable cokernel
(e.g. `D5_quot_0`, `w = a`: module `(1,1,0,1,1)` must be removed after
`P_0` and before `(2,1,1,2,1)`, and then its step is `-1` in every order).
So the inequality cannot be proved step by step along a shelling; a global
argument is required.

## 10. Euler-form formulation over the factor category

Let `Gamma` be the Auslander algebra of `A`, `e = e_B` the idempotent of
the `B`-modules, `Gammabar = Gamma/Gamma e Gamma` (the factor category
`(mod A)/[mod B]` on `D_w`), `T_D` the sum of the simple `Gamma`-modules at
`D_w`.  `Gamma e Gamma` is stratifying with `Gamma e`, `e Gamma` projective
over `e Gamma e = Gamma_B` (because `Hom_A(X,-)|_{mod B} = Hom_B(LX,-)`
and `Hom_A(-,X)|_{mod B} = Hom_B(-,RX)` are representable), so
`K_D[X,Y] = <S_X, S_Y>_{Gammabar}` and F3 reads

    Delta_w = < sum_X rho_w(X) S_X , sum_Y lam_w(Y) S_Y >_{Gammabar}
            = < nabla' - T_D , Delta' - T_D >_{Gammabar},

where `nabla'_Z = nabla_Z / soc` and `Delta'_Z = rad Delta_Z` for the
costandard/standard modules `nabla_Z = j_*(e S_Z)`, `Delta_Z = j_!(e S_Z)`
(`Z in ind B`), whose `D`-parts have dimension vectors `X -> [X_w : Z]` and
`X -> [X/Xw : Z]`; `nabla' = ⊕_Z nabla'_Z`, `Delta' = ⊕_Z Delta'_Z`.  In
the thin case `Gammabar` is the incidence algebra of the bounded poset
`D_w` (bottom `P_i`, top `I_j`), `<S_X,S_Y> = mu(X,Y)`, and the observed
supports `{X : Z | X_w}` are intervals.  Open: choose representatives
`M, N` of the classes `[nabla'] - [T_D]`, `[Delta'] - [T_D]` with
`Ext^{>=1}_{Gammabar}(M, N) = 0`, which would give `Delta_w = dim Hom(M,N)
>= 0`.

## 11. Ideal supermodularity (numerical, 2026-08-22T02:38+09:00)

**Conjecture ISM.** For two-sided ideals `I, J` of a representation-finite
`A`: `S(A/(I∩J)) + S(A/(I+J)) >= S(A/I) + S(A/J)`.

Script `idealsm_census.py` (`.json`, `.log`): 118 algebras (48 census + 70
S5), ideals computed as GF(2) subspaces by qpa multiplication (for the 111
monomial algebras the path description was asserted).  Families and
results (`sigma` = left minus right side; 0 violations, 0 singular cases):

    F1 (w),(w')  socle pairs:            436 pairs, sigma 0:281 1:83 2:36 3:20 5:8 8:6 10:2
    F2 (w), Ae_aA, w ∉ Ae_aA:            432 pairs, max 10, no violation
    F3 Ae_aA, Ae_bA (I∩J = paths through both): 431 pairs, max 8
    F5 (alpha), (w), w ∉ (alpha):        755 pairs, max 10
    F6 (alpha), (beta):                  542 pairs, max 8
    (F4, w ∈ Ae_aA, is an identity.)

For `I ∩ J = 0` ISM reads `Delta_I(A) >= Delta_I(A/J)`: a deletion drop
never increases after another quotient.  With `I = (w)` and `J` ranging
over ideals not containing `w`, ISM would reduce M1 by induction on
`dim A` to algebras whose two-sided socle is simple, `soc(A) = kw`
(every nonzero ideal contains `w`; for monomial `A` this means every
nonzero path is a subpath of the unique maximal path `w`, and `D_w` is
the set of faithful indecomposables).  Stratum S6 of these single-path
algebras is being enumerated (`s6_census.py`).  Both ISM and the residual
case are open; neither uses coverings.
