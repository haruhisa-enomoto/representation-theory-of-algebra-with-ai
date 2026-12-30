Date: 2026-09-05T11:59:05+09:00
Agent: codex
Type: proof and exact computational obstruction

# Endpoint matchings suffice for saturated routing in wide lattices

For every finite graded lattice in which every interval of rank two has at
least two middle elements, the maximum size of a matching between two ranks
in the comparability graph equals the maximum number of vertex-disjoint
saturated chains between those ranks. The same assertion holds for arbitrary
subsets of the two ranks. The endpoints may be re-paired.

The theorem applies to `wide(A)` for every tau-tilting finite algebra, hence
throughout the representation-finite campaign. It eliminates the previously
open large-demand routing and termination problem. It does **not** prove the
wide-Sperner conjecture: the remaining assertion is the perfect-matching
condition between symmetric ranks.

Evidence status: `proved/agent` for the proof and its application below.
The argument belongs to the Lehman--Ron/shadow-matching literature; no novelty
claim is made for the abstract lattice theorem. The exact hypotheses used
here are proved explicitly rather than attributed to an inaccessible source.

## 1. Literature and conventions

Write `L_j` for rank `j`, and `x <. y` for a cover. Say that `L` is
**2-thick** when `rk(v)-rk(u)=2` implies that `[u,v]` has at least two middle
elements. All lattices and graphs in this note are finite.

Mark J. Logan and Shahriar Shahriari, *A new matching property for posets and
existence of disjoint chains*, Journal of Combinatorial Theory, Series A
108 (2004), 77--87, DOI `10.1016/j.jcta.2004.06.002`, introduces the relevant
shadow-matching extension of Lehman--Ron. The publisher abstract was checked,
but the full paper was not accessible in this session; its precise general
theorem is not being promoted to `proved/literature` here.

Paul Bastide, Carla Groenland, Hugo Jacob and Tom Johnston, *Exact antichain
saturation numbers via a generalisation of a result of Lehman-Ron*,
arXiv:2207.07391v2, published in Combinatorial Theory 4(1) (2024), supplies
the proof architecture used below. Checkable source:
`references/items/arxiv/2207.07391v2/source/main.tex`, lines 275--433,
especially labels `lem:size_Q` and `lem:complete_chains`. Their statements
are for the Boolean lattice. Sections 2--4 below prove the required
replacement for 2-thick lattices and give the endpoint-only induction.
The authors explicitly discuss extension beyond the Boolean lattice at
lines 731--733. Thus this is an attributed adaptation, not an independent
rediscovery of that proof architecture.

Forward citations of the Logan--Shahriari paper were checked with
`tools/reference_citations.py doi:10.1016/j.jcta.2004.06.002 --json`;
the completed discovery result returned nine leads, including the Bastide
et al. paper. A citation search is discovery evidence, not an exhaustive
novelty certification.

## 2. Strict local shadow injections

Let `y <. x`. For each lower cover `z <. y`, choose a middle element
`u_z != y` of `[z,x]`. Then `u_z <. x` and `y meet u_z=z`.
Indeed the meet lies between `z` and `y`, and cannot equal `y` because
`u_z` and `y` are distinct elements of the same rank. Consequently all
`u_z` are distinct. We obtain an injection from the lower covers of `y`
to the lower covers of `x` avoiding `y`, with `z <. u_z`.

Dually, for `s <. q`, the upper covers `R` of `q` admit distinct elements
`u_R` with `s <. u_R <. R` and `u_R != q`. Injectivity follows from
`q join u_R=R`.

These injections remain inside the relevant intervals. That localization,
rather than an inequality between unrestricted cover counts, is what the
following proof uses.

## 3. The three-level counting lemma

Fix a rank `r`. Let `R` be a set of `m` elements of rank `r`, and let `S`
consist of `m-1` distinct elements of rank `r-2` and one additional element
`a` of rank at most `r-2`. Assume a bijection `f:R -> S` with `f(b)<b`.
Define

    Q = {q in L_(r-1) : s<q<b for some s in S and b in R}.

**Lemma.** `|Q| >= m`.

**Proof.** Suppose otherwise and choose a counterexample with minimal `m`.
The case `m=1` is impossible by gradedness. Applying minimality to any
`m-1` paired endpoints shows `|Q|>=m-1`, so `|Q|=m-1`.
For every nonempty proper paired subfamily the same bound holds for its
own middle set. If that subfamily omits `a`, designate one of its rank
`r-2` elements as the additional element when applying the lemma.

Use the three-level directed graph with arcs `s -> q -> b` whenever
`s<q<b`, where `s in S`, `q in Q`, and `b in R`. There are no other arcs,
even if `a` is comparable with another member of `S`. Denote its in- and
out-degrees by `d^-` and `d^+`.

For every arc `q -> b`,

    d^-(q) <= d^-(b).                                    (3.1)

To see this, map the regular members `s` of `S` below `q` to the distinct
alternative middle elements of `[s,b]` from Section 2, all different from
`q`. If `a<q`, map `a` to `q` itself. All images belong to `Q` and lie
below `b`.

For every arc `s -> q`,

    d^+(q) < d^+(s).                                     (3.2)

Choose `z` of rank `r-2` with `s<=z<.q`; use `z=s` for regular `s`.
For each upper neighbor `b` of `q`, Section 2 supplies a distinct
`u_b != q` with `z<.u_b<.b`. These elements belong to `Q`, are above `s`,
and omit the further neighbor `q` of `s`.

Minimality implies Hall's condition for every proper subset of `R` in
the bipartite graph `R--Q`: the middle set of the corresponding paired
subfamily is contained in its neighborhood. Thus deleting any one vertex
`b_0` of `R` leaves a perfect matching to `Q`. By (3.1), summing along
this matching and then including `b_0` gives

    sum_(b in R) d^-(b) > sum_(q in Q) d^-(q),            (3.3)

where strictness follows because `b_0` has a middle neighbor along its
paired interval. Exactly the same Hall argument gives a perfect matching
`S\{s_0} -> Q`. By (3.2),

    sum_(s in S) d^+(s) > sum_(q in Q) d^+(q).            (3.4)

But the left side of (3.3) equals the right side of (3.4), and its right
side equals the left side of (3.4), by counting the two sets of graph
edges. This is a contradiction. QED.

## 4. Inserting one additional middle element

Suppose `m-1` disjoint saturated chains run from rank `r-2` to rank `r`,
and that additional unused elements `a<b` have ranks at most `r-2` and
exactly `r`, respectively.

**Insertion lemma.** Their endpoints can be re-paired to give `m` disjoint
three-level chains. Each original source of rank `r-2` still has a
saturated chain, the source `a` is joined to ranks `r-1` and `r`, and all
`m-1` originally occupied middle elements are retained. Exactly one new
middle element is used.

**Proof by induction on `m`.** The case `m=1` follows by gradedness.
Let `S,R` be all lower and upper endpoints, paired by the old chains and
`a<b`; write `T` for the old middle set. Section 3 gives a set `Q` of
possible middles with `|Q|>=m>|T|`. Choose `q_0 in Q\T`.

In the three-level graph on `S`, `T union {q_0}`, and `R`, either there
are `m` disjoint paths, proving the assertion, or there is a vertex cut
`C` of size `m-1`. This follows from vertex Menger, since the `m-1` old
paths already exist. Endpoints count as vertices for the cut.
The cut contains an endpoint: a middle-only cut would have to remove all
`m` middle vertices, each of which lies on some source--target path.

Retain exactly those original endpoint pairs neither of whose endpoints
lies in `C`. Let their number be `k`, with endpoint sets `S*,R*`. Put
`c=|C intersect (T union {q_0})|`. Counting deleted pairs gives

    c = m-1-|C intersect S|-|C intersect R| < k < m.

Every surviving old chain has its middle in `C`. There are fewer than
`k` such middle vertices, so the pair `a<b` survives. Thus the surviving
old middle set `T*` has size `k-1` and lies in `C`.

Apply induction to those `k-1` old chains and `a<b`. It gives `k`
disjoint paths using all of `T*` and one additional middle `q_1`.
If `q_1` is outside `T`, retain the original chains of all removed pairs
and splice in the new paths; the middle sets and endpoint sets are
disjoint, so this proves the assertion.
If `q_1 in T`, all new paths lie in the original graph, have endpoints
outside `C`, and must meet its middle part. This contradicts `k>c`.
QED.

## 5. Arbitrarily many demands

**Theorem.** Let `p<q`, `X subset L_p`, and `Y subset L_q` with
`|X|=|Y|=m`. If there is a bijection `f:X -> Y` with `x<f(x)`, then
there are `m` vertex-disjoint saturated chains from `X` to `Y`.
The pairing of endpoints need not be `f`.

**Proof by induction on `m`.** For `m=1`, choose a saturated chain.
For larger `m`, remove one pair `a<b`. Induction gives
`m-1` disjoint saturated chains for the other endpoints. Adjoin the
two-element chain `a<b`. Its endpoints are unused, since all endpoints
in each of the two ranks are distinct.

Maintain `m-1` saturated chains from rank `p` to rank `q` and one chain
consisting of `a` followed by a saturated suffix occupying ranks
`t,t+1,...,q`, disjoint from all the other chains. Initially `t=q`.
Endpoint re-pairing is allowed throughout, but the source and target sets
stay fixed.

If `t>p+1`, apply Section 4 to the old chains restricted to ranks
`t-2,t-1,t`, with special source `a` and target the first vertex of the
new suffix. Retain all prefixes below rank `t-2` and all suffixes above
rank `t`, and join them using the newly re-paired three-level chains.
All previously occupied middle vertices are retained; one new vertex of
rank `t-1` is added. This gives the same configuration with `t` decreased
by one. The special chain has no intermediate vertices below its suffix,
so none are lost in this operation. After finitely many steps `t=p+1`,
and all `m` chains are saturated. The adjacent-rank case was already
saturated. QED.

For arbitrary endpoint subsets, take the endpoints of a maximum
comparability matching and apply the theorem. Conversely disjoint
saturated paths always give a comparability matching. Hence their
maximum cardinalities agree.

## 6. Application to wide subcategories

For tau-tilting finite `A`, `wide(A)` is a finite graded lattice under
inclusion, with rank equal to the number of simple objects of the wide
subcategory. Meets are intersections; finite wide closure gives joins.
The following check revisits precisely the 2-thickness input of the
2026-07-12 mutation note, without requiring its transitivity theorem.

Take an interval `[U,V]` of rank two and work in `V`, which is a module
category of a tau-tilting finite algebra. Buan--Hanson--Marsh,
*Transitivity of mutation of tau-exceptional sequences in the tau-tilting
finite case*, arXiv:2506.21372v1, local source
`references/items/arxiv/2506.21372v1/source/arXiv_v1.tex`, lines 526--543,
constructs a gen-minimal tau-rigid module `M plus N` with `J_V(M plus N)=U`.
Both summand orders are TF-admissible. The ordered-module to saturated
chain bijection sends them to distinct chains with the same two
endpoints. Since the interval has rank two, their middle wides differ.

For the exact bijection and order conventions, see Barnard--Hanson,
*Exceptional sequences in semidistributive lattices and the poset topology
of wide subcategories*, arXiv:2209.11734v1,
`references/items/arxiv/2209.11734/source/arxiv_v1.tex`, lines 835--903,
especially `thm:tf_tau` and its third part, which records that the common
lower endpoint is `J_V(M plus N)`. The preceding tau-tilting-finite order
identification makes these inclusion chains. In particular, distinct TF
orders really do give distinct poset chains; the duplicate signed
projective morphisms in the tau-cluster morphism category are irrelevant.
These sources use arbitrary fields. The existing claim 35 retains its
`proved/agent` provenance for this application; this note audits the
load-bearing source dictionary rather than asserting owner verification.

It follows that all-demand routing is now proved throughout the target
scope. Fixed source--target prescriptions may still fail, as in the
recorded `M3 x M3` lock. Such locks do not obstruct routing with a free
permutation of targets.

## 7. Rank symmetry and the exact remaining gap

The previously deferred rank-source audit can be closed. Aoki--Higashitani--
Iyama--Kase--Mizuno, *Fans and polytopes in tilting theory I: Foundations*,
arXiv:2203.15213v4, local source
`references/items/arxiv/2203.15213v4/source/arxiv-source.tex`, states:

- `g`-finite means tau-tilting finite: lines 1246--1251;
- the semibrick/wide correspondence via `Filt`: lines 1264--1282;
- the g-complex is flag: lines 1329--1334;
- `h_j=#sbrick_j A`: lines 1342--1374, especially theorem `h_j`;
- the canonical bijection `sbrick_j A -> sbrick_(n-j) A`: lines 1552--1559;
- semibrick-rank unimodality: lines 1592--1603, corollary
  `unimodality of h_j`; its proof identifies the complex as a sphere.

The hypotheses are finite-dimensionality over a field and tau-tilting
finiteness. A semibrick of size `j` is exactly the set of simple objects
of its length wide category `Filt(S)`, so this is the campaign's rank
convention. The resulting rank symmetry and unimodality have status
`proved/literature`. No symmetry of the *order* is asserted.

Combining Section 5 with claim 34, the campaign conjecture is equivalent
to the following single family of inequalities. For every `i<n/2` and
every set `X` of rank-`i` wide subcategories, define

    N_i(X) = {V in wide(A) : rk(V)=n-i and some U in X satisfies U subset V}.

Then the remaining assertion is

    |N_i(X)| >= |X|.                                     (7.1)

This is endpoint Hall, previously called Conjecture M. Necessity is
immediate; sufficiency uses Hall, the all-demand theorem, and the exact
Peck criterion. Thus (7.1) is now known to be equivalent in strength to
the main conjecture, not a proved inequality or a narrower residual task.
No further simultaneous compatibility between different pairs of ranks is
needed for strong Sperner. Symmetric chain decomposition remains stronger.

## 8. Endpoint multiplication: a success and a product obstruction

The new theorem permits a weaker linear-algebraic sufficient condition than
one cover-supported strong Lefschetz operator. Suppose `H` has a fixed
homogeneous basis `b_W` indexed by wides. For each `i<n/2`, an invertible
map `H_i -> H_(n-i)` whose matrix is supported on `U subset V` supplies
a perfect endpoint matching: a nonzero determinant has a nonzero
permutation term. The maps need not be powers of one operator. Without
some independent construction this is still equivalent to Hall, but
multiplication in a specified ring is a genuine further restriction.

Here the ring and basis are the natural g-vector Artinian reduction and
the unmodified shelling restriction basis of claim 39. Its recorded
out-fork is

    B = k(1 -a-> 2 -b-> 3, 2 -c-> 4)/(ab,ac).

The following computation is over `Q` in the face ring; it makes no
positive-characteristic assertion about that ring. The algebra's wide
poset is the source-faithful owner-applet fixture from the earlier note.
Write `f=!b*c` for its eighth indecomposable, and `x_M` for the module-ray
variables after eliminating the shifted projective variables.

**Exact positive fixture (`verified-computationally`).** The space of
classes `q in H_2` for which multiplication `H_1 -> H_3` is supported on
wide inclusion has dimension 10, inside the 14-dimensional `H_2`. The class

    q = 2 x_a x_f + x_a x_2 + 2 x_3 x_4 + 2 x_a x_b

has an endpoint-supported multiplication matrix of determinant `64` in
the recorded basis orders. This verifies a meaningful difference from
the old degree-one construction on this one example.

**Exact negative fixture (`verified-computationally`).** No square of a
degree-one class gives such an invertible supported matrix, even though
support is now imposed only between ranks 1 and 3. To make the exhaustive
scope explicit, write the coefficients of a linear class as
`a_0,...,a_7` in module order `1,2,3,4,a,b,c,f`. Its square is
endpoint-supported precisely when

    a_4 (2a_1-a_5-a_6) = 0,
    (a_1-a_5)(a_1-a_6) = 0,
    2a_2(a_0-a_4+a_7) - (a_6-a_7)^2 = 0,
    2a_3(a_0-a_4+a_7) - (a_5-a_7)^2 = 0.

The first two equations force one of the three branches

    a_4=0, a_1=a_5;
    a_4=0, a_1=a_6;
    a_1=a_5=a_6.

The determinant of multiplication by the square vanishes identically on
each branch, even before imposing the last two equations. Thus this is
an exhaustive symbolic obstruction over characteristic zero, not a test
of finitely many linear classes.

The frozen owner-applet input, coefficient conventions, backend identity,
Python/SymPy versions, full matrix and polynomial certificate are in
`data/wide-sperner/endpoint_face_ring_v1.json`. Its verifier is
`experiments/wide-sperner/endpoint_face_ring_probe.py`; exact command:

    uv run python experiments/wide-sperner/endpoint_face_ring_probe.py

It reconstructs and checks all 32 facets, the shelling partition, flagness,
the g-vector l.s.o.p., both quotient bases, the entire endpoint support
system, the displayed class, and the three symbolic determinants. It
reads frozen subcategory data and performs only rational face-ring linear
algebra. The g-vectors are reused from equation (4.2) of the 2026-07-11
face-ring note; no new module-resolution computation is performed. The
human-readable result is this section.

**Product obstruction (`proved/agent`, depending on claim 39's exact
out-fork certificate).** Even allowing a separate arbitrary homogeneous
multiplier of degree `n-2i` for each symmetric pair does not give a uniform
construction in this fixed ring and basis. The representation-finite
five-simple algebra `A=B x k` is a counterexample to that proposed
construction, not to wide-Sperner.

Indeed modules and two-term presilting objects split over a product.
Consequently `wide(A)=wide(B) x B_1`, the g-complex is the join with the
zero-sphere for `k`, and the natural Artinian reduction is

    H_A = H_B tensor Q[t]/(t^2).

The restriction basis is the product basis: the downward-mutating
summands of a product silting object are the union of the corresponding
summands in its two factors. Every degree-one class is `ell+c t`, with
`ell in (H_B)_1`. Put

    L_1 = multiplication by ell : (H_B)_1 -> (H_B)_2,
    L_2 = multiplication by ell : (H_B)_2 -> (H_B)_3.

Between the middle ranks of `A`, the matrix is

    (H_A)_2 = (H_B)_2 plus (H_B)_1 t,
    (H_A)_3 = (H_B)_3 plus (H_B)_2 t,

                       [ L_2    0  ]
                       [ c I   L_1 ].

Its dimensions use `(w_1,w_2,w_3)(B)=(8,14,8)`. Support on product-wide
inclusion forces both `L_1` and `L_2` to be cover-supported. If `c=0`,
the matrix has rank at most `8+8<22`. If `c!=0`, solving its kernel
equations shows that it is invertible exactly when `L_2 L_1` is
invertible: eliminate the 14 coordinates in `(H_B)_2` using the lower
block. Claim 39 proves that no such cover-supported linear class on `B`
has invertible square. This gives the contradiction.

There is no alternate higher-degree multiplier at these middle ranks:
`n=5` and `i=2` require degree one. Hence the positive four-simple
degree-two fixture cannot extend to this uniform fixed-basis scheme.
This argument does not exclude other representation-theoretic operators,
other constrained bases or reductions, or a direct proof of Hall.

## Canonical implications

- Upgrade claim 1 to `proved/literature` using the exact source audit.
  This also discharges claim 5's P2 rank-symmetry dependency for idempotent
  quotients.
- Replace claim 35's bounded free-endpoint routing assertion by the
  all-demand theorem; retain independently useful interval connectivity
  and fixed-pair facts with their existing provenance.
- Remove the large-lock/termination opportunity. Its mathematical task is
  completed by the insertion induction, without a bound on the demands.
- Update claim 39 with the endpoint-only square obstruction and the
  product obstruction to arbitrary degreewise multiplication. The positive
  degree-two fixture remains a bounded example in this note.
- Keep claim 31 open. Endpoint Hall is the exact outstanding theorem.
