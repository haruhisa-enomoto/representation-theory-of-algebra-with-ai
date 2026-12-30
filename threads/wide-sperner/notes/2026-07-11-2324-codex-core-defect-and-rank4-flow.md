Date: 2026-07-11 23:24 JST
Agent: codex
Type: proof

# Boolean-core audit, the exact k-defect calculus, and a rank-4 SCD flow theorem

Campaign subtask: audit ledger rows 5--6 (P1/P2) and the chain-profile
framework of `2026-07-11-2140-claude-chain-profile-framework.md`, then seek a
general-n merge statement that survives the out-fork, `Psi(D4)`, and the new
n=4,5 census laws.  This note is independent of the live n=3 RES-1/RES-2
route.

## 1. Independent audit of P1/P2

Let `S` be a semibrick, let `supp(S)` be the union of its brick supports, and
call a simple member `S_i` free when `i` is outside the support of every other
member.  Remove all free simples to obtain `core(S)`.

### P1, including the order statement (reproved)

The map

    S |-> (core(S), D(S))

is a bijection between semibricks and pairs `(C,D)` where `C` is a core and
`D` is a subset of the complement of `supp(C)`.

Proof.  Removing free simples cannot make a previously non-free simple free:
a witness containing its vertex is non-simple, hence is not removed.  Thus the
remainder is a core.  Conversely, if `i` is outside `supp(C)`, then `S_i` is
Hom-orthogonal to every member of `C`; distinct ambient simples are mutually
Hom-orthogonal.  Hence `C union D` is a semibrick, and its free simples are
exactly `D`.  These operations are inverse.  This is the module version of the
flag-canonical-join proof in the archived P1/P2 memo, checked independently.

There is one distinction worth making explicit.  The abstract lattice theorem
proves the canonical-join-set bijection and counting identity; it does not by
itself prove that a fiber is an induced Boolean **subposet of the CLO**.  For
wide subcategories the order claim has the following direct proof.  Put

    W_D = Filt(C union {S_i : i in D}).

If `D subset E`, then `W_D subset W_E`.  Conversely, if `W_D subset W_E` and
`i in D`, then the ambient simple `S_i` belongs to `W_E`.  An ambient simple
lying in a wide subcategory is a simple object of that wide subcategory, so it
must occur in its defining semibrick `C union E`.  Since `i` is outside
`supp(C)`, this forces `i in E`.  Thus `W_D subset W_E` iff `D subset E`.
The fiber is indeed an induced Boolean `B_(n-|supp C|)` on ranks
`rk C,...,rk C+n-|supp C|`.

Consequently

    w_A(t) = sum_C t^(rk C) (1+t)^(n-|supp C|).

### P2 (reproved, conditional only on the known rank symmetry input)

For `F subset [n]`, set

    c_F(t) = sum_{C core, supp(C)=F} t^(rk C).

For the idempotent quotient `A_E`, P1 gives

    w_(A_E)(t) = sum_(F subset E) c_F(t) (1+t)^(|E|-|F|).

Boolean-lattice inversion yields

    c_F(t) = sum_(E subset F) (-(1+t))^(|F|-|E|) w_(A_E)(t).

Each summand has center `(|F|-|E|)/2 + |E|/2 = |F|/2`, using the known rank
symmetry for `wide(A_E)`.  Hence every `c_F` is palindromic about `|F|/2`.
This verifies the proofs behind ledger rows 5--6.  The only non-elementary
input retained is the already owner-affirmed rank symmetry theorem, also the
input explicitly isolated in the archived proof.

## 2. The k-excess / Boolean-overlap defect theorem (general n)

For a chain `Q` and integer `k >= 1`, define its k-profit

    pi_k(Q) = (|Q|-k)_+.

For a disjoint chain family `P`, put `pi_k(P)=sum_Q pi_k(Q)`.  If the ambient
poset has `N` elements, then every k-family `X` satisfies

    |X| <= N - pi_k(P),                                      (2.1)

because `X` meets a chain `Q` in at most `min(k,|Q|)` elements.

Let

    beta_k(m) = sum of the k largest entries of
                (binom(m,0),...,binom(m,m)),

where all entries are taken when `k >= m+1`.  A symmetric chain
decomposition of `B_m` has k-profit `2^m-beta_k(m)`.

**Theorem 2.1 (exact fiber baseline and defect).**  Suppose a graded poset
`P` is partitioned into induced Boolean fibers `B_(m(C))` (in particular, use
the P1 fibers of `wide(A)`).  Let `w` be its Whitney vector, let `S_k(w)` be
the sum of its k largest entries, and define

    B_k = sum_C (2^(m(C)) - beta_k(m(C))),
    Delta_k = (N-S_k(w))-B_k
            = sum_C beta_k(m(C)) - S_k(w).                  (2.2)

Then:

1. `Delta_k >= 0`.
2. If `Delta_k=0`, the union of fiberwise SCDs proves that `P` is
   k-Sperner, with no transverse comparabilities required.
3. More generally, any recutting of the fiber chains into a chain family
   whose k-profit gains at least `Delta_k` proves k-Sperner by (2.1).
4. If `Delta_k=0` for every k, `P` is strongly Sperner.  In particular, if
   all fibers have the same center, all `Delta_k` vanish: the same global
   k-rank window is individually optimal in every shifted binomial fiber.

Proof.  Write `v_C(r)` for the shifted binomial rank vector of fiber `C`.
Then

    S_k(w) = max_(|R|=k) sum_C sum_(r in R) v_C(r)
           <= sum_C max_(|R|=k) sum_(r in R) v_C(r)
            = sum_C beta_k(m(C)).

This proves (1).  Fiberwise SCDs have total k-profit `B_k`; if the defect is
zero, (2.1) gives `|X| <= S_k(w)`, proving (2).  Statement (3) is the same
inequality after recutting; (4) follows for every k.  For common-centered
fibers, choose the k ranks nearest the common center (with any consistent tie
choice); that set is optimal in every fiber, so equality holds above.  QED.

For bookkeeping, concatenating chains of lengths `a,b` has exact gain

    g_k(a,b) = (a+b-k)_+ - (a-k)_+ - (b-k)_+.               (2.3)

The important flexibility is that the recutting and chain certificate may
depend on `k`.  Requiring one profile-exact partition asks for one partition
which is simultaneously optimal for every `k`; this is a useful stronger
target, but it is not required by strong Sperner.  Also, if the phrase
"find recuts gaining Delta_k" is left completely global, Greene--Kleitman
duality makes it equivalent to k-Sperner itself.  Thus (2.2) is a genuine
localization only when the gain is forced by an additional local
representation-theoretic routing lemma.

## 3. First-contact arithmetic

### The 32-wide out-fork

Its P1 fibers are one `B_4` and four centered `B_2` fibers.  The required
k-profits and fiber baselines are both

    (18,10,2,1,0),

so

    Delta(out-fork) = (0,0,0,0,0).

Theorem 2.1 proves strong Sperner immediately.  This explains why the fork is
difficult for boundary-preserving SBD transfer but completely harmless for
the chain-profit framework.

### `Psi(D4)`

The independently rechecked P1 census is

    1 B_4,  6 B_2,  24 B_1,  104 B_0.

For Whitney vector `(1,44,102,44,1)`, the required k-profits are

    N-S_k = (90,46,2,1,0),

while the Boolean-fiber baselines are

    B_k   = (46,12,2,1,0).

Therefore

    Delta(Psi(D4)) = (44,34,0,0,0).                         (3.1)

Only `k=1,2` require transverse recutting; `k>=3` follows from P1 alone.
The fiberwise SCD chain profile is

    1 x length 5, 9 x length 3, 24 x length 2, 112 x length 1,

whereas the demanded all-k profile is

    1 x length 5, 43 x length 3, 58 x length 1.

Thus `Psi(D4)` forces substantial recutting (exact gains 44 and 34), in
agreement with the archived fact that its SBD blocks generically break several
fibers.  The known `Psi(D4)` SBD supplies the gains, so the theorem passes the
NMP-killer without assuming normalized matching.

## 4. P1/P2 alone cannot supply the missing gain (explicit lattice)

Here is a 12-element bounded graded **lattice** with P1-shaped induced Boolean
fibers and P2 symmetry, but which is not even Sperner.

Start with the Boolean skeleton `B_3`: atoms `x1,x2,x3`, coatoms `y1,y2,y3`,
with `xi < yj` iff `i != j`.  Add two atoms `a1,a2` lying only below `y1`,
and two coatoms `b1,b2` lying only above `x1`; add no other rank-1/rank-2
relations.  Any two atoms have at most one common coatom and any two coatoms
have at most one common atom; if there is none their join/meet is top/bottom.
Hence this bounded rank-3 poset is a lattice.

Declare the Boolean skeleton to be the zero-core `B_3` fiber and the four new
elements to be singleton `B_0` fibers, with `a1,a2` full-support rank-1 cores
and `b1,b2` full-support rank-2 cores.  Then

    c_[3](t)=2t+2t^2,
    w(t)=(1+t)^3+2t+2t^2=1+5t+5t^2+t^3,

so the core polynomial is P2-palindromic and every fiber has exactly the P1
shape.  Nevertheless

    {a1,a2,y2,y3,b1,b2}

is a 6-element antichain, larger than the maximum rank size 5.  Numerically,
`Delta_1=2` and the order supplies insufficient transverse gain.

This countermodel is not asserted to be `wide(A)`.  Its point is exact: no
theorem using only P1/P2 counts, deviations, and the internal Boolean orders
can prove the conjecture.  A module/CLO-specific expansion theorem across
fibers is indispensable.

## 5. A profile-exact construction in rank 4

**Lemma 5.1 (rank-4 SCD flow criterion).**  Let `P` be a bounded graded poset
of rank 4 with Whitney vector `(1,a,b,a,1)`, `b>=a`.  Then `P` admits an SCD
iff its cover graph contains `a` vertex-disjoint saturated paths

    rank 1 -> rank 2 -> rank 3

covering every rank-1 and every rank-3 element.  The condition is one integral
unit-capacity max-flow problem.

Proof.  Given the paths, attach bottom and top to one path.  This gives one
length-5 chain, `a-1` length-3 chains, and the `b-a` unused middle elements as
singletons: exactly an SCD.  Conversely, the only possible SCD profile for
`(1,a,b,a,1)` is `1 x 5, (a-1) x 3, (b-a) x 1`; deleting bottom/top from its
length-5 chain gives the required path packing.  QED.

The criterion was run on every existing applet-certified n=4 case in the
quadratic-monomial representation-finite string corpus: **654/654 pass**,
with explicit flow-path certificates and zero failures.  This is stronger
than the already recorded 654/654 exact strong-Sperner result.  The largest
case has 184 wides, Whitney `(1,39,104,39,1)`, and flow 39/39.

Artifacts:

- `experiments/wide-sperner/n4_scd_flow_census.py`
- `data/wide-sperner/n4_scd_flow_census_v1.json`
- `results/wide-sperner/n4_scd_flow_census_v1.md`
- command: `bash tools/uv-run python experiments/wide-sperner/n4_scd_flow_census.py`

This also survives the n=4 census population containing T1-stuck rank-1
cores.  At n=5, the existing census has 1714 T1-stuck rank-2 deviant cores,
and the verbatim SMC simple-free escape law is refuted 829 times; therefore a
general recut theorem cannot be a one-core/one-coatom or rank-1-only lift of
the n=3 mechanism.  The k-defect theorem deliberately uses arbitrary
transverse comparabilities and k-dependent recuts, so it is compatible with
those laws rather than contradicted by them.

## 6. Exact remaining obligation for this route

The useful new invariant is the vector `Delta(A)=(Delta_k)`: it separates the
part proved for free by P1 from the transverse order content.  A genuinely
advancing general theorem must now force **local recut packets** whose gains
sum to `Delta_k`, separately for each nonzero k.  Merely asserting existence
of a global routing with that gain is target-strength by Greene--Kleitman and
is not a reduction.  P2/SMC deviation mirrors can organize candidate packets,
but the n=4,5 refutation shows they cannot prescribe a simple-free landing or
a one-to-one paired-fiber merge.

## Proposed ledger changes

- Rows 5--6: append `independently reproved: codex 2026-07-11`; distinguish
  the abstract counting theorem from the module-specific induced-Boolean
  order proof in section 1.
- New proved/agent lemma: Theorem 2.1, exact Boolean-overlap defect `Delta_k`;
  `Delta_k=0` automatically proves k-Sperner.  Record the battery values
  out-fork `(0,0,0,0,0)` and `Psi(D4)=(44,34,0,0,0)`.
- New verified-computationally row: all 654 existing n=4 applet-certified
  representation-finite string cases admit explicit SCDs by Lemma 5.1's
  max-flow construction (scope and artifacts above).
- Dead-end clarification: P1/P2 numerical/core-fiber data alone do not force
  even Sperner (section 4 lattice); an unrestricted `gain Delta_k` routing
  assertion is equivalent-strength and must not be presented as a reduction.
