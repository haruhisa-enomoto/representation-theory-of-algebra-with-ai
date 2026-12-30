Date: 2026-07-14T22:00:43+09:00
Agent: codex
Type: proof
Strand: marked-ideal-factors
Campaign: semisimple-shell-interaction
Related strands: cotilting-factors, factor-tau-ladders, op-induction

# Semisimple coatom and shell-charge theorem

## 0. Statement

Let `A` be a basic representation-finite artin algebra and let

```text
R = add(S_1 + ... + S_r)
```

for pairwise nonisomorphic simple modules `S_i`.  All counts below are counts
of isomorphism classes, so multiplicities in a nonbasic choice of the
semisimple generator do not matter.  Put

```text
E = (mod A)/[R],             pi: mod A -> E,
m = |ind E|.
```

Give `E` its canonical `R`-conflation exact structure.  Define the genuine
new shells

```text
Pnew = { pi(tau^- S_i) :
         S_i is noninjective and tau^- S_i is not in R },

Inew = { pi(tau S_i) :
         S_i is nonprojective and tau S_i is not in R }.
```

Then every displayed object is a nonzero indecomposable, distinct displayed
objects are nonisomorphic, and neither shell overlaps the corresponding old
wall.  More precisely,

```text
ind P(E)
  = {pi P : P indecomposable projective and P not in R}
    disjoint-union Pnew,

ind I(E)
  = {pi I : I indecomposable injective and I not in R}
    disjoint-union Inew.                                      (0.1)
```

Let `F_Qamb`, `F_Dfl`, `F_Samb`, and `F_Infl` be the size-generating
polynomials for ambient quotient closure, relative deflation closure,
ambient submodule closure, and relative inflation closure in `E`.  Set

```text
Cplus  = F_Dfl  - F_Qamb,
Cminus = F_Infl - F_Samb.
```

For `m>=1`, the coatom coefficients are

```text
[q^(m-1)] Cplus  = |Pnew|,
[q^(m-1)] Cminus = |Inew|.                                   (0.2)
```

If `p` is the number of killed projective simple isoclasses and `i` the
number of killed injective simple isoclasses, then the exact shell-charge
law is

```text
|Pnew| - |Inew| = p - i.                                     (0.3)
```

Thus same-factor plus/minus equality is not expected, but its first possible
top discrepancy is a boundary charge determined only by which killed
simples are projective and injective.

## 1. Survivors in an ideal quotient

The following elementary lemma removes all quotient-isoclass ambiguities.
Let `C` be any additive subcategory of `mod A`, closed under summands, and
let `X,Y` be indecomposables outside `C`.

1. `pi X` is nonzero and indecomposable.
2. If `pi X` and `pi Y` are isomorphic, then `X` and `Y` were already
   isomorphic in `mod A`.

Indeed, the ideal `[C](X,X)` is contained in the radical of the local ring
`End_A(X)`.  If an element of this ideal were a unit, then `id_X` would
factor through `C`, making `X` a summand of an object of `C`.  Hence

```text
End_E(pi X) = End_A(X)/[C](X,X)
```

is local.  If `pi f:pi X->pi Y` is an isomorphism with inverse `pi g`, then

```text
gf-id_X in [C](X,X),       fg-id_Y in [C](Y,Y).
```

Both `gf` and `fg` are therefore units.  Thus `f` has both a left and a
right inverse and is an isomorphism.  Also `pi X=0` is equivalent to
`X in C`, by the same summand argument.

Consequently the indecomposable isoclasses of `E` are exactly the images of
the indecomposable modules outside `R`; in particular `m=|ind A|-r` here.

## 2. Identification of the genuine shells

Enomoto's factor theorem gives

```text
P(E) = add pi(A,tau^-R),       I(E) = add pi(DA,tau R).        (2.1)
```

The Auslander--Reiten translation is a bijection

```text
ind(nonprojectives)  <->  ind(noninjectives),
```

with inverse `tau^-`.  Hence:

- `tau^- S_i`, when defined, is indecomposable and nonprojective;
- `tau S_i`, when defined, is indecomposable and noninjective;
- distinct killed simples have distinct defined `tau^-` images and distinct
  defined `tau` images.

A translate vanishes in the ideal quotient exactly when it lies in `R`.
For a semisimple `R`, this means exactly that the translate is one of the
killed simple isoclasses.  An external `tau^- S_i` cannot overlap the old
projective wall because it is nonprojective in `mod A`; the quotient lemma
shows it cannot become isomorphic to an old projective after applying `pi`.
The injective assertion is dual.  This proves the disjoint decompositions
(0.1), including all possible quotient-isoclass issues.

## 3. Coatom lemma

Let `X` be an indecomposable object of a finite Krull--Schmidt exact category
with enough projectives, and let `D_X` be the full additive coatom containing
every indecomposable except `X`.  Then

```text
D_X is deflation-closed  iff  X is exact-projective.           (3.1)
```

If `X` is projective and a deflation from an object of `D_X` has a target
with an `X` summand, composing with the split projection onto `X` gives a
deflation onto `X`.  It splits, forcing `X` to be a summand of the source,
which is impossible.  Conversely, if `X` is not projective, choose a
projective deflation `P->>X`.  No summand of `P` is isomorphic to `X`, since
that would make `X` projective.  Thus `P` lies in `D_X`, and this deflation
violates deflation closure.  Dually,

```text
D_X is inflation-closed  iff  X is exact-injective.            (3.2)
```

There is an ordinary module version.  Let `B_X` contain every
indecomposable `A`-module except `X`.  A projective cover shows

```text
B_X is quotient-closed  iff  X is projective,                  (3.3)
```

and an injective envelope gives

```text
B_X is submodule-closed iff  X is injective.                   (3.4)
```

For example, when `X` is projective, any epimorphism from an object of
`B_X` onto a module having `X` as a summand would split after projection to
`X`, contradicting Krull--Schmidt.  The converse is the projective-cover
argument.  Equations (3.2) and (3.4) are dual.

Every rank-`m-1` subcategory of `E` is one of the `D_X`.  By (3.1) and
(0.1), the relative deflation-closed coatoms are indexed by the surviving
old projectives together with `Pnew`; by (3.3), the ambient quotient-closed
coatoms are indexed only by the surviving old projectives.  Their difference
is `|Pnew|`.  The dual argument gives `|Inew|`.  This proves (0.2).

The inclusions whose differences define `Cplus` and `Cminus` can also be
seen directly: an `R`-conflation is an ordinary short exact sequence, so an
ambient quotient-closed lift is closed under its deflation targets, and an
ambient submodule-closed lift is closed under its inflation sources.

## 4. Internal and periodic tau edges

Let

```text
e = |{ S_j in ind R : S_j is nonprojective and tau S_j is in R }|.
```

This is the number of internal `tau` edges on the killed simple set.  Since
`tau` and `tau^-` are inverse bijections on their domains, it is also the
number of killed noninjective simples whose `tau^-` translate is killed.

Among the `r` killed simples, `tau^-` is defined on exactly `r-i` of them.
Exactly `e` of those translates are internal and vanish in the factor.
Similarly, `tau` is defined on exactly `r-p` killed simples and exactly `e`
of those translates are internal.  Therefore

```text
|Pnew| = r-i-e,
|Inew| = r-p-e.                                                (4.1)
```

Subtracting proves (0.3).

This argument includes all periodic cases.  A loop `tau S_j=S_j` counts as
one internal edge and contributes to neither shell.  A longer `tau`-cycle
inside `R` contributes all its edges to `e` and has no boundary shell.  A
projective-injective killed simple contributes once to both `p` and `i`, has
neither translate, and cancels from the charge.  There is no hidden
multiplicity: the restricted `tau` graph is a partial permutation graph.

Equivalently, `Pnew` is the set of `tau` edges entering the killed set from
its complement, while `Inew` is the set leaving it.  Formula (0.3) is the
finite divergence identity for this partial permutation, whose missing
outgoing vertices are the projectives and whose missing incoming vertices
are the injectives.

## 5. Extension to a general two-sided closed killed subcategory

The theorem extends without semisimplicity.  Let `R` now be any additive
subcategory of `mod A` that is both submodule-closed and quotient-closed,
and put `s=|ind R|`.  Define

```text
Pnew(R) = { pi(tau^-Y) :
            Y in ind R is noninjective and tau^-Y not in R },

Inew(R) = { pi(tau X) :
            X in ind R is nonprojective and tau X not in R }.
```

Let `p_R` and `i_R` be the numbers of indecomposable projective and
indecomposable injective modules in `R`, respectively, and let

```text
e_R = |{X in ind R : X is nonprojective and tau X is in R}|.
```

The same ideal-quotient lemma, exact-wall formula, and coatom argument give

```text
[q^(m-1)] Cplus  = |Pnew(R)| = s-i_R-e_R,
[q^(m-1)] Cminus = |Inew(R)| = s-p_R-e_R,                      (5.1)

|Pnew(R)|-|Inew(R)| = p_R-i_R.                                (5.2)
```

Here the right side of (5.2) counts all killed indecomposable projectives
and injectives, not merely simple ones.  Enomoto's theorem applies because
`R` has the required closure, supplies enough projectives and injectives,
and both handed closure/rejectivity dictionaries are available.  In fact,
the raw boundary identity (5.2) holds for any finite additive `R`; the
closure hypotheses are what give it the canonical exact-factor and
ambient-relative coatom interpretation.

## 6. Scope and caveats

- This is a top-coefficient theorem only.  Multiple shells may interact in
  all lower ranks, and (0.3) supplies no sequential confluence law.
- Even `p=i`, hence equality of the two coatom corrections, does not imply
  equality of the full plus and minus correction polynomials.
- The translation used here is the marked module-category translation
  before quotienting.  It must not be replaced by an unmarked intrinsic
  factor translation.
- The theorem concerns the simultaneous `R`-conflation factor.  It does not
  assert that iterated one-simple exact quotients reproduce that exact
  structure.
- If `m=0`, there is no degree `m-1`; both shells are empty and the charge
  identity remains zero.  Formula (0.2) is stated only for `m>=1`.
- The shell and charge counts do not require an algebraically closed field;
  representation-finiteness over an artin base and ordinary AR translation
  suffice.

## Proposed ledger changes

- Record the semisimple shell decompositions (0.1), the coatom correction
  formula (0.2), and the charge identity (0.3), including periodic/internal
  edges and the quotient-isoclass lemma.
- Record the generalization (5.1)--(5.2) for any killed `R` that is both
  submodule- and quotient-closed, with all killed indecomposable
  projectives/injectives on the right side.
- Keep the lower-rank multi-shell interaction and sequential exact-structure
  compatibility as the remaining part of the active subcampaign.
