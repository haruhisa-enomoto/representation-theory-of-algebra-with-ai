# Scope correction: the full bijection and the deflation bijection

Date: 2026-10-23T08:53:31+09:00
Agent: Codex

This qualifies the framing of the
[preceding source check](2026-10-23-085018-intrinsic-exact-category-bijection-literature.md).
Its theorem statements remain unchanged. Jiao--Le generalizes the
epimorphism restriction of Auslander's bijection, not the entire arbitrary-map
bijection. Calling the basic exact-category extension established without
that qualification overstates what this particular paper supplies.

## Exact comparison

For mod A, Auslander's full theorem covers every morphism and identifies
right C-determined maps into Y with all End(C)^op-submodules of Hom(C,Y).
Source: Ringel, arXiv:1301.1251v2, local source
`references/items/arxiv/1301.1251v2/source/arxiv-source.tex`, lines 164--203.

Jiao--Le, arXiv:1612.02591v2, gives prescribed-image existence for deflations,
with C in C_r and only submodules containing the projectively trivial maps
P(C,Y). Under AR duality these deflation statements hold for every C and
every deflation has a determiner. Source: local
`references/items/arxiv/1612.02591v2/source/arxiv-source.tex`, lines 266--268
and 565--600. These are proved/literature statements in the precise
Hom-finite Krull--Schmidt skeletally small artinian-base setting of that paper.

Specializing to the ordinary exact structure on mod A recovers exactly the
epimorphism portion of the original theorem. It does not recover the full
theorem. That is a substantive scope restriction, not a change of notation.

## A concrete distinction

Take the ordinary module category and C=A, the regular left module. Full
right A-determined maps are, up to right equivalence, submodule inclusions
U -> Y: the full bijection is Sub Y. In contrast, underline Hom(A,Y)=0.
A right A-determined epimorphism d has Hom(A,d) surjective, so testing 1_Y
forces d to split. Its right equivalence class is therefore [1_Y].
Thus the restricted bijection is a singleton even when the full one has a
large submodule lattice. This is an elementary agent deduction, not an
independent new theorem or computational counterexample.

## Why the restriction is still a faithful theorem about deflations

Every projectively trivial map into Y factors through each deflation d
into Y. Consequently factorization through d in the projectively stable
category is equivalent to actual factorization: if g-dh is projectively
trivial, write g-dh=dt and obtain g=d(h+t). Jiao--Le's stable quotient
therefore loses no factorization information for this restricted problem.
Their surjectivity constructs actual conflations with kernel in add(tau C),
even without enough projectives. It is not merely the formal injectivity
that follows from the definition of determination.

## The full additive-category route

The full arbitrary-map problem belongs to the underlying additive category;
changing its exact structure leaves that problem unchanged. A standard
sufficient framework for the full result is a dualising k-variety. Krause,
arXiv:1110.5625v1, local source
`references/items/arxiv/1110.5625v1/source/arxiv-source.tex`, proposition
`pr:det-exist` and corollary `co:dual` at lines 550--572, gives this full
framework. The finite-presentation and duality conditions are extra
conditions on the additive category; AR duality for one exact structure
must not be silently substituted for them.

For instance the split exact structure always has trivial stable categories
and a trivial deflation bijection, irrespective of the complexity of its
underlying additive category. No full-bijection conclusion follows from
that observation.

## Canonical implications

Call the established Jiao--Le result the intrinsic restricted/deflation
Auslander bijection. Keep the original module-interval proof and all current
claims. Distinguish two possible applications: use this faithful
classification of conflations, or impose additive-category hypotheses to
study the full factorization posets of all maps. No new research campaign
or novelty claim is introduced.
