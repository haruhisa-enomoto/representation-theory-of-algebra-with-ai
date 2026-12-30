# The Cartan sign from the two ends of the bar resolution

Date: 2026-12-12T19:37:48+09:00
Agent: Codex
Status: proved/agent. No independent audit or owner check.

Let A be finite-dimensional split basic of finite global dimension g over
a field k. Fix primitive orthogonal idempotents lifting the vertices, write
S for their span and J for the radical. Write juxtaposition of S-bimodules
for tensor product over S. Put V₀=S, Vₗ=J^{⊗l}, and let Tr mean the
direct sum of diagonal corners of an S-bimodule. Thus C=(dim eᵢAeⱼ)
is the Cartan matrix, with left projective columns. The symbol det C in
a k-linear identity denotes the image in k of its integral determinant.
Only characteristic different from two detects the sign this way.

Write dₗ on Vₗ for the sum of adjacent multiplications, with signs +,−,+,...
starting at the first pair. Use d₁=0. Put Dₗ=Tr Vₗ, and on Dₗ, l≥1,
let tₗ be right rotation multiplied by (−1)^{l−1}. Put wₗ equal to the
dimension of its fixed space over ℚ using a path basis, i.e. a basis of
each eᵢJeⱼ for the letters, with the same signed permutation over ℚ.
In characteristic zero this is just dim ker(1−tₗ).

## Sign formula

Take l≥max(1,g). Choose any S-bimodule complement X to im d_{l+1}
in Vₗ. There are two isomorphisms from Tr(J X) to B=Tr im d_{l+1},
given on cyclic simple tensors by

    L(a,x) = d_{l+1}(a x),
    R(a,x) = (−1)^{l−1} d_{l+1}(x a).

Here the words inside d are tensors. Then

    det C = (−1)^{w₁+...+wₗ} det(R L⁻¹).                 (1)

In particular the second determinant is ±1 and independent of X. Below
we use (1) to obtain a sufficient condition for a positive Cartan
determinant over ℝ. Establishing the condition in general remains open.

## A determinant identity for matrices of vector spaces

All vector spaces in this section are finite-dimensional. Matrices of
vector spaces multiply using direct sums and tensor products. We retain
only the determinant of each component of an isomorphism. Thus on an
object with matrix of dimensions M an automorphism is specified by a
matrix of scalars uᵢⱼ in k*. Left multiplication by an object N acts by

    (N u)ᵢⱼ = ∏ₕ uₕⱼ^{Nᵢₕ},

and right multiplication acts analogously. Tr adds the diagonal entries,
hence multiplies their scalars. Write c for the canonical cyclic
isomorphism Tr(MN)→Tr(NM).

We use also integer matrices of virtual dimensions. Here are details
to fix the signs of this convention. Use ordered bases, listing sums
in order and tensor products lexicographically, with the intermediate
index first in each matrix product. For integral dimensions use the
same formulas on scalars, allowing negative exponents. Allow arbitrary
nonzero scalars also at entries of dimension zero. Use the usual
determinants of reordering maps extended to integral dimensions.
In detail, switching two consecutive sum blocks of sizes a,b contributes
(−1)^{ab}. Switching lexicographic tensor factors of sizes a,b
contributes (−1)^{binom(a,2) binom(b,2)} by counting inversions.
Distributing a factor of size a on the left across a sum of sizes b,c
contributes (−1)^{binom(a,2)bc}, while distribution from the right
requires no switch. To compute the associator, distribute first on
both sides, then reorder the blocks indexed by the two intermediate
indices, keeping the order of the three tensor factors. Use the block
rule for the sums in Tr and also the tensor switch rule for c. These rules make sense at every integer. All
compatibilities of these canonical maps used below hold because they
hold for nonnegative dimensions, where they are basis permutations.
Indeed every sign exponent obtained this way is an integer-valued
polynomial. Such polynomials agreeing modulo two at all nonnegative
integer tuples agree modulo two everywhere by finite differences in
each variable. Exponents on arbitrary scalars satisfy ordinary polynomial
identities. This gives the required calculus without a choice of a
negative-dimensional vector space.

Let M be unimodular, N=M⁻¹ and I the identity matrix. Choose
determinant isomorphisms

    α: NM → I,        β: MN → I,        M α = β M,       (2)

suppressing the specified associators and units. These exist since,
given α, right multiplication by M on scalar matrices is invertible.
There is also N β = α N by multiplying on the right by M and using (2)
and interchange of two copies of α. Compare the following maps:

    Tr(MN) → Tr I via β,
    Tr(MN) → Tr(NM) → Tr I via c and α.

The second divided by the first is det M. To prove this, denote the
ratio by ε(M). Changing α and β multiplies the two maps by diagonal
products of conjugate scalar matrices in the exponent notation above.
These products are equal by the cyclic trace identity for integer
linear combinations of exponents. Equivalently one can replace N by
itself with any determinant automorphism, and (2) forces the changes
of α and β to be induced by that same automorphism.

For a product M₁M₂ use inverse N₂N₁, and contract the inner inverse
pair first for each of α and β. These maps satisfy (2) by applying it
to the two factors. On Tr(M₁M₂N₂N₁) first move M₁ past M₂N₂N₁
cyclically, then move M₂ past N₂N₁M₁. By naturality of the cyclic
switch, replacing the contraction of M₁N₁ by the rotated contraction
of N₁M₁ after contracting M₂N₂ costs ε(M₁). Replacing the remaining
contraction M₂N₂ by N₂M₂ after contracting N₁M₁ costs ε(M₂). Their
product is ε(M₁M₂). For permutation matrices the two contractions
with scalar one differ in trace by the permutation itself. For a
transvection M=I+Eᵢⱼ, i≠j, take α with scalars one. The diagonal of
M α = β M forces βᵢᵢ=1 at every label, since a path staying in an
overall diagonal position in these upper triangular factors (order i
before j) never leaves it. More explicitly, the scalars of β outside
the support of I and Eᵢⱼ can be taken one, as all the reordering signs
there are trivial and the right inverse uses I−Eᵢⱼ. The cyclic trace
switch is the identity. This proves the assertion by integral elementary
operations and permutations. For size one it suffices here to consider
M=[1], or one can stabilize by a separate identity label.

Here is a useful version with ordinary spaces. For M≥0 and N=Y−Z with
Y,Z≥0, suppose we have determinant isomorphisms

    α₊: YM → I ⊕ ZM,       β₊: MY → I ⊕ MZ,
    M α₊ = β₊ M : MYM → M ⊕ MZM.                         (3)

Then the ratio between

    Tr(MY) → Tr(YM) → Tr I ⊕ Tr(ZM),
    Tr(MY) → Tr I ⊕ Tr(MZ) → Tr I ⊕ Tr(ZM)

is det M, with c used in both changes of order. Indeed, identify Y
with N ⊕ Z at the determinant level, distribute, and cancel the common
last summands ZM and MZ respectively. For determinant maps cancellation
means solving for the unique scalar on the first summand making the
direct sum with the identity on the second equal the given determinant.
Equation (3) becomes (2), and the same cyclic switch on the Z summand
cancels in the two maps.

## Passage to a bimodule resolution

Take a finite projective bimodule resolution P of A, with chosen
identifications Pᵢ=A Uᵢ A. Such resolutions exist. Indeed, the simple
bimodules are external tensor products of left and right simples, which
have finite projective resolutions. More precisely pd_{Aᵉ} A≤g:
the top multiplicity spaces of a minimal resolution are Torᵢᴬ(S,S),
as is seen by reducing both ends of the relative bar resolution modulo
J. The spaces vanish for i>g.

For an exact augmented finite complex of vector spaces use its determinant
isomorphism from the sum of even terms to the augmentation target plus
the sum of odd terms, in increasing degree. Concretely split it into
pairs matched by the differential, including the augmentation, and use
the differential or its inverse on each pair. Changing splittings only
performs triangular operations with unit diagonal. The construction
commutes with direct sums, with tensoring by a vector space in degree
zero, and with passage to associated graded for a finite filtration
having exact augmented graded complex. In the latter assertion, lift
successively the matched sources on each graded piece and use their
differentials as the matched targets. All statements use the reordering
of summands prescribed by the displayed sources and targets.

Apply this construction cornerwise to S⊗_A P and P⊗_A S, augmented to S.
They are exact since P is split exact with its augmentation on either
one side. Set M=C and take Y,Z the dimension matrices of the sums of
even and odd Uᵢ. The resulting maps are α₊ and β₊ in (3). To see the
compatibility, filter P and A by left radical powers. The graded
augmented complex is gr A ⊗_S (S⊗_A P → S). Its determinant is M α₊.
The right radical filtration gives β₊ M instead. Both are the determinant
of the same augmented P. Use the same basis of A adapted to radical
powers in both computations, reordering back to the fixed order of
A Uᵢ A in each term. This proves (3). The conclusion is that the
cyclic switches between the two reduced complexes, compared using their
differentials, have determinant ratio det C.

## Calculation with the truncated bar resolution

Use the normalized relative bar resolution through degree l−1, with
terms A Vᵢ A, and the l-th bimodule syzygy Ω in degree l. It is projective
by the bound above. After reduction on both sides its top is Vₗ/im d_{l+1}.
Indeed the map A Vₗ A → Ω has kernel the image from degree l+1 and
reduction is right exact. Thus the chosen section X gives the identification
Ω ≅ A X A via the differential, by projectivity and the isomorphism on
tops.

After right reduction, Ω⊗_A S identifies with Vₗ by sending v to the
boundary of 1⊗v in the right-reduced bar resolution. The component of
this boundary starting with a radical coefficient is v itself, and the
other component is −dₗ v. These boundaries span since the boundary of
a⊗x for a∈J equals that of 1⊗d_{l+1}(a x), by squaring the bar
differential. Thus in the Vₗ identification the summands of A X map
to X and im d_{l+1} by inclusion and L, respectively, before taking Tr.
After left reduction use the boundary of v⊗1 instead. Its radical
component is (−1)^l v. The corresponding map of X A on the radical
part is R since the scalar part of the preceding bar differential is
−d_{l+1} and its final face has sign (−1)^{l+1}. This proves the stated
isomorphisms. The trace switch in degree l fixes Tr X and acts on B by
R L⁻¹.

In degrees 0≤i<l both trace complexes have terms Dᵢ ⊕ D_{i+1}, and in
degree l both have Dₗ. The switch Tr(A Vᵢ)→Tr(Vᵢ A) acts by the identity
on Dᵢ and unsigned left rotation on D_{i+1}. In the right-reduced
complex the differential from the first summand Dⱼ to the second
summand Dⱼ one degree down is the identity. In the left-reduced one
it is (−1)^j times the identity. The remaining component out of that
first summand goes to the first summand one degree down and so has no
effect on the determinant, by using these first summands as matched
sources. At j=0 the matched target is the augmentation S. Hence (3)
gives

    det C = det(R L⁻¹)^{(−1)^l} ∏_{j=1}^l det(−tⱼ).

Indeed each rotation has determinant ±1, and the change of differential
contributes (−1)^{j dim Dⱼ}. A signed permutation of finite order gives
det(−tⱼ)=(−1)^{wⱼ} by pairing nonreal eigenvalues. Since det C is ±1,
the terminal determinant also equals its inverse. This proves (1).

## Cyclic boundaries and a singular value test

Assume for this section that k=ℝ. Give each eᵢJeⱼ a positive definite
inner product and use orthogonal sums and tensor product metrics. Write
m:V₂→J for multiplication and ||m|| for the operator norm.

**Criterion.** Let l>g, l≥2. If the least nonzero singular value of dₗ
is greater than 2||m||, then det C=1. Use +∞ for the least nonzero
singular value of a zero map. One can restrict the test to
1_J ⊗ dₗ on Tr(J Vₗ).

We give all rotation conventions in the proof. On Dⱼ, j≥1, write b for
d plus the last face, (−1)^{j−1} times multiplication of the last
letter by the first in that order and placement of the product first.
At j=1 take b=0. With Nⱼ=1+tⱼ+...+tⱼ^{j−1} the usual cyclic identities
are b(1−t)=(1−t)d and dN=Nb. These follow by rotating the list of
adjacent products. In particular Wⱼ=ker(1−tⱼ) forms a subcomplex for d.

Here (W,d) on positive lengths is acyclic. To recall the argument,
the positive-length map

    1−t : (D,d) → (D,b)

is a quasi-isomorphism. In fact its cone, up to shift and signs, is
the normalized relative Hochschild complex after removing S in
degree zero. In degree i the Hochschild chains are
Tr(A Vᵢ)=Dᵢ ⊕ D_{i+1}, the differential on the first diagonal
summand is −d, on the second b, and the off-diagonal part from
Dᵢ to Dᵢ is 1−tᵢ. This bar model applies since S is split semisimple.
Hochschild homology is S in degree zero and vanishes in positive degrees
by Keller's theorem. One can extend scalars to ℂ to apply
Happel–Zacharia, *Algebras of finite global dimension*,
arXiv:1209.2093v1, `Happel-Zacharia-global.tex` lines 101–123 and
450–456. The split simple resolutions base change, and the bar
complex commutes with this extension. The vertex span maps injectively
to HH₀ by the splitting A→S. Finally ker(1−t) and coker(1−t) identify
via N as complexes over ℝ. The cone has a subcomplex given by the
shifted kernel with quotient quasi-isomorphic to the cokernel.
Consequently their homology would repeat with period two, and vanishes
since the complexes are bounded below.

Return to length l. Put t=tₗ, W=Wₗ, and Y=im(b:D_{l+1}→Dₗ).
Exactness of V in degrees above g, by its Tor interpretation, gives

    B ∩ W = ker(dₗ|W),     dim(B ∩ W) ≡ ∑_{j=1}^l wⱼ mod 2.     (4)

The parity is the successive rank formula for the exact W complex.
Also dim B=dim Y. Indeed the quasi-isomorphism above gives equality
of the two boundary dimensions successively, starting at length one.
We have (1−t)B⊆Y and the orthogonal projection of Y to W is contained
in B∩W by dN=Nb.

Take X=(im d_{l+1})^⊥ and define H:Tr(J X)→Dₗ by H(a,x)=b(a x).
This is an isomorphism onto Y. For example, filter the first letter
by Jᵖ. On Tr(J X) the first-letter leading map of H is
−1_J ⊗ dₗ, since the first and last multiplications raise the power.
This is injective as ker dₗ=im d_{l+1}. Equality of dimensions follows
from L. The three maps H,L,−tR have the same leading map for this
filtration. In particular all three are injective even without the
singular value hypothesis.

Use * for transpose with the given inner products. Then

    det C = det(H*L) / det(H*(−tR)).                         (5)

To see this, for any bases of Y and B compare the two matrices of
inner products with B and with tB, rotating the same basis. Let
K=B∩W and write a basis of B as [K₀,Z], starting with a basis K₀
of K. Use a basis of Y ending with (1−t)Z, whose first columns project
to K₀ in W. Such a basis exists by the inclusions above and dimension
equality. Both pairing matrices are block upper triangular, with the
same first diagonal block. The other blocks are

    Q=((1−t)Z)*Z,      ((1−t)Z)*tZ=−Q*.

The quadratic form of Q is positive definite since
⟨(1−t)z,z⟩=||z−tz||²/2 for real vectors and span Z meets W trivially.
Both determinants are therefore nonzero and their ratio is
(−1)^{dim B−dim K}. Use H and L as the two bases. Passing from tL to
−tR multiplies the determinant by (−1)^{dim B} det(R L⁻¹).
Now (1) and (4) give (5).

In (5) write F=−1_J ⊗ dₗ on Tr(J X). The end products give maps
P,Q of norm at most ||m|| such that

    L=F+P,     −tR=F+Q,     H=F+P+Q.

In fact P merges a with the first letter of x, and Q is the signed
last face. If ||Fv||>2||m||·||v|| for v≠0, then both ||Lv|| and
||−tRv|| are greater than ||m||·||v||. It follows that the real
pairings ⟨Hv,Lv⟩ and ⟨Hv,−tRv⟩ are strictly positive. Each of the
two matrices in (5) thus has positive determinant, by straight-line
interpolation to the identity. This proves the criterion.

## Scope

Formula (1) is an exact sign computation. Formula (5) in the real case
compares two nonzero determinants of the same absolute value. For a
negative example at least one of the two real quadratic forms in the
last paragraph must fail to be positive definite at every l>g, l≥2
and for every choice of inner products. In particular the stated least
singular values would have to stay bounded. The argument provides no
general lower bound on those values. Nor does (5) transfer verbatim to
complex inner products, where the transpose identity involves complex
conjugation. The split hypothesis in this section excludes real algebras
with complex or quaternionic residues.

## A finite test for unbounded singular values

Keep the real split setting. For length r≥1 set

    Δᵣ = dᵣ* dᵣ + d_{r+1} d_{r+1}*,
    G = m* m − (1 ⊗ m)(m* ⊗ 1) − (m ⊗ 1)(1 ⊗ m*).

Let η≥0 satisfy G≥−η·1 on V₂. For example η=2||m||² works.
If Δᵣ>η·1 on Vᵣ for any r, then det C=1.

In fact Δₛ is the sum of m m* acting at each letter and G acting
at each consecutive pair. In the two products defining Δₛ all terms
where the split and merge are disjoint cancel by opposite signs.
Merging and splitting at the same place gives the two positive
summands, and splitting next to a merge gives the two negative ones.
This is also the open-chain Hamiltonian formula of Hagendorf–Liénardy,
*Open spin chains with dynamic lattice supersymmetry*, arXiv:1612.02951v1,
`OCArticle.tex` lines 134–192, with the local splitting operator m*.
The calculation above takes place on composable tensors over S.

Cut q r letters into q blocks. Keeping just the q internal operators
and bounding the q−1 intervening copies of G below shows

    Δ_{q r} ≥ (q λ − (q−1)η)·1

if Δᵣ≥λ·1. In a zero-dimensional block the assertion is vacuous.
On (ker d_{q r})^⊥ the second term of Δ_{q r} vanishes because
d_{q r} d_{q r+1}=0. Thus λ>η gives the singular value test at
sufficiently large q. In particular a negative example would have
to satisfy λ_min(Δᵣ)≤2||m||² for every r, although Δᵣ is positive
definite for every r>g.

## Canonical implications

The sign comparison for the two reductions of a finite bimodule
resolution and its specialization (1) give a way to retain the sign
while using exactness on both sides. The real spectral tests impose
additional hypotheses, and do not settle the conjecture over a field.
