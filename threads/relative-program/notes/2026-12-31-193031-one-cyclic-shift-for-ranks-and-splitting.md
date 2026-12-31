# One cyclic shift for ranks and splitting

Date: 2026-12-31T19:30:31+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

The maximum rank and the splitting of all quotients in the
missing-end argument can be proved using the same elementary
observation. Unlike the [two changes of basis](2026-12-31-181035-moving-several-blocks-together-and-splitting-all-their-quotients.md)
we need only one semilinear map. There is also a ground-field
proof of the rank statement at the end.

## 1. One operator

Let k be infinite. Start with m copies of a vector space and
a matrix of linear maps d₀ between two such sums. Entries may
be required to belong to a prescribed linear space. We may
also require q diagonal blocks of the same size r, so
d₀ is block diagonal and the individual blocks may differ.
Here m=rq. Number the copies by
0,…,m−1, placing the copies of a block in one residue class
modulo q.

Use a field L over k with an automorphism σ of order m and an
element t with m distinct translates. Put K=L(s), with s an
indeterminate fixed by σ. We use the following choices.

* When k contains a primitive m-th root ζ, take L=k(t),
  σ(t)=ζt. This covers the counting application over an
  algebraically closed field by taking m invertible in k.
* For arbitrary m and k use cyclic permutation of m independent
  scalars t₀,…,tₘ₋₁ and t=t₀. This also works when the
  characteristic divides m.

On the copies put

    B eⱼ = eⱼ₊₁ for j<m−1,     B eₘ₋₁ = s e₀,
    D = diag(t,σt,…,σᵐ⁻¹t),      T = B σ.

Both B and D commute with T. At s=1 and a specialization with
all diagonal entries distinct, the matrices BⁱDʲ with
0≤i,j<m and q dividing i form a basis of the prescribed block
space by Vandermonde on each diagonal. Write d₀ in this basis
using constant coefficients in the given space of linear maps,
and use the same formula before specialization to obtain d.
Thus d passes through d₀, keeps the blocks, and commutes with T.

**Observation.** On any invariant subquotient of dimension b
one has m dividing b. Indeed Tᵐ=s. Write T as Uσ in a basis
of that subquotient. Taking determinants gives

    (det U) σ(det U) ⋯ σᵐ⁻¹(det U) = sᵇ.

The order at s=0 on the left is a multiple of m. In particular
a space of dimension m with this operator is simple for T.

## 2. Ranks

Let Δ be a linear space of maps between finite vector spaces
over k. Let ρ(m) be the maximum rank of an m-by-m array from
Δ. Taking q=1, start §1 at an array of maximum rank. By minors
the rank over K is the same since k is infinite. The image is
T-invariant. Thus ρ(m)/m is integral **at every size**.

Let R be the largest such integer. Padding repetitions by zeros
shows ρ(m)=mR for all sufficiently large m. In fact this holds
for every positive m≥R. To descend from n>R with rank nR
delete one block row and one block column. A row can be deleted
retaining at least the fraction (n−1)/n of the rank, by choosing
one using the fewest rows of a basis of the row space. Do the
same for columns of the result. The new normalized rank is at
least (n−1)R/n>R−1. Integrality proves the claim for n−1.

For Δ the space of evaluations Hom(f,X) between the two
given projectives, the [trace argument](2026-12-31-181816-the-torsion-pair-obtained-by-taking-traces-of-cokernels.md)
therefore works over every infinite field and at all sizes at
least R. On a finite list use the largest of the individual
bounds. No field extension is needed for the maps themselves.

## 3. Splitting over K

Take any finite-dimensional k-algebra A. For a fixed finite
right module H allow a left module M if it has a projective
presentation inverted by H under tensor product. Allow arbitrary
sums of finite projectives as terms. Suppose E=U ⊗ − for a
finite right module U detects isomorphisms on allowed modules.
This passes to field extensions by restriction of scalars,
since we allowed those arbitrary sums.

Suppose on a nonempty open set of maps Pʳ → Qʳ of finite
projective left modules the cokernel N is allowed, the displayed
presentation is inverted by H, and dim E(N)=r. Then for a dense
set of q-tuples in this open all surjections from mixed finite
sums of those cokernels onto allowed modules split. Both r and
q are arbitrary positive integers.

To prove this, impose any further nonempty open condition on
the tuple. Choose d₀ in the resulting open with each cokernel
of least dimension. Use §1 on all q blocks at once and let N
now denote the whole moving cokernel. Over K the space E(N)
has dimension m=rq, with T induced by the operator on the
presentation. Thus it is simple for T.

Given a surjection from copies of N onto an allowed module,
take the sum of its m scalar translates by σⁱ. Identify the
translated sources with the original by Tⁱ on each copy. Now
the kernel after E of the summed surjection is invariant under
T combined with cyclic shift of the m labels. Indeed it is the
direct sum of the successive translates of the first kernel,
and Tᵐ is scalar. In each set of m labels use the basis

    ((σⁱt)ʲ)_{0≤i<m},          0≤j<m.

It is fixed by the semilinear shift on the labels and is a
basis by Vandermonde. In these coordinates the kernel on E
is a subobject of a sum of copies of one simple object. The
quotient is therefore obtained isomorphically from some
coordinate subsum by taking maximal independent coordinate
images. This works even for infinitely many copies.

The same coordinate change is available on the modules. The
chosen subsum maps isomorphically to the target since E detects
isomorphisms. Thus the summed surjection splits and so does
the original one.

## 4. Why specialization works in all multiplicities

Shrink the parameter space to a principal open with coordinate
domain R₀ and fraction field K, keeping the prescribed nonempty
open conditions. We can assume the moving module has a fixed
basis of size l since d₀ was chosen at maximum rank on each
block.

If failures are dense, choose a failing surjection at each
point x of a dense set. Remove a maximal direct summand killed
by the surjection. This gives

    0 ≠ Kₓ ↪ Cₓ ↠ Mₓ

with Cₓ a summand of a power of Nₓ, with Mₓ allowed, and with
no nonzero direct summand of Cₓ inside the kernel Kₓ.

Choose 0 ≠ vₓ in Kₓ. It uses at most l multiplicity vectors in
the power of Nₓ, by expanding in the l basis vectors of Nₓ.
Hence there are module maps

    Cₓ ─pₓ→ Nₓˡ ─uₓ→ Cₓ          with uₓpₓvₓ=vₓ,

by projecting the multiplicity space to the span of those
vectors and projecting back to the summand. The equations

    gₓ : Nₓˡ → Kₓ a module map,       gₓpₓvₓ=vₓ                   (1)

have **no solution**. Otherwise the invertible Fitting summand
of gₓpₓ on Cₓ is nonzero and lies in Kₓ.

Take products over the dense set and localize from R₀ to K,
using evaluation for the scalar actions. This operation is exact.
The moving powers become sums of N by its fixed basis. The target
is still allowed by applying the same operation to its
presentations. Indeed the projective terms are sums of finitely
many fixed projective types with varying multiplicity spaces,
and H is finite. The surjection therefore splits by §3 after
extending by zero on a complement. Projecting the resulting u
onto the kernel solves (1) over K.

This is impossible. A map from Nˡ is specified by the images
of a fixed finite basis with finitely many equations for
linearity over A. Thus a solution after localization gives
solutions at points of the dense set off the zeros of one
nonzero denominator. This proves simultaneous specialization.

## 5. A ground-field proof of eventual maximum rank

Here is an alternative proof for ranks alone, using only linear
equations and the coefficient of degree one along a line. It
gives the assertion for m>n²/4, where n is the dimension of
the source of the maps in Δ. Transposing gives the same bound
for the target. It uses neither an extension field nor a
numerical criterion on subspaces.

Write Δ ⊆ Hom(V,W), n=dim V. Induct on n. Fix m>n²/4 and an
array a of maximum rank. If injective it attains the largest
possible normalized rank n. Otherwise, over all such arrays and
nonzero kernel vectors choose a pair a,x maximizing the dimension
b of the span B of the entries of x. Arrange the entries to be
a basis in the first b places and zero thereafter.

Along a+tδ for any other array δ we can continue x by solving
the same maximal minor near zero. The last m−b entries are
linear combinations of the first b, with coefficients regular
and zero at zero by maximality of b. Comparing linear terms,
as in the [kernel-vector argument](2026-12-31-123619-a-perpendicular-category-in-which-admissible-submodules-split.md#1-a-rank-argument-over-the-ground-field),
gives

    (ΔB)ᵐ = {δx} ⊆ a(Vᵇ ⊕ Bᵐ⁻ᵇ).

Here ΔB is the span of all images of B. The rank of the
restriction to Bᵐ is therefore within b(n−b)<m of surjectivity
onto (ΔB)ᵐ. For B=V it is already onto. Otherwise the maximum
rank on this restriction is divisible by m by induction, hence
the restriction can be made onto.

Simultaneously maximize the rank on the quotient array
V/B → W/ΔB, by nonvanishing of minors. Thus the maximum
normalized rank is dim ΔB plus the maximum normalized quotient
rank, an integer independent of m by induction. Indeed the
same expression is an upper bound at every size by projecting
the image modulo copies of ΔB. This finishes the induction.

## Canonical implications

In the [rank one argument](2026-12-31-191457-rigidity-and-simultaneous-inversion-when-the-indices-span-a-line.md)
we may use a single cyclic shift in place of two semilinear
transformations, with no restriction on the number of blocks.
For the finite-count application we may still choose the sizes
invertible in k, keeping just two scalars s,t. For the rank
torsion pairs even those scalars can be avoided by §5.
