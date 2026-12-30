# Syzygy multiplicities force regular-module Ext for the core

Date: 2026-11-18T10:35:34+09:00
Agent: /root
Status: proved/agent. No independent audit or owner check.

Work over the complex numbers. Let T be the relative injective
cogenerator of a contravariantly finite resolving C in mod A.
In particular Ext^q(T,T)=0 for q>0. All syzygies and projective
resolutions use ambient projective covers. Write b_n for dim P_n
in the minimal projective resolution of T and e_n for dim Ext_A^n(T,A).

Suppose there are only finitely many nonprojective indecomposable
isoclasses among all summands of Ω^j T, for j sufficiently large.
Equivalently the finiteness holds over all j, since a finite prefix
adds only finitely many types. Then there are constants D ≥ 1 and K
such that, for all n>D,

    b_(n+1) ≤ K (e_(n-D+1) + ... + e_n).

Conversely e_n ≤ (dim A) b_n for all n. In particular the two sequences
have the same exponential growth rate (limsup of n-th roots) and the
same polynomial complexity (least integral polynomial growth bound,
with zero complexity for eventually zero sequences). If T has infinite
projective dimension, every sufficiently late interval of D consecutive
degrees contains nonzero Ext from T to A. This bounds gaps even when
neither sequence is assumed eventually periodic.

## Proof

For an indecomposable nonprojective U occurring with multiplicity m in
Ω^n T, its coordinate projections give m linearly independent elements of
Ext^n(T,U), n≥1. In fact this Ext group is the cokernel of restriction
from Hom(P_(n-1),U) to Hom(Ω^n T,U). A nonzero scalar combination of the
m projections has a section from one of the U summands up to an invertible
scalar. If it extended to P_(n-1), composing with that section and the
kernel inclusion would split U off a projective. Thus no such combination
is zero in Ext.

Choose for every nonprojective type U one occurrence as a summand of
Ω^j T, and let D be at least one and at least all the chosen j. For n>D
and j>0 the projective-cover sequences, starting with Ω^j T, give

    dim Ext^n(T,Ω^j T)
      ≤ dim Ext^(n-j)(T,T) + sum_(a=0)^(j-1) dim Ext^(n-j+1+a)(T,P_a).

The first term is zero. For j=0 the left side itself is zero. Each P_a is
a summand of a fixed finite sum of copies of A, so the displayed bound
is at most a constant times the stated window of regular Ext dimensions.
By the independent projections this bounds the multiplicity of U in Ω^n T.

The projective summands of Ω^n T contribute nothing to Ω^(n+1) T.
For each remaining type U the projective cover of ΩU has fixed finite
dimension. Adding these dimensions with the multiplicities just bounded
gives b_(n+1) and proves the estimate. The reverse bound follows from
the cochain term Hom(P_n,A). Finite shifts and sums preserve the claimed
upper growth bounds in both directions. The proof only uses self-orthogonality
and the specified finite list; the category enters the counting conclusion
below. The eventual-vanishing argument is related to the classical
ultimately closed syzygy argument for ARC; the multiplicity estimate is
the point here.

## Application to counting and dimension symmetry

Suppose C has finite syzygy type at some *fixed* step h: there is a finite
module G with Ω^h C ⊆ add G. This ensures the preceding hypothesis for T
because Ω^(j-h) T belongs to C for j≥h. It also uniformly bounds
projective dimension on the objects of C having finite projective
dimension: their h-th syzygies are sums of the finitely many summands
of G having finite projective dimension. A zero h-th syzygy causes
no exception.

Under this hypothesis the following are equivalent:

1. Ext^n(T,A) vanishes on arbitrarily long intervals arbitrarily far out.
2. T has finite projective dimension.
3. The ambient projectives have finite injective dimension in C.

Indeed the estimate gives (1) ⇒ (2), since one late zero interval of the
indicated width makes the resolution terminate. Finite projective
dimension gives (1). For (2) ⇒ (3), form an add T-coresolution of A in C.
All its successive cokernels have finite projective dimension by the short
exact sequences, hence are bounded in projective dimension uniformly by
the preceding paragraph. If H is the bound, dimension shifting the first
H+1 coresolution steps gives

    Ext_C^1(Z_(H+1),Z_H) ≅ Ext_C^(H+1)(Z_(H+1),A) = 0,

where Z_0=A and 0 → Z_j → T_j → Z_(j+1) → 0 are the steps, T_j
relatively injective. Thus Z_H belongs to add T. This also proves
(3) for all projective summands. Conversely (3) gives eventual vanishing
of Ext_C^n(T,A)=Ext_A^n(T,A) and thus (1).

In these equivalent cases T is a classical tilting module: it is
self-orthogonal, of finite projective dimension and gives the displayed
finite coresolution of A. Hence its summand count equals s(A), also by
claim 12. In particular every finite-dimensional Iwanaga–Gorenstein
algebra of finite syzygy type satisfies PIC; finite left regular
injective dimension already suffices for the implication. Dually the
cosyzygy-finite condition on the right class gives the cotilting conclusion
under arbitrarily long late gaps of Ext_A^n(DA,T).

The argument does not force a gap in regular Ext. For example the
identification of finite projective and relative injective dimensions
leaves open the case when both are infinite. The numerical estimate
is a constraint in that case, not a resolution.
