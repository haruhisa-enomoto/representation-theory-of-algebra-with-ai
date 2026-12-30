# Smooth group algebras: compact self-restriction forces a finite kernel

Date: 2026-10-10T09:19:02.319539+09:00
Agent: /root/regular_ext_construction

Status: proved/agent for the reductions and consequences below, using the
Fel’dman–Bieri extension theorem with its exact field hypotheses. The latter
is proved/literature at the locator in Section 7. No independent proof audit
was requested or performed. The possible existence of a smooth group algebra
with a nontrivial finite self-epimorphism kernel is **not** settled here.

This is a new source discriminator for the Gorenstein-symmetry campaign. It
does not construct a finite-dimensional counterexample. It follows the Abels
source and its nonsmoothness boundary recorded in the canonical notes
`2026-10-10-085519-abels-finitely-presented-exact-compression.md` and
`2026-10-10-090314-abels-source-nonsmoothness-and-derived-localization.md`.

## 1. Exact statement

Let k be a field, let G be a group with finite cohomological dimension
`cd_k G`, and let `ψ:G→G` be surjective. Put `R=kG` and `N=ker ψ`.
The following conditions are equivalent:

1. Restriction along `kψ:R→R` preserves perfect complexes.
2. The restricted left regular module `Res_ψ R` is perfect over R.
3. The trivial module k is perfect over kN.
4. N is finite and its order is invertible in k.

In condition 4, `Res_ψ R` is actually finitely generated projective, and
extension and restriction form an exact compact adjunction with counit an
isomorphism.

In particular this applies whenever kG is homologically smooth. Smoothness is
stronger than the finite-cohomological-dimension hypothesis needed for the
implication 3 ⇒ 4.

The implication 2 ⇔ 3 is valid for every group G, without any dimension
hypothesis. The implication 4 ⇒ 1 is also unconditional.

## 2. Induction reflects perfectness

For any subgroup N of G and any `M∈D(kN)`, one has

`kG⊗^L_{kN} M ∈ Perf(kG)  ⇔  M∈Perf(kN)`.

The reverse implication follows because induction takes finite projective
modules to finite projective modules. For the forward implication, write
`I=Ind_N^G` and `U=Res_N^G`. There is a natural direct-sum decomposition

`UI(M) = M ⊕ (k[G\N]⊗_{kN} M)`.

Here `kG=kN⊕k[G\N]` is a decomposition of `(kN,kN)`-bimodules: the subset
`G\N` is stable under multiplication by N on both sides. The displayed
functors are exact, so the same decomposition holds in unbounded derived
categories. In particular, the identity functor is a natural direct summand
of UI; no finite-index or normality assumption is being inserted.

If IM is compact, the functor

`X ↦ Hom_{D(kG)}(IM,IX) = Hom_{D(kN)}(M,UIX)`

commutes with arbitrary coproducts, since I preserves them. Its natural direct
summand `Hom_{D(kN)}(M,X)` therefore commutes with arbitrary coproducts too:
the canonical coproduct comparison decomposes under this natural splitting.
Thus M is compact, equivalently perfect over the ordinary ring kN.

For the self-epimorphism ψ, the G-set underlying the restricted regular
module is `G/N`: the bijection sends `gN` to `ψ(g)`. Hence

`Res_ψ(kG) ≅ k[G/N] ≅ kG⊗_{kN}k`.

Applying the lemma with M=k proves 2 ⇔ 3. Restriction is exact and takes
shifts, cones, and summands to themselves, so 1 ⇔ 2 follows from
`Perf(R)=thick(R)`.

## 3. Cohomological dimension removes every infinite kernel

Type FP over k means that k has a finite resolution by finitely generated
projective kN-modules. Thus condition 3 says exactly that N has type FP over
k, in the convention used by the source.

The Fel’dman–Bieri theorem says: if `1→N→G→Q→1`, N is of type FP over k,
`n=cd_k N`, `H^n(N,kN)` is free over k, and `cd_k Q<∞`, then

`cd_k G = cd_k N + cd_k Q`.

Over a field the freeness condition is automatic. Here Q is isomorphic to G,
and d=`cd_k G` is finite. Consequently `d=cd_k N+d`, so `cd_k N=0`.

Thus k is a projective kN-module. A splitting of the augmentation
`kN→k` sends 1 to an element `x∈kN` satisfying `nx=x` for every n∈N and
`ε(x)=1`. Such an x has finite, nonempty support. Translation invariance
forces its support to be all of N, so N is finite. The same invariance gives
`x=λ∑_{n∈N}n`, and `1=ε(x)=λ|N|`. Hence |N| is invertible in k. This proves
3 ⇒ 4 without requiring a separate finite-generation theorem for N.

If R is homologically smooth, tensor a finite perfect R-bimodule model of
the diagonal with the augmentation module k on the right. A finite free
bimodule `R⊗_k R` becomes the finite free left module R. The result is a
perfect left R-model of k. In particular `cd_k G<∞`, as required.

## 4. The actual compact adjunction in the finite-kernel case

Suppose N is finite and |N| is invertible in k. Define

`e_N = |N|^{-1}∑_{n∈N}n ∈ R`.

Normality of N makes this idempotent central. The quotient map induces an
algebra isomorphism, with unit e_N on the source,

`e_NR ≅ k[G/N] ≅ R`.

Indeed, the elements `e_Ng` for representatives of the cosets of N form a
basis of e_NR, and their products are exactly the quotient-group products.
Therefore `R=(1−e_N)R × e_NR`, and `kψ` is projection to the second factor
followed by this isomorphism. This proves condition 1, even with
`Res_ψ R ≅ Re_N` projective.

With left-module conventions, set

`F = R_ψ⊗_R−`,  `J=Res_ψ`,

where `R_ψ` has regular left action and right action through kψ. The map

`ε_Y : R_ψ⊗_R JY → Y`,  `r⊗y ↦ ry`,

is the actual adjunction counit. In the central-factor decomposition it is
the identity on the surviving factor, hence is an isomorphism for every Y.
Both functors are exact and preserve perfect complexes. No localization
mate or chosen compact lift is needed for this source-level statement.

If R is smooth, this source return also has a perfect two-sided kernel.
One way to see this is to twist the right action on a finite R-bimodule
resolution of R by ψ. Twisting is exact, and sends the free bimodule
`R⊗_k R` to `R⊗_k R_ψ`. The right R-module `R_ψ` is a finitely generated
projective (the right-module version of the preceding central-factor
description), so this is a finitely generated projective bimodule. The
twisted resolution resolves `R_ψ`.

## 5. Iterated finite kernels: the precise remaining source mechanism

Assume `m=|ker ψ|>1`. Put `N_n=ker ψ^n`, with `N_0={1}`. Surjectivity gives

`1→N_1→N_{n+1} --ψ→ N_n→1`.

It follows by induction that `|N_n|=m^n`. Thus the N_n form a strictly
increasing sequence of finite normal subgroups, and their union is an
infinite locally finite normal subgroup. The integer m is invertible in k.

Let e_n be the averaging idempotent of N_n, so e_0=1, and put
`q_n=e_n−e_{n+1}` for `n≥0`. The inclusion `N_n⊂N_{n+1}` gives
`e_ne_{n+1}=e_{n+1}`. Therefore each q_n is a nonzero central idempotent.
Each element of N_{n−1} has exactly m preimages in N_n, so

`ψ(e_n)=e_{n−1}` for `n≥1`,
`ψ(q_0)=0`, and `ψ(q_n)=q_{n−1}` for `n≥1`.

For the finitely generated projective modules `P_n=Rq_n`, the exact return
therefore satisfies

`F^j(P_n) ≅ P_{n−j}` for `0≤j≤n`, and `F^{n+1}(P_n)=0`.

Consequently, a smooth kG with a nontrivial finite self-kernel would supply
exactly the desired smooth source-level compact compression with unbounded
finite lifetimes. The result above does not close that case: it identifies
the only possible group-epimorphism mechanism when restriction is compact.
No finite-dimensional ordinary realization follows automatically.

## 6. Families now excluded, and the unresolved boundary

Any bound on the orders of finite subgroups of G rules out m>1 immediately.
In fact a bound only for its finite normal subgroups suffices. Thus every
compact self-restriction of a finite-cd group with such a bound comes from
an automorphism.

This includes virtually torsion-free groups: if H is torsion-free of finite
index, replace it by its finite-index normal core K. Every finite subgroup
embeds in the finite quotient G/K, giving the required bound.

Over Q there is a sharper source-backed conditional exclusion. Leary and
Nucinkis, Proposition 1, prove that if `d=cd_Q G<∞` and G is of type FP_d
over Z, then finite-subgroup orders are bounded. Therefore no nontrivial
finite self-kernel is possible under these hypotheses. In particular, a
finitely presented group with `cd_Q G≤2` is excluded: the finite presentation
gives FP_2 over Z, and hence FP_d for d≤2. More generally an eligible rational
source must fail FP_d over Z.

We do **not** replace FP_d over Z by FP over Q. The Leary–Nucinkis paper
explicitly distinguishes those assumptions, and at its publication date
records the general bounded-orders question for FP(Q) groups as unresolved.
No current global literature-status claim is made here. Our proof does not
settle whether a group with smooth QG can have the finite-normal tower in
Section 5. This is the precise residual case, rather than an asserted
nonexistence theorem for smooth group-algebra compressions.

For positive characteristic the theorem only permits kernels whose orders
are prime to the characteristic; the integral bounded-orders theorem just
cited was used only over Q. No positive-characteristic analogue is silently
assumed.

## 7. Literature and reproducible locators

### Extension additivity

M. R. Bridson and P. H. Kropholler, *Dimension of elementary amenable groups*,
arXiv:1208.1084v3, 18 February 2013; subsequently J. Reine Angew. Math. 699
(2015), 217–243. Versioned primary source:
<https://arxiv.org/abs/1208.1084v3>.

The exact theorem used is the theorem with TeX label `feld`, lines 224–234
of `references/items/arxiv/1208.1084v3/source/BridKrop2013.tex` (Theorem I.5
in the rendered paper). It credits G. L. Fel’dman, *The homological dimension
of group algebras of solvable groups*, Izv. Akad. Nauk SSSR Ser. Mat. 35
(1971), 1225–1236, Theorem 2.4, and R. Bieri, *Homological dimension of
discrete groups*, second edition, Queen Mary College Mathematical Notes,
1981, Theorem 5.5. The original Fel’dman and Bieri artifacts were not needed
to strengthen or reinterpret the displayed exact statement.

The same source discusses a flaw in a **different** Fel’dman statement
(Theorem 3.6). Lines 220–236 explicitly separate that issue from the
extension-additivity theorem used here. No soluble-group hypothesis is
present in the latter theorem.

- TeX SHA256:
  `b09f81cb7e9173fe8a0a3c0ca6d55bade56410053f3bb7dbea56290a27bc4772`.
- Source archive SHA256:
  `f7aa544aa70c96a3637afe0f494bfbd81bdfc8331b65c19738ec49df7bd061a2`.
- Acquisition: `uv run python tools/fetch_arxiv.py 1208.1084v3 --source-only`.

### Bounded torsion under the extra integral finiteness condition

Ian J. Leary and Brita E. A. Nucinkis, *Bounding the orders of finite
subgroups*, Publicacions Matemàtiques 45 (2001), 259–264,
DOI:10.5565/PUBLMAT_45101_13. Primary journal landing page:
<https://mat.uab.cat/pubmat/articles/view_doi/10.5565/PUBLMAT_45101_13>.
Primary PDF:
<https://mat.uab.cat/pubmat/fitxers/download/FileType:pdf/FolderName:v45(1)/FileName:45101_13.pdf>.

- Proposition 1, printed p.259 (PDF p.1): exact bounded-orders theorem.
- Printed p.260 (PDF p.2): distinguishes FP over Q from the integral
  hypothesis and states the historical unresolved question.
- Printed pp.261–262: proof of Proposition 1.
- Local original:
  `references/items/papers/leary-nucinkis-2001-bounding-finite-subgroups/original/paper.pdf`.
- Original SHA256:
  `aa3abacfff342265ae4e5e2dc094dfec9e61c1086a81aba41cf3240bd0ba1d90`.
- Prepared derivative:
  `references/derived/text/leary-nucinkis-2001-bounding-finite-subgroups.txt`
  and matching `.metadata.json`, preserving printed/PDF page association.
- Preparation command:
  `uv run python tools/prepare_reference.py references/items/papers/leary-nucinkis-2001-bounding-finite-subgroups/original/paper.pdf --slug leary-nucinkis-2001-bounding-finite-subgroups --pages 1-5`.

The local catalog was queried by title before either new acquisition. No
algebra/module computations were run, and no computation or data output is
part of this proof.

## Canonical implications

Claim78 records the precise compact-restriction boundary and its rational nilpotent-by-polycyclic family exclusion. A replacement smooth group source must meet all compactness conditions and escape the stated family; no such source is constructed.
