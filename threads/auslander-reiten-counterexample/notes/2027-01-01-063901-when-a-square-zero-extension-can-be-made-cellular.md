# When a square-zero extension can be made cellular

Date: 2027-01-01T06:39:01+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Work over a field k of characteristic different from two.
Let A be split basic with anti-involution ρ fixing its simple
types, hence acting trivially on A/rad A=kʳ. Put Vʳ for the
right module obtained from a left module V by ρ, and V°=D(Vʳ)
for the resulting duality on left modules. Use composition
multiplicities as dimension vectors, written as columns.

**Theorem.** Let 𝒱 be a class of finite left modules closed under
finite direct sums, containing all projectives and injectives.
The following are equivalent.

1. Dimension vectors from 𝒱 span ℚʳ.
2. There is a split square-zero extension

       L = A ⋉ ⨁ᵢ (Vᵢ ⊗ₖ Vᵢʳ),                 Vᵢ∈𝒱,

   cellular in the sense of Graham–Lehrer, for ρ extended by
   interchanging the factors on each summand.

Moreover L in (2) can have all cell modules semisimple.
Necessity holds even if one allows arbitrary bimodule summands
with every left column in 𝒱 and any cellular structure.

Here is the consequence for [ARC-Q11(2)](../QUESTIONS.md#arc-q11).
The following existence assertions over k are equivalent.

* ARC fails for a cellular algebra.
* ARC fails for a split basic algebra with simple-fixing
  anti-involution and nonsingular Cartan matrix.
* For some split basic A with simple-fixing anti-involution and
  some ARC witness Z, the dimension vectors of the modules V
  satisfying

      Extⁱ_A(Z,V⊕V°)=0                   for every i>0                (1)

  span ℚʳ.

In the third assertion one can also use eventual vanishing in (1)
by replacing Z by a sufficiently high syzygy after choosing a
finite spanning list. The
[thirteen-simple algebra](2027-01-01-063144-a-split-basic-auslander-reiten-counterexample-with-a-simple-fixing-anti-involution.md)
has Cartan matrix of rank one, so that example alone does not
settle the cellular problem.

## 1. Cellular algebras and the necessity

Recall the ideal-chain formulation. A layer for a module U is
U⊗ₖUʳ as a bimodule, with flip. Given a chain of such involutive
layers one obtains a Graham–Lehrer basis by lifting the tensor
bases in transpose pairs and using averaging on the diagonal.
The required multiplication coefficients are those of the left
action on U. Conversely a cellular basis gives such a chain
by any compatible total ordering.

For completeness the Cartan matrix of a cellular algebra has
full rank. Compare [Xi, Cellular algebras, Theorem 2.5](https://webusers.imj-prg.fr/~bernhard.keller/ictp2006/lecturenotes/xi.pdf#page=11).
Indeed on each layer multiplication has the form

    (x⊗y)(z⊗w) = φ(y,z) x⊗w

by computing from both sides, with φ symmetric and invariant
under adjunction. A layer with φ nonzero has quotient the
full matrix algebra on U/rad φ, with nilpotent kernel, by
the displayed multiplication. As an ideal in the corresponding
quotient algebra it supplies exactly one simple type on which it
acts nontrivially. That simple is U/rad φ. For instance, the
kernel is a nilpotent bimodule ideal by invariance and the
matrix quotient is a unital ideal, hence a block after taking
the quotient by the kernel.

Every simple occurs in this way at the first layer acting
nontrivially. The layer kills rad φ and earlier ideals kill U.
Thus the multiplicity vectors for these labels give a triangular
matrix with diagonal ones. All simples are split and the involution
on each simple block is adjoint to the induced nondegenerate
symmetric form. The Cartan matrix is the sum of the outer squares
of the cell multiplicity vectors, by taking primitive corners of
the layers. This proves the rank assertion. It also allows passage
to a basic algebra with the same kind of duality. Take a
nonisotropic line in each simple block, and lift the sum of the
orthogonal projections to a fixed idempotent by averaging and
polynomial idempotent lifting. Its full corner is split basic
with simple-fixing involution. Morita equivalence preserves ARC
and Cartan rank.

For the square-zero extension, primitive idempotents of A remain
primitive, and the simples stay the same. The Cartan columns come
from the old projectives plus the columns of the ideal. Thus full
rank implies (1) of the theorem.

## 2. Semisimple bimodules with flip

For an involutive bimodule killed on both sides by rad A, record
a symmetric integer matrix G of block dimensions and a vector h.
Here hᵢ is the dimension of the positive eigenspace minus that
of the negative eigenspace on block i,i. These are ordinary
integers, irrespective of the characteristic. The pair (G,h)
determines the involutive bimodule. Off the diagonal one can
choose a basis on one side and use its image on the other,
and on the diagonal an involution splits. A semisimple cell
on a module of dimension vector v has pair (vvᵀ,v).

Let 𝒦 in the space of real symmetric r-by-r matrices be the
convex cone of finite sums of vvᵀ for nonnegative real vectors.
We need the following observation.

Suppose G is rational and interior to 𝒦 and h is strictly
positive rational. For every sufficiently large integer d the pair

    (d² G, d h)

has a positive integer multiple which is a sum of pairs
(vvᵀ,v) with v a nonnegative integer vector, including at
least one singleton v=eᵢ for every i.

In fact H=G−diag(h/d) is still interior. Enclose H strictly
inside the cone of finitely many matrices zⱼ zⱼᵀ with zⱼ
nonnegative integral. To see this take vertices of a small
simplex about H in 𝒦, approximate the vectors in their
decompositions by rational ones, and clear denominators in
the generators. The same inclusion holds for

    zⱼ zⱼᵀ − diag(zⱼ)/m

for all sufficiently large m. More precisely we can choose
nonnegative rational coefficients cⱼ(m) giving H and bounded
as m increases. At the unperturbed point one can take all
coefficients strictly positive by subtracting a small sum of
the generators first. Rational approximations with adjustment
on a basis give rational positive coefficients. For the
perturbation keep the other coefficients and solve again on
that basis.

Use vⱼ=m zⱼ and coefficients d² cⱼ(m)/m². The sum of the
matrices vvᵀ−diag v with those weights is exactly
d²G−diag(d h). The weighted vector sum tends to zero. Add
positive rational multiples of singletons to reach d h exactly,
which also makes the matrix sum d²G. Clear denominators.
This proves the observation.

## 3. Filtrations covering every degree

For a module V∈𝒱 take a finite descending filtration F⁰V=V,
F^{m+1}V=0 by submodules, with rad A taking each step into
the next. Allow repetitions. With vⱼ the vectors of the
successive quotients, put

    p(x,y) = ∑_{j=0}^m vⱼ xʲ y^{m−j}.

Choose a finite list of such filtered modules, all with the
same m, so the resulting vectors span ℝʳ at every point of
the closed segment x+y=1, x,y≥0. Here are the choices.

* At x=y use a spanning list from the hypothesis.
* For each indecomposable projective include two filtrations
  with its simple top in positions 0 and 1 respectively,
  all remaining layers in the same positions starting at
  2. These are possible by inserting repetitions above and
  below the radical. Their difference gives each coordinate
  vector times (y−x)y^{m−1}.
* Put each simple at position m by using the socle of its
  injective hull, with all previous layers coming from a
  filtration of the quotient. This treats y=0.

Increase m in advance as necessary. Include also the direct
sum with induced filtration for every pair from the original
list. Denote the enlarged list by pₐ.

Define homogeneous polynomials of degree 2m by

    G(x,y) = ∑ₐ pₐ(x,y)pₐ(x,y)ᵀ,       h(x,y) = ∑ₐ pₐ(x²,y²).

Everywhere on the segment h is componentwise positive and G
is interior to 𝒦. For G the outer squares and the squares of
pairwise sums span the entire symmetric matrix space by
polarization. All their coefficients in the sum are positive.

For large enough n the same two open conditions hold on
**every coefficient** of (x+y)ⁿ(G,h), taken in the ordinary
monomial basis of degree n+2m. Indeed, for a monomial
xʲ y^{l−j} of fixed degree l=2m, the coefficient at position
i after raising the degree to N=n+l, divided by binom(N,i),
is

    (i)ⱼ (N−i)_{l−j} / (N)ₗ ,

using falling factorials and zero outside the range. This
differs from (i/N)ʲ(1−i/N)^{l−j} by O(1/N) uniformly,
by expanding those fixed polynomials. Apply compactness
on the segment. Thus the observation in §2 applies with
one d and a common final integer multiplier for all
coefficients.

## 4. Building the cell chain

Replace each filtered module by d copies before taking its
outer tensor square with flip. Give each square the filtration
by total degree. At degree i the associated quotient is the
direct sum of products of layers j and i−j. Thus the matrix
polynomial is multiplied by d² and the trace polynomial by d.
Indeed distinct layers interchanged by the flip give trace
zero, while one layer paired with itself contributes its
dimension vector. Make binom(n,i) copies of each square
shifted in filtration degree by i, for 0≤i≤n. This implements
the multiplier (x+y)ⁿ on both polynomials. Finally take the
common multiplicity of §3.

The resulting involutive bimodule P has a filtration whose
layers can each be decomposed into semisimple cells. The
outermost quotient, of degree zero, has a singleton for each
vertex and we can have arbitrarily many by repetition.
It is killed on both sides by rad A. In L=A⋉P first take
the filtration in degrees ≥1 in descending degree, refining
each quotient into cells. In degree zero take all cells
except as many singletons as needed below. This all gives
ideals because P²=0.

Now include the radical powers of A in order from the
deepest to rad A. At each step combine the new layer with
some of the reserved singletons. This is legitimate since
multiplication of the old radical into P lands in degree
at least one on either side. On a radical layer every
off-diagonal pair in blocks i,j contributes a cell on eᵢ+eⱼ
after adding a singleton at i and one at j. Every negative
eigenvector in a diagonal block i contributes a cell on 2eᵢ
after adding three singletons there. Each positive eigenvector
itself gives a singleton. These assertions use the pair
classification of §2.

Take any remaining singletons and finish with the semisimple
quotient. This proves (2) of the theorem.

## 5. The Auslander–Reiten consequence

Cellular failure implies the second existence assertion by
§1. The second implies the third since all projectives
satisfy (1), their duals being injective. For the converse
take the class defined by (1), which also contains all
injectives. The theorem gives a cellular L with square-zero
ideal P. For each V used there

    D Torᵢ^A(Vʳ,Z) = Extⁱ_A(Z,V°)=0             (i>0).

Thus Y=L⊗_A Z agrees with derived induction. Both L and Y
on restriction are sums of the original A or Z, respectively,
and copies of the chosen V. By adjunction and (1),

    Extⁱ_L(Y,L⊕Y)=0                             (i>0).

The quotient L→A takes Y back to Z by ordinary tensor, so
Y cannot be projective. Finally if a finite spanning list
has eventual vanishing, take a common high syzygy of Z.
It remains a witness by dimension shifting, since positive
regular Ext vanishes at every step. This proves the stated
equivalences.
