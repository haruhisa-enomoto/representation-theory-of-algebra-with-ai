Date: 2026-07-13 04:15 JST
Agent: codex
Type: proof

# Independent audit of the complete corank-four assembly

## Verdict

I audited
`2026-07-13-0345-codex-corank4-complete-assembly.md` adversarially from
the factor-ladder reduction through the ordered monomial tensor.  The proof
passes, after making two scope/details explicit:

1. a marked hook has nonprojective middle `u notin P`, as corrected in
   `2026-07-13-0350-codex-acyclic-hook-definition-scope-correction.md`;
2. the short `L=3,4` foreign-return boundary needs the residue argument in
   Section 5 below.  The original ordered-E1 note says that return marks
   shift just as the raw marks do, but does not itself justify the two short
   satellite-wall residues.

With those statements included, the following is proved/agent:

> Let `A` be a basic representation-finite finite-dimensional algebra over
> an algebraically closed field, use right modules, and put
> `n=|ind A|`.  Then, for `n>=4`,
>
> ```text
> [q^(n-4)]R_Q(A;q)=[q^(n-4)]R_S(A;q).                 (C4)
> ```

For `n<4` the corresponding negative-degree coefficient is vacuous.  The
argument is not audited over arbitrary fields or for valued AR quivers.
General OP remains open.

## 1. Rooted sets and the exact coefficient reduction

Let `D` be the deleted set and `K=ind A-D`.  The factor-Hom identity

```text
w/t_K(w) = (mod A)/[add K](A,w)
```

and Iyama's factor-tau-category ladder theorem give the exact criterion:
`K` is quotient-closed iff the positive factor ladder from every `w in D`
reaches an original deleted projective.  I rechecked the proof in
`2026-07-12-1718-codex-factor-hom-correction-and-ladder-law-audit.md` and
`2026-07-12-1725-claude-ladder-reading-answers.md`.  It correctly uses
factor-category Hom-spaces, not the false assertion that generated deleted
objects become zero objects in the ideal quotient.

Every vertex appearing positively in a ladder layer is joined to its start
by a chain of internal predecessor arrows.  Subtraction can remove terms but
cannot create a vertex outside that ancestor cone.  Hence a ladder-good set
is rooted from its deleted projectives.  If `R_4` is the number of rooted
four-sets and `K_4` the number of rooted sets with a dying ladder, then

```text
[q^(n-4)]R_Q=R_4-K_4.                                  (1.1)
```

The dual statement uses corooted sets and reverse ladders.

I independently checked Theorem R's atom inclusion-exclusion.  Minimal
nonempty unfed top parts are precisely the strongly connected components
which receive no arrow from the rest of `D`.  A family of such atoms is
encoded uniquely by a shaped set `W`, and its residual vertices are freely
chosen outside `W union N^-(W)`.  Thus

```text
R_k=sum_(W subset V-P shaped)
       (-1)^c(W) C(n-|W union N^-(W)|,k-|W|).           (1.2)
```

The translation map is a digraph isomorphism from `V-P` to `V-I`.
For a shaped `W`, the vertices of `W` which are tails of internal arrows
and those which are heads are both the union of the nonsingleton strongly
connected components.  This gives

```text
|W union N^-(W)|=|tau W union N^+(tau W)|,
```

so the terms in (1.2) match the reverse formula.  Therefore rooted and
corooted counts agree in every size, in particular at four.  This reduction
does not assume the desired kill-count identity.

## 2. Marked-hook law and the overlap correction

Use the corrected definition

```text
x->u->w,                 tau(w)=x,
N^-(u) cap D={x},        N^-(w) cap D={u},
u notin P.                                                (2.1)
```

The ladder from `w` has layers

```text
w, u, (x-x)_+=0,
```

and has not reached a projective at its middle layer, so every mark kills.
Conversely, the acyclic four-vertex ancestor-cone analysis produces such a
mark at the first cancellation.  The omitted condition in the old displayed
definition was expository rather than structural: every middle produced in
that forward analysis is one of the nonprojective ancestor-chain vertices.
The corrected statement and its use downstream are exact.

As a separate diagnostic, I enumerated the acyclic four-vertex patterns
satisfying loop-freeness, tau-injectivity, internal mesh incidence, no
transitive triangle, rootedness, and ladder termination.  All `1,793`
patterns satisfied killed iff marked, with the corrected nonprojective
middle condition.  This is supporting evidence; the acyclic proof is the
ancestor-cone argument.

For cyclic patterns, I checked the permanent exhaustive program and the
R1--R11 dependency chain.  In particular:

- R9 is used only when the nonfixed partner orbit has period at least three.
  Such a partner orbit cannot hit a wall: a projective or injective partner
  of the fixed vertex would be projective-injective by Lemma X and cannot be
  an internal tau image.  Thus an external continuation in the induced
  four-pattern really is periodic, and the corrected period-two case is
  retained for R11.
- R10's extra middle is explicitly required to be nonprojective, so an
  undefined internal tau value means that the actual translate is outside
  the four-set, as required by the tube proof.
- R11 removes exactly the alternating period-two bridge, and its four
  almost-split-sequence proof retains all extra middle summands and arrow
  multiplicities before showing the displayed multiplicities are one.

The checker's ladder cap also causes no logical exclusion.  The `48` labelled
cap hits have only two isomorphism types:

```text
0->1->2->0,  3->0,  P={3},  tau(1)=3;
0->1, 1->2, 1->3, 2->0, 3->0,  P={2},  tau(1)=2.
```

Starting at `1`, after the first cancellation their nonprojective layers
repeat with period three (`0,2,1` in the first type and `0,3,1` in the
second).  They are genuinely nonterminating, not patterns which terminate
after the numerical cap.  Raising the cap from `64` to `10,000` reproduced
the same `48` exclusions.

The constrained enumeration therefore proves the cyclic clause once the
necessary AR filters are supplied.  It also verifies that the number `m(D)`
of corrected marked hooks is at most two, and that `m(D)=2` exactly for the
rigid both-returns chain.  Consequently

```text
K4_Q=W4tot_Q-B4_Q,                                     (2.2)
```

and dually.  This is ordinary incidence inclusion-exclusion: a one-hook set
has weight `1`, while a two-hook set has weight `2-1`.

## 3. Exact satellite expansion

Let an admissible marked mesh be

```text
h=(a,u,b),       a=tau(b),       a->u->b,
u notin P,       b->u absent,
A=N^-(u),        B=N^-(b)=N^+(a).
```

I checked the fourth-vertex classification directly.

- If `a` is projective, the fourth vertex is either a projective spectator
  outside `A union B`, or a nonprojective vertex fed by `u` or `b` and
  outside `P union A union B union {b}`.  A vertex fed by `a` lies in
  `N^+(a)=B` and violates the marked predecessor condition.
- If `a` is not projective, none of `a,u,b` is projective.  Rootedness
  forces the fourth vertex to be projective and to feed `a`; feeding `u` or
  `b` is excluded by the two predecessor equalities.

Thus the formulas in the assembly are exact and count each pair `(D,h)`
once.  Expanding them gives

```text
W4tot_Q=|P|q0_Q-q2_Q-q3_Q+q4_Q+q5_Q
        +q6_Q-q7_Q-q8_Q+q9_Q.                          (3.1)
```

The four asserted vanishings have the correct orientation:

- `q4` and `q7` produce a length-two bypass of an irreducible arrow, hence
  a forbidden transitive triangle by the CBHR finite-type theorem;
- `q8` gives a 2-cycle between its projective satellite and `a`; Lemma C
  makes `a` tau-fixed, contradicting `a=tau(b)` and tau-injectivity;
- `q9` is a subconfiguration of `q8`.

Therefore

```text
W4tot_Q=|P|q0_Q-q2_Q-q3_Q+q5_Q+q6_Q.                  (3.2)
```

Allocating each actual arrow to its sigma-arrow orbit is literal, not a
bare-vertex approximation.  The implementation's matrices satisfy

```text
sum_(O,C)(-M2-M3+M5+M6)(O,C)=-q2-q3+q5+q6.            (3.3)
```

For the S side, reversing the quiver changes sigma to inverse sigma after
transposing arrows back.  It therefore gives the same orbit set and the
same ordered-coordinate convention used in (3.3).

## 4. The `q0` and long/diagonal E1 balances

For a tau-fixed vertex `v`, the full neighbour set is closed under every
defined tau and inverse-tau step.  Its restricted components are cycles or
wall-to-wall chains, and each chain has one projective and one injective
endpoint.  This gives the fixed-wall correction vertex by vertex.  The
uncorrected sigma-wall count then gives

```text
q0_Q=q0_S.                                              (4.1)
```

I also checked the ordered-E1 proof against `e1_terms` in
`lib/python/subcat/op_packet.py`.

For a long foreign chain pair, with hook word `y_0,...,y_L`, satellite word
`x_0,...,x_M`, and `z_(f,e)=[x_f=y_e]`, tau-injectivity gives

```text
z_(f+2,e+2)=z_(f,e)
```

whenever both cells exist.  The four signed channels are exactly the
northeast and southwest boundaries displayed in the ordered-E1 note.  The
negative `M2/M3` corners remove double marking, and every decorated grid
diagonal has one boundary mark on each side.  Folds retain distinct cells
because `(arrow occurrence,e)` is the label.

The foreign-blocker classification is also exhaustive.  A one-sided fed
deletion is either a same-orbit immediate return, a diagonal collision, a
CBHR triangle, or a sectional three-cycle.  ARS VII.2 Corollary 2.6 rules
out the last case for every artin algebra.  Hence subtracting same-orbit
return paths preserves the same boundary equality.  Cyclic satellite words
are the identical argument modulo their arrow period.

On the long diagonal, the decorated parity involution gives

```text
M2=1,       M3=0,       M6=(number of self crossings)/2,
```

and the independently audited self-exit theorem gives `M5_Q=M5_S`.
Therefore the diagonal ordered entry agrees.  These arguments apply in the
valuation-one AR scope; they are false for the recorded abstract
translation-quiver boundary with a sectional triangle, exactly as the proof
predicts.

## 5. Missing short-return residue check

This section supplies the detail which is too compressed in the original
ordered-E1 proof.

Write a chain satellite as

```text
C=(x_0,...,x_M),       gamma_j=(x_(j+1)->x_j).
```

A Q raw exit at a hook-source contact `x_f` uses `gamma_(f-1)`.
The two foreign immediate-return forms from the collision lemma are:

1. a reverse U-turn, in which the satellite vertex `s` is tau-fixed;
2. `b->s->u` with `tau(u)=b`.  The other nonsectional possibility places
   the hook arrow in the satellite orbit and is diagonal, not foreign.

### 5.1 Reverse U-turns

At an unmatched `f=2` residue the returning satellite is the injective wall
vertex `x_1`; at an unmatched `f=M-2` residue it is the projective wall
vertex `x_(M-1)` (apply the same statement in the reversed word on the S
side).  Neither can be tau-fixed.  Thus reverse U-turns leave no short
boundary residue.

### 5.2 The exceptional three-cycle return at `L=3`

For a length-three hook word, write its wall mesh as

```text
a->u->b,       a projective,       u injective,
tau(b)=a.
```

Suppose a foreign return `b->s->u` has `tau(u)=b`.

If its contact is `f=2`, then

```text
x_0=u, x_1=s, x_2=b.
```

Since `tau(b)=a` is projective, maximality of the satellite word forces
`M=4` or `M=5` (for `M=3`, the nonprojective `b` would already be the
projective wall occurrence).  If the contact is `f=M-2`, injectivity of
`u` forbids an earlier same-parity predecessor, again forcing `M=4` or
`M=5`.

For `M=4`, the forced word is

```text
(u,s,b,p,a),       p,a projective,       s injective,
```

with arrows `s->u`, `b->s`, `p->b`, `a->p`.  The hook fold also gives
`b->a`.  Put capital letters for composition lengths.  The almost-split
mesh at `u`, projective defect at `a`, and injective codefect at `s` give

```text
U+B >= A+S,       A>=B+1,       S>=U+1,
```

which imply `U+B>=U+B+2`, impossible.

For `M=5`, the three vertices `u,b,a` form the complete active
wall-to-wall tau-component, since `u` is injective, `a` is projective, and
the ascent `u->tau(u)=b` is present.  The length-five satellite word is an
eligible odd orbit incident with that active component.  Active
cross-isolation forces its two rails to be the same tau-component.  In the
`f=2` placement this identifies the two injective starts `u` and `s`, so
`s->u` is a loop.  In the `f=M-2` placement it identifies the two projective
ends `a` and `p`, so `a->p` is a loop.  Both are impossible.

Thus the `L=3` return subtraction has no unpaired `f=2` or `f=M-2`
residue.

### 5.3 Length four

At the Q outer contact of a length-four hook, `b=y_1` is injective.
The exceptional return would require `tau(u)=b`, putting `b` in the image
of tau, a contradiction.  The S statement is the same argument in the
opposite algebra.

At the common central contact `y_2`, Q uses the outgoing adjacent arrow
`gamma_(f-1)` and transposed S uses the incoming adjacent arrow `gamma_f`.
A reverse return suppresses one exactly when these two adjacent arrows are
mutual reverses, so it suppresses both.  Hence the central return sum is
literally common, while the outer sums pair by the square shift and have no
endpoint residue by the preceding paragraphs.

This completes the return-subtraction proof for `L=3,4`, rather than merely
asserting that the long rectangle still applies.

The raw short tables then give equal ordered rows.  The length-three
diagonal is `-1` on both sides; at length four the diagonal suppression
indicators are sigma-square translates and hence equal.

## 6. Cyclic E1 rows and raw B4

For a cyclic hook orbit with a tau-fixed head, each possible mesh either has
the fixed vertex in the middle, where neighbour symmetry gives the
backarrow, or has the fixed vertex as endpoint, where the alternating
2-cycle again violates admissibility.  Its whole E1 row is zero.

If there is no fixed head, only `M6` can occur.  A cyclic satellite has no
wall arrow and contributes zero.  For a chain satellite, moving in its same
decorated sigma word from the unique projective-source arrow to the unique
injective-target arrow translates the cyclic hook occurrence by a fixed
residue.  This is a bijection on occurrence positions and retains the
ordered satellite orbit, so `M6_Q=M6_S`.  The parity obstruction when the
satellite length is odd is exactly that its injective wall vertex would have
to lie on the wall-free cyclic hook tau-orbit.

Thus the full ordered identity is proved:

```text
E_Q(O,C)=E_S(O,C)                                      (6.1)
```

for every ordered pair of sigma-arrow orbits.

I separately reconstructed `B4` from the literal rigid both-returns set.
A raw strict-wall position on a chain word `O=(y_0,...,y_L)`, `L>=4`, gives

```text
D={y_(L-4),y_(L-3),y_(L-2),y_(L-1)}.
```

All predecessor conditions are automatic except the raw arrows

```text
y_(L-4)->y_(L-2),              y_(L-3)->y_(L-2).
```

The second is the old `ptau` event.  Mesh rotation turns it into a 2-cycle
at the strictly projective wall, so it is impossible by Lemma X.  Every
rigid double set has one projective and recovers this raw position uniquely.
Hence

```text
B4_Q=#{O:L>=4}-sum_O[y_(L-4)->y_(L-2)],
B4_S=#{O:L>=4}-sum_O[y_2->y_4].                        (6.2)
```

For even `L`, two mesh rotations propagate the two ascent indicators along
one parity rail.  For odd `L`, they are activity at the two ends of the
eligible component edge; active cross-isolation makes every incident active
edge a self-loop, after which the same propagation applies.  Thus

```text
B4_Q=B4_S.                                              (6.3)
```

The orientation in (6.2) is raw predecessor incidence.  It does not assume
that the arrow survived the later fed-`q5` exclusions and does not use the
refuted Lemma X'''.

## 7. Assembly

Equations (3.2)--(3.3), (4.1), (6.1), and `|P|=|I|` give

```text
W4tot_Q=W4tot_S.
```

Together with (2.2) and (6.3), this gives `K4_Q=K4_S`.  Theorem R then
balances the rooted terms in (1.1), proving (C4).  None of the remaining
statements is a reformulation equivalent to corank four: the rooted term,
hook characterization, hook incidence, and double-overlap term have been
proved separately.

## 8. Scope and consequences

Algebraic closedness is load-bearing only through the unvalued AR
combinatorics.  ARS VII.2 Proposition 2.2 and Corollary 2.3 state that a
finite-type algebra over an algebraically closed field has trivial AR-arrow
valuation; the finite-type no-loop theorem supplies loop-freeness.  This
justifies the valuation-one hypothesis in `op_packet.py` and in the
four-vertex pattern checker.  It does not justify an arbitrary-field
extension, which remains unproved.

The previously audited bottom ranks `0,1,2,3` and top coranks `0,1,2,3,4`
cover every degree when `n<=8`.  Hence OP holds for every algebra in the
stated scope with at most eight indecomposables.

The corank-to-global faithful theorem can now be used with `c=4`.  Writing

```text
r(B)=|ind B|-|ind Fac_B(inj B)|
    =|ind B|-|ind Sub_B(proj B)|,
```

where Ringel gives the equality of the two core sizes, it yields:

```text
r(B)<=5  ==>  F_Q(B;q)=F_S(B;q).
```

Therefore OP holds for `A` if every factor algebra `A/I` has at most five
faithful outsiders.  If an algebraically closed finite-type OP
counterexample exists, a dimension-minimal one has `r(A)>=6`.  The factor
induction is noncircular: proper factors have smaller algebra dimension,
and only the already proved top-corank coefficients enter the faithful
coefficient extraction.

## 9. Re-verification

I reran the permanent controls:

```text
pytest -q lib/python/tests/test_op_packet.py
  2 passed

b4_raw_reassembly_control.py
  36 sides, 68 raw walls, 4 descents, 0 ptau, 6 folded words

e1_foreign_flux_boundary.py
  18 AR controls, 27 long hook chains, 76 foreign rows,
  48 nonzero, 0 ordered-matrix mismatches;
  sharp sectional boundary E_Q=0, E_S=1

cyclic_hook_law_constrained_check.py
  5044 terminating cyclic patterns, 48 periodic nonterminating exclusions,
  0 hook-law violations, 0 non-rigid multiple-hook patterns

euler_projection_four_outsider_probe.py
  12480 subset controls, all checks passed.
```

I also performed one integrated direct recomputation on all 16 fixed AR
meshes in `ladder_law_full_verification_v1.json`.  For every four-subset and
both sides it independently evaluated rootedness, the positive ladder,
corrected hooks, direct satellite choices, the signed `E` sum, and raw B4.
Case by case it verified

```text
good=R-K,       K=W-B,       W=direct satellites=|P|q0+sum E,
B=raw-descent-ptau,
```

and all Q/S values agreed.  The Q aggregates (identical on S) were

```text
R=505, K=178, good=327, W=205, B=27, q0=32, sum E=73.
```

This is a handedness/assembly control, not proof input.

## Proposed ledger changes

None without owner instruction.  If the owner records this progress:

1. add algebraically closed corank four as `proved/agent; independently
   verified: codex 2026-07-13`, citing the assembly, the hook-definition
   correction, and this audit;
2. extend the small-size OP corollary to `n<=8`;
3. bootstrap the faithful theorem to `r<=5`, the factor-hereditarily
   five-outside OP class, and the minimal-counterexample bound `r>=6`;
4. keep arbitrary-field corank four and general OP open.
