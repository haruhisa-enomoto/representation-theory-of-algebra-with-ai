# Mixed canonical extensions and exact coupled deformations

Date: 2026-10-27 13:02:20 JST
Agent: /root/dg_realization, with /root coupled-lift input; promoted by /root


Status: the finite ranks below are `verified-computationally` over F2;
their mathematical interpretations and the coupled-lift argument are
`proved/agent`. No independent proof audit or owner check has occurred.
There is no ARC witness and no claim that a particular total ring below is
intrinsically nongraded.

## Inputs and notation

Let A be the recorded quadratic BM algebra of dimension 30, with Hilbert
function (1,14,14,1), and let S=A/soc A. Write

    P=k[x1,...,x14],  A=P/(K),  J=(K)+P_{>=3},  S=P/J,

where K is the 91-dimensional quadratic relation space and k=F2. The
canonical-extension construction, its classification and the pure-quartic
dimension calculation are retained from

    threads/commutative-auslander-reiten/notes/
      2026-10-27-122659-canonical-kernel-extensions-and-quartic-covers.md
    results/commutative-auslander-reiten/quartic-canonical-extensions.md.

The source presentation comes from Böhmler–Marczinzik,
arXiv:2608.09701v1, local source `Mainfilenew_revised_1_.tex`, with the
algebra and module in the source passage at lines 831–1120. This experiment
reads the full-input quartic certificate, not that source file.

For a functional lambda on J/J², define

    phi_lambda(j)(s)=lambda(sj),
    R_lambda=(P semidirect DS)/{(j,-phi_lambda(j)):j in J}.

This yields a square-zero extension 0→DS→R_lambda→S→0. Every fiber has
dimension 58 and is Gorenstein by the previously constructed canonical-kernel
argument. The present work does not independently audit that argument.

## 1. All lower-degree extension classes

The graded conormal module has only these possible nonzero pieces:

    (J/J²)_2=K,
    (J/J²)_3=P3,
    (J/J²)_4=P4/K².

Indeed J starts in degree 2, and P5=K P3 lies in J² because A is quadratic
and A5=0. The same then holds in every larger degree. The dimensions of
these three pieces are 91, 560 and 14, respectively.

Changing polynomial lifts changes phi by a derivation P→DS. Dualizing
this restriction map identifies the space of extension classes with the
dual of the kernel of the Jacobian map

    J/J² → S tensor k^14,  f ↦ (partial_1 f,...,partial_14 f),

where the formal differential basis is assigned degree 1. Thus one only
needs the degree-two and degree-three Jacobian ranks; the degree-four map
is zero because S3=0.

Native QPA gives

    degree 2: 91 × 196 Jacobian matrix, rank 91;
    degree 3: 560 × 196 Jacobian matrix, rank 196.

Consequently all quadratic canonical extension classes are gauge-trivial,
the cubic class space has dimension 364, and the quartic class space has
dimension 14. The whole space of canonical square-zero extension classes
with quotient and kernel identified has dimension 378. These are exact
extension-class statements, not a classification of total rings up to
unrestricted algebra isomorphism.

The certificate includes both complete Jacobian matrices. Their ranks and
these dimensions persist under every field extension of F2.

## 2. A concrete flat mixed family

Fix the quartic functional lambda4=F composed with partial/partial x1,
where F is A's cubic socle functional. Let R=R_lambda4 be the previously
constructed pure-quartic ring, with weights

    H_R=1+14t+28t²+14t³+t⁴.

Choose the vector-space section S→P using 1, the fourteen x variables and
the fourteen canonical quadratic basis monomials of A. On R=S⊕DS, assign
weight d to S_d and weight 4-d to D(S_d). For a cubic functional eta on
P3, let r(a,b) be the polynomial product of section lifts minus the section
lift of their product in S. Define

    mu_eta(a,b)(s)=eta(s r(a,b))       (a,b,s in S),
    mu_eta(a,u)=mu_eta(u,a)=0          (u in DS).

The first displayed value is an element of DS. Then

    a *_t b = ab+t mu_eta(a,b)

is precisely the graph extension for lambda4+t eta, on the fixed free
k[t]-module (S⊕DS) tensor k[t]. It is therefore an exact flat algebra
family. Its perturbation has weight +1. Its only potentially nonzero
components are S1×S1→D(S1) and S1×S2→D(S0). In particular mu vanishes
when either input is in DS, so quadratic perturbation compositions vanish;
there is no hidden higher-order associativity obstruction.

The 560-dimensional space of cubic functionals embeds into symmetric
Hochschild 2-cochains by eta↦mu_eta. To see injectivity directly, zero on
S1×S1 means eta(VK)=0, and zero on S1×S2 means eta(VW)=0, where V=P1
and W is the chosen complement to K in P2. Since VK+VW=VP2=P3, eta=0.

This is an explicit ring family. It remains necessary to distinguish its
ring tangent from coordinate changes and to construct a useful module.

## 3. Unrestricted first-order coordinate changes do not remove the family

The normalized symmetric degree-+1 2-cochain coordinates are

    Sym²(R1)→R3: 105·14=1470 coordinates,
    R1 tensor R2→R4: 14·28=392 coordinates.

There are 1862 coordinates altogether. All normalized degree-+1 linear
1-cochains have components

    R1→R2,  R2→R3,  R3→R4,

of total dimension 14·28+28·14+14=798. Their Hochschild coboundaries are

    (delta h)(a,b)=a h(b)+h(a)b-h(ab).

Because R is commutative, these coboundaries are symmetric even in
characteristic two. Thus the displayed symmetric target loses no coordinate
changes. Native QPA computes

    rank(delta)=666,
    rank(span(delta h, all mu_eta))=952.

The image of the cubic perturbations in ordinary HH²(R,R) consequently
has dimension 952−666=286. Equivalently, their intersection with the
coboundary space has dimension 560−286=274. This calculation is stronger
than merely retaining nonzero extension classes with the quotient S fixed:
all linear changes of the underlying ring vector space of weight +1 have
been included.

The first monomial functional in the deterministic ordering whose cocycle
lies outside that coboundary image is

    eta(f)=coefficient of x1² x2 in f.

It supplies a completely explicit exact mixed cubic/quartic family with a
nonzero ordinary Hochschild tangent. Since the Hochschild differential
preserves weights, no 1-cochain of another weight can cancel this class.
Hence even an unrestricted infinitesimal algebra isomorphism reducing to
the identity does not trivialize this deformation. The family cannot be
formally trivial over k[[t]] by an isomorphism reducing to an automorphism
of R either: compose that hypothetical isomorphism with the inverse of its
special-fiber automorphism and inspect first order.

This does not prove that its nonzero fibers are intrinsically nongraded,
or that no nonzero fiber is abstractly isomorphic to R. In particular,
characteristic-two inseparability and a different possible grading are not
silently excluded. What is established is a nonzero ring deformation
class, outside the already closed pure-quartic variation.

## 4. An exact simultaneous module-lift complex

Let X be a graded R-module supported in degrees 0 through 3. For the
recorded cokernel module X61, these graded dimensions are

    (2,27,29,3).

Write rho(a) for its action map. Seek a perturbation

    rho_t(a)=rho(a)+t gamma(a)

where gamma has weight +1 and gamma(1)=0. The first-order module equation is

    gamma(ab)+rho(mu(a,b))
      =rho(a) gamma(b)+gamma(a) rho(b).

Here composition conventions may be reversed when implementing right
actions; the equivalent row-matrix equation is obtained by placing the
right action of a before that of b.

There are only two potentially nonzero parts of gamma:

    R1→End(X)_2:
      14·(dim X0·dim X2+dim X1·dim X3)=1946 variables;
    R2→End(X)_3:
      28·dim X0·dim X3=168 variables.

Thus the solve has 2114 variables. The only nontrivial equations come from
ordered pairs in R1×R1; they are maps X0→X3. This gives 14²·2·3=1176
scalar equations before any dependencies are removed. Pairs of larger total
weight vanish automatically, as do pairs involving the unit after
normalization.

Most usefully, every solution of this linear system is already an exact
polynomial module family over R_t. The second-order terms are

    gamma(mu(a,b)) and gamma(a)gamma(b).

For positive-weight a,b, both have degree at least 4 and therefore kill X.
There are no higher terms. The underlying vector space stays constant, so
the resulting X_t is flat over k[t]. This exactness argument was developed
jointly with `/root`, who first proposed using the width-three bound.

Regular-target Ext is automatic on every fiber because every R_t is
Gorenstein. Nonprojectivity is also automatic for a nonzero 61-dimensional
module over a local 58-dimensional ring: a free module has dimension a
multiple of 58. The unresolved test is the self-Ext of the resulting pair.
The linear system can fail, and solvability alone does not imply rigidity.

There is an additional useful simplification. For s invertible, scaling
each homogeneous ring element a_d by s^d and each homogeneous module
element m_j by s^j identifies (R_t,X_t) with (R_{st},X_{st}). Consequently
all nonzero fibers of any such homogeneous-weight deformation are
isomorphic as pairs after the required field extension. An exact first-Ext
calculation at t=1 therefore determines the generic first-Ext dimension;
there is no need for a separate rational-function rank calculation.

The native lift and graded Hom calculations are due to `/root/canonical_engineering` and are recorded separately below. Their inputs are the explicit canonical multiplication and cubic cocycle from this construction.

## 5. Exact computation package and module outcome

The [mixed canonical gauge manifest](../../../results/commutative-auslander-reiten/mixed-canonical-gauge.md) records the self-contained certificate, source-independent verifier, exact commands and hashes. The complete Jacobian and Hochschild matrices are preserved locally; the finite rank statements are over F₂ and remain valid after scalar extension.

The [coupled module calculation](2026-10-27-130220-coupled-lifts-and-surviving-extensions.md) finds that the 2114-variable lift map is onto its 1176-dimensional equation space. Thus every cubic ring direction lifts to an exact pair. Nevertheless a graded bar spectral-sequence argument proves at least 55 first self-extensions survive every positive-weight deformation with this associated graded module. The ring tangent family survives; the fixed module profile is excluded.
