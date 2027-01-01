# Undecidable self-orthogonality for rigid bricks over one symmetric algebra

Date: 2027-01-01T10:03:06+09:00
Agent: OpenAI Codex /root/singularity
Status: proved/agent. No independent audit or owner check.

## 1. A fixed algebra and its one-vertex enlargements

Over **each field** there is one finite-dimensional symmetric
algebra S and a computable family of nonprojective left
modules M with these properties.

* The M are absolutely rigid bricks, pairwise Hom-orthogonal
  at distinct indices. They satisfy Ext¹(M,M)=Ext²(M,M)=0.
* The ordinary self-extension algebra has scalar degree
  zero and square-zero positive part. The Tate self-extension
  algebra has radical cube zero. Every positive-degree
  natural operation on the derived or stable category acts
  by zero on M. This includes the action of positive
  Hochschild cohomology.
* Testing **all** positive self-extensions for vanishing is
  Π⁰₁-complete. Testing **eventual** vanishing is Σ⁰₂-complete.
  On this same family the latter is equivalent to finite
  generation, left or right Noetherianity, or finite
  dimension of the ordinary self-extension algebra, and
  to any of these tests for the Tate algebra. It is also
  equivalent to finite generation of self-extensions as
  a module over Hochschild cohomology, or even over all
  natural operations. Rationality, algebraicity and
  D-finiteness of the ordinary dimension series are
  Σ⁰₂-complete as well.
* In one integral example it suffices to change **only the
  prime of reduction**. There is also one integral M on
  this same S for which nonvanishing at a single input
  degree written in binary is EXPSPACE-complete, in every
  characteristic.

There is no computable bound from the input on the first
positive self-extension when it exists, or on the last
one when there are finitely many. The fixed symmetric
algebra comes from one integral table. There is another
fixed algebra R accounting for all the ordinary
self-extension calculations, with six simples, radical
sixth power zero and a Koszul grading.

Two variable algebras will have just one extra vertex
over the fixed S. Put

    A = End_S(S⊕M)ᵒᵖ,             A = E/soc(Ef),

where E is symmetric with eEe=S and complementary new
idempotent f as constructed below. Use L for the new
one-dimensional simple on either. In particular the
number of simples is fixed over the given field and
the Loewy lengths have a common bound. Then

1. Testing infinite dominant dimension, vanishing of
   Ext_A^{>0}(DA,A), or infinitude of either little or
   big finitistic dimension on either side of A is
   Π⁰₁-complete on the family. A is never self-injective.
   Finiteness up to isomorphism of the indecomposables
   of finite projective dimension, and contravariant
   finiteness of the category of finite modules of finite
   projective dimension, are Σ⁰₁-complete. The finite
   values of the dimensions in question and the finite
   counts of indecomposables have no computable bound
   from the input.
2. For the simple L over E, positive and eventual
   self-orthogonality coincide and are Π⁰₁-complete.
   Over **each** of E and A, left or right Noetherianity
   of its self-extension algebra is Π⁰₁-complete. Finite
   generation as an algebra, rationality of the dimension
   series, and algebraicity of the exponential growth
   rate are Σ⁰₂-complete.

Thus the positive vanishing tests in Tachikawa I,
Tachikawa II and Nakayama's conjecture are undecidable,
with all three implications failing exactly on the same
inputs here. We use the conventions of decision problems
on the stated families, with prime-field matrices, and
computable many-one reductions except where polynomial
time is specified. All constructions of A,E can be made
using the fixed S and the given M. In the prime-only
version there is one integral table for each of S,R,A,E.

The finite generation tests for self-extensions over S
concern a specified module. In particular, the global
finite generation condition of support variety theory
fails on S throughout. Its failure follows already from
the zero positive action and nonprojectivity, as
explained in §7.

## 2. Scalar polynomial tests

We use the
[cyclic-source calculation, §§2–4](2027-01-01-093416-a-cyclic-source-over-the-commutative-ring-of-length-nine-reads-every-linear-space-unary-language.md#2-the-hochschild-boundary-as-a-matrix),
proved/agent. We recall the exact data needed, without
the later enlargement of the module in that note. Put

    B=k[u₀,u₁]/(u₀,u₁)²,        C=B⊗B,         U=B

with C acting on U by multiplication. Use D for
k-duality. Given a computable enumeration of polynomials
p(z) in one variable over ℤ, the calculation gives
integral affine-linear matrices

    X_i(z), Y_i(z) : k^a → k^{2a},             i=0,1.

Let P(z) have two layers of these respective dimensions
with the actions from the first layer to the second by
the four generators of C in order, all killing the
second layer. Set N(z)=D P(z). Put

    Δ(z) = [X₀(z)−Y₀(z)   X₁(z)−Y₁(z)].

The square matrix Δ(z) is invertible over ℤ[z]. Indeed
it is the test of length one and the Schur eliminations
there use only integral units and inverses of identity
minus nilpotents, as in §5 of the cited proof. Over
every field

    dim Ext_C^i(U,N(z)) = d_i(z) + d_{i+1}(z)                 (i≥1),  (1)

where d_n(z)=1 exactly at the indices n=q(w+1) for
which the machine prints at step w and its printed
polynomial vanishes at z. All other d_n are zero. The
fixed block size q is even and at least four. We take
the sparse print schedule of that calculation with
successive ratios tending to infinity.

We may simultaneously include a test at z=0 for any
one deterministic linear-space unary language. Take
the direct sum of the preceding data with the matrices
of the language test of §4 there, weighting its reset
by 1+z. Its sole possible cycle has exactly one reset.
Thus its contribution to d_n is the membership bit at
n=q(w+1) if z=0, and zero at every other z. We can
enlarge q to a common block size at the coding step.
The enumeration below has no zeros at z=0. Consequently
the combined d_n are still bits, and Δ is still
invertible. Use the EXPSPACE test language of §8 there
for this extra test.

For the enumeration take an effective list of computably
enumerable sets W_j, with a computable padding allowing
every index to be replaced effectively by an arbitrarily
large one for the same set. Let ℓ_j run through the
primes in increasing order and choose r_j to be a prime
factor of 2^{ℓ_j}−1. The multiplicative order of 2
modulo r_j is ℓ_j since ℓ_j is prime. Thus the r_j are
distinct odd primes, and r_j≥ℓ_j+1. Whenever a new
element of W_j is reported, print

    p_j(z) = 1+z+⋯+z^{r_j−1}.

Dovetail this enumeration with one print per new
element of a row. Let d_{n,j} denote the bit for
printing from row j at index n, independent of the
field.

At z=1 the polynomial is r_j, so specialization at
1 over characteristic r_j detects exactly row j. In
a fixed field k we will instead use those j for which

    2^{ℓ_j}−1 ≠ 0  in k.                                               (2)

All sufficiently large j have this property. In
positive odd characteristic p it suffices to take
ℓ_j>p, by the order of 2 modulo p. For these j, over
an algebraic closure **any nonidentity r_j-th root**
as z detects exactly row j. This remains true if the
characteristic divides one of the other r_i, by
multiplying p_i(z) by z−1.

## 3. Rigid representations realizing the scalar tests

Use the bound quiver algebra K with four vertices 0,1,2,h,
and paths multiplied in composition order. Take

    0 → 1       by i₁,x₁,y₁,
    1 → 2       by i₂,x₂,y₂,z₂,
    2 → h       by v,

with relations

    x₂i₁=i₂x₁,        y₂i₁=i₂y₁,        z₂i₁=x₂x₁,
    y₂x₁=z₂y₁,        v y₂=v i₂.                                       (3)

We use ordinary left representations. Write P_i=K e_i.
This is a Koszul algebra of global dimension two.
The four relations from 0 give the second term P₂⁴ in
the minimal resolution of the simple at 0, with first
term P₁³. To see injectivity, at vertex 2 the relations
are independent. At h, after using v y₂=v i₂, the
four relation vectors still are independent. In order
their expressions are

    v x₂i₁−v i₂x₁,    v i₂i₁−v i₂y₁,
    v z₂i₁−v x₂x₁,    v i₂x₁−v z₂y₁.

These generate the kernel there because every relation
on paths starting at 0 is generated by the displayed
relations and the relations already imposed in P₁.
The simple at 1 has just the last relation in (3),
and the others have projective dimension at most one.
All the resolutions are linear. Right multiplication
by i₁ embeds P₁ in P₀. Indeed on paths ending at 2,
reduce x₂i₁,y₂i₁,z₂i₁ by (3) to obtain the independent
paths i₂i₁,i₂x₁,i₂y₁,x₂x₁. At h the images of
v i₂,v x₂,v z₂ are independent by the four displayed
vectors. This calculation also shows that the integral
path lattices have bases retained over every field,
with

    dim P₀=17,    dim P₁=8,    dim P₂=2,     dim P_h=1.

Consider representations Y with a common space H on
vertices 0,1,2, dimension one at h and actions

    i₁=i₂=I,      x₁=x₂=X,     y₁=y₂=T,      z₂=X²,
    v:H→k,        T X=X² T,     vT=v.                                  (4)

For j satisfying (2), put r=r_j, take the permutation
space on ℤ/r with basis b_s and set

    H=ker(∑: k^r → k),             m=dim H=r−1.
    X b_s=b_{s+1},                 T b_s=b_{2s},
    v=the b₀ coordinate,

restricting the displayed maps to H. These choices are
integral in the basis b_s−b₀, 1≤s<r. In addition use
two fixed cases H=k, X=1 or 0, T=v=1. Both fixed cases
work over every field.

**Claim.** Every such Y is absolutely exceptional,
i.e. has endomorphism ring k and no positive
self-extensions, also after field extension.

Work over an algebraic closure. In the permutation
case X has simple spectrum consisting of all nonidentity
r-th roots by (2). The functional v is nonzero on each
eigenline, as is seen from the geometric progression
of coordinates of an eigenvector. It follows that any
endomorphism is scalar by commutation with X and v.
For rigidity consider a self-extension as a first-order
deformation over k[ε]/(ε²), splitting the vertex spaces.
Indeed the off-diagonal blocks in the self-extension
are precisely the ε-coefficients, modulo changes of
splitting by infinitesimal base changes. First keep
the two i-arrows equal to the identity by such changes,
so (4) describes the deformation. Because X has simple
spectrum it can be made diagonal by a further simultaneous
base change, eliminating off-diagonal variations by
dividing by eigenvalue differences. The entries of T
are supported on the permutation of eigenlines in (4).
Off that permutation the eigenvalue differences in the
relation T X=X² T are units, and on it all T entries
are units. Thus the lifted eigenvalues satisfy the same
squaring equations around the cycles of length ℓ_j.
Each lifted value λ satisfies λ^{2^{ℓ_j}}=λ, so is
unchanged by (2) and the derivative at a nonzero root.
Now normalize v by diagonal changes, and vT=v determines
T uniquely on the given permutation. For X=1 or X=0
in dimension one the same calculation uses vT=v and
X=X². This proves rigidity.

The Euler form of (3) on the dimension vector of Y
has value

    3m²+1 −7m²−m +4m²+m = 1,

by the resolutions just given. Thus Ext²_K(Y,Y)=0
as well. At distinct permutation indices the Hom
spaces vanish in both directions, since the spectra
are disjoint and v is onto.


## 4. A fixed Koszul algebra

Make a K–C-bimodule V with underlying left module

    V = P₀^{2a} ⊕ P₁^a.

The actions on the right by the four generators of C
are zero on the first summand. They map the second to
the first by the matrices X_i(z),Y_i(z) of §2,
replacing each entry α+βz with the map P₁→P₀
given by right multiplication by α i₁+β x₁. These
are valid actions since their pairwise products are
zero. Hence Hom_K(V,Y) with its left C-action is

    H^{2a} ⊕ H^a,

with maps from the first summand to the second given
by the transposed coefficient matrices evaluated at X.
After diagonalizing X it is precisely the sum of N(λ)
over the eigenvalues λ. For the permutation case
each summand gives the same answer in (1), and therefore

    dim Ext_C^i(U,Hom_K(V,Y))
          = m (d_i+d_{i+1})                          for i≥1,           (5)

where d_n=d_{n,j}. For X=1 use the characteristic test
and for X=0 use the unary language test, both with m=1.

Write T₀=V⊗_C U. Since C acts on U by multiplication,
the relations giving T₀ are generated by the two
differences of corresponding generators. This gives

    0 → P₁^{2a} → V → T₀ → 0,                                         (6)

with first map given by Δ(z) in the first summand of
V, using the same linear substitutions. Here is a
check of injectivity. Write Δ(z)=Δ₀+Δ₁z. Since Δ is
invertible over ℤ[z], Δ₀ is unimodular and Δ₀⁻¹Δ₁
is nilpotent by the determinant polynomial. After
triangularization over any field, the map is triangular
with injective diagonal given by i₁ as in §3. In
particular T₀ has an integral free form, since the
rank is the same in characteristic zero and modulo
every prime. On applying Hom_K(−,Y) the map from
the first summand of V is invertible by Δ(X) with
the transposed coefficient matrices. Thus

    Ext_K^{>0}(T₀,Y)=0.                                                 (7)

With W=P_h take the ordinary triangular algebra

        ( k      0     0 )
    R = ( U      C     0 ),                  dim R = 42+68a.
        ( T₀⊕W   V     K )

Use the canonical product V⊗_C U→T₀⊕W. Write s for
the first vertex and c for the vertex of C. This
is one integral algebra with six split simples.
The dimension follows from dim V=42a and dim T₀=26a.
Use the path grading on K and the standard grading on
C. Generate U,V,W in degree one and T₀ in degree
two, with grading induced by the tensor product. Then
R is generated over its split degree-zero part in
degree one and has no component above degree five.

We verify Koszulness, recording the comparison needed
for self-extensions. A module supported at K has the
same projective resolution over R and K, and maps from
it to an R-module are computed with the K-component
of the target. In particular the K simples are linear.
For a C-module D₀ let

    I(D₀) = R e_c ⊗ᴸ_C D₀,
    A(D₀) = V ⊗ᴸ_C D₀.

There is a triangle A(D₀)→I(D₀)→D₀→ with A(D₀)
supported at K and D₀ inflated. It follows by taking
the K-component subcomplex of an induced resolution.
The C simple and U, the latter generated in degree
one here, are linear over C. For the simple tensor
the two linear simple resolutions of the factors, and
for U use the normalized bimodule bar resolution of B,
whose generators in step j are j letters in the
square-zero radical of B. For either D₀ let g be its
generating degree. Then A(D₀) has K-projective terms
generated in degrees g+1+j in step j. Its differentials
are radical since right multiplication by the radical
of C carries V into rad_K V. Thus when tested against
a simple K-module its degree-j Ext is concentrated at
internal label g+1+j. We label an extension by the
internal degree of the generator it tests. Adjunction
makes I(D₀) orthogonal to K-supported targets.
Consequently the triangle gives linearity over R of
the inflated C simple when tested against K simples.
Against the C simple use adjunction, and the simple
at s is injective.

Now put I=I(U), A₀=A(U), F=τ_{<0} A₀ and
L₀=H⁰ I. There are triangles

    F → I → L₀ → ,                    F → A₀ → T₀ → .                  (8)

Indeed I is exact in negative degrees at c and the
negative truncation is represented by its K-component.
The first syzygy of the source simple S_s is L₀⊕W,
with L₀ the ordinary induction of U. For simple K
targets J and i≥1, Ext_K^i(F,J) is a quotient of
Ext_K^i(A₀,J) by (6) and (8), so has internal label
2+i. In degree zero and below there are no maps
from F to J by truncation. Thus

    Ext_R^b(L₀,J) ≅ Ext_K^{b−1}(F,J)

has label 1+b whenever nonzero. Against the C simple
use adjunction in (8) again. This proves L₀ linear
in generating degree one, hence the source simple
linear as W is projective generated in degree one.
This proves the asserted Koszul property.

## 5. The self-extensions

Take the R-module

    Z = (k,0,Y)

with action on the source line given by zero on T₀
and the inclusion W→Y at h. It is a brick, by
exceptionality of Y and the nonzero inclusion.
The same computation gives pairwise vanishing of
Hom at distinct permutation indices. Put Z₀=(k,0,W)
with the same construction, using a subscript zero
here for this auxiliary object only. Use

    j:Z₀→Z,                  p:Z→S_s

for inclusion and projection.

Restriction along Y→Z is an isomorphism from
End_R(Z) to Hom_R(Y,Z)=k. Also Ext_R^{>0}(Y,Z)=0.
Consequently precomposition with p induces

    Ext_R^n(S_s,Z) ≅ Ext_R^n(Z,Z)                      (n>0).           (9)

We have Hom_R(L₀,Z)=0 by ordinary induction, and
Hom_R(W,Z) is one-dimensional, covered by restriction
from the source projective. Hence (9) vanishes in
degree one. For n≥2 the first syzygy L₀⊕W and
adjunction in (8), using the zero c-component of Z,
give

    Ext_R^n(Z,Z) ≅ Ext_R^{n−1}(L₀,Z) ≅ Ext_K^{n−2}(F,Y).

This is zero for n=2. For n≥3 use (7) and (8)
to replace F by A₀. The result is

    Ext_R^n(Z,Z) ≅ Ext_C^{n−2}(U,Hom_K(V,Y)),

by induction on a C-projective resolution of U since
V is left K-projective. This calculation applies also
to Y=W, which has zero components at 0 and 1 and
satisfies (7) by (6). Thus Z₀ has no positive
self-extensions. The series for Z is

    ∑ dim Ext_R^n(Z,Z) xⁿ = 1 + m(x+x²) F₀(x),
    F₀(x) = ∑_{n≥1} d_n xⁿ.                                           (10)

Two structural consequences are useful. All products
of two positive extensions are zero by (9), because
S_s is injective. Also j induces an injection on
positive extensions by precomposition

    Ext_R^n(Z,Z) → Ext_R^n(Z₀,Z).

Indeed the source is zero through degree two and
the cokernel of j has projective dimension at most
two. By naturality with j, any natural operation
of positive degree vanishes at Z. By a natural
operation we mean a natural transformation from
the identity to a shift in the indicated category.
Neither compatibility with shifts nor compatibility
with triangles is needed for the vanishing.


## 6. The symmetric algebra and the Tate product

Take the opposite H₀ of the augmented integral algebra
of Enomoto, *An integral algebra refuting the
Auslander–Reiten conjecture over every base ring*,
[hexagon:2612.03817v1](https://hexagonmath.org/2612.03817v1),
Theorem A, main.tex lines 2246–2258. Use its
augmentation line P as a **left** module after this
change of side. The input, proved/literature, gives
RHom(P,H₀)=0 and scalar endomorphisms with no positive
self-extensions over every field. Set

    G=H₀⊗R,                    S=G⋉DG,           M=P⊗Z

using inflation for the S-action. This is the shorter
homological quotient construction in
[the stable category of eventual self-orthogonality, §2](2026-12-24-144246-prescribing-the-stable-category-of-eventual-self-orthogonality.md#2-the-two-module-tests),
proved/agent. We recall the proof. Tensoring resolutions
over a field gives, for any two finite R-modules X,X′,

    RHom_G(P⊗X,G)=0,
    Ext_G^*(P⊗X,P⊗X′) ≅ Ext_R^*(X,X′).

The latter is induced by the exact external product
and is compatible with composition. Induction from G
to S fixes P⊗X in the derived category since DG⊗ᴸ_G
kills it by the first equality. Hence inflation preserves
all extensions and, in degree zero, all maps survive
stably by [the extra-vertex calculation, §5](2027-01-01-095940-finite-projective-dimensions-and-the-simple-extension-algebra-at-an-extra-vertex.md#5-the-induced-module-and-the-symmetric-enlargement),
proved/agent. In particular M is a nonprojective
absolute brick. We keep the notation j,p for the
inflated maps, with M₀ and M_s for their other
endpoints.

For S use the stable suspension [1]=Ω⁻¹ and the Tate
endomorphism ring

    T^i = Hom_st(M,M[i]),                  i∈ℤ.

In degrees ≥0 this is exactly (10). Stable duality
over a symmetric algebra identifies maps X→Y[i]
dually with maps Y→X[−i−1], by composition and
the trace dual to the identity. For instance take
a complete projective resolution of X with cokernel
X in degree zero. Duality identifies the complex
Hom_S(P_•,Y) after dualizing with Hom_S(Y,P_•),
using symmetry on each projective. Its homology at
i is stable Hom from Y to Ω^{i+1}X by exactness and
projectivity. Functoriality gives the composition
pairing by applying this identification to the
identity. See also Diveris–Purin,
[arXiv:1309.1088v1](https://arxiv.org/abs/1309.1088v1),
arxiv-source.tex lines 174–189.

We spell out the ring structure. Products of positives
are zero by §5. There are no invertible homogeneous maps
of nonzero degree, since such a map or its inverse would
be positive with nonzero square. The line T⁻¹ annihilates
all classes of nonzero degree on either side. Indeed by
duality a nonzero such product would give a product of
two opposite nonzero degrees with nonzero scalar value.
This would split one shift of the brick off another,
an isomorphism.

For i≥1 every map M→M[−i−1] factors by postcomposition
with the shift of j. This is dual to injectivity by
precomposition with j in §5. Hence a product of two
classes of degrees below −1 is zero, since between
the two factorizations we get a negative self-map
of M₀ of degree below −1. That space vanishes by
duality since M₀ has no positive self-extensions.
Finally a mixed product can be nonzero only in degree
−1. Degree zero was already excluded. In positive
degree, pair it with a negative class on the side of
its negative factor, and in degree below −1 with a
positive class on the side of its positive factor.
The resulting product is zero in each case by the
same-sign products and the composition pairing is
nondegenerate in either order. Thus the ideal of
all nonzero degrees in the graded direct sum T has
cube zero, with square contained in T⁻¹. The quotient
is k, so this ideal is the ordinary Jacobson radical.

Naturality with j again shows that all positive-degree
operations vanish on M, both in the bounded derived
category and the stable category. In the stable
category those of degree below −1 vanish as well.
Indeed in those degrees postcomposition with p is
injective by duality with the isomorphism (9), and
M_s has no self-maps there. Thus all natural operations
on M have values in the span of degrees zero and −1.

## 7. Decision consequences over the fixed algebra

For the family indexed by j satisfying (2), the first
positive extension exists if and only if W_j is nonempty.
Each new element contributes a consecutive pair of
nonzero degrees and no others, by (10). Eventual
vanishing means W_j is finite. The empty and finite
index sets are respectively Π⁰₁-complete and Σ⁰₂-complete,
as in the [free-kernel proof, §6](2027-01-01-091730-free-kernels-recording-arbitrary-computations-over-two-free-algebras.md).
Padding avoids all excluded j. For the prime-input
version take X=1, T=v=1 throughout §3 and reduce at
the prime r_j. Formula (10) now selects exactly the
same row with m=1. In other prime characteristics
no row contributes. The prime r_j is effectively
computable. The formulas of §§2–6 use only integral
matrices at these fixed values, so this uses one
integral module over one integral symmetric algebra.
Restricting to programs reporting once on halting
shows that even under the promise of finite support,
no recursive bound on the last nonzero degree, when
one exists, is possible. It also excludes a recursive
bound on the first positive degree when it exists.
Indeed computing all groups up to such a bound by
finite linear algebra would decide halting.

Each of the ordinary and Tate algebras is finite over
k exactly for finite support of F₀. Each has residue
k and a nilpotent radical with square of dimension
at most one. Infinite dimension therefore precludes
finite generation and left or right Noetherianity,
since in any of those cases the radical modulo its
square would have finite dimension. Finite generation
over the indicated natural operations is equivalent
to finite dimension by the bounded image in §6.
The positive Hochschild action vanishes as well.
Indeed a bimodule extension acts by derived tensor,
giving a natural operation on the derived category
and hence one on ordinary Ext by composition. Since
M has infinite projective dimension, its extensions
into S/rad S are nonzero in every positive degree,
by a minimal resolution. These groups cannot be
finitely generated together over Hochschild cohomology,
as the action there may equally be evaluated at M.
This last assertion explains why no algebra-wide
finite generation conclusion follows from the
finite self-extension cases.

Equivalently, the triangulated subcategory generated
by M and closed under summands in the stable category
has finite total graded Hom for all pairs of objects
if and only if W_j is finite. Indeed this finiteness
on the generating pair passes through sums, shifts,
summands and the long exact sequences of cones in
each variable. Thus even with fixed symmetric algebra
and generator an absolute rigid brick, this finiteness
test for the generated category is Σ⁰₂-complete.

When the prints from row j are infinite, the selected
indices n have successive ratios tending to infinity.
Thus F₀ has the unit circle as natural boundary by
the gap argument in [the length-nine calculation, §6](2027-01-01-092041-simple-summands-of-syzygies-over-one-commutative-ring-of-length-nine.md#6-series-and-decision-bounds).
The same holds for (10), so it is neither rational,
algebraic nor D-finite over characteristic zero.
Finite support gives a polynomial. All the upper
bounds here follow directly from the equivalences
and finite computations in each degree. For the
specific X=0 module, formula (10) and the binary
width encoding of §8 of the cyclic-source proof
give EXPSPACE-completeness on the degree alone.
In detail use the degree q(w+1)+2 to test width w.
Conversely at most two candidate widths require
testing, each of size at most exponential in the
input length. This is simultaneous over every field.


There is also a consequence for Auslander–Reiten
components. In the cases of finite extension degree
the module M is at the boundary of a component of
stable type ℤA_∞, and distinct permutation indices
with finite extension degree give distinct components.
For the shape use Diveris–Purin, *Vanishing of
self-extensions over symmetric algebras*,
[arXiv:1309.1088v1](https://arxiv.org/abs/1309.1088v1),
Theorem A, arxiv-source.tex lines 152–155, 411–420,
445–447. We recall why M is on the boundary. In its
stable almost split triangle

    τM → Y → M → ,                      τM=Ω²M,

if Y had two nonzero summands, the compositions
through each would vanish by Ext²(M,M)=0. Projecting
the first map onto one summand and reincluding it
would then give a map factoring through that same
first map by an endomorphism a of τM. The components
of the first map are nonzero by minimality, so
neither a nor 1−a could be invertible, contradicting
locality. The boundary is a single τ-orbit. But
among all shifts of M_s receiving a stable map
from M the largest degree is zero, by the quotient
p and injectivity of the original source simple.
Consequently no two of the distinct M can be shifts
of one another, using their Hom-orthogonality. By
the same paper, lines 232–239, eventual vanishing
on one nonprojective in a component is equivalent to
eventual vanishing on all of them. Deciding that
property of the containing component is therefore
Σ⁰₂-complete here.

## 8. Dominant dimensions and a new simple

Apply [the extra-vertex calculation, Theorems 1 and 2](2027-01-01-095940-finite-projective-dimensions-and-the-simple-extension-algebra-at-an-extra-vertex.md)
to M=P⊗Z over G as in §6. Its hypotheses (3) were
verified there. In particular A and E are obtained
from the same S by adjoining M, DM and one or two
scalar lines. Their dimension changes by 2 dim M+1
or 2 dim M+2, respectively. The old radical,
off-diagonal entries and (for E) the line kδ give
a nilpotent ideal with quotient (S/rad S)×k. Indeed
a product visiting the new vertex and coming back
to the old one through M·DM lies in DG and kills
either off-diagonal block, even with old factors
intervening. A product starting and ending at the
new vertex via the old one lies in kδ or is zero
and cannot be continued by a radical entry. This
leaves at most two off-diagonal entries in a nonzero
product of radical factors, giving a uniform Loewy
bound since the old radical is fixed.

Let t be the first positive degree in (10), or
infinity. Then the two dominant dimensions and all
four finitistic dimensions of A equal d=t+1, while
the first positive regular extension Ext_A^i(DA,A)
is at t. Its finite-pd indecomposables are the old
projectives together with one for every finite
step-two interval in [0,d]. Its finite-pd subcategory
of finite modules is contravariantly finite exactly
for finite d. This proves part 1 of the variable
algebra assertions, including the bound failures.

For part 2 the two simple Yoneda algebras are free
tensor algebras with generator series respectively

    H_E(x)=m(x³+x⁴)F₀(x),          H_A(x)=x²+H_E(x).                    (11)

Here the series counts free generators, so the full
dimension series in each case is 1/(1−H). With no
prints in the selected row the algebras are k and a
polynomial algebra in one degree-two generator.
With any print each has at least two free generators,
which precludes either Noetherian condition. For
example the words aⁿb in two distinct generators
successively require new generators of a right ideal.
Use reversed words on the left. In particular positive
and eventual vanishing over E both require an empty
row. Finite generation as an algebra is equivalent
to finite support of F₀ by the indecomposables of
the augmentation ideal. Rationality has the same
criterion directly by (11). Indeed even algebraicity
would imply algebraicity of F₀.

Finally consider the real number

    limsup_{n→∞} (dim Ext^n(L,L))^{1/n}

on either algebra. For a finite row it is algebraic
by the rational expression (including zero for a
polynomial series). For an infinite row the radius
of convergence of 1/(1−H) is the unique solution
ρ∈(0,1) of H(ρ)=1. The series is analytic strictly
inside that circle by nonnegative coefficients and
has a pole at ρ. Suppose ρ were algebraic. The
polynomials obtained from 1−H by cutting after
the pair from the i-th selected index n_i have
degree n_i+4 and coefficients bounded independently
of i. Their values at ρ are positive and bounded
above by a constant times ρ^{n_{i+1}}. But every
such nonzero value is at least exp(−C(n_i+4)) for
a fixed C. Indeed choose an integer b≥1 with bρ
an algebraic integer, multiply the value by b^{n_i+4}
and take the nonzero integer norm, bounding all
other conjugates exponentially in the degree. This
contradicts n_{i+1}/n_i→∞. The growth rate 1/ρ is
therefore transcendental. This proves the remaining
Σ⁰₂ assertions.
