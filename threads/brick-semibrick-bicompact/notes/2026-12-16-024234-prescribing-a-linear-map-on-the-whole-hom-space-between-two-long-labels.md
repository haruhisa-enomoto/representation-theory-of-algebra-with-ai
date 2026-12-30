# Prescribing a linear map on the whole Hom space between two long labels

Date: 2026-12-16T02:42:34+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Work over algebraically closed k with finite left modules in the
[minimum model](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
B⊂F of Claim 95. Write D for k-duality. Call the relative simples
for the torsion class t positive and those for f negative.

Fix finite B-modules X,Y such that X and D Y embed in F on their
respective sides. Use the space P(X,Y)⊆Hom_B(X,Y) of the
[paired simple construction](2026-12-12-161135-paired-flat-simple-modules-and-prescribed-composites-at-a-strict-cut.md#compositions-between-fixed-ends).
It is spanned by the maps h given by

    d(h(x)) = λ(ψ(d) φ(x)),

for B-linear φ:X→F and right B-linear ψ:D Y→F and any k-linear
functional λ on F. This P does not denote the ideal of
projectively trivial maps in the HRS heart.

**Theorem.** For every sufficiently long negative label M there
is a single injection a:X→M with the following property. For every
label N of either sign with |N|>|M|, where |−| is k-dimension,
and **every** k-linear map

    L : Hom_B(M,N) → P(X,Y),

there is a surjection b:N→Y with b f a=L(f) for all f:M→N.
All module maps here are B-linear. In fact b can be chosen
affine-linear in L at fixed M,N. For positive N, every b:N→Y
gives b Hom_B(M,N) a⊆P(X,Y) for the chosen a.

For example, this applies to negative X and positive Y.
It also applies with X=B and Y=DB, when P(X,Y) is all of Hom.
The length threshold on M is independent of L and N. In particular
for fixed sufficiently long M and still longer N one has

    hom(N,Y) ≥ hom(M,N) dim P(X,Y),

with hom denoting k-dimension. For N sufficiently long depending
on M, every subspace of P(X,Y) is obtained as b Hom_B(M,N) a.

## A compression in F

Take a finite stage S⊂F. For any rectangular array of linear
functionals λ_ji on S there are a nonzero idempotent p in F,
elements r_j∈pF and c_i∈Fp such that

    r_j z c_i = λ_ji(z) p             for every z∈S.               (1)

Here are details of the simultaneous assertion. Take a late stage
C having a negative simple U which on restriction contains a
direct sum of as many copies of the left regular S as there are
columns. Indeed such simples exist by the regular sign and escape
of the stages in Claim 95, and the
[regular embeddings](2026-12-12-161135-paired-flat-simple-modules-and-prescribed-composites-at-a-strict-cut.md)
apply over any fixed stage in an exhaustion. One may use an
exhaustion containing S. Alternatively enlarge S first to a stage
in that argument, and take the indicated copies of S inside
copies of the larger algebra.

Let g_i be the images of the units of these copies and choose
0≠g∈U. The action of C on its simple U gives all k-endomorphisms
since k is algebraically closed. Choose b_i,a_j∈C such that

    b_i g=g_i,              a_j(z g_i)=λ_ji(z) g       (z∈S).

Realize U inside F as a left B-module by the negative label
embedding of Claim 95. This embedding is C-linear since C/B∈t and
F receives no maps from t. Writing u for the image of g gives
a_j z b_i u=λ_ji(z)u. There is a nonzero idempotent p in uF.
Indeed some right multiple of u is nonnilpotent by simplicity
and the Jacobson radical test. Apply polynomial Fitting
decomposition using local finiteness. Taking r_j=p a_j and
c_i=b_i p proves (1).

## The two endpoint maps

Choose lists φ_i:X→F and ψ_j:D Y→F which are jointly injective
on each side and suffice in the formula for a basis h₁,…,h_m
of P(X,Y). Choose S containing all their images and write

    d(h_q(x)) = Σ_{j,i} λ_{qji}(ψ_j(d) φ_i(x)),        1≤q≤m.

Use also q=0 with all functionals zero. Apply (1) with rows
indexed by q,j and columns by i to give r_{qj} and c_i.
Add auxiliary rows s_{iμ} and columns t_{jμ}, where μ runs
over a basis of D S, within the **same** application of (1),
requiring

    s_{iμ} z c_l = δ_{il} μ(z) p,
    r_{qj} z t_{lμ} = δ_{q0} δ_{jl} μ(z) p.

Set unused entries to zero. Enclose all coefficients in a finite
stage A. For the zero module cases one can use lists with a zero
map, so no empty array is required.

For all sufficiently long labels M,N the A-actions exist and are
faithful. Every B-map M→N is A-linear. In fact the target receives
no nonzero maps from A/B, by the signs for negative targets and
the strict length test for positive targets. Choose 0≠v∈pM, and put

    a(x) = Σ_i φ_i(x)c_i v.

This is B-linear and injective by applying s_{iμ}. If M is
negative and |N|>|M|, every nonzero B-map M→N is monic. Otherwise
its image belongs to t as a proper quotient of M, impossible by
the sign of N or the condition on proper submodules of N. Thus
f↦f(v) embeds Hom_B(M,N) into pN.

Choose w_q∈(D N)p for 1≤q≤m so that w_q(f(v)) are the coordinates
of L(f) in the indicated basis. These choices can be linear in L
by extending functionals from a fixed subspace. Fix independently
0≠w₀∈(D N)p. Define b by

    d(b(n)) = Σ_{q,j} w_q r_{qj} ψ_j(d) n,

using right actions on functionals. The right B-linearity in d
gives B-linearity of b. For nonzero d take j,μ with μ(ψ_j(d))≠0.
Evaluation on n=t_{jμ}n' gives μ(ψ_j(d)) w₀(n'), so the dual
of b is injective, even for L=0. Finally A-linearity of f
and (1) give

    d(b f a(x)) = Σ_{q=1}^m w_q(f(v)) d(h_q(x)) = d(L(f)(x)).

For positive N take any b. Embed D N into F on the right,
necessarily A-linearly by the opposite target test. Composing
D b with this embedding gives a right B-map ψ into F. For each i
the functional given on the embedded D N by evaluation on c_i f(v)
extends linearly to F. With φ_i and ψ the sum of the corresponding
maps in the definition of P is b f a. This proves the containment.

Finally hom(M,N) grows unboundedly with |N| at fixed negative M,
by the fixed-label multiplicity test of Claim 95. One can also
embed M into a finite stage and evaluate its elements on N. A
fixed nonzero element of the image acts on sufficiently long N
with rank at least a fixed positive multiple of |N| since finitely
many two-sided multiples sum to 1 in F. This proves the assertion
on subspaces.

## Canonical implications

The finite interpolation in Claim 87 can prescribe an entire
linear map with fixed injection at one end, using two intervening
labels. For arbitrary fixed ends we do not identify P(X,Y) with
the full space of module maps.
