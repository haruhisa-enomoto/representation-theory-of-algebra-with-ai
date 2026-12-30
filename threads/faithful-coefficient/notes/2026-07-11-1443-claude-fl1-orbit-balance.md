# FL1-orbit: the killer count balances on every tau-orbit (ballot form)

Date: 2026-07-11
Time: 14:43 JST
Agent: claude
Type: computation

Third note of this session (after `...1412-claude-fl1-defect-hypergraph.md` and
`...1421-claude-fl1-mesh-transport.md`). Owner authorized route (a): grind the
mesh-index wall, treating FL1 and the corank-3 wall-accounting as one problem.
This note records the discovery that the FL1 invariance LOCALIZES to tau-orbits
with a ballot structure — the precise "tau-orbit-stable index" the wall asked
for — together with its verification scope and the proof program.

## Orbit anatomy (proved, elementary)

Consider tau = DTr as a partial function on ind A (defined on nonprojectives),
with inverse tau^- on noninjectives.

**Lemma O1.** Projectives are never in the image of tau^- (tau^- z = P forces
z = tau P, undefined); dually injectives are never in the image of tau. Hence
the orbits of the tau-action partition ind A into:
- singletons: the projective-injectives;
- linear orbits `P_v -> tau^-P_v -> ... -> I_w`, starting at a noninjective
  projective and ending at a nonprojective injective, with projectives
  occurring ONLY as left endpoints and injectives ONLY as right endpoints;
  these induce a bijection w: {v : P_v noninjective} -> {w : I_w nonprojective};
- cyclic orbits (tau-periodic modules; occur e.g. for the Auslander algebra of
  k[x]/(x^3), whose base is self-injective: four 4-cycles).

**Lemma O2 (endpoint polarity).** A projective is torsionless, hence in K_S,
hence never an S-outsider and never an S-killer; dually an injective is never
a Q-killer. So on a linear orbit, the left endpoint can only be a Q-killer and
the right endpoint only an S-killer.

## The conjecture

**FL1-orbit (weak form).** For every rep-finite algebra and every tau-orbit O:
`#(Q-killers in O) = #(S-killers in O)`.

**FL1-orbit (ballot form).** On every LINEAR tau-orbit, reading positions from
the projective end in the tau^- direction, every prefix contains at least as
many Q-killers as S-killers, with equality on the whole orbit; on every cyclic
orbit the totals agree. ("Kill charge flows tau^- -ward, created at Q-killers,
absorbed at S-killers, from the projective boundary toward the injective
boundary.")

FL1 is the sum of the weak form over orbits. The ballot form is equivalent to:
there is a matching of S-killers to Q-killers moving strictly leftward
(tau-ward), i.e. the observed "parking" behaviour of the tau^- flow map.

## Verification scope (all certified)

Both forms verified on every tau-orbit of SIXTEEN algebras over GF(2): the nine
FL1 battery algebras (`data/faithful-coefficient/faithful_defect_hypergraph.json`)
and seven fresh cases chosen for diverse orbit structure — hereditary A4, A5
(orbits with up to 3/3 killers), mixed-orientation A4, radical-square
Nakayama A4, hereditary D5 (the strongest divergence stress: kill-edge counts
21 vs 16, victims 10 vs 7, yet all four orbits balance 2/2, 3/3, 1/1, 1/1),
the crossing algebra, and the oriented 2-cycle res7_k2
(`data/faithful-coefficient/faithful_defect_hypergraph_extended.json` +
paired results file; per-orbit analysis reproducible from the JSON `maps`
fields). Checklist item 5 compliance: the law was found on the battery and
then confirmed on out-of-battery witnesses BEFORE being recorded here as a
conjecture. Field caveat: everything is GF(2); the no-loops mesh theory used
in the proof program assumes algebraically closed base — the eventual theorem
should be stated there first.

Position-pattern examples (Q/S = killer, q/s = outsider, . = core, reading
P-end -> I-end):

    D4:        P0[Q.] -> [2111][qS] -> I0[.s]
    lollipop:  P1[Q.] -> S2[..] -> E[qs] -> N2[..] -> I2[.S]   (charge carries 4 steps)
    A5 orbit:  P[Q.] -> [QS] -> [QS] -> I[.S]                  (shift-by-one ladder)
    crossing:  P[q.] -> [Q.] -> [.S] -> I[.s]                  (interior duel)
    Auslander cyclic: [qs] -> [Q.] -> [QS] -> [.S]             (cycle, 2 = 2)

## Why this is the right index statement

1. It is strictly stronger than FL1 yet still aggregate: all pointwise laws
   remain dead (previous notes), but the balance localizes to orbits — the
   original wall ("an index stable along tau-orbits threading through the
   cores") is now the exact content, orbit by orbit.
2. It subsumes the measured transport phenomenology: depth-1 mesh transport =
   the shift-by-one ladder; the lollipop 4-step repair = charge carrying over
   dead (core) positions; parking collisions = ballot bookkeeping.
3. It is the FL1 analogue of the corank-2 orbit reproof (arrow-shift orbits
   with end-counting) and shares its degeneration structure: linear orbits'
   ends are exactly where AR/Serre duality degenerates (the A-corner has no
   AR-dual: `\overline{Hom}(A,y)` pairs with `Ext^1(y, tauA) = 0`), which is
   WHY the two boundary markings (p-row vs i-column) can only be compared
   through the orbit flow.

## Proof program (campaign-scale; sub-targets named)

- **T1 (endpoint duel).** Linear orbit with no interior killers:
  `P_v is a Q-killer <=> I_{w(v)} is an S-killer`. First target; equivalent by
  L7 (previous note) to a defect-top-isotypy existence duality between the
  vertex v and its orbit partner w(v).
- **T2 (interior creation/absorption).** The ballot property: mesh-duality
  transport of the covering decoration one tau^- step at a time, with the
  known boundary taxonomy (collision / core landing / cover failure) shown to
  only ever DELAY absorption, never create S-charge ahead of Q-charge.
- **T3 (cyclic balance).** Totals agree on tau-periodic orbits (pointwise or
  shifted; both occur — Auslander cycles).
- Machinery: kill unrolling (L8), defect mesh recursion (L9), adjacency
  transport (L10), endpoint polarity (O2), plus a to-be-proved mesh-local
  duality exchanging top-cover data at position i with socle-detection data at
  position i+1. The corank-3 residual identity should be revisited with the
  same orbit-localization ansatz (its five wall-classes are plausibly the
  corank-3 shadow of this flow).

## Proposed ledger changes

- New row (open; verified-computationally): **FL1-orbit conjecture, ballot
  form** — scope: every tau-orbit of the 16 listed algebras over GF(2), both
  the per-orbit equality and the prefix dominance; evidence this note + the
  two paired data/results files; flag as the declared successor target of
  Frontier 2 (the killer-marginal index), owner route (a) 2026-07-11.
- New row (proved/agent): Lemmas O1, O2 (orbit anatomy and endpoint polarity).
- Frontier: add T1 (endpoint duel) as the first proof target, T2, T3 as the
  campaign body; cross-link op-invariance row 29 (corank-3) with the remark
  that its wall should be re-attacked orbit-locally.
- Cross-thread note for op-invariance: the extended-scope data file also
  contains full both-side level-1 data for hereditary A4/A5/D5 and the
  crossing algebra (may be useful to the hereditary faithful/Schubert package
  as controls).
