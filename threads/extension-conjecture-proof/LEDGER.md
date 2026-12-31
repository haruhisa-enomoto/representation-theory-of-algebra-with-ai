# Thread: the Extension Conjecture

Status: refuted by audited literature examples in characteristic zero and over F₂
Active mode: refutation target settled in the literature
Last updated: 2026-12-31T18:43:45+09:00 by Codex
Claim catalog: CLAIMS.md
Campaign contract: [CAMPAIGN.md](CAMPAIGN.md)
Active state: none

## Paper attribution — 1 October 2026

The new quantum-complete-intersection and Igusa–Todorov papers concern restricted ARC/self-Ext criteria. They do not provide a full resolution of the Extension Conjecture allocated here.

Statement and version comparisons: [arc](../homological-implications/notes/2026-10-01-230025-recent-paper-attributions.md#arc). Proofs were not audited in this update.

## Owner direction

On 2026-10-07 the owner explicitly authorized a campaign to refute the
Extension Conjecture and requested an agent-set goal. A counterexample
over any one field is sufficient, with no restriction on characteristic
or algebraic closedness. The target set on that date was an ordinary finite-dimensional
algebra A and a simple S with Ext_A^1(S,S) nonzero but Ext_A^n(S,S)=0
for all sufficiently large n. This replaces this thread's earlier
proof-oriented direction; see [the campaign contract](CAMPAIGN.md).

The earlier proof allocation belonged to the owner-authorized
[`homological-conjecture-proof-campaign`](../homological-conjecture-proof-campaign/LEDGER.md).
Its September 5 and September 16 proof mandates and Kaufman source
integration remain historical input. The new refutation campaign does
not assert completion of that broader proof umbrella.

The conjecture asserted, for every simple left A-module S,

```text
Ext_A^1(S,S) != 0
    => Ext_A^n(S,S) != 0 for infinitely many n>0.
```

The initial construction direction combines a finite loop-containing prefix
with an infinite resolution whose late projectives avoid the marked vertex,
inspired by the OpenAI seed C(q). Methods are unrestricted within the exact
target.

### Campaign mandate

- Construct one ordinary finite-dimensional algebra and simple module over
  one field violating the displayed implication, with an all-degree proof.
- A theorem for a subclass, a bounded calculation, a conditional argument,
  or an equivalent reformulation is progress rather than completion.
- Literature, scratch theory, and focused tests of intermediate lemmas are
  authorized; paper editing is not part of this campaign.
- Return on a counterexample, an owner dependency, a precise obstruction,
  or clearly diminishing expected value after credible in-scope steps.

## Conventions

- Each result states its field assumption. Older claims default to their
  recorded algebraically closed characteristic-zero scope; the expanded
  campaign permission does not broaden those claims automatically.
- `A` is a finite-dimensional basic `k`-algebra; passing to the basic algebra
  preserves the statement.
- Modules are finitely generated left modules.
- The later kernel and interval calculations use right modules explicitly.
  Passing to the opposite algebra transports them to the left-module target;
  no argument silently changes sides.
- For the simple `S_x` at a primitive idempotent `e_x`, put
  `e=1-e_x` and `Abar=A/AeA`.

## Current result

Over F₂, [fd-atlas-problem-resolution:86](../fd-atlas-problem-resolution/CLAIMS.md#86-a-loop-at-finite-global-dimension) gives a three-dimensional simple with a loop and finite projective dimension. The [audit](../fd-atlas-problem-resolution/notes/2026-12-13-081238-tang-no-loop-audit.md#field-scope-and-further-consequences) gives a cutoff of 95 and extends the example to characteristic-two fields without F₈ (`proved/agent`). Take the opposite algebra and pass to a basic representative for the left-module convention. The elementary positive-characteristic case remains separate.

[Claim 100](CLAIMS.md#100-a-loop-with-last-self-extension-in-degree-eight) gives a 387-dimensional elementary algebra over every characteristic-zero field. Its vertex-11 simple has one loop, its last nonzero self-extension occurs in degree eight, and its projective and injective dimensions are infinite. The source gives an ordinary projective resolution in all degrees. This is an external settlement under the campaign contract. [Proof audit](notes/2026-11-30-213851-tang-extension-counterexample-audit.md)

The [mechanism thread](../extension-conjecture-mechanism/LEDGER.md) identifies the six continuing projectives and proves that the marked syzygies have infinitely many indecomposable summand types. It also gives the regular-module calculation for GARC.

In characteristic p≥5 the self-extensions in Tang's presentation resume in degree 2p after the gap following degree eight. The marked syzygies have least eventual period 2p. Over every positive-characteristic field, a free central truncated-polynomial deformation with finite-global-dimension fibre gives a common eventual period for all finite modules. Ordinary ARC holds for the normal-parameter family in every characteristic, including Tang’s algebra. [Extension mechanism, Claims 7–8 and 14](../extension-conjecture-mechanism/CLAIMS.md)

### Earlier constructions and positive cases

Claim 96 excludes the quantum-exterior regular module with finitely many regular Jordan modules. The [retraction proof](notes/2026-10-07-223809-regular-quantum-packets-retain-loop-extensions.md) shows that its loop extensions persist.

Claim 97 also excludes the higher quantum family
`End_R(R direct_sum R/(y-x^r)R)`, where
`R=k<x,y>/(x^N,y²,xy-qyx)`, `r<N<=2r`, and q has infinite order.
Its [graded-Cartan proof](notes/2026-10-07-230920-power-action-quantum-modules-and-the-cartan-obstruction.md)
shows that creating a marked loop in this family necessarily introduces
a nonpolynomial inverse diagonal. This obstruction survives every
characteristic. The obstruction concerns this quantum family.

Claim 98 excludes arbitrary Morita-context pairings when the complementary
corner is the quantum-exterior algebra with q of infinite order and both
bridges are sums of nonzero regular modules and projectives. Their higher
Tor eventually vanishes, whereas a bounded loop requires infinitely many
nonzero bridge Tor groups. The
[proof](notes/2026-10-08-000430-regular-bridges-and-the-proper-quotient-obstruction.md)
also repairs Claim 23's source-dependent nonproperness argument: smoothness
and zeroth Hochschild homology replace an amplitude theorem whose central
base hypothesis was not established. The nonproperness conclusion remains
valid, now explicitly over every field for split basic algebras. Further
constructions must supply both an escaping resolution and an infinite
bridge Tor tail; changing only the pairings between these regular modules
cannot do so.

Claim 99 separates the Tor requirements from finite-prefix compatibility.
Over `R=Q<x,y>/(x³,y³,xy-2yx)`, explicit three-dimensional
modules U,V,X,Y have `dim Tor_n(U,V)=2` for every n>0, while
`Tor_n(U,X)=Tor_n(Y,V)=Tor_n(Y,X)=0`. All have infinite projective
dimension and nonperiodic resolutions. However, the
[detecting-family proof](notes/2026-10-08-012803-tor-tests-obstruct-the-quantum-packet-prefix.md)
shows that X and Y lie outside the thick subcategories generated by their
respective bridges and projectives. Thus this specific package cannot
have the finite bridge coresolutions required by Claim 24, regardless of
the marked corner or its pairings. The Tor identities remain valid but
are insufficient. Further constructions must build finite-prefix
compatibility into the choice of tails and bridges.

Kaufman's dissertation is now source-checked; see the
[integration and proof audit](notes/2026-09-16-171555-kaufman-dissertation-integration.md). Claims 92–93 establish Extension
for two-vertex standardly graded algebras with radical fourth power zero,
and every-degree recurrence for finite-dimensional algebras admitting a
homogeneous quadratic Gröbner basis. Claim 94 characterizes coherent Koszul
duals by eventual quasi-Koszul syzygies of all finite modules. Remark 3.7
also supports Claim 31's coherent-dual corollary without superseding its
stronger local agent proof.

Claim 95 is a decisive scope restriction: even a loop-generated ideal in
such a Koszul dual can fail finite presentation. The dissertation's general
loop-power doubling theorem (5.34) remains unverified here: its proof
requires detection of a higher loop power modulo commutators, which does
not follow from that power being nonzero in the algebra. The note gives
an explicit example showing why this inference fails; it does not refute
the theorem itself. None of these findings resolves the full conjecture.

The preceding checkpoint strengthens Claim 90 to allow arbitrary, possibly
noncommutative annihilator complements satisfying its split-intersection
condition. Retraction preserves the entire marked Yoneda algebra. In the
short-bridge branch with action image `E_L`, this closes zero socle overlap;
only overlap dimensions one and two remain beyond the other criteria.
Claim 91 shows that any hypothetical final return in the two-vertex,
univariate-corner case with one nonzero cyclic bridge forces eventually
constant positive complementary projective multiplicities. It proves
Extension for self-injective algebras in this class over fields algebraic
over finite fields, and for nontrivial local fiber-product complementary
corners over every field, including noncommutative factors. These are
`proved/agent`; see the [checkpoint proof](notes/2026-09-05-131623-split-annihilators-and-constant-corner-tails.md).
Nine fixed noncommutative examples passed their finite QPA checks.
The non-self-injective case is not resolved by eventual periodicity alone.

Claim 90 proves Extension for every
admissible bound-quiver algebra on `x:p->p, a:p->q, b:q->p` whose
relations include `x^2-ab`, allowing arbitrary additional admissible
relations. The proof works over every field and requires neither
faithful bridge actions nor a condition on second self-Ext. More
intrinsically, cyclic bridges with univariate marked corner and
dual-number vertex quotient suffice when `Gamma=kf+VU`. See the
[uniform proof](notes/2026-09-05-124247-nonfaithful-cyclic-bridges-and-self-tor.md).

Claim 89 gives the broader mechanism: over a commutative Tor-persistent
complementary corner, an isomorphism between the two bridge modules,
or the stated thick-subcategory inclusion, excludes an arbitrary last
self-Ext degree. No cyclicity or condition on the marked corner is
needed. The finite bridge coresolution forces self-Tor vanishing of an
infinite-projective-dimension tail. The corner hypothesis holds for
complete intersections, embedding dimension at most three, and
radical-cube-zero local factors. An additional-loop family has matching
cyclic bridges with action kernels of arbitrarily large dimension and
satisfies Extension at both vertices. Both theorems are `proved/agent`.

Claim 88 proves infinitely many
nonzero self-Ext groups when `pAp=k[x]/(x^N)`, the vertex quotient is
the dual numbers, and one nonzero bridge is both cyclic over `pAp` and
faithful for the complementary-corner action. The theorem is
`proved/agent` over every field for split basic algebras. It excludes
an arbitrary hypothetical last degree, with no assumption on second
self-Ext or cyclicity of the other bridge. Its hypotheses force two
vertices. See the [uniform proof](notes/2026-09-05-121103-faithful-cyclic-bridge-forces-infinite-returns.md).

In particular, every member of Claim 86's sharp shortened-bridge family
now satisfies the Extension Conjecture for all nilpotency indices
`N>=4`. Faithfulness is substantive for Claim 88's mechanism: an explicit
18-dimensional algebra has a nonfaithful cyclic bridge which is neither
projective nor detects every infinite projective resolution by Tor.
That algebra's marked simple is three-periodic. Claim 89 now excludes
its Tor-invisible module from having the finite bridge coresolution
required of a hypothetical final tail.

Claim 87 extends the finite-return
argument to noncyclic bridges: with `R=pAp=k[x]/(x^N)`, `N>=4`,
dual-number vertex quotient, and one-dimensional second self-Ext, third
or fourth self-Ext is nonzero if both bridges are killed by `x^(N-2)`
and the complementary radical sends them into their second loop layer.
This is `proved/agent` over every field for split basic algebras; see the
[proof](notes/2026-09-05-113511-short-bridges-with-second-layer-radical-actions.md).
The bridge-length and radical-action hypotheses remain substantive.

Claim 86 closes the terminal-degree-two
branch for univariate marked corners with cyclic bridges. More generally,
if `pAp=k[x]/(x^N)`, the vertex quotient is the dual numbers, both bridges
are cyclic over `pAp`, and second self-Ext has dimension one, then third
or fourth self-Ext is nonzero. The fourth-degree bound is sharp for every
`N>=4`. This is `proved/agent`; see the
[proof and sharp family](notes/2026-09-05-111506-cyclic-bridges-force-a-fourth-return.md).
Without Claim 88's additional faithfulness hypothesis, this remains
a finite-return theorem.

Claim 84 constructs an abstract dg
realization of the terminal-degree-two pattern with `C^0=k[t]/(t^6)`,
finite-dimensional chain spaces, and degreewise-nilpotent augmentation
ideal. This refutes the auxiliary dg no-loop proposal based only on
those properties. It does not construct an ordinary algebra with this
derived quotient. The proof must retain the actual bridge actions and
Morita pairings supplied by an ordinary finite-dimensional algebra. See
the [sixth-power construction](notes/2026-09-05-103305-sixth-power-strict-dg-realization.md).

Claim 83 excludes fourth-power-zero
loop representatives from the hypothetical terminal-degree-two branch.
It proves a homotopy-morphism obstruction by incompatible higher-product
identities, with an exact symbolic certificate. Every loop representative
in that branch must now have nilpotency index at least five. See the
[fourth-power proof](notes/2026-09-05-101920-fourth-power-obstruction-to-terminal-degree-two.md).

Claim 82 proves a sharp finite return under broader self-Ext hypotheses:
if there is one loop and it has a representative `x` with `x^3=0`, then
`Ext_A^3(S,S)!=0` or `Ext_A^4(S,S)!=0`. The theorem is `proved/agent`
over every characteristic-zero field for split basic algebras, with no
restriction on the dimension of second self-Ext. An explicit
12-dimensional algebra has a four-periodic simple with dimensions
`1,1,1,0` repeated, so degree four is necessary. See the
[proof and example](notes/2026-09-05-095910-cubic-loop-forces-third-or-fourth-self-extension.md).

The same continuation corrected an unsupported derived-balancing argument used by the previous
Euler and parity reductions. See the [correction and signed normal-form
proof](notes/2026-09-05-091800-noncentral-derived-loop-actions-and-terminal-parity.md) and Claims 71 and 78--81.

For a commutative vertex quotient `B`, the two actions of a loop on
`B tensor_A^L B` need not agree. An explicit nine-dimensional algebra has
`B=k[x]/(x^2)` and a nonzero difference on second Tor. The proof works over
every field; QPA verifies the fixed witness over `Q`, `GF(2)`, and `GF(5)`.
The witness itself satisfies the Extension Conjecture.

Consequently the old unconditional zero-Euler assertions are **unverified**,
and no longer exclude even final degrees or give the recorded universal
lower bound on total self-Ext. The perfect-derived-intersection theorem
survives. The old four-cell normal-form lemma (Claim 39) now explicitly
requires the loop null-homotopy; applications of Claims 40--49 must preserve
that hypothesis or independently establish their specified packet.

## Current theory map

### The general reduction

For a marked simple `S_p`, let `f=1-p` and `Q=A /^L AfA`. Claim 1 identifies
bounded self-Ext with perfectness of the residue over `Q`. The local algebra
`H^0(Q)=A/AfA` is nonsemisimple exactly when the marked vertex has a loop.
For a one-dimensional simple with a loop, Igusa–Liu–Paquette give infinite projective dimension. Claim 100 shows that returns to the marked projective can stop. The F₂ example shows that the infinite-pd step fails for general simples.

The negative tail of a hypothetical quotient is nonproper (Claim 23),
although each individual cohomology group is finite-dimensional. The
withdrawn proof's assumption that the whole quotient is cohomologically
finite-dimensional must not be reused. Claim 27 records the strict
corner model supplied by finite-dimensional `A`. Claim 84 proves that
its degreewise finiteness and nilpotence alone are insufficient: its
actual Morita-context multiplication and bar differential are essential
additional data.

### The finite prefix and the corner tails

In the split basic case, Claims 6 and 24 construct opposite infinite-projective-dimension tails over
`Gamma=fAf` which are Tor-independent and have finite coresolutions by the
bridge modules `pAf` and `fAp`. Claim 17 gives their signed Euler class;
it is no longer asserted to be zero. Claims 25--26 retain the two actual
prefix spectral sequences and the infinite bridge-Tor support.

Claim 88 turns these tails into a uniform contradiction for a faithful
cyclic bridge. Its complementary corner embeds into `R_m=k[x]/(x^m)`
and contains `E_m=k+x^2R_m`, so it is either `R_m` or `E_m`. In the
first case the bridge is projective and the finite prefix splits. In
the second case `0 -> Gamma -> V -> k -> 0` makes higher Tor with the
bridge detect infinite projective dimension. The appropriate opposite
tail contradicts this detection. A nonzero action kernel can defeat
both alternatives, even for an actual algebra with cyclic bridges.
Claim 89 supplies the missing use of the finite prefix when the corner
is commutative and Tor-persistent and the bridges are comparable in
the stated thick-subcategory sense. Claim 90 proves that this suffices
for equal cyclic-bridge lengths under `Gamma=kf+VU`; unequal lengths
give either a faithful action or an explicit Tor-friendly corner.

The kernel of each loop self-extension gives a second final tail. Claims
59--67 identify its last marked term and show that the canonical comparison
survives the ambient stable category and the relative corner quotient.
Its nonvanishing gives a corner extension defect or a failure of reverse
Morita-pairing surjectivity. These deductions do not require the withdrawn
Euler assertion. An arbitrary induced tail is insufficient: Claim 8
shows that its ancestry as a syzygy of the marked simple is essential.

### The repaired one-loop alternatives

Base change to `k[epsilon]/(epsilon^2)` decomposes a bounded one-loop
resolution into interval complexes (Claim 78). Every nonempty proper union
of intervals has a projection which cannot lift to the original resolution.
Claims 69--70 describe the first bridge-linear or radical-layer obstruction;
Claim 72 shows that the first cross-block alone supplies no quadratic
propagation identity.

In the single-interval case `[0,M]`, **either parity is allowed**, `M>=2`,
and the self-Ext algebra is intrinsically formal:

```text
H(RHom_A(S_p,S_p))=k[u]/(u^(M+1)),       |u|=1.
```

Put `d=M-1`. The corrected Koszul-dual cohomology is

```text
H(Q)=k<x,eta>/(x^2, eta x-(-1)^d x eta),
|x|=0,       |eta|=-d.
```

For odd `M` this recovers the untwisted Pagoda cohomology. For even `M`
the negative generator anticommutes with the loop. The isolated correction
block and endpoint comparison have the matching sign (Claims 79--80).
Neither sign is a contradiction.

The earliest restored branch is `M=2`, namely `k[u]/(u^3)`. Its
`H^(-1)(Q)=B eta` is a nonzero sign-twisted kernel of the forward map
`pAf tensor_Gamma fAp -> pAp`. Thus it lies outside the earlier
injective-forward-pairing analysis. An abstract model is the completed
free dg algebra on `x` in degree zero and `y` in degree minus one, with
`d(y)=x^2`; `eta=xy-yx` and `d(y^2)=x eta+eta x`. Its degree-zero element
`x` is not strictly nilpotent, so it does not supply the required Artinian
realization.

Claims 82--83 exclude this `M=2` branch whenever the nonzero loop direction
has a fourth-power-zero representative. The unresolved realization must
have nilpotency index at least five for every representative. The
fourth-power proof uses higher-product compatibility through a finite
prefix of the truncated-polynomial model. It does not restore the
withdrawn Euler or parity claims.

Claim 84 realizes this same abstract dg pattern with a strictly
sixth-power-zero loop. Hence the smallest strict nilpotency index among
abstract models is either five or six. Determining which does not resolve
ordinary finite-dimensional realization; nilpotency restrictions alone
cannot exclude the branch.

Under the weaker hypothesis that second self-Ext has dimension one and
third self-Ext vanishes, Claim 85 still gives a useful cyclic-bridge normal
form for `N>=4`: `U=R_(N-2)a`, `V=bR_(N-2)`, `ab=x^2`, with a common
action quotient `Gamma->E=k+x^2R_(N-2)` and central reverse-pairing image.
Claim 86 uses minimal projective covers in this actual Morita context to
force fourth self-Ext. No replacement of higher `Tor^Gamma` by `Tor^E`
is needed or justified. Thus an ordinary terminal-degree-two realization,
including one quasi-isomorphic to Claim 84's dg model, must have a
nonunivariate marked corner or a noncyclic bridge.

For a univariate marked corner, Claim 87 further excludes arbitrary
bridges satisfying `x^(N-2)U=0=Vx^(N-2)` and
`U rad(Gamma) subset x^2U`, `rad(Gamma)V subset Vx^2`. The quadratic
relation count isolates one mutually connected pair of components;
the minimal-resolution argument tolerates other components, including
ones killed by `x`. A remaining terminal-degree-two realization must
therefore have a bridge summand of length `N-1` or `N`, or a complementary
radical action with image outside the second loop layer. These are
unresolved alternatives, not consequences ruled out by the normal form.

### Established positive mechanisms

- Split annihilator complements preserve the return-generated core's
  marked Yoneda algebra (Claim 90), without commutativity.
- Constant tails prove the two-vertex cyclic-bridge case for
  self-injective algebras over fields algebraic over finite fields,
  and for nontrivial local fiber-product complementary corners over
  every field (Claim 91).

- Cyclic bridges with `Gamma=kf+VU`, univariate marked corner, and
  dual-number quotient force infinitely many returns without
  faithfulness (Claim 90).
- Comparable bridges over a Tor-persistent commutative complementary
  corner force infinite recurrence, without a restriction on the
  marked corner or on cyclicity (Claim 89).
- A faithful cyclic bridge over a univariate marked corner with
  dual-number vertex quotient forces infinitely many returns, with
  unrestricted second self-Ext and arbitrary loop nilpotency (Claim 88).
- Strict square-zero loop representatives and moving annihilator chains
  force all-degree recurrence (Claims 3 and 50).
- A cubic-zero representative at a one-loop vertex forces a third or
  fourth self-extension (Claim 82); this is a finite return theorem.
- Cyclic bridges over a univariate marked corner, with dual-number vertex
  quotient and one-dimensional second self-Ext, force a third or fourth
  return (Claim 86), without a bound on loop nilpotency.
- The same finite-return bound holds for noncyclic short bridges with
  complementary radical actions in the second loop layer (Claim 87).
- Pure-power minimal relations and the special-biserial scope are covered
  by the source-checked propagation theorems (Claim 12).
- Faithful block-matrix square packets and away-supported correction
  towers force all-degree recurrence (Claims 56--57).
- Coherent Koszul duals give the recorded all-degree theorem (Claim 31).
- Two-vertex standardly graded algebras with radical fourth power zero
  satisfy Extension (Claim 92); quadratic Gröbner bases give every-degree
  recurrence without a vertex bound (Claim 93).
- The relation count `dim Ext^2(S,S) > (dim Ext^1(S,S))^2/4` survives
  independently (Claim 5).

The recorded 12-dimensional periodic example (Claim 77) remains a useful
test: its degree-four return is a new Yoneda-category generator. Matching
mixed Ext supports or composing available binary classes does not force
that return.

## Restricted questions

The characteristic-zero construction has seven vertices and last self-extension in degree eight. Positive-characteristic fields, the two-vertex restrictions below and the specific terminal-degree-two models are separate questions.

- Extend the arbitrary-last-degree argument to complementary generators
  outside `VU`. Claim 90 closes the case `Gamma=kf+VU`; Claim 89
  handles additional generators when the corner is commutative and
  Tor-persistent and the bridges are comparable. General additional
  generators can introduce noncommutativity, larger embedding
  dimension, and differing bridge actions. Neither general
  Tor-persistence nor bridge comparability has been established. In the
  two-vertex short-bridge branch with action image `E_L`, the new proof
  further gives `Gamma=(kf+VU)+ker(rho)`, with
  `(VU)ker(rho)=ker(rho)(VU)=0` and `(VU) intersect ker(rho)` a
  socle space of dimension at most two. Claim 90 now closes zero
  intersection. The remaining nonzero intersections must also permit
  the constant tails of Claim 91. The alternative image `R_L` remains
  open beyond the established criteria.
- Exclude the exact sign-twisted `M=2` realization, retaining the nonzero
  kernel of the forward Morita pairing and loop nilpotency index at least
  five. Claim 86 leaves only a nonunivariate marked corner or a noncyclic
  bridge. Distinguish the actual associative Morita context from Claim 84's
  abstract strict dg realization. Chain dimensions, perfect residue, and
  degreewise nilpotence alone cannot make this distinction. Do not assume
  the forward pairing is injective or discard one of the two loop actions.
- In the univariate noncyclic case, address long bridge summands or
  complementary radical actions outside the second loop layer. Claim 87
  excludes the case where neither phenomenon occurs; it does not show
  either phenomenon is impossible.
- For longer single intervals, use the actual finite-dimensional corner
  model and its bridge multiplication. The signed Koszul-dual normal form
  alone is consistent in both parities.
- In the multi-interval branch, use simultaneous nonliftability of all
  proper cuts. A first radical commutator has no formal quadratic identity.
- In the Koszul branch, investigate whether the hypothetical finite-return
  condition `eEe` finite-dimensional forces the finite-type loop-power
  resolutions needed by Claim 31. Claim 95 rules out the corresponding
  assertion without that extra condition. Theorem 5.18 translates it to
  eventual weakly Koszul syzygies of specific kernels; neither this finiteness
  nor the general doubling argument is established. See the
  [dissertation integration](notes/2026-09-16-171555-kaufman-dissertation-integration.md) for the precise obstruction.
  This is a possible route for the Koszul class, not a general reduction
  from arbitrary finite-dimensional algebras.

## Durable claims and evidence

The [split-annihilator manifest](../../results/extension-conjecture-proof/split-annihilator-corners.md)
records the nine noncommutative presentations, finite checks, and local
output `data/extension-conjecture-proof/split-annihilator-corners.json`.

Exact current statements are in [CLAIMS.md](CLAIMS.md). Detailed earlier
arguments remain in their dated notes and Git. The
[noncentral-loop computation manifest](../../results/extension-conjecture-proof/noncentral-derived-loop-actions.md)
records the command, field scope, engine version, and local data file.
The [cubic-loop example manifest](../../results/extension-conjecture-proof/cubic-loop-fourth-return.md)
records the fixed sharpness example and its exact verification.
The [fourth-power certificate](../../results/extension-conjecture-proof/fourth-power-ainfinity-obstruction.md)
records the symbolic higher-product identities and their reproduction.
The [cyclic-bridge sharpness manifest](../../results/extension-conjecture-proof/cyclic-bridge-fourth-return.md)
records the fixed examples at nilpotency indices four, five, and six.
The [noncyclic-bridge manifest](../../results/extension-conjecture-proof/noncyclic-short-bridge-return.md)
checks two examples in Claim 87's enlarged scope over three fields.
The [faithfulness-boundary manifest](../../results/extension-conjecture-proof/faithful-cyclic-bridge-boundary.md)
checks the 18-dimensional algebra and an exact periodic Tor certificate
over three fields.
The [nonfaithful-class manifest](../../results/extension-conjecture-proof/nonfaithful-cyclic-bridge-classes.md)
checks the cyclic length cases and an additional-loop family over three
fields; its finite checks are separate from the uniform proofs.

The independent [Claude campaign](../homological-conjecture-proof-campaign-claude/LEDGER.md)
has additional syzygy-cycle and splitting criteria; its general Omega-finite
target remains open. Its earlier numerical exclusion using this thread's
former Claim 71 is also affected by the correction.
