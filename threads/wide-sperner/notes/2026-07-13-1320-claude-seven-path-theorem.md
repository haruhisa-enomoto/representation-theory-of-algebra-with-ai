Date: 2026-07-13 13:20 JST
Agent: claude
Type: proof

# THE SEVEN-PATH THEOREM

Continues `2026-07-13-1230-claude-six-path-theorem.md` (Lemma X, §2 facts);
conventions as there and in the 0940/1050 notes.

THEOREM 7P.  Let L be a finite graded lattice with >= 2 middles in every
rank-two interval (wide(A) for every tau-tilting finite A, any field).
Any seven feasible equal-rank demands with pairwise distinct sources and
pairwise distinct targets admit pairwise vertex-disjoint saturated paths
(with free target permutation, as in 6P).

## 1. Lock landscape at seven paths

Route six demands by 6P, insert the seventh by the sweep.  At a stuck
rank the Hungarian family S (containing the new path 0) has
|N(S)| = |S| - 1; sizes <= 5 are excluded as before.  If some
SUBfamily of size 6 is deficient, it is a K_{2,3} lock (0048 §5) with at
most one path of the seven outside it; escape as in 6P/Remark 2: by
1230-§2(a) plus Lemma Z, each of the three A-type adjacent pairs offers
two canonical candidates z_ij, all six distinct (Lemma Z z2) and outside
the five middles; the single outside path occupies at most one vertex,
so a free candidate remains; no tight sets (1230 §2(b)); Lemma X applies.
[Uppers: within the size-6 family at most one coincidence — its five
non-new windows belong to pairwise-disjoint old paths — so Lemma D gives
all six distinct.]

So assume no deficient subfamily of size <= 6: then S is all seven
windows, minimal, on six middles.  Minimality forces (i) every middle to
have degree >= 2 in the incidence structure (else S \ {h} could not
match onto N(S), which it must by non-deficiency of size-6 families) and
(ii) connectivity.

No window has >= 3 middles: suppose E = {a,b,c} in a linear,
Berge-triangle-free family of 7 sets on 6 vertices with all sizes >= 2.
Write D = the 3 outside vertices.  No other set lies inside {a,b,c}
(linearity), no second 3-set can meet E twice (linearity) and a 3-set
meeting E once uses 2 outside vertices — treat with crossing sets below.
Crossing sets (one vertex in E, rest outside): two crossing sets through
the same outside vertex y at distinct E-points x1 != x2 form a Berge
triangle with E (intersection points x1, x2, y pairwise distinct), so
for each outside y all crossing sets through y share their E-point;
since two distinct 2-sets {x,y} with both coordinates equal coincide,
there is at most one crossing 2-set per outside vertex (<= 3), and any
crossing set of size >= 3 uses >= 2 outside vertices and blocks
inside-D sets by linearity.  Sets fully inside D: 2-subsets of a
3-element set, any three of which form a Berge triangle, so <= 2.
Total <= 1 + 3 + 2 = 6 < 7.  Contradiction.

Hence the middle graph is a connected triangle-free graph with 7 edges
on 6 vertices and min degree 2: a bicyclic theta/figure-eight/dumbbell;
figure-eights (3+4) and dumbbells (3+3+path) contain triangles, so it is
theta(1,3,3) or theta(2,2,3).  Both contain 4-cycles.

## 2. The square machinery (uniform for any 4-cycle inside a lock)

Let the lock contain a 4-cycle of windows on middles v1-v2-v3-v4 (edges
e12, e23, e34, e41), with the seven lowers pairwise distinct.

(S1) Diagonal join: R := v1 v v3 = v2 v v4 (both equal the join of the
     four cycle lowers).  If rk(R) = j+1 all four cycle uppers equal R,
     forcing two OLD paths to share a rank-(j+1) vertex (four windows
     contain >= 3 old paths); impossible.  So rk(R) >= j+2, and the
     four cycle uppers are PAIRWISE DISTINCT: any coincidence among
     u(e12), u(e23), u(e34), u(e41) forces an element of rank j+1 above
     R (e.g. u(e12) = u(e34) is >= v1 v v3 = R; u(e12) = u(e23) is
     >= v1 v v3 as well since it contains v1, v2, v3).
(S2) Diagonal z: z := l(e12) v l(e34) satisfies
     z <= u(e23) ^ u(e41) (l(e12) <= v2 <. u(e23), l(e34) <= v3 <.
     u(e23); l(e12) <= v1 <. u(e41), l(e34) <= v4 <. u(e41)), and since
     u(e23) != u(e41), z has rank exactly j, covers l(e12) and l(e34),
     and is covered by u(e23) and u(e41).

## 3. theta(2,2,3): escape

Middles s, m1, m2, a, b, t; windows sm1, sm2, m1t, m2t, sa, ab, bt;
lowers a1 = l(sm1), a2 = l(sm2), b1 = l(m1t), b2 = l(m2t), g = l(sa),
d = l(ab), e = l(bt).  Standard identities: s = a1 v a2 = a1 v g etc.;
x ^ y = (their window lower) for every edge xy.

Apply §2 to the square (s, m1, t, m2): uppers of sm1, m1t, m2t, sm2
pairwise distinct; z1 := a1 v b2 is covered by u(sm2) and u(m1t) and
covers a1, b2.

z1 is not a middle: z1 = s forces b2 <= s, so b2 <= s ^ m2 = a2,
contradiction; z1 = t forces a1 <= t ^ m1 = b1; z1 = m1 forces
b2 <= m1 ^ t = b1; z1 = m2 forces a1 <= s ^ m2 = a2; z1 = a forces
a1 <= s ^ a = g; z1 = b forces b2 <= b ^ t = e.  All contradict the
pairwise distinctness of the seven lowers.  With |S| = 7 = all paths,
the occupied rank-j set is exactly N(S), so z1 is FREE.

Exchange pair (e, f) = (sm1, sm2), shared middle w = s, u_e != u_f by
(S1), z1 in M(a1, u(sm2)) \ {s}: (X1) holds.  (X2): a tight-at-s set
T inside {m1t, m2t, sa, ab, bt} must contain sa (the only remaining
window whose pair contains s); enumerating T = {sa} u T',
T' subset {m1t, m2t, ab, bt}: |N(T)| = |{s,a} u N(T')| always exceeds
|T| = 1 + |T'| (each of ab, bt, m1t, m2t contributes at least one new
vertex beyond the running union in every order of addition; the full
check over the sixteen T' is immediate).  Lemma X completes the rank.

## 4. theta(1,3,3): escape

Middles s, t, a, b, c, d; windows st, sa, ab, bt, sc, cd, dt; lowers
l = l(st), ga = l(sa), dab = l(ab), ebt = l(bt), gc = l(sc),
dcd = l(cd), edt = l(dt).

Square (s, a, b, t) with edges sa, ab, bt, ts: §2 gives pairwise
distinct uppers and z := ga v ebt covered by u(ab) and u(st).

z is not a middle: z = a forces ebt <= a ^ b = dab; z = b forces
ga <= a ^ b = dab (ga <= a and ga <= b); z = s forces ebt <= s ^ t = l;
z = t forces ga <= s ^ t = l; z = c forces ga <= s ^ c = gc; z = d
forces ebt <= d ^ t = edt.  All contradictions.  z is free (all seven
paths occupy N(S)).

Exchange pair (e, f) = (sa, st), w = s, z in M(ga, u(st)) \ {s}: (X1)
holds.  (X2): tight-at-s T inside {ab, bt, sc, cd, dt} must contain sc;
T = {sc} u T', T' subset {ab, bt, cd, dt}: again |{s,c} u N(T')| >
1 + |T'| in every case.  Lemma X completes the rank.  QED (7P).

## 5. Status of the general program

The exchange calculus now proves r-path insertion for r <= 7.  The
structure of the induction for general r is visible:
  (1) classify minimal lock shapes (linear, Berge-triangle-free,
      r windows on r-1 middles; for r <= 7 all windows are forced to be
      pairs, giving bicyclic triangle-free graphs; from r = 8 on,
      3-element windows are no longer excluded by the counting above,
      and C_4-free bicyclic shapes appear — theta(2,3,3) first);
  (2) for any 4-cycle inside a lock, §2 supplies the diagonal z with
      two distinct uppers; the shape-specific work is only z ∉ N(S)
      and the tight-set check;
  (3) for C_4-free shapes no diagonal z exists and the 2-thickness
      candidates of Lemma X are not canonical; whether such shapes can
      occur at all in a 2-thick lattice is exactly what the running
      general_lock_shape_census probes.
Outside-path occupancy (r' < r locks inside bigger systems) was handled
here by candidate counting (six z's vs one outside path); for larger
systems this becomes the free-z availability question of note 1050 §4
(L1) and is the second open front, beside Conjecture M (note 1230 §5).

## Proposed ledger changes

- Extend the proposed 6P row to: THEOREM 6P + 7P (proved/agent, this
  note and 1230): six and seven feasible equal-rank demands route
  disjointly in every finite graded 2-thick lattice, hence in wide(A),
  any tau-tilting finite A, any field.
- Record the square machinery (S1)/(S2) as the uniform local instrument.
- Frontier: r = 8 (theta(2,3,3) plus first possible 3-element windows);
  free-z availability under outside occupancy; Conjecture M.
