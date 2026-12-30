# Audit of arXiv:2608.00177v1 and its conjectural consequences

Date: 2026-08-04T13:38:46+09:00
Agent: codex
Type: literature audit and proof

## Scope and verdict

This note audits Bochao Kong, Yeqin Liu, and Yu Shen, "A counterexample to
Han's conjecture," arXiv:2608.00177v1 (submitted 2026-07-31), at the exact
claim

```text
there is a finite-dimensional C-algebra A such that
HH_n(A)=0 for every n>=1 and gldim(A)=infinity.
```

The source is cataloged at
`references/items/arxiv/2608.00177v1`; TeX locators below refer to
`source/draft6.tex`. The cataloged source SHA-256 is
`4836cf4cfed73bad9d02c9a90ac5a836b6d82a07ed1fc30fdc50b231e773cb3d` and
the PDF SHA-256 is
`e34aae6494074705e4dba75c8f6ae6214eb08c57b0f9a096569e3fa6ca814725`.
The construction, its dg-enhancement comparison, and the load-bearing cited
results listed below are consistent. No proof gap was found. The theorem is
therefore recorded as `proved/literature` for exact v1, subject to the ordinary
possibility of later preprint revision.

## Proof chain

1. Let `X` be the blowup of `P^2_C` at ten general points. Hille--Perling
   supply a tilting bundle `T`; hence `Gamma=End_X(T)` is finite dimensional,
   has finite global dimension, and `Perf(X) ~= Perf(Gamma)` (lines 767--797).
2. Krah's thirteen line bundles form a maximal nonfull exceptional collection
   `E`. Its right orthogonal `P=E^perp` is a nonzero universal phantom. HKR and
   semiorthogonal additivity give `HH_*(P)=0` (lines 798--850).
3. Put `Lambda=Gamma tensor C[epsilon]/(epsilon^2)`. Choose bounded projective
   `Gamma`-complexes representing the thirteen exceptional objects, fold them
   into differential `Gamma`-modules `N_i`, and set
   `A=End_Lambda(Lambda + direct_sum_i N_i)` (lines 856--913). This is an
   ordinary finite-dimensional complex algebra.
4. For the idempotent of the `Lambda` summand, the quotient `C=A/AeA` is the
   stable endomorphism algebra of the `N_i`. Stable Homs are the direct sums of
   shifted derived Homs between the exceptional objects, so `C` is directed
   and has finite global dimension. The paper also constructs length-two
   projective `A`-resolutions of the projective `C`-modules. These are exactly
   the hypotheses needed for Chen's partial-resolution theorem (lines
   919--1091).
5. The appendix constructs compatible dg models rather than relying on an
   unproved uniqueness of enhancements. The resulting marked quotient square
   identifies the canonical dg singularity category by a Morita equivalence

   ```text
   D_sg(A) ~_Morita Perf(P tensor U),
   U=C[t,t^{-1}], |t|=1.
   ```

   See lines 1095--1213 and the dg construction at lines 1329--2181.
6. Shklyarov's Kunneth quasi-isomorphism and `HH_*(P)=0` imply
   `HH_*(D_sg(A))=0` (lines 1215--1262). The
   Wang--Arunachalam--Keller isomorphism
   `HH_p(D_sg(A)) ~= HH_{p-1}(A)` for `p>=2` therefore kills every
   `HH_n(A)`, `n>=1` (lines 731--756 and 1279--1291).
7. A nonzero object of `P` remains nonzero after tensoring with `U`: the
   degree-`t^0` endomorphism complex is a direct summand. Thus `D_sg(A)` is
   nonzero, which for a finite-dimensional algebra forces
   `gldim(A)=infinity` (lines 1293--1325).

## Load-bearing source checks

| Input | Exact use | Checked locator |
|---|---|---|
| Hille--Perling, arXiv:1110.5843v1 | A tilting bundle on the rational surface, with finite-dimensional finite-global-dimension endomorphism algebra and derived equivalence | `references/items/arxiv/1110.5843v1/source/arxiv-source.tex`, lines 487--496 and 527--534 |
| Krah, arXiv:2304.01269v2 | The length-thirteen collection is nonfull and its orthogonal is a universal phantom | `references/items/arxiv/2304.01269v2/source/phantom_on_rat_surface.tex`, lines 313--333 and 504--510 |
| Wei, arXiv:1202.4157v1 | Projective differential modules and the Gorenstein-projective/differential-module comparison used in folding | `references/items/arxiv/1202.4157v1/source/arxiv-source.tex`, lines 715--736 and 819--889 |
| Stai, arXiv:1510.03574v1 | Compression into the one-periodic category and its triangulated hull | `references/items/arxiv/1510.03574v1/source/main.tex`, lines 804--840 and 956--978 |
| Chen, arXiv:1307.6915v1 | Partial resolution induces the required singularity-category quotient | `references/items/arxiv/1307.6915v1/source/arxiv-source.tex`, lines 87--95 and 132--158; the paper correctly passes from the published left-module form to opposites |
| Chen--Wang, arXiv:2312.12138v1 | Canonical/Vogel dg singularity models and the Gorenstein comparison | `references/items/arxiv/2312.12138v1/source/arxiv-source.tex`, lines 574--586, 702--712, and 742--755 |
| Kuznetsov, arXiv:0904.4330v1 | HKR and Hochschild additivity for the surface semiorthogonal decomposition | `references/items/arxiv/0904.4330v1/source/arxiv-source.tex`, lines 2689--2707 and Corollary 7.5 as cited in the target |
| Shklyarov, arXiv:0710.1937v3 | Kunneth for Hochschild chain complexes of dg algebras, with no missing properness hypothesis | `references/items/arxiv/0710.1937v3/source/arxiv-source.tex`, lines 860--914 |
| Wang--Arunachalam--Keller, C. R. Math. 360 (2022), 491--496 | `HH_p(D_sg(A)) ~= HH_{p-1}(A)` for `p>=2` | Published Corollary 5, DOI `10.5802/crmath.318`; the stated basic-algebra scope extends by Morita invariance |

Gorchinskiy--Orlov, arXiv:1209.6183v3, is additionally used below. Their
Proposition at lines 969--994 identifies universal phantoms with zero
`K`-motive; lines 1020--1026 state the resulting vanishing of additive
Morita invariants.

## Internal audit points

- **Sides and tensor orientations.** The paper declares right-module
  conventions at lines 358--418. Evaluation makes the generator an
  `A`-`Lambda` bimodule, and the application of Chen's left-module result via
  opposites has the correct orientation.
- **Kernel in the partial resolution.** The equality
  `ker(- tensor_A M)=mod-(A/AeA)` follows from `_A M ~= Ae`, not merely from
  an informal quotient analogy. The projective-factor quotient and the
  self-extension of each folded `N_i` give the claimed finite projective
  dimensions.
- **Directed quotient.** Exceptional semiorthogonality gives vanishing below
  the diagonal and `C` on the diagonal, so the finite-dimensional stable
  endomorphism quotient is directed and has finite global dimension.
- **Enhancement compatibility.** This is the highest-risk step. The appendix
  explicitly builds the alternating lift, compression/periodization functor,
  pointed dg localization, and Chen dg lift. The marked exceptional objects
  are carried to their folds, so the two quotients being compared really are
  the required ones.
- **Kunneth.** Shklyarov's theorem applies to arbitrary dg algebras here. Over
  `C`, tensoring an acyclic complex with the Laurent dg algebra remains
  acyclic.
- **Nonvanishing after periodization.** The `t^0` component is a direct
  summand of complexes, so the identity of a nonzero phantom object cannot
  become a boundary by mixing Laurent degrees.

## Relation to other conjectures

### Han and tau-Han

R1 refutes the universal ordinary Han conjecture over finite-dimensional
complex algebras, and does so with all positive Hochschild homology zero rather
than merely eventual vanishing.

It gives no automatic refutation of the tau-Han conjecture. The audited fixed
map is

```text
HH_n^tau(A) ->> HH_n(A),             Han(A) => tauHan(A).
```

A zero target does not force the source to vanish. For a bound-quiver
presentation, Cibils--Lanzilotta--Marcos--Solotar identify infinitude of
`HH_*^tau(A)` with infinite plus global dimension. Accordingly:

- if the Kong--Liu--Shen algebra is not of infinite plus global dimension, it
  is also a counterexample to `tauHan_all`;
- if it is of infinite plus global dimension, this single algebra separates
  false `Han(A)` from true `tauHan(A)`.

The paper does not give an explicit basic bound quiver, the dimensions of the
folded modules, or the simple-pair Tor/Peirce data needed to decide this.
Moreover tau-Hochschild homology is not derived invariant, so the dg
singularity equivalence cannot decide the question. Extracting a presentation
is the precise remaining obstruction. Exact locators are
`references/items/arxiv/2509.05135v2/source/CLMS_tau_Happel_Han_052026.tex`,
lines 237 and 471 for failure of derived invariance, and lines 993--1017
for the plus-global-dimension criterion.

### Relation to known positive classes

Han's conjecture holds for commutative and monomial algebras. Thus neither the
constructed `A` nor any Morita-equivalent algebra can lie in either class.
There is also an indecomposable basic counterexample: decompose `A` into
blocks, choose a block of infinite global dimension, and observe that
Hochschild homology decomposes over the finite product. Passing to a basic
Morita representative preserves both global dimension and Hochschild
homology. For the positive-class input, see Han,
`references/items/arxiv/math-0408402v1/source/arxiv-source.tex`, lines 85--102
and 670--688 (the monomial theorem), and the commutative argument reviewed at
`references/items/arxiv/2301.07511v1/source/main.tex`, lines 612--624.

### Cartan matrix consequence

Krah's `P` is a universal phantom, hence every additive Morita invariant
vanishes on it. In particular

```text
C |-> K_0(Perf(C tensor U))
```

is an additive Morita invariant: tensoring with the fixed dg algebra `U`
preserves split exact sequences over `C`, and nonconnective algebraic
`K`-theory is localizing. Therefore

```text
K_0(Perf(P tensor U))=0.
```

The paper's dg Morita equivalence gives `K_0(D_sg(A))=0`. The localization
sequence contains

```text
K_0(per A) --C_A--> G_0(A) --> K_0(D_sg(A))=0.
```

Both groups on the left are free of the same rank, with bases the indecomposable
projectives and simple modules. The map is the Cartan matrix, so it is onto.
A later exact calculation of the one-periodic fold relation matrix sharpens
the sign to `det(C_A)=+1`. Indeed, the thirteen fold sequences contribute the
projective-coordinate block `2I_13`, the regular `Lambda` block is twice the
Cartan matrix of the thirteen-vertex quasi-hereditary algebra `Gamma`, and
the stable quotient is directed with determinant one. See
[`2026-08-10-213402-one-periodic-han-folding-is-determinant-one.md`](../../cartan-determinant-counterexample/notes/2026-08-10-213402-one-periodic-han-folding-is-determinant-one.md).
This is a `proved/agent` consequence of the audited literature. It refutes
only the converse "Cartan determinant one implies finite global dimension."
The Cartan determinant conjecture asserts the forward
finite-global-dimension implication and is untouched.

### No further implication claimed

The proof uses the unconditional homology theorem of
Wang--Arunachalam--Keller, not Keller's singular Hochschild **cochain**
conjecture. It therefore neither assumes nor resolves `KSHC`. Infinite global
dimension together with Hochschild-homology vanishing also says nothing by
itself about eventual Hochschild **cohomology** vanishing; the paper therefore
does not supply a new conclusion about Happel's conjecture. There is likewise
no known implication to FDC, GSC, ARC, GNC, or the other module-theoretic
conjectures in the project map. No status change for those conjectures is
justified.

## Canonical implications

- Add R1--R3 to the new paper-review ledger.
- Correct `homological-implications:44`: ordinary `Han_all` is refuted over
  finite-dimensional complex algebras.
- Correct `homological-implications:48` and the tau-Hochschild ledger: R1 is a
  concrete tau-Han candidate, not a tau-Han refutation.
- Add the new thread to `threads/INDEX.md`; do not connect KSHC or the
  module-theoretic conjecture nodes without new evidence.
