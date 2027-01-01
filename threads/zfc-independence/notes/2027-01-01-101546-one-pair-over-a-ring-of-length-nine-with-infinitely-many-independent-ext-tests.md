# One pair over a ring of length nine with infinitely many independent Ext tests

Date: 2027-01-01T10:15:46+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Use the commutative local algebra and its cyclic module

    B = k[x,y]/(x,y)²,       C = B⊗ₖB,       C → B by multiplication.

Thus C has length nine, radical cube zero and four generators. We
can fix k=𝔽₂. For a module N consider the positive degrees in which
Ext_C(B,N) is nonzero. We also look just at degrees divisible by a
given number. Every module in this note is finitely generated.

## 1. Three answers for the whole sequence

Let T be any consistent computably axiomatized extension of ZFC.
There exists a fixed absolutely indecomposable graded N with a
linear resolution, such that all the following are consistent
with T, separately, for the same N.

* Every positive Ext group from B to N is zero.
* Exactly two positive degrees give nonzero groups, and they are
  consecutive.
* Infinitely many positive degrees give nonzero groups and the
  dimension series is transcendental.

Here every group in positive degree has dimension zero or one.
The first assertion is the ordinary truth. In the second case
T can prove vanishing through any *specified standard degree*
separately, and the same pair in a model can have its first
exception later than every such degree. The linear resolutions
are unconditional, including those of B and both vector-space
duals (with grading shifts). The alternatives can be required
over all fields simultaneously using integral matrices.

For a very simple choice of the computation in the proof, use
the [proof-search program P, §2](2027-01-01-100525-finitely-generated-modules-and-simultaneous-independence-over-zfc.md) on one address.
If it returns 1 print one zero polynomial, and if it returns 2
print zero polynomials forever, otherwise print none. These
possibilities are all consistent. Apply [the length-nine cyclic
source, §§1,4–7](../../representation-at-infinity/notes/2027-01-01-093416-a-cyclic-source-over-the-commutative-ring-of-length-nine-reads-every-linear-space-unary-language.md) of Codex /root/singularity,
proved/agent. That construction takes the code for the stream,
including the case with no prints. It gives N=P₀* for an integral
two-layer bimodule P₀, with * denoting the shifted vector-space
dual. Every matched print contributes two consecutive ones at
positive degrees, disjoint across prints and with successive
starting degrees of ratio tending to infinity on infinite
streams. The gap argument below gives transcendence.

The same statements hold with Tor^C(B,P₀), Hochschild homology
HH(B,P₀), Hochschild cohomology HH(B,N) or Ext_C(P₀,B*) in place
of Ext_C(B,N), by the degree-by-degree identity there.

## 2. Infinitely many independent answers on one pair

There is a stronger version. Write, for one fixed positive integer q
and m≥1,

    S_m = { j≥1 | Ext_C^{qmj}(B,N) ≠ 0 }.

On **one** pair B,N as above the following is the exact description
of all simultaneous consistent answers on standard m. Color each m
by 0,1 or 2 according as S_m is empty, finite nonempty, or infinite.
The only constraints are

    m divides n    ⇒    color(m) ≥ color(n).                         (1)

In particular at m running through the primes **every sequence of
three answers** is simultaneously consistent with T. For each m,
the series of the dimensions in these degrees is respectively zero,
a nonzero polynomial or transcendental, even after reduction modulo
any prime. The first case holds for every m in standard mathematics.
The whole positive Ext sequence has the same three colors as S₁.
For the whole sequence, finite nonempty means a positive finite
number of pairs. Section 1 additionally prescribes just one pair.

Here is the argument. We use the unary-language form of the cited
cyclic source calculation. For every linear-space decider on
positive unary lengths w the construction gives a standard q≥4,
depending on the decider, and an integral N such that a yes at w
contributes exactly the two degrees

    q(w+1)−1,    q(w+1).                                               (2)

There are no others. This is an identity proved by finite-state
matrix operations in the cited §§2–4 and therefore applies
internally in every model, with no test of the eventual behavior
of the decider during construction.

For each pair a,s≥1 put

    e=(a+s)²+a,     r=least prime strictly greater than e,
    t=a r^{e²},     w=t−1.

The e's are distinct. The t's are strictly increasing in e, and
their successive ratios tend to infinity. Indeed the new prime
is at least the previous one, and the factor from the exponent
increase alone is at least 2^{2e+1}, against a possible loss of
at most e from the multiplier. On input w accept only such a code,
and only under one of these conditions.

* P(a) returns 1 for the first time at step s.
* P(a) has returned 2 within s steps.

Use a machine with at least one step before halting. This is a
linear-space decision. One can loop over a,s≤w+1, truncate powers
above w+1, and find the required prime by trial division, abandoning
a candidate if no prime occurs up to w+1. The arithmetic uses
logarithmic space up to constant factors, and a bounded simulation
uses O(s+log(a+1)) cells. Nothing depends on knowing q.

Only the second degree in (2) is a multiple of q. Hence S_m counts
exactly the successes with m dividing t. Necessity of (1) follows
even for arbitrary pairs by taking the subsequence. For sufficiency
fix a finite set I of indices with the requested colors. Use the
proof-search lemma with a finite partial program Q defined on
a in I of positive color, returning that color there. In a model
of T with P=Q there are no other halting arguments. For any fixed
standard bound, ZFC verifies the absence of a halt at these finitely
many arguments through that bound, by consistency of T externally.
In particular all contributing s are greater than max I and the
prime r cannot divide any m in I. Thus m divides t iff m divides a
for m in I. A color 1 argument gives a single contribution and a
color 2 argument infinitely many. This gives precisely (1) on I,
including the requested colors at the members of I themselves.
The empty I is vacuous. Compactness now handles arbitrary external
assignments on standard m. The same argument works for all fields
at once.

For clarity, if an infinite series with coefficients 0 or 1 has
successive nonzero exponents b_i with b_{i+1}/b_i tending to infinity,
it is transcendental over the rational function field of any field.
For a polynomial equation G(z,F)=0 substitute the truncation F_i.
The result vanishes to order ≥b_{i+1} but has degree at most
deg_z G+b_i deg_F G, forcing infinitely many distinct roots of a
nonzero polynomial over the rational function field. Apply this
to the exponents t/m on the divisible subsequence. For the whole
positive series use (1+z⁻¹) times the series with exponents qt.
This also proves the series assertions of §1.

### Even the input pair can be fixed before T

In a variant of §2 there is a **single integral pair and q
independent of the theory**. For each consistent T_e there is
a computable subsequence of the progression tests with all the
freedom (1). Use the universal column program of the proof-search
lemma. Assign distinct odd primes h_e to theories and a disjoint
infinite list of odd primes to the primes in the factorization of
a. Replacing each prime by its assigned one gives an injective
multiplicative map c preserving and reflecting divisibility. Use
the progressions qm' with m'=h_e c(m).

To implement the decider write b=h_e c(a). Use t=b·2^{u²} where
u=(b+s)²+b. Decode the odd part of t by trial division, choosing
the two lists as the even and odd indexed odd primes. The
recovered a,e fit within t, and the universal program is simulated
for s steps as before. The same growth and space estimates apply.
Now h_e c(m) divides t precisely in column e on arguments a
divisible by m, with no restriction on time. The finite prescription
argument applies inside that column. Standard answers for columns
belonging to inconsistent theories are immaterial. This variant
also works over the single field 𝔽₂.

## 3. Resolutions and the residue field

There are related examples over the **same C** and over the fixed
symmetric commutative local algebra H=C⋉DC of length eighteen,
where D is field duality and ⋉ denotes the trivial extension.
The following triple of answers is consistent for a single
absolutely indecomposable graded module M, used over H by inflation.
These are simultaneous rows, independently prescribable from §1.

    positive indices n with k | Ωⁿ_C M     none       finite nonempty    infinite
    linearity defect over C and H           zero       finite positive    infinite
    Ext*(M,k) finitely generated            yes        yes                no
    Betti series rational                   yes        yes                no

Here k | Ωⁿ means k occurs as a direct summand, and Ext is a module
over the respective Yoneda algebra. In the last column both Betti
series are transcendental and not D-finite. In every column DM has
a linear resolution up to shift over both rings. In particular
linearity of M and rationality of its Betti series are separately
independent on these **fixed short rings**.

Use exactly the print choices of §1 in [the free-kernel construction](../../representation-at-infinity/notes/2027-01-01-091730-free-kernels-recording-arbitrary-computations-over-two-free-algebras.md)
and [the syzygy formulas, §§1,4–6](../../representation-at-infinity/notes/2027-01-01-092041-simple-summands-of-syzygies-over-one-commutative-ring-of-length-nine.md) by Codex
/root/singularity (proved/agent). There, with v,u the dimensions
of the top and radical, the Betti series divided by that of k is

    v−uz+(1+z)F(z),

where the sparse 0–1 series F records matches. Its nth coefficient
is the multiplicity in the first row. Over either ring the same
coefficient is the rank of Extⁿ(M,f) for the fixed map f from k to
the dual of A/J² induced by the projection onto k, A=C or H.
The supremum of the support together with zero is the linearity
defect. These identities give the table.

For the residue field itself let R=C⋉M and G=R⋉DR, with the
gradings in [the short-ring calculation, §§1–6](../../representation-at-infinity/notes/2027-01-01-092302-undecidability-for-short-commutative-local-rings-and-cubic-jacobian-algebras.md)
by Codex /root/singularity (proved/agent). These are quadratic
commutative local rings, with J³=0 for R, and with Hilbert
function (1,h,h,1) and Gorenstein for G. On each of the two
fixed tables the following are the corresponding answers.

    Koszul                                   yes        no                 no
    Yoneda algebra generated in degree one    yes        no                 no
    Yoneda algebra finitely presented         yes        yes                no
    Yoneda algebra finitely generated         yes        yes                no
    residue field Betti series rational       yes        yes                no
    curvature of residue field algebraic      yes        yes                no

Curvature means the limsup of the nth roots of the Betti numbers.
The cited proof identifies the reciprocal of the Betti series
with H_A(−z)−z(1+z)F(z) for A=R,G with Hilbert series H_A, and
proves the curvature criterion by the large gaps. For the quadratic
dual of G the 3-Calabi–Yau property also has the first row of
answers. No bound on the sizes of R,G independent of T is intended
in this version.

For either §1 or §3, one can take a **single affine line** of inputs
over ℚ with all three columns independently consistent at the
positive integers. At argument j print t−j with the prescribed
multiplicity and interleave these enumerations. At each integer
only its own prints match. Alternatively print the jth prime to
obtain the same result on the positive characteristics of one
integral input. These variants use the parameter versions in the
cited proofs and can again use a universal enumeration with separate
columns for theories. They preserve the small fixed rings C,H
where those rings were fixed above.
