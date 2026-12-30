# Thread: Auslander bijections and functorial finiteness

Status: dormant (owner status audit 2026-12-30; last work 2026-10-23)
Active mode: none (dormant)
Last updated: 2026-10-23T10:09:24+09:00 by Codex
Claim catalog: [CLAIMS.md](CLAIMS.md)

## Owner direction

On 2026-10-23, following an overview of morphisms determined by objects, the
owner wrote:

> Okay good. And then I want you to consider an application of it in rep theory I am interested in: AR theory, subcategory combinatorics, derived cat, or other things me (Haruhisa enomoto) will be interested in. Make new threads and explorer.

Interpretation (agent): create threads and explore applications of Auslander
bijections in the indicated areas. This thread concerns extension closures,
ghost ideals, and derived generation. It is a directed investigation, not a
standalone full-resolution campaign. No paper edits or changes to existing
programs are authorized by this interpretation.

Later on 2026-10-23, after the exact-category literature discussion, the
owner wrote:

> Good I got a bit. But I want you to do some interesting things just like "extend Auslander bijection to some setting", but more applications of it into topics I am interested in

Interpretation (agent): pursue concrete consequences for subcategories,
approximations and derived categories, beyond another abstract extension
of the bijection. The investigation below concerns filtration layers.

The owner then redirected this investigation on 2026-10-23:

> I am not interested in derived things, but am interested in functorial finiteness. So explorer that direction

Interpretation (agent): focus the current investigation on functorial
finiteness and approximations in module categories. Do not pursue the
derived directions previously listed here. Earlier derived results remain
in their evidence records; this direction is scoped to this investigation.

On 2026-10-23, discussing the wide-subcategory stopping criterion, the owner
wrote:

> Sorry I am not sure so you are considering about functorial finiteness of wide subcategories? I think this is equivalent to being module category, and do your theory add something? I just am not sure

After the agent acknowledged that the criterion mainly reconstructs known
characterizations and proposed structural sufficient conditions or finite
obstructions, the owner replied:

> Yes go for it

Interpretation (agent): pursue an actual finiteness consequence beyond
reformulating the module-category characterization. This remains the same
directed investigation; no novelty or essential role for Auslander
bijections is presumed.

On 2026-10-23, after the second-Ext obstruction was reported, the owner
corrected the allocation:

> good but basically it has nothing to do with Auslander's bijection of original objects and morpshims determined by objects paper's bijection?

After the agent acknowledged this and proposed an application in which the
submodule correspondence constructs or compares approximation maps, the
owner wrote:

> Go for it

Interpretation (agent): pursue a consequence in which the original
Auslander bijection does mathematical work. Keep the Ext obstruction as a
separate result; it does not satisfy the present objective. The current
construction concerns ordinary functorially finite torsion classes and
uses their approximation of the regular module.

## Conventions

A is a finite-dimensional k-algebra and mod A denotes finite-dimensional
left modules. C_n is the summand closure of n successive extensions of
add M, and C is their union. For a finite semibrick B with direct sum M,
write W=Filt B and W_n=C_n; these layers measure internal Loewy length,
not composition length. I is a finite injective cogenerator when global
finiteness is tested. Earlier triangulated conventions are local to the
initial note and claims 1--2.

## Current theory map

The [torsion-class coordinates](notes/2026-10-23-100924-auslander-coordinates-for-finite-torsion-classes.md)
use the inverse left Auslander bijection to construct f_U:A->M_U from a
fully invariant submodule U of a fixed C. Two finite Hom-space tests
decide whether it is the minimal left approximation for an ordinary
functorially finite torsion class. This explicitly restricts Schlegel's
known determined-ideal correspondence to ordinary torsion radicals;
see claim 8. The construction also gives approximations of other modules
by pushouts.

Claim 9 combines the bijection's injectivity with Enomoto's established
torsion-part finiteness, ringel-brick-chain-filtrations:1. Only finitely many
functorially finite torsion classes have their approximation of A left
C-determined, with an explicit bound in dim C. A common determiner for
all these classes exists exactly when there are finitely many of them.
The bijection and the owner's torsion-part theorem are both load-bearing;
the deductions are proved/agent, not independently audited or
owner-checked, and novelty is not established. No work in the owning
brick-chain thread has been resumed or changed.

Intersections of coordinates need not represent intersections of ordinary
subcategories. The note gives all eight fully invariant coordinates for
an additive generator of k(1->2); exactly five pass the tests. A rejected
intersection constructs an ideal approximation whose target lies outside
the intersection of the two torsion classes. No general lattice-closure
claim is made.

The [second-Ext obstruction](notes/2026-10-23-094233-second-ext-obstructs-functorial-finiteness.md)
gives a finite negative test. Over an algebraically closed field, a brick B
with d=dim Ext^1(B,B)>0 and 4 dim Ext^2(B,B)<=d² cannot be simple in any
functorially finite wide subcategory. Every finite semibrick containing B
therefore generates a non-covariantly-finite torsion class and a
non-contravariantly-finite torsion-free class. Claim 7 includes a
nonwide torsion-class application; the note gives an explicit example
with both Ext dimensions equal to four.

This deduction is proved/agent, not independently audited or owner-checked;
novelty is not established. Its decisive input is Golod--Shafarevich,
using extension-conjecture-proof:5 and known semibrick finiteness results.
Auslander determination describes the resulting nonstabilization but is
not needed for the obstruction. The earlier stopping construction adds no
new classification of functorially finite wide subcategories.

The [finite stopping theorem](notes/2026-10-23-093104-finite-stopping-certificates-for-approximations.md)
strengthens eventual stabilization to one consecutive equality at an
injective target. For image-closed C, stopping at an injective cogenerator
is equivalent to contravariant finiteness; the dual test detects covariant
finiteness. For finite semibricks, one side certifies functorial finiteness,
and stopping at n also proves W=W_n. Universal extensions construct the
approximations without enumerating W_n. See claims 5--6.

The finite-layer existence theorem, finite-(co)cover criterion, one-sided
finiteness equivalences for wide subcategories, and universal extension
construction are established literature, including Enomoto's work. The
newly recorded synthesis is proved/agent, not independently audited or
owner-checked; novelty is not established. The Ext test can be simpler
than its Auslander-coordinate formulation. This is a finite positive
certificate, not a total decision algorithm.

The [filtration-approximation application](notes/2026-10-23-090536-filtration-approximations-and-growing-determiners.md)
gives an exact stabilization criterion using determiners and an explicit
semibrick example. For r homogeneous regular simples of the Kronecker
algebra, the nth extension-layer approximation of the simple injective
has minimal determiner P_(rn+1). Its Auslander hyperplane records the
polynomial product (t-lambda_i)^n. The full filtration category has no
right approximation of that target. These are proved/agent applications of known theory;
neither the non-finiteness of tubes nor Ringel's regular-module
parametrization is claimed as new.

The [initial ghost construction](notes/2026-10-23-083335-zero-auslander-maps-and-extension-layers.md)
and the derived consequence in the preceding note are retained as earlier
results, outside the current allocation.

## Current opportunities

- Use the finite set of torsion parts of C as candidates for the inverse
  Auslander construction in an example of infinite representation type;
  the construction is currently a proof, not an implemented algorithm.
- Seek structural ways to choose a useful determiner C or verify the two
  tests. The existence of a common C for all classes is equivalent to
  tau-tilting finiteness, so merely restating it is not a resolution.
- Understand how to correct an intersection of ideal approximations to
  an ordinary subcategory approximation. Source membership is a real
  obstruction, already visible in the recorded type-A_2 example.

The [exact-structure thread](../auslander-exact-structures/LEDGER.md) treats
submodule intervals and their finite-detection limits. Existing finite
extension-closure results remain owned by their current threads.
