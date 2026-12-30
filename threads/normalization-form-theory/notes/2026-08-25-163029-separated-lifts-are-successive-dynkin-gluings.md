# Separated lifts are successive Dynkin gluings

Date: 2026-08-25T16:30:29+09:00
Agent: codex

## Purpose

Claim 11 clears every higher correction internal to one indecomposable Dynkin
carrier. This note completes the separated assembly step. After a quotient
carrier is decomposed into nonisomorphic indecomposable blocks, its next-layer
lifts form an ordinary quiver representation problem:

- vertices are the quotient blocks;
- arrow spaces are residual off-diagonal correction lines;
- self-arrow spaces vanish by claim 11; and
- the functor from actual lifts to quiver representations has nilpotent
  kernel.

Finite constrainedness forces this residual quiver to be Dynkin. Repeating
the construction through the finite radical filtration expresses every
individual separated lift as successive Dynkin gluings. This closes the
objectwise orbit problem. It does not yet prove that the gauges for all action
columns can be selected simultaneously as one composition-compatible basis.

## One lifting step

Work at a radical-trivial step

`0→T→N→Q→0`                                       `(91.1)`

inside the finitely constrained tower of claim 7. Fix pairwise nonisomorphic
admissible indecomposable quotient carriers

`Z₁,…,Z_r`.

Each `Z_i` is assumed to arise from the separated correction matrix problem,
so its semisimple residue is an indecomposable Dynkin representation. Choose
one graph lift of each `Z_i` to `(91.1)`. For a multiplicity vector
`m=(m₁,…,m_r)`, put

`Z_m=⊕ᵢZ_i^{m_i}`.

All graph lifts over `Z_m` form an affine space `H_m`. Its automorphism group
acts by the graph-fiber formula of Proposition 61. Let `J_m` be the kernel of
the residue map

`End_Q(Z_m)→∏ᵢM_{m_i}(k)`.                         `(91.2)`

It is nilpotent. Its affine translation image is a linear subspace of `H_m`.
The quotient by those translations decomposes naturally as

`H_m/c_s(J_m) ≅ ⊕_{i,j} Mat_{m_j×m_i}(E_{ij})`,    `(91.3)`

where `E_{ij}` is the residual correction space from one copy of `Z_i` to
one copy of `Z_j`. The semisimple group `∏ᵢGL_{m_i}(k)` acts on `(91.3)` by
the usual simultaneous base changes.

### Lemma 91.1 — Residual endpoint spaces

For every `i`, `E_{ii}=0`. For `i≠j`, `dim_kE_{ij}≤1`.

**Status:** `proved/agent`.

### Proof

For `i=j`, claim 11 says that the translation map from the nilpotent kernel
of `End_Q(Z_i)` onto the full graph-parameter space is surjective. Taking
matrix copies tensors this surjection with `Mat_{m_i}(k)`, so no residual
self-block remains. Hence `E_{ii}=0`.

For `i≠j`, fix one copy of each block and vary one residual correction
`h∈E_{ij}`. The two independent residue scalars act by nonzero scalar
multiplication on `h`; all radical endomorphisms have already been quotiented
as translations. Thus the isomorphism set of this family is

`{0}⊔ℙ(E_{ij})`.

If `dim E_{ij}≥2`, this gives infinitely many fixed-size isomorphism classes
over the infinite field `k`, contradicting finite constrainedness. ∎

## The residual quiver

Define a quiver `Δ` with vertices `1,…,r` and one arrow `i→j` when
`E_{ij}≠0`. Lemma 91.1 says that it has no loops and no multiple arrows in
one direction. Formula `(91.3)` identifies the semisimple orbit problem for
all multiplicities with `rep_kΔ`.

### Proposition 91 — Successive Dynkin-gluing theorem

Every connected component of `Δ` is a Dynkin quiver. The residue functor from
the category of actual admissible lifts over `add{Z₁,…,Z_r}` to `rep_kΔ` is
full and dense with nilpotent kernel; hence it preserves and reflects
isomorphism and indecomposability.

Consequently every separated relative lift is obtained, through the finite
radical tower, by successively gluing previously constructed indecomposable
blocks according to indecomposable representations of Dynkin quivers. No
separated self-return or continuous objectwise orbit parameter survives.

**Status:** `proved/agent`, using the independently audited Gabriel theorem.

### Proof

The quotient `(91.3)` sends an actual lift to its residual matrices. Every
matrix tuple lifts by choosing representatives in the correction spaces, so
the functor is dense. A morphism of residual matrix tuples lifts to scalar
identity matrices on the quotient blocks; the remaining discrepancy belongs
to the translation image which was divided out in `(91.3)`. Adjusting by an
element of `J_m` gives an actual lift. Thus the functor is full.

Its kernel consists of morphisms whose semisimple block matrices vanish.
Their quotient-carrier components lie in the nilpotent ideals `J_m`, and the
graph-lift kernel is radical by the separated graph realization of claim 8.
The total kernel is therefore nilpotent. Idempotents and units are detected,
so isomorphism and indecomposability are preserved and reflected.

The actual lift category is a full subquotient of the original finitely
constrained category and hence has finite type. Density and reflection imply
that `rep_kΔ` has finite type. Bernstein–Gelfand–Ponomarev's theorem forces
every connected component of `Δ` to be Dynkin.

For the final assertion, start at the quotient `K` and move upward through
the finite tower of claim 7. At each step decompose the current quotient
carrier into pairwise nonisomorphic indecomposable blocks and apply the
preceding construction. Claim 11 removes all internal higher corrections;
Proposition 91 describes every off-diagonal gluing by a Dynkin
representation. The resulting indecomposable gluings become the vertices at
the next step. Nilpotence makes the iteration finite. Since no residual
self-arrow occurs and every residual quiver is a tree, no separated return or
cycle parameter survives in the isomorphism problem for one carrier. ∎

## What remains outside the theorem

The separated hypothesis is load-bearing. When a target repeats a source
object, the graph-realization kernel may contain a semisimple matrix block and
need not be nilpotent. A single repeated line still clears by Proposition 81,
but two coupled uses of the same isotypic block can identify the two endpoint
scalings. That is precisely the mechanism not represented by the loop-free
quiver `Δ`.

For the objectwise carrier classification, the only remaining local statement
is the following repeated-isotypic assertion:

> every primitive nonnilpotent-kernel return is equivalent to the loop-square
> block of claim 10.

There is still a separate global coherence step. Proposition 91 chooses a
normal form for each carrier up to isomorphism. A normed multiplicative basis
requires the choices for all quotient action columns, correction blocks, and
compositions to come from one set of morphism representatives. The remaining
nonfolded theorem must show that the transition gauges between the finitely
many Dynkin normal forms form a coboundary. Proposition 91 proves that any
failure is a coherence cocycle, not an unidentified local matrix orbit or an
unbounded matroid circuit.

## Canonical implications

- The separated objectwise orbit problem is closed by a recursive
  matrix-reduction theorem.
- Each radical step is an ordinary Dynkin gluing problem with nilpotent error
  kernel.
- Separated cycles, bands, and continuous objectwise parameters cannot occur.
- The remaining nonfolded issue is simultaneous coherence of the Dynkin
  gauges; the remaining local orbit issue is repeated isotypic return, whose
  first nontrivial candidate is the loop square.
