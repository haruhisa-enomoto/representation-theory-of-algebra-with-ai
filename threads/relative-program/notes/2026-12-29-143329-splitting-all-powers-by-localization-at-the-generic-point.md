# Splitting all powers by localization at the generic point

Date: 2026-12-29T14:33:29+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

For the finite-count problem we need arbitrarily long finite lists,
with **no bound on the number of repetitions in each sum**. Here is
a general specialization lemma and the short application. It uses
neither a flag on the underlying vector space nor a trace.

## A specialization lemma

Let A be a finite-dimensional algebra over an algebraically closed
field k. Choose a finite list of finite right modules Y. Consider
left modules N admitting a projective presentation d for which

    Y ⊗_A d is an isomorphism for every test Y.

Allow arbitrary direct sums of finitely generated projectives here.
Suppose on these N there is a functor E=U ⊗_A − for a finite right
module U, with a natural operator z. Suppose E detects isomorphisms.
Require these facts also over the function field below, for modules
of arbitrary dimension passing the tests. Require z to commute with
extension of scalars and sums.

Take finitely many rational families Nᵢ of finite modules with
presentations of fixed finite sizes on one irreducible variety,
passing the tests. Work on an affine open with bases, matrices and
z regular and all relevant ranks constant. Put N=⊕Nᵢ and write K
for the function field. Suppose

* every E(Nᵢ,K) is simple as a K[z]-module,
* z has simple spectrum on E(N_K) over an algebraic closure of K.

**Then on a nonempty open, every surjection from any finite power
of N to a module with a finite presentation passing the tests
splits.**

## Proof

Shrink the open so that the spectrum is simple at every point.
Suppose a dense set of k-points y admits nonsplit surjections

    π_y : N_y^{n_y} → M_y.

Choose one per point. We can suppose no nonzero direct summand of
the source is in the kernel. Indeed take a maximal such summand,
restrict to a complement, then put the summand back mapping
identically to a new summand of the target. This still fails to
split. A summand admits a passing presentation, since a finite
presentation is a minimal one plus identities and zero relations,
and minimal presentations respect direct sums.

Consequently

    ker E(π_y) ≠ 0,      π_y h=0 for h:N_y→N_y^{n_y} ⇒ E(h)=0.       (1)

The first assertion uses right exactness and detection. For the
second each coordinate of h is nilpotent by Fitting's lemma.
An invertible part would give a nonzero split monomorphism into
the kernel. On E each coordinate commutes with an operator with
distinct eigenvalues, so is zero.

Let R be the coordinate ring of the open. Apply the exact operation

    Ξ(B) = K ⊗_R ∏_y B_y

to these maps and to lifts to the chosen presentations. Here R acts
at each point by evaluation. A family of nonzero vectors survives
since no nonzero function vanishes on the dense set. A regular
family of fixed finite dimension pulls out of Ξ as its generic
fiber tensored over K, by using the chosen bases. In particular
the presentation terms remain projective, as each uses only the
finitely many fixed indecomposable projectives with varying
multiplicity spaces. The tests and E commute with Ξ by finite
presentations of the right modules.

Writing D=Ξ(k^{n_y}), we get a surjection

    π : N_K ⊗_K D → Ξ(M).

Both assertions of (1) persist. Indeed after taking Ξ the kernel
of Hom(N_y,π_y) becomes the kernel of Hom(N_K,π), since maps out
of the fixed-size family are given by finitely many linear equations
with regular coefficients. The map h↦E(h) on this kernel likewise
commutes with Ξ by evaluating on a fixed basis of E(N_y).

Choose a basis of D. After applying E we have a surjection of
K[z]-modules from a direct sum of simples. A maximal independent
set of nonzero simple images spans. The corresponding coordinate
subsum maps isomorphically after E and hence before E. Some
coordinate was omitted by (1). Subtract from its inclusion the
map into the selected subsum with the same composite with π.
Precompose with the projection of N_K onto this coordinate's
type Nᵢ,K. This gives h killed by π whose omitted component is
still the projection, contradicting (1). This proves the lemma.

## Application to the pencil

For a sincere W with non-functorially finite left Hom-perpendicular
use [the weight and a single test](2026-12-29-100121-one-tensor-test-by-equality-of-composition-vectors.md)
and [the pencil, §§1–3](2026-12-29-095710-lemma-two-by-a-pencil-of-extensions-and-a-trace.md).
The two connecting isomorphisms from the pencil give z on
E=U⊗−. The tests include both middle terms and enough semistable
modules to obtain A from them and U by two out of three in short
exact sequences. Thus an isomorphism on E gives isomorphisms on
kernel and cokernel of the tensor differential first for U, then
for A by the snake lemma. This proves detection, also for arbitrary
projective terms over K. The operator is natural because maps lift
to presentations, and any two lifts act identically on E. All the
tests can be included in one Y with [Y]=b[S] for S⊆W. Thus every
quotient whose minimal differential stays injective on W passes
the tests by the equality of dimensions.

Use q independent general presentations at one sufficiently large
prime multiplicity different from the characteristic. The determinant
argument in §3 gives irreducible separable characteristic polynomials
over the function field of the individual inputs. They stay irreducible
over the joint purely transcendental extension and are distinct since
their variables are disjoint and none is constant. Hence the two
hypotheses of the lemma hold.

At a point of the resulting open choose one indecomposable summand
per input. Their E-spaces are nonzero by detection and the spectra
are disjoint, so the summands are distinct. A sum with arbitrary
repetitions is a summand of a power, so a surjection from it splits
as well, by adjoining the complement with zero map. The dimensions
are bounded independently of q. This replaces §4 of the pencil proof,
with the same [conclusion for first terms](2026-12-29-095710-lemma-two-by-a-pencil-of-extensions-and-a-trace.md#5-returning-to-the-category).
