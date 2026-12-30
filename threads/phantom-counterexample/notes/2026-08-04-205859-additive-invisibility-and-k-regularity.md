# Additive invisibility and K-regularity of the KLS algebra

Date: 2026-08-04T20:58:59+09:00
Agent: codex

## Scope

This note isolates the part of the Kong--Liu--Shen construction that is
formal for additive invariants, and then records two consequences for their
finite-dimensional algebra.  The results substantially enlarge the reusable
mechanism beyond Hochschild homology, but they do not yet refute a second
named conjecture.

Write `P` for Krah's dg universal phantom and
`U=C[t,t^{-1}]`, with `|t|=1` and zero differential.  Let `A` be the KLS
algebra, so that

```text
D_sg(A) ~=_Morita Perf(P tensor U).
```

For the statements involving the radical quotient, let `B` be the
26-simple basic representative used in the KLS structural calculation, put
`J=rad(B)`, and write `E=B/J ~= C^26`.

## 1. The tensor-stable phantom lemma

**Proposition.**  Let `F` be any additive invariant of small
`C`-linear dg categories in the Morita sense.  For every small dg category
`D`,

```text
F(P tensor^L D)=0.
```

In particular,

```text
F(D_sg(A))=0.
```

**Proof.**  Krah proves that `P` is a universal phantom.  Gorchinskiy--Orlov
identify a universal phantom with a zero integral `K`-motive and state that
every additive Morita invariant vanishes on it.  For fixed `D`, the functor

```text
C |-> F(C tensor^L D)
```

is again additive: derived tensoring with `D` preserves Morita equivalences
and split exact sequences.  Applying the universal-phantom statement to this
new additive invariant gives `F(P tensor^L D)=0`.  Morita invariance and the
KLS equivalence give the last assertion.  The symmetric monoidal structure
on the additive Morita category gives the equivalent motive-level proof.

The source inputs are:

- Krah, arXiv:2304.01269v2, TeX lines 504--510: the particular category
  `P` is a universal phantom;
- Gorchinskiy--Orlov, arXiv:1209.6183v3, TeX lines 969--994 and
  1020--1026: universal phantom iff its integral `K`-motive is zero, and
  additive invariants vanish on a universal phantom;
- Bernardara--Tabuada, arXiv:1304.6345v1, TeX lines 282--291 and
  399--422: the additive-invariant definition, examples, tensor product,
  and universal additive motive;
- Kong--Liu--Shen, arXiv:2608.00177v1, TeX lines 1189--1212: the dg
  singularity-category Morita equivalence.

Thus the conclusion applies, with the conventions of the cited additive
theory, to connective and nonconnective algebraic `K`-theory, `KH`, the
mixed complex and hence `HH`, `HC`, `HN`, and `HP`, as well as `THH` and
`TC`.  It is important that this says nothing formal about Hochschild
**cochains**, Ext-patterns, injective dimensions, or tau-Hochschild
invariants.

The category being invisible does not mean it is zero: KLS prove that a
nonzero identity morphism survives periodization and hence
`D_sg(A) != 0` (TeX lines 1293--1324).

## 2. Spectrum-level Cartan equivalence

**Corollary.**  The Cartan comparison is an equivalence of nonconnective
`K`-theory spectra:

```text
K(Perf(A))  ~=  K(D^b(mod-A)).
```

Equivalently, with `G(A):=K(D^b(mod-A))`,

```text
K(A) ~= G(A)
```

in every degree, although `gldim(A)=infinity`.

**Proof.**  The exact sequence of small stable categories

```text
Perf(A) -> D^b(mod-A) -> D_sg(A)
```

is sent by nonconnective `K`-theory to a cofiber sequence.  The last term is
contractible by the tensor-stable phantom lemma, so the first map is an
equivalence.  Blumberg--Gepner--Tabuada define localizing invariants and list
nonconnective `K`-theory among them at arXiv:1001.2282v4, TeX lines 397--428
and 4106--4132; lines 4859--4864 explicitly record localization for
nonconnective `K`-theory.

This strengthens the earlier `K_0(D_sg(A))=0` and unimodular-Cartan
deduction.  It still does not refute the Cartan determinant conjecture,
whose hypothesis is finite global dimension and whose direction is the
opposite one.

## 3. The radical quotient and polynomial K-regularity

**Proposition.**  For `q:B -> E=B/J ~= C^26`:

1. `q` is a quasi-isomorphism of mixed complexes.  Hence all relative
   Hochschild, cyclic, negative-cyclic, and periodic-cyclic groups of
   `(B,J)` vanish.
2. `q` induces `K_n(B) ~= K_n(E)` for every `n>=0`.
3. `B` is `K_n`-regular for every `n>=0`: for every `r>=0`,

   ```text
   K_n(B) ~= K_n(B[x_1,...,x_r]).
   ```

All three conclusions coexist with `gldim(B)=infinity`.

**Proof.**  The KLS theorem gives `HH_n(B)=0` for `n>=1`.  The characteristic
zero chi-law in `tau-hochschild:6` gives `dim HH_0(B)=26`.  The quotient map
is surjective on `HH_0`; since `HH_0(E)=C^26`, it is an isomorphism there,
and it is an isomorphism between zero groups in positive degrees.  The map of
mixed complexes is therefore a quasi-isomorphism.

Goodwillie's relative Chern-character theorem says that for a nilpotent ideal
`I` in a unital `Q`-algebra `R`,

```text
K_*(R,I) ~= HN_*(R,I).
```

See Cortiñas--Weibel, arXiv:0807.1811v3, TeX lines 184--207.  Applying it to
`(B,J)` gives vanishing relative `K_n` for `n>=1`; nilpotent idempotent
lifting gives the `K_0` isomorphism.

For a polynomial algebra `S=C[x_1,...,x_r]`, naturality of Shklyarov's
Hochschild Kunneth quasi-isomorphism shows that

```text
B tensor S -> E tensor S
```

is again a Hochschild-chain, hence mixed-complex, quasi-isomorphism.  The
Kunneth theorem is arXiv:0710.1937v3, TeX lines 860--914.  Its kernel
`J tensor S` remains nilpotent, so Goodwillie again gives a `K_n`-isomorphism
for `n>=1`, and idempotent lifting gives degree zero.  Polynomial homotopy
invariance for the regular algebra `E` and the natural comparison square then
give `K_n`-regularity of `B`.

## 4. Consequences for target selection

The construction therefore fools substantially more than Hochschild
homology:

```text
nonzero D_sg(A)
but every additive invariant of D_sg(A) vanishes;

gldim(B)=infinity
but B -> B/rad is a mixed-complex and connective K-equivalence,
and B is K_n-regular for every n>=0.
```

This yields two exact guardrails.

- It refutes the direct noncommutative dimension-zero analogue of Vorst's
  regularity implication, but not Vorst's named conjecture: the latter is
  explicitly a statement about commutative finite-type algebras.
- It shows that the monomial hypothesis in the Igusa--Zacharia relative
  cyclic criterion cannot simply be removed.  That criterion is a theorem
  for monomial relation algebras; no sourced named conjecture asserting its
  extension to all finite-dimensional algebras was found.

Accordingly additive-invariant detection is now a reusable exclusion screen,
not by itself a completed campaign target.  A second named counterexample
must either supply a source-specific comparison not yet identified, or use a
nonadditive part of the KLS construction.

## Canonical implications

- Record tensor-stable additive invisibility as the main reusable KLS
  compiler theorem.
- Strengthen the Cartan consequence from `K_0` to a spectrum equivalence
  `K(A) ~= G(A)`.
- Record the mixed-complex radical equivalence and full nonnegative
  `K_n`-regularity of the 26-simple basic representative.
- Do not count the noncommutative Vorst analogue or the nonmonomial cyclic
  extension as a named-conjecture resolution.
