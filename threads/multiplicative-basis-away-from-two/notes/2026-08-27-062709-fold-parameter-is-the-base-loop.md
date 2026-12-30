# The fold parameter is the base loop

Date: 2026-08-27T06:27:09+09:00
Agent: codex
Status: proved/agent

## Statement

In the zero-detecting mild minimal-counterexample setting, let

```text
ρ² ∼ u
```

be an essential order-two fold.  Then `ρ` is represented by the unique
ordinary-quiver loop at the base `x`.  Together with Claims 53 and 55, the
full quiver on the fold support is a simple oriented cycle with one loop at
its base, and

```text
u=ρ²,                 seam=0,                 ρ³≠0, ρ⁴=0. (0.1)
```

The proof uses no two-object or fold classification and no finite computer
census.  A six-line separated-graph reduction leaves five relative-quiver
shapes.  They are excluded by Claim 2, one crown in a standard proper
quotient, Claims 52--53, or one hereditary `D̃₆` occurrence.

## 1. The three-object corner

Assume for a contradiction that `ρ` is not a quiver loop.  Choose an
internal object `z` on a stable path for `ρ`.  Let

```text
β:x→z,                 μ:z→x
```

be the full generators of the two Hom-spaces.  Replacing the two pieces of
the given path by full rays preserves nonvanishing by radical-insertion
cancellation.  Their product is a radical endoray at `x` lying above `ρ`.
The only ray above the first corner-radical ray is the identity, and a
radical product cannot be an identity.  Hence

```text
ρ=βμ.                                                    (1.1)
```

By Claim 55, `u` is a simple cycle of length at least two.  Choose a
nonbase vertex `y` and cut it into its two full segments

```text
u=λα,                  λ:x→y,                  α:y→x.     (1.2)
```

Thus

```text
λα=ρ²,                 αλ=0,                            (1.3)
```

where the seam equality is Claim 53.  Claim 54 shows that `z` is not a
vertex of `u`.

Let `N` be the full three-object corner on `{x,y,z}`.  The four rays
`λ,α,β,μ` are arrows of its relative quiver.  Fullness excludes endpoint
factorizations.  A factorization of `λ` or `α` through `z` would give an
equipollent fold path sharing the internal object `z` with the `ρ²` side;
a factorization of `β` or `μ` through `y` gives the dual common cut.
Claim 54 excludes both.  There is no relative loop at `x`, since `(1.1)`
factors its first radical ray through `z`, and every higher corner power
has the same factorization.

Apart from the four arrows

```text
x⇄y,                    x⇄z,                             (1.4)
```

the only possible relative arrows are

```text
a loop at y,       a loop at z,       y→z,       z→y.    (1.5)
```

There is at most one arrow in each relative-quiver slot by endpoint
uniseriality.

## 2. Finite type leaves at most one optional arrow

In the separated graph of the radical-square-zero quotient of `N`, the four
arrows `(1.4)` form two disjoint three-vertex paths:

```text
y⁻—x⁺—z⁻,                    y⁺—x⁻—z⁺.                  (2.1)
```

Each arrow in `(1.5)` joins one vertex of the first path to one vertex of
the second.  One optional arrow therefore turns `(2.1)` into a six-vertex
tree.  Any two optional arrows join the same two tree components twice and
create an undirected cycle.  Claim 3 excludes such a radical-square-zero
quotient.  Thus the exhaustive list is

```text
bare four-arm;
one loop at y or at z;
one cross-arrow in either direction.                     (2.2)
```

No Dynkin classification or matrix enumeration is used in this reduction.

## 3. The two loop cases

### 3.1 A relative loop at the cycle vertex

Suppose `ε:y→y` is the sole optional relative arrow.  The rays

```text
ρ,                 λ,                 ε,                 α
```

survive in the standard representation-finite quotient

```text
P'=P/⟨ρ³⟩.
```

Indeed `ρ,λ,α` are proper divisors of `ρ³`, while the relative arrow `ε`
cannot lie in `⟨ρ³⟩`: such membership would be a nontrivial factorization in
the full corner `N`, contradicting relative irreducibility.  In `P'` the
four rays form the same two-source, two-sink crown as in Claim 55.  Fullness
excludes factorizations of `λ,α` by endpoint radicals.  Relative
irreducibility excludes factorizations of `ε` through `x`.  If `ρ`
factored through `λ` or `α`, an equipollent path for the fold side would
share the internal object `y` with `u`, contrary to Claim 54.  Claim 42
therefore excludes this crown in the representation-finite quotient.  Any
nonzero quotient factorization lifts to the same equality in `P`.

### 3.2 A relative loop at the parameter vertex

Suppose instead that `ε:z→z` is the sole optional arrow.  Put

```text
d=μβ.
```

Since `ε` is the first relative corner loop and `d` is a product of two
relative radical arrows,

```text
d=εᵠ,                    q≥2.                            (3.1)
```

Moreover

```text
0≠ρ³=(βμ)³=βd²μ,                                      (3.2)
```

so `d²=ε²ᵠ≠0`.  In particular `εᵠ⁺¹≠0`, and the contour
`εᵠ∼μβ` is nondeep.

It is essential.  In the relative quiver, an interlacement of the two-letter
word `μβ` can only replace one of its relative arrows, which irreducibility
forbids.  A proper replacement inside `εᵠ` which first introduces `x`
would identify a smaller power `εʲ`, `j<q`, with a return through `x`.
But the full return through `x` is `μβ=εᵠ`, strictly below `εʲ` in the
corner chain.  Thus no such replacement exists; replacing the whole word has
no outside context and is not an interlacement.

Expanding the relative arrows into stable ordinary-quiver paths preserves
this conclusion.  Any interlacement in `P` contracts, after suppressing
steps internal to one relative-arrow ray, to a relative interlacement of the
two displayed words.  Thus this is an essential contour in the original ray
category, where Claims 52--53 apply.

Claim 52 now gives `q=2`, while Claim 53 says that the seam of this second
fold is

```text
βμ=0.
```

This contradicts `(1.1)`.  The loop at `z` is impossible.

We will also use the following consequence.  If there is no relative loop at
`z`, then `d=μβ` is the first corner-radical ray.  Indeed, a relative path
factoring that first ray must eventually return through `x`: in the bare
case this is immediate, and in a crossed case a return through `y` must next
use the only relative route `y→x→z`.  Replacing both parts at the cut `x`
by the full generators `μ,β` puts `d` above the first radical ray; since
`d` is itself radical, the two rays are equal.

## 4. A cross-arrow is killed by nilpotent absorption

By duality suppose the sole cross-arrow is

```text
γ:z→y.                                                   (4.1)
```

Let `C` be the full two-object corner on `{x,y}` and put

```text
D=rad C(y,y).
```

Inside `C`, the parameter `ρ` is a relative loop: it cannot factor through
`y` by Claim 54, while the factorization `(1.1)` through the omitted object
`z` is no longer a categorical-radical factorization in `C`.  The cross maps
`λ,α` are relative arrows and the base corner has length four.  Claim 2
therefore gives

```text
(C D C)(x,x)=0.                                         (4.2)
```

Put `I=NDN` and pass to `N'=N/I`.  Every element of `I(x,x)` has its two
outer factors in `C(x,y)` and `C(y,x)`, so `(4.2)` gives `I(x,x)=0`.
Consequently the whole base corner, including `ρ³`, survives, while the
corner at `y` becomes semisimple.

The morphism

```text
h=μλ:z→y
```

survives because

```text
βhα=ρ³≠0.                                               (4.3)
```

The relative arrow `γ` survives as well, since it endpoint-generates `h`.
Likewise `d=μβ` survives because `βdμ=ρ²≠0`.  By the last paragraph of
Section 3, it generates the radical at `z`.
Since `h` is strictly below `γ` and the target corner at `y` is semisimple,
for some `n≥1` one has

```text
h=dⁿγ.                                                   (4.4)
```

The product `βγ` is nonzero; otherwise `(4.4)` would make the left side of
`(4.3)` zero.  It is strictly below the full ray `λ`, and again the target
corner is semisimple, so

```text
βγ=ρᵖλ,                    p≥1.                          (4.5)
```

Associativity now gives

```text
h=(μβ)ⁿγ
 =μ(βμ)ⁿ⁻¹βγ
 =μρⁿ⁺ᵖ⁻¹λ
 =dⁿ⁺ᵖ⁻¹h.                                               (4.6)
```

The exponent in the last line is positive.  Iterating `(4.6)` contradicts
nilpotence of `d` and nonvanishing of `h`.  Hence neither cross-arrow can
occur.

## 5. The bare four-arm gives `D̃₆`

Only the bare relative quiver remains.  Pass to the standard
representation-finite proper quotient

```text
P'=P/⟨ρ³⟩.
```

Use the seven-object acyclic source with edges

```text
z₀ —μ→ x₀ —β→ z₁ —μ→ x₁ —β→ z₂,
             ↘λ              ↑α
              y₀             y₁.                         (5.1)
```

Its underlying tree has three consecutive vertices of weight `2` and four
leaves of weight `1`.  Hence

```text
q(d)=3·2²+4·1²−(2+2+4+4+2+2)=16−16=0.                  (5.2)
```

All source paths survive in `P'`.  The maximal ones are

```text
μλ,                 μβμ,                 βμβ,                 μβμβ,
αβ,                 βμ,                 μβ,              (5.3)
```

together with their subpaths, and each is a proper internal divisor of
`ρ³`.  For example,

```text
β(μλ)α=ρ³,
β(μβμ)βμ=ρ³,
(βμβ)μβμ=ρ³,
β(μβμβ)μ=ρ³,
λ(αβ)μ=ρ³.                                              (5.4)
```

Claim 48 handles every subpath as well.

There are two branching vertices.  Claim 46 reduces their complete table to

```text
λ and βμβ factor through one another;
α and μβμ factor through one another.                    (5.5)
```

The relative arrows `λ,α` cannot factor nontrivially.  Conversely, in the
bare relative quiver every residual ray `y→z` factors through `x`, so a
factorization of `βμβ=ρβ` through `λ` lies at or below
`λαβ=ρ²β`, a strictly lower layer.  Dually, a factorization of
`μβμ=μρ` through `α` lies at or below `μλα=μρ²`.
Thus every entry in `(5.5)` is impossible.

Claims 46 and 38 give a Hom retraction for `(5.1)`.  Claims 12 and 4, using
`(5.2)`, make `kP'` representation-infinite, a contradiction.  The bare
shape is impossible.

All five shapes in `(2.2)` have now been excluded.  The assumption that
`ρ` is not a quiver loop was false.  Claim 55 gives uniqueness, completing
the proof.

## 6. Legal local normalization away from two

Let `r` be the chosen ordinary-arrow representative of the now-established
base loop.  Claim 53 gives

```text
End_A(x)=k[r]/(r⁴)
```

and writes the competing cycle value as `U=Ar²+Br³`, `A≠0`.  When
`char(k)≠2`, choose `a²=A` and replace the loop arrow by

```text
r'=a r+(B/(2a))r².
```

Then `(r')²=U`.  This is now a legal same-ray arrow change, not merely a
corner-algebra identity.  Global compatibility with other carriers remains
to be proved.

## Canonical implications

- The completed fold support is obtained without a two-object list or a
  finite shape script.
- The coefficient `2` calculation of Claim 53 is now realized by an actual
  ordinary-quiver loop change.
- The remaining fold tasks are interaction and simultaneous compatibility,
  not local support recognition.
