# Amalgamated Rickard--Schofield line-family search over GF(2)

This computation tests a scalable version of the Rickard--Schofield
non-completion example.  For `n` arms, use vertices

```text
u_0,...,u_{n-1}, v, w
```

with arrows `a_i:u_i->v`, two arrows `b,g:v->w`, and `d_i:w->u_i`.
For each arm independently choose two of the three lines
`b`, `g`, `b+g` and impose

```text
a_i L_i=0,       R_i d_i=0,       d_i a_i=0.
```

The algebra has rank `n+2`.  Simultaneously changing the basis of the
Kronecker arrow space gives the full `GL(2,2)=S_3` action on its three lines,
and arms may be permuted.  Thus there are 31 parameter orbits for three arms
and 90 for four arms; the two-arm run deliberately checks all 81 raw choices.

For every presentation, QPA enumerates all indecomposables through the stated
total-dimension bound.  The pool is augmented by all indecomposable projectives
and injectives.  Every retained vertex of the compatibility graph has a finite
indecomposable-syzygy closure, and every edge certifies both cross-Ext directions
in every positive degree.  An exact clique decision checks size `rank+1`.

| arms | rank | module bound | presentations | indecomposable occurrences | certified occurrences | edges | maximum clique |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 2 | 4 | 5 | 81 raw | 3,087 | 792 | 1,482 | 4 in every case |
| 3 | 5 | 5 | 31 orbits | 2,066 | 478 | 1,422 | 5 in every case |
| 4 | 6 | 4 | 90 orbits | 6,227 | 1,694 | 5,933 | 6 in every case |

There were no unresolved syzygy closures and no witness.  The construction
repeatedly reaches the rank but did not exceed it, so further arm scaling is
not a preferred campaign direction without a new structural ingredient.

Machine-readable scope and exact commands are in
`data/boundedness-counterexample/rickard-schofield-amalgamated-gf2.json`.
The programs are
`experiments/boundedness-counterexample/rickard-schofield/amalgamated_arms.py`
and
`experiments/boundedness-counterexample/rickard-schofield/amalgamated_parameters.py`.
