# Bridge path normalization through two interlacement classes

Date: 2026-09-05T19:25:17+09:00
Agent: Codex
Status: proved/agent — natural-language repair; not owner-checked or newly formalized

## Statement and conventions

This repairs the
[bridge path-normalization handoff](2026-09-05-191035-bridge-path-normalization-handoff.md).
The source is frozen
`body.tex`
at commit `c819ea6ddf18035264ca54f737d5c03277c25bcf`: Definition
`def:local-shapes`, lines 3087–3102, and Proposition `prop:6-2`, Steps 2
and 4, lines 3262–3325 and 3386–3439.

Work in the mild zero-detecting manuscript setting: a split basic
finite-dimensional representation-finite algebra over an infinite field,
with the established local Artinian corners, split residues, distributive
Hom structure, finite ray category, and ray cancellation. The algebraically
closed field of the paper suffices. No restriction on characteristic is
used. Mildness means that every nonzero proper ray-ideal quotient has
representation-finite linearization.

Products are in traversal order. Write `val(W)` for the ray of an
ordinary-quiver path `W`, and `W≈W'` for proper-whisker interlacement.
An elementary interlacement replaces an equal-ray subpath while retaining
a nonempty prefix or suffix. Essentiality means that the two paths are
not interlaced.

Let `x≠y`, let `g:x→y` be a full ray, and let `s,t` be corner-parameter
rays at `x,y`. Suppose `a,b>0` and

```text
ω = s^b g = g t^a ≠ 0
```

is nondeep. Choose any ordinary paths `S,T,G` representing `s,t,g`, and set

```text
L = S^b G,       R = G T^a.
```

Then every path `W` with `val(W)=ω` satisfies `W≈L` or `W≈R`.
Consequently, if `(u,v)` is an essential pair with common ray `ω`, then
`(L,R)` is essential and exactly one of the following alternatives holds:

```text
u≈L and v≈R,       or       u≈R and v≈L.
```

Thus a nondeep ray-level bridge supplies an essential literal bridge with
the same objects, connecting ray, parameters, and exponents, together with
interlacement transport from the original contour, allowing side exchange.

The established A14/A17 conclusions then give `a=b=1`, make `G` a single
ordinary arrow, and give `P(y,x)=0`. Applying the established A22 endpoint
argument makes `S,T` ordinary loops. At that point the original pair itself
is `(SG,GT)` or `(GT,SG)` as literal paths; the singleton-class argument
below proves this final strengthening.

## Independent inputs and proof order

The proof uses the following already established human arguments, at their
stated scopes.

1. **Repeated-vertex reduction.** A nonsimple stable path with nondeep ray
   is interlaced with a positive source- or target-parameter power beside
   a path for the full Hom ray. See frozen `lem:repeated-vertex`, lines
   3155–3183, and the
   path-level explanation.
2. **A14/A17 for literal bridges.** These arguments start with genuinely
   factored essential paths and prove exponent one and a one-arrow
   connector. Their conditional scope is retained in the
   interface correction.
3. **No common internal vertex, saturated under interlacement.** Two
   nondeep essential paths cannot acquire a common internal vertex after
   interlacement. Its common-cut proof normalizes each cut half inside
   the other nonempty half. The surviving endpoint powers lie on opposite
   sides; replacing the equipollent middle paths inside those powers
   produces an essential literal bridge whose connector still passes
   through the cut. Input 2 excludes this connector. The proof therefore
   needs only literal bridges, not the result being proved here. See the
   common-cut normalization and fullness
   and `CommonCutBridge.exists_bridge_of_leftInitialZero_rightTerminalZero`
   through `not_haveCommonInternalObject_of_nondeep` in
   `CommonCutBridge.lean`.
4. **The A19/A20 terminal-path argument.** If `n>0`, `g t^(n+1)≠0`, and
   `W=Aβ` has a nonempty prefix and final ordinary arrow `β:z→y`, with
   `x,z,y` distinct, then `W` cannot be essential against `G T^n`.
   Its geometric dependency is input 3. See the
   terminal-exponent proof
   and its
   common-cut attachment.
   A human verification of its two source cases is included below.

The dependency order is

```text
literal A14/A17 → common-cut exclusion → A19/A20 terminal-path argument
                                           ↓
repeated-vertex reduction ───────────→ two interlacement classes
                                           ↓
                              arbitrary bridge conclusions
```

The terminal-path argument is the bounded part of frozen Step 7. Moving
that argument before the unrestricted bridge conclusion is legitimate:
its common-cut input has the independent literal-bridge proof just
described. No completed contour classification or multiplicative-basis
theorem enters this dependency chain.

## Proof of the two-class assertion

### Fixing paths within an endpoint form

Full rays in one nonzero Hom-space agree, and parameter rays at a fixed
corner agree. These follow respectively from their whole-Hom endpoint
spans and their common first corner-radical layer.

Moreover, nonzero endpoint powers on `g` have distinct exponents. For
example, `s^i g=s^j g≠0` with `j>i` gives
`s^(j−i)(s^i g)=s^i g`, contradicting nilpotence by iteration. The target
version is identical.

Suppose repeated-vertex reduction supplies `W≈UH`, with
`val(U)=s^c`, `c>0`, and `val(H)` full. Then `val(H)=g` and `c=b`.
Since `x≠y`, the path `H` is nonempty. Since `b>0` and `s^b≠0`, the
path `S^b` is nonempty. Hence the two replacements

```text
UH  ≈  S^b H  ≈  S^b G
```

are proper: their outside contexts are `H` and `S^b`, respectively.
The same argument sends every target endpoint form of ray `ω` to
`G T^a`. It permits an arbitrary path `U` representing the power, so no
literal-power assertion is extracted from a ray equality.

### Choose an endpoint that permits the next power

Endpoint control gives one of the orientations
`sg=gt^d≠0` or `s^d g=gt≠0`, for a positive integer `d`.
In the second case work in the opposite category and exchange the endpoint
roles. Opposite transport preserves the hypotheses and proper
interlacement, so it suffices to handle the first orientation.

Then `a=db`. Nondeepness implies

```text
ν = g t^(a+1) ≠ 0.
```

Indeed a nonzero target radical action on `ω` contains its first target
power as a factor. A nonzero source action is `s^jω≠0` for some `j>0`,
and the exponent equation identifies it with `g t^(a+dj)`, again having
`ν` as a factor. All endpoint endomorphism rays are parameter powers.

### All paths lie in the two displayed classes

Let `val(W)=ω`.

If `W` is nonsimple, input 1 supplies an endpoint form. The proper
replacements above show `W≈L` or `W≈R`.

If `W` is simple, it has length at least two. Its endpoints differ, so
it is nonempty; a one-arrow path would give an irreducible ray, whereas
`ω=s^b g` is a product of two noninvertible rays. Write `W=Aβ`, where
`β:z→y` is the final ordinary arrow. Simplicity makes `x,z,y` distinct
and makes `A` nonempty. All these subpaths are stable because `W` is.

If `W` were not interlaced with `R`, the pair `(R,W)` would be a
nondeep essential contour. Input 4 applies with `n=a>0` and the nonzero
next power `ν`, and gives a contradiction. Thus every such simple path
is interlaced with `R`. This proves the two-class assertion in the chosen
orientation; the opposite-category argument proves it in the other one.

### Essentiality and attachment to the original pair

If `L≈R`, the assertion just proved would put every path of ray `ω` in
one class, including `u,v`. This contradicts their essentiality. Thus
`L` and `R` are not interlaced.

Each of `u,v` belongs to one of these two classes. They cannot belong
to the same class, again by essentiality. The claimed two alternatives
follow. Nondeepness, the connecting ray, the endpoint parameters, and
both exponents are unchanged.

Apply the conditional literal A14 theorem to `(L,R)`, using the
endpoint-control orientation and its opposite when needed. It gives
`a=b=1` and `sg=gt`. The literal A17 theorem now makes the chosen `G`
one ordinary arrow and excludes the reverse Hom-space. This proves the
unrestricted bridge conclusions needed in Proposition 6.2.

## Verification of the terminal-path argument

Here write `n>0`, `ω=gt^n=αβ`, with `α=val(A)`, and
`ν=gt^(n+1)≠0`. Assume for contradiction that `(G T^n,Aβ)` is
essential. The common-cut exclusion applies to this explicit path pair.
All products below are ray products. Each source is realized in the
whole-category quotient `P/⟨ν⟩`, whose linearization is
representation-finite by mildness.

### The parameter has no factorization `t=cg`

Use A19: the four-leaf star with incoming labels `t,g,β` at `y` and
one outgoing label `t`. Its length-two images survive because

```text
ν = g · t² · t^(n−1)
  = (gt) · t^n
  = α · (βt).
```

Thus `t²,gt,βt`, and all arrow images are proper factors of the killed
ray. The six incoming-branch comparisons are

```text
t=hg,   t=hβ,   g=ht,   g=hβ,   β=ht,   β=hg.
```

The first is excluded by the present case assumption. Fullness of `g`
excludes `g=ht`. Ordinary irreducibility of `β` excludes `β=ht` and
`β=hg`; in the latter equality the distinct objects `z,x` make `h`
noninvertible.

If `t=hβ`, replace the last `T` block of `G T^n` by a path for `hβ`
inside its nonempty prefix `G T^(n−1)`. The new path and `Aβ` share
the suffix `β`. Ray cancellation identifies the remaining prefixes, so
a second proper replacement interlaces the pair.

If `g=hβ`, replace `G` inside the positive suffix `T^n`. Since
`x≠z`, the resulting path has `z` as an internal vertex, shared with
`Aβ`. This contradicts the interlacement-saturated common-cut exclusion.

All six alternatives are impossible. The earlier tree
coefficient-projection and source-transfer lemmas contradict the finite
representation type of the quotient, since A19 is representation-infinite.

### The parameter factors as `t=cg`

Choose a stable path `C` for `c:y→x`. The replacement

```text
G T^n  ≈  G(CG)^n
```

is proper because its outside prefix `G` is nonempty. It therefore
preserves the essential comparison against `Aβ`.

Use A20, the six-vertex tree with source copies arranged as

```text
y₁ ──c──▶ x₀ ──α──▶ z₁
           │ g
           ▼
z₂ ──β──▶ y₀ ──c──▶ x₁.
```

Its nontrivial product images are `cα,cg,gc,βc,cgc`. They survive as
proper factors of `ν`, using

```text
ν = gcαβ = αβcg = g(cg)^(n+1) = g · (cgc) · g(cg)^(n−1).
```

The four alternatives are `α=gh`, `gc=αh`, `cg=hβ`, and `β=hg`.
The last contradicts irreducibility of `β`. The alternative `cg=hβ`
is `t=hβ`, already excluded by the explicit suffix replacement above.
The alternative `α=gh` creates the common prefix `G` in the two
contour paths by replacement inside the nonempty suffix `β`, so
cancellation interlaces them.

Finally, if `gc=αh`, choose a path `H` for `h`. Associativity of path
concatenation and replacement under the final nonempty `G` give

```text
G T^n  ≈  G(CG)^n = (GC)^nG  ≈  (AH)^nG.
```

The last path shares the nonempty prefix `A` with `Aβ`; cancellation
and a replacement inside that prefix finish the interlacement.
All four alternatives are excluded, so the representation-infinite A20
source again contradicts mildness.

The A19/A20 finite source and coefficient-transfer results are earlier
inputs; no new finite computation is required here. This verification
also shows that the terminal-path argument needs no simplicity or
fullness of `A` beyond the stated distinct-object and nonempty-path
conditions. They are supplied automatically when it is applied to a
simple `W` in the two-class proof.

## Literal original sides and later normalization

For the literal bridge now constructed, the existing A22 argument proves
that both endpoint-parameter paths have length one. Its hypotheses are
exactly nondeepness, exponent one, the one-arrow connector, reverse-Hom
vanishing, and mildness. See the
A22 endpoint proof
and its direct projective assembly in
`A22ProjectiveBridgeAttachment.lean`.
It does not require general bridge normalization as an additional input.

A two-arrow path has singleton interlacement class when its two arrow
rays are ordinary irreducibles. Its proper subpaths have length zero or
one. An identity ray has only the empty path as a representative, and an
ordinary irreducible ray has only its one-arrow representative: any
longer stable representative would factor it into noninvertible rays.
Thus no elementary interlacement can change this two-arrow path; by
reversibility no interlacement chain can leave its singleton class.

Apply this to `SG` and `GT`. The two-class conclusion strengthens to

```text
(u,v) = (SG,GT)       or       (u,v) = (GT,SG).
```

Consequently the later literal bridge equation controls the original
contour itself, allowing side exchange. No inference that arbitrary
interlaced paths already have equal algebra evaluations is used.

## Formalization handoff and revision implications

The natural first interface is an interlaced replacement of a ray-level
bridge, preserving its objects, connecting ray, parameter rays, and
exponents, and recording the two possible side assignments. The proof
can use the existing endpoints

- `LocalShapes.nonsimple_nonDeep_interlaced_fullGeneratorPower`;
- `CommonCutBridge.not_haveCommonInternalObject_of_nondeep`;
- `A20.terminalExponent_eq_zero_of_isRepresentationFinite`;
- `Bridge.exists_exponent_orientation_with_formula`; and
- the literal A14/A17 and A22 wrappers named in the handoff and above.

For the simple-path branch of A20, the support set is `{x,z,y}`;
ordinary irreducibility of its final arrow implies relative atomicity on
that set. The next-target-power premise is proved explicitly above.

The existing `Bridge` value fields do not orient its original path pair
within the two interlacement classes. Do not demand, without a side
exchange, that `LiteralBridge.toBridge` recover the exact original
record. After A22 and the singleton-class lemma, one can obtain a literal
record for the original pair or its swap. For `PathNormalizedCollection`,
choose these normalized witnesses per connecting arrow: its interface
requires preservation of the connecting ray, which this proof supplies.
The older graph interface requiring exact equality of a preselected
bridge witness should use the normalized choice of that witness.

The manuscript should state the A14/A17 arguments first for explicitly
factored essential paths. Retain their common-cut consequence, move the
A19/A20 terminal-path exclusion before the unrestricted bridge theorem,
and insert the two-class normalization. The unrestricted Steps 2 and 4
then follow, with the original-side literal strengthening available after
A22. The ray-level bridge definition can remain; the supplied theorem
justifies its intended use. None of the frozen or live manuscript files
is edited by this checkpoint.

## Canonical implications

The bridge path-normalization handoff is resolved at `proved/agent`
level. Together with the earlier square-quotient repair, this supplies
human repairs for both handed-off Claim 6 gaps. The new proof and its
wrapper applications still require formalization, and the source
reordering and explanatory repairs remain manuscript-revision
obligations. No claim of a completed whole-manuscript audit or completed
formalization campaign is made.

This checkpoint updates the mathematical records and cross-links the
proof from the formalization ledger. It changes no Lean source, toolchain,
certificate, or manuscript. No computation was run and no `data/` artifact
was produced.
