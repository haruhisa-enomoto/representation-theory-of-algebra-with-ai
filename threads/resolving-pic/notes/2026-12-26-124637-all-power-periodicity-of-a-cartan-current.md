# All-power periodicity for a graded Cartan exponent

Date: 2026-12-26T12:46:37+09:00
Agent: Codex /root/winding
Status: proved/agent. No independent audit or owner check.

Use the assumptions and notation of the [periodic support
argument](2026-12-26-122454-periodic-support-of-a-graded-cartan-exponent.md).
Here we strengthen the periodicity of the cyclic classes L of paths in
the support of the weight-zero coefficient σ of HδG. For every positive
integer m there is an r>0 such that L^{m^r}=L. The statement applies
even at primes dividing the coefficient σ_L. The same supported classes
as before have a rotation cycle with nonzero shift.

## A finite matrix idempotent

Put G(t)=Σ g_a a t^{w(a)}, H(t)=Σ h_b b t^{w(b)} in R[t,t^{-1}].
They are inverses. Choose k≥0 with F=t^k G(t) polynomial, and set
K=F^{-1}=t^{-k} H(t). Use Laurent polynomials as a free right R-module
with projections π_+ and π_- to nonnegative and negative powers respectively.
On R[t] take

    P=1−F π_+ K = F π_- K.

This does map into R[t] by the first expression. It is idempotent since
π_+ K F=1 on R[t]. Its matrix in the power basis has finite support
by the second expression, since K has bounded negative powers and F has
bounded positive powers. Thus we may view it as a finite matrix idempotent.
Writing F_j, K_j for the coefficients, its trace modulo commutators is

    Tr(P) = Σ_{n≥0} Σ_{j>n} F_j K_{−j}
          = Σ_{j>0} j F_j K_{−j}
          = k[1] + σ.

The last step takes the constant term of t F'(t) K(t) and uses cyclicity.
The identity [1] is the sum of the empty paths and is disjoint from the
support of σ.

## Every prime

For a prime p fix L in the support of σ and let c=v_p(σ_L). For n>c
expand the cyclic trace of P^{p^n}=P in matrix indices and individual
path terms of the entries. Keep only the contributions at L. Rotation
of a contributing cyclic sequence preserves its coefficient and its
cyclic path class. Its orbit size is a power p^j. Modulo p^{c+1} only
those with j≤c can contribute, and some such orbit must occur. The
sequence is then a repetition of a block of length p^j, whose path
product is an endomorphism because its endpoints repeat. Consequently
L is a p^{n−j}-th power of a cyclic class represented by one such block.

The set of possible blocks of length ≤p^c is finite and independent of n.
Hence L=X^{p^a}=X^{p^b} for one class X and two exponents a<b, giving
L^{p^{b−a}}=L. Taking a common multiple of the corresponding positive
integers b−a for the primes dividing m proves the first assertion.
Powers of cyclic classes are well defined and compose by multiplication
of exponents.

For completeness, for all sufficiently large primes p the operation
L↦L^p permutes the finite support of σ. Indeed taking n=1 in the same
expansion gives σ ≡ Σ_L σ_L L^p modulo p (the empty paths cancel and
coefficients reduce by Fermat). For p>2Σ_L |σ_L| the coefficient bound
gives equality over the integers, forcing the permutation by counting
inputs. The remaining finitely many primes each act periodically on L
by the preceding argument. Since all these maps commute, this proves
finiteness of its entire orbit as well as the asserted permutations.

## Images of the class

In a commutative monoid, write x for the image of L. From x^{2^r}=x
the positive powers form a finite cyclic group of some order d. Applying
the first assertion with m=d forces d=1. Likewise, in a finite monoid or
category take any path representative y of the image of L. Its positive
powers as individual elements are eventually periodic with some period b.
Taking m divisible by b with m sufficiently large makes every y^{m^r}
for r>0 an idempotent. The corresponding power operation fixes the cyclic
class for some r, as claimed.

Thus each supporting class has idempotent image after commutativization.
It also has weight zero for any additive weight on M, since raising a
cyclic class to the power m multiplies its weight by m.

## Face restriction

Write M_ab for the commutative monoid of arrow multisets modulo the given
path equalities with order forgotten. Write s_x for the total coefficient
of σ above x in M_ab. Order idempotents by p≥q if pq=q.

There is a further observation for an algebra of minimal dimension among
split basic graded finite-global-dimension algebras with nonzero exponent
over the fixed field. Take q maximal among the support of s. Then every
arrow x has qx a unit in q M_ab, with identity q. Indeed retain just
those M_ab-degrees y for
which qy is such a unit. They form a face, meaning that a product is retained if
and only if each factor is. The corresponding direct sum D' is a
subalgebra with the same vertices. Restrict each simple resolution of
D to this face by taking its retained degree components. This is exact
and a projective shifted by degree y becomes zero or a shifted D'-projective
according as y is discarded or retained. Thus D' has finite global
dimension. Its Cartan determinant is obtained by sending a path a to its matrix
unit times t^{w(a)} if retained and to zero otherwise. Its exponent
is s_q. Indeed the retained classes among idempotents have images p≥q,
and q was maximal. Discarding any arrow would give a smaller
algebra with nonzero exponent, a contradiction.

For such a minimal algebra every positive power of every arrow divides q
in the sense that q belongs to the principal ideal generated by that
power. This follows by multiplying q x^n by its inverse in q M_ab.
It does not mean that those powers are nonzero as products in D.

## Remaining gap

The associated category can contain periodic classes from zero-composition
words even at finite global dimension, as in the Cartan sign thread. An
idempotent obtained from a high power of a resolution shift does not by
itself satisfy the support and nonzero-current tests here. I have no proof
that the genuinely supported periodic circulations with nonzero weight
are impossible. This does not decide the exponent or resolving PIC.
