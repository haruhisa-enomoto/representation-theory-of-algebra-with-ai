# The last comparison from one marked sphere over any field

Date: 2026-12-25T13:15:57+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

The [three-copy construction](2026-12-25-131219-three-copies-of-a-circle-and-a-comparison-in-just-two-degrees.md)
has a second proof with a different range of inputs. It
applies over any field, without any prescribed action of
an automorphism, any graded cover or any lift of a
self-extension. We give the proof on resolutions, including
the extra class of negative degree that accounts for
the difference from the periodic construction.

## 1. Statement

Use finite left modules over finite-dimensional k-algebras.
For modules U,V over R write

    O(U,V)=RHom_R(U,V),          I(U,V)=O(U,R) ⊗ᴸ_R V,
    Q(U,V)=cone(I(U,V) → O(U,V)).

We use cochain degrees and call U of regular height ≤h if
Extⁱ_R(U,R)=0 for i>h. A point on U means an idempotent
e with dim eU=1. Write k[−a] for a line in degree a.

**Theorem.** Let M be a module of regular height ≤h, h≥0,
with a point and

    Ext*(M,M)=k·1 ⊕ k·x,   |x|=a≥1,            I(M,M)=0.                (1)

The ordinary algebra Γ and extension Z below give

    Q^*(Z,Z) = k·1 ⊕ k[a],        with square-zero second summand.

Put d=2a+1 and b=1+max(2h,h+a). Then Ω^n Z violates ARC for

    n ≥ h+max(b,d+1).

A target J with Ext*(M,J)=k in degree zero suffices in place
of the point, by the one-point induction in §5 below.

Here is how to use this statement. One circle (a=1) of
regular height at most one with (1) gives n=4 or 5 respectively
for h=0 or 1. The [graded self-injective examples](2026-12-16-141306-from-a-hochschild-sphere-to-one-polynomial-generator-by-two-twists.md#7-the-single-cubic-and-the-two-forms-of-the-path-differential)
with dual numbers and the [Kronecker examples](2026-12-25-123234-two-syzygies-and-an-elementary-regular-test-for-the-change-of-period.md#two-arrows-with-no-appeal-to-translation-theory)
over a field with an infinite-order unit give such inputs
(both proved/agent). In algebraic extensions of finite fields the
theorem still applies to any given input satisfying (1).
It does not produce such an input from the Kronecker motion
there.

There is also a finite weakening of the last condition in (1).
With the point and the same height and self-Ext hypotheses,
it suffices for the ARC conclusion that

    Hⁱ I(M,M)=0 for i>1−n₀,         n₀=h+max(b,d+1).                    (2)

We make no assertion of the two-line formula under (2) alone.
The finite condition uses the automatic upper bound i≤h.
In the case a=1,h=0 this asks for vanishing in degrees
0,−1,−2, equivalently in Tor degrees 0,1,2 against the
ordinary regular dual.

## 2. How the construction reads the top class

Use [§§1–3 of the three-copy construction](2026-12-25-131219-three-copies-of-a-circle-and-a-comparison-in-just-two-degrees.md#1-join-two-copies-then-remove-the-scalar),
changing the degree of x to a and using Ωᵈ T in place of
Ω³T. Here are all the ingredients. Take X over A the join
of two copies of M, with the two ends mapping identically
into the tensor product after insertion of the other factor.
Its one reduced self-class has degree d. Write X→I₁ for
evaluation at the point on the first end into its injective,
so O(X,I₁)=k. Put

    B=A[X],        C=A[I₁],        L=(X→X),       P=(X→0).

Here A[J] is the coextension by the vector space dual J*
as lower left block, and its modules are maps Y→J⊗ₖ V.
Write r for composition with X→I₁. Let H be the algebra of
arrows of R-modules. With u_N:N→(eR)*⊗ₖ eN the adjoint of
the identity on eN, and eM identified with k, set

    E=(M→0),       Ψ(N)=(N ⊕ (M⊗ₖ eN) → (eR)*⊗ₖ eN)

using (u_N,−u_M⊗1). Use ends A₁=R, A₂=B⊗R and middle
A₀=C⊗H. The functors into the middle are

    F₁(N)=P⊠(N→0),               F₂=r⊠Ψ.

Use external tensors over k. The algebra Γ is the ordinary
triangular algebra of these two functors. Write J_i for
induction at block i. Set

    T=(M,0,0),       V=J₂(L⊠M),        W₁=F₁ M,     W₂=F₂(L⊠M).

Mapping out of T uses the short exact sequence

    0 → J₀ W₁ → J₁ M → T → 0.                                         (3)

The ordinary calculation gives

    O^*(T,T)=O^*(V,V)=Ext*(M,M),               O(V,T)=0,
    O^*(T,V)=(Ext*(M,M) ×ₖ Ext*(M,M))[−d−1].                           (4)

Indeed O(P,rL) retains only the class of degree d, while
O(E,ΨM) gives pairs with equal constants. Thus (3) gives
(4). The class with common constant 1 gives, by dimension
shifting, an ordinary short exact sequence

    0 → V → Z → Ωᵈ T → 0.                                              (5)

On this constant the two actions in degree a in (4) have
respective images (x,x) and (x,0), up to signs. These
statements use no vanishing hypothesis on I.

The regular heights are finite. In detail X has height ≤b
by testing the join against projectives, using the bounds
2h, h+a in the middle and h at the ends. Thus P has
height ≤b, also against rB, and L has height ≤max(b,d+1)
by [the one-point sequence](2026-12-25-130420-two-evaluations-replace-a-bimodule-lift.md#1-remove-the-identity).
It follows that V has height ≤n₀. For T use (3). The first
induction tests M to R. In the middle use

    C⊗H,           P⊠(R→0),            rB⊠ΨR,

giving bounds b+h+1, d+h and b+max(h,a), respectively,
by the arrow calculation. Adding one to these bounds and
subtracting d gives at most n₀. Thus Ωᵈ T and Z have height
at most n₀ as well.

## 3. The part of the comparison carried by projectives

The following rules fix the conventions. On bounded-above
resolutions by finite projectives, O is the Hom complex with
products along each diagonal. I is its subcomplex taking
direct sums, by termwise evaluation and the direct-sum
totalization of the derived tensor. It is an ideal under
composition, since a homogeneous map shifts by a fixed number
of positions. The quotient computes Q. In particular all three
constructions respect cones, and Q ignores bounded complexes
of projectives in either argument. Simultaneous syzygies
preserve Q with products. These facts also follow from
[the calculation with resolutions](2026-12-25-122552-the-divided-difference-on-ordinary-modules-from-two-circles.md).

For a pair induced from vertices i,j of a triangular algebra,
the I term is

    I_Γ(J_i Y,J_j Z) =
       RHom_{A_i}(Y,e_i Γ e_j) ⊗ᴸ_{A_j} Z,                            (6)

where e_i is the block idempotent. Resolve Y,Z and use
adjunction with the two regular columns. In these calculations
O into external products of modules uses tensor resolutions
with finite diagonals. The subsequent tensor for I uses sums,
so tensor factors may be regrouped over the field. We use
upper bounds on cohomology, with the zero complex having
bound −∞. In a short exact resolution U'→U→U'' each I test
from U'' can increase the bound on U' by one. A test into
U'' can only decrease that bound by one.

Write p for an upper bound on I(M,M), allowing p=−∞.
First take p=−∞, or p≤1−n₀ as in (2). By (6) for the join,

    top I(X,X) ≤ 1+max(2p,p+a,p) ≤ 0.                                  (7)

Indeed the induced diagonal tests are two copies of I(M,M)
and its tensor square. Tests from the middle to an end give
I(M,M) tensored with O(M,M). The other cross terms vanish.
In particular I(X,X)=0 for p=−∞. With P and E defined above,

    I_C(P,P)=I_A(X,X),              I_H(E,E)=I_R(M,M).                 (8)

For the first identity use the two projective columns for
(X,0) in (3) of the one-point sequence. The term at the
new sink pairs to zero with (X,0) as second argument.
For the old term induction gives I_A(X,X). Here I₁ is
injective, so induction is exact. The second identity
uses the identical argument for an arrow with zero target.

Apply (6) to (3). The diagonal test on J₁ M has bound p.
The one on J₀ W₁ has bound ≤p by (7),(8). From J₀ W₁
to J₁ M the test is O_C(P,P)⊗I_R(M,M) with bound d+p.
In fact the arrow factor maps E to (R→0), giving the full
regular dual of M before tensor with M. Also V is induced
at the second end. We obtain

    top I_Γ(T,T)≤d+p+1,        top I_Γ(V,V)≤max(b,d+1)+p,
    I_Γ(V,T)=0.                                                        (9)

The possible increase by one on the first line is for
the source J₀ W₁ in (3). Both bounds are ≤1, and both
terms are zero if p=−∞.

The remaining cross term is essential. By (3) and (6),

    I_Γ(T,V)=(U⊗ₖ W)[−1],
    U=O_C(P,rB) ⊗ᴸ_B L,             W=O_H(E,ΨR) ⊗ᴸ_R M.

On applying the one-point sequence to rB and tensoring
with L we get a fibre sequence

    U → I_A(X,X) → k.

In fact the old row of rB is A, with right action by the
old row of B, and the new row is the new projective right
B-module. These rows select X and k from L. The old term
before tensor is O_A(X,A) tensored over A with the old
row of B, which is free on the left over A. The new term
uses O_A(X,I₁)=k. Thus top U≤1 and U=k[−1] if p=−∞.

Similarly mapping to the arrow ΨR before tensoring with
M gives a fibre sequence

    W → I_R(M,M) ⊕ O_R(M,M) → k.

Indeed the first component uses the regular bimodule,
the second uses M⊗eR and the target uses (eR)*⊗eR.
Tensor with M selects eM=k. The map on the second
constant term is an isomorphism. Thus top W≤a and
W=k[−a] for p=−∞. We have proved

    top I_Γ(T,V) ≤ a+2 ≤ d,
    I_Γ(T,V)=k[−a−2]                   if p=−∞.                         (10)

In particular the common constant of (4) survives. Replacing
this cross term by I computed directly on the two images
in the middle would in general give an invalid test, since
F₂ need not preserve projectives.

## 4. Shifting the single line

Put T'=Ωᵈ T. In Q the map T→T'[d] is an isomorphism
because its cone is perfect. By (9), in positive degrees
the diagonal Q groups of T' and V are the ordinary ones
of T and V in (4). By (10),

    Q^{j+1}(T',V) = O^{j+d+1}(T,V)            (j≥0).

The extension (5) has the common constant as its image
under this identification at j=0. Thus the two actions
on it span the target at j=0 and give an isomorphism from
the two end groups for j>0. The only positive comparison
with nonzero groups is the basis (x,x),(x,0) of (4).

Since Q(V,T')=0, exactly the [three long exact sequences](2026-12-25-130420-two-evaluations-replace-a-bimodule-lift.md#4-why-the-extension-has-no-positive-self-ext)
of the ordinary argument, now taken in Q, give Qⁱ(Z,Z)=0
for i>0. This proves the needed assertion under (2).

For p=−∞ the extra cross class in Q(T,V) is in degree
a+1 by (10) and (4). Thus Q(T',V) has one extra line
in degree a+1−d=−a, besides the common constant in degree
one and the two lines in degree a+1. In the two diagonal
groups Q(T',T'), Q(V,V) there is just one identity and
one class of degree a each. The map b↦b z for z the class
of (5) is injective in all degrees by the comparison,
so Q^*(Z,V) is the quotient of Q^*(T',V) by those images.
Then mapping Z to (5) shows that Q^*(Z,Z) has the common
identity and the extra cross line in degree −a. More
explicitly the latter comes from

    Z → T' → V[−a] → Z[−a]

by projection and inclusion in (5). Its square vanishes
since V→Z→T' is zero. The shift from an ordinary degree-zero
map to an extension of degree one is already included in
(3). There is no additional shift in (5).

Finally take N=Ω^n Z with n≥n₀. Positive regular Ext
vanishes by dimension shifting. Hence I(N,N) has no
positive degrees, so positive ordinary self-Ext agrees
with Q. The latter vanishes by the preceding computation
and syzygy invariance. The restriction of T' to the second
end is zero, using the resolution of (3). Consequently Z
restricts there to L⊠M. Projection to that end and then
restriction to R takes projectives to projectives, and M
has infinite projective dimension. Otherwise evaluation
would give I(M,M)=O(M,M), impossible even under (2).
This proves the claim, including nonprojectivity.

## 5. The point and the extra line

If J has Ext*(M,J)=k concentrated in degree zero, induction
to R[J] at the old block adds a point. Indeed the duals
of the higher Tor groups for J* against M are zero. Thus
the induced projective resolution resolves the ordinary
induction and the new entry is a line. Restriction of the
new regular module to the old row is R. Adjunction preserves
the height, self-Ext and I(M,M), the last assertion by
(6) on this induced resolution. Hence this replacement
works under either hypothesis.

Under (1), the negative class gives an ordinary algebra with
a scalar simple of infinite grade and polynomial self-Ext on
one generator of degree a+1. This is the [corner argument
for the two twists](2026-12-16-141306-from-a-hochschild-sphere-to-one-polynomial-generator-by-two-twists.md#6-the-polynomial-is-the-connecting-map)
(proved/agent), with the degrees from §4. Here is the argument
for our conventions. Set

    B'=End_Γ(Γ⊕N)ᵒᵖ,           f the idempotent of Γ.

The cone D' of multiplication B'f⊗ᴸ_Γ fB'→B' has cohomology
the two lines in degrees 0,−a. Indeed the three corners
involving f are evaluation on a projective. At the fourth
corner the cone computes Q(N,N) because positive Ext from
N to Γ and to N vanishes. Its degree-zero line is the
quotient S=B'/B'fB', and its other line is likewise S as
a left module since f kills it. Moreover

    O_{B'}(S,B') = O_Γ(f S,fB') = 0.

For this adjunction use the isomorphism of the left regular
module with RHom_Γ(fB',fB') by right action, again by the
two positive vanishings. Applying maps into S gives
O_{B'}(D',S)=k in degree zero since fS=0. Truncate to obtain

    S[a] → D' → S → S[a+1].

The map on degree-zero Hom to S from the middle arrow is an
isomorphism. The exact sequence gives zero Ext in degrees
1 through a and shows that composition with the connecting
class advances Ext isomorphically by a+1 from every nonnegative
degree. Thus the Yoneda algebra of S is the polynomial ring
on that class, with ordinary associative multiplication.
