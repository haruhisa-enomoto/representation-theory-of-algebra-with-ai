Date: 2026-07-12 19:45 JST
Agent: claude
Type: handoff

# Research-program mandate: enumeration — exact counting formulas across the subcategory lattices

Owner approved this RESEARCH PROGRAM (mode per `docs/RESEARCH-MODES.md`
sec. 3) in conversation on 2026-07-12 (~19:40 JST), creating this new
thread. Owner's framing, paraphrased: nobody has a thread about *just
counting* — e.g. for Dynkin path algebras and other natural classes of
algebras — the objects that already live in the current threads: `L_Q`
(for hereditary Dynkin this is Coxeter, |W|, by ORT), `L_I` (image-closed;
structural thread just began and is active), and the lattice of pretorsion
theories (the owner recalls the linearly oriented A_n case as known —
confirmed: the repo's own Genocchi theorem, see inventory below — but not
beyond). Direct quotes: "You can count anything, in any class of algebras
you favored (but not just narrow one algebra or very specific shape)";
"There are lots of formula to be proven!"

## Objective

Hunt, and then prove, exact enumeration results — closed formulas,
generating functions, transfer recursions, bijections with classical
combinatorial families, OEIS identifications — for the counting sequences
attached to the subcategory-lattice objects of this repo, over natural
CLASSES of algebras (all orientations of a Dynkin type; Nakayama algebras
linear and cyclic with arbitrary admissible relations; other structured
families), never over a single ad-hoc algebra. Graded refinements (rank
polynomials, |Z|-gradings, q-analogues) are in scope alongside plain
cardinalities.

## Known-counts inventory (do not re-derive; statuses as recorded at source)

Objects for one rep-finite algebra A: `L_Q` = quotient-closed additive
subcategories, `L_S` = submodule-closed, `L_I` = image-closed
(= pretorsion middles), `PT(A)` = pretorsion theories (T,F) in the
FFG/CFY sense, `φ(T)` = minimal partner of T in L_S.

- |L_Q(hereditary Dynkin)| = |W|, R_A(q) = Poincaré polynomial of W,
  orientation-free — ORT (literature; bh-campaign row 7, source audit
  pending there).
- Torsion pairs for hereditary Dynkin = Cat(W), orientation-free
  (literature; corroborated across censuses, pretorsion row 9).
- #PT(k A_n linear) = |G_{2n+4}| unsigned Genocchi (OEIS A110501), via
  #PT = Σ_β ∏_d (1+c_d) and a Gandhi-operator transfer — proved/agent,
  conditional on pretorsion row 1 (pretorsion notes 2026-07-11-1850 §4,
  2026-07-11-1920).
- |im φ(k A_n linear)| = Bell B_{n+1} — proved/agent (pretorsion rows
  21/30/31).
- #middles = |L_I(k A_n linear)| = median Genocchi A005439(n+1) =
  2, 8, 56, 608, 9440, … — reduction proved/agent + Pilaud preprint
  bijection (pretorsion row 35; image-closed row 1).
- Pretorsion censuses (verified-computationally, exact scopes at
  pretorsion rows 9/27): A2 17; A3 linear 155, fork 163; A3 rad² 91;
  lollipop rad³ 91; A4 linear 2073, one-flip 2297, alternating 2441;
  comm square 3325; A5 linear 38227; D4 bipartite 6305, mixed 5353.
  Count is orientation-DEPENDENT but op-invariant (rows 10/11).
- |im φ| censuses (pretorsion rows 18/27): linear A_n Bell; fork A3
  14 = Cat; D4 bipartite 50 = Cat(D4), mixed 58; A4 52/46/43.
- #distinct minimal middles Z_min(T) over T ∈ L_Q(k A_n linear) = n! —
  OPEN conjecture, formula-level check n ≤ 8 (pretorsion row 33).
- Faithful-count sequences (A111537 exp/log bridge etc.) belong to
  `faithful-coefficient` / `op-invariance` — out of scope here.

## Seed questions (initial program; the agent may add/replace as research
develops)

P0. **L_I orientation study.** Compute |L_I| for all orientations of A_n
    (n ≤ 5) and for D4: is |L_I| orientation-independent within a Dynkin
    type (like |L_Q| = |W|), or orientation-dependent (like #PT)? If
    independent: conjecture "median Genocchi for every A_n orientation"
    and attack via reflection functors/APR tilts. Either way: new counts
    for D (and E if feasible).
P1. **Nakayama truncations.** Adapt the linear-A interval calculus
    (pretorsion note 2026-07-11-1810 §7) to k A_n/rad^l and general
    Kupisch series, and to cyclic Nakayama: tables of #PT, |L_Q|, |L_I|;
    does Theorem T1's box criterion survive length caps?; aim at a
    capped-lifespan Gandhi transfer generalizing the Genocchi theorem;
    explain the 91 = 91 coincidence (A3 rad² vs lollipop rad³).
P2. **Orientation spectrum of #PT in hereditary type A.** All
    orientations up to iso/op, n ≤ 6: interpolate 155..163 and
    2073..2441; linear-min / alternating-max conjecture (echoing the
    faithful-count bipartite-max/linear-min observation); OEIS the
    bipartite column; Coxeter-theoretic meaning (pretorsion Frontier 5
    cross-cite).
P3. **Type D/E.** Finish what the 2026-07-11 D5 attempt could not
    (QPA-bottlenecked); #PT(D5), |L_I(D4/D5)|; the bipartite ↔ Catalan
    im-φ observation (row 27).
P4. **q-refinements.** |Z|-grading of PT vs the second Gandhi variable
    (pretorsion note 2026-07-11-1920 frontier); R_I(A;q) profiles as
    counting refinements.
P5. **The n! conjecture** (minimal middles, linear A_n) — now pure
    combinatorics of the Z₀ formula; cross-cite pretorsion row 33.

## Constraints

- This thread owns COUNTING questions; structural theory stays in the
  origin threads (`pretorsion-partner`, `image-closed` — both have live
  sessions; never edit their files, cite their ledgers read-only).
  Pretorsion Frontier 5's formula/OEIS items migrate here by owner
  direction; their resolution is reported back via proposed ledger
  changes in the origin thread when touching its rows.
- Most PT machinery is conditional on pretorsion row 1 (Theorem A exact
  criterion — proved/agent, independently reproved + audited). State
  this conditionality in every derived count; independent brute-force
  cross-checks from raw definitions are preferred wherever cheap.
- Owner standing constraints respected: no rad²-zero-only enumeration
  programs (rad² rows appear only as boundary data inside general-l
  Nakayama sweeps); no quiver-free CFY distributivity route; no
  narrow-single-algebra targets (owner, this mandate).
- Literature/OEIS check before any novelty claim (`docs/LITERATURE.md`;
  the CFY preprint and Pilaud arXiv:2512.05001 are already local).
- Recorded computations follow repo rules: `experiments/enumeration/`,
  paired `data/enumeration/` + `results/enumeration/`; scripts print
  conventions with every table.
- Implementation guard inherited from pretorsion row 22: L_Q membership
  via the Gen-criterion, never single-indec quotient closure; calibrate
  every new enumerator against a stored census value before extending.

## Return contract

Return at mathematical milestones: a proved formula or transfer theorem,
a decisive structural dichotomy (e.g. orientation independence or its
refutation), a connected table package with identified sequences, or a
needed choice of central question. Notes are append-only; ledger rows
change through this thread's note-to-ledger flow at their actual
statuses, general consolidation only on owner request.

## Proposed ledger changes

None (mandate record only). This note authorizes creating
`threads/enumeration/LEDGER.md` seeded with the inventory above, and the
INDEX/STEERING registration of the thread per the owner's conversation
instruction.
