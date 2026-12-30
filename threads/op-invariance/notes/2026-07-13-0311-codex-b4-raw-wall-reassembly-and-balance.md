Date: 2026-07-13 03:10 JST
Agent: codex
Type: proof

# Scalar B4 is raw wall minus raw tau-ascent, and it balances orbit by orbit

## 0. Outcome

This reconstructs the scalar `B4` gate from the original rigid
both-returns four-set, not from the later literal-fed-`q5` language.  Let
`A` be basic and representation-finite over an algebraically closed field,
let `Gamma=Gamma_A`, and use right modules.  Thus the AR quiver is
loop-free, has no multiple arrows, and has trivial valuation.  Write
`P,I` for its projective and injective vertices.

For a chain `sigma`-orbit with occurrence word

```text
O=(y_0,...,y_L),             beta_e=(y_(e+1)->y_e),
tau(y_e)=y_(e+2),            L>=4,
```

put

```text
delta_Q(O)=[y_(L-4)->y_(L-2)],
delta_S(O)=[y_2->y_4].                                      (0.1)
```

The second indicator is the descent condition at the dual wall, with the
dual arrow transposed back into `Gamma`.  Then

```text
B4_Q = #{chain sigma-orbits O with L>=4} - sum_O delta_Q(O),
B4_S = #{chain sigma-orbits O with L>=4} - sum_O delta_S(O),  (0.2)
```

and, for every such orbit individually,

```text
delta_Q(O)=delta_S(O).                                      (0.3)
```

Consequently

```text
B4(Gamma)=B4(Gamma*).                                      (0.4)
```

The old `ptau` event is identically zero in AR scope.  Formula (0.2) and
the proof include the short wall `L=4`, odd/even walls, periodic rails,
folded occurrence words, and every possible extra internal arrow.  They do
not use the refuted Lemma X''' and do not assume that the raw descent mark
has already survived the ambient fed-`q5` exclusions.

This closes the independently reassembled scalar `B4` gate left open in
`2026-07-13-0253-codex-campaign-checkpoint-and-independent-audit.md`.  It
does **not** prove corank four: the folded foreign-component `E1/W4` flux
and the remaining complete assembly audit are separate.

## 1. Inputs and the strict-wall two-cycle lemma

Only the following AR facts enter the local reconstruction.

1. Translation incidence:

   ```text
   (z->x) iff (tau(x)->z)                                  (1.1)
   ```

   whenever `tau(x)` is defined.
2. There are no irreducible loops.
3. Every 2-cycle has a `tau`-fixed member (Lemma D of ledger row 33).
4. A 2-cycle at a projective forces that projective to be injective
   (Lemma X of
   `2026-07-12-1940-claude-wall-2cycle-lemma-E0-proved.md`), and dually.

I rechecked Lemma X rather than treating it as a black box.  If
`P<->v`, Lemma C makes `tau(v)=v`.  If the forward translation path

```text
P=X_0,X_1,...,X_m=J,              X_(k+1)=tau^(-1)(X_k)
```

had `m>=1`, translation incidence would give `v<->X_k` for every `k`.
At the mesh of the fixed vertex `v`, projective defect at `P`, injective
codefect at `J`, and positivity at the intermediate vertices give

```text
2 ell(v) >= sum_(k=0)^m ell(X_k)
         >= (ell(v)+1)+(m-1)+(ell(v)+1),
```

which is impossible.  Hence `P` is injective.  This verifies the exact
strict-wall form used below.

## 2. Eligible wall positions are exactly long chain-orbit positions

Call a Q raw wall position a pair `(P,u)` satisfying

```text
P in P\I,         P->u,         u notin P union I.       (2.1)
```

For the occurrence word above, the unique Q raw position is

```text
P=y_(L-1),              u=y_(L-2).                       (2.2)
```

Indeed, `P->u` is the penultimate arrow of the orbit.  The terminal arrow
is `y_L->P`; the two preceding arrows exist precisely because `P` and `u`
are noninjective.  Thus (2.1) is equivalent to `L>=4`.  Conversely the
penultimate arrow of every chain orbit of length at least four satisfies
(2.1).  This is a bijection because `sigma` partitions arrow occurrences.
It remains a bijection when vertices repeat: a chain orbit cannot repeat an
arrow occurrence, and it still has one terminal and one penultimate
occurrence.

Therefore the raw Q count is

```text
raw_Q=#{chain sigma-orbits with L>=4}.                    (2.3)
```

On the dual side the same orbit is read from its other wall.  Its raw arrow,
transposed back to `Gamma`, is the second arrow `y_2->y_1`.  Hence

```text
raw_S=#{chain sigma-orbits with L>=4}=raw_Q.              (2.4)
```

No opposite-end exclusion has been paired here; the strict wall conditions
are built into the orbit length.  This is the valid part of the old T4
position argument.

## 3. Literal reconstruction of a both-returns four-set

Fix a raw Q position and abbreviate

```text
d=P=y_(L-1),     c=u=y_(L-2),
b=y_(L-3),       a=y_(L-4),     t=tau(c)=y_L.            (3.1)
```

Then

```text
tau(b)=d,        tau(a)=c,
d->c->b->a.                                             (3.2)
```

The four vertices are distinct.  The vertex `d` is projective, whereas
`a,b,c` are nonprojective.  Consecutive equality would make one of the
displayed arrows a loop.  Finally, `a=c` would make `c` `tau`-fixed; then
`d->c` would rotate to `c->d`, producing a 2-cycle at the strictly
projective `d`, contrary to Lemma X.

The rigid both-returns pattern requires the internal predecessor sets

```text
N^-(c) cap D={d},
N^-(b) cap D={c},
N^-(a) cap D={b},              D={a,b,c,d}.              (3.3)
```

We now enumerate every possible extra arrow entering `c,b,a`.

### 3.1 The middle and lower predecessor sets have no choices

- `d->b` is impossible: since `tau(b)=d`, (1.1) would turn it into the
  loop `d->d`.
- `c->a` is impossible for the same reason, since `tau(a)=c`.
- `a->b` is equivalent by (1.1) to `d->a`.  Either one would join the
  existing arrow `b->a` to a 2-cycle.  Neither member is `tau`-fixed
  (`tau(a)=c!=a`, `tau(b)=d!=b`), contradicting Lemma D.

Thus the last two equalities in (3.3) are automatic.

### 3.2 Exactly two candidate blockers remain at `c`

Besides the required arrow `d->c`, the only possible internal predecessors
of `c` are

```text
a->c,                                                    (desc)
b->c.                                                    (back)
```

The first is the raw `tau`-marked descent/ascent event

```text
a=tau^(-1)(c) -> c,                                     (3.4)
```

which is exactly `delta_Q(O)`.

The second is exactly the old `ptau` event.  Twice applying (1.1) gives

```text
b->c  iff  t->b  iff  d->t=d->tau(c).                   (3.5)
```

This proves exhaustiveness directly from the four-set definition: there is
no third wall, endpoint, chord, or fold correction.

### 3.3 `ptau` is zero

The raw arrow `d->c` rotates to the terminal arrow

```text
t=tau(c) -> d.                                          (3.6)
```

If `ptau`, namely `d->t`, also existed, (3.6) would be a 2-cycle at the
strictly projective vertex `d`.  Lemma X would make `d` injective,
contrary to (2.1).  Hence

```text
ptau=0                                                   (3.7)
```

for every raw Q position, and dually at every raw S position.

It follows that the four-set (3.1) is a both-returns set exactly when
`a->c` is absent.  Conversely every rigid both-returns set has a unique
projective member `d`; its first hook determines `c`, and (3.2) determines
`b,a`.  Hence it arises uniquely from a raw position.  This proves the Q
formula in (0.2).  On the dual wall the four consecutive vertices are
`y_1,y_2,y_3,y_4`; the dual descent arrow, transposed back to `Gamma`, is

```text
y_2->y_4,                                                (3.8)
```

which proves the S formula and the handedness in (0.1).

## 4. Raw descent marks balance on each hook orbit

It remains to prove (0.3).  The argument is by parity of `L` and is about
the raw arrows (3.4), so no ambient fed-set assertion is being imported.

### 4.1 Even length, including `L=4`

Let `L=2m`, `m>=2`, and write `E_j=y_(2j)`.  Then

```text
delta_Q=[E_(m-2)->E_(m-1)],
delta_S=[E_1->E_2].                                     (4.1)
```

All the displayed vertices lie on one consecutive `tau` rail.  Translation
incidence twice gives, whenever the three consecutive translates exist,

```text
E_j->E_(j+1)
 iff E_(j+2)->E_j
 iff E_(j+1)->E_(j+2).                                  (4.2)
```

Thus every ascent indicator on this rail has the same value, proving
`delta_Q=delta_S`.  For `L=4`, (4.2) says directly

```text
[y_0->y_2]=[y_2->y_4],                                  (4.3)
```

so the shortest eligible wall has no omitted exceptional row.  Equation
(4.2) is an equality of decorated arrow occurrences and remains valid on a
periodic or folded rail.

### 4.2 Odd length

Let `L=2m+1`, `m>=2`, and put

```text
E_j=y_(2j),               O_j=y_(2j+1).
```

The chain orbit defines the eligible directed edge

```text
[tau-component ending at E_m=y_(L-1) in P]
    ---> [tau-component starting at O_0=y_1 in I].       (4.4)
```

Now

```text
delta_Q=[O_(m-2)->O_(m-1)]  = activity of the target,
delta_S=[E_1->E_2]           = activity of the source.   (4.5)
```

The active cross-isolation theorem of
`2026-07-13-0207-codex-active-cross-isolation-and-strict-completion.md`
says that an eligible odd edge incident with an active `tau`-component is a
self-loop at that component.  Therefore either indicator in (4.5) makes the
source and target equal.  Ascent propagation (4.2) on that common component
then gives the other indicator.  Hence `delta_Q=delta_S`.

I independently rechecked the load-bearing cross-isolation proof before
using it.  If an odd edge crossed out of an active wall-to-wall component
`A_0=P,...,A_m=I`, its last five arrows produce an external rail `x_j` and
the four inequalities

```text
xi_1+xi_2 >= a_0,
a_0 >= 1+a_1+xi_2,
a_1+a_0 >= a_2+xi_1,
a_2+a_1 >= a_0+xi_0+[a_3].                              (4.6)
```

They seed and propagate `a_k>=1+a_(k+2)`.  If the first injective on the
external rail occurs at the first position, strictly before the active
injective wall, or aligned with it, respectively, the endpoint meshes give

```text
a_1 >= 2+a_2(+a_3)  against  a_2(+a_3) >= a_1;
a_(j+2) >= 1+a_j    against  a_j >= 1+a_(j+2);
a_(m-1) >= 2+a_m    against  a_m >= 1+a_(m-1).
```

These are the three exhaustive contradictions.  Applying the same argument
to `A^op` excludes a crossing into an active component.  Extra mesh
summands and folds only strengthen the inequalities.  This reproduces the
exact theorem needed in (4.5), including the endpoint `m=2`.

Combining the even and odd cases proves (0.3), hence (0.4).

## 5. Relation to the `D5tau` packet refinement

The preceding proof deliberately stays one level earlier than the fed-`q5`
tensor.  Every raw descent arrow belongs to a unique satellite `sigma`-orbit,
which is either cyclic or a chain, and rotating it twice gives the arrow

```text
y_(L-2)->y_L
```

used by the later `D5tau` refinement; the dual rotated arrow is
`y_0->y_2`.  Whenever these rotated arrows satisfy the literal fed-set
conditions, Theorem PD of
`2026-07-12-2224-codex-periodic-d5tau-and-exact-chain-residue.md` handles a
cyclic satellite, while the through row plus

```text
#A_0=#B_1,              #A_1=#B_0=0
```

handle a chain satellite.  The `L=4` row is already (4.3).  Thus the proved
packet refinements are compatible with the raw result on their exact domain.

I do **not** use the un-reproved assertion that every raw descent arrow is
automatically an admissible literal `q5` term.  For scalar `B4` no such
admissibility is necessary: the original four-set is obstructed by the raw
arrow (3.4) itself.  The only later theorem combined with the raw formula is
active cross-isolation, whose hypothesis and conclusion are themselves raw
ascent activity.  This removes the precise logical concern in the 02:53
checkpoint—sector balance is attached to a proved raw formula rather than
assumed to be its replacement.

## 6. Independent computational control

The permanent verifier is

```text
experiments/op-invariance/b4_raw_reassembly_control.py
data/op-invariance/b4_raw_reassembly_control.json
results/op-invariance/b4_raw_reassembly_control.md.
```

Run:

```text
bash tools/uv-run python \
  experiments/op-invariance/b4_raw_reassembly_control.py
```

It computes `B4` directly from the literal predecessor-set definition and
independently computes raw, descent, and `ptau` events on the 16 fixed AR
meshes plus the folded packet witness `general_m4_00018` and the periodic
feeder witness `general_m4_00197`, on both Q and S sides.  The exact result
is:

```text
36 sides; 68 eligible wall positions; 4 descent events; 0 ptau events;
6 folded eligible words; every direct B4 equals raw-desc-ptau;
every Q/S descent indicator agrees orbit by orbit.
```

The length distribution includes seven Q-side `L=4` walls, the folded
`L=7` lollipop descent, and the `L=4` periodic-feeder descent that refuted
Lemma X'''.  The computation is a handedness/fold/endpoint control, not an
input to the proof.

## 7. Dependency and correction status

1. The abstract-translation-quiver T4 claim remains refuted by
   `2026-07-12-1846-codex-t4-scope-correction.md`.  The new proof uses the
   AR length-defect input exactly in the odd active-crossing case.
2. Lemma X''' remains refuted by
   `2026-07-12-2135-codex-x3-spiral-feeder-counterexample.md`.  Periodic
   external feeders are allowed; (0.3) balances them instead of excluding
   them.
3. The scalar B4 formula and balance are now proved independently.  No
   q5 self-exit or ordered-E1 identity is used.
4. General OP and corank four remain open at the folded foreign `E1/W4`
   flux and complete assembly gates.

## Proposed ledger changes

None applied without owner instruction.  If recorded:

1. Add `proved/agent`: over an algebraically closed field,
   `B4_Q=B4_S`; explicitly, `B4` is the number of chain `sigma`-orbits of
   length at least four minus the raw `tau`-ascent indicators (0.1), which
   agree orbit by orbit.
2. Add `proved/agent`: `ptau=0` by the strict-wall 2-cycle lemma.
3. Remove only the independently reassembled scalar B4 formula/balance from
   the open corank-four dependency list.  Keep the folded foreign
   `E1/W4` flux, corank four, and general OP open; keep T4 in abstract
   translation-quiver scope and Lemma X''' marked refuted.
