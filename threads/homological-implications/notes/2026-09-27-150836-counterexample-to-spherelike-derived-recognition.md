# A counterexample to spherelike recognition of gentle derived categories

Date: 2026-09-27T15:08:36+09:00
Agent: /root, preserving the construction and proof of /root/homological_candidates

Evidence: proved/agent; conjecture refuted. No independent mathematical audit,
lead proof recheck or owner check was performed. The author ran the fixed
F_2 certificate successfully. The mathematical body below is preserved verbatim.

Constructing author: `/root/homological_candidates`, 2026-09-27.
This is an original constructing-agent argument. It has not been independently
audited or owner-checked. The finite certificate accompanies the argument; it
does not replace the categorical proof below.

## Target and field

Hochenegger--Kalck--Ploog1502.06838v4, `spherelike-rt.tex:222–240`, conjecture:
connected finite-dimensional gentle algebras are derived equivalent if and only
if their Euler forms are equivalent and their sets of d-spherelike objects admit
Serre-equivariant bijections for every integer d.

We take k to be the algebraic closure of F_2. It is countable and algebraically
closed, as required by the source's standing convention. All objects below are
considered up to isomorphism. The witness also treats the literal interpretation
that includes disconnected 0-spherelike objects, even though the source says at
lines164–170 that it is interested only in nilpotent spherelike objects.

The conclusion concerns precisely the printed invariant: the bijections commute
with the Serre functors. Compatibility with the shift functors or morphisms
between distinct objects is not asserted or required by that conjecture.

## The algebras

Both algebras have vertices1,…,10. To specify a zero triple (a,b,c), insert a
separately named arrow a→b and a separately named arrow b→c, and impose that their
composite is zero. Arrows in different triples are distinct, even if their
endpoints coincide. In addition insert one arrow7→8, with no additional relation.

The common zero triples are

    (1,2,5), (1,6,5), (7,6,2).

For A_0 append

    (4,8,9), (9,10,3), (10,3,4),

and for A_1 append

    (8,9,4), (3,9,10), (3,4,10).

These are connected gentle algebras. They are the two opposite-Arf algebras
Lambda_0 and Lambda_1 in the final example of Amiot--Plamondon--Schroll
1904.02555v3, source2340–2523; the presentation and certificate make the witness
independent of reconstructing the source's picture.

There is no overlap between two zero relations: each arrow occurs in exactly
one of the six zero paths. The usual simple-module resolutions for a quadratic
monomial algebra therefore have terms only in degrees0,1,2: for a vertex i the
first term is indexed by arrows leaving i and the second by the displayed zero
paths starting at i. The maps in degree2 are injective because the second arrow
of a zero relation starts no zero relation. At least one relation occurs. Thus
both global dimensions are exactly2, over every field. Counting nonzero paths
gives dimensions36 and33, respectively. The attached QPA certificate constructs
the quotients over F_2 and computes these data exactly. The path-basis and
resolution argument extends the statements to k.

## Euler forms

Let E_i be the matrix of the Euler form in the basis of right simple modules.
Its entries are

    E_i(a,b) = delta(a,b) − #(arrows a→b) + #(zero paths a→*→b).

This follows from the preceding length-two projective resolutions. Equivalently,
E_i=C_i^(-1), where C_i has rows the dimension vectors of the indecomposable
right projectives. The same argument with transposes treats left modules.

Define an integral map U on the standard basis e1,…,e10 by fixing
e1,e2,e5,e6,e7 and setting

    U(e3)  = e4 − e10,
    U(e4)  = e10,
    U(e8)  = e3 + e4 + e8 + e10,
    U(e9)  = −e3 − 2e4 + e9,
    U(e10) = e3 + e4.

Direct integer multiplication gives det(U)=1 and U^t E_0 U=E_1. The certificate
records the full matrices and checks this equality. Hence the integral Euler
forms are equivalent.

## The surface data and non-equivalence

Use the marked ribbon surface and line field of the gentle derived-category
model. Each algebra has genus2, one boundary component, seven marked points,
and no punctures. Boundary winding is −6. A geometric symplectic basis has
winding pairs

    A_0: (0,−2), (0,0),
    A_1: (0,0),  (0,0).

These are data for the OPS surface, whose seven marked points must be
distinguished from the one marked point in the surface-cut presentation in
APS's final section. They are computed directly from the displayed algebras,
not inferred by identifying those two marking conventions.

For reproducibility the combinatorial map uses half-edges1,…,20, with pairing
(1 2)(3 4)…(19 20). The ordering permutations in image-list notation are

    rho_0 = [3,11,1,9,7,14,15,8,2,13,4,10,12,16,19,17,20,18,5,6],
    rho_1 = [3,11,1,9,18,8,20,6,2,13,4,10,12,15,17,16,19,7,14,5].

The marked half-edges are respectively

    [3,9,10,15,6,8,18],
    [3,9,10,19,20,8,16].

There are seven vertex cycles, ten edges, and one face, hence genus2. Each of
the seven marks belongs to that boundary. Symplectic pairs of curve words
(successive half-edge incidences) are

    A_0: ([6,5,19,20], [16,15,19,20]),
         ([11,12,10,9], [4,3,1,2]);
    A_1: ([19,20,18,17], [17,18,7,8,6,5,20,19]),
         ([11,12,10,9], [4,3,1,2]).

The certificate supplies the boundary curve and evaluates winding numbers by
QPA's surface routines. QPA returns the opposite boundary orientation, with
winding+6; the certificate records that raw word and its reversal, whose
winding−6 agrees with the APS convention in which the surface lies on the
right. These are integer ribbon calculations, independent of
the coefficient field. The OPS/APS construction identifies this ribbon data
with the line field of the derived category.

All basis winding numbers are even, so the line fields are orientable. Since
the boundary winding is2 modulo4, their Arf invariants are defined and equal to

    sum_j (w(a_j)/2+1)(w(b_j)/2+1) modulo2.

The values are1 and0. By the complete derived classification in
Amiot--Plamondon--Schroll1904.02555v3 (main theorem and Section7), A_0 and A_1
are not derived equivalent. Thus it remains to prove that the Serre sets in
the conjecture are nevertheless isomorphic.

## A surface lemma for the Serre sets

Let A be either algebra. Write D=D^b(mod A) and S for its Serre functor. We prove:

* for each odd d, the set of d-spherelike objects is a disjoint union of
  countably infinitely many free S-orbits;
* for each nonzero even d it is empty;
* the set of nilpotent 0-spherelike objects is empty;
* if disconnected 0-spherelike objects are included, their set is a disjoint
  union of countably infinitely many free S-orbits.

These statements depend only on the common surface type and orientability,
not on the Arf invariant.

### 1. Which indecomposables can be spherelike

We use the OPS classification by graded finite arcs and graded closed curves
with indecomposable local systems; finite global dimension means there are no
infinite-string objects to consider. Its morphism/intersection theorem describes
a basis of all graded morphisms.

For a string object on a finite arc gamma in minimal position, the total
self-Hom dimension is

    1 + 2 i(gamma) + epsilon(gamma),

where i counts transverse interior self-intersections and epsilon is1 if the
two endpoints are the same marked point and0 otherwise. Here the identity is
the full-overlap graph map, each transverse self-intersection gives two ordered
branch intersections and thus two additional basis maps, and coincident
endpoints give one additional boundary map. The morphism/intersection theorem
has no band-type exceptional missing maps in the string case. This also
explains the formula by a small parallel perturbation of gamma.

Consequently a spherelike string is exactly an embedded based arc, and an
exceptional string is exactly an embedded arc with distinct endpoints.

For completeness the parity and range of the extra map's degree can be read
directly from the grading definitions. Orient a based arc gamma, let p and q
be its first and last crossings with the dual dissection, and let f be a
grading. The open winding is f(q)−f(p). The boundary map has degree either this
integer or its negative, according to the order of the two endpoint germs.
If gamma° is the smoothed closed curve, the closing formula is

    w_eta(gamma°) = f(q) − f(p) + epsilon,

with epsilon∈{1,−1}. Thus there is sigma∈{1,−1}, fixed by the endpoint order,
such that the extra map has degree

    d_eta(gamma) = sigma (w_eta(gamma°) − epsilon).             (1)

This sign-independent formulation is sufficient and avoids choosing different
orientation conventions for boundary morphisms. It follows from APS
1904.02555v3, source930–963 (closing formula),1080–1124 (grading differences,
boundary morphisms, and shift convention). Since eta is orientable, closed
winding is even, so d_eta(gamma) is odd.

Every band object is tau-invariant, hence S(X)=X[1]. Serre duality therefore
forces any spherelike band to have degree1: degree0 endomorphisms have duals in
degree1, so a two-dimensional total self-Hom cannot have its second summand in
any other degree. This uses only tau-invariance, not a classification of which
bands are spherical. It proves the required exclusion of all even degrees for
indecomposable spherelike objects.

### 2. Every odd degree occurs on a non-boundary-parallel embedded based arc

Fix an embedded nonseparating based arc gamma at one marked point, and extend
the homology class of its smoothing to a geometric symplectic basis
(a1,b1,a2,b2), with a1=gamma°. Fix any odd integer d. In (1), epsilon and sigma
are fixed endpoint-order signs. Set t=epsilon+sigma d, an even integer.

The set of homotopy classes of line fields is an H^1(surface,Z)-torsor. We may
therefore choose a line field theta whose winding values on this symplectic
basis are

    (t,0), (0,2r).

The boundary value is necessarily−6 (the unique boundary is null-homologous,
and the Poincare--Hopf formula fixes this value). Choose the parity of r so that

    (t/2+1) + (r+1) = Arf(eta) modulo2.

Then theta is orientable and has the same boundary winding and Arf invariant
as eta. The mapping-class classification of line fields in genus≥2
(Lekili--Polishchuk1801.06370v5, Theorem `lineorbit`, or its restatement in APS)
gives an orientation-preserving diffeomorphism fixing the boundary pointwise
which identifies their homotopy classes. Transport gamma by that diffeomorphism
in the appropriate direction. Its degree with respect to eta is d by (1).
It remains embedded and nonseparating. Hence its string object X_d is
d-spherelike and its arc is not boundary-parallel.

Only the torsor property and the classification are used here. In particular,
no transitivity assertion about curves of fixed winding is assumed.

### 3. The Serre action has no finite orbits

For bands S is the shift[1]. A nonzero bounded complex is never isomorphic to
a nonzero shift of itself, so band orbits are free.

For strings, OPS identifies tau with boundary rotation of both endpoints, up
to choosing the inverse rotation convention. Since S=tau[1], S has the same
action on the ungraded arcs. After seven rotations, this action is a boundary
Dehn twist (or its inverse). A non-boundary-parallel arc has no periodic orbit
under a nonzero power of this twist. One elementary justification is to join
its endpoints by a boundary path and use the resulting element of the free
fundamental group: a twist conjugates it by the boundary element. The
centralizer of a nontrivial boundary element is its cyclic subgroup; being in
this subgroup would make the original embedded arc boundary-parallel. This
also treats unordered endpoints by taking a further square if necessary.

For boundary-parallel strings, the boundary has AG pair(7,13), since the number
of laminates incident with its only boundary is20 and13=20−7. The graded
boundary rotation gives

    tau^7 X = X[6],        S^7 X = X[13].

This is the standard AG translation formula tau^n X=X[m−n], also obtained by
following the endpoint gradings once around the boundary. It applies throughout
the boundary component, not just to its mouth: the rotation follows the same
boundary and the added grading is independent of the boundary-parallel arc's
length. Hence these objects have no finite S-orbits either.

Thus every indecomposable relevant here has a free S-orbit. A finite direct sum
cannot be S-periodic: any period would permute its finitely many indecomposable
summands and a power would fix one of them.

### 4. Counting the orbits

Because k is countable and A is finite-dimensional, finite matrices over k
give only countably many bounded complexes of finite-dimensional modules.
Consequently D has a countable skeleton.

For every odd d, use X_d from step2. Its shifts X_d[n], n∈Z, lie in distinct
S-orbits: an equality S^r X_d[n]=X_d[m] with r≠0 would make its non-boundary arc
periodic under a boundary twist, while r=0 forces n=m. Therefore the orbit set
is infinite as well as countable. Combined with step3, the d-spherelike set is
a countable union of free infinite cyclic orbits.

For the literal interpretation at d=0, a decomposable object with total
self-Hom dimension2 must be E⊕F, where E,F are exceptional and all graded Homs
between them vanish in both directions. Choose two disjoint embedded arcs
with disjoint endpoint sets, one non-boundary-parallel and the other a short
boundary arc. There are seven marked points, so this can be done on our
surface. The intersection theorem gives the required exceptional orthogonal
pair. Its simultaneous shifts give infinitely many distinct S-orbits, because
a period up to shift would, after a power, fix the non-boundary arc. Again the
whole set is countable and all its orbits are free. No other decomposable case
is possible, since every indecomposable summand contributes an identity.

This proves the stated surface lemma under both readings of degree zero.

## Completion of the counterexample

For each odd d, choose enumerations of the free Serre orbits for A_0 and A_1,
match the enumerated orbits, and choose one representative on each side.
Send S_0^n X to S_1^n Y for every n∈Z. Freeness makes this a well-defined
Serre-equivariant bijection. Use the empty bijection in every even degree for
the nilpotent interpretation; for the literal interpretation use the same
orbit construction in degree zero.

Thus the pair satisfies both conditions in the conjecture's item(2), while its
different Arf invariants rule out item(1). This refutes the printed HKP
conjecture over the permitted algebraically closed field k=overline(F_2).

## Primary-source dependencies

* HKP1502.06838v4, `spherelike-rt.tex:109,154–170,222–240`: field, definition,
  nilpotent convention, and exact conjecture.
* OPS1801.09659v7, `draft_arXiv_version.tex`: finite string/band classification
  in Section2; morphism/intersection theorem1836–1857; boundary rotation and
  tau-invariant bands3155–3223; graded statement3276ff; surface AG pair3340ff.
* APS1904.02555v3: main derived-classification theorem276–280; H^1 torsor and
  orientability468–485; closing formula930–963; grading and morphisms1080–1124;
  quadratic form and Arf1620–1641; explicit surface-cut examples2340–2523.
* LP1801.06370v5, `arxiv-source.tex`: line-field torsor and winding discussion
  Section1; orientability467–480; classification theorem641ff, especially
  genus≥2 case. The diffeomorphisms fix the boundary pointwise.
* Guo--Zhang1904.04599v2, source805–843: AG translation convention
  tau^n X=X[m−n], agreeing with the endpoint-rotation computation.

The lead's separate source screening is in
`../root/hkp-source-screen.md`. No existing exact resolution was found; the
provider coverage and target-identity limitations are recorded there.


## Source eligibility and later-literature screening

The source screening mentioned above is reproduced here. Its citation snapshots
are preserved under the data paths below.

Date: 2026-09-27
Agent: /root
This is source screening only; no constructing-agent proof was rechecked.

Target: Hochenegger–Kalck–Ploog, Spherical subcategories in representation
theory, arXiv:1502.06838v4, formal unnumbered Conjecture at
`references/items/arxiv/1502.06838v4/source/spherelike-rt.tex:222–240`.
It asks whether connected finite-dimensional gentle algebras are derived
equivalent exactly when their Euler forms agree up to equivalence and their
d-spherelike objects have Serre-equivariant bijections for every d.
Official arXiv current version is v4, 27 June 2018. The article was published
in Math. Z.291 (2019), 113–147, DOI10.1007/s00209-018-2075-4. Publisher
preview gives only the abstract; no separate journal full-text reading is
claimed. The author's institutional preprint at
https://ricerca.sns.it/retrieve/e3aacdfe-549f-4c98-e053-3705fe0acb7e/1502.06838.pdf
also retains the formal conjecture on p.6.

Internal allocation screening was done in the tenth handoff; no prior exact
closure or ownership was identified. Prior results that use spherelike
objects do not themselves settle this recognition statement.

Forward metadata remains in tenth-campaign/homological scratch:
`data/homological-implications/hkp-spherelike-counterexample/citations-initial.json` correctly resolves Semantic Scholar's target
e3a405188df76bbc46d82e4dc082b3f725fd9fb2 and retrieves12/12; its OpenAlex
target is WRONG (Rigid divisors on surfaces) and that part must be ignored.
`data/homological-implications/hkp-spherelike-counterexample/citations-openalex-corrected.json` uses the repaired DOI query and correctly
resolves OpenAlex W1511658005, retrieving6/6. Complete pagination is not
complete scholarly coverage.

Primary sources screened this turn:

- Guo–Zhang, Exceptional cycles for perfect complexes over gentle algebras,
  arXiv:1904.04599v2 (current16November2019), source fetched. Its
  introduction and main statements classify exceptional cycles, including
  spherical objects, which additionally satisfy the Calabi–Yau condition.
  The general spherelike Euler-form recognition conjecture is not settled
  by the displayed main results. HKP2 is cited at TeX133 and1535.
- Guo–Zhang, Exceptional Cycles in the Bounded Derived Categories of Quivers,
  Acta Math. Sin.36(2020),207–223, DOI10.1007/s10114-020-9094-x. Publisher
  abstract explicitly restricts to finite acyclic path algebras. This is
  narrower than the HKP target. Abstract-only screening.
- Hochenegger–Meachan, Frobenius and spherical codomains and neighbourhoods,
  arXiv:2001.04774v2 (current7July2020, same content as published), source
  fetched. Read introduction and target-reference passages. It generalizes
  spherical-subcategory constructions to functors; its comparison section
  corrects some geometric blowup assertions from the earlier AG article,
  not the gentle recognition conjecture. No matching resolution found.

Remaining graph records concern higher gentle algebras, fabric idempotents,
formality, rigid divisors, the earlier spherical-subcategory AG article,
or the target's own publication. They were screened bibliographically,
not all in full text. Targeted searches for spherelike/Euler/conjecture,
spherelike/Arf and the exact title with counterexample found the original
target but no exact later resolution. This supports provisional eligibility,
not a certification of openness or publication priority.

## Finite evidence and reproduction

The author-run [certificate manifest](../../../results/homological-implications/hkp-spherelike-counterexample.md)
records the two F_2 quotients, dimensions, global dimensions, ribbon data,
integer Euler congruence, orientation normalization and output hashes.
The program is [the fixed-instance verifier](../../../experiments/homological-implications/verify_hkp_spherelike_counterexample.py).
The proof above supplies the passage to the algebraic closure and the
categorical orbit assertions; those are not conclusions of a finite census.

Regenerate the finite certificate from the repository root:

```sh
uv run python experiments/homological-implications/verify_hkp_spherelike_counterexample.py
```

## Canonical implications

Claim197 records the counterexample and completes the eleventh owner-renewed
resolution campaign. The conjecture is excluded from future target selection.
This does not assert an equivalence respecting shifts or morphisms between
distinct objects, which is stronger than the printed Serre-equivariant-set
condition. No manuscript was edited.
