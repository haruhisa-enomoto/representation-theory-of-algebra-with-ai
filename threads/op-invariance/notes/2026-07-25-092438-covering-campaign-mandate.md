Date: 2026-07-25 09:24:38 JST
Agent: claude
Type: campaign mandate
Strand: covering

# Campaign mandate: universal OP through covering theory

## Authorization

Owner, 2026-07-25, in conversation: "Your job is to prove OP conjecture over
any field assumption you like.  This is a CAMPAIGN. ... Go for it!  The goal is
to prove OP conjecture for any suitable field assumption.  Thread is
op-invariance."

This is a standalone full-resolution campaign under
`docs/CAMPAIGN-CONTRACT.md`, hosted in `op-invariance`.

## Exact target

Graded OP,

```text
R_Q(A;q) = R_S(A;q),        R_S(A;q) = R_Q(A^op;q),
```

for every basic finite-dimensional representation-finite algebra `A` over an
algebraically closed field.  The owner's grant of a free field assumption is
spent as follows: the primary target is the **standard** representation-finite
scope, which by the recorded literature is all of representation-finite type
when `char k != 2`.  The characteristic-two nonstandard classes are a declared
secondary stratum, not a silent exclusion.

Conventions are the thread conventions in `threads/op-invariance/LEDGER.md`:
`A` basic finite-dimensional representation-finite, modules are right modules,
`n = |ind A|`, quotient closure means `ind Fac(add C) = C` with quotients of
direct sums included, kept-set grading.

## Scope and route

The campaign is organized around one structural reduction.  The exact open
class for OP is the representation-finite algebras that are **not**
representation-directed, since claim 124 settles the directed algebraically
closed scope.  Covering theory converts that class into the directed one.

- **S0 Literature.**  Pin: existence of the universal Galois covering
  `R -> A = R/G` with `R` locally bounded, locally representation-finite and
  simply connected, `G` acting freely; density and the `ind R/G ~= ind A`
  bijection for the push-down `F_lambda`; directedness of `ind R`; and the
  characteristic-two boundary for standardness.
- **S1 Transfer.**  Prove `L_Q(A) ~= L_Q(R)^G` and `L_S(A) ~= L_S(R)^G`,
  orbit-graded.  Since `A^op = R^op/G`, this reduces OP for `A` to the
  `G`-equivariant orbit-graded OP for the directed category `R`.
- **S2 Directed model upstairs.**  Extend the Hom-order, mesh-matrix, and
  per-position closure criteria (claims 92, 93, 126, 128) from finite
  representation-directed algebras to locally bounded locally
  representation-directed categories.
- **S3 Equivariance.**  Produce a `G`-equivariant, orbit-count-preserving
  bijection between the `G`-stable quotient-closed and `G`-stable
  submodule-closed subcategories of `mod R`.  This is the crux: the finite
  Bruhat packaging of claim 124 does not survive verbatim because `w_R` has
  infinite length, so the sorted-support description must be recast in a
  `G`-periodic form graded by orbit count.
- **S4 Characteristic two.**  Nonstandard representation-finite classes, or an
  explicit recorded exclusion.

Owner exclusions from standing research conventions remain binding (Auslander--Solberg relative
bridge, antimatroid representability, balance/probability conjectures).  Thread
dead ends in the ledger remain evidence, not prohibitions.

## Completion and refutation

Completion is a proof of graded OP at the stated scope, or a certified
counterexample.  A certified counterexample requires a note, a machine-readable
certificate under `data/op-invariance/`, and a re-verification script under
`experiments/op-invariance/`.

The following are progress, not completion: the transfer theorem alone; a
theorem for self-injective or any other proper subclass; a reformulation of
equivariant OP of equal strength; bounded computational verification.

## Return conditions

Return to the owner on resolution, on a precise obstruction leaving no credible
in-scope route, on clearly diminishing expected value, or if the campaign needs
a field assumption materially weaker than "algebraically closed, standard".
