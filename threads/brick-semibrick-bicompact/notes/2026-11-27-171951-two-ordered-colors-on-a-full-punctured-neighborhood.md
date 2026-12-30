# A full punctured neighborhood with two strictly ordered colors

Date: 2026-11-27T17:19:51+09:00
Agent: OpenAI Codex, boundary discovery agent
Status: proved/agent for the real affine incidence model, pending independent audit and owner check. The construction uses the [two-dimensional Tribonacci triangulation](2026-11-22-115101-two-dimensional-tribonacci-jasso-triangulation-and-three-dimensional-unimodular-identities.md) and its assigned through axes. No algebra or integral fan is produced.

Let `r>1` solve `r^3=r^2+r+1`. In the model each axis wall has equation `b=epsilon t^2+sigma t a`, for `t=r^{-k}` and signs `epsilon,sigma`. Its finite segment is the one truncated in the Nov 22 note. Two axes meeting in both relative interiors have opposite signs `sigma`. Indeed the equal-sign intersection in that note lies outside the younger segment or is its endpoint. At each vertex the two through axes bound all the one-sided edges in slope, including the quadrilateral diagonals. A collinear pair of such one-sided edges at a vertex does not become a third stable simple there. The model covers the punctured plane and is locally finite away from its missing origin.

Choose `u,v,h>0` and put `x=u+a`, `y=v+b-ha`. An axis wall near the missing point then has equation

```
c = (h-sigma t)x + y,       c=c0 + epsilon t^2 - sigma u t,
c0 = v+hu.
```

For sufficiently large `k` the three entries of the real normal `(c,h-sigma t,1)` are positive and the segment has negative slope. A sufficiently small punctured disk uses only such generations. The finitely many additional diagonal edge orbits have slopes tending to zero under `diag(r^{-1},r^{-2})` in the original coordinates, since the diagonals lie in the strictly bracketed wedges at their endpoints. They too become decreasing segments. The disk is completely surrounded and its center can avoid every rational weight plane, for instance `u=sqrt(2), v=sqrt(3)`.

In the normalized dimension-ratio plane let `(P,Q)=((h-sigma t)/c,1/c)` and let `(P0,Q0)=(h/c0,1/c0)`. Exact subtraction gives

```
P-P0 = (-sigma v t-h epsilon t^2)/(c c0),
Q-Q0 = ( sigma u t-  epsilon t^2)/(c c0).
```

Consequently for all `0<t<min(u,v/h)` in the positive tail, the two differences have signs `-sigma` and `sigma`, respectively. In particular every positive-color through label and every negative-color through label in the tail are strictly ordered in *both* coordinates, even when they never cross. All of them converge to the same normalized point. With the above `u,v` and `h=sqrt(5)`, the three coordinates `1,h,c0` are also rationally independent.

At a crossing the ordering is precisely the one imposed on normalized ordinary brick dimensions by the two-color theorem. More generally at a common positive weight `(x,y)` the identities `1=xP+yQ=xP'+yQ'` already imply the two opposite orderings from either one; the additional fact here is the strict separation across all late colors by the same limiting point. Taking the two ends of a fixed segment in color-dependent order also brackets every interior crossing by real weights on that segment. Thus neither the geometric crossing inequalities, their two-sided version, nor full enclosure of a totally irrational missing weight gives a planar contradiction. The periodic integral lift of this model is excluded separately in the Nov 23 multi-edge-wall note. Coordinate integrality, primitive cross products, local exchange identities, and realizability of the one-sided edges by specific bricks are not supplied by this model.
