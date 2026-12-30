# Counterexamples to strong differential compatibility

Date: 2026-11-04T22:00:11+09:00
Agent: /root (Codex)
Status: proved/agent. These are explicit algebraic proofs, not an exhaustive
computational search, and have not been independently audited or owner-checked.

## Questions and conventions

Let A be a finite-dimensional nonpositive dg algebra over a field k. A
homogeneous multiplicative basis B has products bc in B∪{0}, contains a
complete set of primitive orthogonal identities, and respects their corners.
Call it normed when B∩J^r is a basis of J^r for every r, where J is the
ordinary radical of the total underlying algebra. The examples below have
homogeneous, differential-stable radicals. Multiplication is written in
travel order and the differential ∂ has degree +1:

    ∂(uv)=(∂u)v+(-1)^|u| u(∂v).

The strong conditions under examination are

    ∂b∈B∪{0};
    ∂b∈B∪(-B)∪{0};
    ∂b∈{λc : λ∈k, c∈B}.

The last allows every scalar and is the weakest of these three. Two further
conditions allow sums: every differential coefficient is in {0,1}, or every
coefficient is in {0,1,-1}. Multiplication remains unsigned and normed.

We distinguish a basis of the given dg algebra from existence of such a basis
on some finite-dimensional dg algebra quasi-isomorphic to it. Both negative
examples below have good models in their quasi-isomorphism classes. They
therefore refute the first quantifier, not the second.

## 1. A quadratic differential which cannot have a single basis output

Take the graded quiver

    0 --a--> 1 --b--> 3
    0 --c--> 2 --d--> 3
    0 -------h------> 3

with a,b,c,d in degree zero and h in degree -1. Let A be its ordinary
graded path algebra and set

    ∂h=ab+cd,       ∂a=∂b=∂c=∂d=0.

There are no relations and no paths of length three. This is an
eleven-dimensional dg algebra: degree zero has the four identities, four
arrows and two length-two paths; degree -1 is kh. Its differential is
quadratic and satisfies ∂J⊆J². Thus this example has no linear differential
on the arrow space J/J². This is the precise sense of minimality used here.

Its path basis is normed and multiplicative, and every differential
coefficient in that basis is 0 or 1. Nevertheless:

**Proposition.** Over every field, A has no homogeneous multiplicative basis
for which the differential of every basis element is zero or a scalar
multiple of a single basis element. Radical adaptation is not needed for
this nonexistence assertion.

**Proof.** First use the displayed primitive identities. Each of the four
degree-zero arrow corners is one-dimensional. Hence the basis vectors there
are nonzero scalar multiples of a,b,c,d. Their products force a nonzero
multiple of ab and a nonzero multiple of cd to be distinct basis vectors.
These exhaust the two-dimensional degree-zero corner from 0 to 3. The
degree-minus-one corner is one-dimensional, so its basis vector is a
nonzero multiple of h. Its differential has nonzero coefficients on both
of those degree-zero basis vectors, a contradiction.

Allowing a different complete set of primitive identities does not help.
The degree-zero algebra is a split basic finite-dimensional path algebra.
Any such set is conjugate, up to permutation, to the displayed set by a
degree-zero unit. All degree-zero elements are closed, so this conjugation
is a dg automorphism and carries a hypothetical basis to the situation
already excluded. ∎

### Cohomology and finite representation type

The differential kh→k ab⊕k cd is injective, and the projection

    A → D := kQ/(ab+cd),

which kills h, is a quasi-isomorphism. Here Q consists of the four
degree-zero arrows. The ordinary algebra D has dimension nine. Rescaling c
by -1 identifies it with the commutative-square algebra kQ/(ab-cd), in
every characteristic. The latter has its usual unsigned multiplicative
basis: identities, arrows, and the common length-two path.

We give a direct proof of finite representation type, so this hypothesis
does not depend on a numerical search or a classification citation. A
right module over the commutative-square algebra is a diagram

    U --f--> V --p--> Z
    U --g--> W --q--> Z,          pf=qg=t.

Choose U₁⊆U on which t is an isomorphism onto im t, and a projection
π:Z→im t. The maps from U₁ into U,V,W,Z given by inclusion, f, g, t form
a constant-square subrepresentation of rank rank(t). It is a direct
summand: with r_Z=(t|U₁)^(-1)π, take

    r_V=r_Zp,   r_W=r_Zq,   r_U=r_Zt.

These define a retraction onto that constant-square representation. The
complement satisfies pf=qg=0.

For this complement put R_V=im f and R_W=im g and choose complements
V=R_V⊕V' and W=R_W⊕W'. Since pR_V=qR_W=0, the representation is a direct
sum of a representation on the outward star 0→1,0→2 and one on the inward
star 1→3,2→3. Each three-vertex star has exactly its three vertex simples,
two edge representations and one full-star representation as
indecomposables. This follows by choosing simultaneous bases for the two
kernels in the outward case; the inward case is dual. For example, split
the source into the intersection of the two kernels, their separate
complements, and a common complement, then split off target cokernels.

After identifying repeated vertex simples, D therefore has exactly eleven
indecomposables: four simples, four edge representations, the two full
stars, and the constant square. All are thin, with nonzero arrow maps
normalized to one, and their distinct supports distinguish them.

Consequently C₁(A)≃mod D is representation-finite. This example is
cohomologically 1-truncated, and its chain algebra is concentrated in
degrees -1 and 0. No assertion about C₂(A) is needed for this witness.

## 2. A seven-dimensional example in the quasi-isomorphism class of k

Let

    R = k⟨x,h⟩/(all words of length three),
    |x|=0, |h|=-1,      ∂h=x, ∂x=0.

The length-three ideal is differential-stable, and ∂²=0. The word basis is

    degree 0:   1,x,x²,
    degree -1:  h,xh,hx,
    degree -2:  h².

The complete nonzero differential table is

    ∂h=x,   ∂(xh)=x²,   ∂(hx)=x²,   ∂(h²)=xh-hx.

Thus the augmentation R→k is a quasi-isomorphism: the kernel in degree -1
is k(xh-hx), which is exactly the image of the injective differential from
degree -2, and the image in degree zero is kx⊕kx². These statements hold
also in characteristic two.

Over an algebraically closed field, C_d(R) has exactly d indecomposables
for every d≥1, corresponding to k,k[1],...,k[d-1]. Indeed a dg
quasi-isomorphism induces an equivalence of derived module categories by
extension and restriction of scalars; restriction preserves underlying
cohomology, so it identifies these windows. Complexes of vector spaces
split into their cohomology and contractible summands. In particular d=3
also makes the displayed chain algebra itself concentrated in [1-d,0].

**Proposition.** Over every field R has no homogeneous multiplicative basis
whose differential sends each basis element to zero or a scalar multiple
of a single basis element. This again needs no radical-adaptation hypothesis.

**Proof.** A homogeneous basis must contain an element

    u=αh+βxh+γhx,       α≠0.

Then u²=α²h²≠0, so multiplicativity makes u² a basis vector. Put
v=∂u=αx+(β+γ)x². Under the proposed differential condition v=λb for some
basis vector b and λ≠0. But

    vu=α²xh,       uv=α²hx

are nonzero and independent. Since bu and ub are nonzero products of basis
vectors, they are distinct basis vectors. The Leibniz identity now gives

    ∂(u²)=λ(bu-ub),

with two distinct nonzero basis coordinates, a contradiction in every
characteristic. ∎

The word basis already has differential coefficients in {0,1,-1}. Hence
the failure is the single-output condition, even after arbitrary changes
of homogeneous multiplicative basis; it is not failure of a sparse signed
linear differential.

## 3. Unsigned sums also fail outside characteristic two

**Proposition.** If char k≠2, R admits no homogeneous normed multiplicative
basis in which every differential coefficient belongs to {0,1}. If
char k=2, its word basis does satisfy this condition.

**Proof.** Write J=(x,h), so J² is the span of the length-two words and
J³=0. For a homogeneous normed basis, its degree-zero vectors are

    1,  s=λx+μx²,  t=νx²,       λν≠0.

This follows from adaptation to J and J². Choose a degree-minus-one basis
vector u=αh+βxh+γhx with α≠0. In the expansion ∂u=A s+B t the coefficient
A is nonzero. The assumed coefficient restriction forces A=1.
The products tu and ut vanish, whereas su and us are nonzero independent
vectors and therefore distinct basis vectors. Also u² is a nonzero basis
vector. Consequently

    ∂(u²)=su-us.

Its coefficient -1 is neither 0 nor 1 when char k≠2, a contradiction.
In characteristic two the displayed word differential table proves the
positive assertion. ∎

This separates signs in multiplication from signs in the differential:
R has an unsigned normed multiplication table in every characteristic,
but outside characteristic two its differential cannot have an unsigned
0/1 table in any homogeneous normed multiplicative basis.

## 4. Scope of the refutations and a nonformal positive control

Both examples have finite-dimensional models with zero differential and
normed multiplicative bases: D for A and k for R. Thus even adding
∂J⊆J² does not rescue the assertion about every given presentation, while
the corresponding existence question after changing dg model remains open.
No counterexample to that latter assertion is claimed.

Nor does single-output differential compatibility itself force formality.
The retained five-dimensional example
over an algebraically closed field of characteristic two has

    Λ=k⟨x,h⟩/(x³,hx,h²,x²h),   |x|=0, |h|=-1,
    ∂h=x²,   ∂x=0.

Its basis {1,x,x²,h,xh} is homogeneous, normed and multiplicative, with
only ∂h nonzero on basis vectors. The radical square is span{x²,xh} and
the radical cube is zero. The singleton triple Massey product of [x]
with itself is {[xh]}≠{0}, so this is nonformal. The earlier note proves
that its two-layer window has eight indecomposables. The current test uses
that retained result and does not independently audit its finite-type proof.

The present evidence therefore suggests distinguishing two continuing
questions: finite models with single-output differentials, and finite models
with differential coefficients 0,±1. Neither general existence assertion
is established or refuted here. Requiring a basis on every original
presentation, or forbidding negative differential coefficients on every
original presentation outside characteristic two, is already refuted.

## Search and evidence scope

The search began with the explicit Leibniz obstruction and then sought
examples in the required finite-window setting. The two constructions and
all-bases arguments above are symbolic proofs, not sampled basis searches.
No QPA computation, certificate program, or data file was needed or produced.
No minimal-dimension assertion is made.

A local reference-catalog check and focused public searches for
`"differential" "multiplicative basis" algebra` and
`"dg algebra" "multiplicative basis"` on 4 November 2026 did not identify
an exact theorem or previously stated version of the tested definitions.
This was a bounded terminology check, not an exhaustive literature or
priority audit. None of the returned snippets is a mathematical dependency
of these proofs.
