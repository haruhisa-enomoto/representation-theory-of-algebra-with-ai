Date: 2026-07-11 23:56 JST
Agent: codex
Type: proof

# Rank-one P1 residuals, T1 launches, and a two-fiber rank-gap theorem

This strengthens the module-specific part of
`2026-07-11-2348-codex-symmetric-linkage-peck-criterion.md` without assuming
the target-strength residual max-flow statement.  It determines exactly what
P1/P2 give automatically for the first nontrivial symmetric linkage

    rank 1  --->  rank n-1,

and proves that high-support P2 mirror pairs necessarily require third core
fibers.  It complements the categorical SMC No-Mirror Theorem in
`2026-07-11-2320-codex-smc-mirror-order-obstruction.md`: that theorem blocks
comparability with the canonical `phi`-mirror fiber, while the rank-gap lemma
below blocks a different tempting route, namely direct paths between the
P2-numerically mirrored core fibers.

## 1. Exact endpoint classification

Use the P1 coordinates `(C,D)` for a wide, where `C` is a core of rank `r`,
`F=supp(C)` has size `f`, and `D subset [n]\F` is the set of free ambient
simples.  The Boolean fiber has

    m=n-f,   rank(C,D)=r+|D|,   rank interval [r,r+n-f].       (1.1)

For every nonzero core,

    r <= f-1.                                                  (1.2)

One proof of (1.2) uses P2: for nonempty `F`, the constant coefficient of
`c_F(t)` is zero; palindromicity about `f/2` makes its degree-`f`
coefficient zero as well.  Equivalently, a rank-`f` semibrick on support `F`
is the Serre simple set and hence has only free simples, not a nonzero core.

**Rank-one endpoint theorem.**  The P1 fibers meeting rank 1 or rank `n-1`
are exactly the following.

1. The zero-core fiber `B_n`: its rank-1 vertices are the `n` ambient
   simples and its rank-`n-1` vertices are the `n` Serre coatoms.
2. A nonzero fiber meets rank 1 iff its core has `r=1`; the rank-1 vertex is
   the fiber bottom `(C,emptyset)`.  Such cores are precisely singleton
   semibricks `{B}` for non-simple bricks `B`.
3. A nonzero fiber meets rank `n-1` iff `r=f-1`; the rank-`n-1` vertex is
   the fiber top

       C^+ = (C,[n]\F).

**Proof.**  Rank 1 means `r+|D|=1`.  The `r=0` case is the empty core and
gives item 1; otherwise `r=1,D=emptyset`, giving item 2.  Rank `n-1` requires

    n-1-r = |D| <= n-f,

so `r>=f-1`; combine with (1.2) to get `r=f-1`, and equality forces
`D=[n]\F`. ∎

Thus a nonzero fiber meets **both** endpoint ranks iff `r=1=f-1`, i.e. iff
`f=2`.  These support-2 rank-1 core fibers are centered at the global middle.

## 2. Everything supplied automatically by P1/P2

Install the Boolean-fiber partial linkage of the 2348 note for `i=1`.
The preceding classification makes it completely explicit.

- In the zero-core `B_n`, a Boolean SCD supplies `n` disjoint saturated paths
  from the ambient simples to the Serre coatoms.
- In every support-2 rank-1 core fiber `B_{n-2}`, one maximal Boolean chain
  joins its unique rank-1 bottom to its unique rank-`n-1` top.
- No other fiber contains both endpoint ranks, so it contributes no baseline
  path.

Let `c_{F,r}` be the number of cores of support `F` and rank `r`.  The
automatic partial linkage therefore has value

    q_1^0 = n + sum_{|F|=2} c_{F,1}.                           (2.1)

Its residual endpoint sets are exactly:

    U_1 = { Filt(B) : B non-simple brick, |supp B|>=3 },       (2.2)

    Z_1 = { C^+ : C core, rk C=|supp C|-1,
                    |supp C|>=3 }.                            (2.3)

Every element in (2.2) and (2.3) occurs with multiplicity one in its fiber.
P2 gives the supportwise numerical balance

    c_{F,1}=c_{F,|F|-1},                                      (2.4)

and hence

    |U_1|=|Z_1|=D_1=sum_{|F|>=3} c_{F,1}.                     (2.5)

Equations (2.1)--(2.5) are automatic; they use no transverse wide
containments.  They also make the limitation of P2 precise: it supplies the
same number of source and sink **fibers in each support class**, but neither a
canonical bijection of those fibers nor any path between a chosen pair.

As a sharp logical guard, delete all transverse containments and retain only
the disjoint union of the P1 Boolean fibers.  This spanning subposet has the
same P1/P2 counts, but its maximum rank-1--rank-`n-1` flow is exactly (2.1),
short by `D_1` whenever (2.5) is positive.  Thus P1/P2's automatic
contribution ends exactly at `q_1^0`; every remaining unit is genuinely
module/order-specific.

## 3. Collision-free T1 launches

For a brick `B` and an ambient simple `S_j`,

    {B,S_j} is a semibrick
      iff Hom(B,S_j)=0=Hom(S_j,B)
      iff j notin top-supp(B) union soc-supp(B).               (3.1)

Call `B` full when no such simple exists.  For every non-full non-simple
brick choose one partner `S_{p(B)}` and take the rank-1--2 T1 edge

    Filt(B) <. Filt(B,S_{p(B)}).                               (3.2)

The targets in (3.2) are pairwise distinct: equality of two target wides
forces equality of their simple-object semibricks
`{B,S_{p(B)}}={B',S_{p(B')}}`, and the unique non-simple members give
`B=B'`.  They are also disjoint from Serre rank-2 targets.  The ambient
simples themselves have the cyclic distinct-target SDR

    S_j <. Filt(S_j,S_{j+1})   (indices modulo n, n>=3).       (3.3)

**T1 launch theorem.**  All non-full rank-1 sources have simultaneous,
collision-free first edges.  Applied to the residual set (2.2), only full
bricks can be stuck at the first seam.

Moreover every brick of proper support is automatically non-full: any
ambient simple outside its support satisfies (3.1).  Hence every full brick
is sincere, and the only residual sources without a T1 launch are sincere
full/T1-stuck bricks.

This is stronger than the Boolean baseline at the first seam: it also uses
supported simple partners and therefore includes transverse T1 edges.  It is
still not the rank-1 symmetric linkage theorem.  Distinct launched paths may
collide later, and a downstream vertex cut can remain even when no source is
full.

## 4. P2 two-fiber rank-gap theorem

Let `C^-` be a negative-deviation core of rank `r` and support `F`, `|F|=f`.
P2 says that rank-`f-r` cores of the same support occur with equal
multiplicity; choose any such `C^+`.  Their Boolean-fiber rank intervals are

    I^- = [r, r+n-f],
    I^+ = [f-r, n-r].                                         (4.1)

The number of global ranks strictly between these intervals is

    g(C^-) = (f-r)-(r+n-f)-1
            = 2(f-r)-n-1.                                    (4.2)

**Two-fiber rank-gap theorem.**  If `g(C^-)>0`, no saturated path whose
vertices all lie in `Fib(C^-) union Fib(C^+)` can cross from the lower fiber
to the upper fiber.  Every such path must use vertices from other core fibers
at all `g(C^-)` missing ranks.

**Proof.**  Equation (4.1) shows that neither chosen fiber has a vertex in
any of the `g(C^-)` ranks between `max I^-` and `min I^+`.  A saturated path
contains one vertex in every intervening rank. ∎

For the rank-one residuals, `r=1`, so

    g(B)=2|supp B|-n-3.                                       (4.3)

In particular, a sincere rank-one core has `f=n` and

    g=n-3.

Thus for every `n>=4`, a sincere brick source--and in particular every full
brick source--cannot be routed to *any* P2 rank-mirror sink inside the union
of the two mirror fibers.  Its path must contain third-fiber vertices at each
of ranks `2,...,n-2`.  The `n=3` exception has `g=0`, explaining why a
two-fiber/coatom landing mechanism can exist only in the three-simple world.

This rank obstruction is independent of, and complementary to, the stronger
categorical SMC No-Mirror Theorem: P2 mirrors have the right rank but no
canonical order relation and can be separated by a rank gap; the canonical
`phi` mirror is a complement and is incomparable with the stuck source even
when rank intervals overlap.

## 5. Exact remaining Hall demand

After the automatic Boolean paths of §2 are installed, the remaining
rank-one linkage problem is exactly a residual unit-capacity flow of value
`D_1` from (2.2) to (2.3).  Sections 3--4 prove two non-target-equivalent
facts about it:

1. every non-full source has a distinct T1 launch, so a first-seam Hall
   obstruction localizes to full bricks after the usual alternating-path
   displacement; and
2. high-support, especially full, sources provably require genuinely
   multi-fiber routes.

What remains unproved is the downstream/multi-fiber cut bound.  Neither P2's
supportwise equality (2.4), the 2-SMC complement, nor the T1 launch theorem
controls collisions through intermediate ranks or guarantees distinct sinks.
That residual max-flow assertion is precisely the `i=1` instance of the
symmetric-linkage criterion, and must not be called automatic.

## 6. Stress against the campaign data

- The No-Mirror census records 2,181 stuck cores with nonzero canonical
  mirror core and 146 with zero mirror core; direct canonical two-fiber
  routing is therefore unavailable throughout that stress population.
- Nevertheless the exact rank-4 and rank-5 SCD censuses
  (`2026-07-11-2324-codex-core-defect-and-rank4-flow.md` and
  `2026-07-11-2353-codex-rank5-scd-exact-cover.md`) produce global path
  packings in all 654+183 cases.  Those paths necessarily realize the
  third-fiber behavior proved in §4 for high-support sources.
- `Psi(D4)` has an SBD and hence all symmetric linkages, despite NMP failure.
  Thus none of the automatic lemmas reintroduces normalized matching.

The empirical success is therefore located exactly where it should be: not in
P1/P2 mirror pairs, but in global residual routes through additional fibers.

## Proposed ledger changes

- Proposed proved/agent theorem: exact P1 classification of rank-1 and
  rank-`n-1` endpoints, automatic baseline (2.1), residual sets (2.2)--(2.3),
  and supportwise deficit formula (2.5).
- Proposed proved/agent theorem: collision-free T1 launches for all non-full
  bricks; only sincere full/T1-stuck bricks lack such a launch.
- Proposed proved/agent theorem: P2 two-fiber rank-gap theorem (4.1)--(4.3);
  for `n>=4`, every sincere rank-one source requires third-fiber vertices in
  all intermediate ranks `2,...,n-2`.
- Frontier for this lemma: prove a module-specific lower bound on every
  downstream residual cut from `U_1` to `Z_1`; P1/P2 and direct mirror pairing
  alone provably cannot do so.
- No change to the MAIN CONJECTURE status.
