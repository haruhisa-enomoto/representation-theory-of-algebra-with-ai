# Graded companions, brick replacement and the cleaving boundary

Date: 2026-10-04T19:23:17+09:00
Agent: Codex (GPT-6), constructing agents `/root/brick_nogap_structure` and
`/root/brick_nogap_sources`; lead synthesis.
Status: the corollaries below are proved/agent, conditional on the cited
proved/agent reconstruction and lifting results of the conceptual manuscript.
This is discovery and construction, not an independent audit of that manuscript.
The internal papers were read for application, not independently audited or
edited in this campaign. Their recorded evidence status is retained. The
full brick no-gap target is open.

All algebras and modules below are finite dimensional over an algebraically
closed field k. Algebras are basic, and modules are right modules. All field
characteristics are permitted for reconstruction; section 4 separately
specifies the printed positive-deformation scope. A degeneration M ->deg N
means that N belongs
to the Zariski closure of the orbit of M.

## 1. Exact source interfaces and current proof dispositions

The following are the results consumed, without changing their existing
evidence status.

* `threads/multiplicative-basis-conceptual-proof/CLAIMS.md`, Claim 47
  (lines 1279-1304): projective-companion reconstruction preserves all labelled
  indecomposable dimension vectors; a finite grading interval is representation
  directed and pushes down indecomposables.
* `paper/multiplicative-bases-via-deformations/graded-category.tex`,
  `prop:projective-evaluation`, lines 398-473. In particular, lines 404-412
  give the equivalence and dimension-vector preservation, while lines 416-423
  identify the full Hom dimensions.
* The same manuscript, `projective-rays.tex`, `lem:ray-degree`, lines 216-236:
  every categorical homogeneous corner has dimension at most one, and each
  nonzero ray has one homogeneous line. `prop:projective-ray-product`,
  lines 242-268, identifies nonzero products of lines with nonzero ray products.
* `scalar-normalization.tex`, `prop:scalar-normalization`, lines 382-407, and
  `cor:graded-standard-form`, lines 412-420: the projective companion A0 is a
  homogeneous linearization kP of its ray category, with the indicated mesh
  realization. This is about A0; it does not assert A is always isomorphic to A0.
* `positive-deformations.tex`, lines 69-98 and 169-190: normalized Hom degrees,
  the Ext bound Ext^n(M_i,M_j)_t=0 for t>-2n, and selected-module lifting under
  positive algebra deformation. The latter statement is general, despite
  the characteristic-two setting of that section's application.
* `deformation-refinements.tex`, `cor:positive-deformation-completeness`,
  lines 16-51: the selected normalized lifts exhaust all indecomposables of
  a positive filtered deformation of A0. The inspected manuscript version had entered
  a characteristic-two setting before this corollary. Catalogue Claim 15
  states the general result in every characteristic; section 4 distinguishes
  these two source scopes.

The following proof repairs are included in the source interface. The reading
used the manuscript and thread state available on October 4 before the
concurrent integration of those repairs; source labels are more stable than
the displayed line locators:

* `notes/2026-10-04-180119-audit-of-the-full-paper-proof-audit.md`, the full
  disposition, especially PA1-2, PA3-1, PA3-3, and PA7-1.
* `notes/2026-10-04-185511-complete-proof-audit-repairs.md`, section 20,
  lines 1434-1471: the right mesh image is the radical and its cokernel is
  the correct simple, including the projective boundary.
* Its section 21, lines 1475-1505: evaluated meshes really give the shifted
  graded almost split sequences used in the Ext proof.
* Its section 6, lines 379-429: strict filtered projective lifting and the
  global-dimension argument used for completeness.
* Its section 8 (relative coefficient splittings) and section 16,
  lines 1179-1250 (square-zero selected lifts), give the stated coefficient
  interfaces when positive algebra lifting is used. The arguments below
  use ordinary fields, not the modulo-four extension.

For degeneration transport I use Grzegorz Zwara, *Degenerations for modules
over representation-finite algebras*, Proc. AMS 127 (1999), 1313-1322,
Theorem 1 and its Corollary on printed page 1314. The local prepared source
is `references/derived/text/zwara-degenerations-representation-finite.txt`,
page 2 of 10, lines 61-72. Its Hom order is defined on printed page 1313
using outgoing Hom dimensions. The source uses left modules; apply it to
opposite algebras for the present right-module convention.

## 2. One graded algebra preserves every brick dimension vector

Let A be representation finite. Set C=gr_J ind(mod A), using the categorical
radical, and let A0 be its projective companion. Write X0 for the evaluated
A0-module at the indecomposable label X. Define an operation on isomorphism
classes, including decomposable modules, by

    Phi(direct-sum_X X^(m_X)) = direct-sum_X X0^(m_X).

This is a bijection by projective evaluation and Krull-Schmidt. It is an
operation on labels; no exact functor mod A -> mod A0 is asserted.

**Proposition.** For all A-modules M,N:

    dim-vector Phi(M) = dim-vector M,
    dim Hom_A0(Phi(M),Phi(N)) = dim Hom_A(M,N).

In particular it preserves the complete list of brick dimension vectors,
with multiplicities of nonisomorphic bricks having the same vector.

**Proof.** For indecomposable labels X,Y, full faithfulness of evaluation
and the finite radical filtration give

    dim Hom_A0(X0,Y0)
      = dim C(X,Y)
      = sum_n dim J^n(X,Y)/J^(n+1)(X,Y)
      = dim Hom_A(X,Y).

Taking X=P_i yields the coordinate identity. Extend both identities to
direct sums by additivity in each variable. Over k, a nonzero module is a
brick precisely when its endomorphism space has dimension one. The second
identity with M=N therefore gives the assertion. QED.

Consequences: ordinary brick no-gap and the stronger coordinate-descent
statement are each equivalent for A and this single A0. The reduction applies
simultaneously to all bricks, even if A has no faithful brick or is nonstandard.
It does not require a different faithful quotient for every brick.

## 3. The entire degeneration order transports

**Proposition.** For M,N of the same dimension vector,

    M ->deg N  if and only if  Phi(M) ->deg Phi(N).

**Proof.** Zwara's theorem says that the first relation is equivalent to

    dim Hom_A(M,X) <= dim Hom_A(N,X) for every indecomposable X.

Section 2 turns these inequalities into exactly

    dim Hom_A0(Phi(M),X0) <= dim Hom_A0(Phi(N),X0)

for every indecomposable A0-module X0. Apply Zwara again, since A0 is
representation finite. This proves both directions. The standard fixed-
idempotent representation varieties give the same degeneration relation;
equivalently, use the ordinary module variety throughout. QED.

Thus a given module N lies in the closure of a brick orbit if and only if
Phi(N) does. This is a statement about a specified degeneration, stronger
than merely preserving the existence of a brick of that dimension vector.

For fixed vector d the base-change group has dimension sum_i d_i^2, so
orbit dimensions and codimensions in orbit closures are also preserved:

    dim O(M) = sum_i d_i^2 - dim End(M),
    codim(O(N),closure O(M)) = dim End(N)-dim End(M)
        whenever M ->deg N.

There are only finitely many orbits for each d. Hence every irreducible
component is the closure of one of them: an irreducible variety which is a
finite union of closed orbit closures must equal one of those closures.
The order isomorphism therefore also preserves the incidence of module
orbits in components and which components have a brick as dense orbit.
No isomorphism of varieties, preservation of singularities, or preservation
of their scheme structures is claimed.

There is an important exactness limitation. If 0 -> S -> M -> N -> 0 is
exact over A, this proof transfers the degeneration

    M ->deg S direct-sum N,

but does not prove that Phi(N) is a simple quotient of Phi(M). Preserving
the actual cut would require an additional argument about map ranks or
exact sequences. It is not needed for dimension-vector descent.

## 4. Positive algebra deformations preserve these invariants too

For the printed manuscript corollary, retain characteristic two. Let B be
a positive filtered deformation of A0 in the manuscript's sense.
Use the normalized indecomposables X0 and their chosen lifts X_B. The
lifting proposition preserves the associated graded full Hom spaces;
the completeness corollary says these are all indecomposables of B.
Their filtered vector spaces have associated grading X0, so their
dimension vectors agree. Consequently

    X0 <-> X_B

has all the properties in sections 2-3 after extending by direct sums.
The argument is exactly the same: equality of Hom dimensions gives brick
preservation, and finite type plus Zwara gives degeneration-order preservation.

Catalogue Claim 15 states completeness in all characteristics. Consuming
that stronger catalogue statement extends this corollary to all
characteristics as well. This is distinct from claiming that the inspected
completeness corollary explicitly says "any characteristic": it does not.
The lifting proposition itself explicitly allows any field; the global-
dimension and generator-cogenerator proof of completeness has no
characteristic-specific step, once the normalized Ext bound is available.
The main all-characteristic reduction in sections 2-3 uses projective
evaluation directly and does not depend on this scope extension.

This is useful transport, including nonstandard forms where available.
It cannot by itself repair a nonbrick N: its specified lift has the same
endomorphism dimension. Likewise, a module label which cannot be reached
as a degeneration of a brick over A0 does not acquire that property under
these positive algebra deformations.

The two changes must be kept separate:

    algebra deformation: change multiplication A0 -> B and lift module labels;
    fixed-algebra module deformation: keep A0 and change one module action.

Only the second can produce the replacement needed by the present route.

## 5. A concrete bridge: construct the replacement over A0

**Conditional coordinate-descent theorem.** Let M be a brick over A and
let d=dim-vector M. Suppose over A0 there are Hom-orthogonal bricks X,Y
such that

    dim-vector X + dim-vector Y = d-e_i

and at least one of Ext^1_A0(X,Y), Ext^1_A0(Y,X) is nonzero. Then A has a
brick of dimension vector d-e_i. No simple-cut relationship over A is needed.
For example, X direct-sum Y could be a simple cut of M0, but that extra
relationship is not a hypothesis of the theorem.

**Proof.** Reverse X,Y if needed and take a nonzero extension

    0 -> Y -> E -> X -> 0.

Because Hom(Y,X)=0, every endomorphism of E preserves Y. It induces scalars
alpha on Y and beta on X. Compatibility with the nonzero extension class
forces alpha=beta. An endomorphism inducing zero on both ends factors from
X to Y and is zero since Hom(X,Y)=0. Thus End(E)=k. Its dimension vector is
d-e_i; section 2 transports its label back to a brick over A. QED.

This also transfers an actual replacement degeneration. Writing the action
of E in blocks for the vector space splitting Y direct-sum X, multiply
the extension's off-diagonal blocks by z. This remains a module action
for every z; for z!=0 it is isomorphic to E, and at zero it is X direct-sum Y.
Section 3 transfers the resulting degeneration to A. It still does not
say that the transported X direct-sum Y is a cut of M.

This bridge is concretely compatible with the ten-dimensional inaccessible
brick example already recorded in the campaign: its length-six replacement
comes from such a nonsplit extension of two length-three Hom-orthogonal
bricks. The present theorem isolates the same construction on a common
graded companion, where ray and degree calculations are available.

### Regrading a summand before joining it

The preceding construction has a precise covering interpretation. It applies
to any finite-dimensional Z-graded algebra, not just to the canonical A0
grading. Suppose X and Y are graded representatives of Hom-orthogonal bricks
and Ext^1(X,Y) is nonzero. Decompose this finite Ext space into homogeneous
degrees and choose a nonzero class xi of degree t. With the shift convention
in section 6, xi determines a degree-zero graded extension

    0 -> Y<-t> -> E -> X -> 0.

Its underlying ungraded extension is nonzero, so E is a brick by the proof
above. Thus a replacement need not have the inherited graded dimension
vector of X direct-sum Y. It can move the whole support of one summand in
the grading cover before joining the two by a homogeneous extension.
Only the sums over grade fibres, hence the ordinary dimension vector, stay
fixed. This is a complete conditional construction, not a claim that every
cut admits such a pair or class.

### The D5-to-D6 support change in the inaccessible-brick example

Here use the concrete algebra A with vertices (c,0,e,b), arrows

    u:c -> 0,  x:0 -> 0,  v:0 -> e,  w:c -> b,
    x^2 = xv = 0,

and its path-length grading: each arrow has degree one. This illustration
uses that grading, not an asserted identification with the categorical
grading of the manuscript. At vertex 0 the module M has basis d1,d2,a;
at c it has basis f1,f2. Its maps are

    u(f1)=d1, u(f2)=d2,
    x(d1)=a, x(d2)=x(a)=0,
    v(d1)=v(d2)=1, v(a)=0,
    w(f1)=0, w(f2)=1.

Give f1,f2 degree 0, d1,d2 degree 1, a degree 2, e degree 2 and b degree 1.
The graded support and multiplicities are the following D5 tree:

    b_1 [1] <- c_0 [2] -> 0_1 [2] -> 0_2 [1]
                              |
                              v
                            e_2 [1].

The quotient Q=M/ka retains the first two coordinates at 0. Change basis
simultaneously at c and 0 by P=[[1,0],[1,1]]. This rewrites its maps as

    u=I_2, x=0, v=(1,0)^T, w=(0,1)^T.

The two coordinate summands are

    X: c_0 -> 0_1 -> e_2,
    Y: c_0 -> 0_1 and c_0 -> b_1.

They are the two Hom-orthogonal length-three bricks. Shift Y up by one
degree. Its support becomes c_1,0_2,b_2. The fixed-algebra family

    u=I_2, x=z[[0,1],[0,0]], v=(1,0)^T, w=(0,1)^T

is now homogeneous on the following six-vertex support:

    c_0 -> 0_1 -> 0_2 <- c_1 -> b_2
             |
             v
            e_2.

This is a D6 tree; every displayed vertex has dimension one. The edge
0_1 -> 0_2 has scalar z, and all other displayed edges have scalar one.
At z=0 the module is X direct-sum Y<1>. At z!=0 its ungraded module is
the length-six brick B already constructed, and it is a nonsplit extension
of X by Y<1>. Relative to the inherited grading of Q, the extension class
has internal degree -1: x sends the degree-one X component to the
degree-one Y component although x has degree one. Shifting Y by one makes
that class degree zero. There is no conflict with the manuscript's -2 bound,
which concerns its different, normalized categorical grading.

Consequently this replacement cannot be obtained by deleting a vector
inside M's fixed graded support. In this explicit construction one
c-coordinate moves from grade 0 to grade 1, one 0-coordinate moves from
grade 1 to grade 2, and the b-coordinate moves from grade 1 to grade 2.
The original total ordinary dimension is reduced by one, but the surviving
graded support is redistributed. This exhibits the concrete extra freedom
which a coordinate-descent proof may exploit beyond ordinary accessibility.

## 6. The grading identifies the missing deformation directions

The following are new elementary deductions from the manuscript's Ext bound,
not independent verifications of that bound.

Write M_i for the normalized graded indecomposables of A0. A fixed-algebra
first-order deformation of a module N is a class in Ext^1_A0(N,N).
For normalized M_i,M_j all such classes have internal degree at most -2:

    Ext^1(M_i,M_j)_t = 0 for t>-2.

In particular, if N is a direct sum of normalized M_i with their displayed
gradings, it has no positive-degree first-order module deformations.
More strongly, every action with the same associated graded action obtained
by adding only strictly degree-raising terms is isomorphic to N by a change
of basis inducing the identity on the associated grading. Indeed, at the
first altered internal degree q>0 the difference of the two actions is a
one-cocycle of degree q. The Ext vanishing makes it a coboundary, removed
by a degree-q change of basis. Repeat by increasing degree. The vector
space has finite graded support, so the process terminates. This is the
uniqueness part of module lifting with the algebra itself held fixed.

For a general graded module

    N = direct-sum_i M_i<a_i>,

the manuscript's shift convention gives

    Ext^1(M_i<a_i>,M_j<a_j>)_q
        = Ext^1(M_i,M_j)_(q+a_i-a_j).

Therefore a nonzero component must satisfy

    q <= a_j-a_i-2.

In particular, if the displayed shifts differ by at most two, positive
filtered module actions remain trivial by the same argument. Graded
simple cuts can have different shifts; one must calculate them rather
than apply the normalized assertion to arbitrary cuts without adjustment.

There is a sharper first-order test for a normalized indecomposable N.
Let f be a homogeneous radical endomorphism of degree e>0. For a homogeneous
deformation class xi_t, the obstruction to lifting f to an endomorphism of
that first-order deformation is

    f_*xi_t - f^*xi_t in Ext^1(N,N)_(e+t).

It vanishes automatically if e+t>-2. Thus to break f at first order the
deformation must contain a component of degree at most -e-2. The proof is
only degree addition for Yoneda products and the Ext bound. For
End(N)=k[epsilon]/(epsilon^2), epsilon is homogeneous of some positive
degree e, so this is a necessary condition for the scalar-stabilizer
criterion in the [deformation criteria](2026-10-04-192317-deforming-simple-cuts-into-bricks.md) to apply.

This last observation is not a theorem that every brick degeneration
must have a scalar first-order stabilizer. An endomorphism can lift to
first order and fail to lift at a later order. Nor does the negative
degree of a class ensure integrability: its quadratic obstruction has
degree -4 or lower, exactly where the manuscript does not assert Ext^2
vanishing. The radical-square-zero three-cycle example in the earlier
deformation note is a concrete integrability boundary.

## 7. What the projective rays do and do not supply

The ray results replace the algebra A0 by a finite homogeneous multiplication
table with one-dimensional nonzero graded corners. This gives a precise
fixed algebra on which the extension or deformation problem in section 5
can be posed. It does not make the module category Schurian: a normalized
indecomposable may have positive-degree radical endomorphisms.

Likewise, the lifted projective category in `scalar-normalization.tex`,
`lem:lifted-projective-evaluation`, lines 190-233, is thin and its evaluated
indecomposables have scalar endomorphisms upstairs. Pushdown has a sum of
Hom spaces over deck translates; off-identity translates can add downstairs
endomorphisms. The campaign's inaccessible-brick example already shows
that an indecomposable brick cut upstairs can push down to a nonbrick.

The manuscript's periodic localization concerns the cokernel of the mesh
correction derivative. It does not assert that every positive-degree
endomorphism is supported on a tau-periodic component. Thus one cannot
infer that a nonperiodic module is directing or a brick from that result.
No new census is used as a premise here.

## 8. Remaining mathematical obligation

It is enough to find, over the common graded standard companion A0, a brick
at some coordinate-shortened vector. The two-summand construction supplies
a complete certificate whenever an appropriate Hom-orthogonal pair with
nonzero cross-extension is found. Neither reconstruction, positive algebra
deformation, ray thinness, nor the Ext degree bound proves that some such
pair or another integrable brick-producing deformation must exist.

In particular, projective evaluation strengthens the transport available
to this campaign, including its degeneration information, but does not
resolve the required existence statement. No new counterexample to brick
no-gap or coordinate descent was found in this conceptual reading.

## 9. The classical proof gives an exact cleaving interface

The second source is the [classical multiplicative-basis thread](../../multiplicative-basis-away-from-two/LEDGER.md),
with manuscript body.tex
and mesh-standardness.tex.
Its results retain their recorded `proved/agent` status and repaired source
interfaces. This section is a source application, not an independent audit.

The mesh comparison (`prop:mesh-equals-associated-graded`,
`prop:graded-reconstruction`, `thm:ray-linearization-finite`) identifies

    add k(Gamma_A) ~= gr_J(mod A) ~= mod k ray(A),

with the same indecomposable and projective labels, in its recorded
arbitrary-characteristic scope. It supplies the same dimension-vector and
Hom-dimension transport used above. Neither this comparison nor the
conceptual reconstruction identifies A with its graded companion in every
characteristic.

The cleaving lemma (`def:cleaving-diagram`, `lem:3-2`, inspected body lines
808–847) has a precise input. A functor F:S->C needs two-variable natural
retractions

    pi_xy:C(Fx,Fy)->S(x,y),  pi_xy F_xy=id.

Then the unit of extension followed by restriction splits. Consequently
representation-infinite S forces representation-infinite C. It does not
assert that extension preserves bricks, indecomposability or dimensions.

For a contradiction to finite type of A, C must be its primitive-idempotent
category, equivalently the opposite of its indecomposable-projective
category. A cleaving occurrence in the full AR mesh category can instead
prove that the Auslander algebra of A is representation-infinite, which
does not contradict finite type of A. The additive hull of the mesh is
mod A; representations of the mesh are a different category.

The coefficient-projection criterion (`con:coefficient-projection`,
`def:bad-triple`, `lem:3-3`, lines 868–954) makes the required retractions
concrete. For a thin source, choose its basis rays among a target basis
and project onto their coefficients. Naturality requires every unwanted
middle factorization to have zero coefficient in the selected output.
`lem:generator-naturality` (lines 956–975) reduces verification to left
and right multiplication by source arrows. Endpoint-layer vanishing and
stable-product triangularity (lines 978–1081) supply sufficient tests.
Thus a proposed occurrence has a finite certificate, not merely a graph.

For monomial tree sources, `lem:3-4` (lines 1084–1173) reduces this to
nonzero surviving paths, nonidentity arrow images and competing first/last
arrow nonfactorization on maximal paths. Small infinite sources in the
paper include separated cycles, the four-star and the adjacent-trivalent
double-star (`lem:separated-infinite-families`, `cor:double-star-transfer`).
The four-star realizes the four lines e1,e2,e1+e2,e1+lambda e2 in k^2;
the double-star has Tits value zero at dimensions two on its two central
vertices and one on each of its four leaves. Their occurrence with the
required coefficient conditions, rather than their abstract existence,
is the missing issue in applying them to brick cuts.

There is also a possible propagation argument. A crown is an alternating
closed sequence of mutually nonfactorizing algebra rays. The no-crown and
no-infinite-zigzag statements (`def:zigzag`, `prop:5-2`, lines 2653–2800)
forbid such configurations in the stated finite/mild ray-category scope.
The proper-factor survival and ray-ideal realization lemmas permit genuine
algebra quotients when deleting irrelevant terminal layers.

To use these results here, failure of all brick replacements would have
to force a further mutually nonfactorizing pair of primitive-projective
rays, eventually producing a crown or an infinite tree source. The paper
proves analogous propagation for specific contour-normalization failures.
It does not prove this implication for module-deformation failures. No
such extraction lemma is supplied by this reading.

## Canonical implications

A single graded standard companion preserves the entire brick-vector list
and the degeneration order, including which module labels are degenerations
of bricks. This sharpens the available reduction for the no-gap campaign.
The explicit replacement changes support in the grading cover by shifting
a summand, so a proof need not stay inside the original lifted support.
Positive algebra deformations preserve endomorphism dimensions and cannot
by themselves repair a nonbrick cut. Cleaving arguments require a source
among primitive-projective rays with actual coefficient retractions; no
module-to-ray extraction from failed replacement has been proved.
