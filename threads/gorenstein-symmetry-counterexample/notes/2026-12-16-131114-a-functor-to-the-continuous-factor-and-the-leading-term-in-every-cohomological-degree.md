# A functor to the continuous factor and the leading term in every cohomological degree

Date: 2026-12-16T13:11:14+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Use the [coherent heart 𝓗 and Serre-invariant category 𝓥](2026-12-16-111239-inverting-the-embedding-gives-a-noncommutative-projective-scheme.md)
of the five-level example over any field. Thus 𝓥 is the increasing
union of 𝓥₀=D_fd(T) and its negative translates by Φ, where Φ[d]
is Serre duality. Write h=Θ_T[d]⊗_T− and v for its fully faithful
right adjoint. On 𝓥₀ the functor Φ acts by v. On the heart A-mod
of this stage it acts by F, with positive matrix T₀.

Let ρ,w denote the imaginary and real parts of the [charge](2026-12-16-111239-a-pseudo-anosov-serre-functor-and-harder-narasimhan-filtrations.md),
and let r be the positive right eigenvector of T₀ with sum one.
Use the [algebraic continuous factor](2026-12-16-130847-infinite-predecessors-a-simple-ring-and-the-von-neumann-continuous-factor.md) 𝓜=𝓜_k,
with its rank normalized by dim_𝓜 𝓜=1. We use projective left modules.
For a matrix on free modules the dimension of its image is its
matrix rank, also on summands by extending the map by zero. Indeed
regularity splits images of matrices. All finite complexes of
finitely generated projectives are thus split in the derived category
and their cohomology modules are again finitely generated projectives.

**Theorem.** There are an exact enhanced functor and an autoequivalence

    Ψ : 𝓥 → per 𝓜,              β : per 𝓜 → per 𝓜

such that β multiplies the ranks of projectives over 𝓜 by λ, preserves
cohomological degrees and Ψ Φ ≃ β⁻¹ Ψ. Here dimension over 𝓜 means
the rank of a projective, with no reference to the length of a
resolution. For each X∈𝓥 put

    b_i(X) = dim_𝓜 H^{−i} Ψ(X),               i∈ℤ.

Only finitely many terms are nonzero. For any Y∈𝓗 there is a
degree-by-degree asymptotic formula

    dimₖ Hom_𝓥(X,ΦᵐY[i])
          = λᵐ ρ(Y) b_i(X)/ρ(r) + O_{X,Y}(θᵐ),                   (1)

where θ<λ is independent of X,Y. For fixed X,Y the degrees with
nonzero groups are uniformly bounded as m→∞. The reverse maps
are given by Serre duality. In particular

    lim λ^{−m} dimₖ Hom_𝓥(Y,Φ^{−m}X[i]) = λ ρ(Y) b_{d−i}(X)/ρ(r).

For the original Euler matrix on D_fd(L), or its normalization
NπᵗJπ, there is an exact Euler formula

    Σ_i (−1)^i b_i(X) = (N/λ)(1−(−1)^d/λ) w(X).                   (2)

Thus every nonzero heart object has nonzero image under Ψ. For any
two nonzero heart objects, total graded Hom in (1) has positive
leading constant and growth rate log λ. The statements are about
the actual nonnegative dimensions, including when some of the b_i
vanish. No genericity assumption on Y is needed.

## 1. Resolving the real coordinate by matrices

At the initial stage take the composite

    Ψ₀ : per T → per A → per 𝓜

of extension to H⁰T=A and along A→E→𝓜 from the infinite predecessor
ring. Restrict to D_fd(T), whose objects are perfect by smoothness.
For X∈per T choose a bounded complex P of finite projective left
A-modules representing A⊗ᴸ_T X. For Y∈A-mod,

    RHom_T(X,vᵐY) ≃ RHom_A(P,FᵐY).

Indeed vᵐY is its ordinary heart object. Compute using the ordinary
Hom complex from P. Each term is a sum of vertex spaces of FᵐY,
and each differential is a rectangular matrix over A acting on
columns of these spaces. This uses Hom_A(Ae_i,U)=e_i U, with
precomposition by right multiplication corresponding to the left
action of the same entry. After extending to whole free modules by
zero, apply the [rank estimate](2026-12-16-130847-infinite-predecessors-a-simple-ring-and-the-von-neumann-continuous-factor.md#3-the-rank-estimate)
to all these matrices, including the vertex projections.

The resulting ranks are exactly the dimensions of the images in
Hom_𝓜(𝓜⊗_A P,𝓜) as right projectives. To see the sided convention,
a map of finite free left modules is right multiplication on rows
by a matrix. Its dual acts on columns by that matrix. They have
the same rank since the matrix can be split by a generalized inverse,
and the two image idempotents are equivalent. This remains true on
projective summands. Taking the dimension of each term and subtracting
the ranks of the adjacent differentials proves (1) with Ψ₀ for
X∈𝓥₀ and Y∈A-mod. In particular the support in i is uniformly
finite. The use of regularity is that the dual complex computes the
dual of cohomology in opposite degree.

## 2. A Morita self-equivalence of the factor

Retain the scalar matrix rings D_m indexed by paths of length m
in the [tower](2026-12-16-130847-infinite-predecessors-a-simple-ring-and-the-von-neumann-continuous-factor.md#2-the-scalar-matrices-and-the-nilpotent-ideal).
Let P_i=𝓜 e_i and put

    P' = ⊕_{i←j} P_j,

using all the individual edges. Removing the **first** edge gives
an algebra isomorphism

    𝓜  ≃  End_{left 𝓜}(P')ᵒᵖ.                                     (3)

In detail, D_{m+1} consists of matrices between paths with a
common last label. Group them by the first edge of the input and
output. The blocks are the corners of D_m by the corresponding
starting vertices of the suffixes. These are precisely the matrices
of the opposite endomorphism algebra on the indicated direct sum of
left D_m-projectives. The identifications commute with extension at
the other end. In the rank on the target, measured by the
dimension over 𝓜, each primitive path idempotent now has λ times
its old weight since the suffix is one step shorter. This proves
continuity in both directions, and finite sums and corners of the
dense union are dense in the corresponding matrices of 𝓜.
Thus (3) holds on completions.

Use (3) as the right action on P' and put β=P'⊗_𝓜−. It is a
Morita equivalence since P' is a finite projective generator. It
multiplies the rank of each projective by λ, by the same comparison
on matrices. In particular this is an equivalence with a distinguished
scaling of the normalized dimension.

On A the map of (3) is precisely the matrix substitution: take the
first step and then the limiting expansions of each entry, which
is the definition of A→𝓜. Hence

    Ψ₀ h ≃ β Ψ₀                  on per T.                          (4)

Here are details to include the higher maps of T. After reduction
to A on the left, the bimodule of h has underlying left module a
sum of projectives in degree zero, with summands for the individual
edges. This follows from the [row formula for h](2026-12-16-120921-one-ordinary-module-remembers-the-self-embedding.md#2-the-graded-maps-in-the-left-quotient).
As an A–T-bimodule it is therefore an ordinary A-bimodule via
T→A, by the standard t-structure for the connective algebra
A⊗Tᵒᵖ. Its right action on each block is read by precomposition
into heart modules. Under h ⊣ v this precomposition is exactly
the action of A on F of those modules. Evaluating on the regular
module identifies all matrix entries with the substitution.
After extension to 𝓜 this is just (3) restricted to A, proving (4)
as a bimodule identity.

Since h v≃1 and v preserves finite objects, (4) gives Ψ₀ v≃β⁻¹ Ψ₀
on 𝓥₀. On the stage Φ^{−a}𝓥₀ use β^a Ψ₀ Φ^a. The consecutive
identifications just proved give a functor on the increasing union,
with the stated equivariance. For example use the sequential colimit
of the fully faithful inclusions of enhanced categories. Natural
identifications on consecutive arrows give the compatible system
by composition. This constructs Ψ.

For X=Φ^{−a}X₀, Y=Φ^{−b}Y₀ now calculate at the initial stage with
exponent m+a−b. The identities b_i(X)=λ^a b_i(X₀) and
ρ(Y)=λ^{−b}ρ(Y₀) give exactly (1). Serre duality identifies the
dual of Hom(Y,Φ^{−m}X[i]) with Hom(X,Φ^{m+1}Y[d−i]), as claimed.

## 3. Intersection and rank

For x=[X] in the initial stage the class of X in K₀(per T) in the
projective basis is E_Tᵗ x where E_T is the Euler matrix on the
simple basis. Indeed use the pairing χ_T(X,S_i) for each i.
The normalized dimension of the i-th vertex over 𝓜 is r_i.
Thus the left side of (2) is xᵗ E_T r. By the [Euler calculation](2026-12-16-111717-periodic-points-torsion-linking-and-entropy-in-the-ordinary-cartan-group.md#1-iteration-inside-a-fixed-compactification),

    E_T = N πᵗ J (I−ε g⁻¹) π,         ε=(−1)^d,
    π r = (1/λ, 1−1/λ)ᵗ,           J = ((0,−1),(1,0)).

The matrix g fixes the ray of π r with eigenvalue λ. Since
λ (π x)ᵗ J π r=w(x), this gives (2) at the initial stage and
hence everywhere by equivariance. For a nonzero heart object π x
is nonzero and integral, with ρ>0. Irrationality of λ gives
w(x)≠0. This proves the final assertions.

Both coordinates of the stability charge now have descriptions by
positive dimension functions. For the imaginary part take the
ordinary positive rank of the [forgetful image](2026-12-16-111239-inverting-the-embedding-gives-a-noncommutative-projective-scheme.md#2-forgetting-the-matrices)
in the graded path category. For the real part use the signed Euler
sum of the continuous dimensions after reading paths from the other
end. On the torus the corresponding two Perron vectors are widths
and heights. Formula (1) retains the individual degrees lost in
the Euler sum.
