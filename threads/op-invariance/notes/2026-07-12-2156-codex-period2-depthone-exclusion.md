Date: 2026-07-12 21:56 JST
Agent: codex
Type: proof

# The period-two depth-one bridge is not AR-realizable

## Result

Assume the base field is algebraically closed.  Let `A` be
representation-finite.  The following fragment cannot occur in its
Auslander--Reiten quiver:

```text
tau u=u,       tau v=w,       tau w=v,       tau I=P,

u<->v,         u<->w,
v->P->w->I->v,

P strictly projective,        I strictly injective.                 (D1)
```

This is the sole depth-one case left by
`2026-07-12-2121-codex-r10-audit-period2-gap.md`.  Together with that
note's projective-injective and projective-to-injective depth-at-least-two
exclusions, it proves the period-two completion of Lemma X': a projective
cannot feed a nontrivial period-two partner orbit at a `tau`-fixed vertex.

The proof below does not assume that the displayed arrows initially have
multiplicity one.  Algebraic closedness is used only to identify AR middle
multiplicities with ordinary arrow multiplicities and to use the unvalued
mesh rotation rule.

## 1. The four almost-split sequences, with multiplicities

Put

```text
U=ell(u), V=ell(v), W=ell(w), p=ell(P), i=ell(I).
```

Mesh rotation makes the four arrows around the alternating bridge have a
common multiplicity `r>=1`.  Let `a>=1` be the common multiplicity on
`v->u->w`, and let `b>=1` be the common multiplicity on `w->u->v`.
Remove all these displayed copies from the four relevant middle terms and
call the remaining direct sums `E,F,H,G`.  Thus the exact sequences are

```text
AS(w): 0 -> v -> P^r + u^a + E -> w -> 0,
AS(v): 0 -> w -> u^b + I^r + F -> v -> 0,
AS(u): 0 -> u -> v^a + w^b + H -> u -> 0,
AS(I): 0 -> P -> w^r + G       -> I -> 0.             (1)
```

For example, the multiplicity of `P->w` equals that of `v->P` because
`tau w=v`; it equals that of `w->I` because `tau I=P`; and the latter
equals that of `I->v` because `tau v=w`.  The same rotation gives the
coefficients `a,b` in `AS(u)`.  Thus (1) accounts for every displayed
copy, and `E,F,H,G` contain no further copy of a displayed summand whose
multiplicity has already been named.

Writing `e,f,h,g` for the total composition lengths of these four direct
sums, (1) gives

```text
V+W = r p + a U + e,
V+W = b U + r i + f,
2U  = a V + b W + h,
p+i = r W + g.                                         (2)
```

The projective defect at `P` and injective codefect at `I` include the
`r` copies of `v`, so

```text
p >= 1+rV,              i >= 1+rV.                     (3)
```

## 2. All four displayed multiplicities are one

The first equations in (2)--(3) imply

```text
W >= aU + (r^2-1)V + r > U.                            (4)
```

Since `2U>=bW`, (4) forces `b=1`.  If `a>=2`, (4) gives
`W>2U`, while the third equation of (2), now with `b=1`, gives
`2U>=W`.  Hence `a=1` as well.

Now

```text
2U=V+W+h,
```

so `W>U` implies `U>V`.  The first two equations of (2) give

```text
r p <= V+W-U,             r i <= V+W-U.
```

The last equation gives `p+i>=rW`; consequently

```text
r^2 W <= 2(V+W-U) < 2W.
```

As `r` is a positive integer, `r=1`.  Thus every displayed multiplicity
in (1) is exactly one.

## 3. The exact extra-middle budget

The four identities now hold in `K_0(mod A)` as

```text
[v]+[w]=[P]+[u]+[E],
[v]+[w]=[u]+[I]+[F],
2[u]=[v]+[w]+[H],
[P]+[I]=[w]+[G].                                      (5)
```

Eliminating `[P],[I],[w]` gives the exact identity

```text
[v]=[E]+[F]+[H]+[G].                                  (6)
```

In particular

```text
V=e+f+h+g.                                             (7)
```

Every indecomposable summand of any extra middle therefore has length at
most `V`.  Also, from `p>=1+V` and the first equation in (2),

```text
W>U>V.                                                 (8)
```

The strict inequality `U>V` is again the third equation of (2).

## 4. The extra middle `G` vanishes

Let `x` be an indecomposable summand of `G`.  The sequence `AS(I)` gives
arrows

```text
P -> x -> I.
```

If `x` is projective, its projective defect contains `P`, so
`ell(x)>=1+p>V`, contrary to (7).  This includes the
projective-injective case.

Suppose that `x` is nonprojective and put `x_1=tau x`.  Rotation of
`P->x` gives `x_1->P`, while the mesh at `x` contains `P`; hence

```text
ell(x)+ell(x_1) >= p.                                  (9)
```

If `x_1=v`, injectivity of `tau` and `tau w=v` give `x=w`, contradicting
`ell(x)<=V<W`.  Otherwise `v` and `x_1` are distinct summands of
`rad P`, and

```text
p >= 1+V+ell(x_1).                                     (10)
```

Equations (9)--(10) give `ell(x)>=1+V`, again contradicting (7).
Projective and nonprojective summands exhaust `G`, so

```text
G=0.                                                   (11)
```

## 5. Rotation forces `E` and `F` to vanish

Take an indecomposable summand `x` of `E`.  In `AS(w)` it lies on

```text
v -> x -> w.
```

It cannot be projective: its defect would give `ell(x)>=1+V`, contrary
to (7).  Put `y=tau x`.  Rotation gives

```text
y -> v,             w -> y.
```

Thus `y` occurs in the middle of `AS(v)`.  It is not the displayed `u`,
because `tau x=u=tau u` would give `x=u` by injectivity of `tau`, contrary
to `ell(x)<=V<U`.  It cannot be the displayed injective `I`, because an
injective is not in the image of `tau`.  Therefore `y` is a summand of
`F`, and `ell(y)<=V`.

The vertex `y` is not projective: the arrow `w->y` would give
`ell(y)>=1+W>V`.  Put `z=tau y`.  Rotation gives `z->w`, so `z` is a
summand of the middle of `AS(w)`.  It is not `u`, since then
`y=u` by `tau`-injectivity.  It is not `P`: since `tau I=P`,
`tau`-injectivity would give `y=I`, and the injective codefect
`i>=1+V` contradicts `ell(y)<=V`.  Hence `z` is a summand of `E`.

The mesh at `y` contains its predecessor `w`, and therefore

```text
ell(y)+ell(z) >= W.                                    (12)
```

But the occurrence of `y` in `F` and the occurrence of `z` in `E` are
two slots counted in the direct sum `E+F`, even if the modules happen to
be isomorphic.  From (7) and (11),

```text
ell(y)+ell(z) <= e+f <= V<W,
```

contradicting (12).  Thus `E=0`.

Conversely, any summand `y` of `F` is nonprojective (otherwise the arrow
`w->y` makes it longer than `W`).  Its translate `tau y` is a predecessor
of `w`; the displayed alternatives `P,u` are excluded exactly as above,
so `tau y` must lie in `E`.  Hence `E=0` also forces

```text
F=0.                                                   (13)
```

This proves explicitly that rotation pairs every possible `E/F` summand
with a slot in the opposite extra sum; no wall summand or displayed-term
collision was discarded.

## 6. The last middle `H` is impossible

Equations (7), (11), and (13) now say

```text
h=V.                                                   (14)
```

Also (5) gives `[P]=[u]-[H]`, so

```text
p=U-V.
```

The projective defect `p>=1+V` therefore gives

```text
U>=2V+1.                                               (15)
```

Let `x` be a summand of `H`; by (14), `ell(x)<=V`.  It cannot be
projective, since `u->x` would give `ell(x)>=1+U`.  Put `y=tau x`.
Rotation gives `y->u`, so `y` is a predecessor in `AS(u)`, hence is one
of `v,w` or a summand of `H`.

- If `y=v`, then `tau x=tau w`, so `x=w` by injectivity of `tau`, contrary
  to `W>V`.
- If `y=w`, then `x=v`; this would be a second `v` slot in `AS(u)`,
  contrary to the already proved full multiplicity `a=1`.
- Otherwise `y` is a summand of `H`, so `ell(y)<=V`.  (The possibility
  `y=u` is included here and immediately fails since `U>V`.)

Thus in every surviving case both `x` and `tau x` lie in the `H`-length
budget.  The mesh at `x` contains the predecessor `u`, so

```text
U <= ell(x)+ell(tau x) <= 2V,
```

contradicting (15).  Therefore `H=0`, which contradicts (14) because
`V>0`.  This proves that (D1) is not AR-realizable.

## 7. Cyclic-hook checker

I added this period-two exclusion as constraint `R11` in
`experiments/op-invariance/cyclic_hook_law_constrained_check.py`.  The
command

```text
bash tools/uv-run python experiments/op-invariance/cyclic_hook_law_constrained_check.py
```

now returns

```text
constrained rooted cyclic patterns checked: 5044;
non-terminating excluded (R8): 48; violations: 0
violation isomorphism classes: 0
non-(B) multi-hook patterns: 0
```

Thus the exact period-two gate found in the preceding audit is closed and
the constrained cyclic hook law has no remaining pattern.  This does not
settle the separate packet self/fold table or Lemma X''' gates in the
corank-four campaign.

## Proposed ledger changes

If the owner records this scoped progress, add the period-two completion of
Lemma X' / constraint R11 as `proved/agent`, citing this note.  The cyclic
hook law may be promoted to `proved/agent` only together with its already
recorded R1--R10 dependencies.  Do not promote the full corank-four theorem:
its packet self/fold and Lemma X''' gates are independent.
