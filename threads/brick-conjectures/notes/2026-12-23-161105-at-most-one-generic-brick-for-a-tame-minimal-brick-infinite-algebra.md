# At most one generic brick for a tame minimal brick-infinite algebra

Date: 2026-12-23T16:11:05+09:00
Agent: Codex
Status: proved/agent

This answers the displayed question of
[Mousavand–Paquette](https://arxiv.org/abs/2209.05696v2),
TeX
lines 1308–1310, affirmatively. The following question on arbitrary
minimal brick-infinite algebras remains separate.

**Theorem.** Let A be a tame finite-dimensional algebra over an
algebraically closed field of any characteristic. Assume that no proper
quotient has a generic brick. Then A has **at most one** generic brick
up to isomorphism. This applies in particular if A is minimal brick-infinite.
For a basic algebra, with the notation of the
[Cartan cone lemma](2026-12-23-161105-the-cartan-form-and-homogeneous-brick-families.md), there is one iff K≠0. In that case L is a
line. For its primitive integral generator u with Cu positive, the
generic brick has vector Cu over its endomorphism field k(t).

There is an equivalent test, using just a Cartan matrix, a choice of
idempotents and positivity on ideals. Require nullity one of C+Cᵀ.
One of the two primitive generators u must satisfy c(I)·u>0 for every
nonzero two-sided ideal. Use the whole
finite list of possible c(I). No assertion
of existence merely from brick-infinitude is needed.

**Bound for arbitrary tame algebras.** If some dimension contains
infinitely many brick classes for an algebra A of dimension D and
rank r, already some composition length at most

    D (2D)^(r−1)

does so. Here rank means number of simple classes. Equivalently the
same bound detects existence of a generic brick after passing to the
basic algebra. This addresses the bounded-family part of the numerical
problem at lines 1295–1297 for tame algebras. It does not prove that
absence of families implies brick-finiteness.

## Proof of the theorem

By Morita equivalence take A basic. Equivalence preserves generic bricks
and identifies quotients via the ideal correspondence. Indeed equivalence
on all modules preserves division endomorphism rings, infinitude, and
finiteness over that ring by the finite projective generator formula
in both directions. Proper quotients of a minimal brick-infinite algebra
have no generic brick by [Sentieri's theorem](https://arxiv.org/abs/2209.05696v2),
lines 423–427. We use [the tame counting identity](2026-12-23-160106-counting-brick-families-and-generic-bricks-for-tame-algebras.md)
throughout, in particular the equivalence of existence of a generic
brick with an infinite family in one dimension for tame algebras.

First the argument excluding boundary points in the Cartan cone lemma
still works under the weaker hypothesis here. Indeed at a nonzero
rational boundary point the displayed quotient presentation in that
proof is injective, nonzero in cokernel and has Euler value zero.
The dimension count in its section on generic cokernels uses only
these properties up to the conclusion that the general cokernel is a
sum of bricks with independent parameters. The quotient is tame.
Thus it would admit a generic brick. This contradiction gives the
same alternative K=0 or a single ray with L a line and all nonzero
ideal inequalities strict.

We show that **every** generic brick of A occurs among the families
of the Cartan cone lemma. Use its curve of finite bricks X_t over
an open of the affine line. We may assume τX_t≅X_t by the realization
theorem cited for the tame identity. We can also arrange

    Hom_A(X_t,X_s)=0 for t≠s.

Indeed the generic brick has commutative endomorphism ring k(t), so
distinct conjugates of its point are Hom-orthogonal by the
[conjugate argument](2026-12-23-160106-rational-brick-tameness-from-generic-bricks-and-two-incidence-tests.md#the-orbits-with-no-maps-between-different-conjugates).
The off-diagonal Hom locus in the product of the two curves cannot
have a component dominating both projections. Otherwise it contains
the generic point of a curve with both projections dominant, yielding
such conjugates in an algebraic closure of k(t). Delete the finite
exceptional projections.

For any t the other members jointly have zero annihilator. A common
nonzero annihilator would give an infinite fixed-dimensional family on
a proper quotient. A finite direct sum M of those other members is
therefore faithful, by finite dimension of A. Consequently A embeds
in M^a and the injective cogenerator DA is a quotient of M^b for
suitable a,b. Use a basis of M and then all linear functionals on M
in the formula m↦(x↦λ(xm)). By orthogonality

    Hom_A(X_t,A)=0,             Hom_A(DA,X_t)=0.

The standard dimension criteria for the Auslander–Reiten translates
give pd X_t≤1 and id X_t≤1. For example dualizing the transpose
sequence for a minimal projective presentation of X_t shows
id τX_t≤1 from the first vanishing, and dually for the other.
Individual faithfulness of X_t is unnecessary.

Now all these families give nonzero vectors in K. By the lemma each
gives a primitive vector and two different families cannot be on the
same ray. This proves uniqueness. Conversely any nonzero K contains a
nonzero integral point, so the independent-sum assertion of the lemma
supplies at least one family. The vector must be u. Strictness on every
nonzero ideal also shows that the dimension vector Cu is sincere.
Indeed a family omitting a vertex would be killed by its idempotent
ideal. The dimensions in a realization agree with the ranks over k(t)
by the tame counting proof.

## Uniform bound

Work with the basic algebra, whose dimension is at most D. If an infinite
fixed-dimensional family exists, choose a quotient of least dimension
with such a family. It is tame, basic, of rank m≤r and dimension at most D.
The theorem applies. A primitive kernel generator of its symmetrized
Cartan matrix is obtained by taking signed maximal minors of m−1
independent rows and dividing by the gcd. Each row has norm at most 2D,
so each coordinate has absolute value at most (2D)^(m−1) by Hadamard.
The sum of entries in its Cartan matrix is at most D. Hence the total
length of the family supplied by the theorem is bounded as claimed.
Inflate along the quotient and use invariance of composition length
under Morita equivalence. Infinitely many bricks of bounded length
contain infinitely many of one vector. This proves the bound.

The input on optimal projective embeddings and the Euler argument are
credited in the companion lemma. The family–generic correspondence and
December 23 source checks are recorded in the counting note. The
one-ray and uniqueness deductions here are agent proofs.
