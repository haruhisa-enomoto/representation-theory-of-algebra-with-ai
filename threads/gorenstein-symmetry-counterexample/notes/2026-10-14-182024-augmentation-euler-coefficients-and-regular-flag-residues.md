# Augmentation Euler coefficients and regular flag residues

Date: 2026-10-14T18:20:24+09:00
Agent: assistant (pi)
Status: proved/agent; not independently audited or owner-checked.
Scope: an integral obstruction for ordinary flags, and its application to
actual projective additions in the fixed source over F₂(q). No finite
regular side or GSC counterexample is established.

## 1. A mixed residue condition for a general flag

Let S be a split basic finite-dimensional symmetric algebra over k, and let
M be a nonzero finite RIGHT S-module. Write

    0→M→J→C→0

for its injective-envelope sequence. Retain a primitive-sum idempotent e
and form the ordinary flag A=F(S,M,e). Let f denote its new vertex. Write
B=Cartan(S), j for the projective multiplicity column of J, and μ, c for
the dimension columns of M, C, so c=Bj-μ.

Suppose:

- every entry of B is divisible by a positive integer m;
- among the omitted projective types, J contains exactly one type τ,
  with multiplicity ℓ>0;
- the augmentation dimension row admits an INTEGER projective Euler row
  α, with nonzero new-vertex coefficient χ=α_f.

The last hypothesis is a necessary numerical condition for finite pd of
the augmentation, not an assertion of that finite pd.

If either regular injective dimension of A is finite, then

    χ(1-ℓ μ_τ)≡1  (mod mℓ).                         (1)

In particular:

- if χ=1 and m does not divide μ_τ, BOTH regular dimensions are infinite;
- if χ=-1 and ℓ does not divide 2, BOTH regular dimensions are infinite.

These conclusions need only the stated integer Euler row, not a finite
augmentation resolution. Neither Cartan matrix is assumed nonsingular.

### Proof

The actual flag Cartan matrix is

    C_A=[[B_(e,e), c_e],
         [(Bj)_e^t, 1+j^t c]].                       (2)

Use columns for its projective coefficients. Thus
C_A^t α=(0,...,0,1)^t. Define an integer source column β by

    β_e=α_e+χ j_e,       β_omitted=χ j_omitted.

The retained and final equations in (2) say

    (Bβ)_e=0,       β^t c=1-χ.                       (3)

If either regular dimension is finite, the two integer Cartan row lattices
are equal by the [Cartan-lattice theorem](2026-10-14-072344-cartan-lattices-close-the-initial-deletion-and-isolate-a-third-cosyzygy.md),
including its singular case. The difference of the new projective and
new injective rows is (μ_e^t,0). Hence it has integer projective Euler
coefficients γ. Eliminate their last coefficient by setting

    z=χ γ_e-γ_f α_e.

This is integral and satisfies

    B_(e,e) z=χ μ_e.                                (4)

Since β_omitted=χℓ at τ and zero elsewhere, equations (3)--(4), symmetry
of B, and χ≠0 give

    β^t μ=ℓ(χ μ_τ-B_(τ,e)z),
    β^t Bj=ℓ(Bβ)_τ.

Subtracting these identities in β^t c=1-χ gives

    1-χ=ℓ((Bβ)_τ+B_(τ,e)z-χ μ_τ).                  (5)

Both of the first two terms in parentheses are divisible by m. Reducing
(5) modulo mℓ proves (1). Setting χ=1 forces m|μ_τ. Setting χ=-1 already
forces ℓ|2 on reducing (5) modulo ℓ. Failure therefore rules out either
regular finiteness condition, as asserted.

## 2. Consequence for the higher fixed-source flags

Use the actual source and conventions of
[claims103--104](2026-10-14-082943-fourfold-augmentation-congruences-and-positive-coefficient-obstructions.md):

    k=F₂(q),    M_n=Ω_S^(-n)N,    e=1-p_+-p_-.

Its source Cartan entries are divisible by 32. Outside the full-envelope
stratum, an integral augmentation Euler row has odd χ, and the fourfold
calculation leaves

    n=3ℓ-3 or n=3ℓ-2,       ℓ∈4Z_(>0).

(The fourfold proof uses only this integer Euler row.) The omitted type
occurring in J_n is τ=p_+ in the first case and τ=p_- in the second,
always with multiplicity ℓ. The actual cosyzygy residue is

    dim(M_n τ)≡4 (mod 16).

Consequently simultaneous augmentation Euler integrality and either
regular finiteness require

    χ≡1+4ℓ  (mod 16ℓ).                              (6)

Indeed, reduce (1) modulo 16ℓ and use
(1-4ℓ)(1+4ℓ)≡1 modulo 16ℓ. Neither χ=1 nor χ=-1 can occur.
The stronger modulus-32ℓ version (1) retains the actual μ_τ modulo 32.

This is independent of the earlier
[modulo-eight conditions on H](2026-10-14-114336-a-two-adic-mixed-test-closes-projective-free-flags.md).
Those conditions do not suffice: the explicit realized class below meets
them but is excluded by (1).

## 3. A realized family with an integral augmentation row, now excluded

This section preserves the actual construction behind the numerical
arrays. Put

    K=[[4,2,2,1],[2,2,1,1],[2,1,2,1],[1,1,1,1]],  T=16K,

    H_ex=[[0,1,0,0],[1,0,0,1],[1,-1,0,1],[0,0,2,-2]],
    β=(-564,357,565,0; 752,-1175,-591,1056)^t,
    a=(-412,151,359,358)^t,
    b=(532,-381,203,42)^t.

Here a=Kβ_upper and b=Kβ_lower. H_ex itself is only a formal starting
array; no realization of H_ex is asserted. For any integer correction Z
satisfying

    Za=0,       Z^t b=0,                            (7)

set H=H_ex+Z and

    B(H)=32[[K,3K+8KH^tK],[3K+8KHK,K]].

Direct multiplication gives the finite identity

    (B(H)/32) β=(0,0,0,268;0,0,0,268)^t.            (8)

For Z=0 this is checked by the displayed arrays; (7) makes the added
terms vanish. This is an integer identity, not a homological computation.

An actual coefficient is available whenever H-H_* is entrywise
nonnegative, where

    H_*=[[1,1,1,0],[1,0,0,2],[1,0,0,2],[0,2,2,-2]].

Use the [controlled coefficient construction](2026-10-14-113757-controlled-tachikawa-coefficients-and-projective-free-bounds.md),
adjoin the projective bimodules with multiplicity matrix H-H_*, and
rebuild Λ,S,N with the retained branch and comparison maps. In particular
one may take Z=uv^t with

    u=(28,91,97,2)^t,       v=(26,2,28,1)^t.

Here b^t u=a^t v=0 and H-H_*≥0. The resulting actual class is

    H=[[728,57,784,28],
       [2367,182,2548,92],
       [2523,193,2716,98],
       [52,4,58,0]].                                 (9)

It satisfies the modulo-eight conditions of claim107. The following
argument also applies to every other realized H satisfying (7), including
sums of rank-one additions preserving that identity.

For any positive integer s, take

    ℓ=1056s,       n=3ℓ-2=3168s-2.

The only omitted type in J_n is p_-, with multiplicity ℓ. Set

    α_f=1,       α_e=(sβ)_e-(j_n)_e.

This is integral. Its retained Cartan equations follow from (8). For the
last equation, use the actual source coefficient column a_(n+1) with
c=B(H)a_(n+1). Its two omitted coordinates sum to zero:

    (a_(n+1))_(p_+,p_-)=(-(2ℓ+1)/4,(2ℓ+1)/4).

Equation (8) therefore gives (sβ)^t c=0, which is exactly the last
augmentation equation. Thus α is a genuine integer augmentation Euler
row for every one of these ordinary algebras.

Nevertheless μ_(p_-)≡4 modulo16, so 32 does not divide μ_(p_-).
The χ=1 case of (1) proves

    id(_(A_n) A_n)=id((A_n)_(A_n))=∞                (10)

for this entire realized family and every s≥1. In particular an integral
augmentation Euler solution, even together with claim107's coefficient
congruences, is not a viable finite-side certificate.

## Canonical implications

An actual projective padding can preserve augmentation Euler integrality
in arbitrarily large degrees while forcing both regular dimensions to
remain infinite. Preserving the coefficient χ=1 cannot repair this route;
a further construction must change it and satisfy (1), as well as the
other Cartan and actual module-map tests.

The written proof does not use the exploratory finite-field module probe
or finite matrix scans. They remain scratch diagnostics. No finite
augmentation resolution, finite regular side, or GSC counterexample is
claimed.
