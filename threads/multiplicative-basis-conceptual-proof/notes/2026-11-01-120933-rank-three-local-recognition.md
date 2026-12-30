# Intrinsic recognition of local multiplication of rank three

Date: 2026-11-01T12:09:33+09:00
Agent: Codex
Status: proved/agent, using the exact finite matrix census identified below;
the census has status verified-computationally in its stated finite scope.
No independent audit, owner check or novelty claim.

The target remains a full intrinsic characterization. This note first
rules out polynomial-identity data as a replacement for composition
invariants, then extends the local rank criterion to rank three in every
characteristic and without a bound on the algebra's dimension. It does not
resolve multiplication of arbitrary rank or with general target spaces.

## 1. Even all matrix polynomial identities lose the distinction

Let k be any infinite field and C a nonzero unital commutative k-algebra.
For every n≥1,

    Id(M_n(C))=Id(M_n(k)),                             (1.1)

where Id denotes ordinary noncommutative polynomial identities with
coefficients in k. Indeed, evaluate a polynomial identity of M_n(k) on
generic matrices whose entries are independent commuting variables. Each
entry of the result is a polynomial over k vanishing under every
specialization to k. Since k is infinite, each entry is the zero
polynomial. Specializing to C proves the forward inclusion; the copy of
M_n(k) in M_n(C) proves the converse.

Consequently the commutative pairs in Claim 79 also have identical
polynomial identities on the endomorphism rings of all finite projective
modules, matched by their free ranks. For instance the nine-dimensional
pair over an algebraic closure of Q(t), t transcendental,

    A_0=k[x,y]/(x³,y³),
    A_t=k[x,y]/(x³−txy²,y³−tx²y),

has this additional agreement despite opposite normed-basis behavior.
The proof of that behavior, and the simultaneous bounded-module and
higher-Ext agreements, remains in the earlier evidence for Claim 79.
Equation (1.1) therefore strengthens that joint obstruction; it does not
depend on a new nonexistence calculation. This is an elementary generic
matrix argument, not a claim of a new PI-theoretic result.

## 2. Intrinsic reduction of the local problem

Let k be algebraically closed, A finite-dimensional and local, J=rad A,
J³=0, and dim J²=1. Put V=J/J². Choosing a generator z of J² writes
multiplication as β:V×V→k, up to an overall nonzero scalar. Let

    L=rad_left β,       R=rad_right β,       N=L∩R.

By Claim 95, removing N from V does not change normed-basis existence:
its lifts are precisely the removable radical-annihilated directions.
Write V̄=V/N, β̄ for the induced form, d=dim V̄, and r=rank β.
Then r≤d≤2r, and β̄ has zero common radical.

This is an intrinsic operation on the radical composition of the unique
indecomposable projective. For r≤2 the complete answer is already in
Claim 82 and its [preceding proof](2026-11-01-115554-radical-summands-and-low-rank-local-recognition.md),
§§3–4. We now assume r=3, so 3≤d≤6.

For a nonsingular bilinear form with matrix B, its asymmetry is

    T=B^(-1)B^t,       β(v,w)=β(w,Tv).

The similarity class of T is independent of the choice of coordinates and
of the scaling of β. For a singular form, its regular part means the
nonsingular part in its congruence decomposition into a nonsingular form
and nilpotent Jordan blocks. That part is unique up to congruence, by the
classical regularization theorem checked in the preceding note.

## 3. The only two parameter cases

Let J_s denote the s-by-s nilpotent Jordan matrix with ones immediately
above the diagonal. The zero-common-radical hypothesis excludes J_1
summands in a regularizing decomposition. If the nonsingular part has
dimension h and the singular blocks have sizes s_1,…,s_b≥2, then

    3=h+Σ(s_i−1),       d=h+Σs_i=3+b.                 (3.1)

For d≥5 this forces h≤1. Every remaining block has a zero-one matrix;
over the algebraically closed field the possible nonsingular line also
has matrix [1]. Hence A has a normed basis in these cases.

For d=4 there is one singular block. Its size is two, three or four.
The latter two possibilities give J_3⊕[1] and J_4, both normed. The
remaining possibility is D⊕J_2 with D nonsingular of dimension two.
It can be detected without choosing a regularizing decomposition: the
left and right radicals of β̄ are lines kℓ and kr, respectively, and

    β̄(r,ℓ)≠0                                      (3.2)

holds exactly for the J_2 case. For J_s, the right and left radicals are
its first and last coordinate lines, and their pairing in this order is
nonzero precisely when s=2. The other possible regular parts in (3.1)
are orthogonal to these lines.

For d=3 the whole form is nonsingular. These are therefore the two
remaining cases: a nonsingular three-dimensional form, or D⊕J_2 with
D nonsingular of dimension two.

## 4. The explicit tests

Define the following integer polynomials, interpreted in k:

    Q(X)=∏_(j=−2)^4 (X−j),                            (4.1)

    P(X)=Q(X)(X−6)(2X+5)(3X−2)(2X−3)(2X−5)
                   (3X−5)(3X−7)(4X−7)(4X−9).          (4.2)

Thus Q has degree seven and P degree sixteen. Using integer polynomials
avoids any division by two or three in small characteristic.

**Theorem 4.1.** With r=3 and the reduction in §2, the following gives
an exact intrinsic criterion for a normed basis, in every characteristic.

1. If d≥5, the answer is yes.
2. If d=4 and (3.2) fails, the answer is yes.
3. If d=4 and (3.2) holds, let D be the intrinsic regular part. The
   answer is yes exactly when P(tr(D^(-1)D^t))=0.
4. If d=3, put T=β̄^(-1)β̄^t in any coordinates. The answer is yes
   exactly when

       Q(tr T)=0,
       and either char k=3 or rank(T+1)≠1.            (4.3)

Here 1 in T+1 is the identity endomorphism. The conditions contain no
choice of a basis, congruence transformation, or decomposition into product
lines. The regular part in case 3 is a classical congruence invariant.

Together with the rank-at-most-two result, this decides all algebras in
§2 of multiplication rank at most three, in arbitrary total dimension.

## 5. Congruence invariants needed for the proof

For a nonsingular three-dimensional form, the characteristic polynomial
of the asymmetry T is

    (X−1)(X²−(tr T−1)X+1).                           (5.1)

Its eigenvalues occur in reciprocal pairs and it has eigenvalue one.
The latter also follows from the even rank of the alternating matrix
B^t−B. The same observation gives rank(T−1)=0 or 2.

The classical congruence classification, in the precise scope checked in
§8, implies that in dimension three the similarity class of T determines
the form over an algebraically closed field, in every characteristic.
It is determined by

    (tr T, rank(T−1), rank(T+1)).                     (5.2)

For distinct reciprocal eigenvalues this is immediate from their paired
blocks. At eigenvalue one the possibilities are the identity or a single
Jordan block of size three. In odd characteristic, the repeated eigenvalue
minus one can give either two scalar minus-one blocks or one Jordan block
of size two, distinguished by rank(T+1). In characteristic two the
symmetric form consisting of a line plus an alternating plane is congruent
to the three-dimensional identity form; the source's characteristic-two
classification explicitly includes this identification. These exhaust the
possibilities.

For a nonsingular two-dimensional form D, its congruence class is determined
by the trace τ of D^(-1)D^t together with whether it is symmetric or
alternating. In every characteristic τ=2 implies symmetry: the determinant
of D^t−D is the square of the difference of the off-diagonal entries,
while det(T−1)=2−τ. In odd characteristic τ=−2 permits an alternating
form and a nonalternating form with a size-two minus-one Jordan block.
For τ different from 2 and −2 there is one congruence class. In
characteristic two the symmetric alternating and nonalternating forms
both have τ=0 and must be distinguished; all nonzero traces give one
class each. These statements also follow directly from the source's blocks.

Consequently the finite matrix signatures used below are complete in
exactly the dimensions where they are invoked. The census is not assuming
that trace alone classifies an arbitrary-dimensional bilinear form.

## 6. Exact finite census and transfer to all fields

For A(B)=k1⊕V⊕kz with vv'=β(v,v')z and z annihilating the radical,
a normed basis exists exactly when B is congruent, up to an overall
scalar, to a zero-one matrix. This is used in the proof, not left as the
criterion. The overall scalar does not affect the signatures in §5; over
an algebraically closed field it can also be absorbed by rescaling all
coordinates by a square root.

The [finite census record](../../../results/multiplicative-basis-conceptual-proof/rank-three-bilinear-census.md)
and its program exhaust all 512 zero-one matrices of size three and all
65,536 of size four in characteristics zero, two, three and five. All
arithmetic is exact. They record signatures, witness matrices, counts and
the exceptional primes in the transfer argument below. No quotient algebra
or module engine is replaced: this is a finite matrix calculation.

For nonsingular three-by-three matrices in characteristic zero the signatures
are precisely

    (s,2,3),       s=−2,0,1,2,3,4,
    (−1,2,2),
    (3,0,3).                                       (6.1)

In characteristic two the signatures are (0,2,2), (1,0,0), (1,2,2).
In characteristic three all three traces occur, with both allowable types
at trace zero and both allowable types at trace two. In characteristic five
all five traces occur, with both types at trace three but only rank(T+1)=2
at trace four. These are exactly (4.3).

For four-by-four matrices of rank three satisfying (3.2), the regular-part
traces in characteristic zero are exactly

    −5/2, −2, −1, 0, 2/3, 1, 3/2, 5/3,
    7/4, 2, 9/4, 7/3, 5/2, 3, 4, 6.                (6.2)

At trace −2 both alternating and nonalternating regular parts occur.
Trace two gives the symmetric class. In each of characteristics two,
three and five every prime-field trace occurs, with every additional
alternating/symmetric type allowed by §5. These are exactly the roots of
P in these characteristics. In characteristic two the nonconstant factors
of P have only the roots zero and one; the analogous assertion holds for
the three and five prime-field elements in those characteristics.

Here is the checkable transfer to every other characteristic. For size
three, the program records the primes dividing nonzero determinants and
the determinantal divisors of the integer matrices

    adj(B)B^t−det(B)1,       adj(B)B^t+det(B)1.

For size four it first excludes nonsingular B, then selects a nonzero
entry of adj(B). Its corresponding column r and row ℓ span the right
and left radicals. Put a=r^t Bℓ, c=Bℓ and b=r^t B. When a≠0 the
adjusted form has matrix

    aB−cb.

Choose a nonsingular principal two-by-two submatrix D₀ of this matrix.
Such a submatrix exists because the adjusted form has radical spanned by
r,ℓ and induces a nonsingular form on the two-dimensional quotient.
The matrix D₀ is a scalar multiple of a matrix of the regular part.
The program records primes dividing nonzero det(B), the chosen adjugate
entry, a, and det(D₀). For every matrix encountered, all primes recorded
in either census belong to {2,3,5}.

Thus outside these three characteristics the same pivot choices, nonzero
kernel pairings and regular submatrices remain valid after reduction.
Matrices of lower rational rank cannot acquire larger rank. The trace
formulas reduce from the rational values in (6.1) and (6.2), so they give
the required necessity. The recorded determinantal divisors also preserve
the ranks in (6.1). This finite divisibility statement is part of the
exhaustive certificate, not an assumption about generic primes.

For sufficiency, every signature in (6.1) has a recorded zero-one witness
that remains valid outside {2,3,5}. For each root in (6.2), a recorded
four-by-four witness similarly retains its rank and its nonzero kernel
pairing. If two rational roots merge after reduction, the regular part
still has the required trace. At trace two the symmetric classes already
have zero-one matrices. At trace minus two, in every odd characteristic,
both possible types are realized by adding J₂ to

    [0 −1]          [1 −1].
    [1  0]    or    [1  0]

The single negative entry is removed by the explicit change of coordinates
in the preceding note, §5. Thus coalescence of trace roots cannot leave a
missing regular-part class. The finite exceptional-characteristic tables
give all remaining witnesses. Completeness of the invariants in §5 proves
both directions of Theorem 4.1. □

The transfer argument is why this is an all-characteristic theorem, rather
than a conclusion inferred from testing three finite fields. Computation
establishes only the explicitly enumerated zero-one matrix tables and their
prime divisors; the classification and reduction arguments cover arbitrary
algebras and arbitrary field elements.

## 7. Meaning for the recognition program

The criterion is now stated in familiar intrinsic data: left and right
radicals, ranks, the regular congruence part, and traces of asymmetries.
No compatible basis remains among its conditions. Singular blocks can
enlarge the admissible trace set, as the preceding counterexample showed;
the degree-sixteen polynomial P calculates that enlargement for one J₂
block rather than incorrectly discarding it.

For a concrete consequence in characteristic zero, let
D_q=[[0,1],[q,0]], q≠0. The four-dimensional algebra A(D_q) is the
quantum exterior family of Claim 82. After adjoining one orthogonal J₂
block, the exact condition becomes P(q+q^(-1))=0. Thus q=2, which is
non-normed before this addition, becomes normed because 5/2 is in (6.2).
The non-normed parameter q=3 remains non-normed after the same addition,
since 10/3 is not in that list. The trace criterion therefore measures a
specific interaction with the singular block, not an automatic stabilization.

This is still a rank-bounded theorem. At higher ranks the regular parts
have more parameters, and larger singular pieces can interact with them.
The present calculation neither supplies an unrestricted allowable locus
nor identifies such a locus for general multiplication with values in a
space of dimension greater than one. The full categorical goal stays active.

## 8. Exact literature input

Horn and Sergeichuk, *Canonical matrices of bilinear and sesquilinear
forms*, [arXiv:0709.2408v1](https://arxiv.org/abs/0709.2408v1),
Theorem 1.1(a), gives the congruence blocks over an algebraically closed
field of characteristic different from two. Theorem 1.1(b) and its proof
give the characteristic-two blocks. Local source:
`references/items/arxiv/0709.2408v1/source/arxiv-source.tex`, lines
1003–1047, 1050–1120, and 4480–4539. For characteristic two use the
precise compatibility condition in the proof, namely
J_(m_i)(λ_i)≠J_(n_j)(1), and the theorem's footnote about replacing an
alternating plane plus a line. These locators were inspected in the
versioned source; no statement is inferred only from an abstract.

The singular regularization used in (3.1) is Horn–Sergeichuk,
[arXiv:0710.0852v1](https://arxiv.org/abs/0710.0852v1), with its exact
source check recorded in the preceding note. These classical results are
the mathematical classification input. The finite zero-one census and its
normed-basis consequence retain the evidence statuses stated at the top.
No exact prior source for this particular trace test has been established;
that is not a novelty claim.

## Canonical implications

- Strengthen Claim 82 to multiplication rank at most three, without adding
  a separate catalog entry for the intermediate rank bound.
- Strengthen Claim 79 by the simultaneous agreement of all matrix polynomial
  identities, using its existing commutative examples.
- Preserve the finite census, its reconstruction command, and its exact
  role in the all-characteristic argument. Do not describe the program as
  an independent mathematical audit or as an unrestricted algebra search.
- Keep the complete recognition goal unresolved at higher rank, larger
  multiplication targets and general radical length.
