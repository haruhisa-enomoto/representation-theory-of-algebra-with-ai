# Questions: extension-closed-subcategories

Territory: extension-closed subcategories over representation-finite algebras;
owner exclusions and conventions are in LEDGER.md.
Last updated: 2026-12-31T19:17:40+09:00 by Codex

At most six live questions, each at most fifteen lines and two links. Read the
whole file before choosing work. Rewrite the entry you worked on. New entries
need a concrete observation; retire removed entries to `RESEARCH-QUESTIONS-RETIRED.md`.

Known agent failure modes in question lists (see `docs/RESEARCH-MODES.md`):
narrowing to the easiest class and writing that class into the question;
retiring a general question once its test case is settled; preferring what
closes in one session; reporting uncovered territory without opening anything.
Depth on one question is fine; these patterns are not. At least one live
question serves a territory area different from the rest.

## binary-ar-simplicity: Can AR Hom inequalities detect intrinsic nonsimplicity?

Serves: intrinsic-simple recognition from AR data for arbitrary
representation-finite algebras, without a special-family target.
Observation: [Lifting a single admissible monomorphism](notes/2026-12-31-191238-lifting-admissible-subobjects-through-a-degeneration.md)
through a stable witness suffices to get a genuine cut. A false positive
must lose maps at every proper admissible subobject and dually at every
proper admissible quotient. The criterion holds for all finite-type strings.
Explanations: a minimal degeneration may force a lift in one direction,
or its two images of Hom may both avoid the admissible maps.
Next action: compare those two images along the same cut in a minimal
indecomposable degeneration, using pullback and pushout of its witness.
Either way: a general proof or a categorical false-positive mechanism.

## infinite-exact-counting-converse: Does equality of simple and projective counts imply JHP with a progenerator?

Serves: the owner's follow-up beyond finite representation type.
Observation: [A shortest discrepant first syzygy](notes/2026-12-31-191725-ordinary-tops-of-two-factor-extensions-and-the-counting-converse.md)
in the split case has competing last maps f,g onto one intrinsic simple.
Their difference lands in its radical and cannot extend to the ambient
projective. This forces a nonsplit two-factor extension with nonsimple top.
Explanations: that extension defect may preserve kernel multiplicities
or allow hidden generators to acquire different intrinsic labels.
Next action: compare the two kernels when the last quotient has Loewy
length two, using their common intersection with the radical of the syzygy.
Either way: prove the implication or realize an exact counterexample
with its full simple count.
