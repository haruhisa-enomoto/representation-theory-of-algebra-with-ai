# A defining-characteristic limit for image ranks on both sides of the core

Date: 2026-12-23T02:58:19+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Work over k of order q, of characteristic l. Use the l-adic absolute
value, with additive valuation v normalized by v(q)=1. Take finite
split basic k-algebras. All modules are finite. Write d(M) for the
composition vector of a module M, so its sum is the k-dimension.
For a list of variables z use z^d for the corresponding monomial.

Set

    φ(x) = ∏_{j≥0} (1−q^j x).

This converges on every bounded l-adic disk and has a simple zero at
1. All limits below are unnormalized sums, with the two matrix sizes
tending independently to infinity.

## One image

Let A have p simples and take finite left modules P,Q. Suppose every
simple occurs in the top of P and in the socle of Q. Then

    lim  Σ_{f:P^m→Q^n} z^{d(im f)} = ∏_{i=1}^p φ(z_i).           (1)

Convergence holds in the power series norm on every bounded polydisk
about zero. In particular the one-variable sum by ordinary k-rank
has limiting order p at 1. No rigidity assumptions are needed.

For a module I let μ(I) be the Möbius number of its submodule lattice
from zero to I. It vanishes unless I is semisimple, in which case

    μ(I) = ∏_i (−1)^{d_i} q^{d_i(d_i−1)/2}.

Indeed the terms for semisimple submodules sum to zero on any
nonzero module, since they sum over the subspaces at each vertex of
its nonzero socle. On a vector space of dimension a this sum with
a variable x by dimension is ∏_{j=0}^{a−1}(1−q^j x), by induction
from the Gaussian binomial recursion. This proves the formula by
the defining recurrence.

For a fixed isoclass I the number of maps with that image is

    e_m(I) b_n(I) / |Aut I|,                                    (2)

where e_m counts epimorphisms from P^m and b_n counts monomorphisms
to Q^n. Put a(X,Y)=dim_k Hom(X,Y). Möbius inversion gives

    e_m(I) = Σ_{K⊂I} μ(I/K) q^{m a(P,K)},
    b_n(I) = Σ_{K⊂I} μ(K) q^{n a(I/K,Q)},

where the inclusions allow equality. Since the tests are nonzero
on every nonzero module, both counts tend to μ(I).

We give a uniform estimate, also for use with additional ranks.
If e_m(I) is nonzero and d=dim_k I, then m≥d/dim_k P. Also there
is a constant c>0 depending only on A such that a(P,K)≥c dim_k K
for all K. Indeed a(P,K) bounds the length of the socle from above
and the injective hull has dimension at most a fixed multiple of
that length. In each nonzero summand, either K has dimension at
least d/2 or I/K is semisimple of dimension at least d/2. In the
latter case v(μ(I/K))≥d²/(8p)−d/2. Consequently

    v(e_m(I)) ≥ c₁ d²−d/2

for some c₁>0, using v(0)=∞. Dually the same bound with another
constant holds for b_n(I). Both counts are divisible by |Aut I| by
free action. Hence (2) satisfies each bound separately. There are
only finitely many isoclasses for each dimension and the l-adic
norm is nonarchimedean. Thus summation commutes with the limit even
with the variables in an arbitrary bounded polydisk.

Now (2) tends to μ(I)²/|Aut I|. For the semisimple summands the
one-vertex series is

    Σ_{a≥0} q^{a(a−1)} x^a / |GL_a(k)|
      = Σ_{a≥0} (−1)^a q^{a(a−1)/2} x^a / ∏_{s=1}^a(1−q^s)
      = φ(x).

The last equality follows by comparing coefficients in
φ(x)=(1−x)φ(qx). This proves (1).

## Two images of the same matrix

Take P=Q=T with both tests as above. Assume B=End_A(T)^op is also
split basic, with i simples. Require in addition that the right top
of T contain every simple right B-module. Regard T as an A–B
bimodule and put

    D_{ab} = dim_k e_a (T / ((rad A)T + T(rad B))) e_b.

Every row and every column is nonzero. Indeed one can take the top
first on either side and then on the other, vertex by vertex.
For nonnegative integer vectors u,v of
lengths p,i let N_D(u,v) count systems of D_{ab} maps k^{v_b}→k^{u_a}
for every a,b, satisfying two conditions. At each b the maps out
have common kernel zero, and at each a the images coming in span.
Write G(u)=∏ GL_{u_a}(k) and μ(u)=∏(−1)^{u_a} q^{u_a(u_a−1)/2}.

For f:T^m→T^n let I=im f and J=im Hom_A(T,f), a left B-module.
Then

    lim Σ_f z^{d(I)} w^{d(J)}
      = Σ_{u,v} μ(u) μ(v) N_D(u,v) z^u w^v / (|G(u)| |G(v)|).   (3)

As in (1) convergence holds on every bounded polydisk. Setting w=1
gives ∏_a φ(z_a), and setting z=1 gives ∏_b φ(w_b).
Thus these orders of vanishing are detected on a common matrix
space. The limiting joint series retains exactly D, since the
coefficient at a pair of unit vectors determines q^{D_{ab}}−1.

To prove (3), for arbitrary I use the submodules J' of Hom_A(T,I)
whose evaluations T⊗_B J'→I are onto. The summand for this I,J'
has count

    b_n(I) · #Epi_B(B^m,J') / |Aut_A I|,                        (4)

after summing over the submodules of each specified type. Indeed a
map T^m→I is specified by its B-linear map B^m→Hom_A(T,I), and the
evaluation condition is exactly surjectivity of the former. An
embedding I→T^n preserves the image on applying Hom_A(T,−).
The denominator forgets the identification of I with the image.
For the valuation estimate, each expression (4) is an integer as
b_n(I) is divisible by |Aut I|. For a contributing pair the two
dimensions are within a fixed factor of each other, since J' embeds
in Hom_A(T,I) and generates I by evaluation. Use the bound on
epimorphisms over B with P=B. This proves uniform convergence.

In the limit only semisimple I and J' remain. A map from a
semisimple B-module J to Hom_A(T,I) corresponds to a map
T⊗_B J→I and hence to the stated linear system on the indicated
bimodule quotient. The common-kernel test is the monomorphism
condition on J and the spanning test is surjectivity onto I.
Divide by |G(v)| to forget the identification of J. This gives (3).


Here is a direct check of the specializations, valid for every
nonnegative integer matrix D with no zero rows or columns. For fixed
u, divide N_D(u,v) by |G(v)| to count choices of subspaces of
⊕_a (k^{u_a})^{D_{ab}} at the vertices b, with the spanning condition
at the vertices a. Sum over v with weight μ(v), which is a finite
sum since the displayed spaces bound v. Invert on subspaces of
k^{u_a} to impose spanning. For prescribed subspaces W_a the sum of
the Möbius weights for sources landing in them vanishes unless
⊕_a W_a^{D_{ab}} is zero for every b. Thus only W=0 contributes,
giving μ(u). This proves the first specialization. Transposing
the systems gives the second. The convergence for arbitrary D follows
also from the bound on the valuation of each coefficient by the
larger of v(μ(u)) and v(μ(v)), since N_D is divisible by both
group orders by freeness.

## Normalization for resolving PIC

For a complete hereditary pair (C,V) with basic core T, the
hypotheses of (3) can be
arranged without changing either count. We describe the two
[nilpotent lifts](2026-12-12-075846-lifting-over-nilpotent-ideals.md).
Here D_k denotes k-duality.

First take A₁=A⋉(T⊗_k D_k A), applying the lift in the dual
orientation. Its core is T₁=Hom_A(A₁,T). The layer satisfies
the dual hypothesis since T,A belong to C. As an A–B bimodule
T₁ is T⊕(A⊗_k B), using Hom_A(T,T)=B as a right B-module. The
new ideal on the left sends T₁ into T and kills T. On the right,
restriction of an A₁-endomorphism of T₁ to T is onto End_A(T),
with section given by coinduction. Its kernel sends T₁ into T
and kills T. Indeed the elements killed by the new left ideal
are exactly the maps A₁→T vanishing on the ideal, namely T.
Thus B₁=End_{A₁}(T₁)^op has the old semisimple quotient and T₁
has full left and right top, by projection to the extra summand.

Now take A₂=A₁⋉(D_k A₁⊗_k D_k T₁) in the original orientation.
The layer satisfies the hypothesis since D_k A₁,T₁ belong to
the right class. The core T₂=A₂⊗_{A₁} T₁ is, over A₁–B₁,

    T₁ ⊕ (D_k A₁⊗_k D_k B₁).

Here D_k T₁⊗_{A₁} T₁ is dual to the endomorphism space. Reduction
on endomorphisms is split by induction, with square-zero kernel
sending the first part to the second and killing the second.
The left ideal of the extension likewise kills the second part.
Hence the two tops remain full and the extra summand supplies
the full socles. The algebras on both sides remain split basic.
No choice of finite-field size is needed.

## Canonical implications

For the normalized pair, proving equality of the two one-variable
orders at 1 would settle the count. Formula (3) identifies the
entire joint limit with an incidence series for the bimodule top.
The fact that the variables arise from a common matrix space does
not force equal orders. For an arbitrary rectangular nonnegative
D with no zero row or column, the two specializations of this
incidence series can have different orders.
