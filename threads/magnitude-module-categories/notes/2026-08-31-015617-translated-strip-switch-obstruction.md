# Translated fixed-charge strips and the switch obstruction

Date: 2026-08-31T01:56:17+09:00

Agent: Codex (GPT-5.6)

## Scope and status

Continue Claim 61's cover-free no-second-fork attack.  This stratum tests the
most direct way of supplying the translated monomorphism which the previous
fork argument was missing.  Brenner's exact switch theorem gives a strong
local classification, but the proposed global polarity shortcut does not
prove `(NF_m)` or `(NF_e)`.  The universal no-second-fork assertions remain
open.

No covering, unfolding, pushdown, or finite-hammock theorem is used.

## 1. The admissible local switch theorem

Let

```text
0 -> A -> B --g-> C -> 0
```

be exact, with `g` irreducible.  Brenner proves that if the direct translate
`tau g` is monic, then `A` has simple top,

```text
top(A) isomorphic to soc(coker(tau g)),
```

and exactly one of `A` and `coker(tau g)` is simple.  The dual statement says
that if `h` is an irreducible monomorphism and `tau^(-1)h` is epic, then
`coker(h)` has simple socle, this socle is the top of
`ker(tau^(-1)h)`, and exactly one of these two modules is simple.

This is an arbitrary-Artin-algebra theorem.  It classifies a switch once the
translated arrow has the opposite polarity; it does not say that translation
preserves or reverses polarity.

Source: Sheila Brenner, *The Auslander translate of a short exact sequence*,
Colloq. Math. 78 (1998), 49--56, Theorem 7 on printed page 55 and its dual;
local derivative
`references/derived/text/brenner-auslander-translate-short-exact-sequence.txt`,
lines 410--452.  The theorem statement was checked against the rendered page
`references/derived/pages/the-Auslander-translate-of-a-short-exact-sequence_p7.png`.

## 2. Why a fixed strip need not have one translated phase

For Claim 61's monic strip write

```text
f_r: tau X_r -> X_(r+1),                  0<=r<=n,
```

with fixed cokernel.  If inverse translation carried every intervening
two-middle mesh to another two-middle mesh, the arrows `tau^(-1)f_r` and
`tau^(-1)f_(r-1)` would again be opposite ports, and hence would have the same
mono--epi polarity.  The premise is not automatic.  Translation can remove a
boundary summand or introduce its complementary projective/injective term, so
the shifted mesh can have one or three middle summands.  At such a correction
the two translated occurrences need not have the same polarity.

This is visible in the exact corpus.  Among nonsimple-charge components, the
inverse-translated monic phase profile is

```text
1,429 epic only,       9,882 monic only,       12 genuinely mixed;
```

and the forward-translated epic profile is

```text
9,881 epic only,       1,404 monic only,       12 genuinely mixed.
```

Thus neither global translation-polarity preservation nor global phase
constancy is a valid lemma, even in the current finite diagnostic scope.

## 3. The critical source is homogeneous, but either phase occurs

The restriction to Claim 61's critical sources is considerably sharper.  In
all 749 terminal states, each monic fixed-cokernel component born at an upper
port of type `33` has a pure inverse-translated phase, and each epic
fixed-kernel component born at a lower port of type `00` has a pure
forward-translated phase.  There is no mixed or untranslated critical
component.  The exact profiles are

```text
type 33 monic sources:
  nonsimple charge: 67 epic, 32 monic;
  simple charge:    322 epic, 98 monic;

type 00 epic sources:
  nonsimple charge: 32 epic, 68 monic;
  simple charge:    102 epic, 344 monic.
```

Equivalently, on the individual critical source arrows,
`tau^(-1)` sends the 519 type-`33` monomorphisms to 389 epimorphisms and 130
monomorphisms, while `tau` sends the 546 type-`00` epimorphisms to 412
monomorphisms and 134 epimorphisms.

This homogeneity does not determine the finite endpoint.  The six finite
type-`33` components all end at lower type `(0,2)`, but their phase split is

```text
nonsimple charge: 1 epic;
simple charge:    2 epic, 3 monic.
```

Dually, the six finite type-`00` components all end at upper type `(1,3)`,
with profile

```text
nonsimple charge: 1 monic;
simple charge:    3 epic, 2 monic.
```

Hence both translated polarities occur at the desired finite endpoint, and
charge simplicity does not select one.  Brenner's switch dichotomy supplies
additional structure in the epic/monic switch cases, but it cannot by itself
exclude a hypothetical second fork.

The diagnostic was run through
`.research-scratch/magnitude-module-categories/probe_fixed_component_endpoint_types.py`
over the same source-faithful `qpa`, `GF(2)`, right-module, uncapped 749-state
manifest used in Claim 61.  It is finite evidence only.

## 4. Adjacent exact-category and kernel results

Ringel--Schmidmeier's formula

```text
tau_S(f)=Mimo(tau_Lambda(Cok(f)))
```

computes Auslander--Reiten translation in the submodule category.  It gives a
natural language for the monomorphism objects in a fixed-cokernel strip, but
the right side retains the full quotient morphism, not only its cokernel
module.  No consequence located in that paper forces two base-category
three-mesh endpoints to be incompatible.  It therefore supplies no closing
lemma for `(NF_m)` at present.

Source: Claus Michael Ringel and Markus Schmidmeier, *The Auslander--Reiten
Translation in Submodule Categories*, arXiv:math/0504301v1, Theorem 5.1;
local source `references/items/arxiv/math-0504301v1/source/arxiv-source.tex`,
lines 1180--1215.

Brenner's later theorem on the kernel of an irreducible map strengthens
Krause by allowing decomposable domain and range.  Its dual is already the
charge-anchor input recorded in Claims 31 and 33: a nonsimple cokernel of an
irreducible monomorphism has an indecomposable one-middle anchor, and every
irreducible map into it is epic.  It does not make the canonical injection in
Claim 56's opposite-charge extension irreducible, so it does not close the
second fork either.

Source: Sheila Brenner, *On the kernel of an irreducible map*, Linear Algebra
Appl. 365 (2003), 91--97, Theorem 1, Corollary 6, and the dual remark;
local derivative `references/derived/text/brenner-kernel-irreducible-map.txt`,
lines 21--42, 201--202, and 455--456.

## 5. Revised proof frontier

The translated-strip attack has isolated but not removed the missing input.
A successful continuation would have to prove one of the following stronger
facts intrinsically:

1. a second endpoint fork prevents the projective/injective correction in
   every shifted internal mesh and then use more than polarity constancy to
   construct a sectional bypass; or
2. the two endpoint forks force a nonextremal interval in the fixed-cokernel
   factor order which contradicts finite radical degree; or
3. bypass individual-path uniqueness and orient the minimal two-colour Hall
   obstruction directly.

The bare assertions that translation preserves polarity, reverses polarity,
or has a componentwise phase are now excluded.  The next stratum should not
add another phase statistic; it should attack the endpoint factorization or
the minimal Hall core.

## Canonical implications

- Keep Claim 61's no-second-fork assertions open.
- Record Brenner's switch theorem as admissible local structure, not as a
  translated-polarity theorem.
- Retire translation phase as a standalone route to `(NF_m)` and `(NF_e)`.
- Return the primary campaign frontier to an intrinsic endpoint-factorization
  contradiction or a direct orientation of the alternating Hall core.
