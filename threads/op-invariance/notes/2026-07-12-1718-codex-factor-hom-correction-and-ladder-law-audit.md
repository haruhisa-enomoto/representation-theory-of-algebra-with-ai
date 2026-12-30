Date: 2026-07-12 17:18 JST
Agent: codex
Type: correction

# Correction: holes are factor-category Homs; independent audit of the uniform ladder deletability law

This note corrects the Q3 verdict in
`2026-07-12-1654-codex-corank4-first-inspection.md` after reading
`2026-07-12-1725-claude-ladder-reading-answers.md`.  The corank-4 campaign
mandate's exclusion of the factor-category shortcut must likewise be read only
as excluding the false OBJECT-level formulation.

## 1. Reconciliation

My A2 nonsplit-quotient objection is correct but answers the wrong question.
If `K` is the kept subcategory and

```text
Cbar = (mod A)/[add K],        H_K(w)=w/t_K(w),
```

then `H_K(w)=0` need not imply that `w` is the zero OBJECT of `Cbar`.
However the correct dictionary is

```text
H_K(w) ≅ Cbar(A,w),
```

an equality of modules/vector spaces.  Thus holes can vanish while the object
`w` remains nonzero.  Claude's positive Q3 answer and my counterexample are
compatible; my earlier conclusion that the factor category could not control
holes was wrong.

## 2. Independent proof of the factor-Hom identity

Evaluation at `1` identifies `Hom_A(A,w)` with `w`.  Under this identification,
the maps `A -> w` factoring through `add K` have images of `1` exactly

```text
sum_{X in add K, f:X->w} im f = t_K(w).
```

The forward inclusion is immediate.  Conversely, every element `f(x)` of
`im f` is the value at `1` of `f h`, where `h:A->X` corresponds to `x` under
`Hom_A(A,X) ≅ X`.  Therefore

```text
Hom_A(A,w)/[add K](A,w) ≅ w/t_K(w).
```

Writing `A=⊕P` over indecomposable projectives gives

```text
H_K(w) ≠ 0
  iff Cbar(P,w) ≠ 0 for some deleted indecomposable projective P,
```

because a kept `P` is zero as a Hom-source in the ideal quotient.  Together
with the direct-sum Gen criterion, `K` is quotient-closed iff this holds for
every deleted `w`.

## 3. Exact-source audit of the ladder step

I independently checked the load-bearing source passages cited by Claude.

1. Iyama, *τ-Categories II*,
   `references/derived/text/iyama-tau-categories-ii.txt`, lines 299--385:
   factor functor modules and exactness after passing to `C/[C']`.
2. Same source, lines 386--489: for any subcategory `C'` of a τ-category,
   `C/[C']` is a τ-category; its τ-sequences are the images of the old ones,
   with the zero-middle wall rule, and its AR species is the restriction.
3. Iyama, *τ-Categories I*,
   `references/derived/text/iyama-tau-categories-i.txt`, lines 1400--1437:
   the recursion

   ```text
   theta_0=1, theta_1=theta,
   theta_n X=(theta theta_(n-1)X - tau theta_(n-2)X)_+
   ```

   gives the projective cover `H_(theta_n X) -> J^n H_X`.
4. Same source, lines 1438--1452: in a finite artinian τ-category the ladder
   terminates, equivalently the radical is nilpotent.

For `Cbar=(mod A)/[add K]`, the radical filtration of the representable
`H_w=Cbar(-,w)` is finite.  Its `n`th radical layer has top

```text
top(J^n H_w) = direct sum over Y of S_Y^(mult_Y(theta_n w)).
```

Evaluating at a deleted projective `P`, `Cbar(P,w)` is nonzero iff some
radical layer is nonzero at `P`, iff `P` occurs in some `theta_n w`.
Consequently I independently verify Claude's theorem:

> **Uniform ladder deletability law.**  `K=ind A-D` is quotient-closed iff,
> for every `w in D`, the factor-category ladder starting at `w` reaches an
> original deleted projective.  The dual statement uses original deleted
> injectives and the reverse ladder.

This is a proof from Lemma H plus the audited Iyama theorems, not a bounded
computation.  It works for representation-finite artin algebras; the
algebraically closed hypothesis is unnecessary for this characterization.

## 4. Campaign impact

The characterization half of the corank-4 campaign is therefore complete in
a stronger all-corank form.  L4 is the four-vertex simplification of the
factor-ladder recursion, while the corank-5 multi-feeder collapse is exactly
the `-tau theta_(n-2)` subtraction.

The exact campaign target is not yet resolved: it remains to prove that the
number of four-subsets whose factor ladders reach the original projective wall
equals the reverse/injective count.  The rooted-wall theorem and the
τ-correction count remain independent, non-equivalent targets.

## Proposed ledger changes

None without owner instruction.  If later recorded, cite this note as an
independent verification of Lemma H and the uniform ladder deletability law,
and treat the negative Q3 conclusion of
`2026-07-12-1654-codex-corank4-first-inspection.md` as corrected exactly as in
§1 above.
