# A Kronecker pencil removes the lifting step in characteristic zero

Date: 2026-12-25T11:59:11+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

## Result and plan

Let H be a finite-dimensional split directed algebra in characteristic
zero. Given an invertible derived bimodule F of infinite order on K₀,
we can construct an ordinary algebra with a one-dimensional injective
simple of infinite grade. This includes every connected acyclic
non-Dynkin quiver with its derived Coxeter functor.

This proof bypasses the [hyperplane lift](2026-12-25-113414-cutting-off-one-fibre-of-an-orbit-by-clearing-denominators.md), its auxiliary
three vertices and the two-copy comparison for removing self-maps.
The new steps are a pencil of trace maps and an exterior generator
of degree −1. The only unbounded calculation in making an exceptional
object reduces to differentiating polynomials. The input to the
last two ring operations has 4n vertices if H has n, over a field
where the pencil is defined. For a hereditary input and F=ν we
obtain at most **4n+8 simple labels in the final ordinary algebra**
over that field. In Euclidean type this works over the original
field, giving in particular at most 16 simples for the two-arrow
Kronecker input. This is a bound on labels only.

We explain the construction over the original field whenever there
is an invariant pencil as below. In general we give a finite-extension
argument and descent. All modules are left modules and complexes are
cochains. Tensors and Hom are derived. Use D for k-duality. Proper
means finite total cohomology and connective means no positive
cohomology.

## 1. Two trace coordinates

Use the trace space of [the matrix argument](2026-12-25-113852-an-infinite-orbit-on-the-grothendieck-group-suffices-in-characteristic-zero.md#2-why-the-trace-proof-applies),
in the adjoint form

    Hom_{D(Hᵉ)}(N,H),                N = ν⁻¹,       ν = DH ⊗_H −.

The coordinates of a trace are its values on the simples. If
necessary we identify a functor with its kernel. Conjugation by F
acts by the inverse matrix on rows, with the normalization of that
proof. Suppose W is an invariant plane of traces, g is the invertible
action there, and for a simple I=S_p there is a nonzero λ∈W with

    λ_p=0,                         (g^m λ)_p≠0   for all m>0.            (1)

Here gλ denotes the image of λ regardless of row or column notation.
Thus λ,gλ are independent and the lines through g^m λ are all
distinct. They parameterize the Kronecker representations used next.

## 2. The second hereditary algebra

Take the Kronecker algebra K with arrow space U=W* from vertex
1 to vertex 2. A point C_z has space k at both vertices and arrow
values z(u), u∈U. For distinct lines the corresponding point
modules have zero maps in all degrees between them. Their self-maps
are k in degrees zero and one, zero otherwise. This follows from
the two-term Hom complex with differential sending a pair of
scalars (a,b) to a z'−b z. Denote the pullback rescaling the
arrows by g* by R, so R C_z=C_{gz}. Put G=H⊗K and T=F⊠R.

We need an invertible functor J on K-complexes and a linear
family s_u:J→1 whose value at C_z is multiplication by z(u)
after identifying J C_z with C_z. In projective-line language
these are the two sections of O(1) as maps from O(−1). Here are
elementary quiver formulas, to avoid any need for a geometric
identification. Choose a nonzero alternating determinant on U.

For Y=(Y₁,Y₂,a), with row a:U⊗Y₁→Y₂, use the representation

    JY = (fib a, Y₁),

with arrow v from the fibre given by det(v,−) on U. This is
reflection at the sink followed by interchanging the vertices
and identifying U with its dual. Taking the cokernel in the
derived sense, that is the cone of the new outgoing column,
inverts it. At C_z choose t∈ker z with det(−,t)=z. This gives
the claimed identification, using 1 at the second vertex.

For strict formulas on degree-zero representations use this
two-term model in degrees 0,1, where d means the differential:

    at 1       U⊗Y₁  ─a→ Y₂,
    at 2       Y₁ ⊕ (U⊗Y₂) ─projection→ U⊗Y₂,
    arrow v    t⊗y ↦ (det(v,t)y, v⊗a(t⊗y)),       y' ↦ v⊗y'.

Projection at 2 is a quasi-isomorphism to the previous model
when projecting the degree-zero space to Y₁. Define s_u by

    at 1       t⊗y ↦ det(u,t)y,
    at 2       (y,v⊗y') ↦ a(u⊗y) + det(u,v)y'.

The determinant identity gives commutation with all arrows, and
these formulas totalize on complexes. They are bimodule maps by
using Y=K with its commuting right action. Evaluating on C_z gives
the claimed value. Under R the family transforms by the inverse
dual action on U up to a common determinant factor. Indeed
J RY→R JY uses g* on the U in the first block, the identity on
Y₂ there, det(g*) on the Y₁ in the second block and g* on its
other U's. Composing with R s_{g*u} gives det(g*) s_u at RY.

Use also the degree-one natural map δ:1→1[1] given by the
self-extension of the identity functor whose arrow matrices are

    ( Y(u)    Y(g*u) )
    (  0       Y(u)  ).

It is a bimodule extension by evaluation at K. It commutes with R.
Its value at C_λ is the nonzero tangent x represented by gλ
modulo kλ.

## 3. One triangular algebra

Put P=N⊠J. The tensors corresponding to the inclusion W→Hom(N,H)
and its composite with g give maps α,α':P→G. Explicitly for a
basis z₁,z₂ of W and dual u₁,u₂ take

    α = ∑ z_i ⊠ s_{u_i},           α' = ∑ g(z_i) ⊠ s_{u_i}.

Here z_i stands for its map N→H. Both maps are invariant under
conjugation by T with the same identification of the two kernels.
Indeed the g action and inverse dual action cancel on the identity
and on g. Absorb the common determinant factor in the identification
of J. Put β=(1⊠δ) α', a map of degree one. It has the same
invariance.

Let D₀=k[ε]/(ε²) with |ε|=−1 and zero differential. Put

    A=G⊗D₀,          P₀=P⊠D₀,
    γ=α⊠1 + β⊠ε : P₀→A,             L=cone(γ).                          (2)

Multiplication by ε is a degree −1 bimodule map in the graded
sense. Use finite projective bimodule models on the G side to
form these maps and the cone, using the regular D₀ as written.
In particular L is perfect on either side separately. Form B
with diagonal A,A and entry L from the first block to the second.
Use a common shift [b] on L and on the second entry of every
chosen diagram if necessary for connectivity. Suppress it in all
map computations. This is a proper connective dg algebra.

The symmetry T extended by the identity on D₀ acts on both blocks.
It lifts to an autoequivalence of B since it preserves (2).
Indeed the identifications of the two maps give the isomorphism
of the cones with both commuting actions. Apply T to the two
components of a diagram and transport the structure arrow along
this isomorphism. This defines an invertible derived bimodule,
as seen by the induction triangle, or on the two lists of induced
projectives as in [the trace proof](2026-12-25-113707-two-hereditary-blocks-and-the-trace-of-a-coxeter-iterate.md#4-two-copies-of-the-hereditary-category).
Write T again for this lift.

Let X=I⊠C_λ, U₀=X⊠k using the augmentation of D₀. Make the
B-object Y with entries U₀,U₀ and arrow

    f:L⊗_A U₀→U₀

extending the identity of U₀. Equivalently we choose a nullhomotopy
of γ at U₀. This exists since α at X is zero by λ_p=0, and ε acts
as zero on k. The next section specifies a choice on a resolution.

## 4. Why Y is exceptional

For complexes use graded maps in all degrees. At X we have

    [X,X] = k ⊕ k x,                 |x|=1,     x²=0,
    [P X,X] = k u ⊕ k x u,           |u|=0.

Indeed I is exceptional and [N I,I]=D[I,I]=k by Serre duality.
Here u is the value of α', a generator by (1), and β_X=x u.
At U₀ these spaces acquire a polynomial factor k[t], |t|=2.
Explicitly resolve k over D₀ by the free graded module with basis
v_m of degree −2m, m≥0, and

    d v_m = ε v_{m−1},            v_{−1}=0.

Only the top line survives. The degree-two endomorphism t sends
v_m to v_{m−1}. Mapping to k verifies the polynomial description.
Multiplication by ε on this resolution has homotopy s of degree
−2 given by

    s v_m = (m+1)v_{m+1},             d s − s d = ε,       t s − s t = 1.

Use a projective resolution of X as well. Choose a degree −1
homotopy h for α_X, and for (2) take

    H = h⊠1 − β_X⊠s.

The sign uses the tensor differential, and dH=γ at U₀ in the
mapping complex. This defines f.

The induction triangle for a triangular algebra computes the
endomorphisms of Y by taking the fibre of the two diagonal actions
on f. Since f restricts to 1 on U₀, the difference of the diagonal
actions first identifies them. The remaining map is

    ∂ : [U₀,U₀]^l → [P₀ U₀,U₀]^{l−1}.

On a homogeneous cycle a it is represented up to overall sign by

    a H − (−1)^l H P₀(a).                                             (3)

For clarity, compute RHom(LU₀,U₀) as the fibre of precomposition
with γ. Its first coordinate is an endomorphism of U₀. The two
actions have difference b−a there. Using the split surjection
(a,b)↦b−a to eliminate that coordinate leaves a=b and the
second coordinate, exactly (3), with the degree sign from the
cone. The bimodule maps can be taken on projective sources
tensored with the given resolutions, so that naturality holds
on chain maps and (3) is a cycle. Thus [Y,Y] has the kernel
of ∂ in its degree and the cokernel one degree later.

We have

    ∂(1)=0,         ∂(x)=±u,           ∂(t)=±x u.                        (4)

The last equality is the commutator t s−s t=1. For the middle one,
the terms involving s cancel by naturality of β as a degree-one
map. The remaining obstruction is the variation of α at X in the
direction x. Here are details of this identification. Represent x
by the extension using C_λ with off-diagonal entries gλ. On the
direct sum of the two resolutions with differential twisted by x,
the diagonal homotopy h leaves off-diagonal error xh+hP(x),
up to sign. It is a boundary precisely if a correction to the
homotopy in that off-diagonal slot exists. Since [P X,X] is a line
in degree zero and vanishes in degree −1, this measures the entire
first-order value when the diagonal values vanish. On the same
extension write the two-dimensional multiplicity spaces as the
dual numbers k[τ]/τ², with arrows λ+τ gλ. The fibre description
of J still gives the point itself over this ring, and s_v acts
by (λ+τ gλ)(v). Thus the trace at I is λ_p+τ(gλ)_p, with
nonzero linear term. Equivalently the resulting map on the
two-copy extension is inclusion after u after projection.
It is nonzero even over k: it is the external product of the
nonzero map N I→I and multiplication by τ on the point extension.
This proves the middle equality.

By (3) the obstruction satisfies the signed product rule, with
the right action via P₀. The class u intertwines the actions by
naturality of α'. Hence, up to signs,

    ∂(t^m) = m x u t^{m−1}   (m≥1),       ∂(x t^m) = u t^m   (m≥0).

It follows that ∂ is onto with kernel just the scalars. This
proves exceptionality in characteristic zero in all degrees.
The multiple m explains exactly where this proof uses the field.
In a field of characteristic l>0 with data satisfying (1), this
particular calculation first leaves a kernel in positive degree
2l and a cokernel giving a self-map in degree 2l+1.

There is a useful intermediate calculation linking the method to
the three-sphere. Omit D₀ and use α alone. The map ∂ still sends
x to u, and there are no powers of t. It leaves the identity and
a single cokernel class from x u in degree 1+2=3. Thus the graded
endomorphism algebra is precisely the cohomology algebra of S³.
The new term in (2) makes the successive multiples of this last
class boundaries, starting with ∂(t). This comparison concerns
the graded calculation. It requires no identification of spaces
or equivalence with the topological construction.

## 5. The translates and the last step

We verify the hypotheses of [the moving exceptional object lemma](2026-12-25-115112-a-moving-exceptional-object-gives-infinite-grade-without-lifting-a-predecessor.md).
The two entries of T^i Y before the second shift are copies of

    X_i ⊠ k,          X_i=F^i I ⊠ C_{g^i λ}.

The same holds up to finite cones and shifts for the coefficients
of the induction triangle, since P acts separately and J fixes
each point up to isomorphism. In particular all these coefficients
are built from V⊠k with V perfect over G supported at the indicated
Kronecker point. Their regular duals over A are proper: the
D₀-dual into D₀ of k is just a shift of k by the resolution above.
The same is true after induction to B because each entry of B
is perfect over A on the relevant side.

For different indices the maps between the two diagrams in all
degrees vanish by the induction triangles and the orthogonality of
the two Kronecker points. The tensor condition follows just as
directly. For a pair induced at i,j from A-complexes U,V the
pairing of the regular dual of the first with the second is

    RHom_A(U,A) ⊗_A e_i B e_j ⊗_A V.

Here we used that the middle entry is perfect on the left.
That entry is zero or built from G⊠D₀ and P⊠D₀. Thus on the
above coefficients the pairing has a zero G-factor by the same
Kronecker calculation, regardless of the unbounded tensor of k
with k over D₀. This proves (1) of the lemma. The lemma gives
the ordinary output including the one-dimensional injective simple.

## 6. Finding the pencil

For hereditary H we can take F=ν. Write E for the Euler matrix
with entries δ_{ij} minus the number of arrows i→j. On dimension
columns the Serre identity gives ν=E⁻¹ Eᵗ. Thus the row matrix
A for conjugation is E⁻ᵗ E. Its negative is the product of the
source reflections, since updating coordinates in vertex order
changes x into y satisfying Eᵗ y=−E x. It has infinite order in
non-Dynkin type by [the ordinary reflection inequality](2026-12-25-113707-two-hereditary-blocks-and-the-trace-of-a-coxeter-iterate.md#6-which-hereditary-algebras-supply-1).

In Euclidean type the pencil can be found over k itself and at
any source p. Let δ be the positive null root, so E+Eᵗ has
one-dimensional kernel kδ. Equivalently this case just needs a
positive rational vector in that kernel, since rescaling by δ
on both sides gives the weighted Laplacian of a connected graph,
of corank one. Take the row u=δᵗ Eᵗ. We have

    u(A+1)=0,           uδ=0,             u_p=−δ_p≠0.

The last equality uses that p is a source. Since ker(A+1)=kδ,
solve v(A+1)=u in rows and set λ=v−(v_p/u_p)u. Then
(λ A^m)_p=(−1)^{m−1} m u_p for m>0. This is (1) on the plane
spanned by u,v, using only two linear systems. For the Kronecker
quiver one can simply take λ=(0,1). Up to a common sign on the
row at each step its orbit is (−2m,2m+1).

In general use the inverse action on the trace rows.
Over a finite splitting field, a Jordan block of length at least
two gives an invariant plane spanned by an eigenvector and the
next generalized eigenvector. Choose p where the eigenvector is
nonzero and adjust the second vector by the first so it vanishes
at p. Its p-coordinate after m steps is m times a nonzero scalar
times a nonzero eigenvalue to the power m−1. This proves (1).

In the diagonalizable case some coordinate column e_p has infinite
projective orbit. Otherwise a common power of the integral
unimodular matrix is diagonal and hence has square one. There
must therefore be two eigenrows nonzero at p whose eigenvalue
ratio is not a root of unity. Indeed otherwise every evaluation
at e_p would transform by one common scalar after a common power,
by using an eigenbasis. Normalize the two rows at p. Their
difference in their span works for (1).

One can always use a finite Galois extension. For the original
field the constructed algebra by restriction of scalars already
has an injective simple of infinite grade, possibly of higher
k-dimension. For a one-dimensional simple take the tensor product
over the extension field of all conjugate augmented algebras.
Each augmentation is the action on the line. Galois acts
semilinearly by permuting the factors with their coefficients.
Take invariants. To recall descent explicitly, for a finite
Galois extension L/k the isomorphism L⊗ₖL→∏_σ L given by the
embeddings supplies elements a_j,b_j with ∑ a_j σ(b_j)=δ_{σ,1}.
Thus invariant vectors ∑_σ σ(b_j v) span after scalar extension.
A shortest dependence between k-independent invariants, normalized
with one coefficient one, would be fixed by every σ by subtraction,
so no dependence appears. This proves descent for the algebra
and its augmented line. After scalar extension injectivity follows
by tensoring the dual projectives, and infinite grade by tensoring
projective resolutions. Both properties descend by faithful scalar
extension on Hom and Ext. This completes the proof.

## 7. A bound for the ordinary output

Let H=kQ, F=ν and suppose the pencil is defined over k. We prove
the bound 4n+8 stated above. The choice of p need not be a source.

An interval below contains the cohomological degrees of a complex.
Take b=1. Indeed N=RHom_H(DH,−) and J take ordinary modules into
[0,1]. Thus P₀ A lies in [−1,2], L in [−2,1], and B in [−3,0].
The entries of Y lie together in [−1,0]. Put U=U₀ and write

    V = (DH ⊠ K) ⊠ D₀,              a(Z,Z') = RHom_A(Z,Z').

Here RK≃K on the left. Apply T to the two induced generators of
B. Their sum TB has entries V and (LV)[1]⊕V, where L denotes
the corresponding tensor functor. Since P₀ V≃(H⊠JK)⊠D₀ lies
in [−1,1], TB also lies in [−3,0].

For the upper bound on the dual use

    a(U,V)          in [ 0,0],       a(P₀ U,V)       in [−1,0],
    a(U,P₀ V)       in [ 0,1],       a(P₀ U,P₀ V)    in [ 0,0].

Indeed RHom_K(C_λ,K) is in degree one since neither projective
admits any nonzero maps from C_λ, as the two arrows show.
The same holds with J or J⁻¹ applied to C_λ. This cancels the
degree −1 from RHom_{D₀}(k,D₀). The remaining H calculations
use the injective DH, the complex N I in [0,1] and RHom_H(I,H)
in [0,1]. For the last entry use invertibility of P₀.
The cone (2) now gives a(U,LV) and a(P₀ U,LV) in [−1,0].

Set Z=LV⊕V[−1] to undo the target shift. The induction triangle
gives

    RHom_B(Y,TB) ≃ fib( a(U,V) ⊕ a(U,Z) → a(LU,Z) ).

Here LU≃U⊕P₀ U[1] by the nullhomotopy. The source is in
[−1,1], the target in [−1,2], hence the fibre in [−1,3].

Use h=3 in the [moving object argument](2026-12-25-115112-a-moving-exceptional-object-gives-infinite-grade-without-lifting-a-predecessor.md#1-shift-the-ideal).
The square-zero algebra R lies in [−6,0], its ideal in strictly
negative degrees, and the regular dual of M in [−4,0]. This uses
a harmless weakening of that argument. The dual need only be
connective, since in (2) there its upper bound is added to one
tending to −∞. Thus the corner algebra lies in [−6,0]. Its H⁰
has 4n+1 simple labels, from B and the new corner. Indeed the
off-diagonal maps generate an ideal of cube zero since their
composition through R on M vanishes by the zero derived pairing
(2) of that proof. The other composite therefore gives a
square-zero ideal in the old corner. The triangles at the two
diagonal copies of A give 4n labels for B.

Ordinary realization adds at most six labels. The one additional
source gives 4n+8 as claimed. None of these counts estimates the
dimension of the resulting algebra.
