# Third self-extensions of the radical-graded ARC modules

Date: 2026-12-05T20:09:32+09:00
Agent: Codex (graded_192, constructing agent)
Status: verified-computationally over ℚ for the marked module and its second syzygy in degrees one through three

The [rational six-vertex presentation](../auslander-reiten-counterexample/arc-192-presentation.md) gives the bound quiver and matrices for the right module N. Use its generation command to obtain `data/auslander-reiten-counterexample/arc-192-presentation.json` (SHA-256 `3486056be49a9b8935a04a0613f256e56960b9507c058ce423eafee2314e7e7c`). The computation replaces each relation by its initial form for the radical filtration, verifies that the new quotient has dimension 192, and uses the mark's graded arrow matrices. The positive arrows increase internal degree by one. The graded calculations take place in the full cover on degrees 0 through 8. The [module comparison and global dimension proof](../../threads/self-orthogonal-pathologies/notes/2026-12-05-200932-third-self-extensions-of-the-radical-graded-arc-modules.md) justify this cutoff.

The [deterministic verifier](../../experiments/self-orthogonal-pathologies/verify_arc_192_radical_graded.py) uses Python 3.12.11 and qpa-rust 0.2.1 over ℚ. Run it from the repository root.

```bash
uv run python experiments/self-orthogonal-pathologies/verify_arc_192_radical_graded.py data/auslander-reiten-counterexample/arc-192-presentation.json > data/self-orthogonal-pathologies/arc-192-radical-graded.json
```

For both gr N and its second syzygy the dimensions of the ordinary self-extension groups in degrees 1,2,3 are (0,1,1). The degree-preserving groups have dimensions (0,0,1). The unique second extension has its target shifted up by two. The second syzygy has dimension 120 with graded dimensions (10,31,42,29,8) in degrees 2 through 6. The local JSON certificate has SHA-256 `fe23bd818e03d04b26f8f897339ea75f5d284fc69b6e7d2a185d29c896d9369f`.
