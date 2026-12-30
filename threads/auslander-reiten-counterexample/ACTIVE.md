# Archived ARC reduction route map

Updated: 2026-10-10T08:50:42+09:00 by /root

Status: archived after the owner stopped the campaign. The route descriptions
below preserve the stopping position, not an active allocation. No construction
below 7708 was obtained.

The owner had renewed the goal after the previous strict improvement. The
stopped target was below 7708. The current rational ARC algebra has dimension **7708**, eight
vertices, and a displayed 110-dimensional witness. Its symmetric trivial
extension gives Tachikawa II in dimension **15416**. Independent audits
remain deferred; full final action matrices and new arrow counts remain
unexpanded. The superseded below-5000 goal is unresolved.

## The new construction

The [compatible quotient proof](notes/2026-10-09-222659-arc-7708-compatible-quotients.md)
combines P_l tensor J_r and J_l tensor P_r over J_l tensor J_r, where
P_l=R e_m, P_r=e_m R, dim R=190, dim P_l=dim P_r=64, and
J_l=hA e_q, J_r=e_q A h have dimension eighteen. The sum embeds in the
original 9308-dimensional connecting bimodule and has dimension
2·64·18−18²=1980. Hence the new algebra has dimension 9688−1980=7708.

The key new discriminator is compatibility. For the two-dimensional
right module K with top S_q and radical S_m, the extension

    0 → G_m → K tensor_A V → G_q → 0

has a one-dimensional kernel on q-tops. Multiplication by the corner
socle path zeta_r has rank one on a lift of that kernel. This gives
w_l a12=a14 w_r with nonzero common socle image. The resulting pushout
has a simple essential socle, so its map to V' is injective. This
controls the 324-dimensional intersection rather than assuming it.

The complete-resolution quotient criterion applies to the two external
products and their intersection. Their tensor with X is zero, so the
same 110-dimensional module remains an ARC witness. The argument proves
all-degree vanishing and preserves all complete self-Ext groups.

## Reproducible finite package

- Program: `experiments/auslander-reiten-counterexample/check_arc_7708_quotient.py`.
- Manifest: [arc-7708-quotient](../../results/auslander-reiten-counterexample/arc-7708-quotient.md).
- New local output: `data/auslander-reiten-counterexample/arc-7708-quotient.json`.

The program transports a two-extension over the 116-dimensional tensor
seed through the induced projective comparison and five cosyzygies.
It retains the full extension module when checking tops. Python QPA
uses exact rational arithmetic throughout. No GAP call or Python-engine
defect was involved. Generation and fresh verification of the saved
certificate both passed. The earlier 8536 certificate remains the record of
the first extendable row embedding.

The [span-rank correction](notes/2026-10-10-032659-span-rank-correction.md)
replaced an unchecked element-basis call with exact QPA membership tests.
Both ARC certificate verifiers and all affected boundary and mutation
calculations passed again, with unchanged numerical conclusions. Zero-image
scratch tests were unaffected; old positive counts from dependent generators
must not be reused without a true rank calculation.

## Remaining discriminators

The [relative-loop classification](notes/2026-10-10-075058-relative-loop-equivalence-and-minimal-term.md)
closes the free dual-number changes inside eCe for the symmetric replacement
L_r tensor L_r. Up to inner conjugation only x and y=ut-2x occur. Their
simple coefficient modules agree, and their two arrow-extension classes
are 1 and -2 in a one-dimensional Ext² group over B_0. Thus the compatible
quotient and its 106-dimensional mixed socle row are unchanged. The
eighteen-dimensional relative term has no proper nonzero quotient that
remains projective on both C sides. The package is `relative-loop-equivalence`;
it does not exclude different complexes or other further quotients.

The [adjoint-relative bound](notes/2026-10-10-080005-adjoint-relative-complex-dimension-bound.md)
computes the mixed row for the right adjoint of L_x in both factors. Its
dimension is 252, versus sixty for the working kernel. Even after allowing
two projective copies to split in that row, its retained corner contributes
a raw algebra lower bound of 14588, or 12608 after any further quotient of
dimension at most 1980. This bound is conditional on the required normalized
branch lifts and does not exclude larger eligible quotients. Only the mixed
row was completed; the exploratory ee-row job was stopped after this
discriminator. The finite package is `adjoint-relative-row`.

The disposable subalgebra probes in
`.research-scratch/auslander-reiten-counterexample/2026-10-10-coevaluation/`
did not improve the construction. The relative counit for the embedded
ten-dimensional C sends the tested six-dimensional row at 0 to a
190-dimensional projective-free row. Only that row was computed. Relative
square-zero loops x and n at m enlarge the tested small and mixed rows;
their corrected ranks were used. The old y expression used coefficient one
on a10 and fails its square-zero assertion. The correct coefficient is two;
the direct replacement is now covered by the classification above. Induced simples
from the sixteen-dimensional subalgebra at 0,1 restrict to R-modules of
dimensions seven and six; the tested maps to coefficient rows, including
the universal branch at 0, kill their socles. The two smallest existing
coefficient rows themselves have nonzero Ext^1 with S_p in both directions.
These are finite exploratory tests, not a general obstruction to subalgebra
constructions or further quotients.

The scratch `2026-10-10-relative-y/` also tests six specified generators
formed from the four-dimensional quantum exterior algebra and one to four
of the first four syzygies of its two-dimensional module. Their endomorphism
dimensions are 10,18,28,40; every displayed nonregular simple has nonzero
regular Ext². The separate enlarged-compressed-seed probe has 23 basic
cases, of dimensions 59 through 109, and all have nonzero regular Ext in
degree two or three. These are finite exploratory tests of the existing
seed requirements. The attempted large-module isomorphism calculation
ended with exit 137 and gives no result; the small Ext-class certificate
instead supplies the extension comparison needed above.

The subsequent scratch `2026-10-10-deleted-seed-module/` tests the
nine-dimensional module qB_0h over the 95-dimensional seed hB_0h, rather
than that seed's already-tested p-simple. Its vector is (1,3,4,1), and
its self-Ext dimensions in degrees one through three are (0,0,1).
Regular Ext vanishes in those three checked degrees only. Thus this
specified alternative module also fails the required selforthogonality;
its higher regular Ext and other modules over that seed were not tested.

The scratch `corner_mutation_cartans.py` computes all fourteen proper nonempty subset
mutations of the 190-dimensional R. Their core dimensions are at least
208, attained by mutating m alone. No total connecting-bimodule dimension
was computed, so this is not an exclusion of smaller transported ARC
algebras. In particular these core dimensions must not serve as a cutoff
for further quotients or changes of the connecting bimodule.

The separate [lower-block tilting calculation](notes/2026-10-10-060636-lower-block-tilting-dimension-obstruction.md)
does include the necessary upper approximation terms for the actual
7708-dimensional triangular algebra. All fourteen proper subsets have
endomorphism-dimension lower bounds at least 11377. The full subset also
strictly increases the dimension. This closes these fifteen one-step
lower-block tilting mutations, not simultaneous mutations of both blocks,
iterates, or further corners and quotients. The exact finite package is
`triangular-mutation-bounds`; it uses the known left decomposition of F_bar
without constructing its complete action matrices.

`small_perpendicular_postquotient.py` forms the universal extension of
K-copies by the certified arrow extension H, using dim Ext^1_A(K,H)=2,
then restricts to R and removes the embedded P_m. The resulting test module
has dimension vector (28,20,40,18) and socle (1,0,4,2). Every map from each
of the sixteen tested modules kills its socle: twelve mixed modules of
dimension 16, the two one-loop modules of dimension 32, and the induced
head simples of dimensions seven and six. The mixed parameters were
0, ±1, ±2, 3, 4, ±1/2, −2/3, −4/3, −8/3. These calculations use exact
QPA span ranks. The identification with the actual mixed socle row is now
proved below. These tests provide no additional quotient and do not cover
all parameter values or all perpendicular modules.

The [parity-cover and exceptional-parameter checks](notes/2026-10-10-044253-parity-corners-and-exceptional-quotient-modules.md)
give two further finite boundaries. All eight displayed 94-dimensional
parity-cover corners have a distinguished-simple self-extension in degree
one or two. In the mixed-module family, an exact matrix pencil finds
parameters ±1/6 missed by the earlier sample. Their displayed 14- and
12-dimensional image modules fail Ext^1 perpendicularity. A
15-dimensional extension embeds in the test module but fails Ext^2; the
next 35-dimensional extension fails reverse Ext^1 and cannot embed.
These are certified finite tests, not an all-parameter exclusion or a new
ARC construction. The dimension record remains 7708.

The [regular-summand replacement calculation](notes/2026-10-10-052508-regular-seed-replacement-obstructions.md)
checks eight replacements in the tensor seed and the original control.
The smaller endomorphism algebras have dimensions 87, 97, and 99, but all
eight replacements have nonzero first regular Ext for the distinguished
simple. The native approximation formula avoids constructing their complete
endomorphism presentations and is reusable for further candidates. This
does not exclude other modules over these algebras or other replacements.

The [compressed-intermediate calculation](notes/2026-10-10-065619-compressed-tensor-seed-obstructions.md)
checks a further twenty-three specified replacements and the original control.
The two 73-dimensional fiber/cofiber seeds have self-Ext^1 of dimension two.
The most promising tensor replacements, of dimensions 94, 94 and 88, have
regular-Ext rows (0,0,1,0), (0,1,0,0) and (0,1,1,0) in degree three.
All remaining replacements fail one of the recorded earlier tests. The
control first has regular Ext in degree four. The new approximation formula
computes these later regular-Ext rows without constructing large quiver
presentations. This finite boundary concerns the displayed simples and the
existing seed requirements, not all modules over the smaller algebras.

The [hereditary-factor calculation](notes/2026-10-10-062412-hereditary-factor-obstruction.md)
replaces the second C by Q(a→b), obtaining a seed of dimension 30 and a
Frobenius core of dimension 60. All three tensor modules s_f tensor N,
for indecomposable N over Q(a→b), have coefficient groups W^-1=W^0=Q.
The Serre-pairing argument leaves Ext^1=Q in the direct two-branch recipe.
Their first positive core self-Ext occurs in degree seven, which does not
remove this coefficient defect. Other constructions over this core remain
outside the obstruction. The finite package is `hereditary-factor-obstruction`.

The separate scratch `head_corner_non_simple.py` constructs the genuine
76-dimensional corner of B_0 on 0,1,m and tests qB_0(0+1+m), its quotient
by the radical of its endomorphism algebra, and that radical's image.
Their dimensions are 8,4,4 and their degree-three self-Ext dimensions are
1,1,2. This corner is a different construction from the earlier invalid
76-dimensional tilting Euler prediction.

The disposable two-relation probe in
`.research-scratch/auslander-reiten-counterexample/2026-10-10-mixed-planes/`
checked 121 parameter pairs at the mixed vertex. Every tested Hom-basis image
and the one specified linear combination failed perpendicularity by degree
three; arbitrary linear combinations were not covered. The small exceptional
images and the displayed 15- and 35-dimensional completions also have
nonzero self-Ext^1, so they do not give direct ARC witnesses over R.
These observations do not extend the durable parameter-family scope.

The [third-extension cone](notes/2026-10-10-053659-third-extension-cone-obstruction.md)
of J is another completely perpendicular module, with dimension vector
(24,24,32,10). A stable-category calculation and a native QPA pushout show
that it has a one-dimensional self-Ext^1, excluding it as a direct ARC
witness. The scratch maps from this cone and its shifts through ±2 into
the 106-dimensional test module all kill the source socle; the attempted
±3 and earlier separate self-Ext jobs ended without completed output.
A later direct self-Ext calculation is superseded by the durable cone
certificate. The scratch `perpendicular_full_row_probe.py` also finds no
nonzero socle action from J or its first two shifts in either direction
into the p-row or its universal branch extension; only the already known
J embedding survives in the tested universal mixed row. These are finite
embedding tests, not a general obstruction to further quotients.

The subsequent scratch directory `2026-10-10-stable-coefficient` identifies
the coefficient quotient G_q h/im(f) with Omega J_r for the displayed
nonzero compatible Hom-basis boundary (index 25). This does not produce
an embedding of J_l tensor Omega J_r into F_bar. Its AR-sequence probe
also constructs the 90-dimensional middle term ending at J_r: it has
End dimension 47 and radical dimension 46, hence is indecomposable over Q.
All maps from that middle term to the 106-dimensional test module kill its
socle. The 81 displayed cyclic-ideal parameters supply no candidate that
passes both the first perpendicularity and socle-image tests. These remain
exploratory calculations, not a classification of perpendicular modules.

The [exact stable-image formula](notes/2026-10-10-010849-exact-stable-mutation-row-dimensions.md)
now determines the previously ambiguous projective-free row dimensions.
All fourteen specified simultaneous two-term transports of the 200-dimensional
core exceed 7708 before additional quotients or corners. The three remaining
mixed-vertex cases have bounds 10400, 9312, and 8272; the old 5152 bound is
now 9760. This is a finite family, not a global mutation obstruction.
The subsequent scratch `2026-10-10-reverse-transport/rows.py` applies the
same exact row formula to the dual modules over the opposite algebra.
All fourteen reverse one-sided transports were completed; their smallest
raw total is again 18080. No subsequent corner or relative quotient was
computed in that probe.

The [arbitrary-boundary proof](notes/2026-10-10-021734-all-compatible-boundaries-and-left-splitting.md)
now shows that every bimodule embedding D→F' induces an injection
L_r=P_r/J_r→G_q h and splits as a left R-module map. Thus the weaker
condition a12(w_l a12−a14 w_r)a14=0 does not create a degenerate boundary.
All maps from N_l tensor P_r into the quotient lift before it, for any
left module N_l and projective right factor P_r. In particular the
nonzero Ext^3(J,J) does not create a new map of this form. This supersedes
the earlier open discriminator involving higher syzygies on that side.
The finite input is stableEnd_R(J)=Q, checked as 5 endomorphism dimensions
minus 4 dimensions of projective factorizations, together with the prior
boundary-rank certificate. Right splitting and eligible products with
both factors nonprojective remain separate questions.

The [external-product lifting lemma](notes/2026-10-10-062412-external-product-lifting-through-compatible-quotient.md)
now covers some of those nonprojective products. If Ext^1(N_l,J_l) and
Ext^1(N_r,J_r) vanish, then Ext^1_(R^e)(N_l tensor N_r,D)=0, so every map
to F_bar lifts to F'. The existing degree-one-through-six self-Ext data
apply this to all 25 products Omega^a J_l tensor Omega^b J_r with
a,b in {0,1,3,4,5}. The lifting lemma alone leaves disjoint embeddings
open, but the new socle-row result below excludes all twenty-five of these
products and a larger finite range, without requiring the Ext gap.

The [simple-socle product bound](notes/2026-10-10-065311-simple-socle-product-bound.md)
now gives an all-module embedding restriction. Before the compatible
quotient, any external product with one indecomposable projective factor
and the other factor having simple socle requires that other factor to
embed in the eighteen-dimensional J on its side. After the quotient this
still holds for a projective left factor when Ext^1(N_r,J_r)=0. The
projective-right-factor case after the quotient is now superseded by the
stronger obstruction below. No right splitting is required.

The [actual socle-row argument](notes/2026-10-10-071749-quotient-socle-row-and-product-obstructions.md)
identifies Hom_R(S_m,F_bar) with the recorded 106-dimensional module W,
uniformly in the normalized branches and every embedding of D. The
universal extension splits after restriction, and all four left-socle
rows of F_bar are projective-free on the right. Hence no nonzero external
product with a projective right factor embeds in F_bar. The first bimodule
syzygy of any nonzero left-projective-free bimodule cannot embed either.
The new finite certificate excludes all 121 products
Omega^a J_l tensor Omega^b J_r for -5≤a,b≤5. It does not infer an infinite
syzygy pattern. The same row calculation excludes replacing D inside F'
by either its 6212-dimensional syzygy or its 2116-dimensional cosyzygy;
the latter would otherwise give dimension 7572. The generated ideal
R(a8 a3−a9 a7−a11 a12)R has dimension 73 but fails complete perpendicularity
in degree zero. The package is `quotient-socle-row`; other non-product
bimodules, later shifts and different constructions remain open.

The disposable probes in
`.research-scratch/auslander-reiten-counterexample/2026-10-10-weaker-compatibility/`
did not produce a further quotient. In particular the projective-free
part of Hh has dimension vector (28,20,38,18); the tested maps into it
from Omega^n J for n=−2,−1,0,1,2 all kill the source socle. This is a
test on the kernel extension H, not on an unmaterialized full F-row.
Several smaller seed intermediates and periodic modules from the mixed
vertex likewise failed their stated finite extension or socle tests.

The post-7708 probes have not produced a smaller example. In exact rational
scratch calculations, Hom_R(J_r,−) has socle-image ranks 1,0,0,1 on the
restricted mixed row, q-row, first cosyzygy of the q-row, and certified
188-dimensional arrow extension, respectively. Thus these tests supply no
extra independent socle line. The first positive and negative syzygies of
J_r both have dimension 46; their tested maps likewise have not supplied
a larger eligible bimodule. These are finite disposable probes, not a
general exclusion of further quotients.

The [proper skew-seed corner proof](notes/2026-10-10-000739-proper-skew-seed-corner-obstruction.md)
and its [finite certificate](../../results/auslander-reiten-counterexample/basic-skew-seed-corners.md)
now close all fifteen proper corners containing p for the specified direct
induction recipe with the inherited twist. The 95-dimensional corner has
Gorenstein dimension four on both sides, but the character factors through
a perfect bimodule. This persists for every tensor-square scalar twist
in characteristic zero. The remaining seven corners have explicit seed
self-extensions in degrees one, three, or five. This concerns constructing
directly from the smaller seed; it does not invalidate the existing
construction followed by a corner.

Other disposable probes in
`.research-scratch/auslander-reiten-counterexample/2026-10-09-post-7708/`
found a degree-five self-extension of dimension two for the tested
38-dimensional Segre seed, a larger mixed row of dimension 138 after the
alternative relative-loop composition, and an unchanged mixed-row size
of 60 after replacing the second sign twist by the identity. No GAP call
or Python-engine defect occurred. These do not exclude different seeds
or relative complexes.

Further quotients need actual embeddings and control of intersections.
The new compatible-lift criterion is reusable; independent left and right
row embeddings alone still do not establish an eligible sum. The current
quotient no longer has separate projectivity over the full core, so the
original lifting lemma cannot simply be reapplied to it.

The disposable p- and q-row probes in
`.research-scratch/auslander-reiten-counterexample/2026-10-09-next-quotient/`
had zero extendable socle action; the opposite mixed row had rank one.
The universal q-row branch extension also had zero action. These probes
helped select the compatible sum, but they are not durable general
exclusions. The successful arrow-extension probe is superseded by the
tracked generator and certificate.

Further disposable probes in
`.research-scratch/auslander-reiten-counterexample/2026-10-10-stable-transport/`
screened eighteen basic-core mutations preserving the simple-p/simple-q
orthogonality. The mutation at q leaves the retained core at dimension 190,
but the computed rows of the tested universal branch extension give a raw
corner dimension 18240. The left and right mutation calculations agree on
these row dimensions; the extension test does not identify arbitrary
normalized branch classes. No resulting quotient improvement was obtained.
The 186-dimensional opposite-character cross-corner bimodule is eligible
for the comparison, but its required (0,1)-socle cannot embed into the
tested original coefficient row at 0, whose retained socle is S_m.
These disposable tests have their stated finite scope only.

Stable core transports, different relative complexes, and smaller seeds
retain their finite boundaries in the ledger's linked notes. None of those
boundaries is a global minimum theorem. The previous 5000 cutoff is not
an exclusion rule for any further minimization request.
