# Durable claims: Multiplicative bases of dg algebras

## Catalog

### 1. Single-output differentials fail in finite-window examples

Status: proved/agent

Statement: Over every field, neither of the following finite-dimensional
nonpositive dg algebras admits a homogeneous multiplicative basis containing
primitive identities and respecting their corners, for which each basis
element has differential zero or a scalar multiple of a single basis vector:
(i) the eleven-dimensional path algebra of the degree-zero diamond
0→1→3, 0→2→3 with one degree-minus-one arrow h:0→3 whose differential is
the sum of the two length-two paths; (ii) R=k⟨x,h⟩/(all length-three words),
with |x|=0, |h|=-1 and ∂h=x, ∂x=0. In (i), ∂rad⊆rad² and the algebra is
quasi-isomorphic to the representation-finite nine-dimensional
commutative-square algebra, with eleven indecomposable modules. In (ii),
R is seven-dimensional and quasi-isomorphic to k, so C_d(R) has exactly d
indecomposables for every d≥1. Radical adaptation is unnecessary for both
nonexistence assertions. Neither example refutes existence on some finite
quasi-isomorphic dg model.

Evidence:

- [Explicit witnesses and all-bases proofs](notes/2026-11-04-220011-differential-compatibility-counterexamples.md), Sections 1–2.

Dependencies: none; the representation-finiteness assertions have explicit
proofs in the evidence.

### 2. Unsigned differential sums fail outside characteristic two

Status: proved/agent

Statement: For the seven-dimensional dg algebra R of Claim 1, a homogeneous
normed multiplicative basis whose differential coefficients all belong to
{0,1} exists if and only if char k=2. In every characteristic R has a
homogeneous normed multiplicative basis whose differential coefficients
belong to {0,1,-1}. Products of basis vectors remain unsigned. These are
properties of this dg presentation, not obstructions to the zero-differential
model k in its quasi-isomorphism class.

Evidence:

- [Radical-layer obstruction and signed word basis](notes/2026-11-04-220011-differential-compatibility-counterexamples.md), Sections 2–3.

Dependencies: 1 for the ambient finite-window setting.

### 3. Finite windows do not force a basis of the given dg algebra

Status: proved/agent

Statement: Over every field of characteristic different from two, there is
a thirteen-dimensional connected local nonpositive dg algebra A₁, with
chain degrees -2,-1,0, radical cube zero and differential-stable radical,
which is quasi-isomorphic to k but has no homogeneous unsigned
multiplicative basis. Over every field of characteristic zero, a
thirteen-dimensional scalar-twisted example A₂ has all the same properties
and has no homogeneous basis with products zero or signed basis vectors.
Neither nonexistence assertion requires radical adaptation or any condition
on the differential relative to the basis. Each example has exactly d
indecomposables in C_d for every d≥1; for d=3 its chain algebra is itself
concentrated in [1-d,0]. These examples have a nonzero linear differential
on the radical modulo its square.

Evidence:

- [Truncated Koszul algebras and the bilinear-form obstruction](notes/2026-11-04-222431-fixed-algebra-obstruction-without-differential-conditions.md).

Dependencies: none; explicit constructions and proofs in the evidence.

### 4. A decomposable differential still allows multiplication obstructions

Status: proved/agent

Statement: Over every field a fourteen-dimensional local dg algebra in
chain degrees −2,−1,0 with ∂J⊆J² is quasi-isomorphic to k[x]/(x²)
and has d(d+3)/2 indecomposable types in C_d for every d≥1. It has
no homogeneous basis with each product zero or a scalar multiple of
one basis element, even without requiring the unit. The same obstruction
for bases respecting primitive corners occurs on a five-vertex directed
dg algebra with every window finite, and on a dg algebra concentrated
in degrees −1,0 with C₂ finite. Both also satisfy ∂J⊆J².

Evidence: [Three-line and four-line obstructions](notes/2026-12-31-204638-no-multiplicative-basis-even-without-linear-differential-terms.md) (constructing agent, no independent audit or owner check).

Dependencies: none. The needed truncation argument is included.
