# FDA23-012: bounded graded-selfinjective route

Constructing author: /root/homological_candidates,2026-09-28. This is a target/route handoff, not a full conjecture proof or refutation. No other agent's proof was inspected or rechecked.

## Exact record and allocation

`threads/fd-atlas-problem-resolution/QUESTIONS.md`, FDA23-012, records the Atlas2023 Conjecture4.43: a finite-dimensional algebra A with finite global dimension that is twisted fractionally Calabi–Yau is fractionally Calabi–Yau. The dossier `status/FDA23-012.md` records partial status and the finite-outer-automorphism positive case. Its owning ledger currently allocates FDA23-061, not this target. The settled-paper index has no closure of FDA23-012.

The supporting original source is Chan–Darpö–Iyama–Marczinzik, arXiv:2012.11927v4, `source/arxiv-source.tex`, Question `remove twist 2` at332ff. Its equivalence with periodicity of trivial extensions is stated immediately afterward; the finite-outer-group case is at1305ff. The requested field is C. The locally finite field positive case is excluded as a campaign outcome.

The 2026 Chan–Iyama–Marczinzik paper, arXiv:2604.19582v1, `source/Mainnew.tex`, gives a characterization by stable higher Auslander algebras (intro312ff, theorem626ff) and a graded higher-preprojective model (intro378ff). It does not by itself identify an infinite-order Serre twist. No new public source/status screen was initiated in this bounded pass.

## Existing route excluded without rechecking

The supplied existing periodicity-thread algebra Λ(q) is twisted periodic and not periodic, but is nonsymmetric. The previously authored handoff
`results/homological-implications/nakayama-hdet/other-strands/fda012-cut-obstruction.md`
also proves that its displayed arrows admit no nontrivial nonnegative homogeneous grading, even after an abelian grading cover. These are taken as authored inputs. They block the immediate trivial-extension and standard graded-cut constructions. Neither statement refutes FDA23-012.

## Distinct graded seed and why it fails

A natural different seed over C is the graded quantum exterior algebra

E(q)=C⟨x,y⟩/(x²,y²,xy+qyx),  deg x=deg y=1,

with q=2. It has dimensions1,2,1 in degrees0,1,2 and a Frobenius/Nakayama automorphism with an infinite-order parameter. Nevertheless the usual two-level Beilinson algebra is independent of q: its diagonal entries are C and its off-diagonal degree-one space has dimension2, so it is the Kronecker algebra. That finite-global-dimension algebra is not twisted fractionally Calabi–Yau. For example, its Coxeter transformation has infinite order (a nontrivial unipotent block up to sign), whereas a twisted fractional CY identity would give finite order up to sign on K₀ because algebra automorphisms only permute the finitely many simple classes.

Thus this explicit positive-grading seed does not transport the infinite Nakayama parameter into the required Serre-periodic setting. Merely having an infinite-order Frobenius twist is insufficient. This observation is an elementary matrix-algebra boundary; no algebra/module computation was used.

## Remaining precise construction requirement

The route would need a finite-dimensional positively graded selfinjective algebra Λ satisfying an actual graded twisted-periodicity identity, together with a tilting object in its graded stable category whose finite-dimensional endomorphism algebra A has finite global dimension. One must then calculate the induced power of the Serre functor on A and show its outer twist has infinite order. A periodicity statement about Λ alone, an ungraded stable category without a tilting object, or an infinite Nakayama automorphism alone supplies none of these missing identifications.

No such Λ or A was constructed here. The broad theorem remains open in this strand. There is no basis for an expensive census of named families. No source fetch, provider query, QPA run, data output, canonical edit, or commit was performed.
