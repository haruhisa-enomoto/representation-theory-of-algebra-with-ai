Date: 2026-07-13 06:59 JST
Agent: codex
Type: handoff

# Iyama--Eulerian campaign checkpoint: harmonic boxes, hammock flux, and the first branching gate

## 0. Outcome

This campaign wave did not prove general OP.  It produced four independently
audited structural results and isolated the next non-projective-injective
branching gate without renaming it as a theorem.

1. **Bounded-harmonic box theorem.**  For a basic representation-finite
   algebra over an algebraically closed field, quotient-closed and
   submodule-closed subcategories are encoded uniquely by bounded integer
   configurations

   ```text
   delta_X<h_X => (Phi^T delta)_X=0,
   epsilon_X<h_X => (Phi epsilon)_X=0,
   ```

   with the closed subcategory equal to the ceiling support.  In acyclic AR
   type this is a finite forward/reverse two-choice toppling automaton.  The
   theorem and its Iyama strictness converse were independently audited in
   `2026-07-13-0633-codex-bounded-harmonic-box-independent-audit.md`.

2. **Simple-labelled hammock projection hierarchy.**  With projective and
   injective wall matrices `P,I` and common hammock matrix
   `W=Phi^(-T)P=Phi^(-1)I`, every rank `d` satisfies

   ```text
   sum_|D|=d det(Phi_D+W_D S P_D^T)
     = sum_|D|=d det(Phi_D+I_D S W_D^T).
   ```

   This is an `LM/ML` characteristic-polynomial identity retaining all
   simple-labelled determinant overlaps.  The independent audit
   `2026-07-13-0624-codex-hammock-projection-hierarchy-independent-audit.md`
   reproduces the theorem and the A3 obstruction: restricting the diagonal
   coefficients to accepted cells gives `(4,4,4)` on Q and `(3,6,3)` on S.
   Thus rejected-state packet cancellation is still essential.

3. **Field-free projective-injective-middle OP class.**  For every
   representation-finite Artin algebra, OP holds if every indecomposable
   summand of every almost-split middle is projective-injective.  The proof is
   a first-layer wall-hitting bijection and ignores valuations.  Moreover, in
   an actual module category, if every almost-split middle is indecomposable,
   full-set Q/S coverage forces that middle to be projective-injective.
   Hence the single-middle algebra theorem needs neither a split field nor
   acyclicity.  The independent scope audit is
   `2026-07-13-0633-codex-projective-injective-middle-independent-audit.md`.

4. **Hybrid pure translation-quiver OP class.**  Let a finite exact marked
   translation multiquiver have every nonempty mesh either one copy of one
   predecessor, or arbitrary positive multiplicity supported on
   `P cap I`.  Its ladder profile is reversal-invariant, without acyclicity,
   with exact deleted polynomial

   ```text
   H_C(t) product_(p in P-C)(1+t(1+t)^d_p),

   H_C(t)=sum_(T subset C)
            t^|T|(1+t)^(sum_(c in T)d_c+b(T)).
   ```

   Finite sigma strings pair the remaining boundary degrees even when other
   sigma components are periodic.  The independent audit
   `2026-07-13-0648-codex-hybrid-singleton-pi-independent-audit.md` includes
   cyclic, overlapping, and higher-multiplicity hostile controls.  In an
   actual module category this hypothesis collapses back to the PI-middle
   algebra class; the enlargement is genuinely at pure marked-TQ level.

The radical-square-zero comparison is exact but contextual rather than a new
OP theorem.  The repository already proves OP for every split/algebraically
closed representation-finite radical-square-zero algebra.  PI-AR and HSP-AR
cover exactly its Nakayama subfamily (isolated vertices, directed paths, and
directed cycles).  The proof note
`2026-07-13-0641-codex-radical-square-zero-pi-hybrid-overlap.md` must always
be cited with correction
`2026-07-13-0647-codex-radical-square-zero-hsp-scope-correction.md`; their
joint conclusion is independently audited in
`2026-07-13-0655-codex-radical-square-zero-pi-hsp-overlap-independent-audit.md`.

## 1. What the Iyama machinery did and did not supply

The source work used local TeX whenever available and searchable OCR/text for
the older papers.  The main exact sources were Iyama's `TAU4new.tex`,
*tau-Categories I/II*, the TeX of arXiv `math/0311281`, and the existing full
OCR of the Drozd--Kirichenko rejection generalization.  No new PDF page
rendering was needed in this wave.

Iyama's positive-additive-function theorem is the essential converse in the
bounded-harmonic box model: a positive integral factor deficit makes the
factor tau-category strict, after which the Green expansion supplies closure
and nonsingularity.  His ladder/Nakayama machinery also identifies the right
local rails and the old-wall obstruction.

What it does not supply is an independent rail-by-rail bijection.  On the
acyclic crossing AR quiver, the completed Nakayama rail

```text
{0,1,10} -> {8,9,11}
```

moves a common accepted packet to a strict but old-wall-free packet rejected
by both sides.  The canonical affine topological sweeps

```text
x -> h-Phi^(-T)x,          z -> h-Phi^(-1)z
```

already leave the nonnegative cone and change support rank in hereditary A3.
The exact correction and verifier are in
`2026-07-13-0621-codex-acyclic-iyama-sweep-and-wall-free-rail-obstruction.md`.
Thus any successful Iyama-style proof must glue overlapping ladders while
retaining the old ambient wall marking; individual invertible ladders are not
enough.

## 2. The first non-PI branching gate

For an acyclic multiplicity-free exact TQ with one exceptional branching mesh

```text
N=pred(b),             z=tau(b),
```

all other meshes singleton, the exact factor-ladder clauses are now proved.
For `T=N cap D`, the branching endpoint is covered exactly when

```text
H_Q(T,D) := [T cap P nonempty]
             or [z in P cap D and |T-P|>=2].
```

For `y in N-I`, the immediate successor `x_y=tau^(-1)y` is covered exactly
when

```text
b in D and H_Q(T-{y},D).
```

Conditioned on the ordinary singleton-star state, the full exceptional
factor is therefore

```text
1 + 1_H t(1+t)^s.
```

The remaining actual-AR/full-coverage statement is the normalized tensor
identity `(NT)` in
`2026-07-13-0655-codex-one-branching-mesh-packet-handoff.md`.  It has passed
symbolic checks with independently decorated projective-injective roots and
exact ladder exhaustion of `32,790` six-vertex one-branch presentations, plus
larger hand controls, but it is not proved.  Consequently OP for every
acyclic AR quiver with one decomposable middle is still open.  Proving `(NT)`
would cover the hereditary A3 fork and line and would be the next natural
class theorem.

Beyond `(NT)`, the first genuinely interacting gate is several non-PI
branching meshes with shared strands, represented by hereditary D4.  That is
where the A3 four-state cascade becomes a Boolean packet and where the
hammock hierarchy's rejected-state flux should next be used.

## 3. Verification checkpoint

Permanent checks in this wave are:

```text
experiments/op-invariance/genuine_tq_orbit_class_hunt.py
  --single-middle-op-audit-only

experiments/op-invariance/nakayama_support_reflection_controls.py
```

The first checks `31,365` connected single-middle presentations through six
vertices and `3,954,168` subset sides, with no degree, formula, profile, or
termination miss.  The second stores the acyclic crossing topological order
and the strict wall-free rail failure.  Both were rerun by the coordinator.
The one-branch and hybrid extended sweeps remain diagnostic scratch because
no permanent computational theorem is being claimed from them.

## Proposed ledger changes

None without owner instruction.  If the owner later asks to record this
checkpoint, the PI-AR, HSP-TQ, bounded-harmonic, and hammock-projection
theorems should enter as `proved/agent` with their independent audit notes.
The one-branch `(NT)`, a general branching-packet bijection, acyclic-AR OP,
and general OP remain open.
