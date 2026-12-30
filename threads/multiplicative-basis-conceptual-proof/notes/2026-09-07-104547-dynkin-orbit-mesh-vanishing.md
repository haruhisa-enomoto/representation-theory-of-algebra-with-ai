Date: 2026-09-07T10:45:47+09:00
Agent: Codex

# Positive mesh vanishing with diagram symmetries

Status: proved/agent, with the type-E7/E8 literature inputs retained from the pure translation proof

The diagram twists can be handled by elementary path calculations. In
particular, no generalized-preprojective cohomology table is needed for
the folded cases. This note also replaces the earlier ordinary type-A,
type-D and type-E6 cohomology inputs by hand arguments. It does not prove
that the periodic part of every representation-finite module category
has one of the presentations below.

## 1. Exact orbit models and theorem

Fix an algebraically closed field `k` with `char k≠2`. Consider either of
the following finite stable translation quivers, with scalar mesh
relations whose coefficients are all nonzero.

**Tree models.** Let `Δ` be a simply-laced Dynkin tree and let `ρ` be a
graph automorphism fixing a vertex. Choose a fixed root and orient edges
away from it. The automorphism acts on the repetition quiver without
changing the integer coordinate. For `s≥1`, put

```text
Q(Δ,s,ρ) = ℤΔ / 〈τ^s ρ〉.
```

This includes every pure translation quotient, the reflection of odd
type A, the interchange of the two short arms of type D, every permutation
of the three arms of D4, and the reflection of E6. In the nontrivial
cases the root is the central or branching vertex.

**Odd loop-fold models.** For `n≥1` and odd `r≥1`, take vertices
`(i,j)`, `1≤i≤n`, `j∈ℤ/r`. There are arrows

```text
ε_j : (1,j) → (1,j+1),
a_(i,j) : (i,j) → (i+1,j),
b_(i,j) : (i+1,j) → (i,j+2)       (1≤i<n),
τ(i,j) = (i,j−2).
```

At vertex `(1,j)` the mesh is the sum of
`ε_(j−2)ε_(j−1)` and `a_(1,j−2)b_(1,j−2)`; omit the latter if `n=1`.
The other meshes are the usual sums of the two incident return paths,
or the sole return path at the far endpoint. These give explicit
presentations of the odd folds of the even type-A repetition quiver.
The theorem uses these presentations, not a classification of all
possible orbit actions.

Let `C` be the mesh category of one of these models. Assume every nonempty
object-deletion quotient of `C` has a brick. Then all its mesh derivatives
`D_m`, from arrow corrections of length `m` to mesh values of length
`m+1`, are surjective for `m≥2`.

For the models other than type E, no brick hypothesis is needed. For
type E6 it is used only to exclude specific small periods. Type E7/E8
uses the [pure translation theorem](2026-09-07-102132-pure-translation-mesh-normalization.md).

By the [module-quotient lemma](2026-09-07-102021-module-quotients-have-bricks.md),
the brick hypothesis holds if `C` is an object-deletion quotient of a
representation-finite module category. Composition is left to right.

## 2. Scalar rescaling survives the diagram twists

For a tree model, the quotient of the rooted tree by `ρ` is again a
rooted tree. For a vertex orbit `v`, put `N_v=s·|v|`, the length of its
translation cycle. If an edge orbit joins a parent orbit `u` to a child
orbit `v`, then `N_u` divides `N_v`: the stabilizer of a child fixes its
parent. Label the arrows over this edge orbit by `j∈ℤ/N_v`:

```text
a_j : (u, j mod N_u) → (v,j),
b_j : (v,j) → (u, j+1 mod N_u).
```

Compatible choices of these labels are possible recursively from the
root. Let `ν_(v,j)` rescale a whole mesh, and let `μ` rescale arrows.
Exactly as in the pure translation proof, the prescribed nonzero
coefficient ratios give equations

```text
μ_(a,j) μ_(b,j−1) = t_(v,j) ν_(v,j),
μ_(a,j−1) μ_(b,j−1) = t_(u,j) ν_(u,j mod N_u).
```

The parent-side `t_(u,j)` is indexed by the particular incidence: several
child indices may meet the same parent mesh. The recurrence for `μ_a`
closes precisely when

```text
Π_j ν_(v,j) = c_(u,v) (Π_j ν_(u,j))^(N_v/N_u),
```

where `c_(u,v)` is a prescribed nonzero product of coefficient ratios.
Choose the root product freely, and assign child products down the tree.
Realize each product by choosing one factor and setting the others to
one. The recurrence then gives all arrow scalings, edge orbit by edge
orbit. No root extraction or averaging is required. Thus every supplied
scalar polarization is equivalent to the signed preprojective one.

For an odd loop-fold model, first set all loop arrow scalings to one
and choose the root mesh scalings to normalize the coefficients of
`ε_(j−2)ε_(j−1)`. On an arm edge the analogous recurrence now advances
`j` by two. Since `r` is odd it visits all residues. Its product
condition assigns the next vertex's mesh-scaling product, and the same
root-to-end recursion normalizes all remaining coefficients to the mesh
sums of Section 1. All these rescalings induce invertible changes in
the correction map.

## 3. The twisted trace controlling a tree model

Let `P=Π(Δ)` be the signed preprojective algebra. If `θ` is an
orientation-preserving automorphism, define `T_θ(P)` to be

```text
(⊕_x P(x,θx)) / span{ uv − v θ(u) },
```

where `u:x→y` and `v:y→θx` are composable paths. It inherits path
degree. For `θ=id` this is the usual trace quotient, restricted to the
diagonal paths; the off-diagonal paths in ordinary `HH_0` are already
commutators. In `T_θ`, a path and its `θ`-image have the same class.

For a tree model and a defect length `d≥3`, there are no defect paths
unless

```text
d is even,       s | (d/2−1).
```

In a permitted degree set `l=(1−d/2)/s` and `θ=ρ^l`. There is a
surjection

```text
T_θ(P)_d → coker D_(d−1)(C).
```

Here is a path-level verification, including the sheet identifications.
Lift a row path starting at `τ(x,j)`. Its endpoint is
`(ρ^l x,j−sl)` for some integer `l`. Both underlying vertices have the
same distance from the fixed root. Forward and reverse steps therefore
occur equally often, and its height is `d/2=1−sl`. This gives the
congruence and the indicated twisted endpoint.

In the signed meshes, an arrow correction identifies `w a` with
`(τa)w` as row paths in the orbit quiver. Iterating this rotation `d`
times identifies a row path with its translate by `τ`. Consequently
the class of a lifted row is independent of its integer sheet. The deck
identification `τ^sρ` also makes it independent of simultaneously applying
`ρ` to its underlying vertices and arrows.

For an initial arrow `u`, correcting its mesh mate by the complementary
path `v` identifies `uv` with `v(τ⁻¹u)` downstairs. The latter arrow
lifts after `v` as the height-shifted copy of `θ(u)`. Thus the cut is
precisely `uv=vθ(u)` upstairs, and iterating gives the cut for longer
`u`. Mesh insertions lift term by term because their endpoints and heights
agree. Thus sending a twisted path to any of its row lifts is
well-defined and onto. More explicitly the map factors through the
coinvariants for the residual `ρ`-action on `T_θ`, but neither that
description nor exactness of coinvariants is needed below. No average
over an automorphism group is taken.

## 4. Reduction to return paths at the center

For a star-shaped tree with center `o` and linear arms of lengths
`L_1,…,L_t`, let `x_i` be the length-two return along arm `i`.
The corner at `o` is generated by these returns, with relations

```text
Σ_i x_i=0,       x_i^(L_i+1)=0.
```

Only the resulting surjection from this presented algebra onto the
corner is required. To see it, use the mesh at an interior arm vertex
to replace a backtrack toward the far endpoint by a backtrack toward
the root. Repeatedly replacing a peak of depth at least two decreases
the sum of depths in a path. At the root this expresses every return
as a product of the `x_i`. Moving a power down its arm instead gives
the displayed nilpotence at the endpoint.

The same reduction shows that the positive part of `T_θ(P)` is spanned
by center returns when `θ` permutes arms. A path between different arms
passes through the center. A positive closed path in a fixed arm can
be moved toward the center by the peak reduction. Once the path meets
the center, the twisted cyclic relation moves its base to the center.

If an arm is fixed pointwise by `θ`, then

```text
[x_i^q]=0 in T_θ(P),       q≥1.
```

Indeed, along that arm twisted rotation is ordinary rotation.
`[(ab)^q]=[(ba)^q]` transports the return power to the next vertex,
where the interior mesh transports it further. At the endpoint it is
zero. This operation introduces no factor `q`.

## 5. Type A and type D

For ordinary traces in type A, choose an endpoint as root. Its sole
return is zero by its mesh. Section 4 then kills every positive trace
class, over every field.

For the reflection of `A_(2n−1)`, the center has two equal arms and its
corner is generated by one return `x`, with the other equal to `−x`.
The reflection sends `x` to `−x`. Twisted cyclicity gives
`[x^q]=[x^(q−1)ρ(x)]=−[x^q]`, so all positive classes vanish when
2 is invertible.

For type D, write `x,y` for the short-arm returns and `z` for the
long-arm return. Then `x²=y²=0` and `z=−x−y`; center words are spanned
by alternating words in `x,y`.

For ordinary traces, an odd alternating word of length at least three
rotates to a word containing `x²` or `y²` and is zero. Length-one
classes vanish along their arms. The two even alternating words of
length `2q` have the same ordinary cyclic class. Their sum is `z^(2q)`,
whose trace vanishes along the long arm. Thus twice either class is
zero, proving ordinary positive vanishing away from two.

For the interchange `ρ(x)=y`, `ρ(y)=x`, an even alternating word
twisted-rotates to a word with a square and is zero. The two odd
alternating words of a given length have equal class because `ρ` acts
trivially on its own twisted trace. Their sum, up to a sign, is the
corresponding power of `z`. Its class is zero along the fixed long arm.
Again invertibility of two proves vanishing in every positive degree.

For a three-cycle of the arms of D4, all three returns have square zero
and sum zero. Its corner is spanned by `1,x,y,xy`, with `yx=−xy` and
all words of length three zero. If `ρ(x)=y`, `ρ(y)=z`, `ρ(z)=x`, then
`[xy]=[yρ(x)]=[y²]=0` in `T_ρ`. In `T_(ρ²)`, the class `[yx]`
similarly equals `[xρ²(y)]=[x²]=0`. The only possible positive classes
are therefore the returns of path length two, which are below the
defect lengths `d≥3` under consideration. This also handles
characteristic three without dividing by the order of the symmetry.

Together with Section 3, these arguments prove the required positive
mesh vanishing for all tree models of types A and D.

## 6. A hand calculation for E6

The three arm lengths are `1,2,2`. Write `x` for the short-arm return
and `y,z` for the other two, so

```text
x+y+z=0,       x²=y³=z³=0.
```

Put `v=y−z=x+2y`. The reflection fixes `x` and negates `v`. In the
algebra generated by these returns, the displayed relations imply

```text
x²=0,
v³=−xvx,
v²x+vxv+xv²=0.                                      (∗)
```

They follow by adding and subtracting the two cubic relations, using
that two is invertible. They give the following spanning sets, where
word degree is half the path length:

| Word degree | Spanning words |
| --- | --- |
| 1 | `x,v` |
| 2 | `xv,vx,v²` |
| 3 | `xvx,xv²,vxv` |
| 4 | `A=xvxv`, `B=vxv²` |
| 5 | `D=xvxv²` |
| ≥6 | zero |

For completeness, the identities proving closure of the spanning list
under right multiplication are

```text
xv²x=−A,       vxvx=A,       xv³=v³x=0,
Ax=0,          Av=D,         Bx=−D,       Bv=0,
Dx=Dv=0.
```

The first line follows from `(∗)` multiplied on the left or right by
`x`. Next `Ax=x(vxvx)=xA=0`, `Bx=−vA=−D`, and `Bv=vxv³=0`.
Finally `Dv=xvxv³=0`, while
`Dx=xv(v²x)=−xv²xv−xvxv²=D−D=0`.
No independence or exact dimension assertion is needed.

**Reflection-twisted traces.** A word with an odd number of `v` factors
has zero class, since reflection negates it. The class of `x` vanishes
along the fixed short arm. Twisted rotation kills `[v²]` by a factor
two. In degree three, applying the twisted trace to the last relation
in `(∗)` gives

```text
0 = [xv²] − [xv²] + [xv²] = [xv²].
```

It also kills `[vxv]`. In degree four,
`[A]=[(xv)(xv)]=[(xv)ρ(xv)]=−[A]`. Every other word on the spanning
list has already vanished. Thus `T_ρ(P)` has no positive classes.

**Ordinary traces.** All arm powers have zero ordinary trace. In
degree two, the equalities `[y²]=[z²]=0`, expanded using
`2y=v−x` and `2z=−v−x`, imply `[xv]=[vx]=[v²]=0`.
In degree three, `[xvx]=0`, the other two spanning words have equal
class, and `(∗)` gives `3[xv²]=0`. In degree four,
`[A]=−[xv²x]=0` and `[B]=[xv³]=0`. In degree five ordinary rotation
and `Bx=−D` give `[D]=−[D]`, so it is zero. Consequently

```text
T_id(P)_d=0 for d>0 except possibly d=6 in characteristic 3;
T_id(P)_6 is spanned by [xv²] and annihilated by 3.
```

This upper bound is enough; no assertion of nonvanishing is needed.

For a pure translation E6 model the only possible exceptional periods
are `s=1,2`. Deleting the outer vertices of the two long arms gives
the pure D4 quotient of the same period. The earlier pure translation
proof, Section 5, gives a nonzero length-four radical endomorphism at
every vertex of either quotient, contradicting the brick hypothesis.

For the reflection model, a defect of length six has
`l=−2/s`. If `s=2`, its twist is nontrivial and the reflection-twisted
calculation applies. Only `s=1`, `l=−2` can still contribute an ordinary
trace. Delete the two outer vertices to obtain the D4 model with one
branch interchange and `s=1`. Its degree-four D4 socle returns lift to
endomorphisms at every vertex: their height is two and
`(τρ)²=τ²`. The fixed-starting-sheet homogeneous path spaces are the
corresponding D4 path spaces, so these returns remain nonzero. Hence this
quotient too has no brick. This excludes the last exceptional model.

## 7. The odd loop folds

Use the normalized meshes of Section 1. Forgetting `j` gives a line
with a loop at its near endpoint. A closed walk has equal numbers of
`a` and `b` arrows, so its sheet displacement is exactly its path
length: each `b` contributes two and each loop contributes one.
Therefore a row path of length `d` exists only if `d≡2 (mod r)`.

In the cokernel of the mesh derivative, arrow corrections give cyclic
rotation of row paths, with the coefficient sign specified by the two
mesh occurrences. Peak reduction along the arm works term by term in
every sheet. Thus any positive row class can be represented at the
loop endpoint. Its arm excursions reduce to powers of the first return,
and the root mesh replaces that return by `−ε²`. Consequently the
degree-`d` cokernel is spanned by the classes `e_j` of the lifted words
`ε^d` starting at sheet `j` (some or all may already be zero).

If `d≡2 (mod r)`, the word `ε^(d−1)` is parallel to a loop arrow.
Correcting that arrow contributes to its two neighboring meshes with
the same sign. Hence

```text
e_j + e_(j−1)=0       for every j∈ℤ/r.
```

After traversing the odd cycle, `e_j=−e_j`. Invertibility of two kills
every generator. This proves vanishing for all `d≥3`. When `n=1`,
the quadratic loop paths already vanish, and the same conclusion holds.

## 8. Assembly and the remaining dependency

Sections 2–7 prove all the listed models except E7 and E8, which have
no nontrivial diagram automorphisms. The pure translation proof applies
to these remaining models. Its retained source inputs are precisely:

- For E7, the only possible positive preprojective correction weight
  away from two is 6 in characteristic three.
- For E8, the weights are 6 and 18 in characteristic three and 10 in
  characteristic five.
- Every E7 vertex has a nonzero socle return of path length 16.

The source is Roland Berger and Rachel Taillefer, *Koszul calculus of
preprojective algebras*, [arXiv:1905.07906v2](https://arxiv.org/abs/1905.07906v2).
The exact source path and checked TeX locators are in Section 4 of the
pure translation note. Its D4 and E7 brickless quotient argument then
excludes all remaining periods. No type-A, type-D, type-E6, or folded
cohomology calculation is now imported.

Combining the theorem with
[periodic localization](2026-09-07-095230-periodic-localization-of-mesh-corrections.md)
gives filtered mesh normalization whenever the supplied associated graded
category has a module-category realization and each periodic component
has one of the explicit models in Section 1. This normalizes the whole
category before restricting to projectives; no comparison with a
primitive-projective ray-correction complex is involved.

The remaining general step is to prove that the periodic components
arising in the intended application admit these models, or to obtain
vanishing without that classification. Invoking the usual Dynkin
covering classification would add a presently excluded black box to a
self-contained proof. The result above is conditional on explicit
presentations and makes no such invocation. Replacing the remaining
E7/E8 calculations is a separate finite algebraic task.

## Canonical implications

Diagram symmetries and arbitrary scalar coefficients are now handled
for the explicit cyclic Dynkin models above. The remaining obstruction
in the alternative route is the general periodic structure theorem,
with three precisely identified E7/E8 literature inputs still retained.
This strengthens the previous pure translation result. It does not
complete the main multiplicative-basis theorem or establish a page count.
