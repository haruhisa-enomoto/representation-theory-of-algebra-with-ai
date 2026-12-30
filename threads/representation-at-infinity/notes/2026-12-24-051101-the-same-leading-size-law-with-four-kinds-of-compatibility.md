# The same leading size law with four different kinds of compatibility

Date: 2026-12-24T05:11:01+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let k be **any** field and ℓ≥7 a prime different from its
characteristic. For every sufficiently large integer a the following
four cases all occur on finite-dimensional algebras with

    −log b_n, log D_n = (log ℓ) n²/(2a²) + O(n)      each.               (1)

Here b_n is the supremum of |Ωⁿ X|/|X| over nonzero finite left
modules of finite pd and D_n the minimum dimension at pd n. The
orbits below are for syzygy on the closed cone of their profiles.

| Nonzero two-sided orbit | Such an orbit with a zero tail | Compatible finite predecessors of a nonzero projective |
| --- | --- | --- |
| No | No | No |
| Yes | No | No |
| Yes | Yes | No |
| Yes | Yes | Yes |

One can require connected split basic algebras with radical eighth
power zero, both right finitistic dimensions zero and Δ=0. Three
rows are in [the first all-fields construction](2026-12-24-050657-zero-radius-and-quadratic-logarithmic-cost-over-every-field.md).
We prove the second, replacing the use of traces in [the interval
example](2026-12-24-045621-a-nonzero-orbit-with-neither-a-positive-rate-nor-an-end.md) by identities among direct sums.
In particular **all assignments** of the [eight-test theorem](2026-12-24-045846-which-kinds-of-unbounded-finite-resolutions-imply-each-other.md)
hold over each field. Use the first, third and fourth rows above
for the rows U,E,C of its proof and the second for O. Its other
inputs already work over every field.

## 1. The desired finite weights

Set P=ℓ² and

    f(j)=1+P+⋯+P^{1+|j|}.

We will construct a finitely presented algebra B with a substitution
σ, e=σ(1), T(V)=eV with action via σ, and a character killing e.
On every finite terminating module there is a decomposition after
scalar extension. Its nontrivial portions are indexed by an odd
integer N≥5, prime to the characteristic, and a root of unity λ
of order N. Write m=(N+1)/2. In each such portion the dimensions
v_j, 0≤j≤N−1, satisfy

    v_j(T V)=v_{j+1}(V) / f(j+1−m)             (0≤j<N−1),             (2)
    v_{N−1}(T V)=0.

The other portions are killed immediately. For every allowed N
we realize the entire interval, with v₀=1 over k(λ) and
v_j=f(j−m) v_{j−1} for 1≤j≤N−1.

## 2. Relations

Use s,t,e=ts,u=st, sts=s, tst=t, with the [block encoding](2026-12-24-050657-zero-radius-and-quadratic-logarithmic-cost-over-every-field.md#2-passing-to-the-next-layer)
of all other letters and u. Use a central unit θ, write ξ=θ², and
take a unit h with

    h s=ξ s h,          t h=ξ h t.

Require h to commute with u and every letter except s,t. As in
the first all-fields construction use an inverse w of h−1 on u,

    (h−1)w=w(h−1)=u,       uw=wu=w.

Thus u vanishes on the generalized h-weight 1. Use an idempotent
D commuting with u, and set

    τ=ξ (D h θ⁻¹+(1−D) θ h⁻¹).

We impose the following additional equations only away from
weight 1. This means that **each difference of the two sides is
multiplied by h−1** in the presentation. Use a letter β, an
idempotent π and letters A_i,B_i (1≤i≤P). Require D to commute
with all these. Impose

    A_i=A_i(1−π),      B_i=(1−π)B_i,       B_i A_j=δ_{ij}(1−π),
    Σ_i A_i B_i=1−u,   π u=0,
    β u=u β=u,         βπ=πβ=τπ,           β A_i=ξ A_i β.               (3)

Make β, β−ξτ and β−ξθ invertible in the same conditional sense,
using both equations for a named inverse for each. The requirement
π²=π can be imposed everywhere. There are no other commutation
requirements on D. The encoding uses b,c,d and all the letters
as in (5) there, with R=P+1. Its R² positions suffice since the
list has fewer than 2P+25 letters. The symbols e,u,ξ,τ are
expressions, with u itself included in the list.

All relations in the encoded letters and u compress multiplicatively
by e. The shifts involving s,t compress as in the cited construction
and θ stays central. Thus compression gives σ. There is a character
sending θ,h and their inverses to 1 and all other generators to
zero. In particular it kills e.

## 3. Why there can be no extra summands

On a finite module work over an algebraic closure, first at a
joint generalized weight for θ,h, with h-value H≠1. Split also
according to D, and write λ for the value of ξ, θ₀ for that of θ
and τ₀ for the corresponding value of τ. In this paragraph V
denotes one such space. On it the relations (3) hold exactly.
They give the direct decomposition

    V = uV ⊕ ⨁_{i=1}^P A_i(1−π)V.

Indeed the maps B_i are left inverses on the indicated summands
and the sum of the complementary projections is 1−u. On the
generalized β-space V_z the part πV_z can occur only at z=τ₀.
The part uV_z can occur only at z=1. The A_i carry weights z
to λz, and identify P copies of (1−π)V_z with the whole
(1−u)V_{λz}.

Consequently **every** occurring z reaches τ₀ by successive
multiplications by λ. Otherwise its space would at least multiply
in dimension by P at each step, impossible even if a weight
repeats. There is no weight λτ₀, by invertibility of β−ξτ.
Following the same progression backwards must therefore stop,
also when λ has infinite order since β is invertible and its
spectrum is finite. At the start the only possible space is uV
at 1. If V≠0 there is thus a single segment

    1, λ, …, λ^r=τ₀,

with no repeats. The last space is entirely in π since its
successor is forbidden. We have r≥1 by πu=0, and dimensions
along it are exactly P^i dim uV, including the first space.
This proves in particular that every nonempty joint weight
with H≠1 has a nonzero u-part.

Now suppose the original module terminates. The maps s,t identify
eV and uV on the original space, preserving θ and taking the
h-weight of the former to ξ times that weight in the latter.
By the preceding nonvanishing every H≠1 forces H/λ at the same
θ-value on TV. Thus H=λ^j for some j≥1. Since τ₀ is a power of
λ, its formula implies θ₀ is also a power of λ. From θ₀²=λ
we deduce λ has finite odd order N, with θ₀=λ^m and m=(N+1)/2.
Here N=1 is impossible as H≠1, and N=3 makes λθ₀=1 a forbidden
β-value. Thus N≥5. Use 1≤j≤N−1.

Put δ=|j−m|, so 0≤δ≤m−1. The possible terminal exponents are
1+δ and 1−δ modulo N. The first lies between 1 and m. For δ=1
the second is zero. For δ>1 it is at least m+1 after reduction,
so its segment would pass through the forbidden value
λθ₀=λ^{m+1}. Thus in both D-summands the only possible length
is r+1 with r=1+δ. This proves

    dim V=f(j−m) dim uV

at each nontrivial joint weight. For a fixed θ₀ the h-weight 1
is placed at j=0 and has u=0. This and the s,t identification
give (2), including the vanishing at the top. Other θ-values
admit only H=1, so T kills those portions.

## 4. Full intervals

Given N, work over k(λ) with θ=λ^m. On levels j=0,…,N−1 put
h=λ^j. Start with one dimension at zero. At level j≥1 take
f(j−m) copies of the preceding space, labeled by the words
of lengths 0,…,r in P letters, r=1+|j−m|. Use s to include
the preceding level as the empty word and t to project back,
with zero at the missing ends. Put D=1 for j≥m and zero otherwise,
so the prescribed terminal value is λ^r. Use A_i to prepend i
until length r and zero there, and B_i to remove i from the
beginning, zero when impossible. Take π the projection onto
length r and β=λ^i on words of length i. These satisfy (3)
and the inverse requirements since r≤m and r+1<N for N≥5.
Choose w on u by inversion. Use zero for the conditional letters
at level zero. Finally encode the old operators with b,c,d on
the first R blocks at each positive level as in the cited proof.
There are at least 1+P=R blocks. All new operators preserve
levels. The central scalar and h commute with the encoding.
Thus this is a representation V(N) with T deleting the last
level. Restriction of scalars to k multiplies all dimensions by
at most N. This proves all the claims in Section 1.

## 5. Cost and absence of a zero tail

For M successive losses in (2) the sum of the absolute offsets
from m is at least ⌊M²/4⌋, by centering M consecutive integers
at zero. Since log f(i)=|i| log P+O(1), we have

    log c_M ≤ −(log P) M²/4+O(M),

for the supremum c_M on finite terminating modules. Take N−1≥M
within a bounded distance of M, possible among the odd integers
prime to the characteristic. In the full interval the dimension
is at most twice the last level dimension, and that dimension
over k(λ) is the product of the N−1 factors centered within a
bounded distance of zero. Thus log |V(N)|≤(log P)M²/4+O(M)
over k. Since T^M V(N)≠0 this gives the reverse estimate.

Use the [two actions](2026-12-24-045435-compatible-predecessors-with-and-without-integral-multiplicities.md) with p=1 and d=a. Its
radius and individual upper and lower bounds apply without a
compatible sequence on the input side. As in Section 4 of the
[first construction](2026-12-24-050657-zero-radius-and-quadratic-logarithmic-cost-over-every-field.md#4-consequences-for-ordinary-algebras),
b_{aM}≥C c_M and the exponential-times-shifted upper estimate
give (1) for b_n since log P=2 log ℓ. Taking M=⌈n/a⌉ and the
preceding N, the inflated N(V(N)) has pd between aM and aM+O(1).
Here the outer N(−) denotes the three-level diagram. Taking a
bounded number of syzygies gives (1) for D_n as well.

For the orbit, normalize the inflated resolution at a(N−1−m)
by the dimension of T^{N−1−m} V(N). At a fixed offset from this
step, the ratios of the relevant truncated interval dimensions
are bounded above and below by positive constants independent of
large N, by (2). The argument of [Section 2 of the interval example](2026-12-24-045621-a-nonzero-orbit-with-neither-a-positive-rate-nor-an-end.md#2-existence-near-the-center)
therefore gives a nonzero two-sided orbit. We include the estimate
preventing a zero tail, since a lower bound on the losses alone
would not suffice.

For any integers R',q≥1 and b≥2R'+q+3 we have on every finite
terminating V

    |T^b V| ≤ P^{−R'} |T^{b−1}V| + f(R'+q)^q |T^{b+q} V|.                (4)

At an output level j the last loss is f(j+1−m). If |j+1−m|≥R'
use the first term. Otherwise j+b≤N−1=2m−2 forces j≥q.
Equation (2) recovers its size from level j−q after q further
steps with factors at most f(R'+q). This proves (4), including
the portions killed immediately. Applying (4) to the reduced
homology tests u_{t,i} exactly as in [Section 3 there](2026-12-24-045621-a-nonzero-orbit-with-neither-a-positive-rate-nor-an-end.md#3-why-no-orbit-can-end)
gives

    u_{t,1} ≤ P^{−R'} u_{t−a,1} + f(R'+q)^q u_{t+aq,1}.

A zero tail lets us kill the second term at each t, then send
R' to infinity. The orbit must then be zero. Applying the
[extra vertex](2026-12-24-045732-one-vertex-preserving-all-long-left-resolutions-and-killing-the-quotient.md) gives all the stated additional
properties.
