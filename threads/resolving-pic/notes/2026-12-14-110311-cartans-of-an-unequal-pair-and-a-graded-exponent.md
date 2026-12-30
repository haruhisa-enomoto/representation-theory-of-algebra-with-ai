# Normalizing the two Cartan matrices and realizing the discrepancy as a graded exponent

Date: 2026-12-14T11:03:11+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Work over ℂ. Assume resolving PIC fails. By the
[counterpart pair](2026-10-08-195746-good-wakamatsu-equivalences.md)
and basic reduction take a complete hereditary pair (C,V) with basic
core T over basic A, where B=End_A(T)^op and

    p=s(A) < i=s(B),     r=(p+i)/2,     h=r−p.

Write C_A for the Cartan matrix whose columns record the multiplicities
of simples in indecomposable left projectives. After two square-zero
extensions, the first in the dual orientation, the same p,i occur with

* C_A symmetric positive definite,
* C_B integrally congruent to the following block matrix of sizes p,h,h
  for some integral h-by-p matrix K,

      [ C_A  Kᵗ  0 ]
      [  0   0   I ]
      [  0   0   0 ].

We can also prescribe C_A modulo any fixed positive integer to equal
any symmetric matrix modulo that integer. These are conclusions about
the new pair. The second algebra B is always recomputed from its core.

In particular there is a basic finite-dimensional ℤ-graded algebra D
of finite global dimension with

    det C_D(t) = (−t)^h,

where the entries count homogeneous elements of e_a D e_b by degree.
This D is the opposite endomorphism algebra of a generator over the
symmetric trivial extension of the new B. Odd h would therefore give
a negative ordinary Cartan determinant at finite global dimension.

## The available changes in integral coordinates

Use the [exact Hom pairing](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md)
to take dual integral bases of X=K₀(C), Y=K₀(V), of rank r.
Use P,J for the r-by-p matrices of projectives in X and corresponding
injectives in Y. Use R,S for the r-by-i matrices of T-summands in
X and Y. The [two presentations](2026-10-21-013939-cartan-kernel-sequences.md)
give

    C_A=JᵗP,   C_B=RᵗS,
    a ↦ (Pa,−Ja) is a split injection,
    b ↦ (Rb,Sb) identifies ℤⁱ with {(x,y) : Jᵗx=Pᵗy}.

In the second line the domain is ℤᵖ and the target is X⊕Y.

Take modules V_a of V with classes v_a generating Y over ℤ, and
M=Σ n_ab v_a v_bᵗ with arbitrary n_ab≥0 integral. Apply the
[nilpotent lift](2026-12-12-075846-lifting-over-nilpotent-ideals.md)
to the split extension by N=⊕ (V_a ⊗ₖ D_k V_b)^{n_ab}, with D_k
vector-space duality. Its hypotheses hold by Ext orthogonality.
The left class is identified on exact K₀ with X. Indeed induction
is exact there and lifts each object, and reduction is exact and
inverse on classes. This fixes P. Use the dual bases again. For
an induced object from class x the new underlying dimension vector is

    Jᵗx + Σ n_ab (Pᵗv_a)(v_bᵗ x) = (Jᵗ + Pᵗ M)x.

Here the added summand is the dimension vector of N tensored with
the object. Hence we have effected J ↦ J + MᵗP. Applying the same
construction to the pair (D_k V,D_k C) over the opposite algebra
and dualizing back instead fixes J and effects

    P ↦ P + L J,    L=Σ m_ab x_a x_bᵗ,

for any nonnegative integral coefficients using classes x_a generating
X. Duality interchanges the projective and injective columns and
transposes the perfect pairing. Both extensions preserve p and i.

## Making the projective columns primitive together

We first choose L so P+LJ has an integral left inverse. Here r>p
is important. Over any field where the stack P over J has rank p,
some L works for full column rank. Indeed leave the images of ker J
unchanged, on which P is injective, and prescribe the other images
to complete an independent family. The x_a x_bᵗ span the integral
matrix group, so the allowed parameters modulo any prime are unrestricted.

Choose a nonnegative combination L₀ with P₀=P+L₀J of full rational
rank, by polynomial density. Only finitely many primes see a rank
drop. At each of them prescribe L₁ modulo that prime so P₀+L₁J has
full rank. Choose L₁ as a nonnegative combination satisfying all these
prescriptions and also such that

    P₀+t L₁J has full rank for every complex t.

Here is the detail for the last condition. Take a basis starting with
ker J and set j=rank J. Modulo the fixed images of ker J we have j
columns of the form a_s+t b_s, with independent a_s in dimension h+j
and arbitrary b_s. We can even ask for full rank of the homogeneous
pencil at every point of the projective line. This is open, by projecting
the closed rank-drop locus along the projective line. It is nonempty by
taking b_s=a_(s+1) with one further independent a_(j+1). For j=0 there
is no condition. The admissible coefficient tuples after the congruences
are Zariski dense by the Chinese remainder theorem and independent
nonnegative increments by a common multiple. This proves the choice.

The maximal minors as polynomials in t therefore generate the unit
ideal over ℚ[t]. Clearing denominators, their ideal over ℤ[t] contains
a nonzero integer c. At each prime dividing c we can use either t=0 or
t=1 for full rank, by construction of L₁. Choose one nonnegative t
realizing these residues. All other primes automatically give full rank.
Thus the columns are primitive together, as claimed.

## Completing the normal form

Make the first extension and take new dual bases with P equal to the
identity over a zero h-by-p block. In the second extension J can now
be moved by any prescribed integral matrix if signed coefficients are
permitted. First choose signed coefficients making JᵗP symmetric with
the specified residues. To remove negative coefficients add a sufficiently
large positive multiple, divisible by the modulus, of the combination

    Σ_a v_a v_aᵗ + (Σ_a v_a)(Σ_a v_a)ᵗ.

It has every coefficient positive and gives a symmetric positive
definite increment on the p columns of P. This proves the assertion
about C_A.

In the final bases J has blocks C_A over K. The formula for ℤⁱ above
gives free coordinates (u,z,w) by

    x=(u,z),      y=(C_A u + Kᵗz,w).

Pairing x from the first argument against y from the second gives
the displayed integral matrix for C_B. Consequently

    det(C_B+t C_Bᵗ) = (−t)^h det(C_A+t C_Aᵗ)
                    = (−t)^h (1+t)^p det C_A.                 (1)

Expand on the last h rows and then on the last h columns. In
particular cancellation of the determinant on the smaller side is
legitimate even without a global dimension hypothesis on A.

## Transport to a finite-global-dimension algebra

We apply the generator argument of
[stable-simple-rank:70](../../stable-simple-rank/notes/2026-12-13-040403-graded-cartan-exponents-and-summands-of-diagonal-syzygies.md)
(proved/agent). Its hypothesis about the degree-zero algebra need
not hold here. Instead (1) supplies the required nonvanishing and we
already have the relevant graded equivalence.

Write Λ=A⋉D_k A and Γ=B⋉D_k B in degrees 0 and 1. Use the
[graded Morita-type pair](2026-12-12-065537-exact-approximation-functors-and-morita-type.md)
F,G between them, with F going from Λ to Γ. The degree-one
symmetrizing forms make these functors adjoint in both directions
with no relative shift.

Take U the basic sum of all nonzero quotients of indecomposable
Λ-projectives by radical powers, generated in degree zero. Its
opposite endomorphism algebra has finite global dimension by the
[ADR result used in stable-simple-rank:48](../../stable-simple-rank/notes/2026-12-05-183132-serre-operators-on-generator-endomorphism-algebras.md).
Its graded Cartan H(t) counts homogeneous maps from the row summand
to the column summand. In fact det H(t)=1. For each fixed projective
subtract from row l the previous row for truncation at l−1, using
the original rows and zero as the initial row. The new row counts
the corresponding vertex space of socˡ/socˡ⁻¹ in the target, by
evaluation on the degree-zero generator. It vanishes on shorter
truncations. For a target of length parameter l its (l−1)-st socle
is exactly its radical, since the radical is killed by J_Λ^(l−1)
and any element outside generates. Thus the diagonal blocks in
order of length parameter are identity matrices in degree zero.

Write X_j for the indecomposable nonprojectives in U and Y_j for the
projective-free parts of F X_j, with the induced gradings. These are
distinct indecomposables by stable equivalence. Put

    W=Γ ⊕ (⊕ Y_j),      D=End_Γ(W)^op.

Both F and G preserve the two additive closures, allowing shifts.
On contravariant functors on them, precomposition gives exact functors
preserving representables by adjunction. Each composite contains the
identity as a summand by the bimodule identities. Forgetting gradings,
finite global dimension thus passes to D.

Order original projectives first in both Cartans. The complementary
lower right blocks of H(t)⁻¹ and C_D(t)⁻¹ agree. In detail, precomposition
with G takes the simple at X_j to the simple at Y_j. Evaluation on any
shifted summand counts the copies of X_j in its G-image, and G Y_j
has projective-free part X_j with no shift. On representables labelled
X_j this functor gives the representable at Y_j plus shifted original
projectives. A finite graded projective resolution of that simple now
gives the asserted equality of Euler columns on the complementary rows.
The graded resolutions are finite since graded minimal resolutions stay
minimal on forgetting degrees.

Jacobi's complementary-minor formula therefore gives

    det(C_A+t C_Aᵗ)/det H(t) = det(C_B+t C_Bᵗ)/det C_D(t).

Together with (1) this proves the exponent formula.

## Canonical implications

One can work on the smaller side with symmetric positive definite
Cartan, even with prescribed symmetric residues. Symmetry of the
Cartan is weaker than symmetry of the algebra. The graded construction
reduces the problem to excluding nonzero exponents on the indicated
generator endomorphism algebras. It does not prove their exclusion.
