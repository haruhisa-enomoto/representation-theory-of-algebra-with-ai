# Every wild algebra over an algebraically closed field is finitely controlled wild

Date: 2027-01-01T09:39:05+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

All algebras are finite dimensional over k unless otherwise
specified. Use finite-dimensional right modules and ordinary
composition in endomorphism algebras. A **pair** is a space
with two arbitrary operators, a module over k⟨x,y⟩. Write
[D] for the ideal of maps factoring through add D.

## The result

Let k be algebraically closed of any characteristic and let
A be wild. We use either the three-arrow Kronecker algebra
H or pairs as the test for wildness, in each case requiring
a faithful exact k-linear functor to mod A preserving
indecomposables and reflecting isomorphism classes.

**Theorem.** Given any finite list of A-modules one can
find a finite A-module D containing this list in add D
and a faithful exact k-linear functor T from pairs to
mod A with the following properties for all pairs Y,Z.

    Hom_A(TY,TZ) = T Hom(Y,Z) ⊕ [D](TY,TZ).                      (1)

The extra maps belong to the categorical radical. Moreover
Hom_A(D,T(−)) and Hom_A(T(−),D) are exact. If finitely
many exact k-linear functors from mod A to module categories
of tame or representation-finite algebras are prescribed,
one can also require each composite with T to depend just
on the underlying spaces. More precisely, its value on
(V;P,Q) is naturally isomorphic to V⊗ₖN for a fixed module N
depending on that functor.

This answers Problem 10 of C. M. Ringel,
[Combinatorial Representation Theory: History and Future](https://www.math.uni-bielefeld.de/~ringel/opus/beijing.pdf),
§3, pp. 10–12 affirmatively over algebraically closed fields.
Ringel asks for control by an arbitrary class on mod H, with
no radical condition. The proof for that question alone ends
in §4. The theorem gives the stronger form with finite and
radical control, in the terminology of Gregory–Prest,
[Representation embeddings, interpretation functors and controlled wild algebras](https://arxiv.org/abs/1411.3221v2),
arxiv-source.tex lines 308–317. It includes the direction
(i) ⇒ (ii) ⇒ (iii) of Schröer's
[Atlas Conjecture 2.10](../../fd-atlas-problem-resolution/status/FDA23-010.md)
in the algebraically closed case. Indeed every finite algebra
B is a split quotient of the endomorphism algebra of a module
by a nilpotent ideal, on applying T to a fully faithful copy
of the regular B-module in pairs. See §1 for that copy and
Yang Han, [Controlled wild algebras](https://www.cambridge.org/core/journals/proceedings-of-the-london-mathematical-society/article/abs/controlled-wild-algebras/5A7453CFC9E3F80269D5C81B0DD403D1),
Proc. London Math. Soc. 83 (2001), §§2.1–2.3, for this
implication and radical control. The converse from prescribed
endomorphism quotients is a separate problem. The
[imperfection counterexample](../../fd-atlas-problem-resolution/notes/2026-11-20-215053-wild-without-controlled-wildness.md)
to the printed field scope of the Atlas is unaffected.

There are strong homological consequences. For every B one
can simulate its minimal projective resolutions, positive Ext,
stable maps and singularity category over a single generator-
cogenerator endomorphism algebra of A, with arbitrary
prescribed modules among the labels. In particular the
relative finitistic dimension can be infinite and finiteness
of relative projective dimension undecidable for one fixed
generator-cogenerator. See §7 for precise statements.

The proof first finds an indecomposable X with many
independent first-order deformations on which the proper
submodule

    C = (rad End_A X) X

is constant to first order. Every radical endomorphism of
X then factors through C with both pieces lifting along
these deformations. We encode pairs by self-extensions in
three directions and project the Hom spaces linearly onto
pair maps with a fixed bound on the increase in rank.
A preliminary encoding on which every nonzero map has high
rank then makes the kernel precisely a factorization ideal.
The original linear projections need not preserve composition.
To remove unwanted direct summands in a functorial way we
use a second family and a constant-rank argument.

The use of the radical image and liftable factorizations
to compare first-order deformation ranks is also present in
[Chen–Chen–Wen–Xia](https://arxiv.org/abs/2611.41684v1),
main.tex lines 344–405, 629–674 and 969–1027, in their
work on Auslander–Reiten translation. The parameter
record and Hom-space projection here use this structure
for a different purpose. The constructing agent found
this methodological precedent after deriving the argument.

## 1. A rank bound in the source and parameter counts in the target

For any finite algebra B and constant b there is a fully
faithful exact k-linear functor

    J_B: mod B → pairs

such that every nonzero intertwiner of images has rank > b.
On M⊕M for a right B-module M take the list of square-zero
operators with upper right entries given by right multiplication
by members of a basis of B containing 1. Append the operator
with lower-left identity block, then as many zeros as needed.
Use s+1 copies of M⊕M for a list of length s. Take the forward
shift of these copies and the diagonal operator with entries
1 followed by the list. Intertwining the shifts forces a lower
triangular matrix constant on each diagonal. The strictly
lower diagonals vanish by testing their first-column block
Z against the diagonal operators, giving Z=RZ for one of the
square-zero entries R. On the diagonal the two matrix units
force a pair of equal copies of one map, and the remaining
basis tests make it B-linear. Thus the functor has all the
claimed properties with 2(s+1)>b. It multiplies dimensions
by 2(s+1). In particular, restricting a wildness functor
from pairs to J_H gives the test with domain mod H.

We will use the following elementary fact on exact k-linear
functors between finite module categories. Each is tensor by
the image of the regular module, with left action induced by
left multiplication, by applying the functor to finite free
presentations. The bimodule is projective on the left by
exactness. On H-diagrams of fixed dimension it is therefore
a fixed sum of the vertex spaces as a vector space, with action matrices
given by evaluations of linear combinations of paths. This
description also holds for a composite of such functors.
In particular the image of a first-order variation of a
diagram is the first-order variation of its image, as one
sees by evaluating paths on block triangular matrices.

Work with the reduced affine varieties R_d of d-dimensional
A-module structures on kᵈ. The orbit of a point X under
GL_d has dimension d²−dim End X since the automorphism
group is open in the endomorphism vector space. Its
tangent space is the space of changes of basis to first
order, of that same dimension. For a family of modules,
the derivative modulo this space gives first self-extension
classes. In fact differentiating the action matrices and
placing the derivatives above the diagonal with X on
both diagonal blocks gives the extension. Changing
splittings adds precisely an infinitesimal change of
basis. This description only requires the map into first
Ext, irrespective of whether all first-Ext classes occur
as tangents to the reduced variety.

Write m(d) for the maximum, over nonempty strata of
indecomposables with constant orbit dimension s, of

    dim(stratum) − s.

Use the whole such stratum for each s. These sets are
constructible. Decomposability is a finite union of
constructible images of direct sum and changes of basis,
and orbit dimension is given by a matrix rank condition.
Omit d with no indecomposables when taking records of
m(d)/d.

If m(i)≤a i for each i≤d, the analogous maximum for
**all** modules of each dimension t≤d is at most a t.
Indeed fix a decomposition pattern into indecomposables
of dimensions iⱼ and orbit dimensions sⱼ. Use the product
of their strata and GL_t to take direct sums followed by
conjugation. On a fixed total orbit dimension s the fibers
of this map have dimension at least

    Σ sⱼ + t²−s.

One can vary each summand within its orbit and then all
conjugations to the chosen module. Thus the image there
has dimension at most s+Σ m(iⱼ)≤s+a t. There are only
finitely many patterns.

For wild A there is a fixed c>0 with

    m(c n) ≥ n²+1         for every n≥1.

Apply the wildness functor on mod H to the diagrams
(kⁿ,kⁿ;1,P,Q) for (P,Q) in the nonempty open set of
matrix pairs generating the full matrix algebra. Generation
is open by testing ranks of lists of monomials, and a
diagonal with distinct entries and the all-ones matrix
suffice. The diagrams are indecomposable. Isomorphism
on this family is simultaneous conjugacy by GL_n, with
orbits of dimension n²−1 by the scalar-centralizer property.
The images under the wildness functor have dimension cn
for a fixed c>0 by the vertex-space description, and
distinct pair orbits give distinct image orbits. On the
dense open of fixed target orbit dimension s, saturate by
GL_{cn}. The domain of the saturation map has dimension
2n²+(cn)². The fibers have dimension at most n²−1+(cn)²−s,
by first choosing a pair and then an isomorphism to
the given target module. This gives the claim. All maps of families used here are algebraic by
the description of exact functors above.

Choose n large and d≤cn maximizing m(d)/d there. Put

    a=m(d)/d > log₂ d + 3.                                        (2)

This is possible since the maximum is at least n/c.
Choose an irreducible locally closed piece of the
indecomposable stratum attaining the maximum, of full
dimension s+m(d) in that stratum, with orbit dimension s.
Call the piece V.

## 2. Varying the radical image in arbitrary characteristic

Let K=k(V) and X_K be the generic module. Its endomorphism
algebra R over K becomes local with residue field K̄ over
an algebraic closure K̄ of K. Indeed the geometric generic
module is indecomposable by constructibility of the
decomposable locus used above, or by spreading out a
hypothetical nontrivial idempotent. Endomorphisms commute
with field extension by their linear equations. Let

    χ:R → K̄

be the restriction of that residue character. The image L
is a finite field extension of K since it is a finite
K-subalgebra of a field. Its kernel is nilpotent, lying
in the geometric radical. Thus all the simple R-modules
are the residue module L and

    [L:K] divides d,

by considering X_K as a module for its endomorphisms.

Pass to an irreducible model V′ of the extension L over
V, with a dominant generically finite morphism V′→V on
open sets. On suitable nonempty smooth opens its derivative
has rank at least

    dim V − log₂ d.                                                (3)

Indeed L can be generated over K by at most log₂ d
elements, since each proper extension at least doubles
the degree. In the exact sequence of differentials

    L⊗_K Ω_{K/k} → Ω_{L/k} → Ω_{L/K} → 0

the last dimension is therefore at most log₂ d and the
middle dimension is dim V, since k is perfect. This
proves the generic rank bound, which persists on an
open by minors. In particular we allow inseparability.

On a further open of V′ choose a regular basis of the
endomorphisms R_x of the family X_x and represent the
L-linear extension R⊗_K L→L of χ by regular coefficients
in that basis. Such bases exist locally by solving the
linear commutation equations at their generic rank. The rank and
multiplicativity identities persist after shrinking.
The values χ_x are the residue characters at the
k-points, since R_x is local with residue k. Choose
a regular basis r₁(x),…,r_l(x) of the kernels. Then

    C_x=Σ_j im rⱼ(x) ⊊ X_x

is a regular family of subspaces of constant dimension
t<d after shrinking once more. Properness follows by
nilpotence of rad R_x. Use a local frame to view C_x as
a family in R_t. The inclusion i_x:C_x→X_x and the maps
qⱼ(x):X_x→C_x with i_x qⱼ(x)=rⱼ(x) are regular maps
of families of A-modules.

At a general k-point, derivatives of X_x modulo orbit
tangents have rank at least m(d)−log₂ d by (3), since
V embeds locally closed in R_d and the orbit tangent
has dimension s. The analogous rank for C_x is at most
a t. To see this, take the irreducible closure of the
GL_t-saturation of the C-family, of generic orbit
dimension s′. Its dimension is at most s′+a t by §1.
A general C_x lies in the smooth locus of that closure,
since the smooth open is invariant and meets the
saturation. Thus derivatives plus orbit tangents span
at most s′+a t dimensions there. This also applies when
t=0 with zero rank.

Now restrict to tangent directions killing the first
extension class of C_x. On these directions the rank of
the first extension class of X_x is at least

    m(d)−log₂ d−a t ≥ a−log₂ d > 3.

Fix this point, write X,C,R,χ,i,qⱼ for the values there,
and take three such directions with independent classes

    η₀,η₁,η₂ ∈ Ext¹_A(X,X).

For each corresponding short exact sequence
0→X→Eᵣ→X→0, every qⱼ extends to a map Eᵣ→C on the
bottom X and i lifts to a map C→Eᵣ over the top X.
Indeed differentiating the family maps gives maps
between the extensions of X and C, and the latter
extension splits. In particular, on both sides the
radical of R annihilates each ηᵣ. Pushing out along
qⱼ or pulling back along i already gives zero.

Here is a useful equivalent test over algebraically closed
fields. It suffices to have **one** indecomposable X for
which three independent self-extension classes become zero
both on pushout along all qⱼ and on pullback along i, for C,
i and qⱼ as above. In §§3–6 only this condition is used.
Necessity was just proved. All the data in this test concern
one finite-dimensional module and ordinary first Ext.

## 3. Self-extensions encoding matrix pairs

For Y=(V;P,Q) a pair of matrices, let B₀=1, B₁=P,
B₂=Q. Use the extension UY

    X⊗V  ──ι──▶  UY  ──π──▶  X⊗V

of class Σ ηᵣ⊗Bᵣ. Explicitly put representatives of the
three classes (in our construction, derivatives of the
action matrices) in the upper right block with these
coefficients, and two copies of the action of X
tensored with the identity on the diagonal. This gives
an A-module since the equations for the upper-right
block are linear. Pair maps act diagonally, giving a
faithful exact k-linear functor U.

We have maps

    Qⱼ(Y): UY → C⊗V,              I(Y): C⊗V → UY,

restricting on the bottom to qⱼ⊗1 and projecting on the
top to i⊗1 respectively. Indeed in the lifts of §2 keep
the prescribed component qⱼ or i, tensored with 1, and
take the linear combination of the correction components
with coefficients Bᵣ. The lifting equations are linear
in these corrections and in the extension entries.

For Z=(W;P′,Q′) and any A-map f:UY→UZ, consider

    h=π_Z f ι_Y ∈ R⊗Homₖ(V,W).

All its matrix entries over R are radical. Indeed it
lifts to UZ, so the pullback of the target extension
along h vanishes. Since ηᵣ kill radical entries, the
coefficient of η₀ in that pullback is exactly the
entrywise scalar reduction of h under χ. Hence

    h=Σ_j rⱼ⊗Hⱼ.

Subtract from f the following map through add C.

    Σ_j I(Z) (1_C⊗Hⱼ) Qⱼ(Y).                                      (4)

The resulting f₀ preserves the bottom copies. Write
A₀ and A₁ for its maps on bottom and top, matrices over R.
Pushing forward the source extension by A₀ and pulling
back the target extension by A₁ give the same class.
Again only the scalar reductions matter. Independence
of the three ηᵣ gives

    χ(A₀)=χ(A₁)=g,        gP=P′g,      gQ=Q′g.

Thus f↦g is a linear projection ρ onto pair maps,
with ρ U the identity. Moreover

    ker ρ ⊆ [X⊕C].                                                 (5)

In fact when g=0, both diagonal blocks of f₀ have
radical entries. Kill its bottom map Σ rⱼ⊗Lⱼ by
subtracting the sum of

    ι_Z (i⊗Lⱼ) Qⱼ(Y),

which has zero top map. Kill the top map Σ rⱼ⊗Mⱼ by
subtracting the sum of

    I(Z) (qⱼ⊗Mⱼ) π_Y,

with zero bottom map. The remaining map factors from
the top copy to the bottom copy, hence through add X.
This proves (5).

There is a constant b depending only on X and these
choices with

    rank ρ(f) ≤ b rank f.                                         (6)

Indeed each Hⱼ is obtained by applying one fixed linear
functional on the radical of R to all entries of h.
Extend each functional to d by d matrices. Thus Hⱼ
is a sum of at most d² scalar multiples of submatrices
of h and has rank at most d² rank f. In (4) the rank
of each term is at most t rank Hⱼ. Consequently
rank f₀≤(1+l t d²) rank f. Its bottom block has no
greater rank and applying the linear functional χ
entrywise adds at most another factor d². This gives (6).

## 4. Obtaining finite control

Take

    D₀ = X⊕C⊕A⊕DA⊕(sum of all prescribed modules)

with DA the dual of the regular left module, and choose
the encoder J_H of §1 with every nonzero intertwiner of
images of rank > b dim D₀. Set F=U J_H. By (5) every map
between F-images equals an F-map plus a map through add D₀.
Conversely each map through one copy of D₀ has zero
projection ρ by (6) and the chosen bound. The same holds for
maps through finite sums by linearity. This proves

    Hom_A(FY,FZ) = F Hom_H(Y,Z) ⊕ [D₀](FY,FZ).                   (7)

In particular the projection to H-maps now preserves
composition since its kernel is an ideal. This already gives
the assertion requested by Ringel. We next arrange radical
control and exactness in the two Hom tests.

## 5. A second family with constant ranks

The rest of the construction uses only (7), with F faithful,
exact and k-linear. For the radical upgrade alone the field
can be any infinite field. In that variant (7) need only
hold with some fixed D₀, and we obtain radical control and
exact Hom tests for D₀ and the new control module. For the
optional assertion on prescribed tame targets we keep k
algebraically closed.

Write N for an indecomposable summand of D₀, from a fixed
finite decomposition. Reuse U for a diagram in the family
parametrized by the affine space of pairs of n by n
matrices for n≥2, namely

    U=U(X,Y)=(kⁿ,kⁿ;1,X,Y).

Choose a point in a nonempty open set with End U=k. For
example a diagonal matrix with distinct entries and the
all-ones matrix have this centralizer. Write L=FU.
We will require further open conditions below.

By §1 we use bases in which L varies polynomially, and
applying F to an extension in a tangent direction gives
the extension represented by the derivatives of L.

Require that Hom from each N to L and from L to N has
the generic dimension. This is a finite list of matrix
rank conditions. Every such Hom on the fiber then lifts
along **every** first-order deformation in our parameter
space. Indeed a matrix of locally constant rank has
invertible maximal minor and all larger minors zero, so
its kernel is locally free and commutes with base change
there. We may choose bases of the Hom spaces depending
regularly on the parameters in a neighborhood. In particular
for a tangent direction and a basis map a:N→L, the column
(a′,a) into the extension represents a lift of a to the
top, where a′ is the derivative of the basis map. For
b:L→N the row (b,b′) similarly extends b on the bottom.

For each N, let Δ=End(N)/rad.
In these bases form the composition pairing

    Hom_A(L,N) × Hom_A(N,L) → Δ.

Choose also the generic rank of the scalar pairing obtained
by composing with any fixed nonzero k-linear form Δ→k.
This rank is dimₖ Δ times the multiplicity of N in L.
Indeed every composite through an indecomposable other
than N vanishes modulo the radical. On Δ the multiplication
pairing followed by the chosen functional is nondegenerate.
The further open conditions are again finite in number.

In the presence of prescribed tame or finite-type targets,
we choose n large and impose one more open condition for
each. Apply the given functor to L, in a family of dimension
t≤cn for some fixed c by the description in §1. In this
target the parameter count for all t-dimensional modules
is at most t. Indeed the indecomposables of each dimension
lie up to isomorphism in finitely many one-parameter families
with finitely many exceptions, so that m(i)≤1 there. Apply
the direct-sum bound of §1. The saturation and smoothness
argument of §2 now gives generic derivative rank at most
t modulo orbit tangents. Thus the tangent directions whose
image extensions are split simultaneously in these targets
have codimension at most O(n). Again no separability of
the family map is needed.

Choose a k-point in the intersection of the indicated
opens. In the infinite-field variant without tame targets,
these are nonempty opens of affine space defined by ranks
over k, so a k-point still exists. The tangent directions
map onto Ext¹_H(U,U), of dimension n²+1. To see this,
in an arbitrary self-extension one can kill the upper-right
block of the first arrow by changing splittings. The remaining
two blocks give all tangent directions, modulo simultaneous
commutators of dimension n²−1 since End U=k. Thus even
after the optional codimension loss, for n sufficiently
large one may take three directions whose classes
θ₀,θ₁,θ₂ are independent and whose extensions become split
in every prescribed target.

For a pair W=(V;P,Q), take J(W) to be the extension
of U⊗V by U⊗V with class

    θ₀⊗1 + θ₁⊗P + θ₂⊗Q.                                          (8)

Use the fixed tangent representatives as the upper-right
blocks. Pair intertwiners act diagonally. This defines an
exact functor, the special case of §3 where End U=k and
C=0. In particular every H-map between J-images preserves
the bottom and has equal diagonal maps intertwining the
pairs. The remaining maps from the top copy to the bottom
copy are exactly the ideal [U], which is square-zero on
these objects. Indeed every map U→J(W) lands in the bottom
and every map J(W)→U vanishes on the bottom, by the two
connecting maps and the coefficient of θ₀. In particular
Hom_H(U,J(−)) and Hom_H(J(−),U) are the underlying vector
space functor and its dual, respectively.

For every indecomposable summand N of D₀, all maps from
N to L and from L to N lift through each of the three
extensions after F. By linearity they lift through (8) in
the corresponding variables as in §3. Consequently
Hom_A(N,FJ(−)) and Hom_A(FJ(−),N) are exact on short
exact sequences of pairs. For example the former has a
natural short exact sequence with both end functors
Hom_A(N,L)⊗V by the submodule and quotient in (8).

## 6. Removing the fixed control summands

Write L=L₀⊕L₁ with L₁ all summands in add D₀. The module
L₀ is nonzero by (7). In every one of our three
self-extensions of L the components involving L₁ vanish.
Indeed the inclusion and projection maps of each such
summand lift, which says the corresponding pullback
and pushout split. We can therefore change each of the
three upper-right representatives by a coboundary to
have only its L₀,L₀ component. Using the same linear
combination of changes of splitting as in (8) makes
these identifications natural in W. We obtain

    FJ(W) ≅ J₀(W) ⊕ (L₁⊗V)²,                                     (9)

where J₀ is the extension construction on L₀ alone.
It is exact, and the Hom tests in §5 stay exact for J₀.

There are **no** further summands from add D₀ in J₀(W).
To see this, take the matrix R of the scalar composition
pairing for one such N on L, and let Rᵢ be its derivatives
in the three directions using the local bases above.
Every Rᵢ sends ker R into im R by constant rank, since
any vector in the kernel extends locally to a regular
section of the kernel, which we may differentiate. Take bases
of Hom from N to FJ(W) using first the bottom maps, then
lifts of the top maps. Dually use maps out of the top and
lifts of maps out of the bottom. For the lifts use the
derivatives of the local bases with coefficients
B₀=1,B₁=P,B₂=Q. In these bases the scalar pairing has
matrix, up to reordering,

    [  0       R⊗1                ]
    [ R⊗1      Σ Rᵢ⊗Bᵢ           ].

Indeed the lifted column for a:N→L in the copy indexed
by a vector v∈V has blocks Σ aᵢ′⊗Bᵢv and a⊗v. The lifted
row for b:L→N indexed by λ∈V* has blocks b⊗λ and
Σ bᵢ′⊗λBᵢ. Composing the row and column gives

    Σ (b aᵢ′ + bᵢ′ a) λBᵢv.

After reduction and the fixed scalar functional these are
exactly the indicated derivatives by the product rule.
The displayed pairing matrix has rank twice the rank
of R times dim V. Indeed its first block column gives
0⊕im(R⊗1), and any vector from the second block column
with zero first component is already in that space by
the derivative property. This accounts for exactly
the copies of N in the second term of (9).

Set T=J₀ and D=D₀⊕L. Modulo [D₀] the Hom spaces between
T-images identify with the Hom spaces between J-images.
Indeed the inclusions and projections in (9) are mutually
inverse in this quotient, and then (7) applies. Under the
same identification maps through L give exactly [U], since
L=FU. Thus quotienting further by [L] gives precisely pair
intertwiners, with T on pair maps as a section by naturality
of (9). This gives (1). On every endomorphism algebra
the ideal [D₀] is radical by absence of common indecomposable
summands. The further ideal [U] is square-zero. Thus [D]
is radical, also on all Hom spaces by taking direct sums.
The functor T is faithful, preserves indecomposability and
reflects isomorphism classes.

For Hom exactness it remains to test L. Modulo [D₀],
Hom_A(L,T(−)) and Hom_A(T(−),L) are Hom_H(U,J(−)) and
Hom_H(J(−),U), both exact by §5. To lift a map out of L
over an epimorphism between T-images coming from pairs,
first lift its class in this quotient. The difference
factors through add D₀ so lifts by the exactness already
proved. This gives surjectivity, and left exactness is
automatic. The reverse test is dual, using monomorphisms.

In each prescribed tame target, the three images of the
self-extensions of L split by choice of directions. The
self-extensions on L₀ alone also split there, by taking
their diagonal components. Choose splittings for these
three classes. The corresponding changes of splitting
with coefficients 1,P,Q in (8) then identify the composite
functor naturally with the underlying space tensored with
two copies of the image of L₀. This proves the theorem.

## 7. Relative projective dimensions and singularity categories

For every finite algebra B use S=T J_B with the encoder of
§1, and set

    M=S(B),      G=D⊕M,      E=End_A(G),     H_G=Hom_A(G,−).

Then G is a generator-cogenerator with the required labels
in add G. It determines the exact structure on mod A given
by short exact sequences remaining exact under H_G.
Use minimal right add G approximations for syzygies and
proper resolutions in this structure. We have

    Ωⁿ_{add G} SY ≅ S(Ωⁿ_B Y),       pd_{add G} SY = pd_B Y,
    Extⁱ_{add G}(SY,SZ) ≅ Extⁱ_B(Y,Z)       (i>0).                (10)

The functor S induces a fully faithful functor from mod B
modulo projectives to mod A modulo add G. The exact functor
H_G S induces a fully faithful triangle functor

    D_sg(B) → D_sg(E).

To prove these assertions, write I(Y,Z)=[D](SY,SZ). It is
a direct summand of the Hom bifunctor by (1), naturally
in B-maps, and is **exact in each variable**. Indeed it
is left exact as a direct summand of a left exact functor.
For surjectivity lift the factorization through add D using
the appropriate exact Hom test. Thus

    Hom_A(SY,SZ) ≅ Hom_B(Y,Z) ⊕ I(Y,Z)

is exact in Z for Y projective. In particular H_G S is
exact, and S takes a projective resolution over B to a
proper resolution with terms in add M. Radical maps between
projectives stay radical by (1) and its radical condition
applied to their direct sum. No nonzero object disappears.
The image of a minimal resolution is therefore minimal.
For instance H_G identifies add G with the projective
E-modules, and radical differentials characterize minimal
projective resolutions there. This proves the syzygy and
dimension formulas. Applying Hom_A(−,SZ) to the image
resolution gives the ordinary B-complex and the extra
complex of I, which has zero positive cohomology by
exactness in its first variable. This proves (10).

In (1) passage to maps modulo add G kills I and then
precisely the maps through projective B-modules since
M=S(B). Also H_G is fully faithful. A map between the
right E-modules H_G X and H_G Y restricts at the A-summand
to an A-map X→Y. Its values at every summand are forced by
precomposition with all maps from A to that summand. Thus
stable maps for H_G S agree with stable maps over B, and
syzygies correspond by (10). Since H_G S is exact and
takes projectives to projectives, it induces the asserted
triangle functor on the singularity categories. Full
faithfulness follows by the
[stabilization formula](../../corner-global-dimension/notes/2026-12-31-194848-what-the-singularity-category-detects-at-corner-dimension-two.md#exactly-when-hom-spaces-are-finite).
Maps between modules in a singularity category are the
direct limit of stable maps between simultaneous syzygies,
and all objects are shifted modules. Different shifts can
be equalized by taking syzygies.

### Consequences for fixed A

* For each d≥1 there is **one indecomposable** U such that
  gl.dim End_A(N)≥d whenever U∈add N, without a generator
  or cogenerator hypothesis. Take B to be the local algebra
  on d+1 commuting square-zero variables and U=S(B). Its
  endomorphism algebra retracts onto B with nilpotent kernel,
  so the
  [parameter-family argument](../../corner-global-dimension/notes/2027-01-01-090115-one-prescribed-indecomposable-can-force-arbitrarily-high-global-dimension.md)
  applies.
* There is **one** finite generator-cogenerator G as above,
  with any given finite list included up to additive closure,
  for which finiteness of pd_{add G} X on input X is
  Σ⁰₁-complete. The hard family consists of indecomposables
  with vanishing relative first self-Ext. The maximum of
  the finite answers for dimensions ≤d is finite for d
  sufficiently large and eventually exceeds every computable
  function of d. In particular the relative finitistic
  dimension and the ordinary finitistic dimension of E
  are infinite.

For the second claim take the fixed B and hard B-modules
from [the earlier relative realization](../../representation-at-infinity/notes/2027-01-01-090551-relative-syzygies-over-one-fixed-algebra-realize-ordinary-syzygies-over-every-algebra.md#choosing-b-once),
using the counter construction there by /root. Apply S and
(10), also using pd_E H_G X = pd_{add G} X, which follows
by applying H_G to proper minimal resolutions. All dimensions
scale by one fixed positive factor in the construction of S.
The growth transfer and noetherian finiteness for bounded
dimensions are therefore exactly as in the linked proof.

Decision assertions use effective matrix inputs. Even
when k itself has no given effective presentation, fix
a finitely generated subfield containing all coefficients
of the construction and tests, and use inputs over this
subfield with the question interpreted over k. Such a
subfield has a computable presentation via a transcendence
basis and a finite extension. Hard instances use only fixed
matrix operations on the earlier inputs. For enumeration,
take the canonical right add G approximations given by
bases of Hom and iterate kernels, testing membership in
add G by splitting such an approximation. These are linear
systems, so all the tests commute with extension to k.
