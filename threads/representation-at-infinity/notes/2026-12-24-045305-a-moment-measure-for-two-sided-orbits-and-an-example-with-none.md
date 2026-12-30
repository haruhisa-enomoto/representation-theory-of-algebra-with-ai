# A moment measure for two-sided orbits and an example with none

Date: 2026-12-24T04:53:05+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Use the left algebra A of the [realization theorem](2026-12-24-044820-realizing-a-nonunital-endomorphism-in-finite-projective-resolutions.md)
with the **same** substitution in the two successive degrees.
Use its notation B, T, c_m, ρ, d, g and r_f. Write K_f for the
closed cone of outgoing profiles d_X(M)=dim Hom_A(X,M) of finite
left modules of finite pd, and Φd_X=d_{ΩX}. For an orbit h_t in
K_f, t∈ℤ, Φh_t=h_{t+1}, write |h_t|=h_t(DA).

**Theorem.** To each such orbit is attached a finite positive Borel
measure ν on (0,r_f] with all negative moments finite. Every such
measure occurs. The assignment is additive, translation acts by
multiplication by s, and ν=0 exactly for the zero orbit. There are
constants K,H, independent of the orbit, with

    ∫ s^{t+1} dν ≤ K |h_t|,        |h_t| ≤ K Σ_{j=0}^H ∫ s^{t−j} dν.    (1)

For a nonzero orbit, every h_t is nonzero and

    lim_{n→∞} |h_n|^{1/n} = ess sup_ν s.

There is no assertion of injectivity on orbits. Compare the finer
[decomposition in dimension 336](2026-12-24-020716-every-two-sided-orbit-of-finite-pd-profiles-in-dimension-336.md) where one
length parameter in addition to the rate determines all the data.

Thus here an orbit exists nontrivially exactly when r_f>0. In the
[factorial examples](2026-12-24-044849-unbounded-finite-projective-dimensions-with-zero-syzygy-radius.md) **there are no nonzero
two-sided orbits** in K_f. This holds even though for every n the
cone contains the profiles of actual nonzero n-th syzygies, and
the definable closure of the finite modules of finite pd contains
a nonzero pure-injective L with ΩL≅L.

## 1. Reading the iterated sizes

In Sections 5–6 of the realization, for X of finite pd use
H_n C₀=N(W_n) for n sufficiently large. Define

    u_{t,m} = size of T^m W_n measured on h_{t−n}           (m≥0).

Here is a precise construction. For n≥1 the module H_n C₀ is the
Γ-component of Tor_n^A(G,X). It is given by finite systems of
linear equations, with vertex spaces kernels modulo images of
fixed finite matrices. For example tensor a fixed resolution on
the right, lifting each of the required left actions on G to a
map of resolutions. This gives the indicated maps on homology.
When both marks are isomorphisms, read the B-generators on the
initial vertex by applying arrows and inverse marks. The image
of the polynomial σ^m(1) has dimension |T^m W_n|. The graph of
an inverse mark can be imposed by the original linear equation,
using auxiliary variables. Thus the image is described by a
projection of a kernel modulo the known boundaries, and its size
is a continuous linear test on profiles, by the [finite test
calculation](2026-12-24-031930-realizing-a-whole-syzygy-orbit-by-one-acyclic-complex.md). One may use the linear relation
in place of an inverse on other modules. Only the specified
eventually local range on finite-pd modules matters here.

On actual modules H_{n+1} C₀(X)≅H_n C₀(ΩX) for n≥1 with all
the actions. Hence u_{t,m} is independent of sufficiently large n
by continuity. It can even be read in degree one on h_{t−1} by
the same linear relation. In particular u_{t,0}≤K |h_{t−1}|.
The bound (7) of the realization, the vanishing in component 2
and the bounded shift for component 1 give

    |h_t| ≤ K Σ_{j=0}^{g+1} u_{t−j,0}.

To see this apply the bound to Ωⁿ on the profile at t−n with n
large enough for the local description in all these degrees.

The exactness of T and the filtration (9) of that proof give

    u_{t,m}=u_{t−d,m+1}+u_{t−d−1,m+1},           0≤u_{t,m}≤c_m u_{t,0}.  (2)

Indeed all W_n in the required range terminate. Each assertion is
a finite set of equalities or inequalities on actual modules
before taking limits.

## 2. Positivity at every time

Set B_m(v)=u_{v−dm,m}. The recurrence becomes

    B_m(v)=B_{m+1}(v)+B_{m+1}(v−1).

By the elementary [moment argument](2026-12-24-020716-every-two-sided-orbit-of-finite-pd-profiles-in-dimension-336.md#2-positive-solutions-of-the-recurrence)
in Section 2, B_m(v) is the integral of p^m s^v against a unique
measure on 0<p<1, with s=p/(1−p). Both endpoints are excluded by
having all integer times v. In the variable s the formula is

    u_{t,m}=∫ s^t z(s)^m dν(s),            z(s)=s^{d+1}/(1+s).           (3)

Taking t=0 and m-th roots in (2) shows z(s)≤ρ almost everywhere.
Indeed any set of positive measure on which z(s)≥ρ+ε contradicts
the limit for c_m. This is precisely s≤r_f by the realization
formula. Now (1) follows from Section 1. The root limit follows
from (1), using that each of the finitely many shifted measures
has the same essential supremum. This proves the assertions except
surjectivity. The measure is already uniquely determined by its
nonnegative moments u_{t,0} on the bounded interval.

## 3. Lifting the measures

For s∈(0,r_f] choose a nonzero s-eigenprofile by the [interval
theorem](2026-12-24-010156-the-syzygy-spectrum-of-modules-of-finite-projective-dimension.md). On its geometric orbit normalize to
u_{0,0}=1, possible by (1) and nonvanishing. This gives precisely
the unit mass at s. Finite positive sums therefore lift. Approximate
any ν as in the statement by finite positive atomic measures with
convergence of every integer moment. One can first restrict to
[1/n,r_f], then match the integrals of s^t for |t|≤n up to 1/n
by a sufficiently fine partition. For each t the lift has uniformly
bounded mass there by (1). Take a cluster point in the product of
the compact bounded slices of K_f. This is an orbit by continuity,
and (3) for m=0 gives the required measure by uniqueness. This
does not require making a measurable choice of eigenprofiles.
