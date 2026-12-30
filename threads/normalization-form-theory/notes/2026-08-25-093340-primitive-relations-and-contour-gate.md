# Primitive relations and the contour-annihilation gate

Date: 2026-08-25T09:33:40+09:00
Agent: codex

## Purpose

This note continues the clean minimal-ideal route from the
[foundational reduction](2026-08-25-092453-foundational-reduction.md). It
identifies the exact part of a socle-extension functional that obstructs a
semi-normed basis and proves the terminal signed-incidence calculation which
explains why a correction system of signed-graph type can have only
two-primary torsion. It does not assume that the actual presentation-change
system is signed-graphic; proving that realization is a later gate.

## Path fibres of a normed quotient

Let `Σ` be a finite base category, let `Q` be its quiver, and let
`π:kQ→kΣ` be the normed presentation supplied by the distinguished basis.
Write `Ī=ker π` and

`Rel(Σ)=Ī/(Q⁺Ī+ĪQ⁺)`.

Every path lies in one of the fibres of the evaluation map

`ev: paths(Q) → Σ∪{0}`.

The zero fibre contributes path relations. Each nonzero fibre contributes
differences of parallel paths.

A zero path is minimal when deleting either a nontrivial initial or terminal
context makes it nonzero. Two paths in the same nonzero fibre are interlaced
when one can pass from one to the other through replacements

`aub ↔ avb`,

where `u` and `v` have the same nonzero value and at least one of the contexts
`a,b` has positive length. A contour is essential when its two paths are not
interlaced.

These definitions use only the path fibres of the normed base law; they do not
import a BGRS structure or classification theorem.

## Primitive-relation spanning lemma

### Proposition 5

The minimal-relation space `Rel(Σ)` is spanned by:

1. the classes of minimal zero paths; and
2. the classes of differences `p-q` belonging to essential contours.

No independence assertion is made: there may be linear dependencies among
these spanning cells.

**Status:** `proved/agent`.

### Proof

The kernel `Ī` is spanned by the zero paths and by differences `p-q` of paths
in one nonzero fibre.

If a zero path is not minimal, it contains a shorter zero path with a
nontrivial context on at least one side. Its class therefore lies in
`Q⁺Ī+ĪQ⁺`. Repeating this reduction leaves only minimal zero paths.

If `p` and `q` are interlaced, write an interlacing sequence
`p=p₀,p₁,…,p_m=q`. Each difference `p_i-p_{i+1}` is a whiskering
`a(u-v)b` with a nontrivial context, hence belongs to `Q⁺Ī+ĪQ⁺`. Thus
`p-q` is zero in `Rel(Σ)`. If they are not interlaced, their pair is an
essential contour by definition. These two observations give the asserted
spanning set.

This lemma is deliberately weaker than the BGRS contour structure theorem. It
does not classify essential contours or state that they are disjoint.

## A socle extension and its two coordinate types

Let `A` be a one-dimensional socle extension of `kΣ` as in Proposition 4 of
the foundational reduction. Thus the extension is determined by a nonzero
functional

`λ:Rel(Σ)→k`,

and its new minimal ideal is `S=kω`.

The two spanning-cell types have different meanings.

- If `z` is a minimal zero path, its value in `A` is `λ(z)ω`. A nonzero value
  is already monomial: the path has acquired the new basis output `ω`.
- If `(p,q)` is an essential contour, its value is
  `p-q=λ(p-q)ω`. A nonzero value is genuinely nonmonomial: it is a lower
  correction to two paths which still have the same nonzero quotient output.

Thus zero-path coordinates choose the new base law, whereas contour
coordinates obstruct even a semi-normed base law.

## Contour-annihilation criterion

### Proposition 6

Assume that `λ` vanishes on every essential-contour class in the spanning set
of Proposition 5. Then the socle extension `A` has a semi-normed basis. More
precisely, choose one path `p_s` for every nonzero morphism `s` of `Σ`, and put
`b_s=p_s` in `A`. Then

`B={b_s:s≠0}∪{ω}`

is a semi-normed basis. Its associated base law agrees with `Σ` on every
product which is nonzero in `Σ`; a product which is zero in `Σ` becomes `ω`
exactly when its path has nonzero `λ`-value.

**Status:** `proved/agent`.

### Proof

If `p` and `q` have the same nonzero value in `Σ`, their difference is a
linear combination, modulo whiskered relations, of essential-contour classes.
The functional `λ` kills the whiskered subspace by construction and kills the
essential classes by hypothesis. Hence `λ(p-q)=0`, so `p` and `q` have the
same value in `A`. Therefore `b_s` is independent of the chosen path up to the
fixed choice of the quotient basis element.

The vectors `b_s`, together with `ω`, project to the distinguished basis of
`kΣ` and a basis of the kernel, so they form a basis of `A`. For composable
`b_s,b_t`, choose representing paths and concatenate them. If `st≠0` in `Σ`,
the concatenation has value `b_{st}` in `A`, because all paths in that nonzero
fibre agree. If `st=0`, its value lies in `S` and is therefore zero or a scalar
multiple of `ω`. Products involving `ω` and a radical element vanish. This is
exactly the semi-normed basis condition.

The remaining passage from semi-normed to normed is a scalar problem on the
nonzero zero-path coefficients. The campaign must solve it constructively or
prove the relevant cocycle exact; it is not discharged by this proposition.

## Consequence for the common proof

At each minimal-ideal induction step, the hard work divides into three gates:

1. **Contour gate:** use a presentation change of the quotient to move the
   projective functional into the annihilator of all essential contours.
2. **Support gate:** classify the minimal zero paths on which the residual
   functional can be nonzero; these should give ordinary ray products and the
   isolated Riedtmann folds.
3. **Scalar gate:** rescale the resulting semi-normed basis so that every
   nonzero coefficient is one.

This division is common to Aim I and Aim II. The support gate constructs the
base category `P_Y`; the contour and scalar gates construct its normed
linearization.

## Signed-incidence calculation

The next lemma is purely algebraic. It does not assert that the actual contour
gate has this form.

Let `Γ` be a finite connected signed multigraph. An ordinary edge `e` joining
`v` to `w` has a sign `σ_e∈{±1}`. A half-edge has one endpoint. Define

`δ_Γ:ℤ^V→ℤ^E`

by `(δx)_e=x_w-σ_ex_v` on an oriented ordinary edge and
`(δx)_e=x_v` on a half-edge. A signed graph is balanced when every closed walk
has sign product `+1`.

### Proposition 7

For connected `Γ`, the cokernel of `δ_Γ` is:

1. `ℤ^(|E|-|V|+1)` if there is no half-edge and `Γ` is balanced;
2. `ℤ^(|E|-|V|)⊕ℤ/2` if there is no half-edge and `Γ` is unbalanced;
3. `ℤ^(|E|-|V|)` if `Γ` has a half-edge.

In particular, signed-incidence systems have no torsion except possible
two-torsion. Their free summands are genuine cycle-holonomy obstructions and
do not disappear merely because the torsion has been computed.

**Status:** `proved/agent`.

### Proof

Choose a spanning tree. Reversing the signs at vertices is a unimodular change
of variables, so all tree edges can be made positive. Use their unit entries
as pivots. This contracts the tree and eliminates `|V|-1` vertex variables and
tree-edge coordinates.

After contraction, each remaining positive edge contributes a zero row, each
remaining negative edge contributes `2x` in the single surviving vertex
variable, and each half-edge contributes `x`. If there is neither a negative
edge nor a half-edge, the surviving column is zero and all
`|E|-|V|+1` chord coordinates are free. If there is a negative edge but no
half-edge, the nonzero entries in the surviving column have greatest common
divisor `2`, giving one `ℤ/2` and `|E|-|V|` free coordinates. A half-edge gives
a unit entry, so the column is primitive and the cokernel is free of rank
`|E|-|V|`.

Over a field, the only characteristic-dependent rank loss in such a matrix is
therefore at characteristic two. But the free cycle coordinates must still be
killed by a separate structural or associativity argument.

## Scalar normalization as a torus equation

Let `B` be a semi-normed basis with associated base category `Σ` and scalar
coefficients `c(s,t)` on its nonzero products. Introduce one variable `x_s∈k×`
for each nonidentity basis morphism. Rescaling makes the product `st=u`
normed exactly when

`x_s x_t x_u⁻¹=c(s,t)`.

Collect these equations in an integer matrix `D`: the row for `st=u` has
entries `+1,+1,-1` in the columns `s,t,u`, with the evident coincidences when
some labels agree.

### Proposition 8

Let `k` be algebraically closed, let `D` be any integer `m×n` matrix, and let
`c∈(k×)^m`. The monomial system `x^D=c` has a solution in `(k×)^n` if and
only if

`∏ c_i^{z_i}=1`

for every integral row relation `z∈ℤ^m` satisfying `zᵀD=0`.

Consequently, a semi-normed basis can be rescaled to a normed basis exactly
when every integral weight relation among its product equations has trivial
scalar holonomy. This criterion is valid in every characteristic.

**Status:** `proved/agent`.

### Proof

Necessity follows by raising the equations to the powers `z_i` and
multiplying.

For sufficiency, put `D` in Smith normal form using unimodular row and column
operations. Column operations are monomial changes of the unknowns. Row
operations multiply equations by integral powers, and transform the constants
accordingly. Every zero row in Smith form is an integral row relation, so its
transformed constant is one by hypothesis. Each nonzero diagonal equation has
the form `y^d=a` with `d≥1`; it has a solution because `k` is algebraically
closed. Thus the transformed system, and hence the original system, is
solvable.

This argument does not require `d` to be invertible in `k`. In particular,
Frobenius power equations in positive characteristic remain solvable over an
algebraically closed field. Therefore characteristic two cannot enter through
the scalar rescaling problem once all integral holonomies are known to be
trivial.

Roiter and Sergeichuk use the same exponent-matrix/weight-function mechanism
for finitely spaced modules in *Existence of a multiplicative basis for a
finitely spaced module over an aggregate*, Ukrainian Math. J. 46 (1994),
567–579; author source arXiv:0709.2455, §3, especially equations (3)–(5) in
`references/items/arxiv/0709.2455v1/source/arxiv-source.tex`. Their theorem does
not imply the present campaign target, but it independently confirms that the
right scalar obstruction is an integral weight function rather than a
characteristic-two local form.

## Exact remaining bridge

To use Proposition 7, one must prove—not assume—that after unit pivots the
presentation-change action on contour coordinates is a signed-incidence
matrix. The required realization theorem must also show:

1. every free balanced-cycle coordinate vanishes by associativity or produces
   a bounded representation-infinite witness;
2. every unbalanced component is a genuine local folded return rather than an
   artifact of the chosen relations;
3. a folded return of order greater than two produces a bounded
   representation-infinite witness; and
4. the surviving order-two component has exactly Riedtmann support.

These are the load-bearing geometric statements. Proposition 7 supplies only
their terminal linear algebra.

For the scalar gate, Proposition 8 replaces an unspecified cohomology black
box by one exact obligation: prove that every integral row relation in the
product-equation matrix has trivial holonomy. Associativity settles the
relations generated by reassociation; the remaining task is to show that all
integral relations are generated by reassociation and visibly trivial local
relations, or else yield a bounded representation-infinite witness.

## Computational opening

Proposition 5 gives a finite combinatorial input once a normed quotient is
fixed. A certified computation could enumerate reduced support graphs and
their pivot systems if a human theorem bounds the size of a minimal component
violating the signed-incidence realization. Without such a bound, enumerating
small quivers would be diagnostic rather than proof.

## Canonical implications

- Minimal zero paths and essential contours span the minimal-relation space
  of a normed base category.
- A socle-extension functional which kills all essential contours immediately
  produces a semi-normed basis.
- The common induction step separates into contour, support, and scalar gates.
- If the contour correction system is proved signed-graphic, its only torsion
  can be two-torsion; balanced holonomy remains a separate obligation.
- Scalar normalization is characteristic-independent and is equivalent to
  trivial holonomy on every integral weight relation among product equations.
