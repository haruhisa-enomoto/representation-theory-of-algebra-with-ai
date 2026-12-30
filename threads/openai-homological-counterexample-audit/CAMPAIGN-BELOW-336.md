# A little-FDC counterexample of dimension below 336

Status: open (dim < 336)
Last updated: 2026-12-06T09:09:37+09:00 by Codex

## Mandate

Owner direction (2026-10-19, following the 336-dimensional PDF audit):
“OKay good. Then your job is to find smaller counterexample with dim < 336.”

Interpretation (agent): construct a finite-dimensional unital algebra over
an explicitly specified field, of dimension at most 335, whose little
finitistic dimension is infinite on a specified side. Any field and any
construction are allowed. The 336-dimensional example is a starting point,
not a restriction on methods. Minimality among all counterexamples is not
required. Work remains in this existing thread; no new manuscript or
durable thread is needed.

Completion requires an explicit algebra, a verified dimension below 336,
and a complete proof of unbounded finite projective dimensions of finite
modules. A finite list of projective dimensions or an Euler-form candidate
does not suffice. Independent audits remain deferred;
constructing-agent proofs and necessary computational certificates are
still required. The active conversation goal persists until this exact
target is met or an owner/external dependency prevents meaningful work.


## Earlier work on the 336-dimensional construction

The earlier algebra in [claim 7](CLAIMS.md#7-explicit-336-dimensional-characteristic-zero-counterexample) has infinite little finitistic dimension on both sides.
The [graded reduction obstruction](notes/2026-10-19-123654-graded-obstructions-to-smaller-fdc-quotients.md)
now proves that every member of the original family has infinite projective
dimension on every proper vertex corner, all 256 tested single canonical
return-path quotients, and every nonzero quotient by a subspace of the
degree-six socle. This closes the subsequences left open by the first
ungraded divisibility tests. The five three- and four-vertex interval
quotients, of dimensions 67 and 183, also obstruct the truncated exterior
families. These are obstructions to those witnesses, not bounds on the
finitistic dimensions of the smaller algebras.

The [first-syzygy quotient test](notes/2026-10-19-143739-first-syzygy-quotient-obstructions.md)
tries X_m=Omega_A N_m on those 256 single-path quotients. Of 62 cases
passing its different graded test, two do not admit X_1 and the other
60 have infinite pd X_1, certified by summands of Omega² or Omega³.
Thus this does not repair the complete family, including on the eight
dimension-335 quotients. Later subsequences remain unclassified.

The [three mutation neighborhoods](notes/2026-10-19-170524-three-tilting-mutation-neighborhoods.md)
exclude all 60 simultaneous left/right one-step mutations of the regular
projectives as smaller tilting witnesses. Two actual left tilting
replacements, at {0,1,2,3} and {0}, have dimensions 336 and 1111;
all 60 next mutations at each also fail to give a smaller tilting algebra.
Every apparent Euler candidate below 336 has a negative matrix entry.
The apparently smaller replacements by the second syzygy of N_0 also
fail Ext-vanishing. Other derived-equivalent generators and longer
mutation sequences remain possible. The exact 180-case record is
`data/openai-homological-counterexample-audit/gamma336-mutation-neighborhoods.json`.

The [return-subalgebra checkpoint](notes/2026-10-19-125754-return-subalgebras-and-faithful-base-family.md)
tests all 255 nonempty subsets of the return arrows as ideal generators.
All quotients except Gamma fail on the original family. In contrast,
21 proper subalgebras Gamma+K, of dimensions 171 through 330, pass the
graded necessary test. The 330-dimensional subalgebra retaining returns
at levels 1,2,3 has pd N_0=4 but infinite pd N_1, certified by a direct
summand of its fourth syzygy. The other 20 passing subalgebras remain
unclassified by that certificate; a passing Euler test is not evidence
of finite projective dimension.

The [radical-square subalgebra theorem](notes/2026-10-19-173457-radical-square-subalgebra-obstruction.md)
now excludes restricting the original family to any proper unital
subalgebra containing rad(A)². This includes all 335-dimensional unital
subalgebras, including nonhomogeneous ones up to inner conjugacy. The
proof exhausts 1,099,597 dimension profiles across all vertex partitions
and arbitrary arrow subspaces. A restriction-based construction with
this family must omit part of rad(A)²; different families on these
subalgebras remain possible. The exact record is
`data/openai-homological-counterexample-audit/gamma336-subalgebra-restrictions.json`.

The [combined-reduction checkpoint](notes/2026-10-19-133938-combined-reductions-and-corner-base-obstructions.md)
tests 1,280 one-vertex-corner/single-path-quotient pairs. Six pass the
graded test, but all six have infinite pd N_0, certified through their
103- or 109-dimensional subcorners. This does not classify later N_m or
other families. A separate screen of 171 shorter return-subalgebra/exterior
windows leaves three passing cases of dimensions 61, 139 and 177. The
[short-return classification](notes/2026-10-19-141627-short-return-finitistic-dimensions.md)
now proves that the first two have finitistic dimensions exactly 2 and 3
over Q. Their common 31-dimensional quotient after deleting sinks has
finitistic dimension one: every nonprojective first syzygy has infinite
projective dimension. This rules out all module families on these two
algebras. The 177-dimensional case remains unclassified.

## Earlier lowering constructions

The [rank-one Cherednik construction](notes/2026-10-19-152252-cherednik-base-and-lowering-obstruction.md)
provides a 64-dimensional four-level base Gamma of global dimension three,
and explicit modules M_m of dimension 8(2m+1) and pd three for every m>=0.
The next issue is an ordinary Gamma-bimodule J of dimension at most 271
with repeated lowering and terminal derived vanishing. No such bimodule
within that size bound has been constructed. An
[ordinary fusion bimodule](notes/2026-10-19-191051-ordinary-cherednik-fusion-bimodule.md)
of dimension 288 is now explicit, giving a 352-dimensional extension.
It has projective dimension at most one on both sides. Exact QPA checks
give terminal vanishing at m=0 and both Tor groups equal to the preceding
module at m=1,2,3. The all-m formula remains unproved. A successful use of
this construction must also reduce total dimension by at least 17.
The [first reduction boundary](notes/2026-10-19-192928-cherednik-fusion-reduction-boundaries.md)
excludes all 508 simultaneous one-step mutations as smaller tilting
replacements. Every entrywise nonnegative Euler matrix has total at least
352. A six-parameter triangular two-copy action has only the uncoupled
solution, and all its degree-minus-one derivations are scalar diagonal on
C,H and zero on X,Y. Its coefficient matrix cannot lower V_m to V_(m-1).
This closes that specified ansatz, not all two-copy or homotopy actions.
The exact record is
`data/openai-homological-counterexample-audit/cherednik-fusion-reduction-boundaries.json`.
The Grothendieck-group calculation rules out a
functor sending M_0 to zero and each M_m to a single shifted M_(m-1).
The [polynomial lowering complex](notes/2026-10-19-152941-polynomial-cherednik-lowering.md)
now realizes the desired two-copy lowering on the coefficient modules:
both homology groups are V_(m-1) for m>=1 and both vanish at m=0.
Its ambient action satisfies the Cherednik relation only up to an explicit
chain homotopy. Realizing it by an ordinary finite Gamma-bimodule, within
the dimension bound, remains open. The new finite presentation realizes
the larger strict model in the four checked instances. The smaller
complex's linearized matrix at h=1 does not
by itself justify passage to the finite quadratic-dual window.

A [strict linear model](notes/2026-10-19-164006-strict-cherednik-fusion-lowering.md)
on three copies of V_m now has the same two homology groups and terminal
vanishing. Its target operators satisfy the relations exactly. However,
the universal matrix B has an explicit nonzero kernel K, with BK=0.
Thus replacing this complex by its universal cokernel does not give a
length-one projective presentation. A finite bimodule realization must
account for this kernel and its endpoint terms. Exact coefficient checks
through m=6 are in
`data/openai-homological-counterexample-audit/cherednik-fusion-lowering.json`.

The [ordinary quadratic shift attempt](notes/2026-10-19-162349-quadratic-cherednik-shift-windows.md)
now has a closed eighteen-window boundary: l=4,...,7 and every return
jump 1,...,l-1. Ten resulting algebras have dimension below 336, but
every M_m^+ and every M_m^- for m>=1 has infinite pd on each one,
by a graded Cartan residue calculation. The 257-dimensional case has
pd M_0^-=3, so terminal success alone is insufficient. This excludes
those explicit windows and families, not other realizations of the
polynomial lowering complex. Neither the ordinary quadratic dual of the
spherical-shift presentation nor the strict model's universal cokernel
has been shown to provide the required Tor groups.

Seek a smaller realization of the lowering operation, allowing changes
to both the base algebra and the bimodule. A concrete entry point is the
three-vertex quadratic truncation of the homogenized enveloping algebra:
it has five arrows between successive levels and dimension 28. The
linear matrix 2sI-sum D_x x intertwines the twisted actions. Turning it
into a bimodule presentation across the finite window requires controlling
the missing endpoint terms; the current 336-dimensional construction
uses all five levels to do this. No Tor identity for a shorter window
has been established. The graded test now rules out simply truncating the
existing exterior family on the 183-dimensional endpoint quotient. Work on
the endpoint compatibility before promoting a different shorter presentation.

For further quotients retaining the original family, test graded Euler
coordinates before computing resolutions. The nonhomogeneous-return-path
suggestion from the earlier checkpoint is invalid: every corner of J is
concentrated in one degree. Moreover N_0+N_1 is faithful over Gamma, so
every quotient retaining both modules has homogeneous kernel inside J.

Subalgebras Gamma+K are a separate route; their Cartan matrices are
G+C_A-C_(A/K). The remaining subalgebras passing the graded test may be
examined with explicit presentations and finite syzygy certificates.
This includes the remaining 177-dimensional shorter case. Its disposable
resolution probes did not establish finite pd N_1. Prefer a structural
summand or Tor calculation before extending growing resolution prefixes.
Resolution growth alone does not certify infinite projective dimension.
Another possible direction changes the modules or the lowering bimodule
instead of transporting the current exterior family unchanged.

Quotient comparisons through finite projective dimension of the quotient
regular module are another possible route. Initial s_3 and t_3 probes
did not terminate in the inspected resolution prefixes; they were stopped
as growing bounded diagnostics, not classified as infinite-pd proofs.
There is no running process left from these probes or the recorded screens.
The latest certificates are
`data/openai-homological-counterexample-audit/gamma336-combined-reductions.json`
and `data/openai-homological-counterexample-audit/gamma336-corner-obstructions.json`.
The short-return classification adds
`data/openai-homological-counterexample-audit/short-return-finitistic-dimensions.json`.
The first-syzygy quotient certificates are in
`data/openai-homological-counterexample-audit/gamma336-syzygy-quotients.json`.

The [simultaneous-loop checkpoint](notes/2026-10-19-152252-simultaneous-loop-quotients.md)
adds 33 all-level and 75 partial-level quotient labels. Exactly 11 and 39
pass the graded necessary test, respectively; these counts include repeated
ideals and one unchanged-algebra label. All passing labels have pd N_0=4.
The right-s quotient of dimension 172 has infinite pd N_1, certified by
a rank-eight summand of Omega² N_1 with fractional Cartan coordinates.
The [208-dimensional right-t quotient](notes/2026-10-19-155003-derived-tensor-return-on-gamma208.md)
also has infinite pd N_1: its derived tensor functor returns to a nonzero
summand after two steps on a pair of three-variable exterior modules.
This is an exact Tor-and-isomorphism certificate, independent of resolution
growth. It does not classify later N_m. The other passing labels are not
certified counterexamples, and their bounded growing resolution prefixes
are not infinite-pd proofs. The
machine-readable checkpoint is
`data/openai-homological-counterexample-audit/gamma336-loop-ideals.json`.
The new base and its m=0,1,2,3 checks are in
`data/openai-homological-counterexample-audit/cherednik-base64.json`.
The derived-return certificate is
`data/openai-homological-counterexample-audit/gamma208-tor-return.json`.
The quadratic-window certificates are in
`data/openai-homological-counterexample-audit/cherednik-shift-windows.json`.

The [paired-Tor Euler criterion](notes/2026-10-19-175738-paired-tor-euler-obstructions.md) certifies infinite pd N_1
on 23 named loop quotients, including repeated labels. It uses actual
isomorphisms Tor_0(N_1,J) ~= Tor_1(N_1,J) and a nonzero fifth Euler iterate
of that common module, without assuming the tensor complex is formal.
Together with the earlier right-s certificate, every passing all-level
case now fails at N_1. Thus the full 33-case all-level screen is excluded
for the complete original family. Other partial cases and later subsequences
remain unclassified. The exact certificate is
`data/openai-homological-counterexample-audit/gamma336-loop-euler-obstructions.json`.

The [graded-base reduction checkpoint](notes/2026-10-19-181303-graded-base-reduction-obstructions.md) tests cyclic gradings
of orders 2 through 8 with any selection of return-weight components.
Its 962 Cartan profiles comprise 44 acyclic cases (global dimension at most
four) and 918 cases obstructing the original family. All 1,222 relevant
component-growth rows on cyclic profiles also fail; thus splitting into
whole weight components cannot supply an unbounded finite-pd family there.
The 296-dimensional even-base/full-return candidate is included. All 31
proper uniform coordinate-generated bases with full J also fail on the
original family. Other module families, further indecomposable summands and
larger cyclic orders remain unclassified. The local certificate is
`data/openai-homological-counterexample-audit/gamma336-graded-base-reductions.json`.

The [spherical-corner checkpoint](notes/2026-10-19-183422-cherednik-spherical-corners.md) constructs the negative-parity
corner B_64 of the 257-dimensional shift window, with a 16-dimensional base
and 48-dimensional return bimodule. Exact summand certificates prove infinite
pd for its positive terminal module and negative m=1 module. Among all 254
proper vertex corners of that window, only B_64 and directed corners of
dimensions 1,1,7 pass the affine-family Euler screen. The negative-parity
corner B_48 of the five-level, jump-three
window has six complete resolution checks: positive m=0,1,2 have pd five;
negative m=0 has pd four and m=1,2 have pd five. The exact
presentations and module certificates are in
`data/openai-homological-counterexample-audit/cherednik-spherical-corners.json`.

The [bounded-summand theorem](notes/2026-10-19-184815-spherical-family-bounded-summands.md)
now excludes an unbounded finite-pd family from these restrictions on any
fixed single-parity corner, including later subsequences and arbitrary
direct summands. Each restricted module splits by integer weight into
components of dimension at most eight. Bounded module dimension gives a
uniform bound on finite pd for a fixed algebra by noetherianity of module
varieties. This does not compute the later projective dimensions or bound
the corner algebra's finitistic dimension on other families. It applies
to any finite square-zero return bimodule over the same base with this
inflated family. Continuing through single-parity corners therefore requires
different modules with unbounded indecomposable dimensions; a new bimodule
alone cannot repair this family after that restriction. The full two-parity
base remains available.
