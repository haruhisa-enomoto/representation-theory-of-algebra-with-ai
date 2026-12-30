# Constructing the two long-arm windows

Date: 2026-09-07T00:05:30+09:00
Agent: Codex
Status: proved/agent — human attachment repair; not yet Lean checked

## Statement and scope

This supplies the path-to-window attachment requested in the
[Proposition 7.1(2) handoff](2026-09-06-233410-long-arm-path-to-window-attachment-handoff.md),
at frozen `body.tex:4786–4795`.

Work in the manuscript's mild zero-detecting setting. Let `p,q:t→x`
be a residual nondeep essential contour, with distinct endpoints, common
full ray `G`, simple internally disjoint sides, and full proper
segments. If either side has at least two internal vertices, then it
constructively supplies an instance of
`LongArmObstruction.Alternative`: either two exact directed windows with
the absent-or-isolated reverse branch, or two exact returning windows.
The already checked
long-arm alternative theorem
then gives a contradiction. Consequently neither side has a second internal
vertex.

The proof below constructs the windows independently, before comparing
them. Their orientations agree because the corner at a fixed shared
internal object cannot be both trivial and nontrivial. The return equations
follow by cancellation from the common first endpoint parameters. Neither
claim is inferred merely from overlapping quiver pictures.

All products below are written left to right. Paths and their ray values
are distinguished where it matters. No equality of chosen ordinary-algebra
representatives is asserted.

This repairs the opening attachment in Proposition 7.1(2), not the
diamond-overlap classification in Proposition 7.1(3). No manuscript or Lean
file is changed by this note.

## 1. Two earlier path facts and the relative-cut lemma

Retain that `G` is full and nondeep. These hypotheses are supplied by
the residual-contour reduction, but are not fields of the bare
`LocalShapes.DiamondConfiguration` record.

We use two results established before Proposition 6.4.

1. Every stable path with ray `G` is simple. If one were nonsimple,
   the repeated-vertex lemma would express its ray as a strictly positive
   endpoint-parameter layer of a full generator, contradicting fullness.
   This is already the Lean theorem
   `LocalShapes.full_nonDeep_path_isSimple` in
   `ObstructionSources/A17BridgeConnectingPath.lean`.

2. The two sides of a nondeep essential contour have no common internal
   object even after proper interlacement replacements.
   This is the saturated statement
   `CommonCutBridge.not_haveCommonInternalObject_of_nondeep`, not
   merely disjointness of the originally displayed interiors.

For human provenance see the
[nonsimple-path migration proof](2026-08-27-061935-nonsimple-paths-migrate-to-endpoints.md)
and the
[full residual-ray reduction](2026-08-27-065726-simple-side-endpoint-power-exclusion.md).
The latter explicitly applies the first fact to every stable representative
of `G`.

Here is the missing elementary consequence.

**Relative-cut lemma.** Select finitely many vertices from the two original
sides, including `t,x`. Let `e` be a nonempty proper segment of one
side whose open interior contains no selected vertex. Its ray is a
relative arrow in the full subcategory on the selected vertices.

To prove this, suppose its ray factors as `e=fh`, where `f,h`
are nonidentity rays and their common intermediate object `v` is
selected. Choose nonempty stable ordinary paths for `f,h` and replace
the segment `e` by their concatenation. The resulting whole path
`p'` still has nonzero ray `G`. The replacement is inside a
nonempty outside context because `e` is proper, so `p'` is
properly interlaced with the original side.

If `v` lies on that same original side, it is outside the open segment
or is a segment endpoint. In the first case the new whole path visits
`v` both in the replacement and in the unchanged context. In the
endpoint case one factor is a nonidentity endomorphism and its nonempty
stable expansion repeats that endpoint. Either case makes `p'`
nonsimple, contradicting fact 1.

Otherwise `v` is an internal vertex of the other side. The replacement
makes it internal on `p'` too. This contradicts fact 2, since `p'`
remains in the original side's interlacement class. These cases exhaust the
selected objects. Therefore no such factorization exists.

This proof treats all possible intermediate selected objects, including
the segment endpoints; it does not equate fullness with relative
irreducibility. Fullness of the original segment is separately supplied
by the residual path data.

## 2. Choose the cuts and construct both exact windows

After exchanging the two contour sides if necessary, choose consecutive
internal vertices `u,v` on `p`. Thus the segment between them is
one ordinary ray-quiver arrow. Choose any internal vertex `w` on
`q`. Such a vertex exists: a one-arrow side could not be essentially
equipollent to another path, by irreducibility.

Write the path decompositions and their ray values as

```text
p = A · R · B,            q = C · D,

α=ray(A):t→u,             r=ray(R):u→v,
β=ray(B):v→x,             γ=ray(C):t→w,
δ=ray(D):w→x,

αrβ=γδ=G≠0.
```

All four outside paths `A,B,C,D` are nonempty, and `R` has
length one. Simplicity and internal disjointness make `t,u,v,w,x`
pairwise distinct.

The first cut keeps `u,w`, and the second keeps `v,w`:

| Window | Object set | First forward arm | Other forward arm |
| --- | --- | --- | --- |
| Left | `{t,u,w,x}` | `α · (rβ)` | `γ · δ` |
| Right | `{t,v,w,x}` | `(αr) · β` | `γ · δ` |

Every displayed forward factor is a full proper segment. Section 1 proves
that all four factors in each row are relative arrows for that row's
object set. The common ray remains the original full nondeep `G`.
Thus apply the Proposition 6.4 construction separately to the two rows,
allowing exchange of the two arms.

Grouping paths introduces no new assumption of essentiality. An
interlacement of the grouped relative paths would lift to an
interlacement of `p,q`: expand every nonzero relative ray by a stable
ordinary path, using the displayed segments for the four original
factors. A nonidentity outside ray has a nonempty expansion, so each
proper replacement remains proper. Such an interlacement is impossible.

For each constructed window retain the following outputs, in its own
roles `t,y,z,x`:

```text
a:t→y, b:y→x, g:t→z, d:z→x,
λ:x→y, κ:y→t,

ab=gd=G,       bλ=κa,       λκ=0,
σ=aκ,         ρ=λb,         Gρ≠0.
```

Here `a,b` are bitransit, and `σ,ρ` are the first corner
parameter rays at the actual objects `t,x`. The first parameter at a
fixed corner is unique as a ray, independently of representative choices.
Consequently the two constructions have the same `σ` and the same
`ρ`; write `ω=Gρ≠0` for their common nonzero next layer.

Any dualization used inside the completion proof can be transported back
before comparing windows. The bounded-diamond presentation is self-dual:
reverse the products and exchange `t,x`, `a,b`, `g,d`, and
`λ,κ`. Its three relations retain the displayed form. We may
therefore keep the original direction `t→x` in both rows.

The repaired Proposition 7.1(1) applies to each row, with exactly these
retained inputs. It excludes every additional relative arrow on that
row's four objects. Stable relative-path factorization now makes the D01
evaluation functor full. The nonzero image of `ω`, together with
D01's context-separation/minimal-ideal argument, makes it faithful.
Thus each row is an actual `D01.ExactBoundedDiamond`, not just a
six-arrow relation diagram.

This use of Proposition 7.1(1) is noncircular: its
[six-candidate proof](2026-09-06-154549-six-candidate-diamond-exclusion-repair.md)
needs no long-arm exclusion. Its
compiled ingredient checkpoint
and
six-case assembly
record the retained-data interface.

## 3. The return orientation is determined by the shared corner

In the exact D01 window the returning internal object `y` has
corner rays `{0,1_y,bλ}`, with `bλ≠0,1_y`, whereas the
plain internal object `z` has only `{0,1_z}`.

These are the actual ambient corner Hom-sets, since the window is a full
subcategory and the D01 functor is full and faithful. In particular, the
corner at the shared object `w` is independent of which cut is used.

If `w` is returning in one window and plain in the other, the first
window supplies a nonzero nonidentity endomorphism at `w` and the
second says no such endomorphism exists. Contradiction. Thus there are
exactly two possibilities:

- `w` is returning in both, and `u,v` are plain in their respective
  windows: the directed A28 case;
- `w` is plain in both, and `u,v` are returning: the returning A29
  case.

No claim about an unspecified supplementary arrow is needed to rule out
an orientation switch.

## 4. All overlap equations

### 4.1 Directed case

Rename `w=y, u=z₁, v=z₂`. Use `a=γ, b=δ, g=α, d=β`.
The two windows have

```text
left:   (a, b, g,  rd, λ₁, κ₁),
right:  (a, b, gr, d,  λ₂, κ₂).
```

The four first-parameter equalities are

```text
λ₁b=ρ=λ₂b,             aκ₁=σ=aκ₂.
```

Nonzero ray cancellation gives `λ₁=λ₂` and `κ₁=κ₂`.
Thus the four shared arrows `a,b,λ,κ` agree. The remaining
equations are the literal path-cut equalities

```text
right.g=left.g · r,       left.d=r · right.d.
```

With `long=r`, these are all the fields of
`A28.OverlappingWindows.DirectedGeometry`. Its two exactness
fields were proved in Section 2.

### 4.2 Returning case

Rename `u=y₁, v=y₂, w=z`, and set
`a=α, b=β, g=γ, d=δ`. The forward data are

```text
left:   (a,  rb, g, d, λ₁, κ₁),
right:  (ar, b,  g, d, λ₂, κ₂).
```

The shared lower arrows agree literally. The endpoint equations give

```text
aκ₁=σ=(ar)κ₂,
λ₁(rb)=ρ=λ₂b.
```

Both displayed values are nonzero. Cancel `a` in the first and
`b` in the second to obtain

```text
κ₁=rκ₂,       λ₂=λ₁r.
```

Consequently, writing `κ=κ₂` and `λ=λ₁`, all four
required connecting equations are

```text
right.a=left.a · r,          left.b=r · right.b,
right.λ=left.λ · r,          left.κ=r · right.κ.
```

These are exactly the fields of
`A29.OverlappingWindows.ReturningGeometry`. Again both exactness
fields are already available.

The left-window commutation relation also gives

```text
r b λ = r κ a ≠0.
```

Cancelling `r`, put

```text
h=bλ=κa:y₂→y₁.
```

The two nonzero radical corner rays are `rh` at `y₁` and
`hr` at `y₂`. This identifies the reverse layer used below
without a separate choice.

## 5. Exhaust the relative arrows on the five objects

Let `S={t,u,v,w,x}`. Every ordered pair in `S×S` except
`(u,v)` and `(v,u)` belongs to at least one of the two windows.
This includes all five loop slots.

An `S`-relative arrow whose endpoints belong to one window is also
relative for that smaller object set: a forbidden factorization in the
window would already be a forbidden factorization through `S`.
Exact D01 therefore identifies it with one of that window's six arrows.

In the directed case discard `gr` and `rd` from this list,
since each factors through the newly selected object. The remaining visible
rays are `a,b,g,d,λ,κ`. In the returning case discard
`ar,rb,λr,rκ` for the same reason; the remaining visible rays are
again `a,b,g,d,λ,κ`.

The forward connecting slot contains the actual ordinary arrow `r`,
so `r` is `S`-relative. A relative arrow between distinct objects
is full: otherwise its endpoint normal form factors it through a positive
endpoint endomorphism. Uniqueness of the full ray in a nonzero Hom-space
therefore excludes a second relative arrow parallel to `r`. The
same observation gives at most one relative arrow in the reverse slot.

This proves that the sole possible extra relative-arrow type is
`s:v→u`, rather than leaving both cross-window directions open.

For completeness, the six displayed visible rays really are
`S`-relative as well. For the forward segments `a,b,g,d`, use
the relative-cut lemma with all five objects selected. In the directed
case the source, target, and any proposed intermediate object for a
factorization of `λ` or `κ` lie together in one window, which
excludes it. In the returning case the only new possible intermediate
object for `λ:x→y₁` is `y₂`. Exactness of the right window
says that every nonzero ray `x→y₂` is `λ₂=λr`.
Thus a factorization would read `λ=λr f`, and cancellation
would give `rf=1`, impossible. For `κ:y₂→t`, the sole new
intermediate object is `y₁`; exactness gives
`P(y₁,t) ∖ {0}={κ₁}={rκ}`. A factorization
`κ=f rκ` would give `fr=1`. This is equally impossible.

## 6. The reverse-slot alternatives

### 6.1 Directed: absent or isolated

Use the common principal quotient

```text
Q=P/⟨G⟩.
```

This is the quotient for A28/A29, not the quotient by `ω` used in
the earlier six-candidate exclusion. The ray `G≠0` is
noninvertible, so its ideal is nonzero and contains no identity. Mildness
makes `kQ` representation-finite.

The connecting ray `r` survives as a proper factor of
`G=grd`. A Rees quotient makes no new nonzero factorizations or
identities. Hence its image `r̄` is still relative on the five
quotient objects. Conversely, a surviving ray which was not relative on
`S` cannot become relative: every factor in a nonzero factorization
survives with it. Thus the relative-arrow exhaustion of Section 5 descends
to `Q`.

If there is no relative arrow `z₂→z₁` in `Q`, the two
fields of `DirectedGeometry.NoReverseBranch` are now proved.

Otherwise choose such an arrow `s`. The corners at `z₁,z₂`
have no nonidentity nonzero ray already in `P`, by their exact
plain-window tables. The same holds in `Q`. Neither `r̄s`
nor `s r̄` can be an identity, since an invertible product would
make `r̄` invertible. Therefore

```text
r̄s=0,       s r̄=0.
```

Together with the choice of a nonzero relative `s`, these are precisely
`DirectedGeometry.IsolatedReverse` and
`DirectedGeometry.IsolatedReverseBranch`. No further coefficient
or presentation condition is part of this branch interface.

The stronger isolation description also follows. The reverse slot has at
most one nonzero ray, since both original endpoint corners are fields and
endpoint-uniseriality makes their Hom-space at most one-dimensional.
In the complete five-object relative quiver the only arrow entering
`z₂` is `r̄`, and the only arrow leaving `z₁` is
`r̄`. Every relative path of length at least two containing
`s` therefore contains `r̄s` or `s r̄` and vanishes.
This is exactly the isolated extra layer handled by the checked
26-class A28 realization.

### 6.2 Returning: no supplementary reverse arrow

The checked returning contradiction needs only the two exact windows;
absence of a supplementary arrow is not a field of
`LongArmObstruction.ReturningCase`. Nevertheless it follows from
the constructed data, as requested in the handoff.

Work first in `P`. Suppose `s:y₂→y₁` is `S`-relative.
Section 4 supplies `h=bλ=κa` with `rh≠0` and `hr≠0`.
If `rs≠0`, the exact corner at `y₁` makes
`rs=rh`, since the product is nonidentity. Cancellation gives
`s=h`, contrary to relativity of `s` and the factorization
`h=κa` through `t`. Thus `rs=0`. The exact corner at
`y₂` gives `sr=0` in the same way.

The corner radicals at the source and target of `s` have first
rays `hr` and `rh`. Associativity gives

```text
(hr)s=h(rs)=0,       s(rh)=(sr)h=0.
```

The relative arrow `s` is full. Endpoint normal form expresses the
nonzero parallel ray `h` as `s`, as `(hr)^i s`, or
as `s(rh)^j`, with positive exponents in the last two cases.
The first contradicts relativity of `s`; the other two vanish by the
displayed equations. This excludes `s` in `P`, and the
nonzero-factorization reflection above excludes a new such relative arrow
in `Q` as well.

## 7. Attachment and formalization order

The construction now returns the required alternative.

- If `w` has a nontrivial corner, Section 4.1 supplies the directed
  geometry and both exact windows. Section 6.1 supplies its absent or
  isolated completion, giving `LongArmObstruction.DirectedCase`.
- If `w` has a trivial corner, Section 4.2 supplies the returning
  geometry and both exact windows, giving
  `LongArmObstruction.ReturningCase`.

Apply `LongArmObstruction.false_of_alternative_of_mild`.
Its directed branch already includes the opposite-linearization
representation-finiteness transport, and its returning branch already
uses the smaller direct A29 occurrence. Those checked arguments need not
be rebuilt.

A suitable implementation order is:

1. Retain fullness and nondeepness of the original common ray together with
   `DiamondConfiguration`. Derive the two path facts in Section 1 from
   their existing endpoints.
2. Implement the relative-cut lemma and choose adjacent ordinary path
   vertices, not merely two unspecified grouped positions.
3. Run the Proposition 6.4 completion twice, retaining first-parameter
   identities and `Gρ≠0`; apply the repaired Proposition 7.1(1)
   separately to obtain both exact D01 windows.
4. Compare the corner at `w`, then use the explicit cancellation
   equations in Section 4 to construct the appropriate geometry.
5. In the directed case, prove quotient survival and relativity of
   `r` and split on existence of a reverse relative arrow. The two
   scalar corners supply its zero products immediately.
6. Invoke the existing alternative contradiction. Section 6.2 may be
   formalized separately for the complete returning-quiver assertion.

This order makes no use of Proposition 7.1(2) in constructing the windows,
proving their exactness, or ruling out an orientation switch. The
five-object normal-form and coefficient calculations are used only after
the complete geometric input has been constructed.

## Canonical implications

- The path-to-window handoff has a complete `proved/agent` attachment
  proof for the actual full nondeep residual-contour data.
- Together with the already checked alternative contradiction, it repairs
  the human argument excluding a second internal vertex in Proposition
  7.1(2).
- The frozen opening should be replaced by a path-cut lemma, the corner
  argument for orientation, and the displayed return-cancellation equations.
  The earlier assertion about supplementary arrows alone does not establish
  these facts.
- Adoption and Lean checking of this new attachment remain outstanding.
  The existing A28/A29 results and the six-candidate repair retain their
  compiled scope. No new computation or `data/` artifact was produced.
