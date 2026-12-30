Date: 2026-09-07T21:44:26+09:00
Agent: Codex (GPT-6)

# Relative cup and brace repair, with a downstream proof audit

## Result and scope

The identified operation defect has a direct repair over the split base
`E = k^N` used by the main theorem. The cup product uses regrouping, without
any permutation of relative tensor factors. The braces use the explicit
ordered-composition formula in the **published** Chen–Li–Wang Memoir,
Definition 8.4 and Lemma 8.5. That formula was absent from the older arXiv
version discussed in the formalization report.

The repaired operations, their stabilization, and the required primitive
twisting identities are **proved/agent** here. Their relative interpretation
uses vertex-labelled planar compositions. The source comparison with the
absolute complex uses the manuscript's triangular zigzag.

The proposed alternative of restricting absolute operations along the
stagewise CLW inclusion is **not a valid justification as displayed**:
its stabilization square fails already for `Λ = E = k × k`. A proof and
exact source locators appear below. This refutes that displayed construction,
not the existence of a relative brace structure or Keller's conjecture.

The live manuscript has been corrected. Its main theorem retains its
`proved/agent` status, with this note supplementing the previous proof
records. I checked how the repair enters twisting, the relative Leavitt
comparison, triangular normalization, and the final canonical-map assembly.
The earlier dual-cobar and canonical-action arguments remain necessary
proof inputs: this note is not a new independent verification of every
result in those arguments or of every cited literature theorem. It is not
an owner check or a Lean proof. The frozen source and Lean files were not
changed; the fourth formalization audit remains in force.

The mathematical discussion assumes familiarity with cochains and balanced
tensor products. Tensor powers below are over `E` unless stated otherwise.
The coefficient algebra is finite dimensional over an arbitrary field;
there is no restriction on its characteristic.

## 1. Exact failures of the old formulas

Let `E = k e₁ ⊕ k e₂` and let the E-bimodule `M` have basis
`α ∈ e₁ M e₂`, `β ∈ e₂ M e₁`. It can be the radical of the square-zero
algebra `E ⊕ M`. Then

```text
α ⊗_E (α ⊗_E β) = α e₂ ⊗_E (α ⊗_E β)
                 = α ⊗_E e₂(α ⊗_E β) = 0,
```

whereas `(α ⊗_E β) ⊗_E α` is a nonzero composable basis tensor.
Thus the proposed swap sends a zero representative to a nonzero tensor.
Multiplying the swap by any sign cannot repair this.

This strengthens the earlier witness in the formalization notes. A nonzero
composable tensor whose swap becomes zero does not, by itself, rule out an
arbitrary linear map. The zero-to-nonzero witness above proves failure of
well-definedness directly.

There is a separate failure even when `E = k`, so a scalar-field braiding
would not rescue the old cup. Take `Λ = k ⊕ kx ⊕ ky` with radical square
zero, and the constant cochains `f = g = 1` at form stage zero. Both have
degree zero. Stabilization sends them to `sa ↦ sa ⊗ 1`. The old swapped
cup of their stabilizations sends

```text
sx ⊗ sy  ↦  sy ⊗ sx ⊗ 1,
```

but twice stabilizing `f cup g = 1` sends the same input to
`sx ⊗ sy ⊗ 1`. These tensors differ. Further stabilization is injective
in this example, so they also differ in the cochain colimit. The old
cup was therefore not the standard singular cup even over a field.

## 2. Cup repair and its sign

Put `M = s(Λ/E)`. Let `f:M^r → M^p ⊗ Λ` and
`g:M^t → M^q ⊗ Λ`, of cochain degrees `a=r-p` and `b=t-q`.
The correct composite is

```text
f cup g = (1^(p+q) ⊗ multiplication)
          (1^q ⊗ f ⊗ 1_Λ)
          (1^r ⊗ g).
```

After applying `g`, the word has `r+q` suspended letters and one terminal
coefficient. Its first `q` suspended letters are retained; `f` acts on its
last `r` suspended letters. These need not be the original `r` inputs:
some can be outputs of `g`. This is reassociation of a fixed ordered word.
Every map is an E-bimodule map, so the composite is balanced.

The graded tensor signs are `(-1)^(br)` and `(-1)^(aq)`. Their product is
`(-1)^(rt+pq)`, since `br+aq = rt-pq`. No correcting permutation is present.
The graded interchange law gives

```text
(θf) cup g = θ(f cup g) = f cup (θg).
```

This is exactly the unpermuted cup formula in CLW's arXiv source,
`equation-defcupforsg`, lines 1951–1958, and the published §8.2.2, equation (8.2).

## 3. Braces as ordered maps

The live TeX now gives three formulas: `eq:ordered-insertion`,
`eq:brace-summand`, and `eq:right-brace`. Here is their specification so
that the construction is available without deciphering a cactus picture.

For `y_u:M^(n_u) → M^(q_u) ⊗ Λ`, put
`bar(y_u) = (1^(q_u) ⊗ π_E)y_u`, with `π_E(c)=s(c mod E)`.
Given indices `1 ≤ v_u ≤ h`, set

```text
v'_u = h + Σ_(w<u)(n_w-1) - v_u + Σ_(w>u)q_w,
O^h_(v₁,...,v_l)(y₁,...,y_l)
  = (1^(v'₁) ⊗ bar(y₁) ⊗ 1^(v₁-1)) ...
    (1^(v'_l) ⊗ bar(y_l) ⊗ 1^(v_l-1)).
```

The rightmost factor acts first. This sends
`M^(h+Σ(n_u-1))` to `M^(h+Σq_u)`. Representatives of positive input
arity suffice, since stabilization increases arity; with these representatives
all the tensor exponents are nonnegative. Empty insertion lists mean the
identity. Thus this also defines braces on classes initially represented by
arity-zero cochains.

Let `x:M^m → M^p ⊗ Λ`. Choose `j` input slots
`i₁ < ... < i_j` and `k-j` output gaps
`ell₁ ≤ ... ≤ ell_(k-j)`; indices count from the right. Define

```text
a_j = Σ_(u≤k-j)(n_u-1),     b_j = Σ_(u>k-j)q_u,
χ_j = |x| Σ_(u≤k-j)(|y_u|-1).
```

The summand is

```text
B = (-1)^χ_j
    (1^b_j ⊗ O^p_ell(y₁,...,y_(k-j)) ⊗ 1_Λ)
    (1^(a_j+b_j) ⊗ x)
    (1^a_j ⊗ O^m_(i_j,...,i₁)(y_(k-j+1),...,y_k)).
```

The brace is the sum of `(-1)^(k-j) B` over these choices. All signs of
evaluating the graded tensor products are already present; one must not
multiply again by the old graphical evaluation sign. Only `x` contributes
the terminal coefficient, so braces do not depend on multiplication in Λ.
The successive suspended lengths are

```text
m+Σ(n_u-1) → a_j+m+b_j → a_j+b_j+p → p+Σq_u.
```

These lengths prove the source and target of each factor match. The formula
uses only contiguous tensor substitutions; it supplies the missing actual
E-balanced maps. At form stage zero it gives ordinary Hochschild braces.

The formulas were checked against the source images of **published pages
57–58**, Definition 8.4 and Lemma 8.5 (PDF pages 64–65). In transcribing them,
`n_u` denotes arity, so the associated cochain degree is `n_u-q_u`.
The old preprint graphical evaluation exponent is not an additional factor
in the published algebraic composite; the new formula fixes its signs directly.

### Stabilization and identities

Stabilizing an inserted argument adds an identity factor to the summands.
For the outer cochain, it also creates a new input and a new output gap.
The extra summands pair by transferring the adjacent attachment from that
input to that output gap. The ordered composites agree, and the output-gap
sign reverses. Thus the **sum** commutes with stabilization. The old proof's
claim of termwise compatibility for outer stabilization was incorrect.
For example, a constant outer cochain has no ordinary input insertion;
after stabilization its new input-insertion and output-gap terms cancel.

To justify the relative identities without the failed inclusion, decompose
`M^h` as a direct sum over vertex strings

```text
e_(v₀) M e_(v₁) ⊗_k ... ⊗_k e_(v_(h-1)) M e_(v_h).
```

These are normalized morphism strings in the finite k-linear category with
morphism spaces `e_v Λ e_w`. Each cochain preserves the two external
endpoints; internal vertices are summed. The planar substitution and
cancellation arguments for the singular braces preserve these vertex
labels. Reassociation identifies the same labelled diagrams on the two
sides; inadmissible vertex matches vanish on both. The differential
identities additionally use associativity and local identity relations.
Normalization uses `π_E(e_v)=0`, and identities move across cochains by
E-bilinearity. These are precisely the local relations of the normalized
category. Consequently the brace, cup, and differential identities hold
componentwise and then after summation. Koszul signs are unchanged because
all `e_v` have degree zero.

This componentwise extension is an **agent proof**, not an assertion that
CLW's problematic inclusion proves it. The vertex-labelled extension is
justified by the planar operations and their local cancellations, rather
than by asserting a general theorem that arbitrary scalar identities
automatically descend through any tensor quotient. It covers every split semisimple
subalgebra, including the bases of the triangular normalization algebra
which need not admit an algebra retraction. No result for arbitrary
nonsplit separable bases is required or newly asserted for these braces.

## 4. Primitive twisting audit

The bialgebra argument `D^a = D + [a,-]` remains valid. The manuscript now
fixes the suspended corestrictions explicitly:

```text
M_n(sv₁,...,sv_n) = (-1)^(Σ(n-i)|v_i|) s m_n(v₁,...,v_n),
```

and similarly for `M_(p,q)`, with `n=p+q`. Hence
`M_(1,q)(sx;sy₁,...,sy_q) = s(x{y₁,...,y_q})` and
`M₂(sf,sg)=(-1)^|f| s(f cup g)`.

If `ν=m₁-m₀` is the difference of two associative products agreeing when
an input lies in E, it is a normalized binary cochain of degree two. Its
Maurer–Cartan equation is the associator difference, without division by two.
The primitive `sν` is odd, so the tensor-length-two component of its square
cancels also in characteristic two.

For a cochain f of degree d and form stage p, with n=d+p inputs, expanding
the unary commutator gives the change in the left form action, the change
in the terminal right action, and the n adjacent input products. Their
signs are respectively `(-1)^(d+1)`, `(-1)^p`, and
`(-1)^(d+i+1)` for the i-th adjacent product. These match the displayed
relative Hochschild differential. This includes the output-form action;
it is not just the usual form-stage-zero calculation.

At tensor length two, the only primitive-output term is `ν{f,g}`.
Putting outer arity two and outer form stage zero in the repaired brace
formula yields the corrected cup composite with terminal multiplication
replaced by ν, with sign `(-1)^|f|`. Therefore

```text
pr [sν,sf]        = s((δ₁-δ₀)f),
pr [sν,sf ⊗ sg]   = (-1)^|f| s(f cup₁ g - f cup₀ g).
```

The old second equation omitted this sign. For two degree-one unary
cochains at form stage zero, `ν{f,g}` evaluates as `ν(f(-),g(-))`, while
the cup difference evaluates as its negative; this is a quick check.
At tensor lengths above two there is no primitive-output term, because
ν has two inputs and no form outputs.

Thus twisting changes exactly the differential and cup to those of the
new algebra, while preserving all braces. A degree-one derivation of a
graded algebra means the unary cochain `sx ↦ ∂x`, of cochain degree two;
its twist supplies the usual internal Hochschild differential. The opposite
source still uses `-sμ`, since `[-sμ,-]_(star^op)=[sμ,-]_star`.
No sign in the primitive image calculation or the positive cobar
differential needs changing.

## 5. Why the proposed absolute inclusion cannot supply the repair

CLW's arXiv §`subsec:rel-sinHo`, lines 2085–2143, defines stage maps by
input projection and output inclusion, then asserts their compatibility
with stabilization. The same diagram is on **published page 61**, before
Lemma 8.12 (PDF page 68); the published image was checked.

Take `Λ=E=k×k`, with the identity algebra retraction, and let f be the
constant degree-zero cochain with value `1_Λ`. Since `Λ/E=0`, relative
stabilization gives `θ_E f=0`. The proposed stage-zero inclusion sends f
to the absolute constant cochain `1_Λ`. But

```text
θ_k(1_Λ)(s overline(e₁)) = s overline(e₁) ⊗ 1_Λ ≠ 0,
```

where the bar now means quotient by `k·1_Λ`. Thus the first square already
fails. Further absolute stabilization remains nonzero, since
`Λ/(k·1_Λ)` is nonzero and these stabilization maps are injective.

This rules out a colimit map induced by those stated stage maps. It does
not rule out a different comparison, a homotopy-coherent zigzag, or an
abstract strict map in special cases. In this semisimple example the
relative colimit is zero and the absolute complex is acyclic; there is
no contradiction at the level of singular cohomology.

The formalization status report
therefore overstates the justification when it calls that restriction route
an already available fix. Authorization to cite CLW cannot fix a failed
square. In particular, fields pinning Lean operations by this particular
stagewise inclusion would not be the right replacement.

## 6. Downstream proof dependencies

- **Square-zero comparison:** the repaired ordered formulas match CLW's
  actual cup and algebraic braces. The relative path comparison uses those
  operations. Its linear coefficient and path signs are unaffected. The
  invalid inclusion is not used as the relative-to-absolute step here.
- **Deformation:** the corrected corestrictions prove the Hochschild-twist
  lemma with the existing primitives. The abstract primitive-twisting
  lemma then transports the same bialgebra morphism. Its linear coefficient
  remains the map computed on the corrected finite dg Leavitt resolution.
- **Triangular normalization:** restricting inputs and outputs to either
  diagonal block commutes with every contiguous substitution, quotient,
  and multiplication. A path crossing the other block cannot contribute
  to a retained diagonal word. Thus both restriction maps are strict for
  the repaired operations. The mixed-bar exact sequence and its connecting
  map `(-id,id)` still give the canonical identity on singular Ext. This
  works also for the comparison bases `E` and `k·1`, without a retraction.
- **Canonical map:** the dual-form adjunction and one-sided-dual tensor
  action concern differentials and linear coefficients. Neither is changed
  by this repair. The stage factor `(-1)^p` still occurs on both roof arrows
  and cancels. Their previously recorded dg naturality, followed by source
  reversal and the canonical sink square, is still the argument identifying
  the map with Keller's specified comparison, rather than merely an
  abstract cohomology isomorphism.

I read the live tensor-action and finite-form arguments when checking this
last dependency. I did not replace their source theorems by new proofs.
The governing earlier evidence is the
[dual-cobar proof](2026-09-05-143554-dual-cobar-kernel-strong-candidate.md),
its [finite-stage sign audit](2026-09-05-145927-independent-dual-cobar-audit-and-sign-correction.md),
and the [opposite-target and sink repair](2026-09-01-095549-opposite-target-and-sink-repair.md).

Two associated mathematical convention corrections were also made in the
live TeX: categorical Hochschild inputs explicitly put the last-traversed
morphism first, matching CLW and the algebra formulas; and `Ho(B_infinity)`
is formed from B-infinity algebras, since taking an opposite need not
preserve the brace subclass.

## 7. Files and validation

The mathematical changes are in
`paper/keller-singular-hochschild/main.tex`,
with its rebuilt PDF. The frozen manuscript, Lean package, and earlier audit
reports are preserved. The construction reference is Chen–Li–Wang,
*Leavitt path algebras, B-infinity-algebras and Keller's conjecture for
singular Hochschild cohomology*, Memoirs AMS 313 (2025), no. 1586,
§§8.1–8.3, especially Definition 8.4 and Lemma 8.5. Local source:
`references/inbox/chen-li-wang-keller-conjecture-memoirs-1586.pdf`;
existing text derivative:
`references/derived/text/chen-li-wang-keller-conjecture-memoirs-1586.txt`.
The older [versioned arXiv source](https://arxiv.org/abs/2007.06895v3)
was also checked; it does not contain the added algebraic brace subsection.

Validation used pdfTeX 3.141592653-2.6-1.40.22, TeX Live 2022/dev/Debian:

```bash
cd paper/keller-singular-hochschild
pdflatex -interaction=nonstopmode -halt-on-error \
  -output-directory=../../.research-scratch/keller-singular-hochschild-proof/2026-09-07-operation-repair \
  main.tex
```

The final build is 38 pages, with no LaTeX warnings or overfull/underfull
boxes in the final log. The page containing the new brace formulas was
visually checked. Compilation checks the document, not the mathematics.
No algebra computation or new `data/` artifact was produced.

## Canonical implications

Claims 2, 4, 5, and 6 in the proof thread should cite this correction as
additional evidence. Their mathematical scopes are unchanged. The new
relative brace argument is restricted to split semisimple bases; the
separable-relative bar and Ext assertions keep their existing broader scope.

The formalization thread's nonexistence claim for the swap remains true,
with the stronger zero-to-nonzero witness above. Its assertion that the
CLW stagewise inclusion supplies the omitted step must be removed.
The live repair does not close the fourth statement audit's map-pinning,
representative-coverage, or source-operation formalization obligations.
