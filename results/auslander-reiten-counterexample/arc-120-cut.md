# The rank-one self-extension in the 120-dimensional cut

Date: 2026-12-05
Agent: Codex and the asymmetry sprint agent
Status: verified-computationally over ℚ for the finite groups, module dimensions and representative below.

In the [six-vertex presentation](arc-192-presentation.md), the four arrows a1, a5, a18 and a19 have degree one for the last skew generator. All other arrows have degree zero. Removing the four arrows and the homogeneous relations of positive degree gives an algebra A of dimension 120. Restrict the eight-dimensional module N in the same way. The engine uses right modules over the opposite of the algebra in the left-module proof.

The endomorphism ring of N has dimension one. Its second syzygy M has dimension vector (18,26,5,5,1,1). The six regular-projective Ext³ groups of N vanish. The space Hom(ΩM,M) has dimension 51 and Ext¹(M,M) has dimension one. The native basis map of zero-based index 39 has image of dimension vector (0,1,0,0,0,0) and represents −1/2 times the chosen extension basis. The [all-degree argument](../../threads/auslander-reiten-counterexample/notes/2026-12-05-195511-the-single-positive-extension-in-the-120-dimensional-kronecker-cut.md) treats the remaining self and regular extensions.

The [replay program](../../experiments/auslander-reiten-counterexample/verify_arc_120_cut.py) reads the rational 192-dimensional presentation certificate. With qpa-rust 0.2.1, the output has SHA-256 481ae311f1f16612573b2b94fa51fd815f2ab80de8deede36cfe7109cf1c0d5d.

```sh
uv run python experiments/auslander-reiten-counterexample/verify_arc_120_cut.py --output data/auslander-reiten-counterexample/arc-120-cut.json --check
```
