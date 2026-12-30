# The first return arrow of a simple diamond is forced

Date: 2026-08-26T02:30:53+09:00
Agent: codex
Status: proved/agent

## Result

Let `M` be a representation-finite four-object ray category on distinct
objects `t,y,z,x`.  Suppose its relative quiver contains

```text
             y
          a ↗ ↘ b
           t     x
          g ↘ ↗ d
             z
```

with common full value `μ=ab=gd`.  Let `p` be the first radical parameter of
`M(x,x)` and assume

```text
M(t,x)=μM(x,x),                  μp≠0.               (150.1)
```

Assume now that the relative quiver has no loop at `x`.  Then:

1. `b` and `d` allow transit;
2. `p` does not factor through `t`; and
3. after interchanging the two arms if necessary, there is a relative quiver
   arrow `λ:x→y` such that

   ```text
   p=λb,                  q=bλ
   ```

   where `q` is the first radical parameter of `M(y,y)` and `b` is
   bitransit.

Thus the first reverse arrow in the clean diamond is forced without the
classical classification of representation-finite two-point categories.
The second reverse arrow `y→t` is not asserted here.

All products below are written left-to-right.

## 1. The terminal arrows are transit

Suppose that `b` prohibits transit.  The one-port theorem makes it
cotransit, so

```text
bp=qⁿb                                             (150.2)
```

for a first radical parameter `q` at `y` and some `n≥1`.  If `n=1`, the
transport hits the first effective radical layer and is surjective; claim 24
would make `b` bitransit, contrary to the supposition.  Hence `n≥2`.

If `a` also prohibited cotransit, claim 46 would give

```text
dimₖ aM(y,y)b≤1,
```

contradicted by the distinct nonzero rays `μ=ab` and
`μp=aqⁿb`.  Therefore `a` allows cotransit.  Transporting `q` through `a`
writes its nonzero leading image as a positive power of the first parameter
`s` at `t`.  Since `n≥2`,

```text
μp=aqⁿb ∈ rad M(t,t)² μ.                           (150.3)
```

But `μ` allows transit by `(150.1)`.  Its corner homomorphism sends the
square of the source radical into the square of the target radical, so the
right side of `(150.3)` lies in

```text
μ rad M(x,x)².
```

This cannot contain the first nonzero target descendant `μp`.  The
contradiction proves that `b` allows transit.  The same argument proves that
`d` allows transit.

This is the only use of Roiter's transit lemma in the proof.

## 2. The target parameter cannot factor through `t`

Suppose instead that

```text
p=hμ                                               (150.4)
```

for a nonzero ray `h:x→t`.  Put `s=μh`.  Then

```text
sμ=μhμ=μp≠0.                                      (150.5)
```

Since `μ` is already transit, `(150.5)` makes its effective corner transport
surjective in the reverse direction as well.  Hence `μ` is bitransit and
`s` is the first effective radical parameter at `t`: if `s` had source
valuation at least two, exponent-one transport through `μ` would send it to
at least `p²`, not to `p`.

### 2.1. Four adjacent composites are full

First, `h` is the full generator of `M(x,t)`.  If `w` were the full generator
and `h` a proper endpoint-radical descendant of `w`, then either

```text
h=pʳw                    or                    h=wsʳ,
```

with `r≥1`.  Multiplying by `μ`, and transporting `s` through the bitransit
ray `μ` in the second case, would express the first corner parameter `p` as
a power `pᵐ` with `m≥2`, impossible.

We next show that `ha` is the full generator of `M(x,y)`.  Let `u` denote
that full generator.  Endpoint-chain comparability leaves two possible
proper descents:

```text
ha=pʳu                    or                    ha=uqʳ,
```

where `r≥1` and `q` is a radical parameter at `y`.  In the first case,
multiply by `b`; since `ub` is a nonzero radical corner ray, `(150.4)` would
again read `p=pᵐ` with `m≥2`.  In the second case, transit of `b` moves
`qʳb` to `bpᵐ` with `m≥1`; multiplying by `b` gives the same impossible
valuation.  Thus `ha` is full.  The identical argument with the second arm
shows that `hg` is full.

Apply this argument to the opposite category.  There the first parameter
`s=μh` factors through `x`, and bitransitivity of `μ` supplies the same
hypotheses.  It follows that `bh` and `dh` are full generators as well.

### 2.2. The affine occurrence

Quotient by the nonzero ray `μp` and retain the occurrence

```text
 yᵇ --b→ x⁰ --h→ t⁰ --a→ yᵃ
             ↑          ↘g
             d            zᵍ
             |
             zᵈ.                                      (150.6)
```

Equivalently, `x⁰,t⁰` are the two central vertices, with leaves attached by
`b,d` at `x⁰` and by `a,g` at `t⁰`.  Its underlying graph is affine `D̃₅`.
All four length-three paths survive: each is one of the four expansions of

```text
μhμ=μp
```

using `μ=ab=gd`.  The fullness of `ha,hg,bh,dh` proved above makes the
selected coefficient sub-bifunctor factor-closed.  The only four branch
checks are mutual factorization of the distinct arrows `a,g` and of `b,d`,
so irreducibility disposes of them.

The integral coefficient projection in Section 4 splits the Hom-bifunctor
map of `(150.6)`.  Hence the quotient is representation-infinite, a
contradiction.  This proves that `p` does not factor through `t`.

## 3. Valuation forces the first return

Choose a stable quiver path representing `p`.  It cannot begin with a loop at
`x`, by hypothesis, and it cannot first head to `t`, by Section 2.  Since
there are only four objects, its first arrow heads to `y` or `z`.  Exchange
the arms and write

```text
p=λu,             λ:x→y,             u:y→x.          (150.7)
```

The arrow `b` is the full generator of `M(y,x)`.  Endpoint-chain control
writes `u` as a source- or target-radical descendant of `b`.  Since `b`
allows transit, every surviving source descendant transports to the target,
so for some `r≥0`,

```text
u=bpʳ.                                             (150.8)
```

Equations `(150.7)`--`(150.8)` give

```text
p=(λb)pʳ.
```

The subproduct `λb` is nonzero and is a radical endomorphism of `x`, hence
has ray `pᵈ` for some `d≥1`.  Uniqueness of corner valuation gives

```text
1=d+r.
```

Therefore `d=1`, `r=0`, and

```text
p=λb.                                               (150.9)
```

Finally, `q=bλ` is nonzero because

```text
0≠μp=abλb.
```

Equation `(150.9)` gives `bp=(bλ)b=qb`.  Thus `b` also allows cotransit.
Together with Section 1 it is bitransit, and claim 24 says that `q` is the
first effective radical parameter at `y`.  This proves the result.

## 4. Exact certificate

The occurrence calculation is

```text
experiments/normalization-form-theory/
  simple_side_first_return_obstruction.py
```

using the shared integral verifier

```text
lib/normalization_form/exact_cleaving.py.
```

The exact command

```text
uv run python \
  experiments/normalization-form-theory/simple_side_first_return_obstruction.py
```

reports

```text
QPA {'field': 'GF(5)', 'dimension': 20}
source-factor-affine-D5 {
  'target_dimension': 20,
  'source_hom_dimension': 19,
  'naturality_equations': 74,
  'affine_vertices': 6,
  'branch_factorization_checks': 4,
  'length_four_zero_words': 10}
```

The target coefficient skeleton has arrows `a,b,g,d,h`, relation `ab=gd`,
and zero paths of length four.  The load-bearing normal-form, affine-Cartan,
and Hom-retraction calculations are integral.  QPA's Python binding over
`GF(5)` independently checks the target dimension, after the session
preflight passed against the source-faithful Rust port at commit
`d4ffd709c8bbe9e82be2413cd05c5d20c85aaf99`.

## Literature comparison

The affine occurrence is Figure 34 in BGRS, Lemma 7.3(a).  BGRS then invokes
its two-point list to obtain the first return.  Here the occurrence is
reproved by an integral Hom retraction, and the two-point list is replaced by
the one-line valuation equation `1=d+r`.  No BGRS contour or diamond
conclusion is imported.

## Canonical implications

- In the no-target-loop orientation, one reverse arrow `λ:x→y` is forced and
  the target parameter is exactly `λb`.
- The adjacent loop is exactly `bλ`, and `b` is bitransit.
- The clean-window frontier is now the second return `y→t`, followed by
  exclusion of supplementary arrows and the zero return composite.
