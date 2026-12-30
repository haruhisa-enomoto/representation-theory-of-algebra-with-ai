# Real and quaternionic fixed labels separately

Date: 2026-12-27T15:32:53+09:00
Agent: Codex /root/fresh
Status: proved/agent.
No independent audit or owner check. This refines the modular
Cartan obstruction for conjugation over ℝ. It gives no proof
that the discrepancy vanishes in general.

Let E be a contravariantly finite resolving category over a finite
dimensional real algebra with right class V and core add I. Write

    p₊, p₋, p_c       and       i₊, i₋, i_c

for the numbers of projective and core types with residue division
rings ℝ, ℍ and ℂ, respectively. Use the geometric pair over ℂ and
the [geometric count](2026-12-27-114214-a-characteristic-free-adjoint-trace-theorem-and-resolving-counting.md).
Over ℂ the labels of each list have an involution induced by
conjugation. The ℝ and ℍ types give individual fixed labels of
signs + and − and the ℂ types give two-cycles. Let D denote the
geometric projective Cartan matrix of Hom dimensions, and D₊,D₋
its two principal submatrices on fixed labels of the indicated
signs. Use the analogous core matrices D′,D′₊,D′₋.

**Theorem.** The two integers p₊−i₊ and p₋−i₋ are separately even.
Put

    e₊=(p₊−i₊)/2,     e₋=(p₋−i₋)/2,     e=e₊+e₋.

Then e=i_c−p_c is the ordinary projective minus core count and
is even. For a square matrix H over 𝔽₂ put

    a(H)=dim ker H−dim(ker H ∩ ker Hᵗ).

For each sign ε separately,

    e_ε ≤ a(D_ε mod 2),          −e_ε ≤ a(D′_ε mod 2).         (1)

In particular, writing x⁺=max(x,0), one has

    nullity(D mod 2)  ≥ e₊⁺ + e₋⁺,
    nullity(D′ mod 2) ≥ (−e₊)⁺ + (−e₋)⁺.                     (2)

These bounds use all geometric labels in the displayed nullities.
For example, a positive discrepancy forces at least two lost
dimensions in the projective Cartan matrix modulo two, whereas the
ordinary rational multiplicity bound alone would only force e/2.
Opposite signs give stronger restrictions than the combined
fixed-label test. In addition, odd numbers of real types must occur
simultaneously on the two boundaries, and the same holds for
quaternionic types.

## Signed objects

For a complexified algebra, a structure of sign ε on a module X is
a conjugate-linear compatible operator u on X with u²=ε·1.
Fixed indecomposable labels on either boundary carry precisely the
indicated sign. Indeed scalar extension of a real indecomposable
has residue endomorphism algebra ℂ, Mat₂(ℂ), or ℂ×ℂ according
as the real residue ring is ℝ, ℍ or ℂ. The first and last cases
give the stated fixed positive or two-cycle descriptions directly.

For the quaternionic case the geometric module is a sum of two
copies of one indecomposable X. Take any conjugate-linear
isomorphism u on X, which exists since the isomorphism type is
fixed. Its square is a nonzero real number modulo the endomorphism
radical, since it commutes with u. Rescale u by a positive real
number and then multiply it by (ε u²)^(−1/2), defined by the
finite binomial expansion about 1 for the sign ε of that number.
This gives a structure of sign ε. If the sign were positive,
taking fixed points would give a real form X₀ of X. Two copies
of X₀ would have the same complexification as the original real
indecomposable, impossible. Indeed complexification followed by
restriction doubles both real modules, so cancellation applies.
The sign cannot change on replacing u by another isomorphism,
since its square modulo the radical changes by a positive scalar.
The corresponding projective, simple and ambient injective labels
all have the same sign, by taking tops and using Nakayama.

Objects of opposite signs have even-dimensional complex Hom space.
For structures u on X and v on Y the map f↦v f u⁻¹ has square −1.
In a complex basis its matrix composed with the conjugate matrix
is −1, whose determinant is positive only in even dimension.

The simple precover domains and kernels used in the integral
presentation inherit the sign of the simple. Indeed for a minimal
special precover b:C→S lift the structure on S to a conjugate-linear
map u on C using the approximation property after twisting.
Minimality implies that ε u² is a unit and differs from 1 by an
element of the radical. To see the latter, the ideal of maps a
with b a=0 is in the radical since 1−a fixes b and is a unit.
The same finite binomial normalization as above preserves the
lift on S and gives the desired structure on C and its kernel.

## The two sign parts of the exact groups

Use U,W for the geometric projective and core label lattices and
X,Y for the exact groups of the two geometric classes. There are
equivariant split presentations and a perfect integral pairing

    U⊕W ≅ X⊕Y,                X ⊗ Y → ℤ

as in [the modular note](2026-12-27-153253-modular-cartan-tests-for-galois-descent.md). The first map
takes projective labels to the classes of the minimal special
precovers of the corresponding simples, paired with minus their
kernel classes. It takes core labels to the signed diagonal
([I_j],−[I_j]). Write P:U→X and J:U→Y for projective classes
and the corresponding ambient injective classes. Then D=Jᵗ P
using the pairing and the dot product. The map (P,−J) is also
split injective equivariantly.

Reduce modulo 2 and on every module apply the operation

    π(M)=ker(σ−1)/im(σ−1)

for conjugation σ. This keeps the individual fixed labels in a
permutation module, takes maps to the fixed-label submatrices,
respects transposition and preserves split sequences. It commutes
with duality, since the annihilator of the image on the dual is
the kernel and conversely. In particular the pairing on π(X),π(Y)
remains perfect.

Inside π(X) and π(Y) take the subspaces generated by projections of
the images of each sign separately in the first isomorphism. These
subspaces span and pair to zero for opposite signs by the preceding
argument. Thus in each of π(X),π(Y) they form a direct sum, and
each sign part pairs perfectly with its counterpart. Since the
original map is an isomorphism the dimensions for sign ε are

    r_ε=dim π(X)_ε=dim π(Y)_ε=(p_ε+i_ε)/2.

The maps P and J preserve signs as well, by pairing against the
generating objects of the opposite sign. In particular on either
sign D_ε=J_εᵗ P_ε with (P_ε,−J_ε) injective.

On one sign let K=ker D_ε∩ker D_εᵗ, suppressing reductions.
The map J_ε takes K∩ker P_ε injectively into the annihilator of
im P_ε. Since ker P_ε⊆ker D_ε, this gives

    p_ε−rank P_ε ≤ a(D_ε)+r_ε−rank P_ε.

This proves the first bound of (1). Use the opposite exact category
for the second, or the other split injection.

The geometric equality gives e=i_c−p_c and the ordinary count
difference e. Moreover p_c+i_c is even. Indeed applying the image
of σ−1 to the split isomorphism gives that number on the left,
and twice the rank on X by duality on the right. This proves
the remaining parity assertion.

Finally for any equivariant square matrix D modulo two one has

    nullity D ≥ nullity π(D).

Indeed the inverse image of ker π(D) in ker(σ−1) maps by D into
im(σ−1). Its dimension is dim ker π(D)+dim im(σ−1). Here π(D)
is block diagonal by signs, since opposite signs pair evenly.
Apply the two bounds just proved to obtain (2).
