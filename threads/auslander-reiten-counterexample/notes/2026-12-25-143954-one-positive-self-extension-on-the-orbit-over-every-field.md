# A positive self-extension on the orbit works over every field

Date: 2026-12-25T14:39:54+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Here is an application of [deleting a corner and taking
one inclusion](2026-12-25-141041-delete-one-corner-of-a-square-and-take-one-inclusion.md). For a growing sequence over
an arbitrary field one can use the **same** last comparison
as for the moving Kronecker point. One can leave a positive
self-extension on the orbit, even in the presence of
negative self-maps. In the [projective-line construction](2026-12-16-124815-a-join-and-a-finite-arc-module-from-the-projective-line.md)
this allows us to omit §§3–4, including the alternating
complex and its transport. We still need the calculation
on the two charts and a lift to a finite algebra. We give
a fieldwise construction. We make no claim here of a fixed
integral lattice or a specified Betti growth for the output.

Use left dg modules over a field k, cochains, derived
operations and D for k-duality. Proper means finite total
cohomology, connective means zero positive cohomology.
Use O_R(X,Y)=RHom_R(X,Y), [X,Y]=H*O_R(X,Y) and put

    Xᵛ=O_R(X,R),        I_R(X,Y)=Xᵛ ⊗_R Y,
    Q_R(X,Y)=cone(I_R(X,Y) → O_R(X,Y)).

The arrow evaluates. All the algebras below are proper
connective unless otherwise indicated. All results cited
from the repository here have status proved/agent.

## 1. What to ask of the orbit

Let B be a proper connective dg algebra. Take a tensor
functor F given by a proper bimodule and having left
adjoint G. Suppose X is perfect, X_i=FⁱX for i≥0 and

    G F X_i → X_i is invertible by the counit for i≥0,
    [X_i,X]=[X,X_i]=0                 for i>0.                         (1)

Suppose that for some
a≥1 the nonnegative self-maps of X consist of the
identity and a line in degree a. Suppose also that
H⊗_B X≃k for some perfect right H.

**Conclusion.** One can construct an ordinary
finite-dimensional k-algebra with a one-dimensional
injective simple S of infinite grade. In particular S
violates Auslander–Reiten. The hypotheses need no
predecessor test on G X. For ARC alone one can drop
[X,X_i]=0 and use only maps **from** the later terms
in (1), as explained at the end of §4.

We first pass to a single object M satisfying

    M and Mᵛ proper,              I_R(M,M)=0,
    [M,M]^{≥0}=k·1 ⊕ k·x,        |x|=a,             L⊗_R M≃k           (2)

with L proper right. The remainder of the proof works
for any such M. In (1) we may shift F by a large [r]
so its kernel V₀=F B is connective. Shift G the other way,
and shift X_i by [ir]. This preserves the assumptions.

Use R=B⋉V₀ and inflate X to M, with V₀ acting by zero.
Write bar Y for inflation. We have triangles

    bar(FY) → R⊗_B Y → bar Y → .                                       (3)

The upper bounds on the X_i are uniform by connectivity.
Indeed derived tensor adds upper bounds over a connective
algebra by free resolution downwards. For i>0, mapping
(3) at Y=X_i into M gives zero on the middle term.
Iterating the resulting shift proves [bar X_i,M]=0,
since bar X_{i+j}[j] has upper bound tending to −∞
and M is bounded below. Now i=0 gives [M,M]=[X,X].
Take L=H⊗_B R.

The [dimension shifting for the regular dual](2026-12-25-113249-a-single-comparison-removes-self-extensions-and-keeps-the-source.md#1-the-regular-dual-by-dimension-shifting)
gives, as right B-modules,

    Res Mᵛ ≃ O_B(X,V₀).                                                   (4)

For clarity we detail why the result in this form does
not need G X=0. On each Y=X_i take c_Y from the dual
of bar Y to O_B(Y,V₀) by restricting then projecting.
The dual of the middle term of (3), followed to the
left term and then by c_{FY}, gives

    O_B(Y,B) ⊕ O_B(Y,V₀) → O_B(FY,V₀),             (F,0).

Its first entry is invertible by the counit. All c_Y
are injective in sufficiently low degrees by the
uniform upper bound. If injective in degree j−1,
the map from the middle to the left dual is onto
there. Thus in degree j the dual of bar Y injects
into the displayed sum with zero first component.
This proves injectivity of all c_Y. Hence the kernel
of the map to the left dual in every degree is exactly
the second summand, giving surjectivity as well.

As X is perfect, (4) is proper and equals Xᵛ⊗_B V₀,
where this last dual is over B. Pairing Mᵛ with the
middle term of (3) at X_i thus gives O_B(X,X_{i+1})=0.
Iterating (3) after tensor with Mᵛ gives

    I_R(M,M) ≃ Mᵛ⊗_R bar X_j[j]

for all j. Its upper bound tends to −∞. This proves (2).

## 2. Delete the corner where two sinks meet

From now on start with (2), and put E=[M,M], E'=E/k·1.
We may shift M and shift L oppositely to make DM
connective. Form the coextension

    A = ( R    0 ),         U=D(eA),     S=Ae,
        ( DM   k )

where e denotes the new sink. The old restriction of
U is M and eU=k. Write Y⁰ for an old module with zero
at e. We have

    [U,U]=k,          [U,Y⁰]=[M,Y],           [U,S]^{i+1}=(E')ⁱ.

Indeed the first two are adjunctions. For the third
map out of U into S→U→M⁰. The map k→E takes 1 to 1.
In particular the map [U,S]→[U,U] is zero in all
degrees, including when E has negative degrees.

Use external tensors ⊠ over k. Set A₂=A⊗A, T=U⊠U,
w=e⊗e, and

    πY=cone(A₂ w ⊗ₖ wY → Y).

This just deletes the corner w. Then [T,T]=k and

    [T,πT]ⁱ ≃ kⁱ ⊕ (E'⊗ₖE')^{i−1}                                    (5)

as graded spaces. Indeed the corner map into T is the
product of the two maps S→U. Mapping T to it gives zero
on cohomology by the calculation on one factor. Here
and below use the [external Hom formula](2026-12-24-102903-a-derived-tensor-product-of-dimension-one-removes-all-self-extensions.md#1-two-observations-about-proper-modules)
on proper modules. The finite approximations of free
resolutions compute maps in each fixed degree eventually,
also after external products.

The following version of the same calculation concerns
maps through projectives. For a tensor functor B′ on
modules over a dg algebra J write

    I_{B′}(Y)=O_J(Y,B′(J)) ⊗_J Y.

The right action comes from the input of C. We claim

    I_π(T)=0.                                                          (6)

Indeed over A the identity bimodule has a triangle

    Ae ⊗ₖ eA → A → R,

where R is the quotient bimodule. Test by O_A(U,−)
and then tensor on the right over A with U. The term
for R is I_R(M,M)=0. To see this with the actions,
the old row fA is R with the old action, f=1−e,
so O_A(U,R) on the right is O_R(M,R)⊗_R fA.
Thus the first map is an equivalence after the two
tests. Its external square is the corner inclusion
tested in precisely the same way at T. This gives
(6). The external tensor for the second test is the
derived tensor on each side, as follows by tensoring
free resolutions. The calculation also shows that
O_A(U,A) is proper since its two outer terms before
tensoring are O_A(U,S)⊗ₖ eA and O_R(M,R) on the old row.
Hence Tᵛ and O_{A₂}(T,π(A₂)) are proper.

## 3. The one arrow

For the last factor use V(Y)=L⊗_R Y, J=DL with the
unit u_Y:Y→J⊗ₖ V(Y), and j=u_M:M→J. Define

    P(Y)=fib(Y ⊕ (M⊗ₖ V(Y)) → J⊗ₖ V(Y))

by u_Y and −j⊗1. This is a tensor functor as in
[the comparison by a pullback](2026-12-25-113249-a-single-comparison-removes-self-extensions-and-keeps-the-source.md#2-one-comparison-for-all-self-maps).
Use the bimodule fibre at Y=R, since u is induced
by the coevaluation for L over k. The complex O_R(M,J)
is k via j. Thus for the diagonal map g:M→P(M) we have

    [M,P(M)]=W=E ×ₖ E,       gx=(x,x),          P(x)g=(x,0).            (7)

The two projections determine the classes as the
difference of the two evaluations from E⊕E to k is
onto. Indeed V takes x to zero. Also P(M), P(R)
and O_R(M,P(R)) are proper. For the last test use
Mᵛ, O_R(M,M) and O_R(M,J) in the fibre formula.
Here proper sources and targets have finite-dimensional
Hom in each degree and no maps sufficiently far to
the left, by the same free approximations as in §2.

Set

    C=A₂⊗R,             N=T⊠M,             B′=π⊠P.

We have

    [N,N]=E,              [N,B′N]=[T,πT]⊗ₖ W,
    I_C(N,N)=0,            I_{B′}(N)=0.                                (8)

The first zero is from M, the second from (6). Both
Nᵛ and O_C(N,B′C) are proper by §§2–3.

Let d=2a+1. In (5) the top line k·c has degree d,
and everything else is in degrees ≤a. Indeed the top
of E' is a line in degree a and the other degrees are
strictly negative. Since W stops at a, the only
classes of [N,B′N] in degrees ≥d are

    z=c⊠g                       in degree d,
    zx,   B′(x)z                in degree d+a.

They are independent in the last degree by (7), up
to signs. This is why arbitrary negative degrees in
E do no harm.

Take the triangular algebra Γ with both diagonal
blocks C and lower entry (B′C)[h] for h large enough
for connectivity. Write J₁ for induction at the
source and J₂ for induction at the target. Set

    Y=J₁ N,              Z=J₂(N[h+1−d]).

Both are proper. Indeed the incoming tensor at Y
is (B′N)[h]. Adjunction gives

    [Y,Z]=0,       [Z,Y]^{i+1}=[N,B′N]^{d+i},
    [Y,Y]=[Z,Z]=E.

Use z to form a triangle Y→K→Z→Y[1]. Then

    [K,K]^{>0}=0,         I_Γ(K,K)=0,           K and Kᵛ proper.         (9)

To see the first assertion, the self-map complex of
this cone is the fibre of a comparison whose
map on cohomology, up to a sign in one column, is

    [Z,Z]ⁱ ⊕ [Y,Y]ⁱ → [Z,Y]^{i+1},        (p,q) ↦ z p − q z.

Indeed the upper triangular maps on the two summands
form a subcomplex with acyclic quotient O(Y,Z).
The differential on diagonal entries has off-diagonal
part the graded commutator with z. Absorb its sign
in one column. The comparison is onto at zero and
invertible in all positive degrees. This is exactly
the two-column calculation of (7).

For I on a pair induced from blocks i,j use

    I_Γ(J_i U',J_j V') =
            O_C(U',e_i Γ e_j) ⊗_C V'.

This follows by adjunction and evaluation at the
second block. All four terms vanish by (8) and the
missing entry in Γ. Exactness in each variable gives
the assertion for K. Testing each induction against
Γ uses only the two proper dual tests of (8), up to
shifts. Finally K≠0 by its restriction to the source.

## 4. Returning to ordinary modules

Here is a general observation. For any proper connective
algebra Γ and any K with K,Kᵛ proper, suppose that

    Q_Γ(K,K) is nonzero, proper and connective.                        (10)

This holds by (9), since then Q_Γ(K,K)=O_Γ(K,K) and
the identity survives. We first get an ordinary
module and then a simple on a further algebra.

**Directly for ARC.** The [ordinary realization on
the left](2026-12-24-125944-keeping-the-whole-category-of-infinite-grade-in-an-ordinary-realization.md#1-ordinary-realization)
preserves (10) and properness of the module and its
dual. To verify the additional assertion for a single
step, first inflate X over a proper dg algebra D₀ to
(X,0) over the triangular algebra with lower entry
D D₀ and diagonal D₀,k. Induction at the old block
maps to (X,0) with fibre induced at k from

    D D₀ ⊗_{D₀} X ≃ D(Xᵛ).

This is proper by hypothesis, so the fibre is perfect.
On old inductions O and I are the original O and I
by the block adjunction, compatibly with evaluation.
Their regular duals are proper by the same formula.
The cone Q vanishes on perfect objects in either
argument, by evaluation first on the regular module
and then on its thick closure. Thus Q is unchanged
on passing to (X,0). For the remaining Morita step,
properness and properness of the dual are invariant
since the perfect generators belong to each other's
thick closures. Evaluation is invariant too. Indeed
for a perfect generator P₀ of the old category the
comparison is induced by

    O(X,P₀) ⊗_{End(P₀)ᵒᵖ} O(P₀,Y) → O(X,Y)

with derived endomorphisms and composition actions.
Writing Y as the evaluation of O(P₀,Y) against P₀,
and using O(X,P₀)=Xᵛ⊗P₀ by perfection, gives exactly
the old evaluation arrow. This proves the assertion.

Over the resulting ordinary algebra take a sufficiently
high syzygy of the image. More explicitly first shift
to put the top cohomology at zero. Repeatedly take the
fibre of a finite free module mapping onto degree zero,
using generators there. The fibre stays connective.
Its bottom degree increases by at least one until it
is an ordinary module. A nonnegative upper bound b on
regular Ext can be replaced by max(b−1,0). This follows from
the two long exact sequences. Its Q on itself stays
unchanged since the free module is perfect and a
simultaneous shift cancels. Thus the final module has
zero positive regular Ext, and its I has no positive
cohomology. Its positive self-Ext agrees with the
positive cohomology of Q and is zero. Nonzero Q excludes projectivity.

**For a simple of infinite grade.** Write A for the
ordinary algebra and Z for the module just obtained.
Put Λ=End_A(A⊕Z)ᵒᵖ and let e select A. Then

    cone(Λe ⊗_A eΛ → Λ)

is proper and nonzero. Its three corners involving
e are zero. The remaining corner is Q_A(Z,Z), by
the two positive Ext vanishings. Moreover this cone has
zero regular dual. Right action identifies Λ with
RHom_A(eΛ,eΛ) as left Λ-modules, again by those
vanishings. Thus the dual computes maps from the
e-restriction of the cone, which is zero. Apply
[the transfer from any nonzero proper complex of
infinite grade](2026-12-24-112254-any-nonzero-complex-of-infinite-grade-gives-an-ordinary-injective-simple.md)
to get the asserted injective simple over a further
ordinary algebra.

### One direction alone for ARC

The first conclusion of this section only needs Q
nonzero and connective. Properness of Q in (10)
enters at the subsequent corner. As a consequence for
ARC alone the vanishing I_R(M,M)=0 in (2) can be
weakened to

    top I_R(M,M) ≤ p=−2a−3.

Here top is the highest degree of nonzero cohomology,
with −∞ allowed. Indeed the triangle of §2 after the
two tests has first term O_A(U,S) of top a+1 and
last term I_R(M,M). Thus I_A(U,U) has top at most
a+1. The cone on the tensor square of the first
arrow has top at most p+a+1, by replacing the
factors one at a time. This cone is I_π(T). Also

    I_P(M) → I_R(M,M) ⊕ O_R(M,M) → k

is a fibre sequence by the definition of P applied
at R, testing out of M and tensoring with M. Thus
I_P(M) has top at most a. Consequently the two
diagonal I terms of the triangle in §3 have top
at most 2(a+1)+p. Before the shifts I_{B′}(N)
has top at most p+2a+1. For I_Γ(Z,Y) this decreases
by d−1 because of the relative shift in §3. All
terms have strictly negative top, including after
passing to I_Γ(K,K) by the triangle in each variable.
So Q is connective and retains the identity.
All properness checks for K and Kᵛ still apply.

In §1, equation (4) uses only the returning counit.
Increasing r moves the top of Mᵛ arbitrarily far
down, with the top of M fixed. Hence the weakened
condition follows at once from addition of upper
bounds over R, without ever testing [X,X_i].

## 5. An application valid over every field

Here are the precise inputs used from the other thread.

* Start with [one extension of a section](2026-12-16-124226-one-extension-of-a-section-compares-pullback-and-composition-in-both-orders.md)
  on the projective line. For the weights of lengths i,j
  the common mapping complex has cohomology in degrees
  0,1 at equality and is acyclic at inequality. Pinning
  the comparison gives just degree zero at equality and
  degree two at inequality, each listed group a line.
  The successor multiplies the two coordinates of a graph
  by the two homogeneous coordinates on the projective line.
* Use only [the product without the last relation
  and its transport](2026-12-16-124815-a-join-and-a-finite-arc-module-from-the-projective-line.md#1-a-product-without-the-last-relation),
  §§1–2, with weights Y_i. In each of the two faces
  one factor is pinned. At inequality the other factor
  gives zero, and the common restriction also gives
  zero. At equality the two restrictions to the common
  square hit the two degree-one classes separately and
  miss their product. Hence the self-maps are k in
  degrees 0 and 3. The two chart equivalences assemble
  as in §2 there, taking Y_i to Y_{i+1}.
* Use [the finite ambient adjunction](2026-12-16-124815-a-join-and-a-finite-arc-module-from-the-projective-line.md#5-a-finite-ambient-adjunction)
  on this product itself. In detail the vertex tests
  after transport in either direction are still finite
  cones of vertex tests, by the two twists of the line,
  the Euler sequences and the fibre formula for the
  extended section. This argument in §5 there takes
  place on the underlying product. Thus the two separate
  lifts required by [the two-arrow theorem](2026-12-08-204451-two-separate-lifts-and-the-kronecker-diagonal-give-a-finite-successor.md)
  are available already here. Use parallel arrows of
  degrees 0 and **6**, an allowed even degree in that
  theorem. Take X_i to be Y_i times the mark (1,0) on
  the two arrows. This gives the functor and the
  returning counit in (1).

The last mark has self-maps in degrees 0 and −5.
Therefore [X_i,X_i] has four lines, in degrees

    −5, −2, 0, 3.

All maps between different indices vanish. A scalar
root of the product and either vertex of the auxiliary
read a line. The ambient algebra is finite directed,
so proper objects are perfect by the finite directed
bar resolution. Shift vertex projectives successively
along the order to put all morphisms in nonpositive
degrees and transport the objects, the tensor test
and the adjunction. Thus §1 applies with a=3. In
§3 the line used has degree 7. The two columns compare
in degree 10 before shifting.

This route leaves both the first join and the finite
lift in the input. The new step after the lift is the
same operation as for the ordinary moving brick. In
particular there is no need to carry a construction
changing the sign of the degree-three class through
the equivalence of the charts.
