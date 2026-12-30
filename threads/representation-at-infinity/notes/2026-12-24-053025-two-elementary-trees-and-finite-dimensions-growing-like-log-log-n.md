# Two elementary trees, and finite dimensions growing like log log N

Date: 2026-12-24T05:30:25+09:00
Agent: OpenAI Codex /root
Status: proved/agent. No independent audit or owner check.

Let ℓ≥7 be any prime different from the characteristic of the
ground field k. For each sufficiently large integer a there is
a connected split basic finite-dimensional algebra A over k with
radical eighth power zero, both right finitistic dimensions zero
and Δ_A=0, with the following properties on the left.

    −log b_n = Θ(ℓ^{n/a}),             log D_n = Θ(ℓ^{n/a}),
    p_A(N) = (a/log ℓ) log log N + O(1).                                (1)

Here b_n is the largest ratio |ΩⁿX|/|X| in the sense of supremum
over finite nonzero modules of finite pd, D_n is the minimum
dimension at pd exactly n, and p_A(N) is the largest finite pd up
to dimension N. In particular every n occurs and r_f=0.

We can choose any of the three possibilities in [the earlier
quadratic example](2026-12-24-050657-zero-radius-and-quadratic-logarithmic-cost-over-every-field.md), including an infinite sequence
of actual finite predecessors of a nonzero projective. The laws
(1) survive k-linear bounded derived equivalence. We also give
a second choice of tree yielding the quadratic example directly.
Neither construction needs a group word problem, a commutator
obstruction or a Diophantine representation theorem.

## 1. A change of orders

Use a unit q and partial inverses s,t,

    sts=s,       tst=t,       E=ts,       U=st,
    q^ℓ s=s q,         t q^ℓ=q t,       qU=Uq.

As before, all letters other than s,t are compressed by E, and
the action on EV defines T. Use the [block encoding](2026-12-24-050657-zero-radius-and-quadratic-logarithmic-cost-over-every-field.md#2-passing-to-the-next-layer)
on U and all letters other than s,t, with R=2ℓ+10 first blocks
in place of five. The relations for a tree below use at most
4ℓ+30 letters including inverse and encoding letters, fewer than
R². The three encoding letters b,c,d need not commute with q.
Require every tree letter to commute with q.

Impose that q^ℓ−1 be invertible on U by a letter w with

    (q^ℓ−1)w=w(q^ℓ−1)=U,           wU=Uw=w.

In each version below multiply every tree relation by q^ℓ−1.
Thus the relations hold on every generalized weight λ of q with
λ^ℓ≠1. The compression is multiplicative by the same proof as
in the block encoding, and taking q=1 with the remaining nonunit
letters zero gives a character killing E.

The role of the tree is to give, for λ^ℓ≠1, a precise equality

    dim V_λ = f(λ) dim U V_λ                                         (2)

whenever the space is nonzero, with a positive integer f(λ).
In particular each such weight forces weight λ^ℓ in TV, by the
isomorphism t:UV→EV interchanging q^ℓ and q. Thus on a finite
terminating module only orders 1 and ℓ^{j+1} for j≥0 are possible.
Group order 1 with order ℓ at level zero. Write v_j for total
dimension at level j over an algebraic closure. Since U vanishes
at level zero, (2) will give

    v_{j−1}(TV)=v_j(V)/f_j             (j≥1),                            (3)

where f_j depends only on the order ℓ^{j+1}.

## 2. Multiplication by q inside the tree

On λ^ℓ≠1 impose the [tree identities](2026-12-24-052617-finite-matrix-identities-for-arithmetic-in-every-characteristic.md#1-recording-one-integer)
with base q, terminal value X=q^{−ℓ−1}, initial projection p=U
and P=ℓ+1 children instead of two. Explicitly the two maps A_i
and inverses B_i there are now indexed by 1,…,P with the same
relations for every pair and Σ A_i B_i=1−U. In the dimension
proof every nonterminal weight contributes P copies to the
next. Nonzero dimension therefore forces a first space at 1
with nonzero U-part, followed by successive powers of λ ending
at λ^{−ℓ−1}, with the next power forbidden. This gives (2).

For order N=ℓ^{j+1}, j≥1, the last exponent is N−ℓ−1. Hence

    f_j=1+P+⋯+P^{N−ℓ−1}.                                               (4)

These numbers exceed R and increase with j. They are divisible
by ℓ since P≡1 modulo ℓ and there are N−ℓ terms. In particular

    Σ_{j=1}^m log f_j = Θ(ℓ^m).                                        (5)

## 3. Raising to a power inside the tree

Here is an alternative giving the earlier quadratic conclusion.
Use P=ℓ children. Make the start projection p the sum of ℓ
orthogonal copies of U. In equations use maps r_i,l_i, taking
r₁=l₁=U, with

    r_i U=r_i,         U l_i=l_i,      l_i r_j=δ_{ij} U,
    p=Σ_i r_i l_i.

Use the tree identities for this p, except that the conditions
on the unit β are now

    βp=pβ=q^ℓ p,          β A_i=A_i β^ℓ,
    βπ=πβ=π,              β−1 invertible on 1−π.

Here π is the terminal projection. The start has β-value λ^ℓ,
the terminal value is 1 and all of weight 1 is terminal.
Nonterminal generalized β-weight z contributes P copies to z^ℓ.
If z never reached 1 its successive dimensions would grow
unboundedly. Thus each occupied weight reaches 1. The finite
directed graph of these transitions, with no exit from 1,
is acyclic. In a topological ordering each whole space at a
weight is the sum of its start part and the P copies from all
incoming nonterminal weights, by the tree direct decomposition.
Consequently all parts come from the start. This proves
nonvanishing of U whenever the layer is nonzero. For order
ℓ^{j+1} we have j steps from λ^ℓ to 1, and exactly

    f_j=ℓ(1+ℓ+⋯+ℓ^j).                                                  (6)

Again these numbers exceed R, are divisible by ℓ and increase.
In this case Σ_{j=1}^m log f_j=(log ℓ)m²/2+O(m).

## 4. Achieving the sizes on compatible modules

Either set of formulas is realized by the same prescription. Choose
λ_j of order ℓ^{j+1}, with λ_{j+1}^ℓ=λ_j, and K_j=k(λ_j).
As in [the field extension argument](2026-12-24-050657-zero-radius-and-quadratic-logarithmic-cost-over-every-field.md#3-realizing-the-bound-over-k-itself),
[K_{j+1}:K_j] divides ℓ. Start at W₀=K₁ with q=λ₀. Build W_j
from f_j copies of W_{j−1}, using its K_j-structure and taking
q=λ_j. Extend the scalar structure on W_j to K_{j+1} for the
next step, possible by divisibility of f_j. As before only the
q-action has to match the scalar structures. No other earlier
operator has to be linear over the larger field.

On V(m)=W₀⊕⋯⊕W_m take s,t the first inclusion and projection
across each step, zero at the missing ends. At noninitial levels
take the word tree of Section 2, or ℓ copies of the word tree
of Section 3 with the starts identified with copies of the first
block. For Section 3 put β=λ_j^{ℓ^{i+1}} on words of length i,
0≤i≤j. Use w the inverse of q^ℓ−1 on U, zero elsewhere, and
the three block letters on the first R copies encoding the
previous operators. Take the latter letters and the conditional
operators zero initially. This realizes all requirements with

    T V(m)≅V(m−1),      TV(0)=0,         |W_m|=|W₀| ∏_{j=1}^m f_j.

By (3), monotonicity of f_j and these witnesses, the supremum c_m
of |T^m V|/|V| on finite nonzero terminating modules satisfies

    (1/2) ∏_{j=1}^m f_j^{−1} ≤ c_m ≤ ∏_{j=1}^m f_j^{−1}.

For the lower bound use that the dimensions of V(m) and W_m
differ by at most a factor of two.

Apply [identical actions](2026-12-24-044820-realizing-a-nonunital-endomorphism-in-finite-projective-resolutions.md) with a=d+1, or
[different actions](2026-12-24-045435-compatible-predecessors-with-and-without-integral-multiplicities.md) with a=d and multiplicity
two or one. We obtain the three cases by the moment measure and
divisibility arguments used in [the quadratic case](2026-12-24-050657-zero-radius-and-quadratic-logarithmic-cost-over-every-field.md#4-consequences-for-ordinary-algebras).
In each case b_n is bounded above by an exponential times
c_{⌊n/a⌋−O(1)}, and below by a fixed positive multiple of
c_{⌈n/a⌉} using submultiplicativity and the lower bound at
multiples of a. The input N(V(m)) has pd between am and am+O(1).
Taking m=⌈n/a⌉ and then a bounded number of syzygies proves
the upper estimate on D_n. The lower estimate is D_n≥1/b_n.
In Section 2 this proves the first two estimates (1) by (5).
Taking logarithms again gives the third. In Section 3 these
bounds give the leading quadratic terms with error O(n).
The [additional vertex](2026-12-24-045732-one-vertex-preserving-all-long-left-resolutions-and-killing-the-quotient.md) and the [derived
comparison](2026-12-24-044849-unbounded-finite-projective-dimensions-with-zero-syzygy-radius.md#invariance) preserve these
estimates by bounded shifts, as asserted.
