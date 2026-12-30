Date: 2026-07-13 03:20 JST
Agent: codex
Type: proof

# Ordered E1 balance: decorated foreign flux, the sectional-collision boundary, and all sigma-orbit sectors

## 0. Outcome and scope

Work throughout in the valuation-one AR quiver of a representation-finite
artin algebra.  This is the algebraically closed-field scope of the current
corank-four campaign.  Use the literal ordered-channel convention of
`lib/python/subcat/op_packet.py`:

```text
E=-M2-M3+M5+M6.                                      (0.1)
```

The two indices of `E(O,C)` are the sigma-orbit of the marked hook arrow
and the sigma-orbit of the actual satellite arrow.  They are **arrow
occurrence labels**, not tau-components and not bare vertices.

The main result is:

> **Theorem E1-ord.**  For every ordered pair of sigma-arrow orbits
> `(O,C)` in the valuation-one AR quiver of a representation-finite artin
> algebra,
> 
> ```text
> E_Q(O,C)=E_S(O,C),                                  (0.2)
> ```
> 
> where the S arrows are transposed back into the original orbit space as
> in `op_packet.py`.

In particular `(E1)` holds, entrywise before summing over hook or satellite
orbits.  This closes the ordered E1 gate left open in
`2026-07-13-0253-codex-campaign-checkpoint-and-independent-audit.md`.
It does not by itself prove the hook law, the replacement B4 formula, or
corank four.

For long chain hook orbits, the only new AR input is a collision lemma:
CBHR, Lemma D, and the absence of sectional cycles imply that a `q5` exit
can be blocked either by an immediate return in the **same** satellite
sigma-orbit or in the diagonal sector `C=O`; a different foreign orbit can
never suppress an isolated exit.  The former is an honest zero-flux turn,
and the latter is exactly the already proved diagonal self-exit problem.

The proof below starts from the definitions and does not use the malformed
synthetic objects corrected in
`2026-07-13-0153-codex-synthetic-translation-quiver-axiom-correction.md`.

## 1. Decorated traces and the literal channel table

Let the hook orbit `O` be a chain with occurrence word

```text
O=(y_0,...,y_L),
beta_e=(y_(e+1)->y_e),
tau(y_e)=y_(e+2).                                    (1.1)
```

Equality among the bare `y_e` is allowed.  Fix a satellite arrow orbit
`C`.  Its decorated head visits to `O` are

```text
V(C,O)={(alpha,e): alpha in C, head(alpha)=y_e}.       (1.2)
```

The partial map

```text
F(alpha,e)=(sigma^2 alpha,e+2)                         (1.3)
```

is the partial bijection of Lemma DR.  Hence every component is a finite
path in the occurrence coordinate, even when `C` is cyclic and even when
the word (1.1) folds.  If the same bare arrow or vertex meets two positions,
the pairs `(alpha,e)` remain two decorated contacts.  This is the
multiplicity used below and by `op_packet.py`.

At the Q wall put

```text
P=y_(L-1),       u=y_(L-2),       b=y_(L-3).           (1.4)
```

The wall is strict and admissible by Lemmas X and NF.  A decorated
satellite trace can leave the packet strip in only the following ways.
The tuple in the middle is the literal local tuple
`(M2,M3,M5,M6)`; the last column is its contribution to (0.1).

| Q upper contact | `(M2,M3,M5,M6)` | signed charge |
|---|---:|---:|
| satellite orbit ends at a projective away from the hook corner | `(0,0,0,1)` | `+1` |
| nonreturning exit through the hook wall | `(0,0,1,0)` | `+1` |
| projective corner at `u`, with the trace continuing through the hook wall | `(1,0,1,1)` | `+1` |
| projective corner at `b`, with the trace continuing through the hook wall | `(0,1,1,1)` | `+1` |
| isolated/tangent projective corner at `u` | `(1,0,0,1)` | `0` |
| isolated/tangent projective corner at `b` | `(0,1,0,1)` | `0` |
| immediate same-orbit return | `(0,0,0,0)` | `0` |

Here the `M6` edge at a corner is the same decorated satellite edge as the
corresponding `M2` or `M3` edge, but it is attached to the adjacent
interior hook occurrence.  Therefore the negative wall channel subtracts
exactly the double marking.  If the satellite orbit continues, its adjacent
arrow supplies `M5` and the net charge is one; if it stops or immediately
returns, the net charge is zero.  This explains both negative channels and
does not replace them by an unsigned incidence count.

On S, after reversing and transposing arrows back, the lower wall is

```text
I=y_1,       u*=y_2,       b*=y_3.                    (1.5)
```

The identical seven-row table holds with `M*_j`.  In original coordinates,
the two corner edges are respectively `y_2->i` and `y_3->i`; thus the
`M2/M3` labels in the table are not interchanged by a handedness mistake.

The table follows directly from the definitions.  For example, a Q `M5`
edge is either `u->s` or `b->s`.  Since `s` is nonprojective, rotating it
once gives the decorated visit `tau(s)->u` or `tau(s)->b` at the upper cut.
Conversely every nonreturning decorated crossing of that cut gives exactly
one of those two arrows.  A projective-source visit is an `M6` end.  At
`u` or `b` it is also, respectively, the `M2` or `M3` wall mark.  These are
all possibilities because sigma is a partial bijection on decorated arrows.

## 2. The only dangerous event: a foreign incoming blocker

The channel table would be formal translation-quiver flux if every
geometric hook exit survived the `M5` fed-set subtraction.  We now classify
the subtraction exactly in AR scope.

### Lemma 2.1 (foreign-return lemma)

Let `(P,u,b)` be (1.4), let `delta` be a prospective Q `M5` satellite
edge in an orbit `C!=O`, and suppose it is removed by an incoming-neighbour
condition in `op_packet.py`.  Then the blocking arrow lies in `C` and is
the immediate sigma-neighbour of `delta`.  Thus it is a genuine decorated
U-turn, not a collision with a second foreign orbit.  The dual assertion
holds at the S wall.

**Proof.**  The candidate is `u->s` or `b->s`.

1. Suppose `delta=(u->s)`.  A blocker `s->b` would make the transitive
   triangle

   ```text
   u->s->b,       u->b,
   ```

   excluded by CBHR.  Hence only `s->u` is possible.  It is a 2-cycle.
   The hook head `u` is not tau-fixed by NF, so Lemma D forces
   `tau(s)=s`.  Consequently

   ```text
   sigma(u->s)=(s->u),                                (2.1)
   ```

   the immediate return in the same orbit `C`.

2. Suppose `delta=(b->s)`.  If the blocker is `s->b`, Lemma D and
   `tau(b)=P!=b` force `tau(s)=s`, and again

   ```text
   sigma(b->s)=(s->b).                                (2.2)
   ```

   It remains to consider `s->u`.  The three arrows form the oriented
   cycle

   ```text
   s->u->b->s.                                        (2.3)
   ```

   ARS Corollary VII.2.6 says that an AR quiver has no sectional cycle.
   The exact local source is Auslander--Reiten--Smalø,
   *Representation Theory of Artin Algebras*,
   `references/derived/text/auslander-reiten-smalo-representation-theory-of-artin-algebras.ocr-pymupdf.txt`,
   lines 11806--11813 (sectional means `tau(A_(i+2))!=A_i`) and
   11883--11897 (Corollary 2.6, for every artin algebra).  Thus no
   representation-finite-only or directedness hypothesis is being silently
   added at this step.
   The three possible failures of sectionality in (2.3) are

   ```text
   tau(b)=s,       tau(s)=u,       tau(u)=b.           (2.4)
   ```

   The first says `P=s`, impossible because `M5` excludes projective
   satellites.  If `tau(s)=u`, then

   ```text
   sigma(b->s)=(u->b),                                (2.5)
   ```

   and `u->b` is the hook arrow in `O`; hence `C=O`, contrary to the
   foreign hypothesis.  The last possibility gives

   ```text
   sigma(s->u)=(b->s),                                (2.6)
   ```

   so blocker and exit are immediate neighbours in `C`.

These exhaust the incoming sets.  The other fed-set exclusions cause no
foreign collision: a projective satellite is a satellite-wall contact; the
endpoint is diagonal; and simultaneous exits `u->s,b->s` would form the
CBHR-forbidden triangle `u->b->s` with chord `u->s`.  Applying the same
argument to the opposite algebra proves the S assertion. ∎

This proof is where positive AR realizability enters.  Translation
incidence alone permits the last cycle (2.3) to be sectional and permits a
different sigma-orbit to suppress one wall only; Section 7 gives a minimal
clean boundary.

## 3. Foreign decorated flux for `L>=5`

### Theorem 3.1 (ordered foreign flux)

Let `O` be (1.1) with `L>=5`.  For every `C!=O`,

```text
E_Q(O,C)=E_S(O,C).                                    (3.1)
```

**Proof.**  Retain the intermediate odd sigma-arrow between successive
vertices of each Lemma-DR component.  The result is a decorated trace of
the arrow orbit `C` through the two packet cuts.  Since `F` is a partial
bijection and raises the occurrence index by two, each trace is a finite
path.  A chain orbit `C` may terminate at a satellite wall; a cyclic `C`
has no such ends.  Folds merely create more decorated paths.

Here is a literal finite-difference proof of the boundary assertion.  First
suppose `C` is a chain and write its occurrence word as

```text
C=(x_0,...,x_M),       gamma_f=(x_(f+1)->x_f).          (3.2)
```

Put

```text
z_(f,e)=[x_f=y_e],                                      (3.3)
```

where `(f,e)` is retained as a decorated pair even when the same bare
vertex occurs elsewhere.  Translation injectivity and (1.1), (3.2) give
the two-way square identity

```text
z_(f+2,e+2)=z_(f,e)                                    (3.4)
```

whenever both pairs of indices exist.

Before incoming-return subtraction, the four literal Q channels in the
ordered entry `(O,C)` reduce to

```text
B_Q = sum_(e=2)^(L-4) z_(M-2,e)
    + sum_(f=1)^(M-1) (z_(f,L-3)+z_(f,L-2)).           (3.5)
```

Indeed, `M6_Q` consists of the unique projective-source edge
`x_(M-1)->x_(M-2)` at hook positions `2,...,L-2`.  Its contacts at
`L-2` and `L-3` are subtracted once by `M2` and `M3`; the remaining first
sum is exactly `M6-M2-M3`.  A raw Q hook exit is
`x_f=y_(L-3)` or `x_f=y_(L-2)` with `1<=f<=M-1`, exactly the second sum.
The bounds exclude a projective satellite at `f=M` and the absent
predecessor at `f=0`.

The transposed S definitions give, without changing orbit `C`,

```text
B_S = sum_(e=4)^(L-2) z_(2,e)
    + sum_(f=1)^(M-1) (z_(f,2)+z_(f,3)).               (3.6)
```

The first sum is `M6_S-M2_S-M3_S`: the second arrow of `C` is
`x_2->x_1` with `x_1` injective, and the two wall contacts are removed.
The second sum is the raw incoming hook entry at `y_2` or `y_3`.

The formally displayed `f=1` and `f=M-1` outer cells vanish at these hook
slots: `x_1` is injective whereas `y_2,y_3` are in the image of tau, and
`x_(M-1)` is projective whereas `y_(L-3),y_(L-2)` are in the domain of
tau.  Keeping the zero cells in (3.5)--(3.6) makes the corner cancellation
visible without changing the sums.

Now split the decorated grid into the diagonals generated by
`(f,e)->(f+2,e+2)`.  On each finite diagonal, (3.5) records its northeast
boundary contact: either `f=M-2` or `e in {L-3,L-2}`.  Formula (3.6)
records its southwest boundary contact: either `f=2` or
`e in {2,3}`.  The corner cells occur in both descriptions and are removed
exactly once by the displayed `M2/M3` subtraction.  Hence every diagonal
contributes one to both sides, or zero to both sides, and

```text
B_Q=B_S.                                                (3.7)
```

This is an explicit bijection: send the northeast marked cell of a
diagonal to its southwest marked cell by repeated inverse applications of
`(f,e)->(f+2,e+2)`.  The parity of both decorated indices is retained, so
folded equalities never merge two cells.

The raw sums count an immediate same-orbit return as a putative `M5` exit.
Define `rho_(f,e)=1` when the raw hook-exit arrow `gamma_(f-1)` at the
decorated contact `x_f=y_e` has its disqualifying return as the immediately
preceding or following arrow of the same orbit `C`; otherwise put
`rho_(f,e)=0`.  Let `R_Q,R_S` be the northeast and southwest boundary sums
of `rho` in the same rectangle used in (3.5)--(3.6).  Applying `sigma^2`
to both arrows of a return transports it to the next return and increases
both indices by two, so `rho_(f+2,e+2)=rho_(f,e)`.  Its apparent
`f=1`/`f=M-1` endpoint residues vanish for the same wall reason as the
corresponding `z` cells: the former source occurrence is injective and the
latter terminal occurrence is projective, while all four long-hook cut
slots are respectively noninjective/nonprojective.  The identical
northeast/southwest map consequently gives

```text
R_Q=R_S.                                                (3.8)
```

Lemma 2.1 says that, for `C!=O`, these are **all** actual fed-set
subtractions from (3.5)--(3.6).  Thus

```text
E_Q(O,C)=B_Q-R_Q=B_S-R_S=E_S(O,C).                     (3.9)
```

If `C` is cyclic, take `f` modulo its decorated arrow period.  There are no
satellite-wall `M6/M2/M3` contacts.  Summing (3.4) around the `f`-cycle
bijects the two upper hook slots with the two lower hook slots; the return
indicator is transported by the same cyclic shift.  Equation (3.9) follows
unchanged.

No separation of the bare vertices was used.  In particular, if one arrow
of `C` has heads at several folded occurrences of `O`, each pair
`(alpha,e)` enters the path boundary separately.  This is the same
multiplicity with which its channel term is attached to the corresponding
hook occurrence.

For `L=5`, the two two-slot wall neighbourhoods touch: Q has
`(b,u)=(y_2,y_3)` while S has `(u*,b*)=(y_2,y_3)`.  The proof is unchanged.
The two contacts carry different decorated side labels, and the table is
applied before any bare-vertex identification.  Thus the endpoint case
`L=5` is included, not obtained by a nonexistent disjoint-window
assumption. ∎

When no immediate-return trace occurs, the common value in (3.1) is the
number of crossing foreign DR components used by the old diagnostics.
With returns, the correct object is the signed/reduced decorated flux, not
the raw number of bare or DR visits.  This distinction is necessary even
for honest translation quivers.

## 4. The diagonal long-chain entry

Let `C=O`, still with `L>=5`.  The parity involution and the q6 half-count
proved in
`2026-07-12-2155-codex-packet-parity-refutation-and-ordered-matrix.md`
give

```text
M2_Q(O,O)=1,
M3_Q(O,O)=0,
M6_Q(O,O)=self(O)/2.                                  (4.1)
```

Put `x_Q(O)=M5_Q(O,O)`.  Hence

```text
E_Q(O,O)=self(O)/2+x_Q(O)-1,                          (4.2)
```

and dually on S.  The independently audited AR self-exit theorem
`2026-07-13-0245-codex-ar-q5-self-exit-balance.md` /
`2026-07-13-0252-codex-ar-q5-self-exit-independent-audit.md` says

```text
x_Q(O)=x_S(O).                                         (4.3)
```

The decorated parity involution is the same on both sides, so (4.1)--(4.3)
give

```text
E_Q(O,O)=E_S(O,O).                                     (4.4)
```

Together with Theorem 3.1, this proves (0.2) for every row whose hook orbit
is a chain of length at least five.

## 5. Short chain rows

The short rows can be checked without a disjoint-window fiction.  The
following is the literal channel calculation.

### Length two

The sole mesh has its middle at both walls; it is inadmissible on Q and S.
Thus the row is zero.

### Length three

The Q and S wall triples are the two ends of the same central hook arrow,
and there is no interior `M6` channel.  For a foreign chain satellite
`C=(x_0,...,x_M)`, use the decorated indicators (3.3), with a missing
index interpreted as zero.  The literal raw channel expressions are

```text
B_Q^(3) = -z_(M-2,0)-z_(M-2,1)
          + sum_(f=1)^(M-1)(z_(f,0)+z_(f,1)),

B_S^(3) = -z_(2,2)-z_(2,3)
          + sum_(f=1)^(M-1)(z_(f,2)+z_(f,3)).          (5.1)
```

The negative terms are literally `-M3-M2`; the sums are the raw `M5`
contacts.  Apply the square map `(f,e)->(f+2,e+2)`.  It bijects every
uncanceled decorated summand in the first line with one in the second.
At the two ends of the `f`-interval, the displayed negative terms cancel
the extra corner summands.  The only apparent leftovers would identify the
terminal projective occurrence `x_(M-1)` with `y_0` or `y_1`, or the initial
injective occurrence `x_1` with `y_2` or `y_3`; all are impossible because
those hook occurrences lie strictly before/after the respective walls.
Thus `B_Q^(3)=B_S^(3)`.  Immediate-return
indicators obey the same shift and cancel equally; Lemma 2.1 excludes any
other foreign subtraction.  For cyclic `C`, take `f` modulo its period and
the same shift is a cyclic bijection (there are no negative satellite-wall
terms).

On the diagonal, the unique central hook edge is the `M2` wall satellite
on both sides; `M3` is absent and the endpoint exclusion removes the own
`M5` candidate.  Hence

```text
E_Q(O,O)=E_S(O,O)=-1.                                  (5.2)
```

This proves the length-three row entrywise.

### Length four

Write the word `y_0,...,y_4`.  For a foreign chain `C`, direct substitution
in the four channel definitions gives

```text
B_Q^(4) = -z_(M-2,1)
          + sum_(f=1)^(M-1)(z_(f,1)+z_(f,2)),

B_S^(4) = -z_(2,3)
          + sum_(f=1)^(M-1)(z_(f,2)+z_(f,3)).          (5.3)
```

For example, the Q `M6` edge `p->y_2` is also the Q `M2` corner and
cancels entrywise.  The uncanceled negative term is exactly Q `M3`; the S
formula is its literal transpose.  The map `(f,e)->(f+2,e+2)` pairs the
`e=1` Q summands with the `e=3` S summands; their unmatched endpoint cells
are precisely the displayed negative terms.  The `e=2` sums are literally
the same decorated sum on the two sides and cancel directly, not through a
shift.  The residual cells
`x_(M-1)=y_1` and `x_1=y_3` vanish because `y_1` is strictly before the
projective wall and `y_3` is in the image of tau, hence noninjective.
Hence `B_Q^(4)=B_S^(4)`.  Return subtraction is paired by
the same shift, and cyclic `C` is handled modulo its period exactly as for
length three.

On the diagonal, `M6-M2=0` on each side and `M3=0`.  Each side has one
base `M5` candidate.  The Q suppression arrow and the S suppression arrow
are sigma-square translates along the even rail, so ascent propagation
makes their indicators equal.  Therefore the diagonal entries agree
(their common value is `0` or `1`; no constant value is needed here).
This proves (0.2) for `L=4`, including the overlapping wall endpoint which
the long-window argument must not silently assume away.

This proves (0.2) for every chain hook orbit.

## 6. Cyclic hook rows

Let `O` be cyclic.  If a head is tau-fixed, its word alternates between the
fixed head and its partner orbit.  Meshes with the fixed vertex as middle
fail the `middle!=translated` condition; the alternating meshes have the
backarrow and fail admissibility.  Thus all four channel matrices vanish on
that hook row, on both sides.

Suppose no head is tau-fixed.  A cyclic hook orbit has no projective or
injective wall, so `M2=M3=M5=0`; only `M6` occurs.  A cyclic satellite
orbit has no projective/injective end and contributes zero.

Let a chain satellite orbit have decorated arrow word

```text
alpha_0,...,alpha_(M-1),       alpha_(r+1)=sigma(alpha_r).  (6.1)
```

Its unique penultimate arrow `alpha_(M-2)` has projective source; its
unique second arrow `alpha_1` has injective target.  A Q `M6` occurrence
in `(O,C)` is precisely

```text
alpha_(M-2)=(p->y_e).                                  (6.2)
```

Move inside the same decorated arrow word from index `M-2` to index `1`,
i.e. apply `sigma^(3-M)` (for `M=2` this is one forward step; for `M>=4`
it is `M-3` inverse steps).  A forward sigma step changes a head contact
at `y_e` to a tail contact at `y_(e+2)`; two inverse steps change a head
contact at `y_e` to a head contact at `y_(e-2)`.  Since the hook word is
cyclic, all occurrence indices are read modulo its decorated period.  At
the second arrow this gives

```text
alpha_1=(y_(e-(M-4))->i),                              (6.3)
```

with `i` injective, which is exactly the transposed S `M6` occurrence.
Here necessarily `M` is even.  If `M` were odd, the `M-3` inverse steps
would make `alpha_1` a head contact and would put its injective head on the
cyclic tau-word of `O`, impossible.  Thus every Q occurrence has the S mate
(6.3), in the **same original sigma orbit C**.

Conversely, starting from (6.3) and moving forward to the penultimate arrow
recovers (6.2).  On decorated hook positions the map is translation by the
fixed residue `M-4` modulo the cyclic occurrence period, hence is bijective.
If a bare vertex of `O` repeats, its different occurrence residues remain
different and are translated separately.  If `C` has several DR visiting
components, the construction is applied to each occurrence of (6.2), not
to the bare projective edge after forgetting its hook position.

Consequently

```text
M6_Q(O,C)=M6_S(O,C)                                    (6.4)
```

for every `C`, with repeated visits counted separately.  This independently
upgrades the earlier scalar cyclic-sector argument to ordered orbit labels.
Together with Sections 3--5, it proves Theorem E1-ord.

## 7. Sharp valid-translation-quiver boundary

Permanent paired artifacts are

```text
experiments/op-invariance/e1_foreign_flux_boundary.py
data/op-invariance/e1_foreign_flux_boundary.json
results/op-invariance/e1_foreign_flux_boundary.md.
```

Run with

```bash
bash tools/uv-run python \
  experiments/op-invariance/e1_foreign_flux_boundary.py
```

The control part retains every decorated occurrence.  Across the 16 fixed
AR meshes, the certified folded packet AR mesh, and the certified periodic
feeder AR mesh, it checks all 76 foreign ordered rows attached to 27 chain
hook orbits of length at least five.  All 76 satisfy

```text
E_Q(O,C)=E_S(O,C)=#(crossing decorated C-components)    (7.1)
```

in this no-return control scope; 48 rows are nonzero.  It also compares the
complete Q/S ordered matrices in every short-chain and cyclic hook sector;
there are zero mismatches.  This is a handedness/fold check, not proof
input.

The same verifier builds an eight-vertex quiver with

```text
tau(0)=2, tau(1)=3, tau(2)=4, tau(3)=5, tau(6)=7,
O=(0,1,2,3,4,5).
```

The full arrow list is in the JSON.  Translation incidence is checked with
zero defects.  At the Q wall `4->3->2`, the foreign exit

```text
2->6
```

is suppressed by the different-orbit blocker

```text
6->3.
```

The cycle

```text
6->3->2->6
```

is sectional: `tau(2)!=6`, `tau(6)!=3`, and `tau(3)!=2`.  The ordered
entry is

```text
E_Q(O,C)=0,          E_S(O,C)=1.                       (7.2)
```

Thus Lemma 2.1 genuinely uses the AR no-sectional-cycle theorem.  The
object is not an AR quiver for an independent wall reason: its projectives
contain the arrow cycle

```text
5->4->7->5,
```

so the three strict radical inequalities sum to `0>=3`.

This boundary satisfies the translation axiom and is unrelated to the 68
malformed old seed witnesses.

## 8. Dependency status

The new result proves the full ordered E1 tensor, including:

1. foreign chain/chain and chain/cyclic traces;
2. folds, collisions, and multiple decorated visits;
3. the touching `L=5` walls and the separate `L=3,4` tables;
4. the diagonal q5 self-exit correction;
5. cyclic hook rows, with ordered satellite-orbit labels.

It does not validate any previous corank-four assembly automatically.
A final proof still has to use an independently certified hook law and B4
replacement formula and then audit the monomial reduction without the
refuted X''' or the false constant-weight self/fold formula.

## Proposed ledger changes

None without owner instruction.  If the owner records this result, add the
ordered E1 theorem (0.2) as `proved/agent`, cite the collision lemma and the
paired valid-TQ boundary, and remove the folded/foreign E1 flux from the
corank-four gate list.  Keep corank four at its current status until a new
complete assembly is independently audited.
