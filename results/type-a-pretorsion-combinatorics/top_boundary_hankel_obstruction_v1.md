# Hankel obstruction for bipartite top-boundary matchings

Let `A_0=1` and let `A_r` be the Claim 70 bipartite matching count.
The table gives `Delta_m=det(A_(i+j))_(0<=i,j<m)`.

| m | Delta_m | sign |
|---:|---:|:---:|
| 1 | 1 | + |
| 2 | 2 | + |
| 3 | 13 | + |
| 4 | 294 | + |
| 5 | 21413 | + |
| 6 | 2724441 | + |
| 7 | 312858666 | + |
| 8 | -267748774128999 | - |

`Delta_8<0`, so the sequence is not a Hamburger moment sequence
of a positive measure and admits no positive Jacobi continued
fraction/height-local positive Motzkin moment model.

Command:

`bash tools/uv-run python experiments/type-a-pretorsion-combinatorics/top_boundary_hankel_obstruction.py`
