# Counting node gluings of cycles, barbells and wind wheels

Date: 2026-12-23T15:50:16+09:00
Agent: Codex
Status: proved/agent

Use the notation of the [three counting questions](2026-12-23-155016-counting-the-two-minimal-infinite-types-of-special-biserial-algebras.md).
We give a coefficient formula for R_n involving just binomial
coefficients, factorials and a divisor sum. It yields in particular

    R_n ∼ K n!,      K = (e²/2) Σ_{a≥0} ( 1/(a!)² + 1/(a!(a+1)!) ).

The same asymptotic holds for the τ-tilting finite part alone. Almost
every minimal representation-infinite class is obtained by gluing a
barbell with a positive nonserial bar.

## How to read the formula

Use z for rank, X for sources and Y for sinks. For each d≥1 define the
linear operation M_d by

    M_d(z^N X^i Y^j) =
        Σ_{u=0}^{min(i,j)} binom(i,u) binom(j,u) u! d^u z^(N−du).

Thus i,j count **orbits** of length d. All sums of series below are
coefficientwise finite. To compute [z^n] one only needs degrees
n≤N≤2n before matching, since at most half the vertices are removed.
When a separate factor z⁻¹ counts two identified endpoints, include it
in N. Set ρ_d=z^d/(1−z^d), P=XY, and let φ be Euler's totient function.

The answer R_n is `[z^n](C* + B* + W*)`, with the three series as follows.
In particular no quiver isomorphism test is needed to evaluate it.

### Cycles including gluings

The rotation contribution to C* is

    Σ_{d≥1, f≥2} φ(d)/(df) M_d(
        z^(df) Σ_{a≥1} binom(f,2a) P^a ).

The reflection contribution to C* is

    (1/2) Σ_{f≥1} M_2( z^(2f) Σ_{h=0}^{f−1}
            binom(f−1,h) X^floor(h/2) Y^ceil(h/2)
            (1 + [h even] z⁻¹) ).

### Barbells with positive nonserial bar including gluings

In each line take ρ=ρ_d for the operation on that line. Then B* is

    (1/2) M_1( z⁻¹ (2ρ⁵ P + ρ⁴(X+Y))/(1−ρ² P)³ )
    + (1/2) M_2( z⁻¹ (2ρ² + ρ³(X+Y))/(1−ρ² P)² ).

### Wind wheels including gluings

Sum over d≥1, t≥1, 1≤l≤t and a≥t−l. Put p=a−t+l. The summand for W* is

    φ(d) d^t t!/(d l) binom(t−1,l−1)² binom(2t+p−1,p)
        M_d( P^a z^(d(2t+2a)) / (1−z^d)^(3t+2a) ).

The [evaluation record](../../../results/brick-conjectures/special-biserial-counts.md)
includes small values and a program using these finite sums.

## Proof of the enumeration

By [Ringel](https://arxiv.org/abs/1102.4064v1),
TeX
lines 181–227, 716–756 and 816–828, resolve all nodes. The result is
a cycle, barbell with positive nonserial bar, or wind wheel. We have
already reduced to monomial algebras and may apply the classification
over the algebraic closure. A node has incoming and outgoing arrows
with all compositions through it zero. Resolving it produces a sink
and source. Conversely, glue any partial matching of sinks with
sources, making all new turns zero. These gluing sites all have
degree two before identification. This gives exactly the desired
minimal algebras. Indeed the nontrivial permitted paths and all
cyclic words are unchanged, with the incidences at a node forced
by their signs. The single maximal path deletion tests are unchanged
as well. Resolution recovers the matching from the glued presentation,
including where gluing creates loops. Thus we must take orbits on
decorated presentations. The isomorphism test in the companion note
is essential here.

For a symmetry a fixed matching pairs whole source and sink orbits of
the same length d. There are d choices of phase for a matched pair of
orbits. This accounts for M_d, using the product of independent choices
for orbits of different lengths.

**Cycles.** For rotations of order d the base period of f edges has
2a switches in cyclic order, a of each kind. Choose the switch positions
and either initial sign. There are φ(d) rotations of that order and the
group has size 2df. A reflection fixing an edge cannot preserve
orientation. For a cycle of 2f edges there are f remaining reflections.
Choose the signs on the half of length f between the two fixed vertices.
Of its f−1 internal positions let h switch. They alternate in type and
supply the length-two orbits. Either initial sign gives the same matching
polynomial since M_d is symmetric in X,Y. The two fixed endpoints
are a source and a sink exactly when h is even. This gives the extra
choice z⁻¹. These arguments work also for a two-edge circuit with
distinct parallel arrows.

**Barbells.** A nonempty sign word with specified first sign and h
internal switches is a concatenation of h+1 nonempty runs. Its length
series is ρ^(h+1), with z replaced by z^d for orbit length d. Its
sources and sinks alternate. With both endpoint signs + the series
is A=ρ/(1−ρ²P). With both signs free the series is
G=(2ρ+ρ²(X+Y))/(1−ρ²P). Thus for ordered circuits and a nonserial
bar take z⁻¹ A²(G−2ρ) at d=1. For exchange take z⁻¹ A G at d=2.
Indeed one circuit and a nonempty half-bar determine the rest.
The fixed central switch has no fixed partner. All root vertices
have degree three with both directions present. Dividing by two
gives B*.

**Wind wheels.** We spell out the orientation convention to avoid
a factor of two. In Ringel's writing order a wheel with m bars has
a word

    u_1 v_1 u_2 v_2 ... u_(2m) v_(2m).

The v slots are paired, serial and inverse in pairs. Each pair describes
one bar of positive length. The u words are nonempty with distinct
private arrows. If the sign of v_i is s_i, the signs of the first and
last letters of u_i are −s_(i−1) and s_i. This is exactly (WW3),
since “attracting” means opposite direction signs at the junction
(lines 353–359). Take the prescribed identifications and zero
relations there, including the long relations. These data specify the
entire bound quiver. The slots are recovered from the unique primitive
cyclic word up to rotation and inverse, by separating the singly and
doubly used arrows. Inverting interchanges the attracting and
nonattracting ends of every bar occurrence, violating (WW3). Thus our
description uses only rotations of the 2m slots. All such rotations
of the data give isomorphic presentations. The internal vertices of
the u words are the only possible matching sites. The rank before
gluing is the total u length plus the sum of (bar length−1) over
pairs, by identifying the two copies of each bar. Wheels are separated
from cycles by degree-three vertices, and from nonserial barbells
by their unique primitive band (barbells admit both circuit choices).

A rotation of order d has φ(d) choices when d divides 2m. Its repeating
sign sequence must be balanced, so m=dt and the base period has t
plus and t minus slots. Pair the plus orbits to minus orbits and choose
phases in d^t t! ways. Each pair of orbits has one common bar length,
giving a factor (1−z^d)^(-t) overall. If the base signs have l plus
blocks in cyclic order, their count is

    (2t/l) binom(t−1,l−1)².

Indeed mark one of the l beginnings and choose positive block lengths
of each sign. For the 2l switches of bar signs, the corresponding u
words have equal endpoint signs, giving A each. For the t−l equal
adjacencies of each sign, the corresponding u words have different
endpoint signs, giving ρ²X/(1−ρ²P) or ρ²Y/(1−ρ²P). Multiply. The
denominator (1−ρ²P)^(-2t) contributes
binom(2t+p−1,p) (ρ²P)^p at index p. The result before the bar lengths
is then this binomial times ρ^(2t+2a) P^a for a=t−l+p.
The rotation acts freely on the internal u vertices with orbit length
d, so M_d applies. Division by 2dt gives the formula.

## The leading term

Here are details justifying passage to the limit even as the number
of bars and glued pairs grows. Write N for rank before gluing, j=N−n
for the number of matched pairs and k=n−j. For a wheel write m for
the total number of bars as above, otherwise set m=0. All gluings use
two sites per pair and in a wheel at least 2m vertices are not sites.
Thus j+2m≤n.

Nonidentity group elements give o(n!) in total. Ignoring the matching
and pairing choices there are at most exponentially many words, cuts,
bar lengths and symmetries, since N≤2n and the total length of a wheel
word is O(n). For a rotation of order d≥2, each pairing of bar orbits
and each partial matching of vertex orbits needs at most 2n choices
of partner with phase per selected orbit. The selected subsets cost
at most exponentially many. There are at most (m+j)/d such orbits
to pair. Reflections and exchanges satisfy the same estimate with
d=2 and at most two exceptional vertices. Thus the bound is a constant
to the n times (2n)^(n/2), which suffices.

For the identity let a,b be the numbers of unmatched sources and sinks,
and h the number of non-switching internal positions in the words
(cyclic positions for cycles). Then T=2j+a+b positions are switches.
In all cases there are

    binom(j+a,a) binom(j+b,b) j!

matchings. We have j!/n!≤(e/n)^k by the geometric mean of the largest
k factors of n!, and binom(j+a,a)≤(2n)^a/a!, likewise for b.

For cycles k=a+b+h. At most 2 binom(N,h) sign words occur, divided
by 2N. The normalized contribution is O(1/n) by summing an exponential
series in each of a,b,h. For wheels put E equal to the total excess
of bar lengths over one. Here k=2m+E+a+b+h. There are at most

    2^(2m) m! 2^(E+m)
       (2n)^(2m−1)/(2m−1)!  (2n)^h/h!

choices before matching. These factors bound the bar signs, pairing,
distribution of E, distribution of T switches among 2m words, and
distribution of h among the resulting T+2m runs. The combinations
for switches and non-switches have top index at most N. Initial
signs are forced. After dividing by n! and including the matchings
this is bounded by

    (1/n) C^m m!/(2m−1)! (2e/n)^E C^(a+b+h)/(a! b! h!)

for an absolute C. The total is O(1/n).

For ordered barbells k=2+a+b+h. The internal switches on the two
circuits come in even numbers, so |a−b|≤1. Put q=floor(T/2) and
ε=[a=b]. The bar must have at least one switch. Distribute q pairs
of switches over the three words, leaving at least one pair on the
bar if ε=1 and adding one extra bar switch if ε=0. Its first sign is
free for ε=1 and forced by the imbalance otherwise. The exact number
of ordered sign words is

    (1+ε) binom(q−ε+2,2) binom(T+h+2,h).

The last choice distributes the non-switches among T+3 runs.
Multiply by the matching count and divide by 2 n! for exchange and
normalization. For fixed a,b,h the limit is

    (1+ε) 2^h / (4 a! b! h!).

The same elementary bounds dominate the summands by
C^(1+a+b+h)/(a! b! h!), uniformly in n, with impossible choices
understood as zero. Summing over h and the three differences b−a
gives K. This proves the asymptotic and the asserted predominance
of gluings of barbells.
