# Homological conjecture proof campaign record

Status: dormant / legacy proof umbrella (unrestricted Extension refuted in char 0 and over `𝔽₂`; Periodicity, AGC, SτC, and GSC also refuted)
Date: 2026-08-07T01:38:00+09:00
Last updated: 2026-11-30T21:40:34+09:00 by Codex (Extension Conjecture audit)
Agent: codex

## Objective

The owner resumed the Extension Conjecture campaign on 2026-09-16,
requesting integration of Kaufman’s 2026 dissertation first. The owning
Extension ledger contains the present mathematical state.

The original objective was to prove at full recorded scope at least one
conjecture that was open in `threads/homological-implications/LEDGER.md` when
the campaign began.  After `KSHC_all` was reported proved, the owner continued
the campaign with a proof of a further eligible conjecture as the new terminal
condition, explicitly excluding `KSHC_all`.  A later independent audit
withdrew that reported strong completion.  A focused repair campaign then
constructed the canonical two-sided twisting diagonal, finite bar section,
and corrected sign.  A further stratum expanded Keller's adjoint and proposed
a derived square, but a fresh independent audit found that its bar/twisting
comparison was not proved dg-natural.  The owner's continued non-Keller
terminal condition is unchanged.
The terminal condition remained
a proof, not a refutation, and earlier parked labels did not remove eligibility.
The owner subsequently allowed a suitable field assumption, then flagged
that the locally finite field Periodicity theorem is the classical automatic
torsion case.  The campaign therefore keeps that theorem as progress but
does not count it as the intended second resolution.  A terminal field scope
was initially required to include a genuinely non-locally-finite field.
On 2026-09-05 the owner explicitly broadened the Extension campaign's
field permission to any suitable assumption, including `F_2`,
characteristic two, characteristic zero, and algebraic closedness. A
field-wide Extension proof over a finite field is therefore eligible;
this does not change the earlier assessment of the Periodicity argument.

## External settlement of unrestricted Extension

The 387-dimensional characteristic-zero [counterexample](../extension-conjecture-proof/notes/2026-11-30-213851-tang-extension-counterexample-audit.md) and the `𝔽₂` / char-2 finite-global-dimension simple-loop counterexample ([fd-atlas-problem-resolution:86](../fd-atlas-problem-resolution/CLAIMS.md#86-a-loop-at-finite-global-dimension), audited 2026-12-13) refute the universal target (leaving only elementary positive-characteristic Extension open). The external settlements supply no proof for the non-Keller umbrella.

## 2026-09-16 dissertation integration

The owner supplied the dissertation PDF. The
[source audit](../extension-conjecture-proof/notes/2026-09-16-171555-kaufman-dissertation-integration.md) establishes the precise two-vertex graded
and quadratic-Gröbner-basis special cases, reconciles the coherence result
with Extension Claim 31, and records a loop ideal that is not finitely
presented. The general doubling statement is left unverified because its
trace argument needs a nonzero commutator-quotient class. The full target
remained open at this checkpoint; see Extension Claims 92–95. The historical entries below do
not supersede the current owning ledger.

## 2026-09-05 correction and resumption

The owner resumed the Extension Conjecture campaign. A
[nine-dimensional example](../extension-conjecture-proof/notes/2026-09-05-091800-noncentral-derived-loop-actions-and-terminal-parity.md)
refutes the derived-balancing identity used in the older entries below.
Their zero-Euler and odd-terminal conclusions are no longer established;
the four-cell normal form requires an additional loop-homotopy hypothesis.
The corrected single-interval normal form has either parity and the relation
`eta x=(-1)^(M-1)x eta`. The earliest restored case ends in degree two
and has a nonzero, sign-twisted forward-pairing kernel. The campaign remains
unresolved. Consult the owning ledger and current claim catalog for usable
statements; the following prose records the historical route and retains
its original claim coordinates.

## Route history

| Target | Result in this campaign | Decision |
|---|---|---|
| Periodicity Conjecture | Proved the locally finite field case; the universal case reduced to torsion of a syzygy-induced outer automorphism not detected by the stable category | Pivoted when the stable, open-orbit, and finite-generation routes all stopped at the same full-`A_infinity` monodromy problem |
| Finite-stage Auslander--Gorenstein Conjecture | Shen's criterion showed that the finite stage controls exactly the low-grade simples and leaves the high-grade sector unbounded | Pivoted when AR-map, tilting, and dual finitistic routes all required the same missing uniform high-grade bound |
| Keller singular-Hochschild conjecture | Strong split-basic arbitrary-radical comparison proved/agent after the September 5 dual-cobar audit and sign correction; strong split-semisimple radical-square-zero scope also proved/agent | The specified canonical map is identified at split-basic scope; Keller remains excluded from the continued terminal condition |
| Self-orthogonal tau-tilting conjecture | Proved a relative derived-delooping criterion; the universal step meets both FDC and Strong-Nakayama obstructions | Pivoted after the remaining annihilator-bimodule step supplied no route around those equivalent-strength boundaries |
| Tau-Hochschild Happel conjecture | The monomial theorem and SCC/separable-scope reductions survive, but monomial tails can cancel and a direct tail induction needs nonconvex-corner Ext lifting | Pivoted when both concrete routes required a new universal support theorem |
| Tau-Hochschild Happel conjecture (resumed after Keller) | Eventual vanishing would force a nonzero, two-sided-projective, singularly invertible bimodule syzygy whose complete minimal tail is `A`-orthogonal; Keller's comparison does not identify its endomorphism with a map back to `A` | Pivoted after the singular-identity route reduced exactly to this relative Strong-Nakayama-type obstruction |
| Periodicity Conjecture (continued campaign) | The locally finite field theorem is correct but uses automatic finiteness of the twist group | Nonterminal after the owner flagged that the intended difficulty is the non-locally-finite case |
| Gorenstein Symmetry (current proof-claim audit) | Li's false filtration-to-factor step can be replaced formally by a uniform Gorenstein-injective bound, but Holm--Matlis identifies the standard global source of that bound with opposite-side `BigFDC` | Closed as a repair route: the one-sided hypothesis supplies no such uniform estimate, so the replacement imports an open finitistic assertion |
| Extension Conjecture | The forced recurrence is concentrated in a terminal quotient `Aa^j/Aa^(j+1)`; Artinian bridge duality is finite, while the bounded-loop simple-support category is necessarily nonregular of infinite Rouquier dimension | Superseded (unrestricted Extension refuted in char 0 and over `𝔽₂`; prior targets Periodicity, AGC, SτC, and GSC also refuted) |

The derived self-intersection `B tensor_A^L B` is perfect exactly in the
bounded-self-Ext case, but is a derived coring rather than a replacement dg
algebra. For one loop its left/right action trace forces zero self-Ext Euler
characteristic in characteristic zero. The remaining live pattern is
therefore precisely the zero-Euler Pagoda shape.

After the last marked return, restriction to the complementary corner now
gives an exact two-bridge package: the infinite tail is induced back to the
ambient syzygy with no higher Tor against `A(1-p)`, it is Tor-orthogonal to
`pA(1-p)`, and it embeds in copies of `(1-p)Ap` up to a corner-projective
summand. This replaces the vague nonconvex-corner obstruction by a precise
Morita-context problem, but does not yet contradict finite dimensionality.

The last self-extension also propagates to `Ext_A^(N-1)(AfAp,S)`, forcing
the full incoming bridge to have a nonzero multiplication or higher-Tor
defect. Thus the hypothetical final syzygy would have to carve out an
infinite-projective-dimension submodule on which all of that derived defect
vanishes. Exact-induction classes are not submodule-closed in general, so
this contrast is a sharper obstruction but not yet a proof.

A seven-dimensional split Morita-context algebra realizes this entire
package, including tensor-stability of the bridge embedding, for a module
with marked top and a permanently marked-free tail. Its strict square-zero
loop nevertheless makes the marked simple recur in every degree, so that
module is not a syzygy of the simple. This closes any continuation using
only the abstract tail and bridge bimodules; the finite syzygy prefix must
enter through Yoneda or higher composition.

Using the finite prefix restores one universal constraint: for any loop
representative `a`, a nonzero left ideal `Aa^i` inside `Omega(S)` has marked
Ext in infinitely many degrees. This follows by applying the localized
Hattori--Stallings trace only to the nilpotent power filtration. A bounded
self-Ext pattern can survive only if `Omega(S)/Aa^i` cancels those classes
through the long exact sequence in every sufficiently high degree. The live
route is to rule out this highly structured cancellation.

The power ideal is cyclic with marked top. Hence, if marked self-Ext were
bounded, its infinite recurrence would pass to its radical and then to a
different simple `T` occurring inside `Omega(S)`, with
`Ext_A^n(T,S)!=0` infinitely often. The unresolved operation is now explicit:
some finite prefix from `S` toward `T` must be shown to have a nonzero
Yoneda composite with one of those infinitely many returns.

Choosing the last recurrent power ideal concentrates this behavior in one
quotient `Aa^j/Aa^(j+1)`. Its next power is eventually marked-orthogonal,
its top is the marked simple, and its loop-induced endomorphism is zero.
Thus any bounded counterexample must implement all remaining cancellation
inside the finite exact couple of this terminal layer.

The exact literature boundary and the first comparison map are now fixed.
Liu--Morin exclude isolated minimal pure-loop relations and all
special-biserial convex supports, so a bounded pattern must be genuinely
polynomially branched. Nevertheless the terminal layer is not an unrelated
module: its quotient to `S` pulls the original loop class back nontrivially,
and the two minimal resolutions share the marked loop column through degree
one. The live obstruction is therefore repeated destruction of this fixed
comparison by the competing components of later marked relations.

For one loop, even the ordinary localized modules coincide:
`B tensor_A W~=S` for `B=A/A(1-p)A~=k[z]/(z^d)`. Derived localization
separates them only in positive degrees: under the hypothetical bounded
pattern the image of `S` is perfect and the image of recurrent `W` is not.
The remaining obstruction is therefore a nonperfect higher-Tor cone behind
an ordinary isomorphism and after a shared marked loop prefix.

The initial `z,z^(d-1)` string also kills `Tor_1^A(B,S)`. It follows that
the terminal radical `R` is invisible under ordinary localization and is
generated from the complementary corner: `R=AfR`. Nevertheless its derived
induction counit from `fAf` has a nonperfect marked cone. The one-loop target
is now the incompatibility, if any, between this derived corner defect and
the annihilator presentation of the actual loop-power layer.

The defect cannot have finite amplitude. Its multiplication kernel and each
positive `Tor_i^(fAf)(pAf,fR)` are supported only at the marked vertex, so
bounded self-Ext controls each one separately. A finite Postnikov tower
would then make the defect perfect. Hence a bounded pattern forces nonzero
bridge Tor in infinitely many degrees. The live target is to transport some
of this Tor-infinite behavior, through the shared resolution prefix, into
the Tor-orthogonal final tail after the last self-return. Both corner modules
come from the same incoming bridge: the first is the loop-annihilator
quotient `fAp/(fAa+fL_j)`, and the second embeds in copies of `fAp`.

The restricted finite prefix expresses the final tail as a finite twisted
complex of copies of `fAp`. Its singular Grothendieck class is the self-Ext
Euler characteristic times `[fAp]`, and hence is zero in characteristic
zero, although the tail itself is nonzero and has infinite projective
dimension. This closes additive bridge transport: the remaining information
is carried by the actual polynomially branched differentials.

Even a coherent balancing homotopy is insufficient in isolation. The exact
four-term Pagoda complex over `B^e` has the standard `delta,N,delta` maps
and a strict square-zero null-homotopy for multiplication by `delta`.
Accordingly the surviving derived route must use the coring/descent
structure or ordinary finite-dimensional realization, not a secondary trace
of the left-right loop homotopy alone.

The full derived coring is also not sufficient without ambient
finite-dimensionality. Booth's Pagoda NCCR is an ordinary idempotent
realization with local quotient `k[xi]/(xi^n)`, self-Ext vector
`(1,1,1,1)`, explicit derived quotient, and the resulting genuine counital
derived coring. It is excluded only because it is module-finite over a
three-dimensional hypersurface rather than finite-dimensional over the
field. The Extension route must therefore prove an Artinian realization
theorem; generic dg-quotient or coring structure is already present in the
boundary example.

Ambient finite-dimensionality nevertheless supplies one genuinely new
piece of structure: finite `k`-dual bridge modules.  If `U=pAf`, the finite
left `fAf`-module `D(U)` is totally Ext-orthogonal to the final tail `X`,
but has infinitely many positive Ext groups from the terminal
loop-annihilator quotient `M`.  Both `X` and `M` are selected from `fAp`.
This bifurcation is not present as a finite-module statement in the Pagoda
NCCR.  It sharpens the realization target, but a proof must still transport
the infinite Ext through the actual prefix: `D(U)` need not have finite
injective dimension and perpendicular classes are not subquotient-closed.

The categorical strong-generation shortcut is now closed in the opposite
direction. If bounded self-Ext coexisted with the loop, the proper local dg
algebra `RHom_A(S,S)` could not be regular: regularity would make its residue
perfect, and the one-sided amplitude theorem would force the dg algebra to
be `k`. Consequently `thick(S)` would have infinite Rouquier dimension.
Its bounded finite-length heart cannot be substituted by the heart's
ordinary derived category, and mixed Ext against outside simples need not
be finite in total. Thus representability and automatic admissibility do
not bypass the bridge problem; see `extension-conjecture-proof:22`.

The actual idempotent derived quotient exhibits the complementary
pathology. Bounded self-Ext makes its residue perfect and gives finite dg
global dimension, equal to the last marked self-Ext degree, but the quotient
must be nonproper. Its fixed-degree cohomology is finite-dimensional while
negative cohomology remains in infinitely many degrees. Thus the withdrawn
properness step cannot be replaced by a dg-global-dimension argument:
finite dg global dimension does not force the nonsemisimple local `H^0` to
be regular.

Finally, applying the same tail construction to `A^op` gives a right corner
module `Y` as well as the left tail `X`. Both have infinite projective
dimension, but

```text
Tor_i^(fAf)(Y,X)=0                         for every i>0.
```

Each has a finite coresolution by one of the two bridge modules, with the
same self-Ext multiplicities. This is a two-sided Artinian reduction, but
not yet a contradiction: general Artin algebras admit Tor-independent
nonperfect modules. The still-unresolved input is whether the actual prefix
differentials can simultaneously cancel claim 16's infinite bridge Tor and
produce this cross-Tor orthogonality.

The associated hyper-Tor spectral sequence now shows that the first loop
and relation differentials do not perform that cancellation. Every nonzero
`Tor_q^(fAf)(pAf,M)` contributes a nonzero second-page edge
`T_q/zT_q`; only higher differentials from later prefix columns can kill it.
If the infinite bridge-Tor support has arbitrarily long gaps, infinitely
many edge classes survive. Thus the remaining worst case requires both an
eventually dense bridge-Tor tail and an infinite ladder of higher
polynomial-relation cancellations--the differential form of the Pagoda
obstruction.

Booth's derived-quotient triangle identifies the full negative tail, below
degree `-1`, with `Tor_*^(fAf)(pAf,fAp)`. Thus nonproperness forces this
intrinsic bridge Tor to occur infinitely often, without passing to the
terminal quotient. The two opposite finite prefixes act on the same finite
`k[z]/(z^d)`-bimodules from the left and right, and both abut to zero against
the corresponding final tail. Nakayama therefore forces infinitely many
higher Pagoda cancellations in both directions and makes the Tor support
eventually dense. This is claim 26's exact Artinian boundary; radical
nilpotence alone does not kill it because a fixed higher prefix operation
may recur in arbitrarily high syzygy degree.

The ordinary finite-dimensional lift also gives a strict property absent
from the Pagoda model. Passing to the marked corner of the explicit
derived-quotient model yields finite-dimensional chain groups and an
augmentation ideal that is nilpotent in each fixed degree, with nilpotence
index growing at most linearly toward the negative tail. The Pagoda strict
model has the polynomial degree-zero algebra `k[xi]` instead. This reduces a
potential closing theorem to finite dg global dimension together with
degreewise augmentation nilpotence; ordinary finite truncation does not
preserve residue perfection and therefore does not yet prove it.

The zero-Euler Koszul test now shows that adding every generic condition
available from the bounded self-Ext side still does not suffice. The dg
algebra on `x,y,z` with `d(y)=x^2` and `d(z)=xy-yx` has local dual-number
`H^0`, locally finite unbounded cohomology, and a perfect residue with
self-Ext vector `(1,1,1,1)`. It evades the desired conclusion through the
same polynomial degree-zero direction. Booth's double-Koszul/Postnikov
strictification is pro-Artinian and only quasi-isomorphic; it does not
replace that model by the strict degreewise-nilpotent corner model forced by
an ordinary finite-dimensional algebra. The surviving theorem is therefore
realization-sensitive, not an abstract consequence of zero Euler,
cohomological local finiteness, or finite dg global dimension.

The strict model admits a sharper normalized radical-weight filtration.
Every fixed-weight slice and every finite weight quotient has finite total
dimension, while a hypothetical finite residue resolution produces a
strongly convergent bottom-error telescope through those quotients. In the
radical-graded characteristic-zero case the telescope is replaced by an
exact matrix Hilbert-series identity: bounded one-loop self-Ext forces the
Cartan matrix of the complementary corner to be singular. This proves
Extension for the nonsingular-complement radical-graded class, including
all two-simple radical-graded algebras. The result is not terminal because
lower nonhomogeneous relation terms can generate unbounded higher
filtration differentials. See `extension-conjecture-proof:30`.

The Koszul-dual trace route has also been sharpened at its actual finiteness
input. Full noetherianity of the dual is unnecessary: it is enough that the
cyclic ideals generated by powers of the chosen dual loop have graded
finite-type projective resolutions. In particular, left or right graded
coherence of the Koszul dual forces the loop power to survive in every
degree, so marked self-Ext is nonzero in every positive degree. This is
nonterminal class progress. Without coherence, those cyclic ideals may have
infinitely generated syzygies; the ordinary localized trace then has an
infinite diagonal and is not defined. See `extension-conjecture-proof:31`.

The characteristic-`p` Cartier route does not bypass this obstruction:
Kaledin's general noncommutative Cartier sequence has no required
injectivity, and smooth positive graded Hochschild classes can vanish in
periodic cyclic homology. The strict Artinian model nevertheless yields a
new forced tower. Its augmentation ideal cannot be uniformly nilpotent,
because that would put the compact derived quotient in the thick subcategory
of its perfect residue and make it proper. Hence every power of the strict
augmentation ideal is nonzero and claim 27 forces these products linearly
down the negative tail. See `extension-conjecture-proof:32`.

The forced strict tower has a finite graph shadow. In the complementary
radical-support graph, mark `x->y` when `e_xApAe_y` is nonzero. Each product
junction between negative bar words supplies one marked edge. Unless a
marked edge lies on a directed cycle, the condensation DAG bounds the number
of such junctions and radical nilpotence gives a forbidden uniform bound on
the augmentation ideal. This proves Extension for the class in which every
bridge-marked edge strictly increases the strongly connected-component
order; see `extension-conjecture-proof:33`.

The cyclic edge can be made completely repeatable. Split it as a nonzero
product through the marked vertex and insert a complementary return path
between the two factors. The resulting homogeneous negative bar element
`w` has `w^q!=0` for every `q`. Conversely, such powers force a marked edge
inside one complementary strongly connected component. Hence the surviving
problem is the homological cancellation of powers of one fixed negative
word, not extraction of a coherent subsequence; see
`extension-conjecture-proof:34`.

That negative word does not survive for formal reasons alone. The tensor dg
algebra on negative generators `w,z` with `d(w)=z` is chainwise finite,
degreewise augmentation-nilpotent, has a perfect residue, and contains every
nonzero strict power `w^q`, yet it is quasi-isomorphic to `k`. This closes
the isolated fixed-word and filtration-survival route. The distinguishing
datum still available in the Extension problem is the surviving nilpotent
degree-zero loop in local `H^0`; the next argument must couple that class to
the repeatable bar word and its finite-dimensional idempotent realization.
See `extension-conjecture-proof:35`.

The two bridge directions now give a common, rather than merely parallel,
obstruction. Combining their finite prefixes produces a bounded hyper-Tor
system whose terminal positive edge is

```text
T_q/(z_lT_q+T_qz_r),       T_q=Tor_q^(fAf)(pAf,fAp).
```

It is nonzero in every nonzero bridge-Tor degree, but mutual Tor-independence
of the final tails forces higher operations to kill it infinitely often.
Projective correction terms prevent a shortcut through the zero singular
Euler classes. Thus the live finite-dimensional realization question is
whether the actual two prefixes can act nontrivially on this common local
`B^e`-top forever; see `extension-conjecture-proof:36`.

Minimality does not answer that question. A three-column free double complex
over the dual-number enveloping algebra has every horizontal coefficient in
the maximal ideal, yet its second spectral differential acts invertibly on
the residue-field top. The radical map is applied to a vertical noncycle and
becomes a non-divisible Bockstein class. Hence the remaining EC input must
control the compatibility of that Bockstein with both actual ambient
prefixes; chain-level radicality alone is exhausted. See
`extension-conjecture-proof:37`.

The first actual Morita-context compatibility has now been calculated, but
it is still insufficient. If `a^d=sum u_i v_i`, both projective
factorizations have reverse composite built from the same matrix
`(v_i u_j)` over `fAf`; its entries are radical and the matrix is nilpotent.
However, shifted copies of the claim-37 zigzag give a locally finite,
vertically bounded-below double complex with top-isomorphism `d_2` maps in
infinitely many degrees even though every horizontal coefficient is one
fixed square-zero element. Thus repeated Bocksteins do not compose as powers
of the first bridge matrix. The common-top route now requires a genuinely
resolution-level identity beyond the first Morita factorization; see
`extension-conjecture-proof:38`.

The smallest bounded pattern is now completely rigid. If the self-Ext
vector is `(1,1,1,1)`, the actual loop relation and balancing homotopy force
the minimal derived-intersection complex to be the standard four-term
Pagoda complex `delta,N,delta`. Relative Tor is one copy of the local
quotient in degrees zero and three and vanishes otherwise. Accordingly the
change-of-rings spectral sequence has exactly two rows, and its sole `d_4`
is an isomorphism in every degree, cancelling the full periodic residue
tail over `k[z]/(z^d)`. This replaces an arbitrary higher-operation ladder
by one precise transgression. The remaining finite-dimensional theorem must
show that this transgression cannot be realized through an Artinian
complementary corner; see `extension-conjecture-proof:39`.

That transgression now determines the full local structure. Multiplicativity
identifies it with the degree-four periodicity class over `k[z]/(z^d)`, and
the continuous Koszul dual has the forced normal form

```text
d(zeta)=x^d,             d(theta)=x zeta-zeta x.
```

Hence the entire minimal `A_infinity` algebra agrees with the Pagoda model,
and the intrinsic positive bridge Tor is exactly `B` in odd degrees and zero
in even degrees. Its repeated cancellations are Yoneda splices in separate
resolution slots, not powers of the first radical bridge matrix. The next
finite-dimensional question is whether the two actual finite prefixes can
simultaneously kill this one periodic bridge class from opposite sides; see
`extension-conjecture-proof:40`.

The two one-sided prefix sequences now reduce this packet to repeated
`d_3` isomorphisms between residue-field tops. That behavior alone is not
non-Artinian: tensoring `B` with the radical-square-zero oriented two-cycle
realizes the exact positive Tor sequence `B,0,B,0,...` over a
finite-dimensional corner. Its ordinary tensor product is zero. The actual
counterexample would require `pAf tensor_(fAf) fAp -> pAp` to be injective;
for `d=2` claim 3 forces its image to contain the nonzero lifted square,
while `d>2` leaves a zero-pairing branch. The live minimal-vector target is
therefore the compatibility of the full degree-zero Morita data with the
two periodic `d_3` operations, not Tor parity by itself.

Even the forward pairing can be realized Artinianly. A finite Morita
context with `pAp=k[a]/(a^4)` makes the bridge tensor inject onto `(a^2)`
and retains the exact odd/even Tor packet, so its derived quotient has the
same cohomology groups as `B[eta]`. It fails only because the reverse bridge
pairing is zero: products of negative bar words are then square-zero,
whereas Pagoda requires every `eta^r` to survive. The live datum is now the
repeated use of the reverse pairing at separated bar junctions, coupled to
the two prefix `d_3` maps.

The forward and reverse mechanisms also cannot be placed on orthogonal
central blocks in the minimal vector. Such a split prevents degree-zero
homotopy-transfer trees from reaching the periodic Tor generator, leaving
two independent degree-three Koszul-dual classes. Pagoda has only one,
because `m_4(z^(d-1),z^(d-1),z,z)=+/-eta` identifies the two directions.
Thus any finite minimal realization must make the first loop relation and
the periodic reverse junction overlap inside one indecomposable
complementary block.

The elementary same-block repair is now excluded as well. For the
alternating two-cycle packet over `B=k[t]/(t^d)`, add the single projective
bridge summand that identifies `B` with `(a^d)` in
`k[a]/(a^(2d))`. Every compatible reverse pairing is forced by Morita
associativity to be divisible by `t^(d-1)`: the identity is the finite
derivative calculation

```text
a m=mt+p beta s(t)   =>   a^d m=d p beta s(t)t^(d-1).
```

Accordingly the square of the degree-minus-two Tor generator lands in the
socle of `H^(-4)` rather than generating it. Pagoda requires this
multiplication to be an isomorphism. A hypothetical minimal realization
must therefore use a more complicated periodic block, multiple interacting
projective corrections, or a more complicated forward ideal.

The multiple-projective escape now has an exact necessary condition. If
`I` is the forward ideal and the reverse two-cycle junction is a unit, the
block derivative identity forces

```text
a^d in rad(pAp) I + I rad(pAp).
```

The junction must be a unit because it is the coefficient of
`H^(-2) tensor_B H^(-2)->H^(-4)`, which Pagoda makes an isomorphism. If
the relation vector is not already divisible by the central parameter,
the projective correction needs at least `d` summands. Thus the live gap is
no longer unspecified radical overlap: a counterexample must make its
unique pure loop-power relation radical-deep as a generator of `pAfAp`, or
use a periodic block beyond the alternating two-cycle. Quiver-relation
minimality alone does not rule out the first alternative.

The radical-deep alternative is nevertheless impossible throughout the
alternating two-cycle stratum. If `a m=mt+s beta` and the reverse junction
is the Pagoda unit `g(t)beta`, subtracting

```text
phi(sg(t)^(-1),v)
```

from `a` cancels the whole projective correction. The new lift `x` acts as
`t` on the periodic bridge. Its `d`-th power lies in the forward ideal and
annihilates that bridge; injectivity of the forward pairing and the unit
junction force `x^d=0` in the ambient algebra. Since the correction factors
through the complement, `x` is the same loop arrow modulo `rad^2`. The
resulting pure-power minimal relation invokes Liu--Morin propagation and
gives nonzero marked Ext in every degree. Thus a minimal counterexample
cannot use the radical-square-zero two-cycle plus any number of projective
corrections. The remaining periodic corner must be genuinely more complex,
not merely a deeper forward ideal.

The same correction now excludes every Schur rank-one two-periodic corner,
not only the radical-square-zero cycle. The periodic inclusion of the simple
is the faithful detector replacing the return arrow: a unit Pagoda junction
cancels every projective correction to the stable loop action, and forward
injectivity forces the corrected loop power to vanish. Hence a surviving
minimal Pagoda realization must have projective-rank or projective-socle
multiplicity, or a Tor class visible only through a larger periodic complex.

Even projective-socle multiplicity is harmless when the reverse-junction
line has a complement stable under the endomorphisms of the periodic
projective. Cancelling only that line makes all remaining loop iterates stay
in the complement, while the forward ideal acts through the line; the two
descriptions of the corrected loop power force it to vanish. The first live
rank-one corner is therefore a nonsplit radical ladder which rotates
off-line socle maps back into the junction line.

The nonsplit condition is now exact: after reducing the external parameter,
the junction lies in `rad End(P_1) Hom(M_0,P_1)`. This radical-deep case
really occurs in an eight-dimensional rank-one periodic corner, where a
radical loop sends an extra socle return to the periodic return. Thus the
corner resolution by itself is exhausted; any contradiction must come from
the ambient Morita identities coupling that rotation to the marked loop
power.

For the minimal nonsplit ladder, the ambient characteristic-zero identity
does force progress: a top-level loop-square factorization would produce a
nonzero `2t` term on the periodic socle vector. Hence the square is forced
into the right radical of the forward ideal. This closes the unit
factorization branch but leaves a noncommutative iteration problem for
`x^2=cx`; subtracting `c` is not automatically a square-zero correction.

The iteration of `x^2=cx` is now classified. Except for one scalar value, a
forward correction does make the loop square zero. At the exceptional value
the products stabilize as `cx=x^2`, `xc=-x^2`, `c^2=0`, with `x^3=0`.
This anticommuting packet is immune to further correction along the same
line; the next issue is whether its first relation syzygies force an
additional marked return.

The later universal-kernel analysis reaches a sharper but still nonterminal
normal form.  In the one-loop bounded case, base change to the dual numbers
decomposes the marked resolution into type-`A` intervals, and every proper
barcode projection is nonliftable.  A single interval forces
`Ext^*(S,S)=k[alpha]/(alpha^(M+1))`, `A/AfA=k[x]/(x^2)`, and
`K_alpha=pAfA`, whose resolution has exactly one marked projective.  The
localized trace identifies the loop coefficient on that isolated return.

The exact endpoint audit shows why this does not yet contradict boundedness.
After base change, the radical inclusion is the two-endpoint map `(x,1)` and
the loop acts on the target as `diag(x,x)`.  The terminal unit therefore
intertwines the retained loop and makes its square strictly zero: it is the
generalized-Pagoda cancellation itself.  Strictifying the isolated square is
closed as a standalone route.  Any continuation must use the reverse Morita
pairing and higher-Tor coherences joining both complementary tails, or the
simultaneous nonliftability of all cuts in the multi-interval branch; see
`extension-conjecture-proof:78--80`.

## Locally finite field checkpoint

Let `k` be algebraic over a finite field and let `A` be any finite-dimensional
twisted-periodic `k`-algebra, with associated twist `phi`.  In a fixed basis
of `A`, the finitely many matrix entries of `phi` lie in a common finite
subfield `k_0` of `k`.  Hence

```text
phi in GL_dim(A)(k_0),
```

a finite group, so `phi` has finite order.  The standard outer-twist
criterion gives an untwisted positive bimodule period.  Thus the Periodicity
Conjecture holds over every field algebraic over a finite field.  The exact
proof and source audit are
[`periodicity-conjecture-proof:1`](../periodicity-conjecture-proof/CLAIMS.md)
and its [evidence note](../periodicity-conjecture-proof/notes/2026-08-07-001136-outer-twist-boundary-and-locally-finite-fields.md).

This is correct field-scope progress, but not the campaign's resolving
theorem: it is the classical finite-automorphism-group mechanism.  The
non-locally-finite Periodicity problem remained open at that checkpoint.
The separate September 8 classical campaign subsequently refuted it at
[periodicity-conjecture-proof:7](../periodicity-conjecture-proof/CLAIMS.md#7-twisted-periodicity-need-not-imply-periodicity).
That later counterexample does not change this owner's proof-only
campaign or its historical terminal conditions.

## Previous Keller route and current audited boundary

The focused Keller repair campaign strengthens but does not resolve the strong
conjecture at the split-basic arbitrary-radical scope.  The route has five
parts:

```text
1. the Chen--Li--Wang square-zero comparison supplies the initial
   `B_infinity` morphism;
2. primitive `B_infinity` twisting and the corrected semi-free dg Leavitt
   resolution carry the weak quasi-isomorphism through arbitrary radical
   multiplication;
3. the corrected resolution is the base-changed two-sided Koszul--Moore
   diagonal, with a canonical finite bar--cobar section containing every
   iterated reduced-coproduct term;
4. expanding Keller's `F^!G^*` gives the correct tensor action, but the proposed
   CKWW relative-bar/twisting comparison is only objectwise; its morphism-level
   dg naturality and the resulting derived square remain unproved;
5. a triangular algebra with the relative and absolute normalizations on
   its two diagonal blocks gives a strict two-legged `B_infinity` zigzag.
```

The canonical cone homotopy in the singular-Yoneda localization gives

```text
h_(f,1)(s alpha)=-alpha u.
```

without importing the Chen--Li--Wang cochain.  Primitive twisting by itself
does not identify the resulting map with Keller's class.  The first repair
identifies `P_mu` with the transported diagonal, constructs its finite bar
section, and gives the signed coordinate `(-1)^d w` in degree `d`.  After the
[independent repair audit](../keller-singular-hochschild-proof/notes/2026-08-31-134332-independent-audit-of-twisting-kernel-repair.md)
isolated the unsupported strict equality, the
[derived-kernel square](../keller-singular-hochschild-proof/notes/2026-08-31-135748-keller-ckww-derived-kernel-square.md)
proposed the sufficient equality in `D(L_mu^e)`.  The
[independent derived-square audit](../keller-singular-hochschild-proof/notes/2026-08-31-142544-independent-audit-of-derived-kernel-square.md)
finds its dg-natural premise unsupported.  For the final normalization,
set `Gamma=[A A;0 A]` and `S=E direct-sum k`.  Restriction from
`C_sg,R,S(Gamma)` to the two diagonal blocks gives strict `B_infinity`
quasi-isomorphisms to `C_sg,R,E(A)` and Wang's absolute complex.  The regular
off-diagonal bimodule makes both restriction legs the canonical identity on
singular Ext. These records established the split-basic arbitrary-radical
existence comparison. The September 5 dual-cobar candidate and
[independent audit with a sign correction](../keller-singular-hochschild-proof/notes/2026-09-05-145927-independent-dual-cobar-audit-and-sign-correction.md)
now establish the strong canonical-map form at `proved/agent`.

Exact evidence for the previous Keller route:

- [`keller-singular-hochschild-proof:1`](../keller-singular-hochschild-proof/CLAIMS.md)
- [`keller-singular-hochschild-proof:4`](../keller-singular-hochschild-proof/CLAIMS.md)
- [`keller-singular-hochschild-proof:6`](../keller-singular-hochschild-proof/CLAIMS.md)
- [fresh audit of the opposite-target and sink repair](../keller-singular-hochschild-proof/notes/2026-09-01-102540-fresh-audit-of-opposite-target-and-sink-repair.md)
- [twisting-kernel strong-canonicality repair](../keller-singular-hochschild-proof/notes/2026-08-31-132007-twisting-kernel-canonicality-repair.md)
- [independent audit of the twisting-kernel repair](../keller-singular-hochschild-proof/notes/2026-08-31-134332-independent-audit-of-twisting-kernel-repair.md)
- [Keller--CKWW derived kernel square](../keller-singular-hochschild-proof/notes/2026-08-31-135748-keller-ckww-derived-kernel-square.md)
- [independent audit of the derived-kernel square](../keller-singular-hochschild-proof/notes/2026-08-31-142544-independent-audit-of-derived-kernel-square.md)
- [independent strong-canonicality audit](../keller-singular-hochschild-proof/notes/2026-08-31-110320-independent-strong-canonicality-audit.md)
- [conditional proof scheme](../keller-singular-hochschild-proof/notes/2026-08-07-013800-full-proof.md)
- [primitive-twisting checkpoint](../keller-singular-hochschild-proof/notes/2026-08-07-011534-primitive-twisting-route.md)
- [audit response and status correction](../keller-singular-hochschild-proof/notes/2026-08-07-075701-audit-response-and-status-correction.md)
- [split radical-square-zero reduction and remaining arity-one gap](../keller-singular-hochschild-proof/notes/2026-08-07-082644-split-square-zero-canonicality.md)
- [split canonical action and separability boundary](../keller-singular-hochschild-proof/notes/2026-08-07-212655-split-action-and-separability-boundary.md)
- [split deformation canonicality](../keller-singular-hochschild-proof/notes/2026-08-07-213018-split-deformation-canonicality.md)
- [basis-free arbitrary-separable radical comparison](../keller-singular-hochschild-proof/notes/2026-08-07-213414-basis-free-radical-comparison.md)
- [separable triangular normalization and completed proof](../keller-singular-hochschild-proof/notes/2026-08-07-215444-separable-triangular-normalization-and-proof.md)

Inactive module-theoretic target record:

- [`self-orthogonal-tau-tilting`](../self-orthogonal-tau-tilting/LEDGER.md)

Inactive tau-Hochschild record:

- [`tau-hochschild`](../tau-hochschild/LEDGER.md)

Resolving target record:

- [`keller-singular-hochschild-proof`](../keller-singular-hochschild-proof/LEDGER.md)

## Corrections preserved for future sessions

- A nonzero higher Taylor coefficient is not an obstruction to primitive
  dg-bialgebra twisting; the earlier obstruction used the wrong group-like
  `A_infinity` Maurer--Cartan transport formula.
- The arbitrary-separable proof requires a homotopy-coherent normalization;
  a separability section is not strictly monoidal, and a split-quiver basis
  cannot simply be assumed.
- The unperturbed two-term Leavitt resolution is not treated as a dg
  resolution after deformation.
- Module sides are fixed by taking `Lambda=A^op`; no unknown same-algebra
  left/right symmetry is used.
- The first claimed arbitrary-separable Keller completion was retracted.  A
  later split-basic campaign repaired the dg resolution and weak comparison,
  but its claimed strong canonicality was independently audited and withdrawn
  on 2026-08-31.  The subsequent focused campaign repairs the explicit bar
  section and suspended-cell sign.  Its independent audit isolated the
  Keller/CKWW dg-kernel comparison; the subsequent derived-square attempt
  supplies only an objectwise candidate, not yet the required dg-natural map.
- The split radical-square-zero calculation reduces canonicality to one
  arity-one component, for which the CKWW cone homotopy gives the local
  formula.  Primitive twisting extends the weak comparison to all split basic
  algebras; the later derived-kernel attempt does not yet furnish a checked
  morphism-level transfer of Keller's class.
- The owner directed a pivot from Keller to `SτC_all` on 2026-08-07 so that
  the live proof uses module-theoretic rather than `B_infinity`/dg-singularity
  machinery.
- The `SτC_all` round strengthened the published delooping criterion from
  ordinary to relative derived delooping.  Automatic finiteness would still
  require an FDC-strength theorem, while the square-zero annihilator branch
  already contains a Strong-Nakayama witness; neither is treated as a proof.
- The tauHC route is inactive.  Its monomial support cannot simply be carried
  through lower Gröbner terms, and its direct minimal-tail induction stops at
  nonconvex-corner Ext lifting.
- The final relative-to-absolute comparison is not the false strict
  separability-section map.  It is the triangular zigzag recorded in
  `keller-singular-hochschild-proof:5`, whose two strict legs induce the
  canonical identity on singular Ext.

## Completion history and continued terminal condition

The original terminal condition was once reported met and then correctly
withdrawn after the independent audit. The September 5 dual-cobar candidate,
with its independently audited finite-stage sign correction, now identifies
the dg-natural kernel and the specified cohomology map. The strong
split-basic arbitrary-radical claim
[`keller-singular-hochschild-proof:6`](../keller-singular-hochschild-proof/CLAIMS.md)
is proved/agent.  The strong split-semisimple radical-square-zero comparison
[`keller-singular-hochschild-proof:1`](../keller-singular-hochschild-proof/CLAIMS.md)
also remains proved/agent.  The nonzero-multiplication split-nonbasic,
nonsplit separable, and broader smooth noetherian scopes remain open.

The owner has since excluded Keller from the continued terminal condition and
allowed the further conjecture to be proved under a suitable field assumption.
The automatic locally finite field Periodicity theorem
does not count as the intended resolution.  The campaign remains active for
a non-Keller proof; the September 5 owner permission allows any suitable
field scope for the selected Extension target, including finite fields.
