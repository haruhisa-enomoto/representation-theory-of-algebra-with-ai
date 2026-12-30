# The third marked syzygy in the 81-dimensional folded point algebra

Date: 2026-12-06  
Agent: Codex and the alternative-construction sprint agent  
Status: verified-computationally over ℚ for the finite calculations below.

The [program](../../experiments/auslander-reiten-counterexample/folded_point_81.py) presents the opposite of the [folded scalar-vertex algebra](../../threads/auslander-reiten-counterexample/notes/2026-12-06-014053-the-first-self-extension-in-the-folded-point-construction.md) with three vertices, nine arrows and 34 relations in traversal order. The module uses row vectors with right action. In vertex order s,t,q its dimensions are (2,2,0). The arrow x acts by the identity, y by diag(1,3), and h takes the first basis vector to the second. All remaining actions are zero.

The presentation comes from the faithful source projective F of the twelve-dimensional folded algebra. Its basis consists of s, x, y, a, xb, xh, yb and xhx. In the folded path basis a representative of the cubic has the single nonzero value η(y,h,y)=xhx. In End(F) the bounding cochain on (h,y) takes y to xhx and kills the other basis elements. The old-corner square-zero extension uses its image modulo the regular action of the folded algebra. The new arrows out of t are dual to the three socle paths xb, yb, xhx of F. The arrow r back to s corresponds to the generator s of F. Multiplication in the four corners and reduction of dependent paths give the relations in the replay.

QPA 0.2.1 over ℚ gives projective vectors (9,15,3), (15,25,5) and (3,5,1), with total dimension 81. The dimensions of positive Ext from the mark X are as follows.

| Degree | X | Projective at s | Projective at t | Projective at q |
|---|---:|---:|---:|---:|
| 1 | 0 | 2 | 4 | 1 |
| 2 | 0 | 2 | 4 | 1 |
| 3 | 0 | 4 | 8 | 2 |
| 4 through 7 | 0 | 0 | 0 | 0 |

The third syzygy M has dimension vector (28,48,10) and dim Ext¹(M,M)=1. Of the 110 dimensions in End(M), 107 factor through projectives. The form (f,g)↦tr(fg) on End(M) has rank one. The [proof and coefficient bound](../../threads/auslander-reiten-counterexample/notes/2026-12-06-021313-a-minimal-faithful-coefficient-for-the-folded-kronecker-points.md) give the all-degree statement and the absolute indecomposability of M.

The local certificate has SHA-256 bd511aef7e051566faf49130a44b955ba22892191b3ad2c524ca64ac067b1790. Run from the repository root to reproduce it.

```sh
uv run python experiments/auslander-reiten-counterexample/folded_point_81.py --output data/auslander-reiten-counterexample/folded-point-81.json
```
