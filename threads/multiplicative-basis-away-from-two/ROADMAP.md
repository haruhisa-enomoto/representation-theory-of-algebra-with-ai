# Roadmap: the characteristic-not-two multiplicative-basis proof

Date: 2026-08-28T19:12:30+09:00
Agent: codex
Status: multiplicative-basis and mesh-standardness mathematics complete; mesh proof not yet integrated into manuscript

## 1. Target and governing principle

Let `k` be algebraically closed with `char(k)≠2`, let `A` be a basic connected
finite-dimensional representation-finite `k`-algebra, and let `P=ray(A)`.
The target is one human-readable proof that the identities and one
representative of every nonzero ray form a normed multiplicative basis, that
this basis cuts out every radical power, and that its basis map is an
isomorphism `kP≅A`.  Matrix-unit amplification then treats the stated split
Morita scope.

The successful proof in `normalization-form-refactor` fixes the global route.
The present campaign migrates that proof, replaces its nonbaseline literature
and Lean inputs, simplifies technical packages where this genuinely helps,
and audits the resulting dependency closure.  It does not seek a second
global normalization theory.

## 2. Logical proof spine

The final proof has the following dependency order.

1. **Local ray structure.**  Primitive corners are truncated polynomial
   rings; endpoint-generated subbimodules form chains; every nonzero Hom layer
   is controlled at an endpoint; leading ray multiplication is associative
   and cancellative in nonzero contexts.
2. **Finite-type obstruction interface.**  An explicit thin source with a
   natural Hom retraction transfers infinite representation type.  The source
   is certified by an orbit-dimension calculation, a nonpositive integral
   dimension vector, or an explicit one-parameter family.
3. **Zero detection.**  Individual singular binary products can be made
   literally zero; long critical singular paths and overlapping singular
   pairs force explicit representation-infinite sources; hence all singular
   pairs can be killed simultaneously.
4. **Deep contours and quotient induction.**  A zero-detecting lift makes deep
   contour sides scalar by endpoint-socle one-dimensionality.  Zero detection
   also makes ray quotients agree with algebra quotients, supplying the mild
   minimal-counterexample induction used below.
5. **Mildness and decisive quotients.**  A finite mild ray category has no
   infinite extendable zigzag.  In a suitable proper quotient, endpoint
   factorization reduces each nondeep essential contour to one of three
   shapes: a bridge, an order-two fold, or a four-object diamond.
6. **Three-shape completion and compatibility.**  The human argument proves
   the completeness of the three shapes and reduces all unbounded path and
   overlap questions to explicit finite configurations.  One public verifier
   checks the remaining diamond, supplementary-arrow, long-path, pair-overlap,
   and third-diamond assertions.
7. **Simultaneous normalization.**  Changes within the same arrow rays correct
   bridges, folds, and diamonds and preserve every path already made zero.
   The compatibility argument makes the changes simultaneous.  The only
   characteristic restriction is the triangular square-root calculation at a
   fold, where `2` must be invertible.
8. **Contour-scalar exactness.**  Every abelian-valued contour function is an
   arrow coboundary.  Apply this to the residual `k×`-valued scalar function
   and rescale arrows.
9. **Basis and ray linearization.**  The chosen nonzero ray representatives and
   identities multiply by the ray table.  Endpoint chains give linear
   independence and spanning; path length gives every radical layer; the
   ray-basis map is therefore an algebra isomorphism `kP≅A`.
10. **Split Morita transport.**  Decorate rectangular matrix units by the
    basic normed basis.  Matrix multiplication preserves the normed rule and
    radical powers amplify entrywise.  Direct products handle disconnected
    algebras.

## 3. Replacement matrix

The coordinates in the first column refer to the completed
`normalization-form-refactor` claim catalog.  The active replacements use the
consolidated Claims 1--11 of this thread.

| Prior load-bearing package | Opaque or external part | Active replacement | Verdict |
|---|---|---|---|
| Claim 3: zero detection and deep scalarity | Lean terminal theorem for simultaneous zero detection | Claims 1--4 | Human attachment audit passed; no load-bearing computation is needed |
| Claim 4: three coarse endpoint forms | Lean endpoint-reduction theorem | Claim 6 | Human decisive-quotient reduction plus exact bounded certificates passed |
| Claim 6: no closed alternating ray chains | Formal theorem | Claim 5 | Replaced by the exact weaker statement: extendable crowns and extendable zigzags |
| Claim 8: contour exactness | Formal unit-group instance plus human coefficient extension | Claim 7 | Human source-rooted and target-rooted segment proof and independent audit passed |
| Claims 11--12: order-two fold block | BGRS-style local structure and repeated-port calculation | Claims 1 and 6 | Coefficient-two formula, seam relations, nilpotence, and zero preservation passed |
| Claim 13: endpoint ports | Jans endpoint ideal-chain theorem | Claim 1 | Direct endpoint-uniserial proof and attachment audit passed |
| Claim 27: fold/bridge/diamond selector | Bongartz--Gabriel fold input and finite compatibility checks | Claim 6 | Human simultaneous normalization and the public finite verifier passed independent audit |
| Claim 28: normed basis and `kP≅A` | No external theorem; short assembly | Claims 8--10 | Scalar, radical-layer, ray-linearization, and matrix assembly passed |

No BGRS multiplicative-basis or standardness theorem is an input.  BGRS
Sections 4.1--4.5 remain a historical map for the singular-path argument;
their diagram claims must be supplied by the active human or certified finite
proof.

## 4. Canonical consolidation

`CLAIMS.md` is now the final paper-scale prerequisite catalog.  Its ten
claims retain the strongest reusable packages in logical order.  The former
77 discovery entries, alternative endpoint-unit route, gauge experiments,
directed special case, and proof-internal contour lemmas remain in historical
notes and Git rather than as canonical claim coordinates.

## 5. Simplification and computer-assisted boundary

The zero-detection and nondeep-normalization replacements have passed their
attachment audits.  Bongartz's decisive-quotient factor organization was
retained, while the manuscript gives its own fold, bridge, four-object
diamond, and compatibility proofs.

The human proof reduces all computation to residual four-object diamond,
supplementary-arrow, long-path, pair-overlap, and third-diamond checks.  The
single program
`finite_diamond_certificate.py`
is included with the article source and uses only the Python standard library.
It enumerates normal paths by finite word reduction, recognizes the simply
laced Dynkin graphs directly, checks only coefficient equations of the forms
`x=y`, `x=0`, and `x=1`, and performs integer dimension counts.  It contains no
coefficient field or field-dependent linear algebra.  The reduction from
arbitrary contours to these finite configurations remains a human proof.

If the encoding merely reproduces the existing endpoint arguments, retain a
compressed human proof instead.  Computation is accepted only when its human
reduction, certificate format, complete output, and checker are recorded and
the resulting exposition is materially shorter.

## 6. Paper order

1. Statement of the theorem, scope, and comparison with BGRS.
2. Ray categories, normed presentations, and the textbook AR baseline.
3. Primitive corners, endpoint chains, and finite-type obstruction sources.
4. Singular paths and a zero-detecting presentation.
5. Deep contours, ray quotients, and mild induction.
6. Nondeep contours: folds, bridges, and four-object diamonds.
7. The simultaneous zero-preserving selector in characteristic not two.
8. Exactness of contour scalars.
9. The normed multiplicative basis, radical layers, and ray linearization.
10. Matrix-unit amplification and disconnected algebras.
11. Mesh standardness: radical layers, finite layered mesh lifts, projective
    ray grades, and finite Auslander realization.
12. Appendix: the public finite verifier and the exact map from computed
    assertions to its result lines.

The paper may state the main theorem and explain the obstruction picture
before presenting this dependency order, but its proofs must respect the
logical spine in Section 2.

## 7. Later formalization order

No new formalization is authorized in this campaign.  The readiness order is:

1. conventions, path orientation, rays, contours, and presentation lifts;
2. primitive-corner and endpoint-chain interfaces;
3. thin-source Hom retractions and certificate structures;
4. singular pairs, critical paths, and simultaneous zero detection;
5. deep contours and quotient induction;
6. fold, bridge, and four-object diamond structures;
7. the literal zero-preserving selector;
8. contour-function exactness;
9. normed-basis, radical-layer, and ray-linearization assembly;
10. the finite radical-layer ladder and graded mesh presentation;
11. the finite layered mesh lift and projective-ray grade additivity;
12. finite Auslander realization from the projective corner; and
13. matrix/Morita transport.

Existing Lean code is an audit and migration resource.  The later
formalization should expose paper theorem interfaces rather than preserve the
current implementation decomposition when that decomposition is less clear.

## 8. Completion gates

The campaign completion gates are:

- Every row of the replacement matrix has a proved active-thread replacement
  with the exact hypotheses needed downstream.
- The fold/bridge/diamond list has a human completeness theorem and every
  load-bearing finite certificate has been rerun or independently checked.
- One simultaneous change of arrow representatives is proved to preserve every
  zero path and every earlier normalization while normalizing all nondeep
  contours.
- Deep contours and the remaining scalar cocycle are treated for that same
  selector.
- The normed basis, every radical layer, `kP≅A`, and matrix-unit amplification
  are derived explicitly.
- `CLAIMS.md` contains only the strongest necessary claims in dependency
  order, and `LEDGER.md` and this roadmap agree with it.
- An independent whole-closure audit passes the hypotheses, orientations,
  characteristic boundary, finite exhaustions, and final assembly.
- A continuous cold reader can reconstruct every load-bearing local interface,
  and the accepted exposition repairs pass independent delta regression.

The multiplicative-basis mathematical closure, finite-evidence, and
whole-manuscript exposition gates pass.  The revised 54-page
paper contains the
continuous proof, progressive examples, diagrams, a terminology dictionary,
and the public verifier.  A self-contained bridge from `kP≅A` to
mesh-category standardness is now proved in Claim 11, but has not yet been
integrated into that manuscript.  The closure remains `proved/agent`, not
`proved/owner-checked`.  Characteristic two and new Lean formalization remain
outside the present authorization.
