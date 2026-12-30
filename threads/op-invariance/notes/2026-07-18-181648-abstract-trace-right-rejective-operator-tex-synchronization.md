Date: 2026-07-18T18:16:48+09:00
Agent: codex
Type: synthesis

# Abstract trace/right-rejective operator rewrite of the representation-directed OP proof

## Scope

The owner requested that the categorical statements in
`representation-directed-graded-op-categorical-proof.tex` be stated at their
natural generality, so that quotient closure appears as a consequence of the
actual categorical mechanism rather than as an unexplained sufficient
condition.  This was an expository and hypothesis-audit revision of the
existing `proved/agent` package in claims 123--124 and 126--127.  It does not
change any claim status and is not an owner check.

## Abstract categorical layer

The revised report now separates the following formal results from every use
of representation-directedness.

1. For a finite Hom-finite Krull--Schmidt additive category whose simple
   functors have finite projective resolutions, Yoneda gives the canonical
   Cartan isomorphism
   `K_0^oplus(A) -> K_0(mod A)`, and the alternating projective-resolution
   class gives its Euler inverse.
2. For a finite full additive subcategory `B_D` of a finite additive category
   `C`, assuming only that the two Cartan maps are invertible, restriction of
   functors gives a canonical restriction--defect isomorphism.  Its two
   components are the restricted Euler class and the ambient class left after
   subtracting the represented restricted part.
3. For a full inclusion `B -> A`, restricted representables are projective if
   and only if they are representable, if and only if the inclusion has a
   right adjoint.  In an abelian ambient category the image of the counit is
   the trace `t_B(M)`.
4. Right rejectivity is defined for an arbitrary additive inclusion as the
   existence of a right adjoint with monomorphic counit.  For a finite full
   additive subcategory of a Hom-finite Krull--Schmidt abelian category,
   quotient closure, trace membership `t_B(M) in B`, and right rejectivity are
   equivalent.  The proof uses the finite evaluation map onto the trace and
   does not use directedness.
5. In a finite additive category with invertible Cartan maps, a right
   rejective inclusion has positive restriction--defect operator.  This is
   proved directly from the exact sequence of representable functors induced
   by the monomorphic counit; no abelian structure or quotient-closure
   hypothesis is used.

The primary representation-directed theorem is therefore

`trace membership <=> right rejectivity <=> operator positivity`.

The quotient-closure/operator criterion is now a corollary of this theorem
and the abstract trace criterion, rather than one of the primary equivalent
conditions.

## Exact representation-directed input

The converse from operator positivity to right rejectivity still requires one
genuine representation-directed lifting statement.  Its proof was split into
an abstract one-object extension lemma and the specialized AR-duality
argument.  Directedness is used to choose a Hom-minimal object and to rule out
the cycle

`X -> Z -> tau X -> Y -> X`.

Once restricted Yoneda is represented, evaluation at the regular module gives
the intrinsic functional

`omega([F]) = dim_k F(A)`.

For a simple functor `S_Z`, its value on `A` is zero for nonprojective `Z` and
has positive dimension `m_Z` for projective `Z`.  This yields the explicit
weighted dimension comparison between a module and the value of the right
adjoint.  An epimorphic counit onto an omitted indecomposable must then be an
isomorphism, excluding every omitted quotient.  This argument uses neither
basicness nor an artificial matrix basis.

## Factor and Coxeter layers

The ideal-factor section now proves before use that
`C_D ~= proj End(C_D)(T_D)` and hence that `C_D` is Krull--Schmidt and
idempotent complete.  The imported Iyama statements were corrected to their
actual scope: the additive factor is a genuine `tau`-category with genuine
right `tau`-sequences, and the positive right-additive-function theorem is
applied only to such a `tau`-category.  The earlier overbroad formulation for
arbitrary numerical mesh data was removed.

Occurrence coefficients and the first-negative-prefix calculation are now
stated for an arbitrary simply-laced word satisfying the two-letter
condition.  The categorical operator is a specialization to the
Auslander--Reiten word.  The old separate proof of reducedness of the full
word was removed: for `D=[N]`, the zero retained subcategory is
quotient-closed, hence the full operator is positive, hence the full support
is sorted and therefore reduced.  The dependency audit verified that this is
noncircular because the factor-Euler theorem is used earlier only for suffix
supports already known to be reduced.

## Expository simplification

- All Grothendieck groups use `K_0`; `K_0^oplus` records the split exact
  structure and plain `K_0` the ordinary exact structure.
- Canonical maps are displayed before their coordinate coefficients.
- Complementary set notation, the unused right-cancellation route, the
  duplicate full-word reducedness route, and repeated example calculations
  were removed.
- The fork and nonhereditary bound-quiver examples remain as running examples
  through the Cartan--Euler, closure, factor, sorting, and Bruhat stages.
- Statements carry their actual hypotheses, and the final table identifies
  the four remaining uses of representation-directedness.

## Verification

Three read-only subaudits checked the abstract `K_0` layer, the generalized
Coxeter layer and noncircularity, and the complete TeX dependency graph.
Their findings were incorporated and the final delta was rechecked.  Static
checks found 148 distinct labels, no duplicate labels, no undefined
references, no `G_0`, and no control characters.  Two final `pdflatex`
passes succeeded without undefined references or citations.  The compiled
artifact is a visually inspected 35-page PDF; overfull boxes are the
owner-requested visible `showkeys` labels in this draft.

Final source SHA-256:
`9b7951ce58238513ea801dbf195e3b1171902fd3810fd5c53da0b1d31fb47fc7`.

Final PDF SHA-256:
`1eba422fa032ef22b7cd9b787c9f3c227029b643a4273289531930691a9edc10`.

## Proposed ledger changes

- Update the owner-facing artifact description to record the abstract
  trace/right-rejective architecture and the final 35-page TeX/PDF.
- Refine claim 126's categorical closure statement to record the general
  trace criterion and the additive right-rejective positivity implication;
  retain its existing representation-directed converse and shelling package.
- Add this synchronization note to the evidence for claims 124 and 126.
- Keep claims 123--124 and 126--127 at `proved/agent`; no status or universal
  OP boundary changes.
- Set the synchronized cutoff to this note.
