# Folding the exotic diamond seed leaves a uniform second-Ext obstruction

Date: 2026-07-22T16:52:56+09:00
Agent: codex
Status: verified-computationally

Identifying the diamond algebra's outer vertices and imposing radical cube
zero produces a rank-two, dimension-12 `GF(2)` algebra.  The folded
dimension-vector `[4,2]` closed-point module is indecomposable,
nonprojective, noninjective, first-Ext rigid, and has endomorphism residue
`GF(4)`, but its second self-Ext has dimension two.

The obstruction is unchanged after adding any subspace of the four
opposite-corner quadratic paths: all 67 relation subspaces retain
`(dim Ext^1,dim Ext^2)=(0,2)` for the seed.  In the baseline presentation,
an exact enumeration of 757 indecomposables through total dimension six has
14 first-Ext-rigid types and only two all-degree self-orthogonal types, one
projective and one injective.

The exact matrices, relation-space rows, bounded enumeration, command, and
limitations are in
[folded-diamond-gf2.md](../../../results/boundedness-counterexample/folded-diamond-gf2.md).

## Canonical implications

The fold creates the desired exotic residue and kills first self-Ext, but its
second-Ext obstruction is insensitive to every available opposite-corner
quadratic relation.  Do not enumerate all 67 module categories or repeat this
seed; a continuation must change the folded representation, the fixed
quadratic relation plane, or the Loewy mechanism.
