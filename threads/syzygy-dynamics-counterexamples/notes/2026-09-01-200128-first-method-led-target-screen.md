# First method-led target screen

Date: 2026-09-01T20:01:28+09:00
Agent: codex

## Outcome

The first target-selection pass under the revised campaign mandate did not
allocate a conjecture. Several initially plausible targets were released at
the cheap Xi-transfer gate. This is not a claim that the conjectures are true
or that all possible attacks have been exhausted. It says only that the
credible direct transfers tested here either erase the Xi--Zhang mechanism,
support the conjectured behavior, or require a new global classification that
the Xi orbit does not supply.

## Stable Brick Conjecture

The exact conjecture in Mousavand--Paquette, *Hom-orthogonal modules and
brick-Brauer-Thrall conjectures*, arXiv:2407.20877v2, TeX lines 433--440, says
that an infinite same-dimensional family of bricks over an algebraically
closed field should contain, for some weight, infinitely many stable modules
of that dimension.

The unframed Xi modules `N_a` do not give the hypothesis. Each has simple top
and semisimple radical, and maps from the top into the radical give non-scalar
nilpotent endomorphisms. The natural one-point source framing by the cyclic
quotient map `A_F -> N_a` kills precisely those endomorphisms and produces a
same-dimensional brick family. It also makes the family a semibrick: the
framing compatibility kills maps between distinct parameters. More
importantly, the same cyclic framing gives a common King stability weight for
the whole family. Thus the direct framing supports the conjecture rather than
refuting it.

A more elaborate framing can make selected bricks individually unstable, but
a counterexample must rule out every infinite stable family for the new
algebra, in every dimension. That requires a global stable-discreteness
classification not controlled by the Xi syzygy orbit. This target is released.

## Auslander--Reiten component conjecture

Chang--Tang, *Infinitely Many Components in Auslander--Reiten Quivers of
Representation-Infinite Algebras over Perfect Fields*, arXiv:2607.24466v1,
TeX lines 154--159, records the conjecture that a representation-infinite
Artin algebra has infinitely many Auslander--Reiten components and proves the
finite-dimensional case over perfect fields.

The imperfect field in Xi--Zhang is an attractive match, but their algebra is
split local: `A_F/rad(A_F)=K`. Consequently the inseparable semisimple
base-change defect isolated by Chang--Tang is absent. Restricting scalars from
a central purely inseparable coefficient field does not change this: the
module category remains linear over that field. A viable attack would need a
new nonsplit inseparable descent and then a classification of all
Auslander--Reiten components, not merely the exhibited syzygy orbit. This
direct candidate is released.

## Gorenstein-projective and Tachikawa transfers

The most tempting homological transfer is to realize the Xi presilting object
inside the stable category of a finite-dimensional Iwanaga--Gorenstein or
self-injective algebra. It would then become an ordinary self-orthogonal
Gorenstein-projective module and would threaten the Gorenstein-projective or
Tachikawa conjectures.

The standard finite-dimensional constructions fail in precise ways.

- Xi--Zhang compute nonzero ordinary `Ext^i(M_F,A_F)` in every positive
  degree, so `M_F` is not Gorenstein-projective.
- In the stable category of Gorenstein-projectives, syzygy is an
  autoequivalence. The Xi mechanism instead needs nonzero stable maps to be
  killed by repeated syzygy. It therefore cannot survive unchanged at a
  Gorenstein stable stage.
- Under the usual finite-projective-dimension assumptions, an upper triangular
  matrix algebra is Gorenstein only when both corner algebras are Gorenstein;
  see arXiv:1412.0910v1, TeX lines 149--150. It cannot repair the Xi corner.
- Repetitive and trivial-extension constructions retain the ordinary
  self-extensions rather than the singular colimit that kills them.
- For `Gamma=End_A(G)^op`, the partial-resolution construction gives a
  quotient of `D_sg(A)`; see arXiv:1307.6915v1, TeX lines 63--78 and 193--203.
  Putting the Xi module into the generator removes its thick subcategory
  instead of realizing it as the desired Gorenstein-projective object.

These standard Gorensteinization routes are released. Continuing through
unrelated self-injective searches would violate the revised method mandate.

## Other short gates

- The bounded-length torsion-class conjectures in Treffinger, *Scattering
  diagrams for Artin algebras*, arXiv:2608.04233v1, TeX lines 1142--1148, do
  not see the derivative-zero transition. The local Xi algebra has only one
  simple dimension coordinate, and the natural brick framing produces a
  connected Boolean-type piece as in the paper's Kronecker example rather
  than a disconnected component.
- The general question whether every presilting object in a triangulated
  category with silting objects is completable was a strong categorical fit,
  but it is already false. Kalck, arXiv:2304.08417v1, TeX lines 299--358,
  records finite-dimensional-algebra examples of presilting objects that are
  not partial silting. It is therefore ineligible as a new counterexample
  target.
- The Co-Gorenstein conjecture in arXiv:1805.00274v2, TeX lines 260--262,
  concerns extension closure of every syzygy subcategory. The same paper,
  lines 666--689, proves this implication assuming the Generalized Nakayama
  Conjecture. A local algebra has only one indecomposable projective, which
  already occurs in the projective cover of its dual, so this route cannot
  turn the local Xi algebra into a counterexample.
- The conjectural finiteness of the mutation class of a symmetric periodic
  algebra in arXiv:2602.17323v1, TeX lines 520--525, requires reversible
  derived mutations. The derivative-zero Frobenius dynamics is deliberately
  noninvertible, so no direct transfer passed the gate.

## Next selection direction

Target selection remains open. The strongest unused part of the Xi example is
not merely one presilting object but the parameter family. The next bounded
step is to audit the singular morphisms between different `N_u` and determine
whether orbit-separated parameters give arbitrarily large positive
Hom-orthogonal collections in the same singularity category. If true, this is
reusable transfer machinery. It should then be matched only against an exact,
still-open conjecture whose conclusion bounds such collections or survives a
specified quotient/recollement. It is not itself a campaign resolution.

## Canonical implications

- No conjecture is allocated after this selection pass.
- Stable Brick, Auslander--Reiten components, the standard
  Gorenstein/self-injective realization, bounded-length torsion connectivity,
  Co-Gorenstein extension closure, and periodic mutation are released in the
  direct forms tested above.
- The presilting-completion question is excluded because counterexamples were
  already known before this campaign.
- The next admissible work is a cross-parameter singular-Hom calculation,
  followed by a new exact-target audit; it is not continuation of any released
  target by unrelated methods.
