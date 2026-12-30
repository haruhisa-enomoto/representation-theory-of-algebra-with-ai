Date: 2026-07-13 16:35 JST
Agent: codex
Type: proof

# Adversarial self-audit of the SDL AR-heap proof

## Verdict

The source-deletion support proof in
`2026-07-13-1630-codex-sdl-ar-heap-proof.md`, with the source/index details
in `2026-07-13-1632-codex-sdl-source-and-pseudoline-audit.md`, passes the
three remaining structural checks.  No generic marked-braid composition is
used.

## 1. Every stationary root is braided exactly in the `AHB` case

Fix the erased pseudoline `r` and a stationary crossing `B=(s,t)`.  The
other crossings in the three-line restriction are `A=(r,s)` and `H=(r,t)`.
Pull pseudoline `r` monotonically to the end of the reduced wiring diagram.
Disjoint crossings move by commutations.  On the triple `r,s,t`:

* if its root order is `A,H,B`, the unique Reidemeister-III/Coxeter move
  changes it to `B,H,A`, passing the deleted train across `B`;
* if it is already `B,H,A`, `B` precedes the deleted train and no braid
  containing `B` is needed.

In a reduced `w_0` pseudoline arrangement each pair crosses once.  Thus each
triple is flipped at most once, and the monotone pull gives a simultaneous
global realization of these local moves.  A stationary comparator can
change conditional state only in a braid containing it; commutations merely
transport the same labelled slot.  Hence deletion can change `B` exactly in
the `AHB` support, as required.

## 2. The remaining diagram is an ORT scan for the overlap

Pulling and erasing `r` does not change the relative order of stationary
roots.  That order is the original `Q^+` AR reading restricted to modules
supported on `H`.

Every irreducible map in `mod H` is still a nonzero nonisomorphism in the
full subcategory embedding `mod H -> mod Q^+`.  It is therefore a radical
map there and factors through a path of irreducibles in the representation-
finite category `mod Q^+`.  Consequently the `Q^+` AR reading places its
source before its target.  The restricted reading thus respects every arrow
of the hereditary AR quiver of `H`.

ORT TeX lines 3227--3241 state, in exactly this type-`A` scope, that any
AR-respecting reading yields a reduced `w_0(H)` word commutation-equivalent
to the standard one and identifies leftmost sorted supports in the same
way.  Hence the remaining conditional sorting diagram is genuinely the ORT
scan for the standardized overlap input `u`, up to harmless commutations.

## 3. Repeated deletion for arbitrary entering length

Delete entering wires successively from the far source.  At each stage the
remaining path is

```text
R^(k-1) eta.
```

Every cut internal to the remaining entering arm and its attachment cut is
`R`.  Therefore the `AHB` rows at every stage occur only at the fixed `L`
cuts of `eta`, and the possible overlap changes remain exactly

```text
D_eta={[i,j]:i>1 and eta_(i-1)=L}.
```

Successively deleting the smallest value and standardizing leaves precisely
the pattern of the terminal `e+1` values, i.e. the parabolic component `u`
in `w=tilde(u)x`.  Composing the one-source statements introduces no new
mutable row and proves arbitrary-`k` SDL.

## Final status

SDL is proved.  Combined with the independently direct-sum-audited gate-
invisibility theorem, it proves PGL and restores the arbitrary-overlap,
arbitrary-arm factorial theorem and graded OP conclusion as `proved/agent`.
The exact 90-case certificate remains a control, not proof input.

## Proposed ledger changes

None without owner instruction.  If the theorem is recorded, cite the
16:30 heap proof, the 16:32 source/index audit, and this adversarial audit,
alongside the proved gate-invisibility lemma and the original parabolic
grading calculation.
