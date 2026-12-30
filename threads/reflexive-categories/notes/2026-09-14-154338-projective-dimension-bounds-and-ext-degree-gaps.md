# Projective-dimension bounds and arithmetic obstructions for Ext-degree rules

Date: 2026-09-14T15:43:38+09:00
Agent: /root
Status: proved/agent; the specified finite witness is also checked over GF(5)

## Scope and results

The owner authorizes exploring homological conditions giving idempotent
assignments between proj and ref. We retain the Hom-finite additive
idempotent-complete category domain and the two-sided fp convention for ref_fp.
All algebra statements are over an arbitrary field k, with finite-dimensional
right modules and ordinary-composition endomorphism algebras.

This note gives a complete answer for rectangular projective-dimension
bounds, and a necessary arithmetic test for finite Ext-degree patterns.
The latter is sufficient only on the explicitly specified test family;
it is not a global idempotence classification.

## Classification of rectangular dimension bounds

For a,b∈N∪{∞}, let B_{a,b}(C) consist of reflexive F with finite
resolutions by finitely generated projectives on both sides, of lengths
at most a for F and at most b for F*. Here ∞ means any finite length,
not permission for an infinite projective dimension. Thus B_{∞,∞}=Θ.
For finite-dimensional algebras this says pd F≤a and pd F*≤b, with
finite dimensions required even when a bound is ∞.

**Theorem 1.** The assignment B_{a,b} is idempotent on the whole stated
category domain if and only if

    a=0, or b=0, or (a,b)=(∞,∞).                           (1)

The first two cases give proj; the last gives Θ. Every excluded parameter
pair has a finite-dimensional algebra witness over every field.

For the positive cases, a reflexive module whose dual is projective is
projective, since F≅F**. The result for Θ is claim 61. We prove all the
negative cases below, including the exceptional small pair (1,1).

### All finite positive pairs except (1,1)

Recall the
[distance-formula construction](2026-09-14-133944-no-least-symmetric-higher-representatives.md#a-distance-formula-for-all-higher-conditions).
For R=k(1→⋯→r)/J², let S_j be its simples, Q_j its length-two
projective-injectives, and T contain 1,r. Put

    M_T=(⊕Q_j)⊕(⊕_{t∈T}S_t),    A_T=End_R(M_T).

The equivalence H_T=Hom_R(M_T,−):mod R→ref A_T has, for j∉T,

    pd_{A_T} H_T(S_j)=min(T∩(j,r])−j,
    pd_{A_Tᵒᵖ} H_T(S_j)*=j−max(T∩[1,j)).                  (2)

The previously proved resolutions have exactly these lengths, and their
last Ext groups into the regular modules are nonzero, proving equality.
All other indecomposable reflexives are projective. In particular all
reflexives and their duals here have finite projective dimension.

Take finite a,b≥1, r=a+b+1 and T={1,r}. The only additional simple
admitted by B_{a,b}(A_T) is S_{b+1}. Write U={1,b+1,r}; the first
category is add M_U, equivalently proj A_U.

If b≥2, the missing S_b has original dimensions (a+1,b−1), but
dimensions (1,b−1) over A_U. It is therefore admitted on the second
application. If b=1 and a≥2, use S_3: its original dimensions are
(a−1,2), and its new dimensions are (a−1,1). Thus the second category
strictly contains the first under their common realization inside mod R.
Both have finite additive type, so their different indecomposable counts
also rule out an abstract equivalence.

### One positive finite bound and one infinite bound

For a finite positive a and b=∞, take r=a+3 and T={1,r}. The first
operation selects T together with all simple labels 3,...,r−1. S_2
has original right dimension a+1, but new right dimension one and
new dual dimension one; it is admitted on the second application.
All dimensions are finite by (2). For a=∞ and finite positive b,
reverse left and right, or take r=b+3: the first selected simple labels
are 1,...,b+1 and r, and the second operation also admits S_{b+2}.

### The pair (1,1)

This needs a different example. Let

    R=k(1→2→3→1)/J³.

Use indices modulo three. Its nine indecomposable modules are S_i of
length one, L_i=[S_i/S_{i+1}] of length two, and P_i of length three
with factors S_i,S_{i+1},S_{i+2}. The P_i are projective-injective.
Set

    M=R⊕S_2⊕L_2,      A=End_R(M),
    G=M⊕S_1⊕L_3,      Γ=End_R(G).

Both M and G are generator-cogenerators. As before, Hom_R(M,−) and
Hom_R(G,−) identify mod R with the respective reflexive categories.

Here is the criterion used to compute dimensions. For a minimal right
add M-approximation M_X→X, applying Hom_R(M,−) gives the projective
cover of Hom_R(M,X). Therefore its projective dimension is at most one
exactly when the approximation kernel belongs to add M. Dually, the
dimension of its algebra dual is at most one exactly when the cokernel
of a minimal left add M-approximation X→M^X belongs to add M.
Generator-cogenerator hypotheses ensure these maps are surjective and
injective, respectively.

For the four indecomposables outside add M the minimal approximations are:

| X | right approximation domain | kernel | left approximation target | cokernel |
|---|---|---|---|---|
| S_1 | P_1 | L_2 | P_2 | L_2 |
| L_3 | P_3 | S_2 | P_2 | S_2 |
| S_3 | P_3 | L_1 | L_2 | S_2 |
| L_1 | P_1⊕S_2 | L_2 | P_3 | S_3 |

The maps from or to a single indecomposable are the indicated quotient
or inclusion. The map P_1⊕S_2→L_1 combines the quotient and socle
inclusion; its kernel is L_2. This table gives projective-dimension pairs

    S_1: (1,1),  L_3: (1,1),  S_3: (2,1),  L_1: (1,2).

Consequently B_{1,1}(A)≃add G has seven indecomposables. For the two
objects still missing, the minimal add G-approximations are:

| X | right approximation domain | kernel | left approximation target | cokernel |
|---|---|---|---|---|
| S_3 | L_3 | S_1 | L_2 | S_2 |
| L_1 | P_1⊕S_2 | L_2 | P_3⊕S_1 | L_3 |

The new map L_1→P_3⊕S_1 combines the radical inclusion into P_3 and
the top quotient onto S_1. Its cokernel is L_3. Both missing objects now
have projective-dimension pair (1,1). Thus

    B_{1,1}(B_{1,1}(A))≃B_{1,1}(Γ)≃mod R

has nine indecomposables. This proves the remaining case of Theorem 1.

For an elementary check of the tables, write a uniserial module as U(i,l)
with top S_i and length l≤3. A map U(i,l)→U(j,m) is determined by
the image of its top in a layer t of the target satisfying

    0≤t<m,    j+t≡i (mod 3),    t+l≥m.

There is at most one such layer, so each Hom space has dimension at most
one. This criterion checks that every map from or into the selected
summands factors through the displayed approximations. The two-summand
maps are minimal: neither component factors through the other selected
component. The kernels and cokernels follow immediately from the indicated
inclusion and quotient maps. Hence the proof is valid over every field.

## Finite Ext-degree patterns: a necessary semigroup test

For finite subsets I,J⊆N_{>0}, let

    T_{I,J}(C)={F∈ref_fp C : Ext_C^i(F,P_c)=0 for i∈I,
                       Ext_{Cᵒᵖ}^j(F*,P^c)=0 for j∈J, all c}.

Put K_I=N_{≥0}\I and K_J=N_{≥0}\J. These record the degrees in which
nonzero Ext is permitted, with degree zero included formally. The coherence
condition is claim 62's restriction axiom (R), which is stronger than bare
idempotence.

**Theorem 2.** If T_{I,J} satisfies (R) on the full category domain, then
both K_I and K_J are closed under addition. On all the above radical-square-
zero line generator-cogenerator examples, with all their intermediate
generator-cogenerator enlargements, this condition is also sufficient for
(R). The same statements hold after imposing perfection on either or both
sides.

**Necessity.** Suppose x,y∈K_I are positive and x+y=n∈I. Choose
L>max(J∪{0}), r=L+n+1, and start with T={1,r} in (2). Put

    j=L+1,    v=j+x,    U={1,v,r}.

The module S_v has original right and dual Ext supported only in degrees
y and L+x. These are outside I and J, so adjoining S_v is allowed.
S_j was forbidden: its original right Ext degree is n∈I. But after
adjoining S_v its right and dual Ext degrees are x and L, both permitted.
This is an explicit failure of (R). For K_J use the opposite construction,
padding the right distance beyond max I. All modules concerned are perfect
on both sides by (2), so those additional conditions do not repair the failure.

**Sufficiency on the test family.** Start from any T containing the two
endpoints and enlarge to any U whose new simple labels pass the T_{I,J}
test relative to T. Suppose an unselected j passes relative to U. If b is
its nearest old selected label on the right and v its nearest new selected
label there, then either v=b, or

    b−j=(v−j)+(b−v).

The first summand is permitted because j passes relative to U. The second
is permitted because v passes relative to T. Addition closure therefore
makes b−j permitted relative to T. The identical left argument uses K_J.
Hence j already passed relative to T, which is exactly (R). ∎

Since I and J are finite, this says each is the gap set of an additive
cofinite submonoid of N_{≥0}, customarily a numerical semigroup. Initial
intervals are examples: their complements are {0,p+1,p+2,...}. The theorem
does not prove that every numerical-semigroup pattern works globally.

For instance I={1,4} fails because 2 is permitted but 2+2=4 is forbidden.
The pattern I={1,3} passes this necessary test: its complement is
{0,2,4,5,6,...}. Global coherence and idempotence of the symmetric rule
I=J={1,3} remain open in this investigation. If a nonempty finite I omits
1, it cannot define a coherent rule: addition closure and 1∈K_I would
force K_I=N_{≥0}. This assertion is about coherence, not a classification
of bare idempotence.

## Verification, limitations and canonical implications

The QPA verifier
`experiments/reflexive-categories/verify_bounded_pd_counterexample.py`
checks the nine-module census and both minimal-approximation tables over
GF(5), including minimality, injectivity, surjectivity, kernels and cokernels.
The local certificate is
`data/reflexive-categories/bounded-pd-counterexample.json`; the manifest is
`results/reflexive-categories/bounded-pd-counterexample.md`.
The engine is qpa-rust 0.1.0 through its Python binding; the session qpa
preflight passed. These computations verify the finite witness, while the
symbolic proofs establish both theorems over arbitrary fields.

The bounded exploratory probe that found the (1,1) witness inspected
self-injective truncated cycles; its earlier passing cases are not promoted
as a classification or additional evidence. No new reusable engine code was
needed. No exact literature attribution or novelty assertion for the two
theorems is made.

Rectangular dimension bounds are now completely classified as universal
idempotent rules. Optional finite resolutions are compatible with the theory;
positive finite cutoffs are not, even at (1,1). For finite Ext-degree patterns,
the numerical-semigroup obstruction narrows the coherent candidates, but
global sufficiency and the distinction from bare idempotence remain open.
