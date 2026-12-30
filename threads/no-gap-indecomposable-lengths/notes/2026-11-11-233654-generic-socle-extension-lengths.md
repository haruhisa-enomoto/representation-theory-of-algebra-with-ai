# Generic socle extensions and consecutive large lengths

Date: 2026-11-11T23:36:54+09:00
Agent: Codex, constructing agent
Status: proved/agent; not independently audited or owner-checked. No novelty claim.

## Scope and statement

Work over an algebraically closed field k in any characteristic. Let A be
finite-dimensional split basic, I=ku⊂rad A with (rad A)I=I(rad A)=0,
and u=euf. Put B=A/I and S=S_e. For an indecomposable B-module Q use
the functors of the [socle-ideal realization](2026-11-11-230925-socle-ideal-subspace-realization.md):

    F(Q)=Ext¹_A(Q,S)*,
    H(Q)=im[Hom_B(Q,S_f)*→F(Q)].

Suppose F(Q)≠0. Define the integers

    ℓ=l(Q),       f=dim F(Q),       h=dim H(Q),
    d=dim im[End_B(Q)→End_k(F(Q))].

The full endomorphism action is retained in d, including its radical.
No Hom-vanishing condition between S and Q is imposed. Neither finiteness
of B nor a semisimple extension layer is required for the result below.

**Theorem.** For positive integers r,t satisfying

    t≤hr,       ft>2dr,       fr>2t,                (1)

there is a nonempty open set of subspaces U⊂F(Q)^r of codimension t,
transverse to H(Q)^r, whose corresponding A-modules are indecomposable
of length ℓr+t.

Consequently, if

    f²>4d   and   fh>2d,                           (2)

A has indecomposables of every integer length N greater than

    (ℓ+a)(ℓ+b)/(b−a),
    where a=2d/f and b=min(f/2,h).                 (3)

Condition (2) says precisely that a<b. This is an explicit sufficient
criterion for consecutive large lengths. It is not a universal extraction
theorem, and it leaves a finite initial range.

## 1. The effective local algebra

Let R be the image of End_B(Q) on F(Q). Since Q is indecomposable and k
is algebraically closed, End_B(Q) is local with residue field k. Its
action kernel is a proper ideal (F(Q)≠0), hence lies in its radical.
Therefore R is local, has residue field k and dimension d, and the
action kernel is nilpotent. The induced map on r×r matrix algebras has
nilpotent kernel, so it is onto on unit groups as well.

For an allowed subspace U⊂F(Q)^r, Claim 33 and this quotient show that
indecomposability of its A-module is equivalent to locality of

    {g∈M_r(R):gU⊂U}.                              (4)

In particular the full radical action has not been discarded. The
additional kernel between middle-module maps and quotient maps is the
square-zero ideal already identified in Claim 33.

If the resulting A-module decomposes nontrivially, its quotient by IM
decomposes as Q^r=Q^{r₁}⊕Q^{r₂}, where r₁,r₂>0. A summand with zero
quotient would satisfy M'=IM'=I²M'=0, so cannot occur. After a change
of basis in Aut_B(Q^r), the associated subspace splits as U₁⊕U₂.
The effective change of basis is an element of GL_r(R), and conversely
all such effective changes lift. Thus decomposable subspaces are covered
by the finitely many splitting types

    r=r₁+r₂,       t=t₁+t₂,
    r_i>0,         0≤t_i≤h r_i.

Each U_i has codimension t_i in F(Q)^{r_i}. Considering binary
decompositions is sufficient, even if a module has more summands.

## 2. Dimension of the decomposition loci

The allowed subspaces form a nonempty open subset X_(r,t) of the
Grassmannian of codimension-t subspaces in k^{fr}: transversality to
H(Q)^r is open, and possible precisely when t≤hr. Hence

    dim X_(r,t)=t(fr−t).

Fix one splitting type. Acting on split subspaces with GL_r(R) gives
a constructible locus of dimension at most

    dr²−dr₁²−dr₂²
      +t₁(fr₁−t₁)+t₂(fr₂−t₂).                    (5)

Indeed GL_r(R) is open in M_r(R), so has dimension dr². The subgroup
GL_(r₁)(R)×GL_(r₂)(R), of dimension dr₁²+dr₂², acts within every fiber
of the parameterization, acting freely on its GL_r(R) coordinate.
This proves the subtraction in (5); no assertion that these are the
whole fibers is needed.

Define

    q(x,y)=d x²+y²−fxy,
    B(v,w)=q(v+w)−q(v)−q(w).

The dimension of X_(r,t) minus (5) is

    −B((r₁,t₁),(r₂,t₂)).                          (6)

For completeness, put σ=r₁/r and τ=t₁/t. Direct expansion gives

    B((r₁,t₁),(r₂,t₂))
      =σ(1−σ)r(2dr−ft)
       +τ(1−τ)t(2t−fr)
       −frt(σ−τ)².

Under (1), this is strictly negative: 0<σ<1 and 0≤τ≤1.
Thus each decomposition locus has closure of smaller dimension than
the irreducible variety X_(r,t). There are finitely many splitting
types, so their closures cannot cover it. Their complement is a
nonempty open subset of indecomposable objects. Claim 33 gives their
actual A-module length ℓr+t, proving the first assertion.

This is an elementary orbit-dimension construction in the full subspace
problem. Its use of a negative polar form is related to the
[hereditary-species dimension argument](2026-10-12-143834-valued-species-local-algebras-and-weighted-lengths.md),
but here the group is GL_r(R) for a possibly nonsemisimple local algebra
and transversality imposes the additional bound t≤hr.

## 3. Every sufficiently large integer is covered

Assume (2), and use a,b from (3). For a proposed length N choose an
integer r in the open interval

    N/(ℓ+b) < r < N/(ℓ+a).

The interval has length

    N(b−a)/((ℓ+a)(ℓ+b)),

which exceeds one under (3). Such a positive integer r therefore exists.
Put t=N−ℓr. Then a<t/r<b, so t is positive and satisfies all of (1),
including t<hr. The first assertion gives an indecomposable of length
exactly N.

The weight one of the semisimple kernel is essential in this arithmetic
step: choosing r fixes t as an integer automatically. There is no gcd
restriction or extrapolation from a bounded calculation.

## 4. The critical boundary is already present for the Kronecker algebra

Let A have two arrows a,b:1→2, I=kb, and B=A/I. Its indecomposable
B-modules are S₁,S₂ and P=(k --1→ k). For Q=S₁ the extension space
has dimension f=2, the ideal-action rank is h=1 and d=1. Thus f²=4d,
exactly outside (2). For Q=P one has f=h=d=1; for Q=S₂, F(Q)=0.
These values follow directly by lifting the two arrow maps in an
extension by S₂; changes of lift remove the a-coordinate for P.

Hence no indecomposable quotient type for this B satisfies (2), although
A is representation-infinite. The criterion is sufficient, not necessary.
Its failure at equality is substantive: for Q=S₁^r and t=r, the allowed
subspace problem is a single r×r matrix up to conjugation. For r>1 a
matrix with distinct eigenvalues gives a decomposable module, while a
single Jordan block gives an indecomposable. Generic dimension counting
cannot replace the latter special construction at the isotropic slope.

The affine E₇ kernel construction in the first campaign checkpoint is
one example of the additional exact construction needed at such boundaries.
No claim here asserts that every remaining minimal-infinite algebra has
a quotient type satisfying (2), or an affine configuration of that form.

## Canonical implications

The socle-ideal reduction now has an existential sufficient criterion
that uses the full endomorphism action and gives an explicit threshold
for all large lengths. It bypasses universal shortening of a chosen
module, which the [four-armed-star obstruction](2026-11-11-233200-simple-quotient-descent-obstruction.md)
refutes even for arbitrarily large faithful bricks.

The full campaign remains open. Universal extraction, the critical affine
boundary, and the finite initial range are not resolved by this theorem.
The argument is symbolic; no computation or data file was produced.
