# An explicit formal68-dimensional coefficient in the right orthogonal

Date: 2026-10-10T03:28:56+09:00
Agent: /root/adjoint_construction
Status: proved/agent; not independently audited or owner-checked.
Scope: finite twisted complexes and their actual dg Hom complexes. No QPA
computation and no claim of a GSC counterexample.

## 1. Input and conventions

Work over any field in the formal dg category with exceptional generators
E,F,G, nonidentity morphisms

    A=Hom²(E,F)=k⁵, B₁=Hom²(F,G)=k⁷, C=Hom²(E,G)=k³¹,

and every product of two nonidentity morphisms zero. All these spaces have
zero differential. The category considered below is its perfect hull B.
In particular the source dg algebra has dimension46, not49.

Shifts are cohomological: Hⁱ(X[s])=Hⁱ⁺ˢ(X). A cell map represented by an
original degree-two arrow from T[p] to T'[q] has degree2+p−q.
Choose bases

    a₀,a₁,...,a₄ of A; b₀,b₁,...,b₆ of B₁; c₁,...,c₃₁ of C.

The constructing input from the root note
[the six-cell construction](2026-10-10-031320-six-cell-zero-class-object-and-right-orthogonal.md) is

    Y=(E⊕F[1]⊕G[2], d=a₀+b₀),
    M=Cone(E[−2]⁴ --(a₁,...,a₄)--> F).

Thus M has cells E[−1]⁴,F and the four indicated differential entries.
The input establishes RHom(Y,M)=0 and

    RHom(M,M) ≃ k⊕k⁴[−1],

with square-zero radical. This note constructs a second independent compact
direction in Y's right orthogonal. It does not assert that the resulting
pair generates the entire orthogonal.

## 2. The second object and its differential

Define N with cells

    N = E[−2]³⁰ ⊕ E[−1]³¹ ⊕ F[−1]⁶ ⊕ G.

Label the thirty E[−2] cells Eᵢⱼ for 0≤i≤4, 1≤j≤6; label the
E[−1] cells E'ₜ for 1≤t≤31, and the F[−1] cells Fⱼ.
The only differential entries are

    Eᵢⱼ → Fⱼ : aᵢ,
    Fⱼ → G   : bⱼ,
    E'ₜ → G  : cₜ.

Every entry has degree one. All products of two entries vanish in the
original dg category, so d²=0 without adding a homotopy. Its class is

    [N]=30[E]−31[E]−6[F]+[G]=−[E]−6[F]+[G].

To calculate Hom between these twisted complexes, split the underlying
graded Hom space as U⊕R. Here U consists of same-vertex scalar matrices,
and R consists of original radical-arrow matrices. Then

    δ(h)=d_target h−(−1)^|h| h d_source,
    δ(R)=0, δ(U)⊆R, R·R=0.

This is an actual dg Hom calculation. All ranks below are obtained from
the displayed basis-coordinate maps, and are independent of the field.

## 3. N belongs to Y's right orthogonal

The only scalar groups in Hom(Y,N) are

    dim U¹=31, dim U²=37;

the radical groups are

    dim R²=31, dim R³=37.

The differential U¹→R² is the isomorphism furnished by the independent
cₜ. For U²→R³, the b₁,...,b₆ coefficients first determine the six
F-cell scalar coordinates; the b₀ coefficient determines the G-cell
coordinate. The remaining thirty aᵢ coefficients determine all thirty
E-cell coordinates. Hence this differential too is an isomorphism.
Consequently

    RHom(Y,N)=0.

Both M and N are nonzero, since their displayed classes are nonzero.
Their classes (−4,1,0) and (−1,−6,1) are linearly independent.

## 4. The four Hom spaces

### The endomorphisms of N

The complete scalar and radical dimensions are

    degree       −1       0       1       2
    U           930    1898     930       0
    R             0     930    1903     930.

Here U⁰ has dimension31²+30²+6²+1=1898. The map U⁻¹→R⁰ is an
isomorphism: it is postcomposition of E[−2]→E[−1] scalar matrices
with the row (c₁,...,c₃₁). The map U¹→R² is also an isomorphism:
postcomposition with the five aᵢ blocks identifies the thirty E[−2]
coordinates with all five arrow coordinates at each of the six F cells.

For U⁰→R¹, the cₜ components force the E[−1] matrix to be the scalar
on G. The b₁,...,b₆ components force the F matrix to be that same scalar.
Finally the five aᵢ blocks force the E[−2] matrix to be that scalar.
The kernel is therefore precisely k·1_N; the rank is1897. The cokernel
has dimension6 and is represented by the six b₀ maps Fⱼ→G. Thus

    H*RHom(N,N)=k·1_N ⊕ k⁶[−1].

### From M to N

The only groups are

    dim U⁰=124, dim U¹=126, dim R¹=124, dim R²=127.

The differential U⁰→R¹ is an isomorphism by the cₜ basis. In U¹,
write the E[−1]⁴→E[−2]³⁰ matrix in five blocks Pᵢ and the map
F→F[−1]⁶ as Q. The b₁,...,b₆ components of its differential force
Q=0 if the differential vanishes; the five aᵢ blocks then force all
Pᵢ=0. Thus U¹→R² is injective, and its cokernel is the b₀ map from
M's F cell to N's G cell. Therefore

    RHom(M,N) ≃ k[−2].

### From N to M

The only groups are

    dim U⁻¹=126, dim U⁰=124, dim R⁰=150, dim R¹=155.

In U⁻¹, the a₀ components on the E₀ⱼ cells force the six F-cell
coordinates to vanish; the a₁,...,a₄ components then force the other
120 scalar coordinates to vanish. Thus U⁻¹→R⁰ is injective. Its
24-dimensional cokernel is represented by the a₀ maps Eᵢⱼ→F for
1≤i≤4. The map U⁰→R¹ is injective through the four independent
a₁,...,a₄ arrows. Its31-dimensional cokernel is represented by the
a₀ maps E'ₜ→F. Hence

    RHom(N,M) ≃ k²⁴ ⊕ k³¹[−1].

### From M to M

For completeness, the four radical representatives of H¹End(M) are
the a₀ maps from its four E[−1] cells to F. Together with the identity
they give the input algebra k⊕k⁴[−1].

## 5. Strict formality and the resulting coefficient

Every nonidentity cohomology class in the preceding calculations has a
representative consisting solely of original radical-arrow entries.
Products of any two such representatives are therefore strictly zero.
Their span, together with 1_M and 1_N, is a zero-differential sub-dg-algebra
of End(M⊕N), and its inclusion is an isomorphism on cohomology. This
proves formality by an actual dg algebra quasi-isomorphism; no assertion
about uncomputed higher operations is needed.

The formal coefficient has two vertices M,N and square-zero radical:

    M→M : 4 arrows in degree1;
    N→N : 6 arrows in degree1;
    M→N : 1 arrow in degree2;
    N→M : 24 arrows in degree0 and31 arrows in degree1.

Its total dimension is

    2+4+6+1+24+31=68.

The Euler matrix in the ordered basis M,N is

    [[−3,1],[−7,−5]],

of determinant22, with quadratic form −3x²−6xy−5y². These are
checks on the actual construction, not substitutes for it.

This is a fully faithful compact embedding

    Perf(coefficient68) ≃ thick(M,N) ⊆ Y^⊥ ⊆ B.

The result supplies two-way, nonsemisimple coupling inside Y's orthogonal.
It does not establish an admissible inclusion, a Serre-stable subcategory,
a return with a finite regular side, or generation of Y^⊥. The separate
nonsplit-return note uses M and a mutation of Y to construct an actual
compact adjunction on the smooth ambient category B.

## Canonical implications

The explicit formal68-dimensional coefficient supplies a coupled compact
subcategory of Y’s right orthogonal. It is not asserted to generate the
whole orthogonal or to be admissible. Its actual maps are available for
a new coupled transient in the nonsplit-return construction.
