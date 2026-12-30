Date: 2026-07-14T22:22:36+09:00
Agent: codex
Type: synthesis
Strand: marked-ideal-factors
Campaign: one-sided-factor-gap
Related strands: cotilting-factors, factor-tau-ladders, exact-rejectivity

# Universal separation theorem for every one-sided closed ideal factor

## 0. Outcome

Combining the torsion image-reduction lemma from
`2026-07-14-221801-codex-torsion-image-reduction-closes-one-sided-gap.md`
with the old/new-wall and coatom arguments gives a complete static
classification for every Enomoto ideal factor in the representation-finite
scope.

Let `R` be an additive subcategory of `mod A` which is either
submodule-closed or quotient-closed, and put

```text
E_R=(mod A)/[R].
```

Equip `E_R` with its canonical `R`-conflation exact structure.  Then every
full additive subcategory `D` of `E_R` satisfies

```text
Dfl(D) iff RR(D),             Infl(D) iff LR(D).              (0.1)
```

Thus the intrinsic essential-ladder tests and the full exact-wall visibility
tests agree on both sides of every one-sided closed factor.  The only static
distinction left is the original old wall versus the full relative wall.

## 1. Ambient-relative families and genuine shells

Let `B` be the inverse image of `D` in `mod A`.  Define

```text
Qamb(D): B is quotient-closed,
Samb(D): B is submodule-closed.
```

The old/full-wall dictionary and (0.1) give

```text
Qamb  subset Dfl=RR,
Samb  subset Infl=LR.                                      (1.1)
```

Define the genuine shells

```text
Pnew(R) = {pi(tau^-Y) :
           Y in ind R is noninjective and tau^-Y not in R},

Inew(R) = {pi(tau X) :
           X in ind R is nonprojective and tau X not in R}.
```

The ideal-quotient radical lemma shows that their displayed objects remain
nonzero indecomposable and distinct; they do not overlap the corresponding
old wall.  Enomoto's wall formulas are the disjoint decompositions

```text
ind P(E_R) = surviving old projectives disjoint-union Pnew(R),
ind I(E_R) = surviving old injectives disjoint-union Inew(R). (1.2)
```

Consequently the whole-family equality criteria are

```text
Qamb=Dfl=RR       iff Pnew(R) is empty,
Samb=Infl=LR      iff Inew(R) is empty.                       (1.3)
```

If a shell is empty, the corresponding old and full walls coincide, so the
two Hom-visibility tests are identical.  If `Q=tau^-Y` is a genuine
projective shell, the coatom excluding `pi Q` is deflation-closed/right
rejective, while its ambient lift omits the nonprojective module `Q` and is
not quotient-closed by the projective-cover test.  The injective statement is
dual.  This proof uses only existence of the canonical factor, so either
one-sided closure hypothesis suffices.

## 2. Coatom coefficients and boundary charge

Put

```text
s   = |ind R|,
p_R = number of indecomposable projective A-modules in R,
i_R = number of indecomposable injective A-modules in R,
e_R = |{X in ind R : X nonprojective and tau X in R}|.
```

The restricted tau graph is a partial permutation, so

```text
|Pnew(R)| = s-i_R-e_R,
|Inew(R)| = s-p_R-e_R,
|Pnew(R)|-|Inew(R)| = p_R-i_R.                              (2.1)
```

If `m=|ind E_R|>=1`, the coatom lemma gives

```text
[q^(m-1)](F_RR-F_Qamb) = |Pnew(R)|,
[q^(m-1)](F_LR-F_Samb) = |Inew(R)|.                          (2.2)
```

If `t` is the number of simple `A`-modules, both full exact walls have
cardinality

```text
t+s-p_R-i_R-e_R.                                            (2.3)
```

Equations (2.1)--(2.3) require no semisimplicity.  The raw partial-permutation
identity (2.1) is valid for any finite additive `R`; the one-sided closure
hypothesis supplies the exact factor and the ambient-relative interpretation.

## 3. Full lower-rank interaction state

The shell-support hypergraph from the semisimple campaign is also static and
does not require a semisimple packet.  For fixed `D`, form

```text
U_D=E_R/[D]=(mod A)/[B].
```

For every outsider `X` not detected by the original old projective wall,
put

```text
H_X^+(D)={Q in Pnew(R): Hom_(U_D)(Q,X) is nonzero}.           (3.1)
```

A projective-shell subset `T` added to the old wall detects every outsider
exactly when `T` meets every `H_X^+(D)`.  Hence the complete plus-side static
interaction datum is the transversal hypergraph of (3.1).  In particular:

```text
D in Qamb    iff there are no old-undetected outsiders,
D in RR      iff every H_X^+(D) is nonempty.                 (3.2)
```

The injective-shell construction is dual.  This is computable from the
marked factor Hom data, equivalently by the established radical-layer
recurrence on the marked AR quiver.  Semisimplicity was needed for the
order-independent constituent-by-constituent iteration theorem, not for the
static hypergraph criterion.

## 4. Proof audit and exact scope

The coordinator independently checked the image-reduction proof.  A second
agent audit also verified every step: quotient closure puts both `im g` and
`D_0/im g` in the torsion class, deflation closure permits the quotient
domain, and right minimality forces the quotient map to be monic, a
contradiction.  The dual kernel reduction in a torsionfree class is exact.
Exact equivalences preserve all closure, approximation, monicity/epicity, and
rejectivity properties used here.

```text
independently reproved: codex coordinator 2026-07-14
independently audited: codex agent 2026-07-14
```

As a non-load-bearing bounded control, every one-sided quotient-closed killed
class in all orientations of hereditary `A_2,A_3,A_4` showed `Dfl=RR`: 2,
42, and 660 killed-class cases, covering 4, 256, and 16,784
deflation-closed subcategories respectively.  No broader computational claim
is needed for the theorem.

The result concerns factors covered by Enomoto's one-sided closure theorem.
It does not give an exact structure to a naked factor by arbitrary `add P`,
nor does it assert (0.1) for arbitrary exact categories.  Split exact
categories supply abstract `Dfl/RR` gaps, so the torsion/torsionfree
realization is load-bearing.

## 5. Program consequence

The one-sided gap subcampaign closes positively.  For closed killed
subcategories there are not three different intrinsic families to track:
on each side there are only the ambient old-wall family and the common
relative-exact/rejective full-wall family.  Their equality, first discrepancy,
boundary charge, and complete lower-rank shell interaction datum are now all
explicit.

This saturates the static closed-factor dictionary.  The next genuinely new
boundary is the naked ideal factor by `add P`: it has an underlying finite
tau-category and intrinsic rejectivity, but the closed-factor theorem no
longer supplies a canonical relative exact structure or old/full shell wall.
Any return to arbitrary projective deletion should first determine the
minimal extra marked/exact-envelope data needed to recover that dictionary.

## Proposed ledger changes

- Strengthen row 57: either submodule closure or quotient closure of the
  killed `R` gives both `Dfl=RR` and `Infl=LR`.
- Extend rows 59--60 from semisimple/two-sided static separation to every
  one-sided closed factor, retaining semisimplicity only for exact iteration.
- Close O9's one-sided gap discriminator positively and move the active
  program boundary to the minimal exact/marked envelope of a naked
  projective factor.
