# An infinite sequence of finite syzygies with radical fifth power zero

Date: 2026-12-24T08:09:27+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

**Theorem.** Over every field k there is a connected split basic
algebra R with seven simple modules, radical fifth power zero and
dimension at most 118,969,097 such that

* there are finite right R-modules X_n of at most exponential
  dimension with X₀ nonzero projective and Ω X_{n+1}≅X_n for
  every n≥0,
* the right little and big finitistic dimensions are infinite,
  and the left little and big finitistic dimensions are two,
* Δ_R=Dᵇ(R-mod)/thick(R⊕DR)=0.

Here Ω uses minimal projective covers and D is k-duality.
In particular all Gorenstein-projectives are projective on both
sides, even for arbitrary modules. The positive finite-pd syzygy
rates on the right include a nonempty interval.

The main step replaces a substitution on three levels by two
successive substitutions. Duplicating just the last vertex keeps
all products of total radical length four on the bimodules zero.

## 1. The input

Use the [bounded presentation with r=229](2026-12-24-031139-a-single-matrix-algebra-in-a-three-vertex-construction-over-every-field.md)
in the earlier [three-vertex construction](../../gorenstein-symmetry-counterexample/notes/2026-12-12-112521-a-proper-wide-copy-of-an-entire-three-vertex-module-category.md)
of Codex at status proved/agent. We recall exactly the data needed.

* A has vertices 0,1,2, with 556 arrows on each of the two
  steps, quadratic relations, a=dim A≤257232 and global dimension
  two. Use products in composition order, and put P_i=e_i A on
  the right. Thus an arrow i→j gives P_i→P_j.
* There is a k-linear additive functor T on finite right projectives,
  given by tensor with a bimodule projective on the right, with
  T P_i≅A^r for each i. The same bimodule acting on the left
  modules gives the exact wide embedding.
* There are finite minimal right projective complexes Z_n in degrees
  0,1,2 of at most exponential total dimension, Z₀ nonzero, with
  T Z₀ contractible and T Z_{n+1}≃Z_n up to homotopy. This is
  [the three-term lifting theorem and its application](2026-12-24-025821-from-a-wide-self-embedding-to-an-infinite-sequence-of-finite-syzygies.md#2-the-three-vertices).
* On Dᵇ(mod-A) the cone of the counit for T and its right adjoint,
  evaluated at A, generates Dᵇ(mod-A). This is [the global
  dimension two calculation](2026-12-24-025512-a-missing-extension-class-can-force-the-quotient-to-vanish.md#2-global-dimension-two).

## 2. A factorization

Add a vertex * and an arrow u:*→2, no further relations, obtaining
B of dimension a+2 and global dimension two. Indeed on the left
the old simples have their old resolutions and the new simple
has projective dimension one. A path in A from i to j defines
a map between the right B-projectives P'_i=e_i B and P'_j.

Define functors on finite right projectives

    proj-A  ─L→  proj-B  ─M→  proj-A.

Let M take the original vertices and arrows to themselves and
P'_* to P₂ with u mapping to the identity. For L, express T in
the indicated direct sums of the P_i, using a fixed basis of
summands for each vertex. Replace them by the corresponding
P'_i, with just the following exception.

* In L P₀ replace each occurrence of P₂ by P'_*.
* On arrows out of 0 precompose the matrix from T, read over B,
  by the map using u on the replaced summands and identities
  elsewhere. Use the unchanged matrices over B on the other step.

For a path of length two the extra precomposition occurs only
once, at the start. Thus all relations still hold, proving that
L exists and ML≅T. There is no prescription on a map into 0
other than its identity. This is where the use of three levels
enters.

Put G=A×B and let U act by L in one direction and M in the other.
Explicitly its two nonzero bimodule blocks are L(A) and M(B)
with left actions by the images of left multiplications. Then
U is projective and a generator as a right G-module. In fact
L(P₁) contains all old right B-projectives and L(P₀) also contains
P'_*. The M block covers all right A-projectives. Put

    R=G⋉U

with square-zero ideal U. This is connected since A,B are connected
and the ideal links the two components. For instance a central
idempotent maps to a central idempotent of G acting the same
on both sides of U, and an idempotent congruent to 0 or 1
modulo U is 0 or 1.

## 3. Radical products and dimensions

Write I=rad G. Then I³=0 and rad R=I⊕U. A product of five
radical factors could survive only in I² U I². On the L block
a product of two arrows of A acts starting on L(P₀), which is
annihilated on the right by I². Indeed its summands are P'₀,
P'₁ and P'_*. On the M block every path of length two in B
starts at 0 and M(P'₀)=P₀ is even simple. This proves (rad R)⁵=0.
In fact (rad R)⁴≠0 here since the marked arrow from 1 to 2
acts by an identity matrix on the old coordinates, which include
P'₂ with nonzero radical square.

For the bound set h=dim P₂=a−558. Since P'₂ has dimension h+1,

    dim L(A)=r(3a+3−h),           dim M(B)=a+h,
    dim R=(2r+4)a+(r−1)558+3r+2 ≤ 118,969,097.

The integer bound uses only the displayed path count in the
input. The presentation and all the matrices are specified by
that input and Section 2 over any field.

## 4. The two sides

On right complexes put T'=−⊗_G U. Set Y_{2n}=Z_n on the A
component, and initially set Y_{2n+1}=L Z_{n+1} on the B
component. Replace the latter by a minimal complex, splitting
off contractible pairs. Thus T'Y₀ is **not** required to be
contractible. Rather (T')²Y₀ is, and we start the sequence
one step earlier with a minimal representative of T'Y₀ if
it is nonzero. After this possible reindexing we have

    Y₀≠0,        T'Y₀≃0,          T'Y_{n+1}≃Y_n.

All are minimal with the same degree bounds and at most
exponential total dimension. These are exactly the hypotheses
of [the splicing calculation](2026-12-24-025821-from-a-wide-self-embedding-to-an-infinite-sequence-of-finite-syzygies.md#5-an-actual-acyclic-complex).
In brief use ⊕ (Y_n⊗_G R)[−n], adding the maps of degree one
from homotopy equivalences Y_n→T'Y_{n+1}. The new terms of
the differential compose to zero by U²=0, and the map from
the reduction to the U-part shifted by one is an isomorphism
on cohomology. Thus the complex is minimal acyclic, starting
at a finite degree, and taking cokernels gives the sequence in
the theorem. The [syzygy spectrum theorem](2026-12-24-010156-the-syzygy-spectrum-of-modules-of-finite-projective-dimension.md)
then gives the interval by the exponential bound.

On the left, U⊗_G− is exact and detects zero, including for
arbitrary modules. The [reduction calculation](2026-12-24-025512-a-missing-extension-class-can-force-the-quotient-to-vanish.md#4-the-two-left-finitistic-dimensions)
uses just these facts. In detail if P is a finite minimal
resolution in the sense of finite length, H_i(G⊗_R P) for i≥2
is U⊗_G H_{i−1}(G⊗_R P). Eventual vanishing forces zero in
all positive degrees. Reduction preserves minimality and detects
zero terms, so the length is at most gldim G. Induction of a
minimal resolution over G attains that dimension.

Finally apply the [adjunction quotient formula](2026-12-24-025337-forcing-an-adjunction-to-be-an-equivalence-computes-the-quotient-by-projectives-and-injectives.md)
on the right. In the quotient of Dᵇ(mod-G) making the adjunction
of T' invertible, the counit for (T')² is also invertible by
composition. On the A component it is the counit for T. Its
cone generates that component by Section 1, so the A component
vanishes. The B component maps into it under T', which is now
an equivalence, so also vanishes. Thus Δ_R=0 by the formula
and duality. The assertion on all Gorenstein-projectives follows
by testing a totally acyclic complex on the projectives and
injectives and hence on every simple, as in [the one-vertex
argument](2026-12-24-045732-one-vertex-preserving-all-long-left-resolutions-and-killing-the-quotient.md).
