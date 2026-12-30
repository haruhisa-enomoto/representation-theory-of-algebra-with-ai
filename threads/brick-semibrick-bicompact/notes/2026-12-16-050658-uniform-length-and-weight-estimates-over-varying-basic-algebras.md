# Uniform length and weight estimates over varying basic algebras

Date: 2026-12-16T05:06:58+09:00
Agent: OpenAI Codex
Status: proved/agent, pending owner check.

Use the hypotheses on varying basic algebras A_i, torsion classes
t_i⊆K_i={}^⊥N_i and normalized separators β_i from the
[bounded dimension argument](2026-12-16-032933-bounded-basic-algebras-and-the-largest-simple-dimension.md#compactness-for-finite-tests-at-a-cut).
In particular both the algebra dimensions and the test module
dimensions are bounded. Take k=ℂ. Call the relative simples of
t_i positive labels and those of f_i=t_i^⊥ negative labels.
Use basic lengths ℓ throughout the first part.

## Uniform estimates

Let W_i be labels of either sign. Then

    ℓ(W_i) → ∞     iff     |β_i[W_i]| → 0.

When these conditions hold, the multiplicity of **each** ordinary
simple in W_i is bounded below by a fixed positive multiple of
ℓ(W_i) for all large i. For any negative labels E_i∈K_i and
positive labels D_i of bounded length, both

    hom(E_i,W_i)/ℓ(W_i),        hom(W_i,D_i)/ℓ(W_i)

have strictly positive lower limit. Proportional numbers of copies
of E_i embed simultaneously and of D_i occur as a simultaneous
quotient. No membership W_i∈K_i needs to be prescribed.

Take any nonprincipal ultrafilter, using a subsequence first if
needed. Use the limiting model A_*,K_*,t_*,f_*,β_* over the field
ultrapower constructed in the linked argument. In particular
t_* is not functorially finite and β_* is strict, so bounded
length along this ultrafilter precludes zero limiting absolute
weight. Bounded label data transfer in both directions. Indeed
for relative simplicity one can choose violating submodules or
quotients whenever they exist and pass to fixed sizes. Conversely
a witness over the limit field transfers with its membership in
the appropriate half.

Suppose ℓ(W_i)→∞. Adapt the
[proportional embedding proof](2026-11-18-185049-opposite-relative-simples-in-a-brick-infinite-perpendicular-with-finite-orthogonal-sets.md#proportional-embeddings-and-quotients)
by taking for each finite A_*-module T with representatives T_i

    a(T)=lim hom(T_i,W_i)/ℓ(W_i),    b(T)=lim hom(W_i,T_i)/ℓ(W_i),

where both limits use the ultrafilter. These are independent of
representatives by transfer of isomorphisms. Left exactness gives
a torsion class {a=0} and a torsion-free class {b=0}, since every
short exact sequence transfers. The former contains t_*, as maps
from torsion objects to positive labels are zero or epic. The
latter contains f_* by the dual argument.

For a negative label E in K_*, the join U=t_*∨T(E) is functorially
finite by the [finite generation argument](2026-11-18-185049-opposite-relative-simples-in-a-brick-infinite-perpendicular-with-finite-orthogonal-sets.md#functorially-finite-classes-on-either-side-of-one-relative-simple).
If a(E)=0 then a vanishes on U and b vanishes on U^⊥. For each
summand P of a two-term silting complex giving U, transfer P to
the finite terms of the sequence as in the bounded dimension
argument. Dividing the two-term Euler identity by ℓ(W_i) gives

    [P]·v = a(H⁰P) − b(H⁻¹νP) = 0,

where v is the ultralimit of [W_i]/ℓ(W_i). The summand classes
are a basis and v has coordinate sum one, a contradiction. For a
positive label D, use the torsion-free join f_*∨F(D), whose left
perpendicular is also functorially finite by the same reference.
This gives b(D)>0. The simultaneous bounds follow by the incidence
argument in the proportional embedding proof. In particular they
apply to any bounded sequences in the statement.

There are negative labels in K_* and positive labels of arbitrarily
small absolute β_*-weight by
[strict separation and decay](2026-11-18-185913-removing-exterior-semistable-simples-by-tilting-and-deleting-a-heart-simple.md).
Take W_i negative on a set in the ultrafilter. For each fixed such
negative E the embedding E_i→W_i has torsion cokernel, so the
limiting absolute weight of W_i is at most |β_*[E]|. For W_i
positive use the epimorphism to D_i and its torsion-free kernel.
This proves the desired zero limit. Finally some fixed E contains
every ordinary simple by the positive gap for a missing factor
in the bounded dimension argument. Its simultaneous embeddings
give the assertion on multiplicities. All the statements follow
by allowing arbitrary subsequences and ultrafilters.

## Comparison at a finite stage

Use the simple target B→F of Claim 95, B basic, along any
single-derivation exhaustion. At a stage A let M_A have the
restriction vectors of the simples as columns and put

    d_A = maximum column sum of M_A,      c_A = ‖M_Aᵀθ‖₂.

Write ℓ_A for length over A and |−| for ordinary B-dimension.
Use p(W)=|θ[W]| on B-labels. Let r(A) be its minimum on the
labels lost at A. Restrict to stages with basic algebra dimension
at most a fixed bound D. On all sufficiently late such stages

    ε c_A ≤ r(A) ≤ 2 c_A

with ε>0 independent of the stage. Indeed the test module and
the normalized weights β_A=M_Aᵀθ/c_A meet the hypotheses above by
the [bounded test construction](2026-12-16-032933-bounded-basic-algebras-and-the-largest-simple-dimension.md#a-bounded-test-module-over-the-basic-algebra).
A-labels are exactly the B-labels admitting A. Some fixed label
has been lost by now. By the
[minimum formula](2026-12-16-043341-uniqueness-at-the-least-weight-of-a-lost-label.md#a-formula-using-only-surviving-labels)
there is a pair X,P realizing r(A) with a B-map failing A-linearity.
By [commutator surjectivity](2026-12-16-044014-surjective-commutators-on-surviving-labels.md)
ℓ_A(X),ℓ_A(P)≤D, giving the lower bound by strictness for bounded
length. Restricting the same map to a simple submodule of X and
projecting to a simple quotient of P still gives a failure of
A-linearity. This gives the upper bound.

In particular, as A tends out this subsequence, for arbitrary
B-labels W_A we have

    p(W_A)/c_A → 0
    iff W_A eventually admits A and ℓ_A(W_A) → ∞.

Either implies |W_A|/d_A→∞ by the multiplicity assertion. The
reverse implication from ordinary size alone for possibly lost
labels has not been shown.

Finally consider stages A⊆C both with the dimension bound, with
A tending out the exhaustion. Then

    d_C/d_A → ∞     iff     c_C/c_A → 0.

Either implies that every entry of the simple restriction matrix
from C to A tends to infinity. In fact if d_C/d_A→∞ a largest
C-simple has A-length tending to infinity, so its absolute weight
is o(c_A). This weight is bounded below by a positive multiple
of c_C by strictness for bounded length over C. Conversely if
c_C/c_A→0 then every C-simple has absolute weight o(c_A), so
the preceding conclusions hold for all of them.
