# Almost-projective presentations and finiteness: verification

Date: 2026-09-06T08:26:57+09:00
Agent: codex

The [proof](../../threads/auslander-reiten-smalo-book-problems/notes/2026-09-06-082657-almost-projective-finiteness-criterion.md)
gives an exact finite algebraic criterion for ARS P6 over algebraically
closed fields. This computation checks its presentation condition,
orbit-dimension tests and field boundary in the following explicit scopes.

## Reproduction and software

From the repository root:

```bash
uv run python tools/research_preflight.py --profile qpa
uv run python experiments/auslander-reiten-smalo-book-problems/almost_projective_finiteness.py --output data/auslander-reiten-smalo-book-problems/almost-projective-finiteness.json
```

The qpa preflight passed. Engine: Python bindings to QPA Rust,
package `qpa-rust 0.1.0`; symbolic geometry: SymPy 1.14.0 and the maintained
`lib/constructible_sets.py`. No engine revision dependency or GAP comparison
is used. The completed run was at 2026-09-06T08:22:33+09:00.

Module operations are QPA operations: Hom spaces, compositions, direct sums,
kernels, cokernels, projective covers, full submodule lattices, pullbacks,
splitting, indecomposability and isomorphism. QPA uses right modules, row
vectors, and traversal-order path products. These realize left modules over
the opposite algebra. The examples and theorem respect this convention;
no left-right invariance of P6 is assumed.

The coefficient-tensor census uses F_2. The explicit fork family uses F_3.
The symbolic calculations use QQ coefficients with geometric semantics over
C. These scopes must not be identified with one another.

## Symbolic orbit tests

For a presentation f:K->P, the program obtains bases of Hom(K,P),
End(K) and End(P) from QPA over QQ. QPA also computes all compositions
needed for the matrix L_f(u,v)=vf-fu. The polynomial geometry computes
the good presentation locus and every orbit-rank stratum in that locus.

| Algebra and selected presentation | Parameter-locus dimension | Orbit dimension | Finite orbit set |
|---|---:|---:|---|
| One arrow; simple kernel in its nonsimple projective | 1 | 1 | Yes |
| Kronecker; one simple kernel in the source projective | 2 | 1 | No |
| Local algebra with two loops and radical square zero; simple kernel | 2 | 1 | No |
| k[x]/(x^3); kernel JP in P | 2 | 2 | Yes |
| Two arrows into a vertex with a square-zero loop; common radical kernel in the sum of the two source projectives | 4 | 3 | No |

Each row has exactly the displayed nonempty rank stratum. The first and fourth
are complete positive examples because the proof's presentation-type
classification allows no other almost-projective kernel/cover pair.
The second and third give infinite-family witnesses in one presentation
stratum. The fifth supplies the parameter family discussed below.

The polynomial-multiplication tensor of dimensions (a,b,m)=(2,2,3)
has components u0*v0, u0*v1+u1*v0, u1*v1.
The constructible zero-divisor locus with u and v both nonzero has
dimension -1, meaning it is empty over C.

## Complete finite tensor censuses

For each of the Kronecker and local two-loop radical-square-zero algebras,
let X be the relevant simple and P_0 its projective, so
dim Hom(X,P_0)=2. For a,b in the four listed pairs, the program checks
every coefficient tensor of every map X^a -> P_0^b over F_2.

For each monomorphism f, it computes its cokernel C and a projective
cover of C. It constructs the pullback over **every nonzero proper
submodule** of C and tests whether its projection onto the submodule
splits. Thus the comparison is with the book definition, not with an
implementation of the same tensor formula.

| Algebra | a | b | All maps | Monomorphisms | Almost-projective maps | Nonzero proper submodules checked |
|---|---:|---:|---:|---:|---:|---:|
| Kronecker | 1 | 1 | 4 | 3 | 3 | 3 |
| Kronecker | 1 | 2 | 16 | 15 | 6 | 342 |
| Kronecker | 2 | 1 | 16 | 6 | 6 | 0 |
| Kronecker | 2 | 2 | 256 | 210 | 12 | 1866 |
| Local radical square zero | 1 | 1 | 4 | 3 | 3 | 3 |
| Local radical square zero | 1 | 2 | 16 | 15 | 6 | 432 |
| Local radical square zero | 2 | 1 | 16 | 6 | 6 | 0 |
| Local radical square zero | 2 | 2 | 256 | 210 | 12 | 2298 |
| **Total** | | | **584** | **468** | **54** | **4944** |

In every case the book definition agrees with nonsingularity of the
bilinear coefficient block over F_2. Almost-projective cokernels were
also checked to be indecomposable. The counts concern maps, not
distinct cokernel isomorphism classes.

The zero submodule is omitted because its restriction splits
tautologically. QPA's split-epimorphism predicate returns False for
this zero-target edge; the program handles the mathematical edge
explicitly instead of using that predicate there.

The twelve successful maps with a=b=m=2 in each algebra illustrate the
field restriction: a+b<=m+1 is false, but a nonsingular bilinear map
over F_2 can still exist. This does not contradict the algebraically
closed theorem.

## An eight-dimensional algebra with a parameter family

Use vertices i,j,v, arrows a:i->v and b:j->v, a loop x:v->v, and
relation x^2=0. Its projective radicals are all indecomposable:

    JP_i=P_v, JP_j=P_v, JP_v=S_v.

For each t in F_3, QPA constructs C_t with dimension vector (1,1,2),
arrow matrices a=(1,0), b=(1,t), and loop matrix
((0,1),(0,0)). It verifies:

- all three modules are almost projective;
- they are pairwise nonisomorphic;
- each projective-cover kernel is P_v;
- each endomorphism space has dimension 1;
- the four nonzero proper submodules of each satisfy the splitting test.

This adds three modules and twelve submodule checks to the tensor census.
The proof separately shows that over any field the C_t are distinct and,
over algebraically closed fields, that they and the three simples give
the entire almost-projective list for this algebra.

## Output and evidence boundary

The ignored local artifact is

`data/auslander-reiten-smalo-book-problems/almost-projective-finiteness.json`.

It stores the software versions and conventions, all five symbolic action
matrices and rank-stratum dimensions, the polynomial-multiplication check,
all 584 coefficient tensors with their outcomes, and the three fork modules'
checks. The tables above are the expected invariants if this local output
is unavailable.

The completed computation verifies precisely these finite and symbolic
scopes. The general P6 resolution comes from the proof. The program does
not implement the entire general decision algorithm, and no general
structural classification or publication-novelty claim is inferred from
the checks.
