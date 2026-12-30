Date: 2026-07-14T20:37:55+09:00
Agent: codex
Type: theory

# The factor-tau root test, intrinsic rejectivity, and deflation closure are three different notions

## Question

Let `T` be a finite factor tau-category, for example

```text
T = (mod A)/[add P]
```

for an indecomposable projective `P`.  Given `R subset ind T`, form
`U=T/[add R]`.  What does the ambient module-category ladder rule mean when
it is applied internally to `T`?

There are two different tau-categorical ladder rules in the current package:

1. the positive-part radical-layer ladder which asks whether every survivor
   of `U` is reached from an old projective of `T`;
2. Iyama's untruncated essential-ladder test for the new boundary maps of
   `U`.

They agree on the accepted subsets of `mod A`, but for two separate
module-specific reasons.  They should not be identified in a bare factor
tau-category.

## 1. Intrinsic meaning of the positive-part root test

Let `P_T=ind_1^+ T` be the plus-projective wall of `T`.  The Radical Layers
Theorem in the artinian tau-category `U` gives, for `Q in P_T-add R` and
`X in ind U`,

```text
Q occurs in some positive-part ladder layer theta_n^U X
iff U(Q,X) is nonzero.
```

Consequently the literal transplant of Theorem L to `T` says exactly

```text
for every X in ind U, there is Q in P_T-add R with U(Q,X) != 0.       (RV)
```

Thus the surviving old plus-projectives form a weak generator, or a
projectively detecting family, of the factor `U`.  This is an intrinsic
categorical support property of the pair `(T,R)`.  Call it **old-projective
visibility** or the **rooted-factor property**.

The radical-layer argument uses only the artinian tau-category.  It does not
turn `(RV)` into rejectivity or deflation closure by itself.

## 2. Intrinsic right rejectivity uses the other ladder

Right rejectivity of `add R` in `T` is defined additively: the inclusion has
a right adjoint whose counit is a categorical monomorphism.  Iyama's general
one-sided functor criterion is

```text
add R is right rejective in T
iff the quotient representables H_X^U have projective dimension at most one
    in Mod T for every X.
```

When the ambient `T` is a strict finite tau-category, the audited
side-separated form becomes

```text
add R is right rejective in T
iff U is strict and S+(U) is contained in P_T intersect ind U.       (RR)
```

Equivalently, every newly created factor-projective not already on the old
`P_T` wall has epic positive boundary map.  This is checked by Iyama's
**untruncated essential left ladder**, not by the positive-part radical-layer
root test.

Therefore `(RV)` is a nonvanishing/support condition, whereas `(RR)` is a
projective-dimension/boundary-exactness condition.  In a nonstrict one-point
factor, the clean `S+` form is unavailable; the functor criterion remains the
correct definition.

## 3. Why they coincide for module categories

For `C=mod A` and `K=add R`, the module generator gives

```text
(C/[K])(A,X) = X/t_K(X).
```

Hence `(RV)` says precisely that no outside indecomposable is a quotient of a
finite direct sum of members of `K`, i.e. `K` is quotient-closed.  Iyama's
module-category trace proposition separately gives

```text
quotient-closed iff right rejective.
```

These two module facts make `(RV)` and `(RR)` equivalent on `mod A`.  The
equivalence is not a formal identity between the two ladder recurrences.

## 4. Exact-category middle case: the root test detects deflation closure

There is a clean generalization.  Let `E` be a Hom-finite, idempotent-complete
exact category with finitely many indecomposables and enough projectives.
Assume its compatible tau-structure has plus-projective wall equal to the
exact projectives.  Then for every additive subcategory `R`, condition `(RV)`
is equivalent to `R` being closed under deflations.

Proof.  If there is a deflation `R_0 ->> X` with `R_0 in add R` and
`X notin add R`, every map from a projective `Q` to `X` lifts through `R_0`.
Thus `(E/[R])(Q,X)=0` for every projective `Q`, contradicting `(RV)`.

Conversely, suppose `(RV)` fails at `X`.  Then every map `Q->X` from an
indecomposable projective factors through `add R`.  Hom-finiteness and the
finite projective set allow finitely many such factorizations to be combined
into a map `R_X->X`, with `R_X in add R`, which is surjective on `E(Q,-)` for
every projective `Q`.  The exact Morita-embedding criterion says that such a
map is a deflation.  Hence `R` is not deflation-closed.  This proves the
equivalence.

The dual statement identifies the old-injective coroot test with
inflation-closure when there are enough injectives.

Deflation-closure does not formally equal right rejectivity in an arbitrary
exact category.  The former depends on the chosen exact structure, while the
latter depends only on the additive category and its categorical monics.
The module trace/image argument is the extra bridge in `mod A`; the analogous
bridge is not currently established for arbitrary quasi-abelian/exact
categories in the relative-program ledger.

## 5. Consequence for a one-point ideal quotient

The ideal factor `T=(mod A)/[add P]` is canonically a tau-category, but it is
not canonically an exact category with enough projectives.  It always has the
split exact structure as an additive category, but then every object is exact
projective and every additive subcategory is deflation-closed; that structure
does not recover the factor-tau wall or the root test.

Thus the default answer for the naked one-point factor is:

```text
positive-part root test  = old-projective visibility in T/[R];
essential-ladder test    = intrinsic right rejectivity (when T is strict);
deflation closure        = undefined until a compatible exact structure is chosen.
```

If the one-point factor admits a compatible exact realization with enough
projectives and the exact projectives are its tau-projective wall, then the
first line upgrades to deflation closure.  If it is actually equivalent to a
module category with the compatible structure, the module trace argument
upgrades it further to right rejectivity.

## Proposed ledger changes

- Clarify row 36/Theorem L: its positive-part old-projective reachability has
  the intrinsic meaning `(RV)` in any finite artinian tau-category, but its
  quotient-closed/right-rejective interpretation uses the ambient module
  generator and trace proposition.
- Record the exact-category bridge: under finite Hom, idempotent completeness,
  enough projectives, and compatibility of the projective wall, `(RV)` is
  equivalent to deflation closure; dually for inflation closure.
- Separate this from Iyama's untruncated essential-ladder/`S+` criterion for
  intrinsic right rejectivity in a strict tau-category.
