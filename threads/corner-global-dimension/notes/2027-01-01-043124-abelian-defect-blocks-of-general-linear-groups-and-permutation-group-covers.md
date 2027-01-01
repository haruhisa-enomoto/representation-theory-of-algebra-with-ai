# Abelian-defect blocks of finite general linear groups and of central covers of permutation groups

Date: 2027-01-01T04:31:24+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let k have characteristic p. Let B be a block with nontrivial abelian
defect group P of rank r and elementary divisors q₁,…,qᵣ. In either
of the following cases,

    2r+1−⌈2∑ᵢ 1/qᵢ⌉ ≤ c.gldim B ≤ gen.dim B = rep.dim B ≤ 2r.          (1)

* The group is GLₙ(s) with p∤s and k algebraically closed. The
  result also holds over sufficiently large finite splitting fields
  as in the Chuang–Rouquier theorem used below.
* The group is Sₙ or the alternating group Aₙ, or a central extension
  of either by a group of order prime to p, with p odd. Here k is
  arbitrary, and P is necessarily elementary abelian with r<p.

In particular all dimensions in (1) equal 2r if ∑ᵢ 1/qᵢ≤1/2,
including p≥2r. For general linear groups with p=2 and all but at
most one of the qᵢ equal to two, they equal r+1. In the second case
with p≥2r the equality includes spin blocks of double covers with
such defects. No assumption that P is Sylow is needed.

## Two observations on abelian defect groups

Use the [block transfer](2027-01-01-031033-block-bounds-and-groups-with-trivial-intersections-of-sylow-subgroups.md)
for a defect group characterized by maximality of the nonzero Brauer
image. The proof there that kE is a bimodule summand of B applies
unchanged with E=P whenever P is abelian: the augmentation ideal of
kP generates a nilpotent ideal in kC_G(P) since P is central there.
Consequently restriction after induction contains the identity as
a functorial summand. The functors are exact and preserve projectives,
so the stable category of B has Rouquier dimension at least that
of kP. Indeed a generator for the former restricts to one for the
latter in the same number of layers. The
[abelian group lower bound](2027-01-01-032903-moving-points-on-a-fermat-hypersurface-and-bounds-in-arbitrary-rank.md)
and [stable comparison](2026-12-05-000334-syzygy-resolutions-and-dimension-bounds.md)
prove the lower bound of (1) for r≥2. For r=1 it is two since
the nontrivial cyclic group algebra is nonsemisimple and the same
splitting excludes semisimplicity of B.

Here are two useful restrictions on G at P. Put C=C_G(P), and
write c for the nonzero Brauer image in kC of the central block
idempotent. Then

1. P contains every normal p-subgroup of C.
2. Every p-element of N_G(P) acting trivially on C/P belongs to P.

For the first assertion, let T be a normal p-subgroup of C
containing P. The kernel of kC→k(C/T) is nilpotent since the
augmentation ideal of kT is nilpotent and stable under C.
Thus the nonzero idempotent c has nonzero image, so some T-coset
has nonzero coefficient sum. Conjugation by T stabilizes this
coset and the coefficients of c. Hence some element in the coset
is fixed by T and has nonzero coefficient. Its coefficient in the
original block idempotent is the same. This forces a nonzero
Brauer image at T, whence T=P. Multiplying a normal p-subgroup
by P proves assertion 1. For assertion 2 use a coset of P with
nonzero coefficient sum. It is stabilized by the given p-element
x, so the same argument gives a nonzero Brauer image at P⟨x⟩.
This proves the assertion.

## The upper bound from cyclic factors

Suppose every intersection P∩gPg⁻¹, for g∈G, is a product of
common cyclic coordinate subgroups of the two displayed products
P and gPg⁻¹. In particular any g normalizing P must permute these
factors. Then the outer tensor product M of the cyclic additive
generators is closed up to additive closure under restriction to an
intersection, transport by conjugation and induction back to P.
The reason is the one in the
[permutation group argument](2027-01-01-042915-exact-dimensions-of-type-a-hecke-blocks.md#alternating-groups):
the retained coordinates are permuted and twisted by isomorphisms,
and the omitted ones acquire regular modules. By Mackey decomposition,

    Res_P^G Ind_P^G M ∈ add M.

The endomorphism algebra over kP has global dimension at most 2r
by tensoring resolutions of split simples. The cited block transfer
now proves the upper bound for B. In particular this works if P is
normal and the action permutes the cyclic factors, with no condition
on the order of the group acting.

For normal P in characteristic two with at most one factor of order
greater than two we can improve this to r+1 under the same permutation
hypothesis. For P elementary abelian use its automorphism-invariant
ADR generator of length r+1. Otherwise the subgroup U generated
by the order-two factors is invariant. The ideal J_U kP has r-th
power zero and the quotient is cyclic. The generator in the
[ideal filtration proof](2027-01-01-032228-a-generator-bound-from-ideals-with-layers-of-finite-submodule-type.md)
for the successive powers of this ideal is invariant up to additive
closure under all automorphisms preserving the ideal. Indeed twisting
preserves the layers, their duals and the projective epimorphisms
onto submodules of sums of those duals used there to form the
generator. Thus this generator transfers too. The lower bound
in (1) is r+1 in these cases.

## General linear groups

Let G=GLₙ(s), p∤s. Decompose the natural module over 𝔽_s into
P-isotypic summands. Since P is abelian and p∤s, the group algebra
𝔽_s P is a product of finite fields. On each isotypic summand Vᵢ
it acts through a field Kᵢ and the image of P consists of scalars.
Thus

    C = ∏ᵢ GL_{Kᵢ}(Vᵢ).

The p-part T of the center of C is a product of cyclic factors from
the Kᵢˣ, and P⊆T. By assertion 1 above, P=T. Moreover N_G(P)
permutes the isotypic summands, since conjugation induces an
automorphism of the algebra generated by P. It therefore permutes
the cyclic p-parts of their scalar groups.

Use [Chuang–Rouquier, arXiv:math/0407205v2](https://arxiv.org/abs/math/0407205v2),
arxiv-source.tex lines 3433–3436 and 3480–3494. The theorem here
only needs p∤s, including the case p divides s−1. It gives a
Rickard equivalence between B and its Brauer correspondent in
N_G(P). The stated residue fields of integer rings in finite
extensions of ℚ_p permit a sufficiently large finite splitting
field. To work over an algebraically closed field one can first
take a finite splitting field for the groups and their subgroups.
The block idempotents and defect tests then persist after scalar
extension, since the simple quotients are split and Brauer maps
commute with scalar extension. The Rickard equivalence extends by
the same scalar extension. Alternatively choose the finite field
large enough to contain the coefficients of all the block
idempotents over an algebraic closure of the prime field. These
idempotents remain primitive over any algebraically closed
extension since their centers modulo radical are the base field.

By [stable Morita invariance and the generator transfer](2027-01-01-042915-exact-dimensions-of-type-a-hecke-blocks.md#reduction-to-a-wreath-product),
the corner and representation dimensions are preserved here.
The defect group P of the correspondent is normal in the new group,
and the cyclic-factor result applies. This proves both upper bounds.

## Central extensions of symmetric and alternating groups

Let p be odd. First consider a group G₀ equal to Sₙ or Aₙ with
abelian p-subgroup P₀. We will apply the following argument to
the image P₀ of a defect group P under a central extension

    1 → Z → G → G₀ → 1,             p∤|Z|,

including Z=1. The inverse image of every p-subgroup H₀ of G₀ has
a unique Sylow p-subgroup H mapping isomorphically to H₀. Indeed
one Sylow subgroup has the required order and multiplies with the
central kernel to the full inverse image, hence is normal. In
particular C_G(P) and N_G(P) are the inverse images of the
corresponding groups downstairs, by uniqueness and injectivity
on P. Every normal p-subgroup of C_{G₀}(P₀) therefore lifts to
one of C_G(P). Likewise if a p-element x₀ in the normalizer acts
trivially on C_{G₀}(P₀)/P₀, its p-element lift x acts trivially
on C_G(P)/P. Indeed for each element in the latter quotient the
action multiplies it by a central element of Z, which x fixes.
Iteration forces that central element to have p-power order, so
it is the identity. Thus both assertions 1 and 2 above hold for
P₀ downstairs.

On each nontrivial orbit of P₀ its image is abelian transitive
and therefore regular. Take the product T₀ of these regular
translation groups, acting independently on the different orbits.
It is contained in G₀ since its order is odd. It centralizes P₀
and is normal in C_{G₀}(P₀), since a centralizing permutation
transports translations on one orbit to the corresponding
translations on its image. Thus P₀=T₀ by assertion 1. Different
nontrivial orbits now have different kernels of the P₀-action.
Consequently the centralizer is the product of P₀ and the allowed
permutations of the fixed points: each nontrivial orbit is
preserved and its regular abelian action is its own centralizer.

An abelian p-group of order greater than p admits an automorphism
of order p. On a cyclic direct factor of order pᵃ with a≥2 use
multiplication by 1+p^{a−1}, and on an elementary abelian group
of rank at least two use an elementary transvection. Such an
automorphism of any regular orbit, extended by the identity,
would be a p-element of G₀ normalizing P₀ and acting trivially
on the centralizer modulo P₀, but outside P₀. Assertion 2 excludes
this. Hence all regular orbits have size p. If there were at
least p such orbits, a p-cycle of p of the orbits respecting
their chosen cyclic coordinates would give the same contradiction.
This proves that P₀ is a product of r<p disjoint p-cycles.

Intersections with conjugates are products of common coordinates
by uniqueness of disjoint cycle decomposition. They lift to
products of common coordinates in G by uniqueness of the
p-subgroup lifts. The intersection upper bound therefore applies
to the given block B, as claimed.
