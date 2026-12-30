# Testing the two directions by the growth of a simple module over symmetric algebras

Date: 2026-12-16T14:15:51+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Take any basic finite-dimensional algebra Γ of finite global
dimension over a field k, with nonempty marked set J and nonempty
complement K as in the [two finite tests](2026-12-16-141033-two-finite-tests-on-the-vertices-of-an-algebra-of-finite-global-dimension.md).
Let e be the sum of the marked idempotents, R=eΓe, U=Γe and
c=dimₖ R. Assume (I), that the injective resolutions of the marked
projectives use only marked injectives. Add one source, with
r copies of U as its radical, and take the symmetric trivial
extension:

    B_r = [ Γ   U^r ],           Δ_r = B_r ⋉ D B_r          (r≥1).
          [ 0    k  ]

Write σ for the new simple, X for any old simple on K, inflated
to these algebras. Write S for Serre duality on Dᵇ(Γ-mod).
Resolutions are minimal. Count multiplicities by vertex, including
the new one. Syzygies use Δ_r, negative powers use cosyzygies.

**Theorem.** The projective multiplicities at every step of the
resolution of X are independent of r and the new vertex never
occurs. Thus Ext^n_{Δ_r}(X,σ)=0 for every n≥0. In the other
direction there is a dichotomy.

1. If e S^{−j}X=0 for every j≥0 then the injective multiplicities
   too are unchanged from Γ⋉DΓ, with no new vertex. In particular
   Ext^n_{Δ_r}(σ,X)=0 for every n≥0.
2. Otherwise set

       b_n(r) = dimₖ Ω^{−n}_{Δ_r} X,        f_n(r) = dimₖ Ext^n_{Δ_r}(σ,X).

   For either d_n(r)=b_n(r) or d_n(r)=f_n(r)+f_{n+1}(r),

       lim_{r→∞} (1/r) liminf_{n→∞} d_n(r)^{1/n}
        = lim_{r→∞} (1/r) limsup_{n→∞} d_n(r)^{1/n} = √c.             (1)

   In particular for sufficiently large r the negative side of
   the complete resolution grows at an arbitrarily large exponential
   rate, with a lower bound in **every** sufficiently late degree.
   For the mixed extension groups the assertion uses adjacent pairs.

The first case holds for every X on K exactly when id(R_R)<∞.
In the ordinary resolutions of the five-level examples the second
holds for every X on K. There the positive growth rate for the
ordinary dimensions of the syzygies is the fixed λ^{1/(d+1)}
of [the syzygy formula](2026-12-16-141312-the-coherent-category-inside-a-symmetric-stable-category.md), whatever r.
This separates the two rates for a **simple** over a connected
symmetric algebra. For comparison, see
[Jørgensen–Şega, Asymmetric complete resolutions and vanishing of Ext over Gorenstein rings](https://arxiv.org/abs/math/0510644v1),
local arxiv-source.tex lines 179–193, for the phenomena of
asymmetric growth and one-way Ext vanishing over commutative
Gorenstein rings.

## 1. The old and new components of an inverse Serre step

A B_r-module is a triple (Z,V,u:U^r⊗ₖV→Z) with Z a Γ-module.
The old projectives are the triples (P,0); the new one is
(U^r,k,1). Thus old projective resolutions still work, and the
new simple has projective dimension one. In particular the global
dimension is bounded independently of r. The old injectives are

    (I, Hom_Γ(U^r,I), ev),

and the new one is σ=(0,k). The formulas follow by the respective
evaluation adjunctions. Denote Serre duality over B_r by S_r.

For any complex Y=(Z,V,u), write (Z',V',u') for S_r⁻¹Y. There are
triangles

    V' → V → (e Z)^r → V'[1],
    U^r⊗ₖV' → Z' → S⁻¹ Z → (U^r⊗ₖV')[1].                              (2)

Indeed V'=RHom_{B_r}(σ,Y) by Serre translation of the new
projective. Use the resolution of σ. For the second triangle
apply derived Hom into Y from the short exact sequence with middle
term the old injective displayed above, subobject (I,0) and
quotient σ⊗ₖHom_Γ(U^r,I). Take I=DΓ with its full endomorphism
action. The dual of Hom_Γ(U^r,DΓ) is U^r. This proves the
triangle as complexes of Γ-modules, including its functorial
action.

Let 𝓦 denote the complexes supported on K. By (I), S𝓦⊂𝓦.
Moreover S_r carries (Z,0) to (SZ,0) for Z∈𝓦. On the old
components this follows by testing against the old projectives,
and on the new component by the vanishing of RHom_Γ(Z,U):
indeed the maps from (Z,0) into the new projective are computed
by the old projective resolution and give r copies of this
complex. The assertion for complexes follows by the same bounded
projective calculation.

For any inflated B_r-modules Y₁,Y₂ the [weight formula](2026-12-16-141312-the-coherent-category-inside-a-symmetric-stable-category.md#1-the-syzygy-calculation)
gives

    Ext^n_{Δ_r}(Y₁,Y₂) =
        ⊕_{j=0}^n Hom_{D(B_r)}(S_rʲ Y₁,Y₂[n−j])
      = ⊕_{j=0}^n Hom_{D(B_r)}(Y₁,S_r^{−j}Y₂[n−j]).                 (3)

Use the first line with Y₁=X. All powers are old by the previous
paragraph. Maps to old simples are the original ones, and those to
σ vanish. This proves the assertion on projective multiplicities
over any field, dividing dimensions by the endomorphism dimensions
of the corresponding simples if necessary.

Set (Z_j,V_j,u_j)=S_r^{−j}X, starting at Z₀=X,V₀=0. In case 1,
(2) gives V_j=0 and Z_j=S^{−j}X throughout, as well as zero maps
from σ to those powers. Now use the last line of (3) to get the
assertion on injective multiplicities. Conversely if case 1 holds
on the simples of K, S⁻¹𝓦⊂𝓦 by generation by those simples. This
is equivalent to (P), hence to finite right regular dimension
for the corner, by the two finite tests. The failure for all the
chosen simples in the examples already occurs at j=1.

## 2. Estimates by total degree

In case 2 use the sequences

    z_n = Σ_{j≥0} dim H^{n−j} Z_j,
    a_n = Σ_{j≥0} dim H^{n−j} e Z_j,
    v_n = Σ_{j≥0} dim H^{n−j} V_j.

These are zero at negative indices, since the inverse Serre
functor RHom_{B_r}(D B_r,−) preserves the nonnegative aisle
in the sense of cohomology in degrees ≥0. Each sum is finite.
In particular (3) gives

    a_n = dim Ext^n_{Δ_r}((U,0),X),       f_n(r)=v_{n+1},             (4)
    z_n+v_n = dim Ext^n_{Δ_r}(B_r,X),

the middle formula by RHom(σ,S_r^{−j}X)=V_{j+1}.

Write u=dim U, g=gl.dim Γ. For a constant C independent of r,
and all n≥1, the two triangles give

    r a_{n−2} − v_{n−2}  ≤ v_n ≤ r a_{n−2} + v_{n−1},
    r c v_n − C Σ_{l=2}^{g+2} z_{n−l} ≤ a_n
                   ≤ r c v_n + C Σ_{l=1}^{g+1} z_{n−l},
    z_n ≤ r u v_n + C Σ_{l=1}^{g+1} z_{n−l}.                          (5)

Indeed H^q(S⁻¹Z_j) has dimension bounded by C times the sum
of the H^{q−i}(Z_j) dimensions for 0≤i≤g. This follows by
filtering a fixed projective resolution of DΓ. In the second
triangle the lower bound subtracts the incoming cohomology
of S⁻¹Z_j one degree earlier. Applying e multiplies the V'
term by r c. In the first triangle the term (e Z_j)^r enters
V_{j+1} one cohomological degree later, thus two degrees later
after allowing for the change of j. This proves (5).

There is a first positive index N with a_N≠0, independent of r.
In fact the initial inverse steps through the first nonzero
e S^{−j}X are unchanged by (2). Hence some a_n is nonzero
at a bounded index. To see independence of the **first** total
degree, compare (2) in degrees q with j+q≤n. If all earlier
a_l vanish, the first line of (5) gives v_l=0 through n+1.
For j+q≤n the second triangle then compares the cohomology
of Z_j and S⁻¹Z_{j−1} isomorphically. Induct on j using the
fixed resolution of DΓ, or use the natural successive comparison
maps Z_j→S^{−j}X: each of their cones vanishes in degrees
q with q+j≤n, since the removed summands U^r⊗V_j have
vanishing cohomology through total degree n+1, and S⁻¹
preserves lower bounds. Thus N is also the first total degree
for the unextended algebra. Through N+1 all z_l are uniformly
bounded by the last line of (5), since v_l=0 there.

## 3. Lower bounds without losing degrees

Group n=N+2s and n+1 into pairs, s≥0, denoting the sums by
A_s,V_s^Σ,Z_s^Σ for a,v,z respectively. In this section V_s^Σ
and Z_s^Σ are numbers, distinct from the complexes of §1.
Use the same grouping at negative s for the initial terms.
Then V_0^Σ=0, A₀≥1. For a constant C₁, for s≥1,

    V_s^Σ ≥ r A_{s−1} − V_{s−1}^Σ,
    A_s ≥ c r V_s^Σ − C₁ Σ_{l=1}^{g+2} Z_{s−l}^Σ,
    Z_s^Σ ≤ C₁ (r V_s^Σ + Σ_{l=1}^{g+2} Z_{s−l}^Σ).                 (6)

For the last inequality substitute the bound at the first member
of the pair into the inequality at the second, as the latter
can use the former. The lower bound for a never needs a z from
the same pair.

There are constants D,L independent of all sufficiently large r
such that for s≥1

    A_s ≥ (c r²−L) A_{s−1},     r V_s^Σ ≤ (2/c) A_s,    Z_s^Σ ≤ D A_s.   (7)

Indeed choose D exceeding 2C₁/c+1 and covering the initial
Z_s^Σ, s≤0. Assuming (7) at earlier positive stages, the sum of
the old Z terms in (6) is bounded by (g+2)D A_{s−1} by
monotonicity, including the initial terms. The first line gives

    V_s^Σ ≥ (r−2/(cr)) A_{s−1}.

Thus the second proves the first bound of (7) with
L=2+C₁(g+2)D. It also gives the second bound for large r.
The third line of (6) now gives the last bound of (7), since
A_{s−1}/A_s≤1/(c r²−L). This closes the induction.

The lower exponential bound for the v sums therefore holds on
the displayed pairs. It holds on the intervening pairs too.
In fact if n=N+2s and v_{n+1} is less than half the pair sum,
then v_n is at least half and (5) gives

    v_{n+2} ≥ (c r²−1) v_n − C r Σ_{l=2}^{g+2} z_{n−l}.

The sum is at most (g+2)D A_{s−1} for s≥1. The preceding
lower bound for V_s^Σ shows that for large r the right hand side
is at least half the pair sum. This gives the lower exponential
bound √(c r²−L) for the liminf for f_n+f_{n+1} by (4).
For the dimensions b_n use a_n≤u b_n for n>0 by stable Hom
into cosyzygies. Two adjacent b_n bound one another up to
constants depending on r, by the projective covers and injective
envelopes in a minimal complete resolution. Thus (7) gives the
same lower exponential bound in every sufficiently late degree.

## 4. The upper rate

Fix θ>√c. Choose constants B>1/θ² and D₁>u B with c B<1.
For all sufficiently large r, put t=θr. By (5), for a fixed
large C₂,

    a_n ≤ C₂ t^n,        v_n ≤ (B/r) C₂ t^n,        z_n ≤ D₁ C₂ t^n.

Indeed first prove the v bound at n by induction using
1/θ²+B/t≤B. Then the other two follow since
C D₁ Σ_{l≥1} t^{−l} tends to zero, and the degree zero bounds
hold by the initial choice. This proves the upper estimate for
the f sums. For b_n, resolve each simple B_r-module by finite
projective B_r-modules and inflate those sequences to Δ_r.
The long exact sequences bound the extension dimensions from
the simples by finite linear combinations of shifts of z_n+v_n
by (4), with constants allowed to depend on r. These extensions
count the indecomposable terms of the minimal injective resolution
of X up to the fixed simple division ring dimensions. Each
cosyzygy embeds in the corresponding term. Thus the upper
exponential rate is at most θr for b_n as well. Letting θ decrease
to √c proves (1).

Finally in the five-level case the positive syzygy formula
persists for Δ_r since S_r acts on the supported modules in
exactly the same way, and the graded triangle works for B_r.
This proves the stated positive rate. The construction made
no change to Γ or to the embedding, only adjoining a source
before taking the symmetric trivial extension.
