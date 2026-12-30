# Every homogeneous stable tube detects its annihilator at quasi-length two

Date: 2026-11-06T19:39:41+09:00
Agent: Codex

Status: proved/agent. Constructing-agent proof, not independently audited or
owner-checked. No historical novelty is claimed. This closes the proposed
delayed-annihilator route to a counterexample to Problem 12; it does not
construct the required controlled embedding.

Let A be a finite-dimensional algebra over an algebraically closed field k.
Let T be a homogeneous stable Auslander–Reiten tube, with mouth M₁ and
quasi-length-n modules M_n. Write I=ann_A(T) and d=dim_k M₁. All modules
below are finite-dimensional right modules. No tameness, standardness, or
generic-module hypothesis is imposed.

## 1. Statement

For every n≥1,

```text
top_A M_n ≅ (top_A M₁)^n,     soc_A M_n ≅ (soc_A M₁)^n.
```

For every n≥2,

```text
ann_A M_n = I.                                      (1)
```

In particular, a faithful homogeneous stable tube has a faithful second
module. Also,

```text
(ann_A M₁)² ⊆ I.                                    (2)
```

Thus the mouth's annihilator in the faithful quotient A/I is square zero.
The proof uses only almost split sequences and projective covers; the
formal-family and tame-parametrization results are unnecessary.

## 2. Hom recurrences and the absence of simple modules in T

Put M₀=0. The almost split sequences of T are

```text
0 → M_n → M_(n−1) ⊕ M_(n+1) → M_n → 0.             (3)
```

Their dimension recurrence gives dim_k M_n=nd, and their composition-length
recurrence gives length(M_n)=n length(M₁).

If N has no indecomposable summand in T, the two almost split factorization
properties make both Hom maps at the ends of (3) surjective. Consequently

```text
dim Hom_A(N,M_n) = n dim Hom_A(N,M₁),
dim Hom_A(M_n,N) = n dim Hom_A(M₁,N).                (4)
```

For example the first dimensions h_n satisfy h₀=0 and
h_(n−1)+h_(n+1)=2h_n. The second formula follows from the dual recurrence.
The hypothesis on N can equivalently be checked summand by summand.

There is no simple A-module in T. If there were one, the length formula
would force it to be M₁=S. In this case End_A(S)=k. Applying Hom_A(−,S)
to (3), the left almost split property gives

```text
h_(n−1)+h_(n+1)=2h_n−δ_(n,1),   h₀=0, h₁=1,
```

so dim Hom_A(M_n,S)=1 for all n≥1. Every other simple S′ lies outside
T, and (4) gives Hom_A(M_n,S′)=0. Hence top_A M_n≅S for every n.
The projective cover P(S) would then surject onto every M_n, contradicting
length(M_n)=n and the finite length of P(S). This proves the assertion.

We can therefore apply (4) to every simple A-module. Since k is
algebraically closed, dim Hom_A(X,S) is the multiplicity of S in top X,
and dim Hom_A(S,X) is its multiplicity in soc X. The top and socle formulas
in section 1 follow. In particular, M_n has nonsimple top whenever n≥2.

## 3. Projectives over the quotient by ann M₂ lie outside T

Set J=ann_A M₂ and B=A/J. Both M₂ and M₁ are B-modules, since M₁ is a
submodule and a quotient of M₂. Decompose the right regular B-module into
indecomposable projectives, regarded as A-modules through the quotient map.
They remain indecomposable because inflation is fully faithful.

None of these summands belongs to T. Indeed, suppose one is M_m. Its top
over B is simple. The top over A is the same, since rad B=(rad A+J)/J.
The top formula excludes m≥2. If m=1, the sequence

```text
0 → M₁ → M₂ → M₁ → 0
```

is a short exact sequence of B-modules with projective last term. It would
split over B, hence over A, contrary to its being almost split. This also
excludes m=1.

Thus B, as a finite-dimensional A-module, has no summand in T.

## 4. A dimension count detects the whole tube

Apply (4) with N=B. Since M₁ is a B-module,

```text
dim Hom_A(B,M_n) = n dim Hom_A(B,M₁) = nd = dim M_n. (5)
```

Precomposition with A→B embeds Hom_A(B,M_n) in Hom_A(A,M_n)≅M_n.
Under evaluation at 1, its image is exactly

```text
{m∈M_n : mJ=0}.
```

Equation (5) says this subspace is all of M_n. Thus J annihilates every
module in T, proving J⊆I. The reverse inclusion holds by definition, so
ann_A M₂=I. For n≥2 there is an epimorphism M_n→M₂ along the coray.
Consequently I⊆ann_A M_n⊆ann_A M₂=I, proving (1).

Finally let H=ann_A M₁. In the almost split sequence at the mouth,
M₂H lies in the copy of M₁ because H annihilates the quotient. That copy
is itself annihilated by H. Hence M₂H²=0, so H²⊆ann_A M₂=I. This is (2).

## 5. Consequence for the full target

The earlier necessary condition in
[the quasi-length-four note](2026-11-06-131003-problem-12-annihilators.md)
cannot exclude any homogeneous stable tube: (1) supplies a stronger bound
without assuming an embedding. Its other conclusion, equality between the
tube's common annihilator and the annihilator of the entire image of a
controlled embedding, remains useful. Combining the two results replaces
the fourth module by the second in that equality.

The same point applies to the earlier special-class annihilator proofs:
their embedding constructions remain useful, while detection at the second
module is now known for every homogeneous stable tube. A counterexample to
Problem 12 must violate another requirement, such as the four-step filtered
polynomial realization or the global control condition. Tameness alone is
not the missing ingredient in the annihilator question.

## Canonical implications

Add the universal top, socle and annihilator result to the claim catalog.
Strengthen claim 4's image-annihilator equality to quasi-length two and
remove delayed annihilators from the current counterexample directions.
Problems 7 and 12 remain unresolved. No computations or new data outputs
are used.
