Date: 2026-07-11 23:41 JST
Agent: codex
Type: proof

# Adjacent matchings: exact strength, Boolean-fiber escape, and the global obstruction

Campaign subtask: determine the weakest useful implication of the observed
ordinary adjacent-rank matchings, and isolate their Hall content over the P1
core fibers.  The conclusions are:

1. ordinary adjacent matchings prove Sperner, but not strongly Sperner, even
   after adding bounded lattice structure, self-duality by complements, and
   SCDs on every proper principal lower interval;
2. a *single* saturated adjacent-matching path cover has the profile needed
   for strong Sperner iff it is already an SCD--so this version of the route
   cannot be weaker than SCD;
3. a genuinely weaker formulation allows a different truncated-profile path
   cover for each `k`;
4. P1 gives a canonical partial matching at every adjacent seam.  Its exact
   remaining obstruction is a unit-capacity alternating-path flow sourced
   only in fibers already past their local centers;
5. at the rank-1--2 seam, module structure improves this: simple-partner T1
   edges match every non-full brick injectively, so the obstruction is sourced
   only at full/T1-stuck bricks.

All proofs below are order-theoretic except §5, which uses the standard
semibrick--wide dictionary.  No claim below resolves the main conjecture.

## 1. Adjacent matchings give exactly an ordinary Sperner certificate

Let `P` be a finite graded poset of height `n`, with symmetric unimodal
Whitney numbers `w_0,...,w_n`.  Put `h=floor(n/2)` and

    a_i = w_i - w_{i-1}  (0 <= i <= h),   w_{-1}=0.

Suppose that for every adjacent pair of ranks one can choose a cover-graph
matching which saturates the smaller rank (a perfect matching when the sizes
are equal).  The union of these matchings is a spanning disjoint union of
saturated chains: every vertex has at most one chosen edge upward and at most
one downward.  Unimodality makes every component run through the central
maximum plateau.  Hence there are exactly `max_i w_i` chains.  Every antichain
meets each at most once, while a largest rank is an antichain, so `P` is
Sperner.

This implication stops at `k=1`.

### A sharp bounded-lattice counterexample

Let `L` have ranks

    {0}; {a,b,c}; {p,q,r,s}; {u,v,w}; {1}

and cover relations

    0 < a,b,c;
    a < p,q,   b < r,   c < s;
    q < u,     p < v,   r,s < w;
    u,v,w < 1.

It is the horizontal sum (common `0,1`) of the two bounded lattices on

    {0,a,p,q,u,v,1}   and   {0,b,c,r,s,w,1},

so it is a bounded graded lattice.  Its Whitney vector is
`(1,3,4,3,1)`.  Adjacent smaller-side matchings exist, for example

    0--a;
    a--p, b--r, c--s;
    q--u, p--v, r--w;
    u--1.

Nevertheless

    {r,s,u,v}  and  {b,c,p,q}

are two disjoint antichains.  Their union has size `8`, exceeding the sum
`4+3=7` of the two largest Whitney numbers.  Thus `L` is not 2-Sperner.

The example also defeats two natural repairs simultaneously.

- Every proper principal lower interval has an SCD: all are chains except
  `[0,w]`, which is the union of the symmetric chains
  `0<b<r<w` and `c<s`.
- There is a rank-reversing order-reversing involution, every pair of which
  consists of lattice complements:

      0 <-> 1,  a <-> w,  p <-> r,  q <-> s,
      v <-> b,  u <-> c.

Therefore proper lower-interval recursion plus even an involutive
rank-reversing complement plus all ordinary adjacent matchings still does not
imply strong Sperner.  What is missing is compatibility among the matchings
at the middle.

## 2. Endpoint-coupling theorem: profile-exact means SCD

Fix an adjacent matching system as in §1 and let `C` be its spanning path
cover.  Every path starts at a rank `i <= h` and ends at a rank `n-j` with
`j <= h`.  Let `x_{ij}` be the number of paths of this type.  The start and
end distributions depend only on the Whitney vector:

    sum_j x_{ij} = a_i = sum_j x_{ji}.

Such a path has length `n+1-i-j`.  The chain-length profile conjugate to the
sorted Whitney vector consists of

    a_i copies of length n+1-2i,   0 <= i <= h.                 (2.1)

**Endpoint-coupling theorem.**  The path cover `C` has profile (2.1) iff
`x_{ij}=0` for `i != j`.  Equivalently, a profile-exact saturated adjacent
path cover is precisely a symmetric chain decomposition.

**Proof.**  The reverse implication is immediate.  For the forward one, the
longest possible path has length `n+1`, attained only by type `(0,0)`.
Profile (2.1) demands `a_0` such paths, so `x_{00}=a_0`; the row and column
margins exhaust row and column 0.  Remove them.  Inductively, after rows and
columns below `i` have been exhausted, the longest remaining possible length
is `n+1-2i`, attained only by `(i,i)`.  Its demanded multiplicity is `a_i`,
so `x_{ii}=a_i`.  This exhausts every row and column. ∎

Thus “choose all adjacent matchings compatibly so their union has the exact
profile” is not a relaxation of SCD.  Ordinary matching proves only that the
coupling matrix has the correct equal margins; strong Sperner needs additional
control of that coupling.

There is, however, a genuinely weaker adjacent-path statement.  For an
integer `k >= 1`, define the truncated cost

    Phi_k(C) = sum_{i,j} x_{ij} min(k, n+1-i-j),

and let `S_k` be the sum of the `k` largest Whitney numbers.  The formal SCD
profile gives the identity

    S_k = sum_i a_i min(k, n+1-2i).                             (2.2)

Every union of `k` antichains meets a chain `C` at most
`min(k,|C|)` times.  Hence:

**Truncated-profile criterion.**  If, for a given `k`, there is an adjacent
matching system `C_k` with `Phi_k(C_k)=S_k`, then `P` is `k`-Sperner.  If this
holds for every `k`--with `C_k` allowed to depend on `k`--then `P` is strongly
Sperner.

This is the weakest direct certificate supplied by adjacent path covers: a
larger truncated cost gives no `S_k` upper bound.  The compatibility defect

    Delta_k(C) = Phi_k(C)-S_k >= 0

measures exactly what ordinary adjacent matching leaves unresolved.  Always
`Delta_1=0`; the lattice above has `Delta_2 >= 1` for every such cover because
its 2-width is 8.

## 3. The Boolean-fiber escape theorem

Now suppose `P` is partitioned into induced Boolean fibers `F_alpha`, with
`F_alpha` isomorphic to `B_{m_alpha}` and spanning global ranks
`r_alpha,...,r_alpha+m_alpha`.  This is the P1 situation for `wide(A)`, where

    r_C = rk(C),  m_C = n-|supp C|,
    center(F_C) = n/2 + delta(C).

Fix an increasing adjacent seam `P_k,P_{k+1}`, so
`|P_k| <= |P_{k+1}|`.  Inside every Boolean fiber, choose a matching between
its two slices which saturates the smaller slice; their disjoint union is a
matching `M_0` in the full adjacent cover graph.  If

    b_{alpha,k} = binom(m_alpha, k-r_alpha)

(with the binomial interpreted as zero outside its range), then exactly

    u_{alpha,k} = max(b_{alpha,k}-b_{alpha,k+1},0)               (3.1)

left vertices remain unmatched in that fiber.  These are precisely the
fibers whose local center lies strictly below the seam:

    r_alpha + m_alpha/2 < k+1/2.                               (3.2)

Let `U` be the union of the unmatched left vertices and `Z` the unmatched
right vertices.  Orient every non-`M_0` adjacent edge left-to-right and every
`M_0` edge right-to-left, and give vertices unit capacity.

**Boolean-fiber escape theorem.**  There is a matching saturating all of
`P_k` iff this alternating network has `|U|` pairwise vertex-disjoint directed
paths from `U` to distinct vertices of `Z`.

**Proof.**  Matchings saturating the smaller of two consecutive Boolean
levels exist by the standard Boolean SCD (or directly by the incidence
double count and Hall), proving the construction and (3.1); comparison of
successive binomial coefficients gives (3.2).  If the directed paths exist,
toggle `M_0` along all of them; vertex-disjointness makes the result a matching
and it now saturates every vertex of `U` as well.  Conversely, if `M` saturates
`P_k`, the symmetric difference `M triangle M_0` decomposes into alternating
cycles and paths.  Each `M_0`-unmatched left vertex is an endpoint of a
different path whose other endpoint is `M_0`-unmatched on the right, giving
the required paths. ∎

Equivalently, failure is certified by a unit-capacity `U`--`Z` cut smaller
than `|U|`; this is the precise Hall obstruction after the canonical Boolean
matching is installed.  Note also

    |Z|-|U| = |P_{k+1}|-|P_k| >= 0,

so only routing, not total capacity, can fail.  In the wide-category
language, sources occur only in negative-deviation fibers already descending
before the global middle, and any successful path must use transverse
inter-fiber containments (T1/T2 moves) to steal and reroute Boolean matches.
The upper-half statement is the order-dual version.

This is an exact reduction for *ordinary adjacent matching*, not an
equivalent-strength reduction of the main conjecture.  Even success at every
seam leaves the coupling defects of §2.

## 4. Stress against the NMP killers

The existing exact census `2026-07-11-2318-codex-n45-exact-sperner-census.md`
shows that all 837 tested representation-finite `n=4,5` string cases pass
ordinary smaller-side matching at every seam, while cases 83877, 134102 and
158550 fail NMP at ranks 1--2.  Therefore the escape network in §3 has full
unit routing in all three cases even though their normalized/fractional Hall
demands fail.  This cleanly separates the present integral mechanism from the
dead NMP route.

For the Coxeter stress poset `Psi(D4)`, ledger row 4 supplies an SBD and hence
an SCD.  It therefore has a diagonal endpoint coupling and zero
`Delta_k` for all `k`, despite the recorded NMP failure.  Thus both the local
escape theorem and the global compatibility target survive the first-contact
battery.

## 5. A module-theoretic improvement at ranks 1--2

Let `A` have `n >= 3` simples.  Rank-1 elements of `wide(A)` correspond to
bricks.  Call a brick **full** if it has no ambient simple partner, i.e. no
simple `S_i` with

    Hom(B,S_i)=0=Hom(S_i,B).

For a non-simple brick this is equivalent to
`top-supp(B) union soc-supp(B)=[n]`.  Every non-full non-simple brick `B`
has a simple partner; choose one, `S_{p(B)}`, and match

    Filt(B)  -->  Filt(B,S_{p(B)}).

These targets are pairwise distinct: equality of two target wides forces
equality of their simple-object semibricks
`{B,S_{p(B)}}={C,S_{p(C)}}`, hence `B=C`.  They are also distinct from all
Serre rank-2 wides.  Match the `n` simple bricks to distinct Serre rank-2
wides by the cyclic SDR

    S_i --> Filt(S_i,S_{i+1})  (indices modulo n).

**Simple-partner partial-SDR theorem.**  The rank-1--2 membership graph has a
matching saturating every non-full brick.  Its only unmatched left vertices
are full/T1-stuck bricks.

Apply the alternating-path argument of §3 to this stronger partial matching.
It yields an exact rank-1--2 criterion: a full rank-1 matching exists iff the
full bricks admit pairwise vertex-disjoint alternating escape paths to unused
rank-2 wides.  In particular, if there are no full bricks, ordinary matching
from rank 1 to rank 2 holds for every `n >= 3`.  When full bricks exist, direct
deep memberships and filtered T2 memberships are the first escape edges;
longer paths are precisely the generalized displacement/theft mechanism.

This localizes the only possible rank-1 Hall obstruction without assuming
NMP, an SBD, or the `n=3` special package.

## Consequence for the campaign route

A proof by one global family of adjacent matchings is an SCD proof in disguise
(§2).  A genuinely weaker strong-Sperner attack must either:

- build separate `k`-compatible path covers satisfying (2.2), or
- build a branching spanning subposet that is strongly Sperner without being
  a union of one profile-exact chain cover.

P1 and simple-partner edges reduce the local work to explicit alternating
escape networks, but the main new theorem still needed is compatibility of
those routings across seams (or separately for every truncation `k`).  The
12-element lattice shows that lower-interval induction and complements, even
in their strongest abstract forms, cannot supply this compatibility by
themselves.

## Proposed ledger changes

- Proposed new proved/agent row: ordinary adjacent smaller-side matchings imply
  Sperner; a saturated adjacent path cover is profile-exact iff it is an SCD;
  the separate-`k` truncated-profile criterion is sufficient for strong
  Sperner.
- Proposed new proved/agent row: Boolean-fiber escape theorem, localizing each
  ordinary adjacent Hall problem to unit-capacity alternating paths sourced in
  fibers already past their local centers.
- Proposed new proved/agent row: simple-partner partial SDR at ranks 1--2 for
  all `n >= 3`; only full/T1-stuck bricks remain as sources of Hall obstruction.
- Proposed dead-end guard: ordinary adjacent matching, even together with a
  bounded graded lattice, SCD proper lower intervals, and a rank-reversing
  complement anti-automorphism, does not imply strong Sperner (the explicit
  `(1,3,4,3,1)` lattice in §1).
- No change to the MAIN CONJECTURE status.
