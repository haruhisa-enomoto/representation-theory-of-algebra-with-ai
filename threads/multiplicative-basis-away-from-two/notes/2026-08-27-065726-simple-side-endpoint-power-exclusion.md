# A simple contour side excludes every positive endpoint power

Date: 2026-08-27T06:57:26+09:00
Agent: codex
Status: proved/agent

## Statement

Work in the mild minimal-counterexample setting after zero detection.  Let

```text
u ∼ Gρⁿ                                                (0.1)
```

be the residual contour of Claim 60, oriented at its controlling target
`x`.  Thus the endpoints `t,x` are distinct, `G:t→x` is the full Hom ray,
`ρ:x→x` is the first corner-radical ray,

```text
Gρⁿ⁺¹≠0,                                                (0.2)
```

and `u` is simple.  Then

```text
n=0.                                                    (0.3)
```

Consequently every residual contour has two simple, internally disjoint
sides, and every nonempty proper segment on either side is a full Hom ray.

The proof consists of two acyclic affine trees, according as `ρ` does or
does not factor back through `t`.  No contour classification and no finite
coefficient census is used.

All products below are written left-to-right.

## 1. The common setup and decisive quotient

Assume `n≥1`.  By Claim 60, `u` has length at least two.  Write

```text
u=aβ,
```

where `β:y→x` is its last quiver arrow.  The internal vertex `y` is
distinct from `t,x`, and both `a:t→y` and `β` are full rays.

Put

```text
ν=Gρⁿ⁺¹≠0,                 Q=P/⟨ν⟩.                    (1.1)
```

This is a proper ray quotient, so Claim 23 says that `kQ` is standard and
representation-finite.  Claim 48 will certify every path used below by
exhibiting it as a proper divisor of `ν`.

The corner parameter cannot factor through `y`.  Indeed, if
`ρ=hβ`, then replacing the last copy of `ρ` in `Gρⁿ` gives a stable path
ending in the same arrow `β` as `u`; the two contour sides would be
interlaced.  Equivalently, this is the common internal cut forbidden by
Claim 54.  Similarly, `G` cannot factor through `y`, since a stable path for
`Gρⁿ` would then have the internal vertex `y` in common with `u`.

## 2. No return through `t`: the four-star

Suppose first that

```text
ρ∉P(x,t)G.                                               (2.1)
```

In `Q`, use the repeated-center four-star of Claim 61 with incoming rays
`G,β,ρ` and outgoing ray `ρ`.  Its three length-two paths survive because

```text
ν=(Gρ)ρⁿ,
ν=a(βρ),
ν=(Gρⁿ⁻¹)ρ².                                            (2.2)
```

Every outside factor displayed in `(2.2)` is nonidentity, so Claim 48
applies.  The four cross-factorizations in Claim 61 are impossible:

- `G` does not factor through `β`, by the preceding common-cut argument;
- `β` does not factor through `G`, because `β` is a quiver arrow;
- `ρ` does not factor through `β`, by the same common-cut argument; and
- `ρ` does not factor through `G`, by `(2.1)`.

Claim 61 therefore gives a Hom-bifunctor retraction from `kQ` onto the
four-star path category.  Its null vector has weight `2` at the center and
`1` at the four leaves, so Claim 12 makes it representation-infinite.  This
contradicts the representation-finiteness of `kQ`.

## 3. A return through `t`: the two-center tree

It remains to suppose that `ρ` factors through `t`.  Write

```text
ρ=ch,

c:x→t,                    h:t→x.                         (3.1)
```

Target control of `P(t,x)` gives `h=Gρˢ` for some `s≥0`.  Since
`cG` is a nonzero radical corner ray, write `cG=ρᵈ` with `d≥1`.
Equation `(3.1)` becomes

```text
ρ=ρᵈ⁺ˢ.
```

Distinct nonzero corner powers are distinct rays, hence `d+s=1`.  Therefore

```text
h=G,                    cG=ρ.                            (3.2)
```

Consider the six occurrence objects and five arrows

```text
       xˡ --c→ t⁰ --a→ yˡ
                  |
                  G
                  ↓
       yʳ --β→ x⁰ --c→ tʳ.                              (3.3)
```

The two central vertices `t⁰,x⁰` are adjacent and each has two additional
leaves.  Every source path in `(3.3)` survives in `Q`.  Besides the arrows,
the nontrivial paths are `ca,cG,Gc,βc,cGc`, and they occur as proper
divisors in

```text
ν=G(ca)β,
ν=a(βc)G,
ν=(Gc)Gρⁿ,
ν=Gρⁿ(cG),
ν=G(cGc)Gρⁿ⁻¹.                                         (3.4)
```

The four maximal-branch checks of Claim 46 are exactly

```text
a∉G P(x,y),             Gc∉a P(y,t),
β∉P(y,t)G,              cG∉P(x,y)β.                     (3.5)
```

The first equality, if it held, would replace `a` by a path beginning with
`G`; after restoring the suffix `β`, the resulting representative of `u`
would share the nonidentity prefix `G` with `Gρⁿ`, contradicting
essentiality.  The third is impossible because `β` is a quiver arrow.  The
fourth says that `ρ=cG` factors through `y`, already excluded in Section 1.

For the second, suppose `Gc=aη`.  Associativity gives

```text
Gρⁿ=G(cG)ⁿ=(Gc)ⁿG=(aη)ⁿG.                              (3.6)
```

This representative begins with `a`, as does `u=aβ`, so the contour is
properly interlaced.  Thus the second equality is impossible as well.

Claim 46 now gives the typed coefficient retraction.  The underlying tree in
`(3.3)` has two adjacent trivalent vertices and four leaves.  Give the two
central vertices weight `2` and the leaves weight `1`; then

```text
q=2·2²+4·1²-(2·2+4·2·1)=0.                             (3.7)
```

Claims 12 and 38 again force `kQ` to be representation-infinite, a
contradiction.  The two cases exhaust whether `ρ` factors through `t`, so
`n=0`.

## 4. Both sides are simple and segment-full

Now the common ray is the full ray `G`.  It remains nondeep because
`Gρ≠0`.  If any stable path representing `G` were nonsimple, Claim 55 would
migrate it to a positive source or target endpoint power of the same full
Hom generator.  Such a power is a strictly lower ray, impossible.  Hence the
second contour side is simple.

The same argument applies after replacing any nonfull proper segment of
either simple side by its positive endpoint-power form: the resulting
nonsimple path would still represent the full nondeep ray `G`, and Claim 55
would again make `G` a strictly lower endpoint layer.  Thus every proper
segment on both sides is full.  Their internal vertices are disjoint by
Claim 54.

## Canonical implications

- The residual simple-side comparison `u∼Gρⁿ` always has `n=0`.
- Every nonfold, nonbridge contour has two simple, internally disjoint arms
  with full proper segments.
- The proof replaces the classical endpoint-power case analysis by one
  four-check repeated-center star and one four-check two-center tree.
- The remaining normalization problem is now purely the compatibility of
  these two-simple-side rows; no endpoint loop occurs on either side.
