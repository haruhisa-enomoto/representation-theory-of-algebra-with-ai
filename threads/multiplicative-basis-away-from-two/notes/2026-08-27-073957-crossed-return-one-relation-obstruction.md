# The crossed return has one conceptual one-relation obstruction

Date: 2026-08-27T07:39:57+09:00
Agent: codex
Status: proved/agent

## Statement

Use the no-loop orientation and notation of Claims 66--67:

```text
G=ab=cd,             ρ=λb,             q=bλ,             (0.1)
```

where `G` is bitransit, `a,b,c,d` are the four relative arm arrows,
`b,d` are target-controlled, and `b` is bitransit.  The crossed branch of
Claim 67 is impossible:

```text
dλ=ma,                    m:z→t.                         (0.2)
```

Consequently the ordinary second return exists:

```text
q=κa                     for some κ:y→t.                 (0.3)
```

The proof has one eight-object thin source, one dimension count, and four
crowns in one standard decisive quotient.  It replaces the former
164-equation coefficient calculation.

All products are written left-to-right.

## 1. Transport forced by the crossed branch

Assume `(0.2)` and put

```text
s=cm∈P(t,t),               r=mc∈P(z,z).                  (1.1)
```

Then

```text
sG=cmab=cdλb=Gρ.                                           (1.2)
```

The valuation argument in Claim 67 makes `s` the first source parameter.
Cancelling the nonzero suffix `b` in `sa b=a q b` gives

```text
sa=aq.                                                     (1.3)
```

Thus `a` is bitransit.  Similarly,

```text
c r d=c m c d=sG=Gρ=c d ρ
```

and cancellation gives

```text
rd=dρ.                                                     (1.4)
```

Hence `r` is the first parameter at `z`, `d` is bitransit, and
`sc=cr` makes `c` bitransit as well.

## 2. The cross morphism is a relative arrow

First, `dλ` is the full ray of `P(z,y)`.  Let `e` be the full ray and
suppose `dλ` were a proper layer.

If `dλ=rⁱe` with `i≥1`, then `eb≠0` and `eb` is a proper layer below
the relative arrow `d`; target control writes `eb=dρʲ` with `j≥1`.
The additional radical source factor puts `rⁱeb` strictly below `dρʲ`,
whereas

```text
(dλ)b=dρ,
```

a contradiction.  If `dλ=e qⁱ`, then bitransit transport gives
`qⁱb=bρⁱ`, so `(dλ)b=dρʲ⁺ⁱ`, again contradicting
`(dλ)b=dρ`.  Thus `dλ` is full.

It follows that `m` is full in `P(z,t)`.  A proper source layer of a larger
ray remains a proper layer after multiplication by `a`; a proper target
layer transports through the bitransit ray `a` and has the same property.
Either would make `ma=dλ` nonfull.

Work in the full four-object corner on `t,y,z,x`.  If `m` were not a
relative arrow, take the last selected object on a relative factorization
before reaching `t`.

- The object `t` makes `m` a proper target layer.
- The object `y` makes `ma` contain a positive radical endoray of `y`, so
  `ma` is not full.
- For the object `x`, write the preceding product as `Gρⁱ`.  If `i>0`,
  bitransit transport makes the first source parameter `s=cm` have source
  valuation at least two.  If `i=0`, then `s` factors through `x`, contrary
  to the source-dual of the return obstruction in Claim 66.
- The only remaining selected object is `z`; fullness then makes the
  preceding endomorphism a unit.

Thus `m:z→t` is a relative arrow.

## 3. Four possible factor failures are crowns in the decisive quotient

For all of this section work in

```text
Q=P/⟨Gρ⟩.
```

Its linearization is representation-finite by mild quotient induction.  In
each of Sections 3.1--3.4, every displayed ray is a proper divisor of `Gρ`
under the hypothesized factorization, hence survives by Claim 48.  Any
nonzero factorization between surviving rays in `Q` lifts to the same ray
equality in `P`.  We may therefore check neighbor nonfactorizations with the
original equations and apply the ray-level crown assertion of Claim 42 in
`Q`.

The thin source used below has only four possible nontrivial external
factorizations.  We exclude them now.

### 3.1. The loop `q` does not factor through `a`

Suppose `q=κa`.  The four rays

```text
κ, b, d, m                                                  (3.1)
```

form an alternating source--sink cycle.  The relative arrows `b,d,m`
exclude every adjacent factorization except the following.  If `κ=bh`,
then cancellation in

```text
bha=bλ
```

gives `ha=λ`, hence `ρ=hG`, the target-through-source return excluded in
Claim 66.  If `κ=hm`, then cancellation in `κa=hdλ=bλ`
factors `b` through `d`.  If `m=hκ`, the same calculation factors `d`
through `b`.  Claim 42 excludes the resulting crown in `Q`.

### 3.2. The path `qb` does not factor through `d`

Suppose `qb=e d`.  The four rays

```text
a, q, e, c                                                  (3.2)
```

form the next alternating cycle.  The pair `a,q` is incomparable by
Section 3.1 and relative irreducibility of `a`.  A factorization between
`q,e` cancels in `qb=ed` and factors `b` through `d` or conversely.  If
`e` factors through `c`, use `cd=ab` and cancel `b` to obtain `q`
through `a`; the reverse factorization splits the relative arrow `c`.
Claim 42 again excludes the crown in `Q`.

More explicitly, the only typed possibility is `e=h c`; then
`qb=hcd=hab`, so `q=ha`.  This is Section 3.1.

### 3.3. The loop `mc` does not factor through `d`

Suppose `mc=d h`.  The alternating cycle is

```text
λ, a, c, h.                                                (3.3)
```

The first three entries are relative arrows.  If `h=u c`, cancellation in
`mc=d u c` factors the relative arrow `m` through `d`; the reverse
factorization splits `c`.  If `h=λu`, then

```text
mc=dλu=ma u,
```

and cancellation of `m` factors `c` through `a`; the reverse
factorization splits `λ`.  Thus `(3.3)` is a crown in `Q`, and Claim 42
excludes it.

### 3.4. The path `cmc` does not factor through `a`

Suppose `cmc=a e`.  The four rays

```text
d, mc, e, b                                                 (3.4)
```

form an alternating cycle.  The pair `d,mc` is incomparable by Section
3.3.  If `mc=u e`, cancellation in `cmc=a e` factors `a` through
`c`; if `e=u mc`, it factors `c` through `a`.  Finally, if
`e=b h`, then

```text
cmc=ab h=cd h
```

and cancellation of `c` makes `mc` factor through `d`; the reverse
factorization splits `b`.  The last pair `b,d` consists of distinct
relative arrows into `x`.  Claim 42 excludes the crown `(3.4)` in `Q`.

## 4. The one-relation source

Let `K` be the thin category on eight occurrence objects

```text
 y₁ --b→ x₁ --λ→ y₀ --b→ x₀
                         ↑          ↑
                         a          d
                         |          |
                         t₀ --c→ z₀ --m→ t₁ --c→ z₁,      (4.1)
```

with the single relation `ab=cd` from `t₀` to `x₀`.  Occurrence copies
with the same label have the same image in `P`.

Continue in `Q=P/⟨Gρ⟩`.  Every source path in `(4.1)` survives.  The central
paths give `G`; the upper tail gives `q,bρ`; the lower tail gives
`s,r,sc=cr`; and each is a proper divisor of `Gρ` by

```text
a(bλb)=Gρ,             (cmc)d=Gρ,                        (4.2)
```

together with their contiguous subpaths.  Claim 48 applies.

A first-divergence audit proves the typed table of Claim 38.  Choose a
forbidden equality with the total source length minimal and cancel every
common initial or terminal source arrow by Claim 36.  Away from the central
commutative square, the source quiver is a tree, so the first unmatched
source arrow would then factor one of the six relative arm arrows.  At the
square, the two central paths are already the one legal source equality
`ab=cd`; crossing it and cancelling again leaves one of the four tails.
According to whether the unmatched tail is upper-short, upper-long,
lower-short, or lower-long, the residual equality is precisely

```text
q through a,          qb through d,
mc through d,         cmc through a.                    (4.3)
```

Sections 3.1--3.4 exclude these four entries.  Therefore coefficient
projection gives a Hom-bifunctor retraction of the functor `K→kQ` by
Claim 38.

It remains to see that `K` is representation-infinite.  In the vertex order

```text
(t₀,y₀,z₀,x₀,y₁,x₁,t₁,z₁)
```

take dimension vector

```text
(2,3,3,2,1,2,2,1).                                      (4.4)
```

The base-change group has dimension `36`; the eight arrow matrices have
total dimension `40`; and the one `2×2` commutativity relation imposes at
most `4` equations.  Thus the representation variety has dimension at
least `36`, while every orbit has dimension at most `35` because common
scalars stabilize every point.  There are infinitely many orbits.  By
Krull--Schmidt, `K` is representation-infinite.

This contradicts Claim 23 and the Hom retraction.  The crossed branch
`(0.2)` is impossible, so `(0.3)` holds.

## Canonical implications

- Every residual contour has the ordinary second return `q=κa` after the
  no-loop orientation.
- The crossed branch is removed by one human-readable dimension certificate;
  no finite computation or large naturality table is used.
- The remaining local questions are whether `κ` is a relative arrow, the
  zero composite of the two returns, and whether long arms are possible.
