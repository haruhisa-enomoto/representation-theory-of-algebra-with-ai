# Characteristics and the minimum dimension of a Gorenstein symmetry counterexample

Date: 2026-11-18T08:16:58+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Write m(k) for the minimum k-dimension of a counterexample among all
finite-dimensional k-algebras, with infinity if the set is empty.
There is no assumption on the finite self-injective dimension. Then

    lim     m(algebraic closure of F_p) = m(C),
    liminf  m(F_p)                      = m(C),

where p ranges through primes in increasing order. A finite value of
the first limit means eventual equality. In the second formula algebra
dimensions are measured over the indicated prime field, with no scalar
restriction or dimension multiplier in the equality.

## Equations over the integers

Fix an algebra dimension D≥1 and a finite-side bound n≥0. We give
equations for a single finite-type affine scheme X over Z. For every
field k, its k-points project precisely onto the based multiplication
tables A satisfying

    pd(DA as a right module) ≤ n < pd(DA as a left module).

These are precisely the counterexamples of this orientation and bound
(the two self-injective dimensions, when finite, agree). Passing to the
opposite table includes the other orientation when testing existence.

Start with the integral structure constants, impose associativity, and
take the first basis vector as the unit. Both actions on the dual regular
module are transposes of the actual opposite-side multiplications.
For each side repeatedly take the kernel of the free cover defined by
the action map (a free surjection, not necessarily minimal). For example,
on the left use A ⊗ M → M. For a vector-space basis m_j of M the kernel
has the uniform basis

    e_i ⊗ m_j − 1 ⊗ (e_i m_j),    i = 2,...,D.

The projection onto the components with first index i≠1 identifies
these vectors as a basis over the entire integral base. The matrices
for the next action thus have polynomial entries. Reverse the two
factors on the right. After n iterations the syzygy is projective
exactly when the next free surjection splits A-linearly. Linearity in
the unknown entries of a section and the section equations give a
system Lx=b on each side. Record x with Lx=b on the right, and a row y
with yL=0, yb=1 on the left, using the respective systems. The latter
equations are equivalent over a field to inconsistency, by elementary
linear duality. These are the equations of X. They involve no prescribed
simple module, auxiliary resolution ranks, or choice of nonvanishing
minor. An exact positive finite-side value n can also be imposed by
another inconsistency row at n−1 on the finite side.

## Deciding the characteristics for fixed D and n

Let I be the integral ideal of these equations. Over an algebraic
closure in any characteristic there is a witness exactly when the
corresponding ideal is proper. A Gröbner basis over Q decides the
generic case. If the ideal contains 1 over Q, clear the denominators
in an ideal-membership identity. The resulting nonzero integer lies
in I, so only its finitely many prime divisors require testing by a
Gröbner basis over F_p. If the ideal is proper over Q, retain the
finitely many nonzero leading coefficients and denominators in a
monic Gröbner basis computation, the changes of generators in both
directions and the Buchberger reductions. Away from their prime
divisors the specialized basis has the same leading monomials and
generates the specialized ideal. Thus all these fibers are nonempty
over the algebraic closure. Test the finitely many remaining primes
individually. This terminates for each D,n and returns the exact
finite or cofinite set of bad geometric characteristics.

## Removing the bound n

For fixed D the [Noetherian bound on finite projective dimensions](2026-09-05-135327-cosyzygy-growth-over-arbitrary-fields.md)
gives a finite b(D,D) for the dual regular module, valid over every
field. Taking n=b(D,D) describes the entire counterexample locus at
that D. Only existence of this bound is used; the preceding algorithm
with inputs D,n does not compute it. It follows that in each fixed
dimension the geometric answer in characteristic p agrees with the
characteristic-zero answer outside a finite set. Apply this to each
dimension up to an arbitrary cutoff to obtain the asserted limit of
geometric minima.

## Obtaining the same dimension over prime fields

If the characteristic-zero locus at D is nonempty, its fixed-bound
affine scheme X has an algebraic point over a number field L. Choose
an integral primitive element θ of L with monic minimal polynomial f.
All coordinates lie in Z[θ,1/c] for one positive integer c. For every
prime p not dividing c for which f has a root in F_p there is a map
Z[θ,1/c] → F_p, so the same equations yield a witness of dimension
exactly D over F_p.

Infinitely many such primes exist by the elementary prime-divisor
argument for polynomial values. Given any finite set of primes, let a
be their product, also including all primes dividing c, and choose t
with f(t)=h nonzero. The integers f(t+a h z)/h are congruent to 1
modulo a and have arbitrarily large absolute value as z varies. A
prime divisor outside the prescribed set therefore divides a value
of f. This yields a root modulo that prime. The case L=Q also follows
directly by reducing coordinates away from denominators.

Since m(F_p) ≥ m(algebraic closure of F_p) by scalar extension, this
same-dimension result proves the liminf formula, both when m(C) is
finite and when it is infinite. It does not imply that a root of f
exists modulo every sufficiently large prime.

## Scope

The earlier [prime-field specialization theorem](../../gorenstein-symmetry-counterexample/notes/2026-10-13-213906-finite-certificates-and-prime-field-specialization.md)
gives witnesses over almost all prime fields after allowing a single
larger dimension. Tang's related [prime-field reduction](https://hexagonmath.org/2610.00397v1)
also gives bounded residue-field degrees for preserving a given
dimension at almost all primes. The argument here gives a same-dimension
converse and compares minima with no common finite-side bound prescribed
in advance. The decision result takes D,n as inputs. No computation of
a bad characteristic or general uniform emptiness proof is asserted.

## Canonical implications

Claim 41 includes the dimension-preserving prime subsequence, the
geometric limit, and the decision theorem for fixed D,n. The unresolved
field question requires control over all algebra dimensions.
