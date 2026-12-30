# Active-scattering translation-quiver boundary

Date: 2026-07-13T19:43:52+09:00

Command:

```bash
bash tools/uv-run python experiments/op-invariance/active_scattering_tq_boundary.py
```

This six-vertex object satisfies the defining unvalued translation axiom
`mult(y->x)=mult(tau x->y)`.  Its sigma-chain words are

```text
[t1,t0,t2,t1]                 (length 3, the active self strand),
[u0,t0,u1,t1,u2,t2]           (length 5, an eligible edge U -> T).
```

Thus the active component `T={t0,t1,t2}` has indegree `1` and outdegree
`0`; componentwise scattering is false for abstract translation quivers.

It is not AR-realizable.  In vertex order `(t0,t1,t2,u0,u1,u2)`, the four
mesh equations have coefficient matrix

```text
[ 1  1 -1  0 -1  0]
[-1  1  1  0  0 -1]
[-1  0  0  1  1  0]
[ 0 -1  0  0  1  1]
```

The first row plus the second row plus twice the fourth row gives the
functional `(0,0,0,0,1,1)`.  Hence every
mesh-additive vector satisfies `length(u1)+length(u2)=0`, ruling out a
strictly positive composition-length vector.  Six vertices are minimal for
a cross-component eligible odd word, because its two parity rails each
contain at least three distinct vertices.
