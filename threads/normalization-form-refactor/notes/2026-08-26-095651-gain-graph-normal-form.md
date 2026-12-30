# Gain graphs separate ordinary correction cycles from power blocks

Date: 2026-08-26T09:56:51+09:00
Agent: codex
Status: proved/agent

## Correction of the previous model

The signed incidence theorem in the earlier note is correct as an integral
graph theorem, but its proposed representation-theoretic application was too
restrictive.  Two distinct occurrences of correction ports need not enter a
contour with coefficients `+1` and `-1`; their contextual coefficients are
arbitrary nonzero elements of the ground field.  The ordinary correction
matrix is therefore a **gain incidence matrix**, not canonically a signed
incidence matrix.

This note gives the correct normal form.  It also separates two mechanisms
which the signed model had conflated:

1. an ordinary circuit of distinct ports has a multiplicative holonomy; and
2. a corner power repeats one port, whose derivative carries the integer
   multiplicity of that power.

Only the second mechanism can intrinsically produce the coefficient `2`.

## 1. Gain incidence matrices

Let `k` be a field and let `Γ=(V,E)` be a finite connected directed
multigraph.  Loops and parallel edges are allowed.  Give each edge `e` a gain

```text
g_e∈k×.
```

Define

```text
d_Γ:k^V→k^E,
(d_Γx)_e=x_{h(e)}−g_e x_{t(e)}.                         (1.1)
```

For an oriented closed walk, use `g_e` when traversing `e` forward and
`g_e⁻¹` when traversing it backward.  Its **holonomy** is the product of these
gains.  Call the gain graph balanced when every closed walk has holonomy one.
Put

```text
c=|E|−|V|+1.
```

### Proposition 1

The cokernel dimension of (1.1) is

```text
dim_k coker d_Γ = c       if Γ is balanced,
dim_k coker d_Γ = c−1     if Γ is unbalanced.             (1.2)
```

Equivalently, after invertible row and column operations, `d_Γ` has
`|V|−1` unit pivots in the balanced case and `|V|` unit pivots in the
unbalanced case.

#### Proof

Choose a spanning tree `T` and a root.  Rescale the vertex coordinates
recursively away from the root, and rescale the tree rows, so that every tree
row becomes

```text
x_v−x_parent(v).
```

Eliminating these `|V|−1` unit pivots identifies all remaining vertex
coordinates with one coordinate `x`.  Each of the `c` chord rows is then

```text
(1−h_e)x,                                                (1.3)
```

where `h_e` is the holonomy of its fundamental cycle.  All these rows vanish
exactly when every fundamental cycle, hence every closed walk, has holonomy
one.  This is the balanced case and leaves `c` free codomain coordinates.

If the graph is unbalanced, at least one coefficient `1−h_e` is nonzero and
is therefore a unit in `k`.  Use that row as one more pivot and clear the
other chord rows.  Exactly `c−1` free codomain coordinates remain.  This
proves (1.2). ∎

### Corollary 2

A connected ordinary gain-incidence component has zero cokernel exactly in
one of the following cases:

1. it is a tree; or
2. it is a unicycle with nontrivial holonomy.

Thus an unbalanced ordinary unicycle is not a characteristic residue: its
last coefficient is a nonzero field element and hence a unit.  The only
ordinary obstruction is a balanced circuit, which contributes a free
coordinate over every field.

## 2. Repeated power blocks

The gain graph records distinct port occurrences.  If one corner parameter is
repeated `q` times in a power, the linearization is different.  For a local
parameter `r` and a correction `r↦r+t r²`, one has, modulo the next two
radical layers,

```text
(r+t r²)^q = r^q + q t r^(q+1).                       (2.1)
```

Indeed, the degree-`q+1` terms are obtained by choosing the correction in
exactly one of the `q` factors, and all `q` choices give the same corner
power.  Higher choices have degree at least `q+2`.

After normalizing any nonzero contextual coefficient, the diagonal block is
therefore multiplication by the image of the integer `q` in `k`.  This is a
power block, not an ordinary gain-cycle block.  In particular, the
order-two fold has the intrinsic derivative

```text
t↦2t.                                                   (2.2)
```

The representation-theoretic carrier theorem must prove separately that a
support-minimal repeated-power obstruction has `q=2`; excluding `q≥3` is
exactly where finite representation type enters.

## 3. Correct carrier target

At the associated-graded level the required structural statement is now:

```text
ordinary distinct-port component
  ⇒ gain-incidence component
  ⇒ every balanced circuit is impossible;

repeated-port component
  ⇒ one corner-power track
  ⇒ its exponent is two and its seam is the isolated critical fold.
```

Once this is known, tree components and unbalanced unicycles give ordinary
unit pivots.  The sole nonunit block is the repeated square, and Claim 2
performs the filtered nonlinear elimination.  This formulation does not need
an unjustified reduction of contextual gains to signs.

## Canonical implications

- Supersede the proposed signed-graph application in Claim 5 and the ledger;
  retain the earlier integral theorem only as a correct standalone lemma.
- The ordinary structural gap is precisely exclusion of balanced gain
  circuits, not exclusion of every circuit.
- The coefficient `2` must be derived from a repeated square and not from a
  signed ordinary unicycle.
