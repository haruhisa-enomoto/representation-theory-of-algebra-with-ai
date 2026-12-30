# A27 coefficient naturality by one-arrow cancellation

Date: 2026-09-06T06:16:29+09:00
Agent: Codex
Status: proved/agent — human repair; the new reduction is not yet Lean checked

## The repaired implication

For the exact eight-object source A27, the already established relative-arrow
hypotheses, path survival, diamond relation, and four residual crown
exclusions imply that coefficient projection is a natural Hom retraction.
More strongly, every nonzero equality

```text
F(p) θ F(s) = F(r)
```

with `p,s,r` source path classes and `θ` an arbitrary typed ambient nonzero
ray has a middle source path class `c` satisfying

```text
F(c)=θ,                  p c s=r.                         (L)
```

Consequently no bad triple can have a nonzero output coefficient. This closes
the exact implication requested in the
[A27 handoff](2026-09-05-235309-a27-relation-source-coefficient-handoff.md),
at frozen `body.tex:1132–1148,4542–4551`.

The proof checks one source arrow at a time, in both variables. It does not
apply the tree criterion to a non-tree source, and it does not identify the
ten maximal branch tests with all bad triples. The source infinitude proof,
the four crowns, and the earlier fold/bridge repairs are unchanged.

## 1. Exact source, target, and hypotheses

Products in this note are read from left to right, in manuscript orientation.
Let `R` be the target ray category. We use its established cancellation of
parallel factors in a nonzero product, and the fact that a product with a
nonidentity factor cannot be an identity. In the intended application,
`R=P/⟨Gρ⟩` is the already chosen proper quotient. No new quotient is taken.

There are four distinct ambient objects `t,y,z,x` and six nonzero rays

```text
a:t→y,  g:t→z,  b:y→x,  d:z→x,  λ:x→y,  m:z→t.
```

All six are relative arrows in the full subcategory on `{t,y,z,x}`.
In particular, none can factor through two nonidentity rays with intermediate
object in that set. Put

```text
G=ab=gd,                  q=bλ.
```

The occurrence has source `S=kQ/(a₁b₂−g₁d₁)`, with these eight arrows:

| Source arrow | Ambient value |
| --- | --- |
| `b₁:y₁→x₁` | `b` |
| `λ₁:x₁→y₀` | `λ` |
| `b₂:y₀→x₀` | `b` |
| `a₁:t₀→y₀` | `a` |
| `g₁:t₀→z₀` | `g` |
| `d₁:z₀→x₀` | `d` |
| `m₁:z₀→t₁` | `m` |
| `g₂:t₁→z₁` | `g` |

The object map forgets subscripts. Every source path has nonzero image.
Equivalently, in addition to the six arrow values, the required products are

```text
bλ, λb, ab=gd, gm, mg, bλb, gmg ≠ 0.                     (N)
```

Thus the assignments define a functor `F:S→kR` sending every chosen nonzero
path class to a literal ray-basis vector.

The four residual equations have already been excluded by C06–C09. We use
them in the following exact form, for all rays with the indicated types:

```text
(E1)  q ≠ h a       for h:y→t;
(E2)  q b ≠ e d     for e:y→z;
(E3)  m g ≠ d h     for h:x→z;
(E4)  g m g ≠ a e   for e:y→z.
```

The argument below needs no other crown, endpoint-layer, fullness, or
extendability assertion. In particular, it does not use the further ambient
equation `dλ=ma` except through the already supplied proof of (E1)–(E4).

## 2. Path classes and the recovery problem

The complete nonzero source basis consists of:

- eight identities;
- the eight arrows in the table;
- five length-two classes
  `b₁λ₁`, `λ₁b₂`, `D=[a₁b₂]=[g₁d₁]`, `g₁m₁`, `m₁g₂`;
- two length-three classes `b₁λ₁b₂` and `g₁m₁g₂`.

Every composable product of path classes is another nonzero path class.
There is at most one class between any ordered pair of vertices. Only `D`
has two raw path representatives. It has neither a nontrivial prefix into
`t₀` nor a nontrivial suffix out of `x₀`, so the relation creates no longer
ambiguous paths.

We first prove two recovery statements for an arbitrary ambient ray `θ`:

```text
Left:   e:i→u an arrow, r:i→v a path class,
        F(e)θ=F(r)≠0
        ⇒ r=e c for a source class c:u→v, with θ=F(c).

Right:  e:v→j an arrow, r:u→j a path class,
        θF(e)=F(r)≠0
        ⇒ r=c e for a source class c:u→v, with θ=F(c).
```

An identity output is impossible because `F(e)` is nonidentity. If `r`
has a representative beginning with `e`, write its class as `e c`.
Nonzero ray cancellation in `F(e)θ=F(e)F(c)` gives `θ=F(c)`.
The right-hand version uses a representative ending with `e` and cancels
on the right. Here `c` is allowed to be an identity.

The diamond cases must be treated by their appropriate representatives,
not by insisting on one fixed raw normal word. They are precisely:

| Recovery side | Arrow `e` | Output | Recovered `c` |
| --- | --- | --- | --- |
| Left | `a₁` | `D` | `b₂` |
| Left | `g₁` | `D` | `d₁` |
| Right | `b₂` | `D` | `a₁` |
| Right | `d₁` | `D` | `g₁` |

For example, `gθ=G=gd≠0` forces `θ=d`; likewise
`θb=G=ab≠0` forces `θ=a`. These are good source squares. The four
internal witnesses are not forbidden factorizations: cancellation proves
that any ambient witness in the relevant square is exactly the source one.

It remains to exclude output classes with no representative beginning or
ending with the specified arrow. Sections 3 and 4 list all of them.

## 3. All seven exceptional left cases

Only `t₀` and `z₀` have two outgoing arrows. From `t₀`, the nonidentity
output classes are

```text
a₁, g₁, D, g₁m₁, g₁m₁g₂;
```

from `z₀`, they are `d₁,m₁,m₁g₂`. At every other source of an arrow,
each positive path starts with its unique outgoing arrow. After the
compatible cases of Section 2, the complete list is therefore:

| `e` | Output `r` | Assumed ambient equality | Contradiction |
| --- | --- | --- | --- |
| `a₁` | `g₁` | `aθ=g` | `gmg=a(θmg)`, forbidden by (E4) |
| `a₁` | `g₁m₁` | `aθ=gm` | `gmg=a(θg)`, forbidden by (E4) |
| `a₁` | `g₁m₁g₂` | `aθ=gmg` | (E4) directly |
| `g₁` | `a₁` | `gθ=a` | Relative irreducibility of `a` |
| `d₁` | `m₁` | `dθ=m` | `mg=d(θg)`, forbidden by (E3) |
| `d₁` | `m₁g₂` | `dθ=mg` | (E3) directly |
| `m₁` | `d₁` | `mθ=d` | Relative irreducibility of `d` |

The two irreducibility applications are fully typed. In `gθ=a`, one has
`θ:z→y`, and the factorization of `a` passes through `z`. The objects
`z,y` are distinct, so `θ` is nonidentity; `g` is nonidentity as well.
In `mθ=d`, one has `θ:t→x`, giving a two-nonidentity factorization of
`d` through `t`. Both intermediate objects belong to the chosen full
subcategory.

All extending products in the last column are legitimate nonzero rays.
For example, `a(θmg)=gmg≠0` by (N), so `θmg` cannot be zero. The same
observation applies to `θg` in the other two extension rows. This proves
left recovery for every typed ambient ray.

## 4. All seven exceptional right cases

Only `y₀` and `x₀` have two incoming arrows. The nonidentity classes ending
at `y₀` are `λ₁,b₁λ₁,a₁`; those ending at `x₀` are

```text
b₂, λ₁b₂, b₁λ₁b₂, d₁, D.
```

Every positive path into any other arrow target ends with its unique
incoming arrow. Removing the compatible cases gives exactly:

| `e` | Output `r` | Assumed ambient equality | Contradiction |
| --- | --- | --- | --- |
| `a₁` | `λ₁` | `θa=λ` | `q=(bθ)a`, forbidden by (E1) |
| `a₁` | `b₁λ₁` | `θa=q` | (E1) directly |
| `λ₁` | `a₁` | `θλ=a` | Relative irreducibility of `a` |
| `d₁` | `b₂` | `θd=b` | `qb=(qθ)d`, forbidden by (E2) |
| `d₁` | `λ₁b₂` | `θd=λb` | `qb=(bθ)d`, forbidden by (E2) |
| `d₁` | `b₁λ₁b₂` | `θd=qb` | (E2) directly |
| `b₂` | `d₁` | `θb=d` | Relative irreducibility of `d` |

In `θλ=a`, one has `θ:t→x`; the factorization of `a` passes through
`x`. In `θb=d`, one has `θ:z→y`; the factorization of `d` passes through
`y`. Again both factors are nonidentity and the intermediate object lies
in `{t,y,z,x}`. The products `bθ` and `qθ` in the extension rows are
nonzero because `q` or `qb` is nonzero by (N). This proves right recovery.

These two tables use the full, already available relative-arrow input.
In particular, `gθ=a` and `θb=d` are short cross-branch cases in addition
to the two one-arrow rows named `AtomicFactorizationAlternative` by the
maximal-branch certificate. They are excluded directly as above, not
silently counted among those two named rows.

## 5. Arbitrary bad triples and coefficient naturality

We now prove (L). Start with a nonzero ray equality

```text
F(p) θ F(s)=F(r),
```

where `p:i→u`, `s:v→j`, `r:i→j` are source path classes and
`θ:F(u)→F(v)` is any ambient nonzero ray. Choose a raw path representative
of `p`. Apply left recovery to its first arrow, treating the remaining
ambient product as the middle ray. That product is nonzero because the
whole product is nonzero. Repeat along the chosen representative of `p`.
The result is a source class `r':u→j` with

```text
r=p r',                  F(r')=θ F(s).
```

Next choose a raw representative of `s` and use right recovery, stripping
its last arrow first. Repetition gives a source class `c:u→v` with

```text
r'=c s,                  F(c)=θ.
```

Thus `p c s=r`, proving (L). Empty representatives cause no difficulty:
if one outside class is an identity, the corresponding stripping step is
empty. At every intermediate step the reconstructed object is a path
*class*; Section 2 permits either representative of `D` when needed.
No assertion of raw path uniqueness has entered the argument.

Pass now to the literal ray basis of `kR`. A product of these basis vectors
is either zero or a single ray-basis vector. Hence a nonzero coefficient
of `F(r)` in `F(p)θF(s)` implies precisely the nonzero ray equality above.
By (L), the middle source Hom-space contains `c`, the ambient middle vector
is `F(c)`, and the source product is `p c s=r≠0`. These facts exclude every
clause of the bad-triple definition in frozen Lemma `lem:3-3`. Therefore
every bad-triple coefficient vanishes.

The coefficient projections consequently form a two-variable natural Hom
retraction. Equivalently, Sections 2–4 check its generating left and right
arrow squares directly, and repeated composition proves full naturality.
This covers arbitrary ambient basis rays, not only rays already in the
source image; linearity then covers every ambient morphism.

By the previously established cleaving transfer, representation-finiteness
of `kR` would imply representation-finiteness of A27. Its source infinitude
has already been proved independently. Applied to the existing proper
quotient `R=P/⟨Gρ⟩`, this supplies the contradiction required by
Proposition `prop:6-4`, Step 4. It does not require a new source, a changed
quotient, or any further path-survival calculation.

## 6. Formalization interface and revision direction

Use the existing `A27.PathNonzero`, `A27.RelativeArrowData`, the diamond
equality, and `¬ A27.FactorizationAlternative`, together with
`HasRayCancellation` for the target. These are exactly the supplied
occurrence, relative-arrow, and residual-crown inputs. First prove the two
one-arrow recovery lemmas for `A27.PathName`; the tables above give their
only exceptional cases. Iterate recovery to prove (L), then deduce
`CoefficientProjection.BadTripleCoefficientsVanish` for
`A27.occurrenceFunctor` and `A27.rayLinearizationBasisEmbedding`.

The source code uses `A27.OppositeSource`, with ambient arrows
`a:Y→T`, `g:Z→T`, `b:X→Y`, `d:X→Z`, `lambda:Y→X`, `m:T→Z`.
Thus the manuscript-left table becomes the categorical-right table and
conversely; reverse every product as in the existing `PathName.rayValue`.
For example, the manuscript case `aθ=g` becomes `θ ≫ a = g`, and its
extension `gmg=a(θmg)` becomes
`(g ≫ m) ≫ g = ((g ≫ m) ≫ θ) ≫ a`.
The existing `lowerLong_through_a` constructor is precisely that residual
equation. This orientation change does not identify the two recovery
directions; both are needed.

For the later manuscript revision, replace the assertion that the ten
maximal tests already exhaust bad triples by the recovery lemma and proof
above. The finite checker continues to certify exactly its original ten
maximal branch signatures and their `4+2+4` classification. The new human
argument explains why every arbitrary bad triple reduces to cancellation,
relative irreducibility, or one of the four residual equations. It is not a
new computational exhaustiveness claim.

## Canonical implications

- The A27 coefficient-transfer handoff is closed at `proved/agent` level.
  Its new human reduction remains to be adopted and checked in Lean; the
  separate formalization campaign is not resumed by this record.
- Claim 6 has a supplied proof at this newly reported gap. This is not a
  completed audit of every later attachment in the manuscript.
- A27 source infinitude, occurrence path survival, relative atomicity, and
  the C06–C09 crown exclusions retain their existing provenance and scope.
  The new proof assumes those inputs rather than reproving or strengthening
  them.
- No Lean, manuscript, frozen-certificate, or computation files were edited,
  and no `data/` artifact was produced.
