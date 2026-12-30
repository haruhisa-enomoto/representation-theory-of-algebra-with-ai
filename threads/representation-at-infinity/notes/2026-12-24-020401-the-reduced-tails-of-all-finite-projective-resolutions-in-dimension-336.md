# The reduced tails of all finite projective resolutions in dimension 336

Date: 2026-12-24T02:04:01+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Continue with R=Γ⋉J over k of characteristic zero, as in the
[test in degrees five and six](2026-12-24-014528-a-finite-projective-dimension-test-and-the-exact-growth-radius-in-dimension-336.md) and the [degree-three extensions](2026-12-24-015054-infinitely-many-independent-syzygy-profiles-at-each-interior-rate.md).
Use left modules and write

    F=J⊗ᴸ_Γ−,         C=Γ⊗ᴸ_R X,          T_n=H_n C,

for a finite X of finite projective dimension. Use homological indices,
so [1] increases them by one. A string Z_j^r of weight j≥0 and length
r≥1 is the Γ-complex of Section 2 of the second reference, with
cohomologies N_j in degrees 0,2,…,2r−2, joined by the volume class
of sl₂. In particular Z_j¹=N_j as a Γ-module.

**Theorem.** The smart truncation τ_{≥7} C is isomorphic in Dᵇ(Γ-mod)
to a finite direct sum of shifts of these strings. Every further
interval truncation just intersects the strings with that interval.
For n≥9, truncating to degrees ≥n gives the same answer as applying
F[1] to τ_{≥7} C and truncating to degrees ≥n. On strings this operation
before the final truncation is

    F Z_j^r[1] ≅ Z_{j−1}^r[1] ⊕ Z_{j−1}^r[2]      for j>0,              (1)
    F Z₀^r[1] = 0.

The multiplicities of all strings on any finite interval are continuous
linear tests on the outgoing Hom profile d_X. We also prove that on a
fixed interval the degree-three attachments change each fixed derived
Hom dimension by only O(1) per string as j tends to infinity.

## 1. A scalar action in the derived category

Let g=sl₂⊕kt and let Ω denote the Casimir H²+2H+4E₋E₊ in this
section. All derived categories of Lie representations allow arbitrary
terms and we restrict the objects under discussion to bounded finite
cohomology. The [degree-three calculation](2026-12-24-015054-infinitely-many-independent-syzygy-profiles-at-each-interior-rate.md) gives a fully
faithful exact functor N on this subcategory for g, using the
Chevalley–Eilenberg differential as a fifth arrow. Its image contains
every bounded Γ-complex whose cohomologies have the form N(V), by
truncation, fullness and closure under cones. Also recall its formula

    F N(L) ≅ N(cone(B_L : U⊗L→U⊗L)),                                  (2)
    B_L=2−t_L−L₀,          2L₀=Ω_L+3−Ω_{U⊗L},

where U has the dual standard action and central scalar one. In
particular the Ω_L in the last equation acts on the second factor.
The operator identity follows by expanding the tensor Casimir,
as in the [arbitrary coefficient calculation](2026-12-24-014005-the-336-dimensional-algebra-has-only-projective-gorenstein-projectives-in-all-dimensions.md).

We need that on every such g-complex L with only the simple type
V_j of sl₂ in cohomology, Ω acts **as a morphism** by j(j+2).
An equality on cohomology alone would not suffice here.

Let P_j=V_j⊗P, where P is the Chevalley–Eilenberg resolution of k over
sl₂, supported in cochain degrees −3,…,0. As in Section 2 of the
degree-three calculation, the inclusion

    k⊕kθ → End•(P_j)

is a quasi-isomorphism of differential graded algebras, where θ has
degree three, dθ=0 and θ²=0. We suppress j on θ. After adjoining
the polynomial variable t the same assertion holds over k[t] for
P_j[t] and endomorphisms over the enveloping algebra of g. Indeed
the terms are finitely generated projective over the enveloping
algebra of sl₂.

A complex L as above can be written with underlying graded module
P_j⊗W and total differential

    d_P⊗1 + 1⊗d_W + θ⊗B                                               (3)

using the graded sign rule, with W finite graded free over k[t] and
B a degree −2 chain map. Here d_P denotes the differential on P_j.
To see this, first realize V_j tensored with k[t]/(f) by the cone
of multiplication by the polynomial f on P_j[t]. These suffice
for all composition factors. One can split by the generalized
Casimir eigenvalues and simple sl₂-types over k, since the highest
weight simples are split and defined over the rationals in this
normalization. More explicitly the highest weight argument in the
two-degree test gives the split list after algebraic closure, and a
highest weight vector generating a given simple submodule can be
chosen over k by solving linear equations over k. On the space
annihilated by E₊ with H-eigenvalue j, t acts linearly. A simple
k[t]-submodule there generates a copy of V_j tensored with that
submodule under the successive lowerings. This proves the assertion
over k without a splitting assumption on the central action.

Now take extensions and the finitely many truncation triangles for L.
At each stage a morphism between two finite iterated cones of shifts
of P_j[t] with entries in the smaller differential graded algebra is
represented by a matrix in that algebra. Indeed filter the Hom complex
of the two triangular sums by target position minus source position
with extra differentials increasing position. On the associated
quotients the comparison is the quasi-isomorphism just given, with
shifts. The source is bounded projective, so degree-zero cohomology
computes derived morphisms. Taking cones stays in the same form.
Separating the scalar and θ entries gives (3), since the square-zero
equation gives d_W²=0 and d_W B=B d_W.

In End•(P_j) write ∂ for the differential and brackets for graded
commutators. Choose a degree −1 endomorphism A with

    ∂A=Ω−j(j+2).

This exists by the scalar action on the resolved module. Then [θ,A]
is a cocycle of degree two, since Ω is central. Choose a degree-one
endomorphism D with ∂D=−[θ,A], by the Ext² vanishing. The degree-four
commutator [θ,D] is zero by the length of P_j. Thus

    A⊗1 + D⊗B

is the required homotopy for (3). This proves the scalar assertion.
Notice that the central polynomial variable itself need not have
scalar action.

## 2. Strings over sl₂ and the effect of transfer

Over sl₂ alone the same construction uses a finite-dimensional graded
k-space W in (3). In that case the object is a direct sum of shifts
of the complexes L_j^r defining Z_j^r before applying N and with
the central action omitted. Here are details of the reduction.

Split the complex (W,d_W) over k into its cohomology and a contractible
complement. The map B is homotopic to its induced map on cohomology
extended by zero. Replacing B by a homotopic map gives an isomorphic
total complex by a change of basis 1+θ⊗A' with A' of degree −3,
taking the sign of the homotopy as needed. Indeed θ²=0 and the
commutator with 1⊗d_W is the required difference times θ up to sign.
Drop the contractible complement. The remaining B has degree −2
on a finite graded vector space, so it is a sum of homogeneous
nilpotent Jordan strings. For instance choose homogeneous bases of
the successive quotients of ker B∩im B^i by ker B∩im B^{i+1}, lift
the bottom vectors by B^i, and use the resulting chains. Independence
follows by applying the highest surviving power of B to a relation
and the dimensions telescope to dim W. This gives precisely the
shifts of L_j^r.

For any g-complex one may first separate the primary types of the
cohomologies for the Casimir and t. Between different types all
derived Hom spaces vanish. On modules this follows by acting with
relatively prime annihilating polynomials in central elements on
both sides of a morphism. Truncation proves the general assertion,
and taking cones therefore splits the complex by types. The same
argument for the Casimir works over sl₂ alone.

Apply this to τ_{≥5} C, which has cohomologies of the form N(V)
by the two-degree test. Lift it to L in the Lie category. There is
no composition factor with sl₂ weight j and central scalar j+2.
For a summand of weight j the complex U⊗L splits by the two possible
weights j+1 and, if j>0, j−1. This follows on composition factors by
the ordinary tensor decomposition of the two-dimensional module
with V_j, also given by L₀ in the two-degree test. In (2) the scalar
Casimir assertion applies to both the input and the output. Hence
L₀ acts in the derived category by −j on the upper summand and j+2
on the lower.

On the upper summand B_L acts invertibly, by the excluded composition
factor. On the lower summand it acts by

    −(t_L+j)=−(t_{U⊗L}+j−1).

Use the model (3) for this lower summand. Multiplication by that
linear polynomial is injective on every term, so its cone is represented
by the quotient complex, where t is strictly the scalar −(j−1).
It has bounded finite cohomology by the cone triangle and only the
indicated lower sl₂ type. Apply the sl₂ decomposition just proved.
The isomorphisms extend with t acting by that scalar, by exactness
of the scalar-action functor. This proves that F(τ_{≥5} C) is a sum
of shifted Z_{j−1}^r. For inputs which are already strings, formula
(1) is exactly the splitting in Section 3 of the degree-three calculation.

The triangle FC→X|_Γ→C→FC[1] induces isomorphisms after truncation
in degrees ≥2 between C and FC[1]. Replacing C in FC[1] by τ_{≥a} C
does not affect degrees ≥a+2, since pd J_Γ≤1. Take a=5 and then a=7.
Truncating a string retains just the successive copies in the interval,
with the same links. Indeed the summands from position i onward form
a subcomplex with exactly the high part of the cohomology, and taking
the quotient cuts off that high part. This proves the two assertions
about the tail. In particular the hypothesis of the [window estimate](2026-12-24-020133-reading-high-syzygies-over-a-square-zero-extension-from-finite-windows.md)
holds with h=7 and labels j by (1) and orthogonality of different
weights.

## 3. Counting the strings

Use the following numbers for n−2r+2≥7.

    U_{j,r}(n) = number of weight-j strings covering
                 n−2r+2, n−2r+4, …, n,      r≥1, j≥0.

All indices are in homological degree. The r positions must lie
in one string. Put W=τ_{[n−2r+2,n]} C. Then

    4 U_{j,r}(n)
      = Σ_i (hom(W,Z_j^r[i]) − hom(W,Z_j^{r−1}[i])),                  (4)

where hom is dimension in the derived category and Z_j⁰=0. Indeed
the total Hom from a string of length a into all shifts of the test
of length d at that weight is 4 min(a,d), by formula (2) of the
degree-three calculation evaluated at 1. Only strings of length
exactly r in this truncation can contribute to the difference and
they must cover both ends. This also proves that the counts are
intrinsic. In any finite interval, differences at its ends recover
the number with each **exact** bottom and top by inclusion-exclusion
at distance two, omitting extensions outside the interval.

The sum in (4) uses finitely many shifts bounded in terms of the
interval and test. It is continuous linear in d_X by Section 3 of
the window estimate. The same is true of

    t(n)=|T_n|/16 = Σ_{j≥0}(j+1) U_{j,1}(n)          (n≥7)              (5)

on actual modules. Here and below |−| is k-dimension. The left
side gives the continuous extension on the closed cone K_f of finite
projective dimension profiles. There may be a **deficit** on the
right in a limit, since the weights can escape. The unweighted
sum remains continuous as its tail starting at j=m is bounded by
t(n)/(m+1).

All the following identities or inequalities pass to K_f, as they
use either finitely many tests or this controlled tail. Increasing
n by one is the same as applying the indicated test to S d_X, by
the reduction of the syzygy triangle in positive homology. Whenever
n−2r+2≥9,

    U_{j,r}(n)=U_{j+1,r}(n−1)+U_{j+1,r}(n−2).                          (6)

This is (1) with the comparison of truncations. For n≥9, summing
before passage to a limit gives

    t(n) = t(n−1)+t(n−2) − Σ_{j≥0} (U_{j,1}(n−1)+U_{j,1}(n−2)).         (7)

Consequently the deficit in (5) satisfies the Fibonacci recurrence
without a subtraction term. Also on K_f the ordinary mass satisfies

    (Sⁿ d)(DR) ≤ K Σ_{i=0}⁴ t(n−i)                  (n≥11)               (8)

with fixed K, by (3) of the window estimate and the surjection
of the n-th projective term onto the syzygy.

## 4. What is lost when the weight escapes?

Fix a bounded finite Γ-complex Y and a finite homological interval.
For a weight-j string shifted into this interval, we claim

    hom(Z_j^r[a],Y) = Σ_{i=0}^{r−1} hom(N_j[a+2i],Y) + O(1),            (9)

with a bound independent of j. Moreover hom(N_j[b],Y)/(j+1)
has a limit as j→∞ for every fixed b.

Use the projective complex P(j) of N_j from (E3) of the
[source audit](../../openai-homological-counterexample-audit/notes/2026-10-19-111823-gamma336-elementary-proof-audit.md).
Its term in degree p=0,…,4 is Γe_{4−p}⊗V_j, with differential

    d(β⊗v)=βs⊗v−Σ_x βx⊗ρ(x^∨)v.

Here s is the fifth arrow and x ranges over e,f,h,z. Right
multiplication by efh with identity coefficient defines a degree-three
cocycle Θ on this complex, zero when p<3. Indeed s anticommutes with
efh by d₀(efh)=0 and the other letters anticommute as well.
Its class is nonzero by composing with the augmentation. In the Lie
cochain description this is the volume form times the identity,
detected by the trace and restriction to sl₂. By full faithfulness
it spans Ext³_Γ(N_j,N_j), since the corresponding group of Lie algebra
extensions is one-dimensional by the Chevalley–Eilenberg calculation.

Thus a model for Z_j^r uses P(j)[2i] and the extra entries Θ to
the next summand. For detail, the square condition holds since Θ²=0.
Both this model and Z_j^r have nonzero successive attaching classes,
the latter by the construction with θ over sl₂ and restriction
back to sl₂. To see uniqueness, attach the lowest cohomology
to the higher part. After shifting the lowest position to zero,
maps from N_j to the higher part shifted by one are determined
bijectively by their projection to N_j[3]. The remaining terms
start in degrees ≥5 after the shift, so vanishing follows in both
needed degrees by global dimension four. Scaling the new summand
matches the two nonzero classes. Induction proves the assertion.

Write v_i for the standard weight basis, 0≤i≤j, let U v_i=v_{i+1}
with zero at the end and let Π_j project to the last basis line.
For the raising operator E v_i=i v_{i−1},

    [E,U]=1−(j+1)Π_j.

On P(j) let H be right multiplication by fh with coefficient U,
of degree two. Directly, using d₀(fh)=0, central action by a scalar
and the two repeated exterior letters,

    d H − H d = −Θ + (efh)⊗(j+1)Π_j.                                 (10)

The formula includes the end terms by zero extension. Place H in
the position from summand i to i+1 in the shifted sum, now as
a degree-zero map, and write H' for their sum. Then 1+H' is
invertible since (H')²=0. Comparing the twisted differential after
this change of basis with the untwisted differential leaves only
entries of bounded rank by (10), since Θ H=0. After applying Hom
into Y the same bound holds, with a constant depending on Y and
the interval. For example a map factoring through a bounded
dimensional image gives a map on Hom of bounded rank by the
dimension of all k-linear maps on that image into a term of Y.
Adjacent ranks determine cohomology, proving (9).

The limit for a single N_j follows from the [skew Laurent rank
calculation](2026-12-24-010332-the-golden-ratio-and-a-division-ring-for-the-lowering-modules.md) applied to the fixed matrices of Hom(P(j),Y).
One may also take the ordinary outgoing Hom limits there and use
an injective resolution over Γ for the fixed test, since ordinary
Hom between inflated modules is unchanged.

It follows that on K_f all fixed derived Hom dimensions out of
a finite window in degrees ≥7 are determined by (4) and (5) with
the **left side** retained in (5). Here is a direct justification.
Write the value on actual modules as a sum over the strings in
the window. At a position b with large weight j replace the
contribution in (9) by (j+1) times the limiting single-copy
value at b. The error for weights j≥m is bounded by ε_m times
the sum of t(b) in the window, with ε_m tending to zero. There
are only finitely many possible positions and lengths. Below m
the exact multiplicities are known by (4). Above it, at each
position the total weight is t(b) minus the finite weighted
sum below m. These approximating formulas and error bounds pass
by continuity to K_f. Taking m to infinity proves the assertion,
including any deficit in (5).

In particular two full orbits on K_f agreeing at all times on
these numbers agree on **every** ordinary Hom test by Section 5
of the window estimate.
