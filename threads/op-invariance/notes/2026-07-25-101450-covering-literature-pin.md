Date: 2026-07-25 10:14:50 JST
Agent: claude
Type: literature pin
Strand: covering
Stratum: S0 (literature)

# Covering-theory inputs for the OP campaign: exact locators

Closes the pinnable part of stratum S0 of
`2026-07-25-092438-covering-campaign-mandate.md`.  Every input used by claim 131
(push-down transfer) is located here.  Two further items needed by S2/S3 are
listed at the end as **not yet pinned**, with the reason.

Sources, both derivative text under `references/derived/text/` (originals are
gitignored, never committed):

- `gabriel-universal-cover-rep-finite.txt` — P. Gabriel, *The universal cover of
  a representation-finite algebra*, 3654 lines.  Cited below as **G**.
- `bongartz-gabriel-covering-spaces-ocr.txt` — K. Bongartz and P. Gabriel,
  *Covering spaces in representation theory*, 5391 lines (OCR derivative built
  by `tools/extract_pdf_text.py` from the existing OCR PDF; the plain-text
  derivative `bongartz-gabriel-covering-spaces.txt` is empty because the source
  PDF is image-only).  Cited below as **BG**.

Line numbers are into those derivative files.  The OCR is lossy — mathematical
symbols are mangled and line breaks are arbitrary — so each pin below records
the surrounding prose, not a character-exact quotation.

## P1 / P2: the push-down is exact, pointwise, dimension-preserving

**BG 3.2**, lines 1530--1545.  After defining the push-down `F_lambda` fibrewise,
the text states that the second bijection of definition 3.1 yields a canonical
isomorphism `F_lambda M(?,y) -> N(?,Fy)`, "that `F_lambda` is exact, and that it
maps `k`-finite-dimensional `M`-modules onto finite-dimensional `N`-modules".
The same passage notes `F_lambda` is left adjoint to the pull-up `n |-> n F^op`.

**G 3.2**, lines 1896--1950.  Defines the pull-up `F_.`, the push-down
`F_lambda`, and the translate `{}^g m : x |-> m(g^{-1}x)`.  Lemma: canonically

```text
F_lambda({}^g m) ~= F_lambda m,        F_. F_lambda m ~= direct sum over h in G of {}^h m.
```

The proof is by inspection of the fibres, which is also why `F_lambda M = 0`
forces `M = 0` (P2): `(F_lambda m)(a)` is the sum of the `m(x)` over `x` in the
fibre.

## P3: the covering-functor Hom decomposition

**G 3.6, proof of c)**, lines 2482--2510.  Verbatim structure of the derivation:

```text
Hom_{M/G}(F_lambda m, F_lambda m')  ~=  Hom_M(m, F_. F_lambda m')
                                    ~=  Hom_M(m, sum_g {}^g m')
                                    ~=  sum_g Hom_M(m, {}^g m'),
```

using that `F_lambda` is left adjoint to `F_.` together with the 3.2 Lemma.  The
same passage then derives the other form via the right adjoint `F_rho`, noting
that for a **Galois** covering `F_lambda m' = F_rho m'` when `m'` is
finite-dimensional, giving

```text
Hom_{M/G}(F_lambda m, F_lambda m')  ~=  sum_g Hom_M({}^g m, m').
```

Both forms are exactly (P3) of claim 131, and claim 131 uses both.  The sums are
finite because the modules have finite support.

## P4: indecomposability, fibres, density

**G 3.5**, lines 2180--2258.  If `{}^g m` is not isomorphic to `m` for every
`g != 1`, then `F_lambda m` is indecomposable; moreover every `l` in `Mod M`
with `F_lambda l ~= F_lambda m` is isomorphic to some `{}^g m`.

**G 3.6 Theorem**, lines 2318--2372.  Hypotheses: `M` locally bounded, `G` acts
freely on `ind M`.  Statements:

- a) the push-down of an Auslander--Reiten sequence of `M` is an
  Auslander--Reiten sequence of `M/G`;
- b) `F` induces an isomorphism of `Gamma_M / G` onto a union of connected
  components of `Gamma_{M/G}`;
- c) the induced functor `ind M -> ind^0` is a Galois covering;
- d) **if `M` is locally representation-finite then so is `M/G`, and each
  `n` in `ind M/G` is isomorphic to some `F_lambda m` with `m` in `ind M`.**

(d) is the density statement; combined with 3.5 it gives the bijection
`ind M / G ~= ind M/G` that Lemma 2 of claim 131 uses.

## Freeness of `G` on `ind R`

This is a hypothesis of G 3.6, not a consequence of freeness on objects, so the
campaign must supply it.  **G 4.1**, lines 3010--3035, supplies it in exactly the
universal-cover situation and is worth quoting in structure:

> Since the group `H` is free, each non-trivial `g in H` has infinite order, `g`
> stabilizes no finite (non-empty) set of vertices of `Q~`, and we have
> `{}^g m` not isomorphic to `m` for each `m in ind M`.  So we can apply
> Theorem 3.6.

The chain is: `G` free `=>` torsion-free `=>` no non-trivial `g` stabilizes a
finite vertex set `=>` no finite-support module is fixed `=>` `G` acts freely on
`ind R`.  The input "`G` is free" is:

**BG 4.2 Corollary**, lines 2170--2176: *if `Gamma` is a Riedtmann-quiver and `x`
a vertex, the fundamental group `Pi(Gamma, x)` is free.*  Proof route recorded
there: by Riedtmann's result a Riedtmann-quiver is tree-finite; BG 4.2 Theorem
(lines 2167--2169) says a tree-finite translation quiver is homotopy-equivalent
to a graph; the fundamental group of a graph is free.  The section heading is
**BG §4, "The Fundamental Group of a Riedtmann-Quiver is Free"**, line 1924.

The campaign's computational control does not rely on this: it verifies freeness
on `ind R` directly in each finite covering, because there `G` is finite and the
argument above does not apply.

## Existence of the universal cover

**G §2.1**, lines 567--660.  For `N` a connected locally representation-finite
`k`-category, following Riedtmann's idea, take `I = k(Gamma~_N)`, the mesh
category of the universal cover `Gamma~_N` of the Auslander--Reiten quiver
`Gamma_N`.  Then `I` and the full subcategory `M` of objects `m` with `Em`
projective are uniquely determined up to isomorphism by `N`; `M` is written `N~`
and called **the universal cover of `N`**.  The covering functors `E` and `F`
always exist.

## Standardness is where Galois coverings come from

**G**, line 1691, closing §2: *"Galois coverings arise whenever the basis `N` is
standard [6] 5.1."*  This is the reason the campaign mandate spends its field
assumption on the standard scope: outside it the projection `R -> A` need not be
a Galois covering, so claim 131 does not apply.

The characteristic-two boundary was already pinned in this repo before the
campaign: nonstandard representation-finite self-injective algebras occur only
in characteristic two, of type `(D_{3m}, 1/3, 1)` with `m >= 2` (Asashiba),
`references/derived/text/asashiba-derived-classification-rfsi.txt` lines
981--991 and 1125--1140.  That is stratum S4.

## Not yet pinned

1. **`ind R~` is directed.**  What S2/S3 need is that the universal cover is
   locally representation-**directed**, i.e. `ind R~` has no cycle of non-zero
   non-isomorphisms.  The mathematical route is clear and short: by G 2.1
   `ind R~ = k(Gamma~_N)`; by Riedtmann's structure theorem (via BG 2.5,
   "tree-finite") `Gamma_N ~= Z Delta / Pi` for a finite tree `Delta` and an
   admissible `Pi`, so `Gamma~_N ~= Z Delta`, which has no oriented cycle; and a
   mesh category over an acyclic translation quiver has `Hom(X,Y) != 0 !=
   Hom(Y,X)` only for `X ~= Y`.  I could not extract a clean line-level locator
   for BG 2.5 from the OCR (the numbering `2.5` appears at lines 991, 1090, 1183,
   1319, 1415, 2172, 2486 with the statement itself mangled).  **Status:
   unverified against the source; do not cite as pinned.**  Resolve before S2
   leans on it, either by rendering the relevant BG pages with
   `tools/render_pdf_pages.py` or from Riedtmann's own paper.
2. **Simple connectedness of `R~` in the form S2 wants.**  G proves `Gamma~` is
   the universal cover by construction; the statement "`Q_M` a tree implies `M`
   simply connected by 2.2" appears at G line 1684 for the running example only.
   The general statement is standard but is not pinned here.

Neither gap affects claim 131, whose hypotheses are (P1)--(P4) and freeness on
`ind R`, all pinned above.
