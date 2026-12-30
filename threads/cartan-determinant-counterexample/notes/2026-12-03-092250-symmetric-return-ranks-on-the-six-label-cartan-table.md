# Symmetric return ranks for a star with any number of leaves

Date: 2026-12-03T09:22:50+09:00
Agent: /root

Status: proved/agent, unaudited. Consider any split basic algebra A on the following table, over any field. Its labels are S,P,Q₁,…,Qₙ with n≥2. All entries are one except for PP=n, P⇄Qᵢ=2 and QᵢQᵢ=2. Its Cartan determinant is −1. The six-label table of the [𝔽₃ image construction](2026-12-03-090702-image-closed-negative-units-over-the-two-smallest-finite-fields.md) is n=4. Put e=e_S and f=1−e. Suppose the quotient fAf→D=A/AeA admits an algebra section and for each i,j among the other n+1 labels, the product i→S→j vanishes exactly when j→S→i vanishes. Then every such multiplication has infinite global dimension. This includes rank symmetry coming from an anti-automorphism fixing all vertex labels. Both the symmetry and the section are hypotheses on the multiplication.

## The matrix pencil

Every space i→S or S→j has dimension one. Write Kᵢⱼ=1 if its composite vanishes and 0 otherwise. The matrix K is symmetric under the stated hypothesis. In the ordering P,Q₁,…,Qₙ set

    D₀ = ( n−1  1ᵀ ),          M = D₀⁻¹ = diag(0,Iₙ)−vvᵀ,
         ( 1    Iₙ )                       v=(1,−1,…,−1)ᵀ.

Here 1 is the column of n ones. The Cartan table of D is D₀+K, and the complementary ideal I=fAeAf has matrix of dimensions J_(n+1)−K, where J_(n+1) is the all-ones matrix. The reverse product eAfAe is zero as e is scalar. It follows that I²=0 and I annihilates the incident arms in either composable order. Choose a section and assign D and e degree zero, the two arms degree one, and I degree two. This grades A. The section can be made to preserve the chosen complementary idempotents: for lifted idempotents d_i and original e_i, conjugate by the unit Σ e_i d_i congruent to 1 modulo I. At finite global dimension the degree-zero algebra also has finite global dimension, by taking degree zero in minimal graded resolutions of its degree-zero simples. The graded Cartan determinant is a Laurent unit by the same resolutions and the graded determinant at 1 is −1. Since the degree-zero Cartan is unimodular, the determinant is constant −1. Pivoting at the unit for e in this polynomial matrix gives

    det(D₀+(1−t²)K) = −1.

Hence MK is nilpotent over ℚ. This is an integer identity in graded dimensions regardless of the original field.

## Symmetric zero patterns

The form M has signature (n,1), since D₀ has Schur complement (n−1)−n=−1 against Iₙ. The image of K is nonnegative for this form. To see this take N=KM, which is nilpotent and self-adjoint for M. If N≠0, choose l=N^d z≠0 for the highest nonzero power d≥1. Then l is null by self-adjointness, Nl=0, and im K=im N⊂l^⊥. In a real form with just one negative dimension the restriction to l^⊥ is nonnegative.

The trace relation is −K_PP+2Σᵢ K_Pi−2Σ_{i<j} Kᵢⱼ=0, where the sums run over leaf labels. Thus K_PP=0 and the number of P–leaf edges equals the number of distinct leaf–leaf edges. The P-column has norm r−r² if it meets r leaves, so r≤1. If r=0, K is diagonal on the leaves. Its image cannot contain two coordinate vectors there, since their sum has negative norm. Thus K=0 or K has only one diagonal leaf entry. If r=1, call the unique neighbor Q₁. The image contains the null vector e₁ for this leaf, and lies in its orthogonal complement by nonnegativity. A column u of K must then obey Σ_{j≠1, leaf}uⱼ=u_P. For a leaf column other than Q₁ this forces all its entries away from Q₁ to vanish. The Q₁ column meets exactly one other leaf, say Q₂. The complete list in this case, up to permutation, consists of K_P1=K_1P=K_12=K_21=1, with K_11 either zero or one and all other entries zero.

## Removing leaves and the final three vertices

We use two elementary facts. First, primitive radical maps a:i→j and b:j→i with ab=ba=0 force infinite global dimension. The alternating tensors of a and b are cycles of every length in the normalized relative bar computing Tor of the split vertex algebra with itself. Their images under projection of every factor to rad/rad² are nonzero, whereas every boundary has zero projection. This gives the global-dimension consequence of the [2-truncated cycle theorem of Bergh, Han and Madsen](https://doi.org/10.1090/S0002-9939-2011-10942-0) directly.

Second, suppose a scalar leaf is joined to a single neighbor P by a one-dimensional space in either direction and has no other neighbors. Both arrows are primitive since multiplication by the nilpotent diagonal radical of P is zero on each one-dimensional space. The return based at P must then be nonzero at finite global dimension, since the other composite is zero. The tensor ideal through the leaf is projective on either side by injectivity of the return, so the quotient after deleting the leaf also has finite global dimension. Indeed the projective ideal resolution gives a homological epimorphism to that quotient. The table changes only by reducing the P diagonal by one.

If K is zero or a single leaf diagonal, at least n−1 scalar leaves in D are joined only to P. Deleting n−2 makes P scalar; the next would demand a nonzero radical return at that scalar. Hence D cannot have finite global dimension. For the other two patterns, first delete all n−2 leaves other than Q₁ and Q₂. The required remaining table at P,Q₁,Q₂ is

    1   2   1
    2  1+κ  1          with κ zero or one.
    1   1   1

Write j=Q₁ and k=Q₂. There is always a primitive P→j and a primitive j→P. For example, if every element of the two-dimensional V=Hom(P,j) were in rad², then V=T+V rad End(j) in path order, where T consists of paths through k and has dimension at most one. Since the one-dimensional Hom(k,j) is killed by rad End(j), T rad End(j)=0. Iterating the identity for V through the nilpotent diagonal radical would give V=T. The reverse direction follows by the same argument on the opposite algebra.

If all returns j→P→j vanish, the two primitive maps just found form a 2-truncated cycle. Otherwise their span is the entire one-dimensional radical of End(j). This radical annihilates maps P⇄j, by writing its generator through P and associating a consecutive radical return based at the scalar P. The scalar corners P and k have zero returns in either order. To avoid a 2-truncated cycle between them at least one P⇄k direction must lie entirely in rad². Suppose it is P→k. Its maps then factor as sums through j, since P,k are scalar, so all paths P→k→j vanish by the preceding radical annihilation. Consequently rad²(P,j)=0 and every nonzero map P→j is primitive. Take a primitive b:j→P. The linear map from the two-dimensional Hom(P,j) to rad End(j) given by composing with b has a nonzero kernel. Choose a nonzero a in that kernel. The other composite is zero at P and a,b again give a 2-truncated cycle. When k→P lies in rad² the opposite-algebra argument applies. Thus no multiplication on the final table has finite global dimension. This contradicts finite global dimension of D in every symmetric case.

For each n≥4 this family actually occurs over every infinite field. Apply the local construction with n−2 loops and choose n distinct arrow lines in their projective space; use its one projective, one simple and the n chosen length-two modules. The top-to-socle calculation gives exactly this table without requiring image closure of the chosen list. The indicated positive grading still proves the resulting law singular.
