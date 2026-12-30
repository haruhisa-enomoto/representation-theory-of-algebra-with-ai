# Six-candidate exclusion for the nondeep diamond

Date: 2026-09-06T15:45:49+09:00
Agent: Codex
Status: proved/agent — human repair; not yet Lean checked

## Scope and correction

This repairs the six exclusions in frozen Proposition 7.1(1),
`body.tex:4752–4783`, identified in the
[mathematical handoff](2026-09-06-145801-proposition-seven-one-six-candidate-handoff.md).
The already
Lean-checked D02 occurrence
leaves the possible extra relative-arrow types

```text
t→t, x→x, z→z, x→t, y→z, z→y,
```

and permits at most one of these types. We exclude all six below.

The printed z-loop tuple `(g,G,d,ε)` is not a crown:
`G=gd` already compares its first two rays. This is an incorrect
displayed obstruction, not merely a missing extendability check. Replace
it by `(b,d,ε,κg)`. For this and the reverse-arrow obstruction, work in
the proper quotient by `ω=abλb` and use a four-cycle Hom retraction.
No assertion that the displayed rays are extendable is needed.

The cross-arrow argument is also replaced. We prove directly that
`κg` and `dλ` are full. A relative arrow in either cross direction
would equal one of these two-factor composites. There is no orientation
exchange or unexplained exponent bound in this argument.

The result concerns the actual nondeep diamonds constructed in
Proposition 6.4. It does not assert that the three relations in an abstract
`LocalShapes.BoundedDiamond` alone imply every hypothesis used below.
Nor does this note prove Proposition 7.1(2) or (3), revise the manuscript,
or certify the rest of the paper.

## 1. Retain the endpoint data from Proposition 6.4

All products are written **left to right**. Work in the finite ray category
`P` of the mild zero-detecting setup. Its nonzero proper ray quotients
have representation-finite linearizations. On four distinct objects write

```text
a:t→y,  b:y→x,  g:t→z,  d:z→x,
λ:x→y,  κ:y→t,

ab=gd=G,       bλ=κa=q,       λκ=0.
```

All six arrows are relative to the full subcategory on these four objects.
The preceding construction supplies the following additional inputs:

- `G` is full and bitransit;
- `a,b` are bitransit;
- `ρ=λb` is the first corner parameter at `x`;
- `ω=Gρ=abλb≠0`.

These are inputs from the nondeep-contour construction, not consequences of
D02. In particular, do not use the later assertion that the six arrows
already generate the whole four-object category.

A full ray is the maximal ray in the endpoint-submodule chain of its
Hom-space. Source control, respectively target control, means that the
source, respectively target, corner acting on this full ray generates the
whole Hom-space. A bitransit ray has both controls. The endpoint calculus
used here is Claim 1 and frozen Lemma `lem:endpoint-valuation`,
`body.tex:475–545`.

For later use, a relative arrow between distinct selected objects is full.
Otherwise its endpoint normal form factors it as a full parallel ray times
a nonidentity endomorphism at one endpoint, contrary to relative
irreducibility. Consequently there is at most one relative arrow between
each ordered pair of distinct objects. A relative loop, if present, must
be the first corner parameter: any higher nonzero corner power already
factors into two nonidentity endomorphisms. There is at most one such loop
at each object as well.

Set `σ=aκ`. Associativity gives

```text
qb=bρ,       σa=aq,       σG=Gρ=ω.
```

The first equality is nonzero because `a(qb)=ω≠0`. Since `b` is
target-controlled and `ρ` is first, endpoint valuation, part (4), says
that `q` is the first corner parameter at `y`.
Similarly `aq≠0`, and target control of `a` applied to
`σa=aq` makes `σ` the first corner parameter at `t`.
The endomorphisms in these applications are nonidentity: each is a
product through a distinct object, and a product with a nonidentity factor
cannot be an identity in a ray category.

The zero relation supplies

```text
q² = bλκa = 0,
σ² = aκaκ = abλκ = 0,
ρ² = λbλb = λκab = 0,
λbλ = λκa = 0.
```

Thus the nonzero corner rays at `t,y,x` are exactly

```text
{1_t,σ},       {1_y,q},       {1_x,ρ}.
```

Fullness and endpoint control now give the complete lists

```text
P(t,y)\{0} = {a, aq},
P(y,x)\{0} = {b, bρ} = {b, qb},
P(t,x)\{0} = {G, ω}.
```

In each list the second ray is nonzero and differs from the first by
strict endpoint valuation.

It follows already that neither endpoint has a relative loop. The only
candidate at `t` is `σ=aκ`, and the only candidate at `x` is
`ρ=λb`; each factors through `y` into two nonidentity rays.
This classifies arbitrary relative loops, rather than only the parameters
chosen in the construction.

## 2. Control on the lower arm

We need source control of `g` and target control of `d`.
Here is a proof before any extra-arrow classification. It uses only the
endpoint data above and the preceding opposite-control bound: if full
arrows `g:t→z` and `d:z→x` have only target control and only source
control, respectively, and `τ` is the first parameter at `z`, then

```text
gτ²=0  or  τ²d=0.
```

This is frozen Lemma 4.2, not a consequence of Proposition 7.1.

Suppose first that `d` lacks target control. It has source control, and
`dρ≠0` because `g(dρ)=ω`. Endpoint valuation writes

```text
dρ=τ^e d,       e≥2.
```

Indeed exponent one would make both endpoint actions generate the first
effective layer, hence make `d` target-controlled.

If `g` has source control, nonvanishing of `gτ^e d` implies
`gτ≠0`, so `gτ=σ^f g` for some `f≥1`. Hence

```text
ω=gτ^e d=σ^(ef)G=0,
```

contrary to `σ²=0` and `e≥2`. If `g` lacks source control, the
opposite-control bound instead kills `gτ^e d`. Both possibilities are
impossible, so `d` is target-controlled.

Suppose next that `g` lacks source control. The nonzero equality
`σG=ω` gives `σg≠0`, and endpoint valuation yields

```text
σg=gτ^e,       e≥2.
```

Since `d` is target-controlled and `gτ^e d≠0`, write
`τd=dρ^f` with `f≥1`. Then

```text
ω=gτ^e d=Gρ^(ef)=0,
```

again impossible. Thus `g` is source-controlled.

In particular, for every nonidentity endomorphism ray `v:z→z`,

```text
vd≠0  ⇒  vd=dρ,
gv≠0  ⇒  gv=σg.
```

There is only one nonzero lower layer in the relevant controlling
endpoint chain. A nonidentity endpoint insertion cannot preserve a full
ray.

For provenance, the general terminal-control proof was already supplied in
[the no-loop port note, Section 1](2026-08-27-072230-no-loop-return-forces-bitransit-port.md)
and
compiled in the upper-arrow checkpoint.
The square-zero proof above states the exact specialization needed here.

## 3. Both cross-return rays are full

Put

```text
K=κg:y→z,       L=dλ:z→y.
```

They are nonzero since

```text
Kd=qb≠0,       gL=aq≠0,       aKd=gLb=ω.
```

Suppose `K` is not full, and choose the unique full ray `H:y→z`.
Endpoint normal form, on whichever endpoint controls this Hom-space,
gives one of

```text
K=qH,       K=Hv
```

with `v:z→z` nonidentity. Higher positive powers at `y` vanish.

If `K=qH`, the nonzero product `Kd` forces `Hd≠0`.
The list for `P(y,x)` makes `Hd` either `b` or `bρ`.
The former factors the relative arrow `b` through `z`, so
`Hd=bρ`. Therefore

```text
Kd=qHd=qbρ=q²b=0,
```

a contradiction. If `K=Hv`, nonvanishing forces `vd≠0`.
Section 2 gives `vd=dρ`. Again `Hd≠0` and relative
irreducibility of `b` give `Hd=bρ`, so

```text
Kd=Hvd=(Hd)ρ=bρ²=0.
```

Thus `K` is full.

For completeness, prove the reverse direction without exchanging the two
arms. If `L` is not full, choose full `H:z→y` and write

```text
L=vH       or       L=Hq
```

with `v:z→z` nonidentity. In the first case `gL≠0` gives
`gv≠0`, hence `gv=σg`. Also `gH≠0`; the list for
`P(t,y)` and relative irreducibility of `a` force `gH=aq`.
Consequently `gL=σaq=aq²=0`. In the second case the same list
and irreducibility give `gH=aq` directly, and again
`gL=aq²=0`. Both contradict `gL≠0`; therefore `L` is full.

Now an additional relative arrow `c:y→z` would be full, hence equal
to `K=κg`, which factors through `t`. An additional relative
arrow `c:z→y` would equal `L=dλ`, which factors through `x`.
These are contradictions. Both cross-arrow types are excluded.

## 4. The four-cycle obstruction and the quotient guard

We use the following elementary special case of split-Hom transfer.
Take four distinct occurrence vertices `u⁺,v⁺,w⁻,s⁻`, with one arrow
from each plus vertex to each minus vertex. There are no paths of length
two. Map its four arrows to nonzero nonidentity rays in a ray category
`R`. The occurrence vertices need not have distinct images.

Suppose each pair of arrow images with a common source, and each pair
with a common target, is incomparable in both directions by ray
factorization. Then coefficient projection onto the four arrow images and
the four occurrence identities is a natural Hom-bifunctor retraction.

Here is the entire naturality check. For composition with one source arrow,
an output in a different arrow coordinate would express one of the two
common-endpoint arrow images as a factor of the other, which is excluded.
An output in the same arrow coordinate forces the ambient remaining factor
to be the identity by nonzero ray cancellation. An output in an identity
coordinate is impossible with a nonidentity factor. These alternatives
exhaust every nonzero source Hom-space; zero coordinates give zero on
both sides. The dual check covers composition on the other side.
There are no longer source paths to check.

The source is representation-infinite over our infinite field: put
dimension one at each occurrence vertex, assign value one to three edges
forming a spanning tree, and assign `c∈k×` to the fourth. Each
endomorphism is a common scalar, so the representation is indecomposable.
The three normalized edges force an isomorphism to have the same scalar at
all vertices, after which the fourth edge preserves `c`. This is an
infinite family of pairwise nonisomorphic indecomposables. Split-Hom
transfer therefore excludes this occurrence in a representation-finite
`kR`. This uses neither ray extendability nor a zigzag theorem for
mild categories.

For both remaining cases put

```text
Q=P/⟨ω⟩,       ω=Gρ=σG≠0.
```

The principal ray ideal is nonzero and proper. In particular it contains
no identity: a factorization of an identity through the nonidentity ray
`ω:t→x` would make that ray invertible. Mildness gives
representation-finiteness of `kQ`.

Every proper nonzero factor of `ω` survives in `Q`.
Indeed if `ω=l r n` with at least one nonidentity outside factor and
`r=uωv`, then `ω=(lu)ω(vn)`. At least one of the resulting
endpoint endomorphisms is nonidentity. Iterating this equality and using
nilpotence of that corner radical gives `ω=0`, a contradiction.
A Rees quotient of rays creates no new nonzero factorizations: equality
between surviving nonzero rays in `Q` is their original equality in
`P`. Thus all comparisons may be checked in `P` and then descended.

## 5. No reverse relative arrow

Suppose `h:x→t` is relative. It is full by Section 1; relative
irreducibility already suffices for the comparisons involving `h`.

Consider the four-cycle with cyclic arrow list

```text
σ:t→t,       G:t→x,       ρ:x→x,       h:x→t.
```

Its occurrence vertices are `t⁺,x⁺,t⁻,x⁻`.
We check both comparisons for all four adjacent pairs in `P`.

1. For `σ,G`, an equality `G=σu` contradicts fullness of `G`.
   If `σ=Gv`, then `aκ=abv≠0`; cancelling `a` gives
   `κ=bv`, contrary to relative irreducibility of `κ` through `x`.

2. For `G,ρ`, an equality `G=uρ` contradicts fullness of `G`.
   If `ρ=vG`, then `λb=vab≠0`; cancelling `b` gives
   `λ=va`, contrary to relative irreducibility of `λ` through `t`.

3. For `ρ,h`, the equality `h=ρu` contradicts relativity of `h`.
   In `ρ=hu`, the ray `u:t→x` is either `G` or `ω`.
   The first case is excluded in item 2. In the second,
   `ρ=hGρ≠0`; cancelling `ρ` gives `hG=1_x`, impossible
   for a product of nonidentity rays.

4. For `h,σ`, the equality `h=uσ` contradicts relativity of `h`.
   In `σ=uh`, again `u:t→x` is `G` or `ω`.
   The first case is excluded in item 1. In the second,
   `σ=σGh≠0`; cancelling `σ` gives `Gh=1_t`, impossible.

The rays `σ,G,ρ` survive in `Q` as proper factors of
`ω=σG=Gρ`. The ray `h` also survives: if `h=fωu`,
then

```text
h=(fa)(qb u)
```

factors through `y`, with both factors nonidentity since their endpoints
are respectively `x→y` and `y→t`. This contradicts relativity of
`h`. The four-cycle therefore survives with all incomparabilities in
`Q`, contradicting Section 4.

## 6. No loop at the lower internal object

Suppose `ε:z→z` is a relative loop. The D02 at-most-one-type result,
together with uniqueness of a relative arrow of each type, says that the
complete relative-arrow list on our four objects is now the six base
arrows and `ε`.

First we need the entire Hom-space statement

```text
P(x,z)={0}.
```

A nonzero ray in this Hom-space has a stable path factorization in the
relative quiver. Its first arrow must be `λ:x→y`. At `y` the
next arrow is either `κ` or `b`. The former gives the zero prefix
`λκ`. After the latter we are back at `x`, still not at `z`,
so the next arrow must again be `λ`, giving the zero prefix
`λbλ`. No such stable path exists. This uses only the relative-arrow
list, not the claimed local multiplication table.

Use the corrected four-cycle

```text
b:y→x,       d:z→x,       ε:z→z,       K=κg:y→z.
```

Its occurrence vertices are `y⁺,z⁺,x⁻,z⁻`.
All comparisons in `P` are as follows.

1. An equality `b=ud` or `d=ub` factors the relative arrow on the
   left through the other selected source, which is impossible.

2. The equality `d=εu` contradicts relativity of `d`.
   The equality `ε=du` requires a nonzero `u:x→z`, which does
   not exist.

3. The equality `ε=uK` contradicts relativity of `ε` through `y`.
   The equality `K=uε` contradicts fullness of `K`: a nonidentity
   target endomorphism cannot produce a full ray.

4. The equality `b=Ku` contradicts relativity of `b` through `z`.
   The equality `K=bu` again requires a nonzero `u:x→z`.

The rays `b,d,K` survive in `Q`, since

```text
ω=(aq)b=(σg)d=aKd
```

exhibits each as a proper factor. The loop `ε` survives as well:
`ε=fωu` would give `ε=(fa)(qb u)`, a factorization through
`y` into two nonidentity rays. The four-cycle survives in the
representation-finite quotient and contradicts Section 4. This excludes
the last candidate.

## 7. Formalization boundary and provenance

The intended dependency order is:

1. Preserve the Proposition 6.4 first-parameter, control, and nonvanishing
   data together with the six-arrow bounded-diamond record.
2. Derive the three square-zero corner parameters, the three two-layer
   Hom lists, and the lower-arm endpoint controls.
3. Prove fullness of `K,L`; exclude the endpoint loops and cross-arrows.
4. Prove the four-cycle retraction criterion, or instantiate an existing
   equivalent split-Hom endpoint.
5. Apply the two explicit quotient occurrences above; use D02's pair
   exclusion only to obtain the complete relative-arrow list in Section 6.

The
bounded-diamond packaging checkpoint
explains why the current record alone is too small for step 1:
`RelativeDiamondData.toBoundedDiamond` retains the relative arrows and
three relations, but forgets the first parameters and `ω≠0`.
The caller has these data before packaging and should retain them.
This is not a new assumption on the diamonds in Proposition 7.1.

For the reverse-arrow case, the already compiled
`A24.Projective.reverseComposite_eq_zero` is also available. Despite its
name, its reverse ray is arbitrary; the caller previously instantiated it
with `λκ`. Its use still requires the actual full common ray,
endpoint-parameter/control data and target-parameter no-factor hypothesis.
Section 5 supplies the latter directly by cancellation. One can use that
endpoint instead of formalizing a second copy of the four-cycle argument.

The earlier
[clean-diamond note, Sections 2.2–2.3](2026-08-27-105841-clean-diamonds-and-private-correction-carriers.md)
already proposed the correct lower-loop tuple `(b,d,ε,κg)` and an
endpoint-layer argument for a cross-arrow. The present proof supplies the
fullness, all eight comparisons in each cycle, the path argument for
`P(x,z)=0`, and quotient survival. It replaces reliance on
extendability with an explicit source of infinite representation type.

## Canonical implications

- The six-candidate obligation from the handoff is repaired at
  `proved/agent` level for the actual nondeep diamonds of Proposition 6.4.
  Together with the checked D02 boundary, this closes the human proof of
  Proposition 7.1(1)'s no-additional-relative-arrow assertion.
- The displayed z-loop crown in the frozen paper must be replaced, not
  merely supplemented with an extendability sentence.
- The formalization still needs to adopt and check this proof. The frozen
  manuscript and Lean files have not been edited by this repair.
- The earlier A27 cancellation repair has meanwhile been
  compiled;
  it is not the current open formalization boundary.
