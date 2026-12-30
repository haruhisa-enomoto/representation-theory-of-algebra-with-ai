# The first cohomology degree and the exact minimum size of a witness

Date: 2026-12-24T15:42:22+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

When an entire subcategory of the derived category has been
prescribed, its modules have the expected sizes in the output.
Could one get much smaller witnesses by using complexes, lifting
with a nonzero functional or translating in the stable category?
We show that the minimum is preserved **exactly**, including in
the symmetric construction. The proof finds the first cohomology
degree of the reduction of a stable object by looking for a
single simple in its complete resolution.

## 1. Statement

Use the [selection theorem](2026-12-24-152915-selecting-the-category-of-exceptions-by-an-enumerable-list-of-maps.md)
with empty list of extra shifts, so the sections are inflation.
Suppose the selected category 𝒟 in Dᵇ(C-mod) is given by
cohomology in a wide subcategory 𝒜 of C-mod. This holds, for
example, for any list of tests by projective maps there.
Write |−| for k-dimension and

    d=min{ |U| : 0≠U∈𝒜 },

with value ∞ when 𝒜=0. Take the isolated simple S over K as
there, with the additional harmless size condition

    |top P_i| > dim C                  (i≥1)                           (1)

on the terms in its minimal projective resolution. For the
program version this holds by choosing the multiplicity b>dim C,
since the first projective after the source in the auxiliary
resolution has at least b top copies and subsequent ones grow
by b each step. In the two-vertex case one can use more than
dim C arrows at the source instead of one and retain the same
large loop count. Both choices satisfy
[the isolation hypotheses](2026-12-24-134025-isolating-one-injective-simple-and-every-term-of-its-resolution.md#1-construction-and-result).
The tensor product with the other marked simple and induction
to the sink retain at least these top sizes.

Consider the following lists of finite nonprojectives.

1. Over the ordinary output B, all M with Ext_B^{>0}(M,B)=0.
2. Over the symmetric output R, all M with a(M)=0, meaning
   the marked projective Rc eventually disappears from the
   minimal projective resolution.

On each list the minimum dimension is **d**. The modules at
the minimum are precisely the inflations of U∈𝒜 of dimension d
when d is finite. In particular if one such U has no positive
self-extensions, the same minimum holds for Auslander–Reiten
witnesses in both cases, and thus for Tachikawa II in case 2.
The assertion for infinite d is that the lists are empty.

There is also a formula for every nonzero projective-free
module M in case 2. Let (X,ξ) be its pair in the selection
theorem and l the least degree with H^l(X)≠0. Write T for
the marked simple at c, t_j for the multiplicity of Rc in
the projective cover of Ω^j M for j∈ℤ, and V for the right
A-module in that theorem, A=K⊗C. Then

    max { j : t_j>0 } = −l−2,
    t_{−l−2} ≥ dim Hom_A(DV,S ⊠ H^l(X)) ≥ |H^l(X)|.                    (2)

In both lists in fact |M|≥|H^l(X)|, strictly if l≠0. At
equality M is the inflation of H⁰(X), with zero functional
in the symmetric case.

## 2. The ordinary case and a size estimate

Here and below remove projective summands first. Write F for
a minimal projective complex over A representing S ⊠ X. If Q
is a minimal bounded-above finite-term projective complex for
X over C then F is the total complex of P ⊠ Q where P is as
in (1), in cohomological degrees −i. It is minimal by the
radical formula in [the prescription proof](2026-12-24-144126-prescribing-the-category-of-modules-of-infinite-grade.md#2-the-triangular-algebra).
In particular for l>0, the term F⁰ has top of dimension
strictly greater than |H^l(X)|. Indeed it contains P_l ⊠ Q^l,
and |Q^l|≤(dim C)|top Q^l| by taking generators. Apply (1)
and |Q^l|≥|H^l(X)|.

For B a nonprojective on the list comes from nonzero X
with l≥0. The actual projective-free module is the last
cokernel through degree zero in B e⊗_A F, where e is the
old idempotent. This induction is minimal with unchanged
old tops. For l>0 the preceding estimate applies. For
l=0 the cohomology of degree zero injects into the
cokernel and is the inflation of H⁰(X). This proves the
claim, including equality, by
[the cut through degree zero](2026-12-24-144126-prescribing-the-category-of-modules-of-infinite-grade.md#6-from-the-derived-category-back-to-syzygies).

## 3. A cut of a symmetric lift with prescribed first degree

First suppose l=0 in case 2. By the [description of the
lifts](2026-12-24-143800-a-functional-on-degree-minus-two-maps-classifies-the-lifts-of-a-resolution.md#2-complexes-on-a-tail)
the given pair is represented sufficiently far to the left
by projective terms R e⊗_A F^i with differential d_F+z.
Here z^i:F^i→νF^{i+1}, νF=DA⊗_A F, satisfies

    z^{i+1} d_F^i = −ν(d_F^{i+1}) z^i.                                (3)

For the statement about all functionals it is important
to keep z. We extend the representative through the map
from degree zero to degree one. Given z^i for i<0 the
right side of (3) kills ker d_F^i by exactness at i and
the preceding equation. It therefore prescribes z^{i+1}
on im d_F^i, and this extends to F^{i+1} by injectivity
of νF^{i+2}. The last use of this argument is at i=−1.
There is no extension assumption across the cohomology
at degree zero.

Write G^i for the indicated R-projectives and ∂ for this
differential. The c-part is V⊗_A F, exact in all degrees
by the selection theorem. The e-part is an extension of F
by νF, which is also exact in the latter term since S has
infinite grade. Thus G is exact in degrees <0 and in
degree zero its cohomology is exactly the inflation of
H⁰(X). Indeed the latter is read by reduction onto F, an
isomorphism on cohomology there with c-part zero. This
uses the same [two component calculations](2026-12-24-142656-one-extra-vertex-for-the-four-tests-of-total-acyclicity.md#3-actual-complexes-and-exact-windows)
as in constructing the lifts.

Set N=coker(∂^{−1}). Its resolution is minimal since the
additional matrix entries in DA are radical. It has the
given pair by its unchanged tail. There is no projective
summand. Otherwise projecting to that summand would give
a split surjection on G⁰ killing ∂^{−1}. Reduction along
R→A retains a nonzero projective in that summand since G⁰
is in add(Re). Hence the surjection after reduction would
split onto a nonzero projective and kill d_F^{−1}. It must
factor through d_F⁰ by exactness of Hom_A(F,A). This is
impossible by minimality. Thus N≃M and we have an ordinary
short exact sequence

    0 → j H⁰(X) → M → U → 0,              U ⊆ G¹,                      (4)

where j is inflation. In particular |M|≥|H⁰(X)| and
equality forces the stated inflation. We have t_j=0
for j≥0 and t_{−1}=0 as well. Indeed T is absent from
the socle of the two ends of (4), since G¹ is old and
R is symmetric. Now

    Ext¹_R(T,j H⁰(X)) ↪ Ext¹_R(T,M)

since Hom_R(T,U)=0. The space on the right has dimension
t_{−2}, by the minimal injective resolution. The left
space is

    Hom_R(rad Rc,j H⁰(X)) ≃ Hom_A(DV,S ⊠ H⁰(X)).

For the isomorphism the e-part of rad Rc is eRc=DV,
the c-part acts into zero, and (eRc) rad(cRc)=0 by the
construction. Thus any indicated A-map works and no other
data are needed. Since V contains DA the dimension is at
least |H⁰(X)|. This proves (2) at l=0.

## 4. All translates

For arbitrary l apply §3 to Ω^{−l} M. Its reduction is
X[l], with first cohomology in degree zero. The index shift
gives (2). When l>0, M is the l-th syzygy of the module
in §3, so the same induced projectives through degree zero
are still minimal terms of its resolution with the new
indices. In degree zero it has top of dimension |top F⁰|
for the original X. The estimate of §2 applies.

For l<0 put q=−l−2≥−1. In the complete minimal resolution,
the [loop inequality](2026-12-24-134900-adding-loops-at-one-socle-gives-a-common-limit-for-syzygies.md#3-eventual-surjectivity)
gives t_{j−1}≥r t_j−t_{j+1} with r≥3. Starting at q,
where t_{q+1}=0, it implies t_{−1}≥t_q. The socle of M
therefore contains at least |H^l(X)| copies of T.
Equality in |M|≥|H^l(X)| would force M to be a sum of
T, excluded by a(T)>0. This gives the strict inequality.

All U of minimum size in 𝒜 do occur by the inflation
assertions of the selection theorem. Projective summands
can only increase dimension. Outside a=0 every nonprojective
in case 2 has nonzero self-extensions in all large degrees,
so the claims on counterexamples follow too.
