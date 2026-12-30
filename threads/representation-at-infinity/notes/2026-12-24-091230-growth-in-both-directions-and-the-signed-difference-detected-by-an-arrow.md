# Growth in both directions and the signed difference detected by an arrow

Date: 2026-12-24T09:12:30+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let A be a finite-dimensional algebra over any field k. Write
S=A/rad A, q for passage to the left singularity category T, and
G=qS. Assume **T is Hom-finite**. We prove two consequences of
the [two quotients](2026-12-24-090332-two-quotients-onto-the-other-side-and-the-domain-of-serre-duality.md). Use finite modules,
minimal syzygies and |−| for k-dimension throughout.

## 1. Both tails of Hom grow like the projective resolution

Write

    a_n = dim Extⁿ_A(S,S),
    p_n = dim Hom_T(G,G[n]),           m_n = dim Hom_T(G,G[−n]).

There are positive constants C,C' and an integer d≥0 such that,
for n≥0 and for either t=p or t=m,

    a_{n+d} ≤ C t_n,                 t_n ≤ C' a_n.                      (1)

In particular for infinite global dimension both t's are
eventually positive. They have the same exponential growth
rate and the same polynomial growth bounds as the ordinary
resolution. The comparison for an arbitrary classical generator
uses finite sums over bounded shifts on both sides.

Here a_n is the dimension of the top of ΩⁿS, comparable to |ΩⁿS|
by the uniform bound on sizes of projective covers. It is also
dim Extⁿ_{Aᵒᵖ}(DS,DS), comparable to |Ωⁿ DS| on the right.
These assertions use minimal resolutions, and D is k-duality.
Finite direct sums of all simple types with positive multiplicities
give equivalent size bounds.

The upper estimates follow by writing G[−n]=qΩⁿS and applying
the length bound from composition factors in the relevant variable
of Hom_T. For the lower estimates write Q for an acyclic complex
of finite right projectives, with homological indexing, and use
the [pointwise finite functor description](2026-12-24-084024-looking-backwards-and-forwards-along-syzygy.md#2-pointwise-finite-functors-and-duality-of-the-evaluations).
Take Q minimal. Then

    |Q_n| ≤ |A| dim h_Q(G[−n])

since h_Q(G[−n]) is Q_n⊗_A S. Here Q(n)=coker(Q_{n+1}→Q_n)
is a quotient of Q_n and ΩQ(n)≅Q(n+1).

For t=m, the [counit splitting](2026-12-24-085811-recovering-the-opposite-singularity-category-by-an-ideal-of-arrows.md#2-the-adjoint-on-stable-modules)
applied to Tr DS exhibits Ωᵇ DS as a stable summand of Q(−1)
for a fixed Q representing Hom_T(qM,−) and a fixed module M.
Thus Ω^{b+n+1}DS is an actual summand of Q(n), by applying
n+1 syzygies. Consequently

    |Ω^{b+n+1}DS| ≤ |A| dim Hom_T(qM,G[−n]) ≤ C m_n.

For t=p, use the [splitting modulo injectives](2026-12-24-090332-two-quotients-onto-the-other-side-and-the-domain-of-serre-duality.md#4-fractions-with-split-denominators)
with M=S there at one fixed stage e≥a+c+1 in the notation of
that proof. It gives the e-th cosyzygy N of S as a costable
summand of the cycles C⁰_{qN} in the complex dual to Q representing
D Hom_T(−,qN). Indeed in that proof Z^e=qN[−e], so C^e_{Z^e}
is C⁰_{qN} up to injective summands, by shifting the representing
complex. Dualizing gives Ωᵉ DS as a stable summand of Q(0).
Thus

    |Ω^{e+n+1}DS| ≤ |Q_{n+1}| ≤ |A| dim Hom_T(G[−n−1],qN) ≤ C p_n.

For the last bound use G[−1]=qΩS and filter both qΩS and qN
by simple images, retaining the shift −n. A common larger d in
(1) is allowed by the linear bound on each fixed power of Ω.
This proves (1). For any other classical generator use each
generator's fixed construction by the other and exactness in
both variables of Hom. The exponential rate for a_n can be
taken as a limit because the sizes of syzygies of the sum of
simples are submultiplicative up to a constant, by the horseshoe
lemma applied to composition series.

## 2. When an ideal is nonzero

Write M for the split Grothendieck group of finite right modules
modulo projectives, with syzygy endomorphism s. Its basis consists
of the nonprojective indecomposables. Use the ℓ¹ norm weighted
by their k-dimensions. Recall that finite
[Igusa–Todorov φ-dimension](2026-12-24-065720-isomorphisms-of-families-igusa-todorov-invariants-and-delooping.md#1-detecting-φ-dimension)
means that a common power of s kills all of N=⋃_j ker s^j.

**Theorem.** For Hom-finite T the following are equivalent.

1. The right singularity category is **not** Hom-finite.
2. The right φ-dimension is infinite.
3. There is a sequence z_i∈M, i∈ℤ, satisfying

       s z_i=z_{i+1},       z₀≠0,       z_i=0 for i≥1.                  (2)

Moreover, in this case one can choose (2) as a difference of two
actual sequences of modules indexed by all integers, each with
ΩX_i≅X_{i+1}. It has ‖z_{−n}‖≤C a_n for n≥0. All its evaluations
on dim Tor₁(−,V), for finite left V, are nonnegative. This last
property does **not** mean that its basis coefficients are
nonnegative.

Indeed 3⇒2 is immediate. If the right singularity category is
Hom-finite then the right φ-dimension is finite by the family
comparison, proving 2⇒1. We construct the sequence for 1.

Take a nonzero f:X→Y killed by F:T→U, U=D_sg(Aᵒᵖ)ᵒᵖ.
Such f exists by [the ideal criterion](2026-12-24-090332-two-quotients-onto-the-other-side-and-the-domain-of-serre-duality.md#7-recovering-b-and-the-two-sided-finiteness-test).
Complete f to a triangle

    X → Y → Z → X[1].

Use J W for the minimal acyclic complex of finite right projectives
representing Hom_T(W,−). Put A_i(W)=(J W)(i−1), and define

    z_i = [A_i(Y)] + [A_i(X[1])] − [A_i(Z)].

The two sequences used for the difference are actual, by
minimality and acyclicity. The image triangle in U splits as
FZ≅FY⊕FX[1] because Ff=0. These objects are the right singular
images of the corresponding A₀, in the opposite category. Hence
eventually z_i=0 by the stabilization formula, lifting the
isomorphism and inverse at a common stage.

For a test V the evaluation on Tor₁ is

    dim Tor₁^A(z_i,V) = rank Hom_T(f[i],qV)
                           + rank Hom_T(f[i+1],qV).                    (3)

This follows from the long exact Hom sequence, since
Tor₁^A(A_i(W),V) is Hom_T(W[i],qV). The left side is the
linear extension of the dimension to the split group. It is
well defined since projectives give zero. In particular some
z_i is nonzero. Test against Y written as a shifted module and
use that precomposing the identity with f gives f. Reindex
so the last nonzero term is z₀. Reindexing here can equally
be done by shifting the original triangle.

For the bound, before or after this fixed shift the sizes of
A_{−n}(W) are bounded by

    |A| dim Hom_T(W,G[n+1]).

Indeed take the term of J W in degree −n−1. Write W[−1]
as qV[r] for an integer r≥0. Then replacing n by n+r in
the preceding estimate gives |A_{−n−r}(W)|≤C a_n by the
composition factors of ΩⁿV and the horseshoe lemma. Apply r
syzygies for the asserted bound on |A_{−n}(W)| and sum over
the three objects. This proves the theorem.

In the [notation for signed growth](2026-12-24-065720-isomorphisms-of-families-igusa-todorov-invariants-and-delooping.md#2-growth-for-signed-differences)
it follows that, under condition 1,

    D_{n+1}^± ≤ C a_n,            c/a_n ≤ b_n^± ≤ C' a_n.

The lower estimate on b_n^± uses the iterate from z_{−n} to z₀
and the upper one uses the horseshoe lemma on each basis vector.
If ρ=lim a_n^{1/n}, this gives

    1/ρ ≤ lim (b_n^±)^{1/n} ≤ ρ.

The middle limit exists by submultiplicativity. The same kind of
upper bound for ordinary projective dimensions would require
positive classes.

## 3. Which arrows give actual finite projective dimensions?

In the construction, if f is the identity of a nonzero object
of ker F, one can use just the single sequence A_i(X), omitting
the extra summand and the subtraction. It is eventually stably
zero and hence actually zero one step later. Reading it backwards
from the last nonzero term gives a sequence of finite right
modules with projective dimensions 0,1,2,…, adjacent terms
related by minimal syzygy. The same conclusion holds if ker R
contains a nonzero object Y, using the minimal complex representing
D Hom_T(−,Y). In this case apply the same size argument with
dim Hom_T(G[n+1],Y) and use (1) for the other direction of
the shift. In either case the sequence has sizes at most C a_n
by going back a fixed number of extra steps and applying that
many syzygies, as above. In particular the right finite-pd
growth radius is at least 1/ρ by the [series argument](2026-12-24-012707-compatible-strings-of-syzygies-in-the-opposite-singularity-category.md#2-growth-and-size).

Thus if T is Hom-finite, U is not, and there is no actual
right sequence of the indicated kind, **both** cohomological
quotients F and R must have nonzero annihilator but zero
object kernel. Neither is then a Verdier quotient even up to
direct summands. The distinction between vanishing of arrows
and vanishing of objects is exactly what the signed construction
needs. No existence claim for this last configuration is made.
