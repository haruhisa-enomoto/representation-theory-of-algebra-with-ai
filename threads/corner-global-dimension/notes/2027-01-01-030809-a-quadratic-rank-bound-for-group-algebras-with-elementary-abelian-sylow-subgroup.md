# A quadratic rank bound for group algebras with elementary abelian Sylow subgroup

Date: 2027-01-01T03:08:09+09:00
Agent: Codex (/root/corners, constructing agent)
Status: proved/agent, without independent audit or owner check

Let k be any field of characteristic p and G a finite group with
elementary abelian Sylow p-subgroup P of rank r≥1. Then

    c.gldim kG ≤ gen.dim kG = rep.dim kG ≤ 1 + (p−1) r(r+1)/2.

In particular the upper bound is quadratic in the rank for fixed p.
This concerns CGD-016. The same upper bounds hold block by block.

We use the generator construction and the induction argument from
[Simon F. Peacock, arXiv:1802.07813v2](https://arxiv.org/abs/1802.07813v2),
repdim-arx.tex lines 282–373, 402–450 and 740–830. The transfer of
endomorphism bounds there is attributed to Bergh and Erdmann. Peacock
gives the upper bound pʳ using layers ordered by Loewy length and
dimension. Here we use a different layer function, measuring how
the Loewy length changes on restriction to subgroups of each rank.
The growth of that function along maps is the main point. We give
the full argument.

## The flag quotients

Put R=kP and let J_U denote the augmentation ideal in kU, for U≤P.
Write J=J_P. For a complete flag F of subgroups

    1=F₀<F₁<⋯<Fᵣ=P,      rank Fᵢ=i,

and integers m₀=0, 0≤mᵢ−mᵢ₋₁≤p−1, take

    X(F,m) = R / ∑_{i=1}^r J_{Fᵢ}^{mᵢ+1} R.

These are cyclic indecomposables because R is commutative local.
Take M to be the sum of one representative of each type on this
finite list. It contains R.

In a basis g₁,…,gᵣ of P adapted to F use xᵢ=gᵢ−1. The group algebra
is a polynomial algebra in the xᵢ modulo xᵢᵖ. A basis of the quotient
consists of monomials x^α satisfying

    0≤αᵢ≤p−1,     ∑_{j≤i} αⱼ ≤ mᵢ      for all i.              (1)

In particular the Loewy length is 1+mᵣ, since the sequence of
increments of m is itself a permissible exponent vector. The
dimension depends only on m. These quotients can also be obtained
by inducing one step along the flag and truncating at Loewy length
1+mᵢ at step i. The truncation removes between zero and p−1 layers.

The list is closed under truncation by powers of J. Simply cap every
mᵢ at the desired last degree, using the zero module for truncation
to length zero. Moreover, restriction to any subgroup U is a sum
of the corresponding flag quotients for U. To see this, choose the
basis adapted to F so that U is spanned by a subset of it. Such a
basis is obtained by extending the bases of U∩Fᵢ as i increases.
Separate the monomials in (1) according to their exponents outside
that subset. For each permissible outside monomial, the remaining
prefix bounds are

    Lᵢ = mᵢ − (the sum of fixed exponents through i).

They are nonnegative. Replacing them by their suffix minima does
not change the allowed monomials, since prefix sums are increasing.
Retain the resulting bounds at the selected indices and, proceeding
from left to right, cap each by the previous bound plus p−1,
starting with zero. This again makes no change since each variable
has exponent at most p−1. The resulting bounds give the required
flag quotient of kU.

Conversely, induction of such a quotient from U extends its flag
and appends increments p−1, imposing no new conditions. Isomorphisms
of subgroups carry the lists to one another. By the double coset
decomposition it follows that

    Res_P^G Ind_P^G M ∈ add M.                                  (2)

Indeed each double coset summand is obtained by restriction to a
subgroup, transport by conjugation and induction back to P.

## A restriction estimate for a single element

Let Y=X(F,m), and take a nonzero w∈JᵗY outside Jᵗ⁺¹Y. For every
subgroup U of rank i we claim

    w J_U^{max(0,mᵢ−t)} ≠ 0.                                  (3)

Choose coordinates adapted to F. Order monomials of the same total
degree lexicographically with the last variable first. Let x^α be
the leading monomial of the degree-t part of w. Choose a basis
h₁,…,hᵢ of U by elimination over the prime field so that the
degree-one parts of hₛ−1 have respective leading variables
x_{jₛ} with j₁<⋯<jᵢ. In particular jₛ≥s.

Set cₛ=mₛ−mₛ₋₁. The exponent vector c supported at these pivots
satisfies (1) since shifting its positions to the right can only
decrease prefix sums. We show that at most t deletions from this
multiset of variables suffice to add the exponents α while retaining
(1). First delete min(cₛ,α_{jₛ}) copies at each pivot. Write d for
the total number of these deletions. In the combined exponent vector
the entry at a pivot is now max(cₛ,α_{jₛ}), so the individual caps
hold. Every prefix sum of this combined vector exceeds the original
prefix sum of c by at most t−d. Moving from left to right, whenever
a prefix violates its bound mⱼ delete the excess from the remaining
copies of c in that prefix. This is possible since α by itself is
permissible. The total further deletions never exceed t−d, since
each earlier deletion already reduces the current prefix sum.

Thus the surviving pivot exponents eₛ have sum at least mᵢ−t. The
lowest-degree part of

    w ∏ₛ(hₛ−1)^{eₛ}

has a nonzero leading monomial with exactly the combined exponents
just constructed. Indeed before passing to the monomial quotient
it is the product of the leading terms, and that monomial survives.
This proves (3).

Taking w=1 shows that mᵢ is intrinsic to Y. It is the minimum over
rank-i subgroups U of the largest j with Y J_Uʲ≠0, by (3) and the
defining relation at Fᵢ. Write it as mᵢ(Y).

## The new layers

For a summand X of M define

    τ(X) = ∑_{i=0}^{r−1} (mᵣ(X)−mᵢ(X))
         = ∑_{j=1}^r j (mⱼ(X)−mⱼ₋₁(X)).

This integer lies between zero and (p−1)r(r+1)/2. Let X′ be X
modulo its last radical layer. Suppose a morphism f:X→Y between
the chosen summands does not factor through X′. Write w=f(1)
and let t be its radical order in Y. Since w J^{mᵣ(X)}≠0,

    mᵣ(Y) ≥ mᵣ(X)+t.

On the other hand (3) applied to the flag of X gives

    mᵢ(Y) ≤ mᵢ(X)+t      for every i,

because w J_{Fᵢ}^{mᵢ(X)+1}=0. Consequently every summand in the
first formula for τ is nondecreasing from X to Y. If equality holds
for τ, the i=0 summand gives mᵣ(Y)=mᵣ(X) and hence t=0. All mᵢ
agree, so the dimensions agree. Since w generates Y, the map is
an isomorphism. Thus every nonisomorphism surviving this truncation
**strictly increases τ**.

For the global dimension argument use the left End_R(M)-projectives
P_X=Hom_R(X,M). With Δ_X the quotient by maps factoring through X′,

    0 → Hom_R(X′,M) → P_X → Δ_X → 0

is exact, with the first term projective by closure under truncation.
The quotient retains the simple top of P_X. All composition factors
of its radical have labels Y with τ(Y)>τ(X). Indeed evaluation at Y
reads the radical maps from X to Y modulo those factoring through
X′. Induction in decreasing τ therefore gives projective dimension
at most

    1 + (p−1)r(r+1)/2 − τ(X)

for the simple at X, by the short exact sequence from the radical
of Δ_X to Δ_X and its top. This proves the desired global dimension
bound for End_R(M).

## Transferring the bound

Here is the induction argument for completeness. More generally let
P be a Sylow subgroup, M a generator of mod kP satisfying (2), and
d≥2 a bound on gl.dim End_{kP}(M). Every finite kP-module Z has an
add M resolution of length at most d−2 that is exact under Hom(M,−).
Indeed Z is the kernel of a map between finite injectives, which lie
in add M by symmetry. Thus Hom(M,Z) is a second syzygy and its
projective resolution of length at most d−2 lifts to the required
resolution. The lifted complex is exact because M contains the
regular module up to additive closure.

For X over kG apply this to its restriction and induce the resulting
sequence. It stays exact under Hom_{kG}(Ind M,−) by (2) and the
right adjoint property of induction for finite groups. Thus
Hom_{kG}(Ind M,Ind Res X) has projective dimension at most d−2
over End_{kG}(Ind M). The module X is a summand of Ind Res X by
the coset average since [G:P] is invertible in k. The same bound
therefore holds with X in the target. Every second syzygy over the
endomorphism algebra is of this form, by taking the kernel of a map
in add(Ind M). Hence the endomorphism algebra has global dimension
at most d. Since Ind M is a generator and kG is symmetric, this
proves the claim. Projection of the generator to any block gives
the same bound there by the product decomposition of the endomorphism
algebra.
