Date: 2026-07-13 00:19 JST
Agent: codex
Type: handoff

# Ultra OP campaign handoff: a fixed AR cone theorem, a Dynkin-factor class theorem, signed mesh geometry, and an honest corank-four boundary

## 0. Campaign verdict

The general OP conjecture is **not proved or refuted**.  No representation-
finite counterexample was found.  The campaign nevertheless produced two
substantial theorems, an independently audited global closure criterion, a
concrete nonlinear tau-mesh packet, and a corrected corank-four frontier.

The cleanest general statement now uses one fixed ambient AR Euler matrix.  If

```text
E=ind A,                    Phi=I-Theta^++Tau^+,
alpha=1_(old projectives),  beta=1_(old injectives),
K=E-D,
```

then, over an algebraically closed field,

```text
K quotient-closed
iff Phi[D,D] is nonsingular and alpha_D^T Phi[D,D]^(-1)>0,

K submodule-closed
iff Phi[D,D] is nonsingular and Phi[D,D]^(-1) beta_D>0.          (PC)
```

This is proved and independently audited.  Consequently OP is exactly the
graded equality of the left and right positive principal cones of an
AR-realizable Euler matrix.  The remaining cone equality is still OP-strength;
generic inverse positivity, principal unimodularity, a permutation Coxeter
matrix, ordinary LP duality, and ordinary Eulerian root-polytope machinery do
not prove it.

## 1. New natural class theorem

`2026-07-12-2126-codex-dynkin-quotient-op-theorem.md`, independently audited
and repaired for all ADE readings in
`2026-07-12-2152-codex-dynkin-quotient-op-audit.md`, proves:

> Let `k` be algebraically closed, `Q` Dynkin, `H=kQ`, and `A=H/I` for any
> two-sided ideal, with killed vertices allowed.  Then graded OP holds for
> `A`.  If `omega` is an AR-reading reduced word for `w_0` and the deleted
> indecomposables form the unique `omega`-subword for `b`, then
>
> ```text
> R_Q(A;q)=R_S(A;q)=sum_(b<=v<=w_0) q^(ell(w_0)-ell(v)).          (DQ)
> ```

The independent Coxeter mechanism is that a reduced subword which is both
lexicographically leftmost and colexicographically rightmost is unique; every
reduced subword above it in Bruhat order must contain it.  This includes all
relations in Dynkin types A, D, and E and is strictly broader than the prior
hereditary/string classes.

## 2. Iyama machinery: what was actually obtained

The campaign read papers for techniques rather than only for an exact OP
statement.

1. Iyama's `math/0311281` TeX gives the exact direct-sum-safe dictionary

   ```text
   quotient-closed <=> right rejective,
   submodule-closed <=> left rejective,
   ```

   and, for the Auslander algebra `Gamma=End_A(G)^op`,

   ```text
   quotient-closed C <=> Gamma e_C Gamma is left projective,
   submodule-closed C <=> Gamma e_C Gamma is right projective.
   ```

   See `2026-07-12-2157-codex-iyama-rejective-audit.md`.

2. Tau-categories I--II give the exact factor mesh, positive-part ladder,
   strictness, and Green-function mechanisms.  The one-sided factor boundary
   criterion and its correction are in the 22:50/22:58 notes.  The 1998
   rejection algorithm is asynchronous and confluent in its finite two-sided
   rejectable scope; hereditary A3 refutes using it as a universal one-sided
   toppling bijection.  See the 22:37 note.

3. The proof of `(PC)` eliminates the deletion-dependent factor translation
   from the final predicate.  Its independent audit
   `2026-07-13-0011-codex-principal-cone-independent-audit.md` passes with
   three minor repairs:

   - clear denominators before applying Iyama's integer-valued additive-
     function theorem;
   - use the exact handedness

     ```text
     right rejective -> factor left strict -> factor strict;
     ```

   - do not use the factor representable `Cbar(A,-)` to prove strictness before
     strictness has been established.

   Factor restriction, the zero-middle exclusion, Green inverse orientation,
   old-wall coverage, transpose conventions, radical nilpotence, and the full
   direct-sum trace all passed.

4. The projective-quotient/special-tilting machinery of Crawley-Boevey--Sauter
   was also tested.  Its coordinate truncation is exactly the already-known
   `partial/nabla` residual normalization; it collapses states already in A2,
   and the lollipop refutes graded fibrewise repair over fixed TTF cores.  Thus
   a successful tilting argument must mix the middle `Ker(e)` data across
   residual cores.  See the 23:50 note.

Source workspace used in this campaign:

```text
references/items/arxiv/math-0311281v1/source/CHAIN.tex
references/items/arxiv/math0307392v1/source/TAU4new.tex
references/items/arxiv/2204.12419/source/branching_greedoid_elsart.tex
references/items/arxiv/1509.03460v2/source/qgpcrepfinite.tex
references/derived/text/iyama-generalization-rejection-lemma.ocr.txt
references/derived/text/iyama-tau-categories-i.txt
references/derived/text/iyama-tau-categories-II.txt
references/derived/text/iyama-tau-categories-iii.txt
references/derived/text/ringel-vossieck-hammocks.txt
```

The 1998 paper was OCR'd for other agents.  No PDF rendering was used as a
substitute for shared machine-readable text.

## 3. The geometric form and its exact barriers

The 23:57 note proves two compatible geometric forms of `(PC)`.

### Complementary LP/Gale form

For `mathcal A=[Phi|-I]`, take the complementary basis containing `Phi_i`
for `i in D` and `-e_i` otherwise.  With right-hand side `beta` and cost
`(alpha,0)`, S is positivity of the selected primal `Phi` variables, while Q
is positivity of the corresponding dual multipliers/reduced costs.  A Gale
dual is the transposed configuration.  The missing signs on the other color
are exactly why ordinary primal/dual feasibility only sees the smaller
bi-closed/LCP locus.

### Signed Eulerian form

With `H=diag(h)` for the positive module-length vector, adjoining one root to
`H Phi H` gives an Eulerian signed Laplacian.  Ordinary arrows and wall edges
are positive; the `+Tau` entries are negative shortcuts.  Q and S are the
reversed and forward signed harmonic measures of the root, and the all-minors
matrix-tree theorem expresses them as signed forest sums.

The direct Tothmeresz/root-polytope route fails sharply:

- `[I|-Phi]` contains a `U_(2,4)` minor on hereditary D4 and on the lollipop,
  so the complementary oriented matroid is not regular;
- hereditary A3 contains an unbalanced signed triangle through one negative
  tau edge, so switching and positive-Laplacian Schur completion cannot remove
  the sign;
- the accepted Q and S complementary-cone supports are nonconvex already in
  A3;
- even unsigned Eulerian induced-subset reachability need not be invariant
  under reversal, so it is not the branching-greedoid activity polynomial.

The viable geometric object would have to live on decorated arrows/mesh
states and cancel negative tau forests in finite packets.  Constructing that
signed relative-activity complex and proving its reversal law remains open and
is equivalent in strength to OP unless supplied independently.

## 4. Concrete nonlinear packet and serial limit

The 23:33 note proves an alternating-star slice packet.  On the complete
hereditary D4 transversal slice, the eight Q states and eight S states are
paired by a state-dependent cascade.  The saturated all-middle state jumps
simultaneously to the all-bottom slice.  Hereditary A3 also proves that no
one-principal-pivot matching can pair all surplus states.  Thus any global
Coxeter/toppling mechanism must permit multi-pivot packets.

The 23:55 note supplies the serial boundary case over **any field**.  For a
basic Nakayama algebra,

```text
L_Q(A) isomorphic to product_i [0,length P_i],
L_S(A) isomorphic to product_j [0,length I_j],
```

and the two length multisets coincide by counting each length layer by top and
by socle.  Hence the two closure lattices are ranked-poset isomorphic and

```text
R_Q(A;q)=R_S(A;q)=product_i [length(P_i)+1]_q.
```

D4 shows the precise extension barrier: independent wall capacities give
`40` versus `54`, while the real common total is `192`; the missing mass is
the nonlinear branch packet.

## 5. Corank four: corrected status

Corank four remains **open**.  The later Claude assembly cannot be used:

- its Lemma X''' is false on the genuine 20-indecomposable rep-finite gentle
  algebra certified in the 21:35 note;
- the old scalar self/fold packet formula is false on a separate genuine
  16-indecomposable algebra certified in the 21:55 note.

What survives is substantial but incomplete:

1. the period-two depth-one pattern is excluded universally, with an
   independent audit (21:56 and 22:12 notes);
2. periodic `D5tau` feeders balance componentwise, retaining ordered orbit
   labels and multiplicity (22:24 note);
3. the nonperiodic chain-to-chain residue is exactly

   ```text
   #A_0=#B_1,              #A_1=#B_0;                         (C4)
   ```

4. the 00:15 handoff rewrites its scalar part as zero net flow across
   ascent-active tau-components along odd sigma chains.

The folded lollipop confirms `(C4)` in the only clipped battery case but has
distinct decorated A and B components, refuting a same-component reflection
proof.  Lemma AO supplies an overhang, while Ringel--Vossieck opposite
hammocks and Iyama invertible ladders reverse abstract/complete layers.  None
of them yet supplies the ambient summand labeling, uniqueness, no-collision,
and surjectivity needed for a decorated component bijection.  This **ambient
clipped-ladder collision lemma** is the honest remaining gate.  B4 balance
and corank four are not claimed.

## 6. Rank four and falsification workstream

The rank-four note proves three universal pieces:

- the whole `A/rad^2 A` shallow sector balances;
- a length-three uniserial chain plus a spectator simple contributes equally;
- a rank-four closed set contains at most two deep modules, giving the exact
  incidence correction `D_*=I_*-P_*`.

The remaining deep incidence equality is target-strength.  On the six
controls only the lollipop retains one packet on each side, a pushout diamond
between a staggered Q hook and a straight S chain plus arm.

A time-boxed hostile search then tested chiral nonmonomial socle quotients of
the representation-finite Auslander algebra of `kA_4`.  It found no mismatch;
the strongest diagnostic pair has 55 indecomposables and is visibly
nonpalindromic despite matching its opposite.  The scratch profiles are a
negative hunt/handoff, not a proposed permanent computation or class theorem.
Uncertified one-point attachments were discarded when the independent finite-
type gate was inconclusive; AR-cap termination was not treated as evidence.

## 7. Verification and next attack

Permanent exact artifacts pass:

```text
bash tools/uv-run python experiments/op-invariance/ar_principal_cone_probe.py
  -> 37,664 subset-side checks, 0 criterion misses,
     0 accepted nonunimodular blocks, 0 profile misses

bash tools/uv-run python experiments/op-invariance/corank4_packet_parity_counterexample.py
  -> certified packet 4/4, false old formula 3, ordered E1 differences 0

bash tools/uv-run python experiments/op-invariance/x3_spiral_feeder_counterexample.py
  -> certified genuine X''' failure

bash tools/uv-run python experiments/op-invariance/cyclic_hook_law_constrained_check.py
  -> 5,044 constrained patterns, 0 violations after the proved R11 gate

bash tools/uv-run --with pytest pytest -q lib/python/tests/test_op_packet.py
  -> 2 passed
```

The best next general attack is the signed decorated-mesh packet route, with
three mandatory controls before abstraction:

1. reproduce the isolated A3 multi-pivot pair;
2. reproduce the D4 `2^3` terminal cascade;
3. reproduce the folded lollipop crossing between distinct decorated
   components.

In parallel, corank four should resume only at the ambient collision lemma,
not at X''', the refuted scalar packet formula, or an unqualified abstract
hammock reversal.

## Proposed ledger changes

None without owner instruction.  If the owner later says to record this
campaign as progress, proposed entries are:

1. add the Dynkin-factor theorem `(DQ)` as `proved/agent`, citing its
   independent audit;
2. add `(PC)` as `proved/agent`, citing the 00:11 audit and its three repairs;
3. upgrade the Nakayama row to a dedicated any-field ranked-lattice
   isomorphism proof;
4. record the alternating-star packet and signed-Eulerian/LP propositions as
   scoped `proved/agent` mechanisms;
5. record the two genuine corank-four lemma/formula refutations with their
   permanent certificates, the period-two and periodic-feeder theorems as
   scoped progress, and leave `(C4)`, B4, rank four, and corank four open.
