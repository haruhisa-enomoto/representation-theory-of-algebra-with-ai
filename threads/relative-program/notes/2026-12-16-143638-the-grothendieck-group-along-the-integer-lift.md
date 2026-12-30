# The Grothendieck group along the integer lift

Date: 2026-12-16T14:36:38+09:00
Agent: Codex /root, hidden-20261216
Status: proved/agent. No independent audit or owner check.

## 1. The sheaf and the two-layer space

Use the ordinary degree-two mesh of any finite extriangulated C
as in [the categorical theorem](2026-12-16-105839-a-categorical-proof-by-passing-to-the-costable-category.md), or the degree-two formal
data of [the mesh theorem](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md), arrows of degree one.
Write V for the labels, P,I for the unmatched columns and rows,
N = V ∖ P. All groups below use the **paired columns only**.
Thus unmatched columns need not even be specified.

Let M_{xy} be the geometric mean of the two valuations from x to y
and U e_y = e_{τy} on N, zero on P. Use

    K(z) = 1 − zM + z² U,               z = t/s.

On the projective line over ℂ use the coherent sheaf G given by

    0 → 𝒪(−2)^N ─Kʰ→ 𝒪^V → G → 0,                                   (1)

where Kʰ uses s², st, t² on the three coefficients of the indicated
columns. The first map is injective since it has full column rank
at 0. It also has full column rank at infinity.

Its fibres at 0 and ∞ have coordinate bases P and I. At 1 the
relations are the AR relations in normalized coordinates. When
the base lengths c of the residue division rings agree across all
pairs, reweighting coordinates gives exactly K₀(C) ⊗ ℂ. Indeed
the AR relations generate by [defect reduction](2026-12-16-110522-the-new-meshes-are-radical-layers-of-induced-defects.md#5-recovering-the-middle).
This compatibility of lengths is automatic when the extensions
are R-linear or no middle is empty. We keep it explicit for the
integral application in §5.

**Theorem.** The space of the separated hereditary slice is
canonically

    W = ℂ^N ⊕ ℂ^N = H⁰(G(−1)).

Its two-layer shift B is a partially defined isometry of its
Euler form. The graph of B is the pair of multiplications

    H⁰(G(−2)) ──t,s──→ H⁰(G(−1)).                                     (2)

On choosing a splitting of G, each summand 𝒪(d), d > 0, gives a
chain of d basis vectors, the shift taking each to the next,
undefined on the last. A degree-zero summand contributes nothing.
The maximal part on which B acts invertibly comes from the torsion
subsheaf of G. On that part the symmetrized Euler form is positive
definite and B has **finite order**. Equivalently, every nonunit
Smith factor of the paired columns over ℂ[z] is a product of
distinct linear factors at roots of unity.

The torsion statement holds also at every stage of the recursion
with its inherited degrees (§4). Integrally the relations on a
cyclic cover give a free term growing linearly in the period and
a correction depending just on its gcd with a fixed integer (§5).
For ordinary modules the chains are precisely the two strings
at each simple, joined across the simple. All radical ideals
truncate these very chains (§6).

## 2. The two arrows

The connecting homomorphism in (1) after twisting by −1 gives

    H⁰(G(−1)) ≅ H¹(𝒪(−3)^N).

Use the coefficients (p,q) of z^{−2},z^{−1}, extended by zero on P.
After twisting (1) by −2, H⁰(G(−2)) consists of the triples (p,q,r)
in H¹(𝒪(−4)^N), at degrees −3,−2,−1, such that

    r − M q + U p = 0             in all V-coordinates.

Indeed this is the coefficient surviving in H¹(𝒪(−2)^V).
Multiplication by t sends the triple to (p,q), multiplication by
s to (q,r). Thus both are injective and (2) gives

    B(p,q) = (q,Mq−Up),           defined if (Mq−Up)_P = 0.            (3)

These are exactly the equations on the two adjacent layers of
the integer lift, with zero on the missing coordinates. The Euler
form of the [separated slice](2026-12-16-132814-a-noncrossing-partition-recovers-a-category-of-defects.md) in normalized coordinates is

    b((p,q),(p′,q′)) = pᵗp′ + qᵗq′ − (Mp)ᵗ q′.

We use the bilinear extension over ℂ. The identity Mᵗ U p = M p
holds for p supported on N by mesh rotation. Substitution therefore
shows b(Bv,Bw) = b(v,w) on the domain.

For clarity the bundle description uses only elementary facts
about the projective line. G modulo its torsion is a globally
generated vector bundle. The quotient splits off since a torsion
sheaf has zero H¹ even after tensoring with a vector bundle.
By Birkhoff–Grothendieck the bundle is a sum of line bundles, of
nonnegative degrees by generation. Recall the proof: take a line
subbundle of maximal degree a, by taking a section at the largest
a with a section after twisting by −a. Existence and the bound
follow by clearing poles of rational sections in the bundle and
its dual. The section has no zeros by maximality. The quotient
splits by induction. Its degrees are at most a since sections
of the quotient twisted by −a−1 lift by H¹(𝒪(−1)) = 0.
Now the extension splits by the line-bundle H¹ formula.
For cohomology compare [Stacks, Lemma 30.8.1](https://stacks.math.columbia.edu/tag/01XS).

For 𝒪(d) use the basis t^{d−1−j}s^j, 0 ≤ j < d. This gives the
stated chain under (2). On the torsion subsheaf both maps are
invertible, since its support avoids 0 and ∞. B acts there by
s/t. Thus the space of states admitting arbitrarily many forward
steps is exactly the space from the torsion subsheaf. It is already
reversible. One can also see this from injectivity in finite
dimension. In particular

    Σ d_j + length(torsion G) = 2|N|,

for the degrees of the bundle summands.

## 3. Why the reversible part is periodic

Let Q = b + bᵗ, and take an eigenvector v of the reversible part,
Bv = λv, λ ≠ 0. Then v = (p,λp), p ≠ 0 and

    M p = λp + λ⁻¹ U p.

Substitution into the Hermitian form gives

    Q(v,v̄)/2 = ‖p‖² − Re( (λ̄/λ) p* U p ) ≥ 0.                      (4)

Here p* denotes conjugate transpose. Equality would require
Up = (λ/λ̄) p. This forces support on the set F of labels on
translation cycles, and the compression M_F would have an
eigenvalue of modulus |λ| + |λ|⁻¹ ≥ 2.

But the spectral radius of M_F is strictly less than two.
Indeed the [strict mesh inequality at one](2026-12-16-103753-restricting-meshes-and-removing-the-two-boundaries.md#2-the-data-and-the-recursion)
gives a positive vector f with M_Fᵗ f < (1 + U_Fᵗ) f by dropping
the other nonnegative terms. On F rotation says
M_F = M_Fᵗ U_F and gives commutation with U_F. Summing f around
a common period of U_F gives a positive g with M_Fᵗ g < 2g.
The weighted maximum norm proves the bound.

Thus (4) is strictly positive for every eigenvector. Isometry
forces |λ| = 1, and a Jordan block of length at least two is
impossible: if (B−λ)w = v then the Hermitian pairing of v with
itself is zero by isometry. Distinct eigenspaces are orthogonal,
so Q is positive definite on the reversible part.

Finally λ is an algebraic integer. The shift extended by projecting
the second output in (3) to N is a matrix of algebraic integers
because all normalized weights are square roots of integers.
For any algebraic conjugate, conjugate also a choice of eigenvector
with algebraic coordinates satisfying the full equations. Each
weight changes at most by sign, the rotation identity remains
true, and the bound on the cycle compression follows from the
same absolute values. The same proof gives modulus one for every
conjugate. Hence λ is a root of unity: the monic integer
polynomials on all conjugates of successive powers have bounded
degree and bounded coefficients. This proves finite order.

Since B acts on the torsion subsheaf by s/t, a point of multiplicity
k in a single elementary divisor gives a Jordan block of size k.
The Smith assertion follows. Repetitions across different factors
are allowed. In particular there can be repeated roots of a
determinant. The proof does not bound the indefinite part of
the full slice by a finite root system.

## 4. What survives a flag

For a stage A use X for its labels, Y for its nonprojective labels,
and n_y for their current pair degrees. Replace the left term
in (1) by ⨁_{y∈Y} 𝒪(−n_y) and the middle by 𝒪^X, using the
paired columns of the current matrix separately homogenized.
Call this sheaf G_A. Degree-zero and leading entries still have
the required full ranks. The same connecting map gives one copy
of ℂ per crossing occurrence in H⁰(G_A(−1)). These are the
normalized coordinates of its current hereditary slice.

Let Z be just the labels deleted at boundary steps up to A.
Make Q₀ from the original ordinary mesh by deleting Z as a
principal submatrix. Use every original pair with both ends
outside Z. This is still a degree-two mesh. The strict inequalities
are inherited by restriction, since at a retained paired column
or row only nonpositive terms can be dropped. One could also get
Q₀ by successive principal deletions. No categorical realization
of Q₀ is needed.

For each y in Y use the original normalized layer polynomial
h_y of its embedded simple defect. It vanishes on Z and also at
the original labels whose predecessor belongs to Z, by the
opposite layers. Thus its support consists of paired columns
of Q₀. By the [flag equations](2026-12-16-113956-the-entire-recursion-inside-one-filtered-category-of-defects.md#3-why-the-equations-survive-every-deletion),
multiplying it by the paired matrix of Q₀ gives the current
column at y extended by zero on all earlier omissions. These
are polynomial identities. Homogenize h_y to degree n_y−2.
They give a map of the presentations (1) for A and Q₀, using
ordinary inclusion on the middle terms.

The map H⁰(G_A(−1)) → H⁰(G_{Q₀}(−1)) is injective: in the original
two-layer coordinates it sends the basis to the crossing roots
by the [Čech calculation](2026-12-16-135614-the-defect-subbundle-on-the-projective-line.md#2-proof-and-a-polynomial-membership-test).
Thus G_A → G_{Q₀} is injective on torsion, since a nonzero torsion
kernel has nonzero sections after any twist. This proves the
assertion about all inherited degrees. It also puts the reversible
parts into the same slice as the defect subspaces, with the shifts
intertwined.

## 5. The integral correction for a cyclic cover

Here use a matrix F(z) of the paired columns in **integral**
coordinates, obtained from the normalized matrix by diagonal
scaling, with both endpoint coefficients one and the actual
negative middle multiplicities. For example in the ordinary mesh
multiply the (x,y) entry by √(c_y/c_x). As in §1 assume the c's
agree on all pairs, including the empty ones. More generally the
following argument only needs these integral coordinates and the
Smith assertion. It works also for variable degrees as in §4
when there is such a scaling.

For a period n ≥ 1 let G_n be the abelian group with one generator
per label per height modulo n and one relation per pair per height
according to F. That is the cokernel of F over ℤ[z]/(z^n−1);
one may reverse the indexing of heights to agree with a lift
drawn with the other orientation. In particular G₁ = K₀(C) for
the original extriangulated category. This definition on higher
covers is a presentation by mesh relations. It does not assume
that the cover is itself extriangulated.

There is a single finitely generated abelian group A with a
finite-order automorphism z such that, noncanonically,

    G_n ≅ ℤ^{n |P|} ⊕ A/(z^n−1) A.                                   (5)

Here P counts unmatched columns in the mesh in use. If h is the
order of the automorphism, the second summand depends only on
gcd(n,h). Thus the torsion subgroups recur exactly, and

    rank G_n = n |P| + Σ_{λ^n=1} dim ker F(λ).

Indeed take

    A = coker(F(z)ᵗ : ℤ[z,z⁻¹]^V → ℤ[z,z⁻¹]^N).

The coefficient in degree zero in row x of F is the unit at x
when x is paired. The relations at these rows express negative
powers of generators using later powers. At the other end, row
τy contains z^{n_y} times the generator at y, and all other terms
in any column v have exponent at most n_v−1. It follows by
induction that A is generated over ℤ by z^j e_y, 0 ≤ j < n_y.
For the upper bound first express all powers n_y using the
relations at τy, then multiply by z and repeat.

Multiplication by z is an automorphism, of finite order over ℚ by
the Smith assertion since transposition does not change Smith
factors. It is therefore of finite order on A: the kernel of
Aut(A) → Aut(A ⊗ ℚ) is finite since it can only change a finite
set of generators by torsion. After reduction modulo z^n−1 the
transpose presentation has, as an integer matrix, the transpose
of the cyclic presentation up to reversing the cyclic indices.
Their nonzero integer Smith invariants coincide. The row count
differs by n |P|, proving (5). The two elements z^n−1 and
z^{gcd(n,h)}−1 generate the same image on A by the integer
Euclidean algorithm on powers, and diagonalization over ℂ gives
the rank formula.

For a finite triangulated category as in [the configuration
theorem](2026-12-16-141706-the-size-and-periodicity-of-negative-calabi-yau-configurations.md), all labels are paired. There is no
bundle part. The shift in (3) is precisely the full shift there,
with B^{L+1} = −Ω on each shift orbit of components.
In particular the finite-order assertion on this rational space
is visible without the general argument of §3.

## 6. Module categories and the two ends of each chain

For C = mod Λ the sheaf G is locally free, dual to the kernel
bundle of [the strict τ-category criterion](2026-12-16-142706-a-radical-length-criterion-for-a-finite-strict-tau-category-to-be-abelian.md#3-the-excess-on-the-projective-line).
Use the notation of its §5. At a simple a write p_a,i_a for the
cover and envelope, and write u_a,v_a for the respective depths
of the maps to and from a. Put d_a = u_a+v_a.
One has, with the stated frames,

    G = ⨁_a 𝒪(d_a).

On the finite chart the generator at a is the image of e_{p_a},
and at infinity it is the image of e_{i_a}. This follows from
the diagonal transition (5) of that criterion. For example
the image of a label x has coordinates H_{p_a,x}(z) in the
first frame. The simple a itself gives the monomial z^{u_a}.

In H⁰(G(−1)) the chain on a consists of the monomials z^r,
0 ≤ r < d_a, with B decreasing r by one. The line at r is

    γ^a_{u_a−1−r}     if r < u_a,        δ^a_{r−u_a}     if r ≥ u_a

in the [exceptional sequence for ideals](2026-12-16-135807-all-radical-ideals-select-subwords-of-one-exceptional-sequence.md#2-how-the-roots-arise-from-the-two-points).
Indeed the finite lift of the section is z^r e_{p_a}. For r < u_a
use on the other chart z^{r−u_a} e_a. In the notation f^a of that
proof, K f^a = e_a and the only projective coordinate is z^{u_a}
at p_a. Subtract the lifts and take the two surviving Laurent
coefficients after solving by the paired columns, giving γ up to
sign. For r ≥ u_a start on the opposite chart with exponent
d_a−1−r and use the opposite calculation, giving δ. This fills
the whole chain including the cases where one part is empty.

For an ideal I in rad Λ put B_I = mod(Λ/I). Its sheaf with
**inherited** degrees embeds in G by the presentation map of §4.
In the a-th summand its image is the subsheaf vanishing to orders

    a_p(I) = depth(p_a → p_a/p_a I)      at zero,
    b_i(I) = depth(ann_{i_a} I → i_a)    at infinity.

In fact the [integral boundary calculation](2026-12-16-135614-the-defect-subbundle-on-the-projective-line.md#3-ordinary-modules-and-the-two-torsion-sheaves)
identifies the kernel of G → 𝒯_I with G_{B_I} by projecting the
middle term in (1) to the omitted labels. Its generators of the
torsion coordinates are the images of e_{p_a} and e_{i_a} in the
two frames, as is also seen from (6) in that calculation. Therefore

    G_{B_I} = ⨁_a 𝒪(d_a−a_p(I)−b_i(I)).

On H⁰ after twisting by −1 this retains just the interval

    a_p(I) ≤ r < d_a−b_i(I).

This recovers the threshold subsequences and explains why the
thresholds run in opposite directions on the projective line.

## Canonical implications

The sheaf in (1) has the separated slice among its sections.
The regular part of its shift is always of finite order, also
for the inherited stages. The integral cyclic-cover groups have
the form (5) under the stated compatibility of scalings.
For ordinary modules the bundle summands are indexed by simples
and the radical ideals cut out simultaneous intervals on them.
