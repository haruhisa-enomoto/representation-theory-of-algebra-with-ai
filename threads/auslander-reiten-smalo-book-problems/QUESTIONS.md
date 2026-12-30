# Question catalog from Auslander--Reiten--Smalø

## Import scope and status

Source: Maurice Auslander, Idun Reiten, and Sverre O. Smalø,
*Representation Theory of Artin Algebras*, Cambridge Studies in Advanced
Mathematics 36, Cambridge University Press, 1995.

Locator: the sections “Conjectures,” printed pages 409--410 (PDF pages
419--420), and “Open problems,” printed pages 411--412 (PDF pages 421--422), in
the owner's archived scan
`<local-path>`.

The statements below are normalized mathematical transcriptions, checked
against the source images. Context lines report only the parenthetical comments
printed in the book. The source classifications remain historical: “book
conjecture” or “book open problem” means that the book lists the item in that
section. Present-day statuses, later results, evidence boundaries, and links to
other repository threads are in the
[`2026-08-01 status audit`](STATUS.md).

Throughout, `Λ` is an artin algebra and modules are finitely generated left
modules unless stated otherwise. Write `ℓ(M)` for module length, `P(Λ)` for the
projective modules in `mod Λ`, and `underline(mod Λ)` for `mod Λ` modulo
projectives.

## Conjectures (book pp. 409--410)

### C1. Infinitely many infinite length strata

**Source classification:** book conjecture.

If `Λ` is an infinite artin algebra of infinite representation type, then there
are infinitely many integers `n` for which there are infinitely many
indecomposable `Λ`-modules of length `n`.

**Book context:** It is enough to find one such `n` ([Sm]). The book says this
is verified for finite-dimensional algebras over an algebraically closed field
([Bau3], [BretT], [Fi]) and asks for a more direct proof even there.

### C2. One AR-quiver component forces finite type

**Source classification:** book conjecture.

If the Auslander--Reiten quiver of `Λ` has only one component, then `Λ` is of
finite representation type.

### C3. Infinite type gives infinitely many AR-quiver components

**Source classification:** book conjecture.

If `Λ` is of infinite representation type, then its Auslander--Reiten quiver
has infinitely many components.

**Book context:** The book says this holds for hereditary artin algebras.

### C4. Composition factors and finite representation type

**Source classification:** book conjecture.

If every indecomposable `Λ`-module is determined up to isomorphism by its
composition factors, then `Λ` is of finite representation type.

### C5. Simple nonprojectives under stable equivalence

**Source classification:** book conjecture.

If artin algebras `Λ` and `Λ'` are stably equivalent, then they have the same
number of isomorphism classes of simple nonprojective modules.

**Book context:** It is enough to consider `Λ` selfinjective ([M3]); the book
says the conjecture is proved when `Λ` has finite representation type ([M2]).

### C6. Cartan determinant

**Source classification:** book conjecture.

Suppose `Λ` has finite global dimension. Let `S_1,...,S_n` represent its simple
modules and let `P_1,...,P_n` be their projective covers. If the Cartan matrix
`C = (c_ij)` is defined by

`[P_j] = sum_i c_ij [S_i]`

in the Grothendieck group of `Λ`, then `det C = 1`.

**Book context:** The book says this is proved for graded artin algebras ([W],
[FuZ]) and points to [Z] and [BurF] for other cases.

### C7. A self-extension forces infinite projective dimension

**Source classification:** book conjecture.

If `S` is a simple `Λ`-module with `Ext^1_Λ(S,S) ≠ 0`, then
`pd_Λ S = ∞`.

**Book context:** Under the same hypothesis, the book says it is known that
`gl.dim Λ = ∞` ([Le], [I]).

### C8. Nakayama conjecture

**Source classification:** book conjecture.

Let

`0 -> Λ -> I_0 -> I_1 -> I_2 -> ...`

be a minimal injective resolution of the regular left `Λ`-module. If every
`I_j` is projective for `j ≥ 0`, then `Λ` is selfinjective.

**Book context:** The book names this the Nakayama conjecture and says it is
proved for graded artin algebras ([W], [FuZ]).

### C9. Nonvanishing against the regular module

**Source classification:** book conjecture.

For every simple `Λ`-module `S`, there is some `i` such that
`Ext^i_Λ(S,Λ) ≠ 0`.

**Book context:** An affirmative answer implies `C8` ([AuR3]).

### C10. Self-orthogonality criterion for projectivity

**Source classification:** book conjecture.

A `Λ`-module `M` is projective if

`Ext^i_Λ(M, M ⊕ Λ) = 0`

for every `i > 0`.

**Book context:** The book says this is equivalent to `C9` ([AuR1]) and was
conjectured by Tachikawa for selfinjective algebras ([Ta1]).

### C11. Finitistic dimension

**Source classification:** book conjecture.

For every artin algebra `Λ`,

`sup { pd_Λ X | X in mod Λ and pd_Λ X < ∞ } < ∞`.

**Book context:** The book records proofs for some classes ([IZ], [GrZ],
[GrKK]) and says an affirmative answer implies `C9`.

### C12. Total Ext-vanishing detects the zero module

**Source classification:** book conjecture.

A `Λ`-module `M` is zero if `Ext^i_Λ(M,Λ) = 0` for every `i ≥ 0`.

**Book context:** The book says this follows from `C11`.

### C13. Gorenstein symmetry

**Source classification:** book conjecture.

If `id_Λ Λ < ∞`, then `id_{Λ^op} Λ < ∞`.

**Book context:** The book says this follows from `C11`.

## Open problems (book pp. 411--412)

### P1. Isomorphism of uniserial modules

**Source classification:** book open problem.

Give a method for deciding when two uniserial modules over an artin algebra are
isomorphic.

### P2. Finitely many uniserials in infinite type

**Source classification:** book open problem.

Which artin algebras of infinite representation type have only finitely many
pairwise nonisomorphic uniserial modules?

### P3. Uniserial extensions

**Source classification:** book open problem.

Given uniserial modules `A` and `C`, give a method for deciding whether there is
an exact sequence

`0 -> A -> B -> C -> 0`

in which `B` is also uniserial.

### P4. Lengths of maximal uniserial modules

**Source classification:** book open problem.

Call a uniserial module maximal if it is neither a proper submodule nor a
proper factor module of another uniserial module. Which algebras `Λ` have the
property that all maximal uniserial submodules have length equal to the Loewy
length of `Λ`?

**Book context:** The book says this is solved for commutative local rings
containing an infinite field ([Lu]). The phrase “maximal uniserial submodules”
in the question is the printed wording.

### P5. Intrinsic characterization of monomial algebras

**Source classification:** book open problem.

The book calls `Λ` monomial if it is isomorphic to a path algebra of a quiver
with relations over a field `k`, where the relations can all be chosen to be
paths. Give an invariant characterization of monomial algebras which is
independent of the choice of generators and relations.

**Book context:** The book points to [BurFGZ] for partial results.

### P6. Finitely many almost projective modules

**Source classification:** book open problem.

Describe the artin algebras having only finitely many isomorphism classes of
almost projective modules.

**Book context:** The book says this is decided for hereditary algebras in
[M1].

### P7. Lifting stable equivalences

**Source classification:** book open problem.

Let `Λ` and `Γ` be artin algebras and let
`G: underline(mod Λ) -> underline(mod Γ)` be an equivalence.

(a) When is there a functor `F: mod Λ -> mod Γ` such that
`F(P(Λ)) ⊆ P(Γ)` and the induced stable functor is isomorphic to `G`?

(b) When can such an `F` be chosen half-exact, right exact, left exact, or
exact?

(c) Does there exist some functor `F: mod Λ -> mod Γ` with
`F(P(Λ)) ⊆ P(Γ)` whose induced functor
`underline(mod Λ) -> underline(mod Γ)` is an equivalence?

### P8. Finite factor-module sets

**Source classification:** book open problem.

Describe the infinite artin algebras for which every indecomposable module has,
up to isomorphism, only finitely many indecomposable factor modules.

### P9. Finitely many modules with proper waists

**Source classification:** book open problem.

Describe the artin algebras having only finitely many isomorphism classes of
modules with proper waists.

### P10. Bounded endomorphism-ring length

**Source classification:** book open problem.

Suppose that, over all indecomposable `Λ`-modules `M`, the lengths of
`End_Λ(M)` as a module over itself, or as a module over the ground ring, are
bounded. Must `Λ` be of finite representation type?

**Book context:** The book says the answer is yes if `End_Λ(M)` is a division
ring for every indecomposable `M` ([Sk2]).

### P11. Stable equivalence to a symmetric algebra

**Source classification:** book open problem.

When must a selfinjective algebra which is stably equivalent to a symmetric
algebra itself be symmetric?
