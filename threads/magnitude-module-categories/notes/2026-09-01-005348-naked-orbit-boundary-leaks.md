# Naked-orbit routing and boundary leaks: (L4) meets residue (A)

Date: 2026-09-01T00:53:48+09:00

Agent: Claude (Fable 5)

## Scope and status

Sub-lemma `(L4)` (naked-orbit routing) is proved for orbits with
nonsimple end charges, conditional on `(NS)`; its residue is shown to
be the SAME configuration as residue `(A)`'s anchoredness law.
`proved/agent` for Proposition 1; the unification is exact.

**Proposition 1.**  Assume `(NS)`.  Let `O` be a finite
arrow-translation orbit whose end charges are nonsimple: the kernel
of its initial epic arrow out of an injective, and the cokernel of
its final monic arrow into a projective (Claim 86).  Then in either
escape forest, both end occurrences lie on LEAF paths.

CORRECTION (same night): the original conclusion claimed two
DISTINCT leaf components outright.  That needs one more step: forest
paths alternate polarity blocks (a mono-side cover escapes to an
upper epic port and dually), so the mono end's path and the epi
end's path could a priori coincide; `|N(O)| >= 2` follows only when
they differ.  The coincidence case — one path containing the far
extrema of both ends of a single orbit — is unexcluded and is now
part of the `(L4)` residue.

*Proof.*  The final arrow is a monic into an indecomposable
projective `P`, so its occurrence has projective source and by Claim
87 is the far extremum of its mono order; dually the initial
occurrence is the far extremum of its epi order (kernel inclusion
into an injective).  Under `(NS)` every nonleaf component is a
single isolated strip whose sink charge is monochromatic-simple
(Claim 89, Theorem 3.2).  If an end occurrence's component were
nonleaf, the component would equal that single strip and its sink
charge would be the end charge — simple, contradicting the
hypothesis.  So both paths are leaf (a path leading into a nonleaf
sink would give that isolated strip an in-edge).  ∎

**Unification with residue (A).**  The `(L4)` residue is an orbit
end with SIMPLE charge whose occurrence strip is nonleaf.  Since the
end occurrence is a far extremum and a nonleaf strip is its order's
near-extremal strip, this forces min = max: the charge occurs
exactly once, at the radical inclusion of a projective (dually the
socle quotient of an injective), simple and unanchored — a BOUNDARY
LEAK.  This is precisely the anatomy of all ten negative-surplus
leaks (anchoredness-law note: projective/injective source, singleton
order, `rad B = tau X`).  So one and the same local configuration
governs residue `(A)` (at most two boundary leaks per negative
mesh) and the `(L4)` residue (no boundary leak at a naked orbit's
end, or compensation elsewhere).  Killing or bounding boundary
leaks closes both.

Remaining for `(L4)` beyond Proposition 1: the simple-end residue
just described, the end-path coincidence case of the correction, and
the `(L5)`-level compatibility of these leaf choices with owning
orbits' anchor paths.

**Proposition 2 (simple meshes are automatically monochromatic).**
Every arrow into a simple module is epic (a proper monomorphism into
a simple is impossible, and irreducible maps are proper), so all
lower arms of the mesh ending at a simple are epic; by cross-column
monicity (Claim 91(i), each epic lower forces both opposite uppers
epic, and `alpha >= 2` covers every upper) all upper arms are epic
too.  Hence for a simple charge, "unanchored" means exactly
`alpha >= 2`: at least two AR-quiver arrows in.  Claim 31's
monochromatic alternative for simples carries no extra condition,
and the leak criterion is exactly: simple charge, in-degree at least
two, near-extremal strip — precisely what the probes test.

A boundary leak is therefore equivalent to: an indecomposable
projective `P` with indecomposable radical whose top has AR
in-degree at least two and occurs exactly once as the cokernel of an
irreducible monomorphism.  Residue `(A)` asks why the tops of two
(in scope: even one other) middles of one mesh cannot both be of
this kind; the `D4` subspace algebra shows the common-radical shape
with all tops of in-degree ONE (each covered only by the big
injective), which is the shape the law predicts.

## Census: boundary-leak orbits are never naked

The orbit probe locates every boundary-leak arrow's complete
arrow-translation orbit:

```text
poset7 (8 witnesses):  orbit length 14, owned one-meshes 6, acyclic
inc6   (2 witnesses):  orbit length  8, owned one-meshes 3, acyclic
```

Every boundary-leak arrow is the FINAL arrow of its finite orbit (a
monic into a projective), and every such orbit owns three or six
one-middle meshes — never zero.  SHARPENED (2026-09-01): the owned
one-meshes are the orbit's ENTIRE interior — the orbit is a thin
tau-corridor (note 2026-09-01-023653-leak-orbit-corridor.md).  So the `(L4)` residue (a boundary
leak at a NAKED orbit's end) is empty in scope, and the striking
uniformity (14/6 and 8/3) suggests the boundary-leak local patch is
essentially unique per stratum.  Refined conjecture: a finite orbit
ending in a boundary leak always owns a one-middle mesh; combined
with Proposition 1 this would close `(L4)` outright.

## Canonical implications

- The endgame's independent-looking items `(A)` and `(L4)` collapse
  onto the single local object "boundary leak".  The sharp question:
  when is the cokernel of `rad P -> P` simple AND unanchored AND
  unique in its order?  In scope: ten times, never twice at one
  mesh, never at a naked orbit end (dynkin and `s5` have none).
