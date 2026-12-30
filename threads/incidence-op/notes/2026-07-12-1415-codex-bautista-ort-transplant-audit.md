Date: 2026-07-12 11:55 JST
Agent: codex
Type: handoff

# Bautista versus ORT: the partial Coxeter chain is not an indecomposable-enumerating chain

## Outcome

The proposed Bautista--ORT transplant has one valid local component and two
independent missing global components.

1. At every step covered by Bautista's Theorem 4.1, all indecomposables except
   the old simple projective and the new simple injective are indeed matched.
   The exceptional-simple quotient boundary is exactly the direct-sum-safe
   recurrence proved in Proposition 5.1 of
   `2026-07-12-1405-codex-airt-projective-adapted-root-word.md`.
2. Bautista's Proposition 4.12 does **not** give a chain of length
   `|ind A|`, does not cross each indecomposable once, and does not reduce the
   algebra to a hereditary one.  It gives only a finite normalization of the
   poset of indecomposable projectives, stopping when all apices are well
   ordered.
3. After that normalization Bautista proves eventual preprojectivity by an
   Auslander--Reiten argument inside one module category.  This does not turn
   the individual AR vertices into successive simple projectives of abelian
   APR hearts.
4. ORT's hereditary induction uses more than reflection equivalence.  Its
   exceptional extension lemma has a valid APR analogue, but its proof that
   the next Coxeter letter increases length uses strict containment of
   preprojective ideals and injectivity of the ideal-to-subcategory encoding.
   Bautista has no replacement for this argument.

Thus the sources do not prove the tilted/incidence sorting theorem.  The exact
remaining requirements are an admissible-heart realization of the complete
root word and an independent exceptional-boundary-to-sorting theorem.  The
latter implies the desired profile formula when iterated and must not be
presented as a routine reduction.

## 1. What Proposition 4.12 actually says

Bautista assumes

```text
(*) every nonzero map between indecomposable projectives is monic.
```

Incidence algebras satisfy this condition.  For a specially chosen simple
projective `S`, Theorem 4.1 constructs the APR algebra `A#` and an equivalence

```text
mod_S(A)  ->  mod_E(A#),
```

where the two full subcategories omit, respectively, `S` and a new simple
injective `E`.  It also commutes with `DTr` on nonprojective indecomposables.
The exact primary locator is
`references/derived/text/bautista-algebras-close-hereditary.txt:2141-2166`.

Proposition 4.7 supplies a sufficient local choice of `S`, proves the APR
hypothesis `Hom(Tr D S,A)=0`, and proves that `A#` again satisfies `(*)`; see
the same text at lines `2242-2335`.  Proposition 4.12 then says only that a
finite iteration of such choices produces an algebra whose projective poset
has all apices well ordered; see lines `2355-2371`.  Its terminal condition is
about the projective poset.  There is no assertion there about:

- the length being `|ind A|`;
- the exceptional simples exhausting `ind A`;
- the terminal algebra being hereditary; or
- the resulting reflection letters forming the complete reduced root word.

The proof subsequently uses the well-ordered-apex condition to show that the
radical of every nonhereditary indecomposable projective is indecomposable
(Proposition 4.13, lines `2375-2413`).  Proposition 4.14 transports the
property "some positive power of `DTr` is projective" across the finite
normalization chain (lines `2414-2450`).  Section 5 then proves that property
for the normalized algebra by irreducible paths and almost-split sequences,
culminating in Theorem 5.6 at lines `2541-2566`.

Consequently Bautista proves

```text
every indecomposable is tau^{-r} P for some projective P,
```

but this is AR preprojectivity, not a simultaneous sequence of APR hearts.
A combinatorial source move in the stable translation quiver does not by
itself give a tilting module or an exact functor between module hearts.  For a
module-by-module transplant one would still have to prove at every move the
APR admissibility condition `Hom(tau^{-}S,A_current)=0` and show that the
successive exceptional simples cross every original indecomposable exactly
once.  Neither assertion occurs in Bautista.

## 2. The valid local boundary recurrence

I independently checked Proposition 5.1 of
`2026-07-12-1405-codex-airt-projective-adapted-root-word.md` against the APR
triangle.  Its two conditions on a nonexceptional set `D'` in `mod A#` are

```text
(Q) add(D' union {E}) is quotient closed;

(B) 0 -> Y' -> Z' -> E^m -> 0,  Y' in add D',  E not a summand of Z'
    implies Z' in add D'.
```

They are exactly what is needed, including quotients of arbitrary direct
sums.  The key points are:

- a nonzero map from the simple injective `E` to a different indecomposable
  is a split monomorphism, hence zero; therefore adjoining `E` creates no new
  nonexceptional quotient in (Q);
- a short exact sequence entirely in the two nonexceptional sectors is
  preserved by the APR equivalence;
- the APR derived equivalence rotates
  `0 -> S^m -> Y -> Z -> 0` into
  `0 -> F(Y) -> F(Z) -> E^m -> 0`;
- for a general epimorphism from `add D`, decomposing its kernel as
  `K_0 direct-sum S^m` first gives an ordinary common-sector quotient and
  then precisely one boundary sequence of type (B).

This proves the size-preserving bijection

```text
{Q-closed D in ind A with S absent}
  <-> {E-boundary-closed D' in ind A# with E absent}
```

and hence the exact factorization

```text
R_Q(A;q)=(1+q) B_E(A#;q).
```

The factor `1+q` is the free choice of the old simple projective.  This is a
genuine local theorem, but `B_E` is not the ordinary quotient profile of the
reflected algebra.

## 3. Where ORT uses hereditary preprojective ideals

ORT's reflection setup is at
`references/items/papers/oppermann-reiten-thomas-quotient-closed-subcategories-of-quiver-representations/source/arxiv_2014-01-10.tex:1752-1800`.
Lemma 8.1 proves both quotient closure after reflection and exactly the
exceptional extension condition

```text
0 -> Y' -> Z' -> (S')^r -> 0.
```

The next induction step is not formal from that lemma.  At lines `1833-1844`
ORT assumes a forbidden left descent, writes `w=s_1v`, and uses:

```text
C(I_v) subset C(I_w)                  (exceptional-extension closure),
I_v strictly contains I_w             (preprojective-ideal length),
```

together with the theorem that the relevant ideal is determined by its
subcategory, to obtain a contradiction.  At lines `1857-1877` a tensoring
diagram with the ideals then identifies the reflected category.  These are
the steps which certify reducedness and the leftmost word, not merely the BGP
equivalence.

For a Bautista algebra there is no checked analogue of `I_w`, no strict ideal
chain indexed by Coxeter length, and no injective ideal-to-subcategory map.
Therefore ORT's proof cannot be transplanted by replacing its reflection
functor with Bautista's functor alone.

## 4. Exact independent lemmas still needed

The AIRT construction in
`2026-07-12-1405-codex-airt-projective-adapted-root-word.md` supplies a
complete reduced inversion word for every representation-finite tilted
algebra.  The corrected six-point word further shows that a suitable braid
representative can be Hom-forward in a hard incidence example.  These root
facts do not provide the following two categorical assertions.

### (H) Admissible-heart realization

Find a braid representative whose inversion order is realized by successive
valid simple-projective APR hearts, with the exceptional simples enumerating
all indecomposables once.  AR preprojectivity alone does not imply (H).

### (T) Exceptional trace/sorting compatibility

For each step, identify the boundary family `(Q)+(B)` with the appropriate
left-ascent half of the sorting antimatroid, retaining reducedness and all
collective trace premises.  In polynomial form this is the open identity
labelled (6.3) in `2026-07-12-1405-codex-airt-projective-adapted-root-word.md`.

Statement (T), iterated through (H), yields the complete tilted-window
formula and is therefore target-strength unless supplied with a genuinely
independent proof, as the preprojective ideals supply in the hereditary case.
No theorem in Bautista, AIRT, or ORT proves (H) or (T) for the incidence
class.

No OP or weak-OP counterexample is found in this audit.

## Proposed ledger changes

- Record the exact source limitation: Bautista Proposition 4.12 normalizes
  the projective poset but does not enumerate all indecomposables by APR
  reflections or reach a hereditary algebra.
- Cross-reference Proposition 5.1 of
  `2026-07-12-1405-codex-airt-projective-adapted-root-word.md` as the valid
  direct-sum-safe exceptional-boundary recurrence.
- Record that ORT's reducedness step uses strict preprojective-ideal
  containment and ideal/subcategory injectivity, for which Bautista supplies
  no analogue.
- Keep (H) and (T) open and separate; do not treat AR preprojectivity or the
  complete AIRT root word as a quotient-closure theorem.
