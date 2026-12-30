# Cokernel lifting fails for a cyclic Nakayama algebra

Date: 2026-09-11T13:40:04.575375+09:00
Agent: /root
Status: proved/agent; full negative answer to the source question

## Statement and source

Hafezi–Nasr-Isfahani–Wei, *rICE-closed subcategories induced by the morphism
category of projective modules*, [arXiv:2410.17965v2](https://arxiv.org/abs/2410.17965v2),
ask whether their cokernel inclusion is always an equality for a τ-rigid
module M over an Artin algebra Λ. In their notation, put

```text
P(Λ) = Mor(proj-Λ),
M̄ = X_M ⊕ (Q → 0) ⊕ (Λ —id→ Λ),
```

where X_M is the minimal projective presentation of M and Q is the basic
sum of projectives satisfying Hom(Q,M)=0. The question is

```text
Cok(Cok_P(Λ) M̄) = Cok_mod-Λ M ?
```

Here `Cok_C R` consists of cokernels of admissible maps between objects of
add R in the exact category C. The outer Cok is the ordinary cokernel
functor from projective morphisms to modules. In mod-Λ every map is
admissible. In P(Λ), conflations are short exact sequences in each component,
and admissibility is essential.

Exact locators in `source/rICE-closed-Final.tex`:

- definitions of admissibility and Cok: lines 465–481;
- the construction of M̄ and its bijection: 1762–1779;
- the inclusion: 1784–1792;
- the hereditary case: 1796–1811;
- the general equality question and stated lifting difficulty: 1823–1834;
- the support τ-tilting case: 1977 onward.

The target is an explicit question in a Remark, not a formally labelled
Conjecture. It is eligible under the owner's broader brick-pool mandate,
which permits questions and free pivots. This is allocation 55. The
counterexample below refutes the full general assertion and works over every
field. It does not assume that M is support τ-tilting.

## The algebra and ordinary cokernel

Let k be any field. Use finite right modules and traversal-order path
products. Let

```text
Q: 1 —a→ 2 —b→ 3 —c→ 1,
Λ = kQ/J⁵,
P_i = e_i Λ,
S_i = top P_i,
M = P_1 ⊕ S_2.
```

There are three paths of each length 0 through 4, so dim Λ=15. The
indecomposable projectives have successive composition factors

```text
P_1: 1,2,3,1,2;
P_2: 2,3,1,2,3;
P_3: 3,1,2,3,1.
```

In particular soc P_1=S_2. Let X=P_1/soc P_1. The inclusion sends the
basis vector of S_2 to the length-four path abca in P_1, and gives

```text
0 → S_2 → P_1 → X → 0.
```

Thus X belongs to Cok_mod-Λ M. Its dimension vector is (2,1,1).

The minimal presentation of S_2 is `P_3 —b→ P_2 → S_2 → 0`, where the
first map sends e_3 to b. Applying Hom_Λ(-,Λ) gives `Λe_2 → Λe_3`,
whose image is rad(Λe_3): every nontrivial surviving path ending at 3 ends
in b. Hence Tr S_2 is the left simple at 3 and τS_2=D Tr S_2=S_3.
Since τP_1=0,

```text
Hom(M,τM) = Hom(P_1⊕S_2,S_3) = 0.
```

So M is τ-rigid. It is sincere because P_1 contains every simple type;
therefore Q=0 in the source's construction. It has only two indecomposable
summands, and its support has three vertices, so it is not support
τ-tilting. This keeps the example outside the source's positive theorem.

## An obstruction that includes nonminimal presentations

Write u_i=[P_i] for the basis of K₀(proj-Λ). For a projective morphism
Z=(U→V), put G(Z)=[V]−[U]. For a module Y, let g(Y) be this vector for
its minimal projective presentation. Define the integral linear functional

```text
ℓ(x_1 u_1+x_2 u_2+x_3 u_3) = x_2+x_3.
```

Two facts give the obstruction.

**Fact 1.** If R is rigid in P(Λ), every object Z of Cok_P(Λ) R admits a
conflation `R_1 → R_0 → Z` with R_0,R_1 in add R. Consequently, if ℓG
vanishes on every indecomposable summand of R, it vanishes on every such Z.

Here is a proof of the exact-category ingredient. The category P(Λ) is
hereditary: its objects `(0→P)` and `(P —id→ P)` are projective, and every
`(U —d→ V)` has a projective resolution

```text
0 → (0→U) → (U —id→ U) ⊕ (0→V) → (U —d→ V) → 0.
```

The last map is identity on U and `(d,id)` in the other component; its
kernel is `(0→U)`. For rigid R, one has Fac R ∩ Sub R = add R. Indeed,
for W in the intersection choose an inflation W→R' that is also a left
add R-approximation, by appending an existing inflation to a finite
approximation. Write Y for its cokernel. Applying Hom(-,R) shows
Ext¹(Y,R)=0. Since W is a deflation image of an object R'' in add R,
heredity gives Ext¹(Y,W)=0. The inflation W→R' therefore splits and
W lies in add R. Now the image of an admissible map between objects of
add R lies in Fac R ∩ Sub R, proving the required conflation. Additivity
of G in componentwise exact sequences proves the last assertion.
This also checks directly the source's Proposition `Prop. Cok.Ice-subcatgory`,
lines 636–655, rather than depending on a guessed interpretation of Cok.

**Fact 2.** For every projective morphism Z with ordinary cokernel Y,

```text
G(Z) = g(Y) − [T]
```

for some finitely generated projective module T. In particular, if ℓ(u_i)≥0
for all i, then `ℓG(Z) ≤ ℓg(Y)`.

To see this, split the projective cover P₀(Y)→Y out of V→Y. The extra
projective summand of V is covered by U and splits off as a contractible
summand `(P —id→ P)` of Z. The remaining map has target P₀(Y) and image
ΩY. Split the projective cover P₁(Y)→ΩY out of its source. The remaining
projective summand T maps to ΩY through P₁(Y), so a change of basis makes
its map zero. Thus Z is a direct sum of the minimal presentation of Y,
a contractible projective morphism, and `(T→0)`, proving the formula.
This is why adding extra projectives cannot repair the obstruction.

Together the facts imply the following useful criterion: if R is rigid,
ℓ vanishes on G of each indecomposable summand of R, and ℓ(u_i)≥0,
then every module Y in Cok(Cok_P(Λ) R) satisfies ℓg(Y)≥0.

## Applying the obstruction

For the chosen M the augmented presentation R=M̄ has five indecomposable
summands:

```text
A₀=(0→P_1),   B=(P_3 —b→ P_2),
I_i=(P_i —id→ P_i), i=1,2,3.
```

Each listed object is indecomposable; in B both projectives are
indecomposable and the differential is nonzero. Their G-vectors are

```text
G(A₀)=u_1,      G(B)=u_2−u_3,      G(I_i)=0.
```

They all have ℓG=0.

For completeness, R is rigid independently of the source's τ-rigid-to-rigid
lemma. For projective morphisms `d:U→V` and `d':U'→V'`, extensions in P(Λ)
are represented by maps U→V', modulo maps of the form h d+d't. This
follows by splitting the two component sequences and changing their
splittings. Thus A₀ and the I_i have no outgoing extensions, and the I_i
have no incoming extensions. The only remaining pairs are (B,A₀) and
(B,B). The space Hom(P_3,P_1) is spanned by ab, which is the composite
of `P_3 —b→ P_2` with the map taking e_2 to a. The space Hom(P_3,P_2)
is spanned by b and bcab; both factor through the differential of B,
using the identity and the endomorphism of P_3 given by cab. Thus both
remaining Ext¹ groups vanish. No characteristic assumption occurs.

The minimal projective presentation of X is

```text
P_2 —abca→ P_1 → X → 0.
```

The first map covers the simple socle S_2 of P_1, so
`g(X)=u_1−u_2` and `ℓg(X)=−1`. By Fact 2, every projective morphism Z
with cokernel X satisfies

```text
ℓG(Z) = −1 − multiplicity_(P_2)(T) − multiplicity_(P_3)(T) < 0.
```

By Fact 1, every Z in Cok_P(Λ) M̄ has ℓG(Z)=0. Therefore no such Z has
cokernel X. We have proved

```text
X ∈ Cok_mod-Λ M \ Cok(Cok_P(Λ) M̄).
```

This proves strict inclusion over every field and answers the source's
general question negatively.

## Verification and source audit

The authoring agent checked the proof against the exact admissible-map
definition, the projective-presentation augmentation, right-module and path
conventions, the two known positive cases, and arbitrary extra projective
summands. The auxiliary hereditary-exact argument and the specific rigidity
calculation are included above. This is proved/agent, not owner-checked or
independently agent-reviewed.

The [QPA certificate and manifest](../../../results/brick-conjectures/rice-cokernel-counterexample.md)
verify the algebra, socle inclusion, τ-rigidity, sincerity, minimal projective
terms and separating functional over Q, F₂ and F₅. Generation and a separate
verification pass succeeded. The argument above, not those three fields,
establishes arbitrary-field validity and excludes every presentation.

The target and proof were developed in this campaign. Internal searches by
source identifier, authors, rICE and the cokernel formulation found no earlier
resolution. They found only the previous turn's source-screening note.
The old rigid-semibrick and wide-lattice counterexamples are not reused.

The arXiv landing page still lists v2, revised July 1, 2026. The source
retains the equality question. The forward-citation command

```sh
uv run python tools/reference_citations.py arxiv:2410.17965v2 --json
```

returned four records after an initial rate-limit failure. Semantic Scholar
resolved and paginated completely; OpenAlex failed to resolve the changed
title, so overall coverage remains incomplete. Querying the earlier title
also failed. The successful partial output is preserved at
`data/brick-conjectures/rice-cokernel-counterexample.citations.json`.
The four returned works were screened in their versioned sources:

- Uchida, arXiv:2503.11184v1, classifies two-fold torsion classes from τ-rigid
  modules and studies the ordinary cokernel construction. It does not identify
  that construction with the image of the admissible projective-morphism one.
- Berggren–Serhiyenko, arXiv:2512.13893v1, `tilting.tex`, cites the source at
  line 170 for a tilting-object correspondence and studies duplicated algebras.
- Yang–Qin, arXiv:2502.03887v1, concerns transport through recollements.
- Hafezi–Wei, arXiv:2307.10715v1, studies Auslander–Reiten theory in P(Λ).

No matching refutation was located. This search does not certify publication
priority. The counterexample and all-field proof were obtained here.

## Canonical implications

Record the strict inclusion as Claim 36 and exclude this question from new
selection. This completes allocation 55 and the current free-choice goal:
38 resolutions in total, 16 positive and 22 negative, across 55 allocations.
The preceding symmetric Boolean decomposition target (54) and configuration
space equality target (53) remain open. No new manuscript is authorized or
edited, and every parallel-pool and source exclusion remains in force.
