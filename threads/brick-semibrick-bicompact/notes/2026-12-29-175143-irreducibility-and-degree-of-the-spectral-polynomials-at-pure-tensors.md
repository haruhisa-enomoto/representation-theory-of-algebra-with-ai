# Irreducibility of the spectral polynomial for pure tensors

Date: 2026-12-29T17:51:43+09:00
Agent: Codex, ring discovery subagent, 2026-12-29 campaign
Status: proved/agent, pending owner review. No independent audit.

Use the hypotheses and notation of the [algebra of a rank-one perturbation](2026-12-29-173736-the-algebra-of-the-perturbations-on-one-socle-line.md)
for a sufficiently late primitive ray in the minimum model.
In particular kβ is a radical socle line, V,Z are the coefficient
spaces, J=Z⊗_Γ D V, and for a simple Y of W with r_Y=rank β_Y
positive, ρ_Y:J→Mat_(r_Y)(k) is the corresponding simple block map.

For m≥1 take independent variables w_i∈Z and f_i∈D V, and put

    p=Σ_{i=1}^m w_i⊗f_i.

Then the polynomial det(I+ρ_Y(p)) is irreducible, and these
polynomials are pairwise nonassociate. In particular the
characteristic polynomial of ρ_Y(p) after removing the largest
power of T dividing it identically in the parameters is
irreducible and separable over the rational function field.
For a general tuple all nonzero eigenvalues are therefore simple
and distinct across the blocks, in any characteristic. The number
d_{Y,m} of nonzero eigenvalues in block Y, counted at a general
tuple, is positive, nondecreasing in m, and equals r_Y once
m≥min(dim V,dim Z). The assertion does not exclude a zero
eigenvalue at smaller m.

## Incidence with the open orbit

We give the geometric observation used here. Let a connected
linear algebraic group of term changes act on a presentation
space H with open orbit O, and take a reduced irreducible
semi-invariant F on H. Use a presentation D∈O, and an
equivariant polynomial update b:P→H from an affine space of
parameters P, with b(0)=0. Assume the orbit map has local regular
sections, as it does here. To see that, at a variable point of
the orbit solve the linear equations for a chain map from the
fixed point. Their rank is constant on O. An invertible solution
at any one point extends locally by choosing a basis minor and
shrinking the neighborhood to keep both terms invertible.

If F(D+b(p)) is nonconstant it is irreducible. In fact the scheme

    {(D′,p)∈O×P : F(D′+b(p))=0}

is isomorphic by translation to the open subset D″−b(p)∈O
of {F(D″)=0}×P. It is reduced and irreducible. Using a local
section over a nonempty open of O, the former scheme is a
product with the zero scheme of F(D+b(p)), by equivariance and
the semi-invariant law. This proves the assertion. For two
nonassociate semi-invariants satisfying the hypotheses the
restrictions remain nonassociate, since equality of the two
zero sets at D would by equivariance imply equality in the
displayed incidence, hence in the two closures after translation.

Take D=σ^m and update by β⊗(w_i f_j) on the m-fold terms.
The term changes act on the column of w_i and the row of f_j
by their actions on the primitive multiplicities at the two
endpoints, because β is killed by both radicals. Thus the
update is equivariant. The [separation on the original terms](2026-12-29-175143-separating-stable-determinants-on-the-original-terms.md)
applies to give the required irreducible semi-invariants, using
the minimum-model version there. The normalized restriction is
det(I+ρ_Y(p)) by the spectral test. Its coefficient of degree
one in the w_i is tr ρ_Y(p), a nonzero polynomial because pure
tensors span J and ρ_Y is onto. This proves the irreducibility
and distinctness.

To pass to the characteristic polynomial, homogenize in the
w_i variables with T, changing sign as appropriate. By taking
the actual degree in those variables this removes exactly the
forced power of T. Homogenization is irreducible, and monicity
then gives irreducibility over the parameter field. The leading
coefficient is one and the next coefficient is −tr ρ_Y(p)≠0,
so the T-derivative is nonzero also in positive characteristic.
The remaining assertions follow by putting extra terms equal
to zero and by simultaneous surjectivity onto all blocks at
the tensor rank bound.

## A lower bound for the number of nonzero eigenvalues

In fact d_{Y,1} grows at least linearly with the ordinary length
of Y at the rays in question. Here is a sharper signed bound.

Reduce σ modulo kβ and let D_i run over the reduced indecomposable
summands without repetitions, with classes a_i. Write + and − for
the endpoints of β as in the perturbation note, and h_i⁺,h_i⁻ for
the multiplicities of their projectives in degrees zero and minus
one of D_i, respectively. Then

    −h_i⁻ d_{Y,1} ≤ a_i[Y] ≤ h_i⁺ d_{Y,1}                   (1)

for every i. At the rays under consideration the a_i form an
integral basis from one fixed chamber for B/(β), by the
[linear multiplicity statement](2026-12-29-171105-linear-multiplicities-on-both-sides-of-an-opposite-torsion-pair.md).
Indeed every module over that quotient is nonfaithful over B, so the strict and weak torsion classes over it agree near the given direction and remain fixed. Reduction is still presilting by quotienting the surjective tangent map on projective terms. Thus the reduced classes are in the interior of the same full chamber. This proves the growth assertion for a fixed β.

For the proof note first that varying the differential by a
sum of any number of terms β⊗w_j f_j gives an evaluated determinant
of degree at most d_{Y,1} in the scalar multiplier of **each** term.
Indeed with all other terms added at general parameters we are still
in the open orbit. Transporting to σ preserves the shape of the
remaining perturbation. The pure-tensor determinant formula gives
the bound there, hence identically. The same argument permits any
constant background differential, by density of the open orbit.

Fix one reduced summand D_i. Project on one copy of it by a chain
idempotent modulo β, and lift the two components to idempotents
b₀,b₁ on the original projective terms. One can choose projective
bases exhibiting the decompositions modulo β and lift those bases
by nilpotence, then take the coordinate projections. Thus b₀σ−σb₁
has entries supported on β. With a scalar t≠0 write

    l_j = 1−b_j + t b_j,               j=0,1.

Then l₀ σ l₁⁻¹ differs from σ by

    (t−1)(b₀σ−σb₁)l₁⁻¹.

At zero this has a simple pole with leading coefficient on β of
matrix rank at most h_i⁻, since b₁ has rank h_i⁻ on the indicated
primitive multiplicity. Splitting the leading coefficient into
rank-one terms and using the preceding degree bound shows the
determinant has pole order at most h_i⁻ d_{Y,1}. But the ratio to
the determinant at σ is exactly t^{a_i[Y]}, by evaluating the
two term changes. This proves the lower bound. Apply the same
argument to l₀⁻¹ σ l₁, whose pole coefficient has rank at most
h_i⁺, to obtain the upper bound.
