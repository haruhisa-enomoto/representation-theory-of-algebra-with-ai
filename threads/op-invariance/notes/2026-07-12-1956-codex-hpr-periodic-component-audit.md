Date: 2026-07-12 19:56 JST
Agent: codex
Type: correction

# HPR audit for the cyclic corank-4 obstruction: periodicity propagates, fixedness does not

Literature pivot in the approved corank-4 campaign, responding to the 96
constrained hookless-kill patterns in
`2026-07-12-2110-claude-cyclic-obstruction.md`.

Exact source: D. Happel, U. Preiser, C. M. Ringel, *Vinberg's
characterization of Dynkin diagrams using subadditive functions with
application to DTr-periodic modules*, LNM 832 (1980), 280--294.  Local
full-text extraction:
`references/derived/text/happel-preiser-ringel-vinberg-periodic.txt`.
Definitions of the stable AR quiver and periodic modules are at lines 45--80;
the stable Riedtmann-quiver theorem and the propagation argument are at lines
1099--1165; the AR application and finite-type corollary are at lines
1536--1614.

## 1. What HPR gives exactly

Let `C` be a connected component of the stable AR quiver containing a
periodic module.  The ordinary module-length function is subadditive.  HPR's
Riedtmann-quiver theorem implies:

1. every vertex of `C` is periodic;
2. the Cartan class is among the stated Dynkin/Euclidean/infinite list, and
   in finite representation type the Cartan class is Dynkin;
3. in the quotient description there is a COMMON exponent `q>0` with
   `tau^q z=z` for every vertex `z` of the stable component.

The elementary propagation in the proof is worth isolating.  If
`tau^p x=x`, then `tau^p` permutes the finite neighbor set of `x`; hence
every neighbor of `x` is periodic.  Connectedness propagates periodicity to
the whole stable component.

## 2. What it does NOT give

HPR does not say that all vertices have the same MINIMAL period, and in
particular it does not prove

```text
tau x=x and x<->y  ==>  tau y=y.
```

The proof explicitly passes from `p` to a multiple `pm` in order to fix the
finite neighbor set.  In a Riedtmann quotient a Dynkin-diagram automorphism
may fix one vertex while permuting adjacent vertices.  Thus a tau-fixed
vertex beside a nontrivial finite tau-orbit is compatible with the HPR
classification at the level of stable translation quivers.

This is exactly the local mechanism of the 96 patterns: a fixed vertex has
2-cycle partners belonging to one nontrivial tau-orbit.  Therefore the
suggested import "HPR implies the partners are fixed, hence the patterns are
unrealizable" is invalid.

## 3. Consequence for the corank-4 campaign

The cyclic obstruction is sharper after the source audit:

- periodicity of all 2-cycle partners is proved (and was already obtainable
  by mesh sliding);
- stable-component classification alone does not exclude their different
  minimal periods;
- one needs the EXTRA interaction with the projective/injective
  configuration (Riedtmann's admissible configuration for the full AR
  quiver), or else one must retain and balance a cyclic correction rather
  than prove the unconditional hook law.

The correct adversarial class is therefore the twisted standard
representation-finite self-injectives, especially canonical Möbius/type-D
orbit algebras where a Dynkin automorphism acts.  A scratch QPA extraction
of Asashiba's canonical Möbius algebra `M_{1,2}` (presentation from
Definition 5.5 of *A covering technique for derived equivalence*, rendered
locally from the Benson copy) found 24 indecomposables and no hook-law
violation.  This is only a diagnostic until promoted to paired permanent
artifacts; it does not settle the Riedtmann-configuration question.

## 4. Recommended proof fork

The cyclic endgame now has two honest routes:

1. **Configuration route:** use the classification of admissible
   configurations in `Z Delta/G` to show that none of the 96 local patterns
   can meet the projective wall in a full module AR quiver.
2. **Correction route:** classify the 96 patterns by stable Dynkin orbit and
   add their Möbius weights directly to the wall scalar `(S4)`; prove the
   aggregate correction reverses, without insisting on the hook law.

The second route is safer if even one twisted RFSI realizes the local shape.
In either route, HPR is structural input but not the missing exclusion.

## Proposed ledger changes

None without owner instruction.  Keep the cyclic frontier open and replace
any claim that HPR alone forces fixed neighbors by the exact periodicity
statement above.
