# Two-term mutations and the global-dimension boundary

Date: 2026-09-09T21:35:00+09:00
Agent: /root
Evidence: verified-computationally over GF(5), at the finite scopes below

This continues FDA23-045 under the eligible-union mandate. The exact
complex-field bounded-spread question remains unresolved. The new
calculation follows genuine tilting complexes beyond the earlier
module-only diagnostic; it does not narrow the target.

## The missing moves

Sefi Ladkani, *Perverse equivalences, BB-tilting, mutations and applications*,
arXiv:1001.4765v1, `arxiv-source.tex`, lines 294–309, describes the incoming-arrow
map f:P_i→Q as a minimal left approximation by the other projectives.
His Corollary `c:TLkerf`, lines 454–477, says that the resulting two-term
mutation is tilting exactly when ker f is a sum of copies of S_i. It is
isomorphic to a tilting module exactly when that kernel is zero. The
loop-free-vertex hypothesis is retained. His preliminaries, lines 249–267,
allow an arbitrary field and use right modules with traversal-order paths,
so the criterion directly covers the present GF(5) calculation. The later
algebraically closed convention for Section 3 is not needed for this
Section 2 criterion.

Testing this kernel condition at the 851 path-labelled nodes of the
[earlier diagnostic](2026-09-09-211054-derived-global-dimension-mutation-diagnostic.md)
found 162 additional left or dual complex moves at 138 nodes. This new
check, rather than a repeat for identical bytes, justified revisiting that
finite traversal. The map need not be injective for these extra moves.

## Computing the endomorphism ring

A two-term complex U→V is a representation of A tensor k(0→1).
Morphisms of such representations are precisely chain maps. For h:V→U,
the null-homotopic endomorphism has components d followed by h and h
followed by d. Their image is an ideal in the chain endomorphism ring.
Quotienting gives End_K(U→V), and for projective terms it also gives the
derived-category endomorphism ring. This reduction is elementary; it is
not a new resolution of a pool question.

The [shared QPA module](../../../lib/two_term_complexes_qpa.py) implements
this reduction. QPA constructs the tensor algebra and module, computes
Hom spaces and chain endomorphisms, reduces the null-homotopy image to a
basis, and forms the ideal quotient. Host code only assembles the vertex
blocks. Multiplication retains QPA's row order until taking the opposite
for the usual endomorphism-ring convention.

The incoming-arrow map now uses QPA's projective-map constructor directly.
A first exploratory run was explicitly terminated in the generic
minimal-approximation routine after 15 outputs; it was not mistaken for
a finished search. The replacement uses the exact standard approximation,
so it changes the cost rather than the selected mathematical moves.

## Finite results

The seed conventions are those of the earlier note. From seed 14, the
first left module tilt at zero-based vertex 1 has dimension 13 and global
dimension 5. The subsequent dual complex mutation at vertex 2 has kernel
vector (0,0,1). Its chain endomorphism ring has dimension 24, its
null-homotopy ideal has dimension 3, and its homotopy endomorphism ring
has dimension 21 and global dimension 5.

Two further diagnostics were made:

- All left and dual two-term moves through depth three from seed 27:
  25 path-labelled nodes, with global dimensions 4 and 5 and algebra
  dimensions at most 17. This finite traversal completed.
- A width-six, depth-seven heuristic beam from seed 14, prioritizing
  larger global dimension and then larger algebra dimension: 49 outputs
  completed before an explicit cost-based stop. Nineteen outputs have
  global dimension 5 and thirty have global dimension 4; algebra dimension
  reached 143. The beam also prunes by the ordered Cartan matrix, dimension,
  and global dimension. That is a heuristic signature, not an isomorphism
  certificate. This run is incomplete even within the requested beam.

The growth in algebra dimension has not produced growth beyond global
dimension five. It gives no upper bound over a whole derived class.
The next worthwhile step would require a mathematical mechanism for
unbounded homological length or a materially different seed/target;
merely extending the same dimension-growing beam has diminishing value.

## Reproduction and validation

Engine: qpa-rust 0.1.0 through its Python binding; field GF(5); right modules;
traversal-order path products. The session's qpa preflight passed.
Ten targeted tests passed:
contractible disks, zero differentials, stalk complexes and a nonzero
null-homotopy ideal over GF(2) and GF(5), plus the projective-map row
convention and the no-incoming-arrow case. Three ordinary-tilt comparisons
agreed on endomorphism-algebra dimension and global dimension. The promoted
probe reproduced its first five beam outputs, including the new dimension-21
complex mutation. No larger traversal was repeated merely for matching bytes.

Original scratch commands were `uv run python` followed by the following
paths under `.research-scratch/fd-atlas-problem-resolution/2026-09-09-complex-gates/`:
`probe.py`, `fast_paths.py`, and `seed27.py`.
The [durable probe](../../../experiments/fd-atlas-problem-resolution/probe_two_term_mutations.py)
contains reproduction commands for each finite scope in its docstring.
The 49-output beam-prefix command is explicitly bounded; the original
stop was operational, not a proof that all other branches had ended.

Saved files under `data/fd-atlas-problem-resolution/two-term-mutations/`:
`gates.jsonl`, `beam-prefix.jsonl`, `seed27-depth-three.jsonl`, and `summary.json`.

## Canonical implications

FDA23-045 remains open. The new tests close neither its unrestricted
complex-field scope nor a whole GF(5) derived class. There is no new
numbered allocation or campaign resolution. The campaign goal remains
active, with its free-pivot mandate and all parallel-pool exclusions.
