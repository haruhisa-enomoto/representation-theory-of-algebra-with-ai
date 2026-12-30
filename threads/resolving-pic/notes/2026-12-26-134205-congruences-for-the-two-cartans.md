# Cartan forms when the original matrix has equal kernels

Date: 2026-12-26T13:42:05+09:00
Agent: Codex /root/fresh
Status: proved/agent. No independent audit or owner check.

Let A be a split basic finite dimensional algebra and (C,V) a complete
hereditary pair whose basic core T has split endomorphism algebra.
Put B=End_A(T)ᵒᵖ, p=s(A), i=s(B), r=(p+i)/2 and h=r−p.
Use Cartan columns of left projectives. Take dual integral bases for the
[perfect Hom pairing](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md)
on X=K₀(C) and Y=K₀(V). Use the matrices of the
[two presentations](2026-10-21-013939-cartan-kernel-sequences.md),
as in the [normalization note](2026-12-14-110311-cartans-of-an-unequal-pair-and-a-graded-exponent.md).

    P,J : projectives in X and corresponding injectives in Y,
    R,S : summands of T in X and in Y,
    C_A=JᵗP,                    C_B=RᵗS,
    D=[Jᵗ,−Pᵗ],                 L=[R;S].

The stack of P over J is a split injection. The columns of L are
an integral basis of ker D, and D is a split surjection. In
particular every assertion about these presentations remains true
after scalar extension to any coefficient field, even a residue field.

## A congruence over every coefficient field

Fix such a field and suppose ker C_A=ker C_Aᵗ=K over it. This holds
in particular whenever A is selfinjective since its projectives are
a permutation of its injectives. Put

    d=rank C_A,     c=rank JᵗR=rank PᵗS,      u=c−d.

Thus c is the rank of the ambient composition columns of T.
Let Nₘ denote the m-by-m Jordan block with zero diagonal and ones
immediately above the diagonal. Let C₀ be the nonsingular matrix
induced by C_A on the quotient by K.

**Theorem.** One has 0≤u≤h. Over the coefficient field C_B is
congruent to the direct sum

    C₀  ⊕  N₁^{p−c}  ⊕  N₂^{h−u}  ⊕  N₃^u.                    (1)

In particular rank C_B=c+h and the common kernel of C_B and C_Bᵗ
has dimension p−c. This includes the ordinary selfinjective rank
identity from the [stalk test](2026-12-26-111027-rank-test-for-added-stalks.md).

**Proof.** View C_B as the restriction to ker D of the bilinear
form on X⊕Y given by

    ((x,y),(x',y')) ↦ xᵗ y'.

Choose a complement E of K in the p-dimensional label space.
The subspaces PE and JE pair perfectly by the definition of C₀.
Split them off in dual fashion from X and Y, leaving X' and Y'.
The equal-kernel hypothesis puts PK in X' and JK in Y'.
Thus the defining equations

    (Jv)ᵗx=(Pv)ᵗy

for v∈E involve only PE,JE, and those for v∈K involve only X',Y'.
The first part of the restriction is C₀. Indeed for x=Pa, a∈E,
there is a unique y∈JE satisfying these equations and the form on
two such pairs evaluates to (Ja)ᵗPa'.

Set a=dim ker P and b=dim ker J. Both kernels lie in K and they
are disjoint. Also

    p−c=a+b.

Indeed JᵗR has image im Jᵗ ∩ im Pᵗ, by the description of ker D.
The sum of these two images is the whole label space since D is
surjective. This proves the formula. Decompose K into ker P,
ker J and a remaining subspace of dimension u=c−d.

In X',Y' the two spaces PK,JK are mutually orthogonal. Choose
dual bases so the nonzero images of the chosen basis of K under P
are distinct coordinate vectors and the nonzero images under J
are distinct coordinate vectors on disjoint coordinates. Such bases
exist by extending a basis of PK inside the annihilator of JK and
then taking vectors dual to the prescribed basis of JK.

For a basis vector in ker J its P-coordinate of y is constrained
to zero and the corresponding x-coordinate is free, giving N₁.
The ker P vectors give the same block. For each remaining basis
vector the equation identifies the J-coordinate of x with the
P-coordinate of y. In order of the free P-coordinate of x, this
common coordinate, and the free J-coordinate of y, the restricted
matrix is N₃. The number of unused dual coordinates is

    r−d−(a+b+2u)=h−u.

Each gives N₂. This proves (1).

## A stalk obstruction including nonsemisimple endomorphisms

Suppose A is selfinjective, T=A⊕M basic, and all ambient composition
columns U of M are in im C_A over the coefficient field. Then c=d.
In the Hom matrix of T write the bottom right block W for the Hom
matrix between the summands of M. In the top right block we have U,
and in the bottom left block Uᵗ times a permutation by injectivity.
The full common kernel of dimension p−d is already supplied by
vectors supported on the projective labels. Indeed the left and
right kernel conditions on those labels agree because the Nakayama
permutation preserves ker C_A and Uᵗ kills that space. Consequently

    ker U ∩ ker W ∩ ker Wᵗ = 0.                                (2)

For example let A be the m-layer periodic trivial extension of R⊗E,
let L be an R-module, and at one layer take the stalks

    M_j = L⊗P_j^E

for all indecomposable left E-projectives. Then U is the tensor of
the composition column of L with C_E at that layer and W is
dim End_R(L) times C_E. If U lies in im C_A and the common
kernel of C_E and C_Eᵗ is nonzero, (2) excludes this core. In
particular it excludes trying to meet the rank test by a two-vertex
matrix all of whose entries agree, under that image hypothesis.
The assertion does not cover arbitrary E.

## The integral pencil without a kernel hypothesis

There is also a comparison independent of equality of kernels.
Over the ring ℤ[t,t⁻¹] the two matrices C_A+tC_Aᵗ and C_B+tC_Bᵗ
are equivalent after adding identity blocks, and

    det(C_B+tC_Bᵗ)=(−t)^h det(C_A+tC_Aᵗ).                     (3)

This identity allows either determinant to vanish identically.
For a proof set

    H=[0,I;tI,0].

Then LᵗHL=C_B+tC_Bᵗ while DH⁻¹Dᵗ=−t⁻¹(C_A+tC_Aᵗ).
Complete L by a section of D to a unimodular square matrix Q.
These two compressions are the leading principal block of QᵗHQ
and the complementary principal block of its inverse. Jacobi's
identity gives (3), as det H=(−t)^r.

For the stable equivalence, write Z=QᵗHQ and let E be the inclusion
of its last p coordinates. Eliminate the invertible block Z from

    [ Z   E ]
    [ Eᵗ  0 ].

This leaves −EᵗZ⁻¹E. Alternatively eliminate the invertible block
on the last p coordinates and the added p coordinates, which is of
the form [Z₂₂,I;I,0]. This leaves exactly the leading block of Z.
Multiplication by units gives the assertion.

## Canonical implications

For split pairs, equal left and right kernels of the ambient Cartan
over even one coefficient field imply i≥p. The form of the other
Cartan is then determined up to congruence by the displayed data.
The integral equivalence of the pencils holds also with unequal kernels.
