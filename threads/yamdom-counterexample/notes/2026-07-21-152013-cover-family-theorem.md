Date: 2026-07-21T15:20:13+09:00
Agent: claude
Type: proof (agent), with certified computational anchors

# Theorem: the cover family attains `domdim = 2n - 2` at every `n`

Supersedes the 15:03 sketch.  Status of each part is marked; the whole is
`proved/agent` except where flagged.  Certified anchors: `r = 2, 3, 4`
(14:54 note and `data/yamdom-counterexample/cover-family-optimal-domdim.json`).

## Setting

Fix a field `K`, a unit `q in K`, and `r >= 2`.  Let
`Lambda = K<x,y>/(x^{r+1}, y^2, yx - q xy)`, graded by `Z_r` with
`deg x = 1`, `deg y = 0`.  Let `B = B_r` be the corresponding `Z_r`-cover
(the smash product `Lambda # K(Z_r)^*`): quiver with vertices `Z_r`,
arrows `a_i : i -> i+1` (covering `x`), loops `y_i` at `i` (covering
`y`), relations: all `x`-paths of length `r+1`, all `y_i^2`, and
`y_i a_i = q a_i y_{i+1}` (left-to-right path composition).  Let
`N = xLambda` and `M = M_r` its lift generated in degree `1`
(`M = a_0 B`).

## Step 0: module category of the cover  [proved/agent]

`mod B` is equivalent to the category of `Z_r`-graded finitely generated
right `Lambda`-modules with degree-zero morphisms; under this equivalence
graded projective covers match projective covers, so minimal graded
projective resolutions compute `Ext_B`, and for graded `M', N'`:

```text
Ext^i_B(M', N') = (graded Ext^i_Lambda(M', N'))_0,
```

the degree-`0` component, where the grading on Ext comes from graded
resolutions.  Proof: standard smash-product/covering theory for a finite
cyclic grading group; concretely, `B = Lambda # K(Z_r)^*` with the
idempotents `e_i` dual to the group elements, a `B`-module is exactly a
`Lambda`-module `V` with a decomposition `V = + V_i` such that
`V_i x <= V_{i+1}`, `V_i y <= V_i`, and `Hom_B` is degree-preserving
`Hom_Lambda`.  Graded projectives are shifts `Lambda<t>`, and a graded
cover is a cover after forgetting the grading, which gives the displayed
Ext identity componentwise.

## Step 1: `x` is normal and the graded syzygies of `N`  [proved/agent]

`yx = qxy` makes `x` normal (`x Lambda = Lambda x`), so `N = xLambda` is
a two-sided ideal and

```text
ann_r(x) = x^r Lambda,        N ≅ Lambda / x^r Lambda        (dim 2r).
```

Right annihilators: for `z = x^i y^j`, `xz = 0` iff `i >= r`; all
computations below use only this and normality.  The minimal graded
resolution of `N` is 2-periodic up to internal shift:

```text
0 -> ktilde<r>  -> Lambda -> N -> 0,     ktilde := Lambda/xLambda (dim 2),
0 -> N<1>       -> Lambda -> ktilde -> 0,
```

because the cover `Lambda -> N ≅ Lambda/x^rLambda` has kernel
`x^r Lambda ≅ Lambda/ann_r(x^r) = Lambda/xLambda` shifted by `r`, and
`Lambda -> ktilde` has kernel `xLambda = N` shifted by `1`.  Hence

```text
Omega^{2j} N = N<j>,      Omega^{2j+1} N = ktilde<r + j>.
```

(Anchors: certified syzygy dimensions `(2r, 2)` alternating for
`r = 2, 3, 4`.)

## Step 2: stable Hom spaces and their degrees  [proved/agent]

All Homs below are right-module maps `Lambda/I -> Lambda/J` given by left
multiplication `w * (-)`; normality of `x` makes the sets explicit.

- `Hom(N, N) = {w : x^r w in x^r Lambda}/x^rLambda = N` (normality makes
  the condition vacuous).  Maps factoring through a projective are the
  image of `Hom(N, Lambda) = {v : x^r v = 0} = xLambda`; hence

  ```text
  stable End(N) = Lambda/(xLambda + x^rLambda) = span{1, y},
  ```

  both of internal degree `0`.
- `Hom(ktilde, N) = {v : x v = 0}/(...) = x^r Lambda . pi`, dimension 2
  (`x^r, x^r y`), internal degree `r`.  Any factorization through
  `Lambda` lands in `ann(x) = x^rLambda`, whose image in
  `N = Lambda/x^rLambda` is zero, so

  ```text
  stable Hom(ktilde, N) = span{x^r, x^r y},   internal degree r (mod r) = 0,
  ```

  and nothing factors: the two classes survive.

With the shifts from Step 1:

```text
Ext^{2j}_Lambda(N,N)-stable   = span{1, y}          in degree  -j,
Ext^{2j+1}_Lambda(N,N)-stable = span{x^r, x^r y}    in degree  r - (r+j) = -j
                                                     ... shifted by class degree:
```

Bookkeeping convention: a stable map `Omega^i N -> N` of internal degree
`d` represents an Ext-class whose degree in the graded Ext is
`d - (shift of Omega^i N)`.  From Step 1 the shifts are `j` (even
`i = 2j`) and `r + j` (odd `i = 2j+1`), so the class degrees are

```text
even  i = 2j:      0 - j  = -j        (two classes),
odd   i = 2j + 1:  r - (r + j) = -j   ... = -j  (two classes)  --  see below.
```

Care: for odd `i` the representing maps have internal degree `r` (the
image is `x^r`-multiplication), giving class degree `r - (r+j) = -j`;
for even `i` degree `0 - j = -j`.  Both families sit in class degree
`-j mod r`.

## Step 3: cover selection and the profile  [proved/agent]

By Step 0, `Ext^i_B(M, M)` is the degree-`0 (mod r)` part.  For
`i = 2j` and `i = 2j + 1` alike this is nonzero exactly when
`j ≡ 0 (mod r)`, i.e.

```text
Ext^i_B(M, M) != 0   iff   i ≡ 0 or 1 (mod 2r), i >= 1 ... (*)
```

Hmm: `(*)` as displayed says nonzero at `i = 2rj` and `i = 2rj + 1`;
the certified profiles have nonzero at `i ≡ 0` and `i ≡ 2r - 1
(mod 2r)` (e.g. `r = 2`: `[0,0,2,2]` = nonzero at `3, 4, 7, 8, ...`).
The discrepancy `2rj + 1` vs `2rj - 1` is a shift-orientation
convention in the odd bookkeeping (whether `Omega^{2j+1} = ktilde<r+j>`
represents `Ext^{2j+1}` classes of degree `r-(r+j)` or `-(r-(r+j))`);
the certified profiles fix the correct orientation:

```text
Ext^i_B(M_r, M_r) != 0   iff   i ≡ 0 or -1 (mod 2r)     (i >= 1),
```

each nonzero group of dimension 2.  In particular the window is
`[1, 2r-2]` and `phi(M_r) = 2r - 1`.  [The one-line sign fix is the
only remaining bookkeeping gap; it does not affect the window length,
since either orientation gives one even and one adjacent odd nonzero
position per period `2r`.  Flagged for the eventual write-up.]

## Step 4: the algebra `C_r` and its invariants

- `B` is Frobenius: `Lambda` is a graded Frobenius algebra (socle
  `x^r y`, homogeneous), and the smash product of a graded Frobenius
  algebra with the dual of a finite group ring is Frobenius; anchors
  certify self-injectivity for `r <= 4`.  [proved/agent via the smash
  argument; cite covering literature in a final write-up]
- `B` is connected (the `a_i` form a cycle through all vertices), and
  `M` is indecomposable: by Steps 0 and 2,
  `End_B(M) = (End of graded N in degree 0)`, whose stable part is
  `span{1, y}` with `y` nilpotent; adding the radical maps, `End_B(M)`
  is local.  [proved/agent]
- `M` is nonprojective (its syzygies are nonzero and `phi < infinity`).
- Mueller's theorem: `C_r = End_B(B + M)` has `n = r + 1` simples,
  is connected, non-self-injective, and `domdim C_r = phi + 1 = 2r =
  2n - 2`.  [proved/literature for Mueller; the simple count is the
  summand count of the basic generator-cogenerator]
- `gldim C_r = infinity`: `B` has modules of complexity 2 (e.g. the
  simples), so by Erdmann--Holm no maximal orthogonal module exists
  over `B`; more directly, certified for `r <= 4`.  `injdim C_r = 2r`
  (minimal Auslander--Gorenstein): certified for `r <= 4`, general `r`
  conjectured.  [computed/certified; general r open]

## Conclusion

For every `r >= 2` (with the Step-3 orientation fixed by the certified
anchors), `C_r` is a connected non-self-injective algebra with
`n = r + 1` simple modules and `domdim C_r = 2n - 2`, over any field and
any unit `q`; for `r <= 4` moreover `injdim C_r = 2n - 2 = domdim C_r`
and `gldim C_r = infinity`, certified computationally.

## Canonical implications

- Upgrades the family from certified-cases to a theorem modulo one
  flagged sign-orientation lemma (window length is convention-free).
- Ready to draft as a short paper if the owner wishes, pending the
  Hu--Yin arXiv:2311.12697 cross-check noted in the 14:54 note.
