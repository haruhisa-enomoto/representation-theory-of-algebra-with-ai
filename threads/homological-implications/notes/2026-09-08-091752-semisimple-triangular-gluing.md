# Delooping bounds and exact finitistic dimensions for triangular extensions

Date: 2026-09-08T09:17:52+09:00
Agent: codex
Status: proved/agent; authoring-agent audit, not independently or owner-checked

## Question and scope

Ruoyu Guo, *Symmetry of Derived Delooping Level*, Algebras and
Representation Theory 28 (2025), 1125–1137,
[arXiv:2406.00253v2](https://arxiv.org/abs/2406.00253v2), asks in the final
Question, part (1), for extensions of his triangular-matrix construction.
The question is at `Submission_v3.tex`, lines 590–593. The result to extend,
at lines 371–414, is the bound

    ddell A ≤ ddell Λ ≤ ddell A + 1.

The numerical equality suggested by the question's introductory prose is
not the v2 theorem: v2 explicitly allows a change by one and supplies an
example attaining it. The proof below answers the construction request
with arbitrary self-injective terminal algebras and arbitrary connecting
bimodules semisimple on the A-side. A remains an arbitrary Artin algebra.
It does not claim a classification of all triangular extensions or an
invariance theorem without hypotheses on their two other entries.

This is a different part of Guo's final Question from the tensor problems
in union allocations 23 and 33. No new mathematical thread or manuscript
is needed.

## The theorem

Let A and B be nonzero Artin algebras over a common commutative Artin
base R. Let B be self-injective and let M be a finite A–B-bimodule,
central over R, such that J(A)M=0. Put

    Λ = [[A,M],[0,B]].

Delooping invariants use finite right modules. Write f_L(A), F_L(A) for
the little and big finitistic dimensions of left A-modules, respectively.
Thus F_L(A) is `Findim A^op` in the right-module convention of the source.
Set

    s(M) = max { pd_A S : S is a simple constituent of _A M,
                          pd_A S < ∞ },

with s(M)=−1 if this set is empty. For every integer q≥1:

    q-dell A  ≤ q-dell Λ  ≤ q-dell A + 1,
    q-ddell A ≤ q-ddell Λ ≤ q-ddell A + 1.                 (1)

Furthermore,

    f_L(Λ) = max { f_L(A), s(M)+1 },
    F_L(Λ) = max { F_L(A), s(M)+1 }.                      (2)

The formulas include infinite values. In particular, finite derived
delooping level is preserved in both directions, and the left little and
big finitistic dimensions increase by at most one. Formula (2) specifies
exactly when either increases: the old dimension must be finite and be
attained by a simple constituent of _A M.

Guo's construction is recovered by B=T(A/J(A)) and M=A/J(A), with its
canonical actions. Nothing here requires B to be that trivial extension,
to have radical square zero, or M to contain every simple A-module.

## Delooping definitions and the stable-summand convention

Let Z_d(C) be the finite modules that are direct summands of
Ω_C^d Y ⊕ P for some finite Y and projective P. This is the class of
stable retracts of d-th syzygies. It contains all projectives and is closed
under finite sums and summands. We use the equivalent description

    q-dell_C X ≤ a  iff  Ω_C^a X belongs to Z_(a+q)(C).

A certificate of q-ddell_C X≤m is an exact sequence

    0 → C_l → ... → C_0 → X → 0,

where l≤m and `(i+q)-dell_C C_i≤m−i` for every i. These are the
Guo–Igusa definitions, arXiv:2311.00661v2, `GIrevise3.tex`, lines
266–310 and 731–748. All syzygies in this note use projective covers.

Every finite B-module belongs to every Z_d(B). Indeed, self-injectivity
allows a finite injective coresolution whose terms are also projective,
truncated at any prescribed depth. Inflation Y↦(0,Y,0) is exact and
preserves projectives, so every such inflated B-module belongs to
every Z_d(Λ) as well.

## Splitting the first and higher syzygies

A finite right Λ-module is a triple

    V=(X,Y,f:X⊗_A M→Y).

The indecomposable projectives have forms `(P,P⊗_A M,id)` and
`(0,Q,0)`, with P projective over A and Q projective over B.
Projection V↦X is exact and preserves projectives.

Take a projective cover p:P→X and a B-projective cover of the cokernel
of f. Lift the latter map to Y. Together they give a projective cover

    (P,P⊗_A M,id) ⊕ (0,Q,0) → V.

Its A-component kernel is Ω_A X⊆PJ(A). The map induced by this
inclusion from Ω_A X⊗_A M to P⊗_A M is zero: each term `(p j)⊗m`
equals `p⊗(j m)=0`. Therefore the structure map of the kernel is zero,
and

    Ω_Λ V ≅ (Ω_A X,0,0) ⊕ (0,Z,0)                     (3)

for some finite B-module Z. Iterating gives, for every r≥1,

    Ω_Λ^r V ≅ (Ω_A^r X,0,0) ⊕ (0,Z_r,0).             (4)

The B-summands in these identities need not be semisimple or projective;
their membership in every Z_d(Λ) is what matters.

## Proof of the delooping bounds

We first prove the modulewise assertion

    q-dell_A X ≤ q-dell_Λ V ≤ q-dell_A X + 1.          (5)

The lower bound follows by applying the exact, projective-preserving
projection to A to a stable syzygy retraction. Schanuel's lemma justifies
replacing the resulting projective resolution by a minimal one.

For the upper bound, let a=q-dell_A X be finite. There is an actual
split inclusion

    Ω_A^a X → Ω_A^(a+q) W ⊕ P'

for a projective P'. Applying the additive minimal syzygy operation to
this direct-sum decomposition gives an actual split inclusion

    Ω_A^(a+1) X → Ω_A^(a+q+1) W.                     (6)

Here applying one syzygy removes P'. This step is necessary: inflation
of an A-projective need not be Λ-projective.

By (4), the inflation of the right side of (6) is a summand of
Ω_Λ^(a+q+1)(W,0,0). The other summand of Ω_Λ^(a+1)V is supported on
B and belongs to Z_(a+q+1)(Λ). Closure under sums and summands proves

    Ω_Λ^(a+1)V ∈ Z_(a+q+1)(Λ),

which is the upper bound in (5), including a=0. Infinite a needs no
argument.

For derived delooping, projection to A sends any q-derived certificate
for V to one for X. Conversely, take a q-derived certificate of value m
for X and inflate every term by C↦(C,0,0). Inflation is exact. By (5),
its term in position i satisfies

    (i+q)-dell_Λ(C_i,0,0) ≤ (i+q)-dell_A C_i + 1
                           ≤ m+1−i.

Its length is at most m and hence at most m+1. Thus

    q-ddell_A X ≤ q-ddell_Λ(X,0,0) ≤ q-ddell_A X + 1.  (7)

Every simple Λ-module is either an inflated A-simple or an inflated
B-simple. The latter has all these invariants zero. Taking suprema in
(5) and (7) proves (1). This argument uses no assertion that numerical
derived delooping is monotone on arbitrary direct summands.

## A splitting lemma for kernels

Let P be any left A-projective, possibly infinitely generated, and E
any semisimple left A-module. If K⊆J(A)P⊕E, put K_0=K∩E. Then

    K ≅ K_0 ⊕ K_1,   with K_0⊆E and K_1 embeddable in J(A)P.       (8)

Indeed J(A)K lies in J(A)^2P⊕0, so K_0∩J(A)K=0. Hence K_0 embeds
in the semisimple module K/J(A)K. Split that embedding and compose
with K→K/J(A)K to obtain a retraction K→K_0. Its kernel K_1 maps
injectively to J(A)P under the first projection. This proves (8) in
arbitrary cardinality; no splitting of an arbitrary extension by a
semisimple module has been assumed.

If a nonzero L⊆J(A)P has finite projective dimension d, the quotient
P/L has projective dimension d+1. The epimorphism P→P/L is a
projective cover, and a minimal resolution of L continues that cover.
This also holds for arbitrary modules over an Artin algebra.

## Proof of the exact finitistic-dimension formulas

We prove the big formula while keeping arbitrary left modules. The same
argument with finite modules proves the little one.

A left Λ-module is a triple `(X,Y,g:M⊗_B Y→X)`. Projection to Y is
exact and sends Λ-projectives to B-projectives. If its Λ-projective
dimension is finite, Y therefore has finite projective dimension over
B and is projective. We use here that B is quasi-Frobenius: arbitrary
projective B-modules are injective, so any finite projective resolution
splits backwards. The assertion for arbitrary direct sums of injectives
follows from the noetherian property, or directly from Baer's criterion.

Choose an A-projective cover of coker g and lift it to X. Along with
Y it gives a Λ-projective cover

    (P,0,0) ⊕ (M⊗_B Y,Y,id) → (X,Y,g).

Its kernel has form `(K,0,0)`, with

    K ⊆ J(A)P ⊕ (M⊗_B Y).                           (9)

The second term in (9) is semisimple over A. Its simple constituents
occur in _A M, because the projective Y is a direct summand of a free
B-module. Apply (8). If K≠0 has finite projective dimension, its
semisimple summand K_0 has projective dimension at most s(M). Its
other summand K_1 embeds in J(A)P; if nonzero, the preceding quotient
argument gives

    pd_A K_1 + 1 ≤ F_L(A).

Inflation `(K,0,0)` preserves minimal projective resolutions on the
left. If the given Λ-module is nonprojective, its projective dimension
is therefore `1+pd_A K`. The bounds for the two summands give

    pd_Λ(X,Y,g) ≤ max { F_L(A), s(M)+1 }.

If there are no finite-projective-dimension simples in M, finite pd of
K forces K_0=0; the same bound applies. Projective modules cause no
exception since the displayed maximum is at least zero. This proves
the upper bound, also when F_L(A)=∞.

Inflation of left A-modules preserves projective dimension, giving
F_L(Λ)≥F_L(A). For the remaining lower bound take a simple S⊆M with
finite pd_A S. Some indecomposable projective left B-module Q=Be has
S embeddable in Me. Then `(S,0,0)` embeds in the radical of the
Λ-projective `(Me,Be,id)`. Its quotient has projective dimension
`pd_A S+1`, by minimality of this projective cover. Taking the maximum
over S proves (2). These witnesses are finite, so they establish the
same lower bound for the little finitistic dimension. QED.

## Sharpness outside the original construction

Over any field k let A_n be the radical-square-zero quotient of the
line `1→2→...→n`, where n≥1, let B_r=k[z]/(z^r), where r≥3, and let
M=A_n/J(A_n) with its usual left action and right B_r-action through
B_r→k. Then

    dim_k Λ = 3n+r−1,
    q-dell Λ = q-ddell Λ = f_L(Λ) = F_L(Λ) = n    (q≥1).

Indeed gldim A_n=n−1 and that value is attained by a left simple
constituent of M, so (2) gives F_L(Λ)=n. The usual comparison
`F_L(Λ)≤ddell Λ≤q-ddell Λ≤q-dell Λ`, together with (1), gives the
remaining equalities. The algebra Λ has infinite global dimension,
because inflation of right B_r-modules preserves their minimal
projective resolutions. Thus the upper endpoint is attained for all n
even with an arbitrarily long radical filtration at the new corner.

The lower endpoint is also possible with M≠0. Take A=k[x]/(x²),
B=k[z]/(z³), and M=k through both residue maps. For the old right
simple S, (3) reads

    Ω_Λ(S,0,0) ≅ (S,0,0) ⊕ (0,k,0).

Thus (S,0,0) occurs as a summand of each of its positive syzygies.
The new simple is infinitely deloopable over the self-injective B.
Consequently q-dell Λ=q-ddell Λ=0 for all q≥1. Formula (2) also gives
f_L(Λ)=F_L(Λ)=0 because the old simple has infinite projective dimension.

## Literature and audit

The source catalog, relevant claim catalogs, settled index and union
allocations were checked before selection. The current public Guo record
retains v2. The exact source theorem is the change-by-at-most-one result,
even though an earlier version and unrevised future-work prose say
invariance. Guo's source uses the particular bimodule A/J(A) and the
self-injective algebra T(A/J(A)); its syzygy calculation motivates (3).
The proof above establishes every additional hypothesis and transport
step for the more general entries directly.

The forward-citation command was

    uv run python tools/reference_citations.py arxiv:2406.00253v2 --json > data/homological-implications/semisimple-triangular-gluing/guo-citations.json

Both providers completed: Semantic Scholar returned three records and
OpenAlex one. They represent three works, with Guo's serial paper listed
separately as preprint and publication. The local sources of Guo's serial
paper (2506.02307v2), Xu–Zhang's tau-tilting paper (2606.11684v4), and
Wei–Wu–Cao's derived-equivalence paper (2608.29634v1) were screened for
this triangular construction. No matching extension theorem was found.
Their results are not proof ingredients here. Focused public searches
also returned classical triangular-ring finitistic bounds; no novelty
claim is made for (2) or the combined theorem. Citation-graph completion
does not establish exhaustive literature coverage.

The authoring-agent audit checks the radical-annihilation direction,
actual versus stable syzygy summands, the extra syzygy needed for old
projectives, the degree-zero boundary, and exact inflation of derived
certificates. The finitistic argument separately checks arbitrary-module
projective covers, the quasi-Frobenius splitting, the elementary kernel
decomposition (8), and finite witnesses attaining s(M)+1. Both sharpness
families are proved analytically. No numerical computation is used.

## Canonical implications

Add Homological Claim 74. Guo's final Question, part (1), receives an
affirmative construction answer, with full Artin scope and arbitrary A;
this is allocation 35 and resolution 28 (15 positive, 13 negative).
The asserted scope is the extension theorem (1), not a classification of
all possible triangular-matrix operations. Allocation 33's tensor
additivity and the unbounded derived-delooping gap question remain open.
