# A radical-length criterion for a finite strict τ-category to be abelian

Date: 2026-12-16T14:27:06+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. A one-sided equality

Let C be an idempotent-complete Hom-finite R-linear strict
τ-category of finite type, with R commutative Artinian. Use the
τ-projective and τ-injective labels P and I. Thus in the two-sided
mesh convention the first maps are monic and the second epic on
paired meshes. Projective sinks are monic and injective sources
epic, with zero as the missing term. There may be objects in both
boundaries. Put V = ind C, N = V ∖ P, J = rad C, and

    d_p = max{j : J^j(p,−) ≠ 0},           p ∈ P.

These are the Loewy lengths of the covariant representables at
projectives, minus one. A degree-zero identity is allowed.

**Theorem.** One has

    Σ_{p∈P} d_p ≥ 2|N|.                                               (1)

The following conditions are equivalent.

1. C is abelian, equivalently the module category of a
   representation-finite Artin algebra.
2. Equality holds in (1).
3. Every i in I occurs at the last layer out of *some* p in P,
   that is, J^{d_p}(p,i) ≠ 0 for that p.
4. The corresponding equality in the opposite category holds.

In fact the excess in (1) is at least the number of i missed in
condition 3. It is a length at infinity on the projective line (§3).
In the abelian case there is exactly one last-layer target per p,
giving the usual Nakayama matching. For a simple s with projective
cover p_s and injective envelope i_s the common integer is

    d_{p_s} = depth(p_s → s → i_s)
            = depth(p_s → s) + depth(s → i_s).                       (2)

This gives another proof of [the sum of depths](2026-12-16-135614-the-defect-subbundle-on-the-projective-line.md#4-one-system-of-coordinates-for-all-ideals).
The criterion uses just one integer per projective. In particular
if C is nonzero, its radical nilpotency index L satisfies

    |V| ≤ (L+1)|P| / 2,

with equality exactly in the abelian case when all d_p are L−1.

The hypothesis has standard alternative formulations. For example
one can use finite-type torsionfree classes containing the regular
module or finite almost abelian categories in the given Artin
setting, by [Iyama's realization theorem](https://arxiv.org/abs/math/0307392v1),
lines 453–467.
We use the abelian characterization in the same source below.
For comparison, [the strict τ-category count for magnitude](../../magnitude-module-categories/notes/2026-09-12-190320-magnitude-of-finite-tau-categories.md)
(proved/agent) uses the sum of the entries of the inverse at one.

## 2. The boundary block

Use normalized radical-layer matrices H(z), with row the source,
column the target, and coefficient the R-length of the layer
divided by √(c_x c_y), where c_x is the length of the residue
division ring. Use M for its degree-one coefficient and U e_y =
e_{τy} on N, zero on P. Then

    K(z) = 1 − zM + z² U,        K(z) H(z) = H(z) K(z) = 1.

In fact the graded meshes are exact presentations of the radicals,
with the first maps still monic, by [Iyama, *τ-Categories I*](https://doi.org/10.1007/s10468-005-0968-5),
Theorem 5.2 (text, lines 1017–1052).
Rotation and the scaling across a nonempty mesh use the usual
residue-ring identification. The first and last terms of a
paired mesh have equal c by lifting scalars along the nonzero
middle and using minimality. Equivalently use the AR species of
the τ-category, ibid., §9.
Both matrices are polynomial, with constant term one, so
both determinants are one.

Write K* = K(z⁻¹)ᵗ, and likewise H*. By rotation

    K e_y = z² K* e_{τ y}                    (y ∈ N).

Consequently H* K has z² times a permutation in rows V ∖ I,
columns N, and zeros in rows I, columns N. Put

    A = (H K*)_{P,I},                 A⁻¹ = (H* K)_{I,P}.

These are inverse blocks by triangularity. In particular

    det A = ± z^{2|N|},            A_{p,i} = H_{p,i} − z⁻¹ Σ_x M_{i,x} H_{p,x}.
                                                                         (3)

At row p the highest possible degree in A is d_p, with
coefficient H_{d_p}(p,i). This proves (1). That last layer has
only injective targets, since a noninjective has monic source,
whose composition would continue any nonzero map. The dual
argument gives projective sources at the last layer into each
object.

Here is also a minors form of (3). The two bases of solutions
to the paired equations are related by

    H(z)_{P,−} = A(z) H(z⁻¹)_{−,I}ᵗ.                                  (4)

Indeed insert K* H* = 1 on the right. Taking any |P| columns T
gives

    det H(z)_{P,T} = ± z^{2|N|} det H(z⁻¹)_{T,I}.

Use fixed orders of P,I and the same order of T on both sides.
The same block proof works with arbitrary pair degrees n_y and
unimodular polynomial K satisfying mesh reversal. Then replace
2|N| by Σ n_y.

## 3. The excess on the projective line

Homogenize K to Kʰ = s²1 − stM + t²U as before. On the real
projective line put

    ℋ = ker( (Kʰ_{−,N})ᵗ : 𝒪^V → 𝒪(2)^N ).

The map is onto. At finite z = t/s this follows by unimodularity,
and at infinity by the distinct leading coordinates τy.
Thus ℋ has rank |P| and degree −2|N|. On the finite chart the
transposed projective rows of H are a frame. On the other chart
the injective columns evaluated at z⁻¹ are a frame by rotation.

Homogenize each projective row to its own degree d_p. We get

    0 → ⨁_{p∈P} 𝒪(−d_p) → ℋ → 𝒬 → 0,

where 𝒬 is supported at infinity and has length Σ d_p − 2|N|.
Its fibre there is the cokernel of the last-layer vectors in the
injective coordinates. In particular the length is at least the
number of injectives absent from all these vectors. This proves
2 implies 3 and the extra bound of §1.

For example take the additive path category on one vertex with a
single arrow to each of r distinct leaves, r ≥ 1. All sink and
source sequences have zero missing terms and are strict, as seen
by factoring paths. There are no paired meshes. Only the central
vertex contributes to (1), with d = 1, while the opposite excess
is r. So the two excess lengths can differ.

## 4. Why covering the injectives suffices

For a short argument use Iyama, lines 438–444 and 677–699.
Condition 3 makes the source at each i nonmonic. At i with nonzero
source, the Nakayama-pair criterion gives a Nakayama mate outside
the projectives, since the infinite radical is zero. This is
precisely condition (4) of the abelian realization theorem there.

Here is also a proof that 2 implies 1 directly from the boundary
matrix. It explains how equality creates positivity. Set w = z⁻¹,

    B(w) = diag(z^{−d_p}) A(z),           D(w) = B(w)⁻¹.

B is polynomial and B(0) is the nonnegative matrix of last layers.
Its determinant is constant under condition 2 by (3), so D is also
polynomial. Every positive-degree coefficient of D is nonpositive.
Indeed

    D_{i,p}(w) = w^{−d_p} ( H(w)_{p,i} − w⁻¹ Σ_x M_{x,p} H(w)_{x,i} ).

The first term contributes only up to degree zero by definition of
d_p. Write D = D(0) − D₊ with D₊ coefficientwise
nonnegative and zero at zero. Then

    B = B(0) + B(0) D₊ B

is coefficientwise nonnegative by recursion. In particular A(1)
is nonnegative and invertible. Weight the rows of H(1) on P by
√c_p and multiply the resulting vector at x by √c_x, obtaining

    l(x) = Σ_p length_R C(p,x).

This is positive by the last-layer observation of §2. It is right
additive by HK = 1. Rotation gives left additivity away from
injectives, and on injectives the defects are strictly positive
by the block A(1). The conversion from normalized to actual
multiplicities uses √c_x at each vertex. Thus the additive
function criterion (5) of the same realization theorem applies.

## 5. The abelian boundary

Suppose C = mod Λ. Write a_s,b_s for the two depths in (2). The
matrix H on rows p_s and simple columns is diagonal, with entries
z^{a_s}. Its counterpart on simple rows and columns i_s has entries
z^{b_s}. Indeed the only maps are those given by the corresponding
division rings and each nonzero such map has the same depth. Apply
(4) at these columns. In the matched orders,

    A = diag(z^{a_s+b_s}),       H_{p_s,x}(z) = z^{a_s+b_s} H_{x,i_s}(z⁻¹).
                                                                         (5)

This shows that d_{p_s} = a_s+b_s and proves equality in (1) by
(3). The nonzero composite through s has at least this depth and
hence exactly this depth. The opposite argument proves the
equivalence with 4.

In fact the reciprocity in (5) is a perfect pairing by composition
in gr C. This category is again a module category, with the same
labels for simples, covers and envelopes, by
[the AR grading result](2026-12-16-142215-ideal-multiplication-survives-passage-to-the-ar-grading.md#3-the-associated-graded-category).
Take an R-linear functional with values in the injective
cogenerator of R on gr C(p_s,i_s) supported at degree d_{p_s},
nonzero there. The degree d_{p_s} space consists of the maps
through s by (5), since these already have the full length c_s.
Every nonzero f : p_s → x in gr C has a composite into i_s
on which the functional is nonzero. The image of f has simple
top s, so use its quotient to s followed by the inclusion into
i_s, adjusting by the division ring, and extend by injectivity.
Dually lift from p_s through the image of any nonzero map x → i_s.
For homogeneous f only the complementary degree contributes.
This proves the perfect Artin-dual pairings.

The nilpotency index in this case is 1 + max_s d_{p_s} for a
nonzero category, by extending the last-layer observation to
all columns. The maximum-depth formula for the composites through
simples is classical. See [Diyanatnezhad–Nasr-Isfahani](https://arxiv.org/abs/2207.04225v2),
lines 582–586 and 694–720,
including their references to Chaio–Liu. Here (1) uses the **sum**
and supplies the converse characterization.

## Canonical implications

At a strict finite τ-category the homogenized paired equations
supply the one-sided excess and the abelian criterion. In the
abelian case the entire boundary transition is diagonal, giving
both the degree sum and the graded duality (5).
