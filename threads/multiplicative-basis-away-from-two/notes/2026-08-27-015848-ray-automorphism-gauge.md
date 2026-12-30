# The legal gauge is the ray-preserving automorphism group

Date: 2026-08-27T01:58:48+09:00
Agent: codex
Status: proved/agent

## Result

Let `P` be a finite ray category and let `B=kP` with its standard normed ray
basis `{b_s}`.  Define

```text
G_P={ψ∈Aut_k-alg(B) : ψ(e_x)=e_x and ψ(b_s) lies in the ray s}.
```

Then `G_P` acts simply transitively on the normed multiplicative
transversals of the rays of `B`: every such transversal is uniquely

```text
{ψ(b_s):s≠0} ∪ {e_x}
```

for one `ψ∈G_P`.

Consequently, in a minimal socle extension

```text
0→S→A→B→0,                 dim_k S=1,                    (0.1)
```

the complete legal choice consists of:

1. `ψ∈G_P`, choosing the quotient's normed ray transversal; and
2. a normalized linear map `h:B→S`, choosing its lifts in `A`.

The extension lifts to a normed multiplicative ray basis exactly when some
pair `(ψ,h)` satisfies the binary criterion of Claim 7.  This is an exact,
noncircular orbit formulation of the induction step.

The infinitesimal directions of `G_P` are derivations preserving the ray
flags.  Thus the derivation equation, not an unconstrained Fox column, is the
missing relation-preservation condition identified by the moving-ideal
audit.

## 1. Normed transversals are precisely automorphism images

For a ray `s:x→y`, let

```text
U(s)=End_B(x)b_sEnd_B(y),
R(s)=rad End_B(x)b_s+b_s rad End_B(y).
```

Claim 9 identifies the representatives of `s` with `U(s)\R(s)`.  If
`ψ∈G_P`, its images of the standard basis form a basis: on each Hom chain
the change is triangular with nonzero diagonal.  Moreover,

```text
ψ(b_s)ψ(b_t)=ψ(b_s b_t)
 = ψ(b_st)               if st≠0,
 = 0                     if st=0.                        (1.1)
```

Thus the images form a normed multiplicative ray transversal.

Conversely, let `{c_s}` be any normed multiplicative ray transversal of
`B`.  Define `ψ(b_s)=c_s` and fix the primitive identities.  The two sets are
bases, and their normed multiplication tables are both exactly the table of
`P`.  Hence this basis bijection is an algebra automorphism.  It preserves
each ray by construction, so `ψ∈G_P`.  The images determine `ψ` uniquely.
This proves the asserted simple transitivity.

## 2. The exact extension action

Choose a normalized linear section `σ:B→A` of `(0.1)`, fixing the primitive
identities.  Its multiplication defect is the normalized bilinear map

```text
η(b,c)=σ(b)σ(c)−σ(bc) ∈S.                                (2.1)
```

Associativity of `A` says that `η` is a Hochschild `2`-cocycle for the
natural `B`-bimodule structure of `S`.  Since `S` is a minimal radical ideal,

```text
(rad B)S=0=S(rad B).                                      (2.2)
```

For `ψ∈G_P` and a normalized linear map `h:B→S`, lift the standard ray
`b_s` by

```text
ℓ_(ψ,h)(b_s)=σ(ψ(b_s))+h(b_s).                            (2.3)
```

For radical basis elements `b_s,b_t`, equations `(2.1)` and `(2.2)` give

```text
ℓ(b_s)ℓ(b_t)−ℓ(b_s b_t)
 =η(ψ(b_s),ψ(b_t))−h(b_s b_t).                            (2.4)
```

There are no omitted cross terms: every one contains a radical element times
`S` or `S` times a radical element and vanishes by `(2.2)`.

Formula `(2.4)` gives the exact orbit criterion.

- For every nonzero output ray `u`, the values
  `η(ψ(b_s),ψ(b_t))` over all pairs with `st=u` must have one common value;
  set `h(b_u)` equal to it.
- Over all pairs with `st=0`, the values must be zero or one common nonzero
  vector `ω'∈S`; use `ω'` as the representative of the new socle ray.

These are exactly the collision and zero-column conditions of Claim 7.
They are necessary and sufficient for the lifts `(2.3)`, together with
`ω'` when it occurs, to have the normed multiplication table of `ray(A)`.

Thus the minimal-extension problem is

```text
find ψ∈G_P whose transformed cocycle η∘(ψ⊗ψ)
satisfies Claim 7 modulo the output cochain h.              (2.5)
```

No path presentation or choice of defining relations appears in `(2.5)`.

## 3. Infinitesimal legal directions

Work over the dual numbers `k[ε]/(ε²)`.  A first-order automorphism

```text
ψ_ε=id+εδ
```

is multiplicative exactly when

```text
δ(bc)=δ(b)c+bδ(c),                 δ(e_x)=0.               (3.1)
```

Thus `δ` is a normalized derivation.  It is tangent to `G_P` exactly when

```text
δ(b_s)∈U(s)                                               (3.2)
```

for every nonzero ray `s`; the ray itself is the open top layer
`U(s)\R(s)`.  The tangent space is therefore

```text
Der_ray(B)={δ∈Der_k(B):δ(e_x)=0 and δ(b_s)∈U(s)}.          (3.3)
```

If `h` is simultaneously varied by `εq`, the first variation of `(2.4)` is

```text
η(δb,c)+η(b,δc)−q(bc).                                   (3.4)
```

Equation `(3.1)` is precisely the condition which cancels the quotient-valued
row motion omitted by the failed fixed-ideal Fox interface.  In a path
presentation it is equivalent to requiring the infinitesimal substitution to
preserve the defining ideal to first order.

Formula `(3.4)` may be used for associated-layer linear algebra only after
the derivation constraints `(3.1)`--`(3.2)` are imposed.  Also, in positive
characteristic a tangent derivation is not silently assumed to integrate to
an actual element of `G_P`; the exact completion criterion remains the group
orbit statement `(2.5)`.

## 4. Finite exact interface

For a fixed finite ray category `P`, the legal gauge is finite algebraic
data:

```text
- a matrix variable for an object-fixing linear automorphism of kP;
- the polynomial equations ψ(b_s b_t)=ψ(b_s)ψ(b_t);
- the open triangular conditions ψ(b_s)∈U(s)\R(s); and
- the finite collision and zero-column equations in (2.5).
```

Its tangent system is the exact linear system `(3.1)`--`(3.4)`.  These data
are suitable for a later certified finite exhaustion once a human carrier
argument bounds the relevant local ray categories.  They do not assume a
multiplicative basis for `A`; only the inductively established standard
quotient `B` is used.

## Canonical implications

- All legal changes of the quotient normed basis are exactly `G_P`, not all
  triangular arrow substitutions.
- The minimal-socle induction step is the explicit orbit problem `(2.5)`.
- Endpoint-port analysis must be applied to ray-preserving derivations or
  actual automorphisms, so relation preservation is built in from the start.
