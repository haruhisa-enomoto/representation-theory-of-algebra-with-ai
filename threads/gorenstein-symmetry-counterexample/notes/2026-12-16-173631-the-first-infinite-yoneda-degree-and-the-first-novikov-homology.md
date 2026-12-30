# At the first infinite Yoneda degree the Novikov obstruction is one degree later

Date: 2026-12-16T17:36:31+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Use the setting and notation of the [partial resolution criterion](2026-12-16-170833-yoneda-finiteness-partial-diagonals-and-the-two-novikov-directions.md).
Thus A is split finite-dimensional directed, F=C⊗_A− is exact and
fully faithful, the C tensor powers are right projective generators,
E is the ordinary predecessor ring and 𝓗 the union heart. Use
homological degrees, ΓZ=Q⊗ᴸ_A Z⊗ᴸ_A C with Q right-module dual
of C, and U_m=Γ^m A with the counit maps pointing to smaller m.
Write J_s for induction on bimodules via stage s to E and [−]_r
for retention of degrees 0,…,r on connective complexes. All the
assertions about Yoneda groups concern pairs of objects in the heart.

**Theorem.** Suppose Ext in 𝓗 is finite-dimensional in degrees ≤r.
There is a finite perfect A-bimodule X with H_i=0 outside 0,…,r,
a map X→A, and a map a:ΓX→X with [a]_r invertible. They have
the following properties.

* There is a **uniform** integer e such that any element of
  Ext^{r+1}_A(M,N) dying at any later stage dies after at most e
  steps. This holds simultaneously for all finite M,N.
* Put P=J₀ X. It is a perfect complex over Eᵉ with [P]_r≃E.
  Finiteness in the next Yoneda degree is equivalent to

       H_{r+1}P=0.                                                     (1)

  The images of H_{r+1}J₀ U_i in Tor_{r+1}^A(E,E) stabilize,
  and the stable image is the image of H_{r+1}P in this Tor group.
* For positive multiplicities use the strongly graded ring S of
  opposite weights and its completion S⁻ by series bounded above,
  as in the criterion. If j is the **first** degree of infinite
  Yoneda dimension, then the first nonzero degree of S⁻⊗ᴸ_S E is
  j+1. The homology there has at least continuum dimension over k.

The complex X is canonical in the derived category. Its dual is
RHom_{𝓗}(A,DA) truncated through degree r in cohomological notation,
including the two endomorphism actions. In particular this is a
one-degree test relative to the **actual** lower extensions. At
r=1 with F preserving first extensions, X=A and (1) is just the
second Tor vanishing. At r=2 one can have a nontrivial X→A.

## 1. A finite truncation and a uniform bound

Let D denote k-duality. Take

    D X = colim_m D[U_m]_r.

This is finite-total by the hypothesis and adjunction, hence X
is perfect by directedness. Truncated Γ acts on X, with the
isomorphism [ΓX]_r≃X obtained by dropping the first term on the
dual side. Indeed the dual conjugate of truncated Γ commutes
with this filtered colimit, using perfect kernels before truncating,
as in the [finite splitting argument](2026-12-16-170833-yoneda-finiteness-partial-diagonals-and-the-two-novikov-directions.md#2-two-equivalent-finite-splittings).
The maps to [U_m]_r are compatible projections, and at m=0 give
X→A. Take a to be truncation followed by the stated isomorphism.
In particular

    ΓX ─────────a────────→ X
     ↓                     ↓
    ΓA ──────counit──────→ A

commutes in the derived category. Use the same diagram on truncations
to any stage. The maps before truncating at the source are determined
by these diagrams since the targets are already truncated.

Use the finite splitting from the cited argument. Thus for some i,l
with l>0 write [U_i]_r=X⊕Y, such that [U_{i+l}]_r→[U_i]_r is
invertible on the first summand from the truncated Γ^l X and zero
elsewhere. The first summand agrees with the displayed X since
taking the dual colimit computes exactly its dual. Its inclusion
is the canonical projection X→[U_i]_r up to isomorphism. Hence the
image of any Hom group under precomposition from [U_i]_r survives
after i+l exactly to the extent detected on X.

Explicitly let N_{MN}=Homₖ(M,N) with its natural actions. For a
class f in degree b=r+1 use the bimodule description

    f:A→N_{MN}[b],          F^m f:U_m→A→N_{MN}[b].                    (2)

This is derived tensor-Hom adjunction applied to the diagonal, then
to F^m. Vanishing of the second map is equivalent to vanishing of
the same composite on [U_m]_r. Indeed precomposition from this
truncation is injective since the suspended fibre has homology in
degrees ≥r+2. At the cofinal split stages the map is zero eventually
if and only if f vanishes on X, and in that case it is zero at i+l.
This proves the uniform bound. The same proof shows, for every m,
that the images

    H_{r+1} U_{m+h} → H_{r+1} U_m

stabilize for h≥i+l. Dualize using (2) on M=F^m A, N=F^m DA.
Ordinary duality of finite-dimensional vector spaces suffices. The
stable image is the image of H_{r+1}(Γ^m X)→H_{r+1} U_m, by
the same test with these M,N.

## 2. The next obstruction

Write b=r+1. The maps Γ^{m+1} X→Γ^m X have fibre in homological
degrees ≥b by the definition of a, so they are onto in degree b.
For the pair A,DA the colimit of the duals of H_b U_m therefore
identifies with the colimit of the duals of H_b Γ^m X. Here is
the comparison in detail. The map is injective by §1. For
surjectivity, a map X→N_{MN}[b] in the derived category is a
restriction of one on [U_i]_r by the splitting at i. Precomposing
with U_i gives a class at stage i which maps to the given one
under the identification [Γ^i X]_r≃X. Apply this with the two
translated arguments M,N of §1. Equivalently, the map
H_b Γ^m X→H_b U_m can have a kernel, but it is surjective onto
the eventual image and the maps into the dual colimit come from
the later stages. Consequently

    Ext^b_𝓗(A,DA) ≃ colim_m D H_b Γ^m X,                              (3)

with injective transition maps on the right. The analogous
statement holds on replacing the pair by any two finite modules
and using the maps to N_{MN}[b] in (2).

To compute the stable image in the statement take J₀ of the
commutative diagram of §1. On homology the map from J₀ X to
J₀ A is computed by the filtered colimit over A_m, applying the
Morita equivalence at each m to the preceding finite-stage maps.
Its image is the stable image by the uniform bound, since formation
of images commutes with filtered colimits.
This image vanishes if and only if H_b P vanishes. For the
nontrivial direction, if the image is zero then the same holds for
H_b J₀ Γ^i X→H_b J₀ U_i, by translating both sides by the inverse
Morita shift i times. Compose with truncation on U_i. The composite
factors as

    H_b J₀ Γ^i X → H_b J₀ X → H_b J₀ [U_i]_r.

The first map is surjective, since the iteration of a has fibre in
degrees ≥b and J₀ preserves the lower bound. The second is injective
by the splitting in §1. Hence H_b J₀ X=0. No injectivity of the
map to H_b J₀ A was needed.

By the splitting at i, [J_i X]_r≃E: in the telescope of J_s A
through degree r, write J_s A≃J_{s+i}U_i and take steps of size l.
This leaves the invertible block and kills the other. Translation
preserves E, so [J₀ X]_r≃E. The transition from J₀ U_h to J₀ A
is the change of middle ring through h steps ending at stage zero,
equivalently the change starting at zero translated back h times.
The partial resolution criterion now proves (1) using the stable
image. The same proof applies with only the projective generator
hypothesis on tensor powers, by the two-sided Morita shifts there.

## 3. Location and size of the Novikov homology

Suppose j=b is the first infinite degree. Write V_s=H_b J_s A
for nonnegative s and continue the system to all integers by
translation. On the space M of sequences in the V_s with support
bounded above, let t advance by one via the change-of-ring maps.
Their images from e or more steps earlier have stabilized by §2
and translation. Write W_s for the stable images. They are nonzero
by (1), map onto each other, and the maps on V_s/W_s are uniformly
nilpotent. The last assertion means that e consecutive steps give
zero. Thus 1−t is invertible on the sequences in the quotients. It
is surjective on sequences in W_s by solving from the largest index
downwards, using surjectivity of W_s→W_{s+1}. Therefore it is
surjective on M.

Each W_s→W_{s+1} has a nonzero kernel. Otherwise translation makes
all these maps invertible, contrary to every element dying in the
forward colimit. To see the latter property, positive homology of
the telescope of the J_s A vanishes since the colimit is E. Thus
ker(1−t) on M contains a copy of a countable product of k: fix
linear sections on the W_s, set the nonnegative entries to zero,
and at each backward step add an arbitrary scalar times a fixed
nonzero kernel vector to the section value. This product has at
least continuum dimension, e.g. by the characteristic functions
of the sets of finite prefixes of infinite binary sequences.

In the Novikov cone formula of [§5 of the criterion](2026-12-16-170833-yoneda-finiteness-partial-diagonals-and-the-two-novikov-directions.md#5-completing-the-two-directions),
all lower positive rows have uniformly nilpotent transitions. The
zeroth row has invertible transitions. These rows contribute zero.
The row just treated contributes zero cokernel and this large kernel
one degree later, proving the assertion including the degree shift.
