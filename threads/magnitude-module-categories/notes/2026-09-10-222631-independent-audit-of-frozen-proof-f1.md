# Independent mathematical audit of the frozen research proof F1

Date: 2026-09-10T22:26:31+09:00
Agent: Claude (Fable 5.1)

Audit target: [Frozen research proof, F1](2026-09-10-211227-frozen-research-proof.md),
committed as `93ffcd67` and unchanged at repository head `b051d77b`.
The audit covers mathematical correctness of Sections 1--13 and the
applicability of the literature inputs I1, I2, C1, C2, B1, B2, B3 as stated
in Section 2 and located in Appendix A, including the transitions between
them. It does not edit F1, the live manuscript, or the Lean development.
The reader is assumed to have F1 at hand; section and equation numbers
below refer to F1.

## Verdict

No false assertion and no missing argument affecting the theorem were
found. Every section was read in full and every load-bearing step was
re-derived; the seven literature inputs were checked against the local
source derivatives named in Appendix A. The audit records nine remarks.
All are interface imprecisions, unstated standard facts, or places where a
one-line explanation would help a reader; none changes a conclusion.

| Part of F1 | Audit result |
|---|---|
| Section 1, AR count (1.2) | Correct. |
| Section 2, inputs I1--B3 | Statements match the sources. I1 is paraphrased too narrowly for its use in (3.3) and (4.3); see A1. |
| Section 3, primitive factor | Correct. The additive-function hypotheses of I2 hold as stated. See A2, A3. |
| Section 4, reconstruction and unit boundary | Correct, including Lemma 4.2 and the coordinate identities for (4.2). |
| Section 5, realization and grading | Correct. Lemma 5.3 does not use strictness; see A4. |
| Section 6, nonnegativity and thinness | Correct, including the boundary cases of (6.2) and every order case of (6.5). See A9. |
| Section 7, Ext boundary compensation | Correct. See A5. |
| Section 8, deletion identity | Correct, including the crossing-arrow assignment. |
| Section 9, locality and support quotients | Correct. See A6. |
| Section 10, finite average | Correct. |
| Section 11, inequality | Correct. |
| Section 12, equality implies special biserial | Correct. See A7. |
| Section 13, converse | Correct. See A8. |

Claim 21 stays `proved/agent`. This is an agent audit, not an owner check.

## Findings

Each finding names its class in the sense of Appendix B of F1: false
assertion, missing argument, incorrect source match, or request for
further explanation.

### A1. The I1 paraphrase omits the case that (3.3) and (4.3) use

Class: incorrect source match (too narrow), no gap in the mathematics.

Section 2 states I1 as: a surviving ambient translate stays the translate
when the middle term has a surviving summand, and a translate may
disappear when the entire middle term disappears. The case used in (4.3),
and in (3.3) for a surviving `X` with `d_(tau_A X)=0`, is different: the
endpoint survives, the ambient translate is deleted, and the middle term
survives in part. The paraphrase does not say what the factor translate
is then.

The source does. Iyama II, Section 1.4(2) says that for `X` outside `C'`
the right sequence of `X` in `C/[C']` is the image of the right sequence
of `X` in `C` whenever the image of the middle term is nonzero, and is
`0 -> 0 -> X` otherwise. Section 1.4(3) makes the restricted translation
explicit: `tau^+' X := tau^+ X` if `tau^+ X` survives and some surviving
`Y` has a nonzero arrow to `X`; otherwise `tau^+' X := 0`. So a deleted
ambient translate gives a zero factor translate, which is what (4.3)
needs.

The case also has a direct proof inside `D`. The functor `F=(-)e` is exact
and faithful on `D`. If `(tau_A X)e=0`, then `(theta_A X)e -> Xe` is an
isomorphism, and the killed summands of `theta_A X` have zero
`e`-component. A map `W -> theta' X` whose composite to `X` lies in
`[mod B]` therefore has zero `e`-component, so it lies in `[mod B]`. The
weak kernel in `D` is zero.

Suggested correction: restate I1 as "the factor right sequence is the image
of the ambient right sequence, with the ambient translate replaced by zero
when it is deleted; if the whole middle term is deleted the sequence is
`0 -> 0 -> X`", citing Iyama II 1.4(2)--(3).

### A2. "tau-projective" is used without a definition

Class: request for further explanation.

Section 2 defines `ind_0^- C` as the set where `theta^- X=0`, and Section 3
uses it. From Section 4.1 onward the text uses "tau-projective" and
"tau-injective" without defining them. The intended meaning is Iyama's
`P C`, the indecomposables with `tau^+ X=0`, and dually `I C`; these differ
from `ind_0^+ C` and `ind_0^- C`, the sources and sinks. All uses are
consistent with this reading. One sentence in Section 2 would remove the
ambiguity.

### A3. The module side of the abstract realization is immaterial

Class: request for further explanation.

Section 3 applies I2 "with its opposite-side version when needed" and
Section 4.1 starts "using the appropriate module side". This is justified,
and the reason can be stated. The cited theorem lists conditions (1)--(5)
and their opposite-side versions as all equivalent. Its proof runs
`(1) <=> (2) <=> (3) <=> (4)^op <=> (5)^op` together with `(2) <=> (2)^op`,
so both `(3)` and `(3)^op` follow from `(5)` for `D`. Whichever side the
construction of `pr Gamma` from an additive generator produces, `D` is
equivalent to some `mod_sp R`, and Section 4.1 proceeds on that side. The
hypotheses of `(5)` were checked: `d` is positive, `d(phi^+ X)=[X=P]`
vanishes off `P C` because `P` has `tau^+ P=0`, `d(phi^- X)=[X=I]` vanishes
off `I C`, and `d^-={I}=ind_0^- D`.

### A4. Lemma 5.3 does not use strictness, and its minimality inputs

Class: request for further explanation.

The hypothesis "strict" in Lemma 5.3 is never used; the proof uses the
identity of the right sequence at `X` with the left sequence at `tau X`
and the uniqueness of minimal left almost-split maps. Two minimality
facts enter silently: the first map of Iyama's sequence is a minimal left
almost-split map, and the second map is right minimal, so that its
components form bases of the incoming irreducible spaces. Both follow from
condition (i) of Iyama's definition, `f,g` in the radical: if `g` vanished
on a summand `W` of the middle term, the weak-kernel property would make
`W` a summand of `tau X` with a split-epic component of `f`, contradicting
`f` in the radical. This is standard, but the lemma is stated for an
abstract tau-category, so a sentence would make it self-contained.

### A5. Two one-line facts in Section 7.2

Class: missing argument, trivially supplied.

Extension closure of `mod B` in `mod A` is asserted. It holds because
`J=AeA` is idempotent: for an extension `0 -> M' -> M -> M'' -> 0` of
`B`-modules, `MJ` lies in `M'` and `M'J=0`, so `MJ=MJ^2=0`. Second, the
sentence "restriction is surjective onto `Hom_A(R(q),q)=End_A(R(q))`"
reads as if the equality were given. The argument is: the restriction
`End_A(q)=k -> Hom_A(R(q),q)` is onto a nonzero space, so
`Hom_A(R(q),q)` is the line spanned by the inclusion, and
`End_A(R(q))` embeds in it by composing with the inclusion. Hence
`End_A(R(q))=k`.

### A6. Basicness of the support quotient

Class: request for further explanation.

Section 9.2 applies (8.3) to `A'=A_K/(S cap K)`, and (8.3) is stated for
basic algebras. `A_K` is basic because distinct objects of a locally
bounded category are nonisomorphic, so every `A_K(x,y)` with `x != y` is a
radical space. This also shows that no object of `K` becomes zero in the
object quotient. The text does not say so.

### A7. The multiplicity clause of C1

Class: source match slightly stronger than quoted, harmless.

C1 says the standard form has "the same full AR translation quiver,
including multiplicities". The cited passage in Bretscher--Gabriel 3.1
says "has the same Auslander--Reiten quiver". Multiplicities matter only
if multiple arrows can occur; for representation-finite algebras over an
algebraically closed field they cannot (Bautista's theorem, no locator
checked in this audit). Nothing in F1 needs more than the vertex count,
the arrow count, and the two boundary sets, all of which the translation
quiver records. If the clause is kept, a locator for the no-multiple-arrows
fact should be added; otherwise the clause can be dropped.

### A8. An unlisted standard input in Section 13

Class: request for further explanation.

Section 13 begins "let `A` be representation-finite and special biserial;
in particular it is biserial". The implication special biserial implies
biserial is not among I1--B3. It is standard (Skowroński--Waschbüsch,
1983), but Section 2 claims to list all imported results, so it should be
added to B2 or B3 with a locator. The socle reduction in B3 was checked
against Skowroński--Waschbüsch, Section 2, first paragraph, which states
it for left modules and refers to its source for the proof; F1's
opposite-side use and the observation that `alpha` is duality-invariant
are correct.

### A9. The distinguished lines in (6.5) are attained

Class: request for further explanation.

The proof that `End(X)=k` for the two-dimensional `T`-space (6.5) needs
each of the three lines `A_0`, `B_0`, `C_0` to occur as some `X_s`. They do:
`X_u=A_0`, `X_t=C_0`, `X_v=B_0`. The text says "its three distinct
distinguished lines" without noting this. All order cases of (6.5) were
checked separately; see the verification record below.

## Verification record

The following is what was actually re-derived, so that a later reader can
see where the audit effort went.

Section 1. `H_A Phi_A=Id` from the Hom-exact sequences with cokernel
`Hom(-,X)/rad(-,X)`; the sum `1^T Phi_A 1=2N-n-a` gives (1.2) and the
density form. Definitions of biserial and special biserial match those of
Pogorzały--Skowroński (p. 464) and Skowroński--Waschbüsch (p. 172).

Section 3. Survivors of `D` are the `X` with `Xe != 0`; `End_D(X)=k`;
`F=(-)e` is faithful because a map vanishing on `Xe` kills `XJ` and
factors through `X/XJ`; `P` and `I` are the unique source and sink by
directedness. Equation (3.3) in all four cases (ambient nonprojective
with surviving or deleted translate, ambient projective with or without
surviving radical summand), using A1's reading of I1.

Section 4.1. The passage `R -> R'=R/ann(I_0)`: annihilation of `mod_sp R`
by `a`, projectivity of old projective simples over `R'`, injectivity of
`R' -> I_0^s` using central generators, coincidence of `mod_sp R'` and
`mod_sp R`, and the identification of tau-projectives with indecomposable
projectives through kernels of minimal right almost-split maps. The
Morita step and the composition convention making `D(U,-)` a right
`Lambda`-module.

Section 4.2. Lemma 4.2 as stated; the chain
`dim Hom(e_Q Lambda,J_0)=dim J_0 e_Q=dim e_Q Lambda e_s=dim Hom(S,e_Q Lambda)=d_Q`
with `J_0=D_k(Lambda e_s)`; that `H(P)` is one-dimensional, hence the
unique projective simple.

Section 5. Normalization of boundary maps through `F`; the order (5.1)
with `P` greatest; the socle criterion for representations of the
incidence category; `K_empty=P` and `K_T=I`. Lemma 5.3: the inductive
choice of arrows, minimality of the assembled left map from radical
nilpotence, exactness of (5.4) by factoring through the last arrow, and
the induction identifying `M(Z,-)` with `C(Z,-)`. Purity: the degree
projection is an endomorphism in `T-Sp`, lifts by fullness, is idempotent
by faithfulness, so `F(X)` is homogeneous; every morphism of `D` is
homogeneous of degree equal to the grade difference.

Section 6. Recurrence (6.2) for `1<=j<L`, the initial value `v_0+v_1-a_0=1`,
the sum giving `a_D=2h-L-2` and `epsilon=L-m`, and the cases `L=0,1`.
Existence of a saturated chain of upward-closed sets. All inclusion cases
of (6.5) for `s<=s'` with `s` in each of the five strata; the two maps
preserve subspaces and compose to the inclusion; `End(X)=k`. The common
adapted basis for two filtrations and the resulting splitting into
one-dimensional `T`-spaces.

Section 7. (7.1) by the AR cycle; (7.2) with both quotient identifications
by the simple-top and simple-socle arguments; (7.3) from (4.3). Relative
sequence (7.4): right almost-split by adjunction, epic by the projective
cover, kernel `R(q)` nonzero by an injective `Ext` comparison and AR
duality, `R(q)` indecomposable, minimality from indecomposability of the
kernel. (7.5), (7.6) with `c_XN` as multiplicities in `R(Z)`. (7.7) and
both cases of (7.8). (7.9) from the isomorphism of restriction on lines.
The derivation of (7.10) including the injectivity of
`Hom(p,E) -> Hom(Z,E)`. Injectivity in (7.11) and the vanishing of the
`V_0` component via (7.8). The chain (7.12).

Section 8. Internal arrows of `H` equal arrows of `D` because
`[mod B](X,Y)` lies in `rad_A^2(X,Y)` for survivors. Both lines of (8.1).
The crossing-arrow assignment: multiplicity one from (4.3), the bijection
onto meshes with translation endpoints on opposite sides, and that no
whole-mesh uniqueness is needed. The mesh counts and `r=z-(p-1)`.

Section 9. Finiteness of `Pcal(Y)`, `H_x`, `W_x`, `V_x`. Locality of
indegree through `rad_S^2` and of nonprojectivity through the fixed-data
map `b_Y`. The object quotient (9.2) and its module category; commutation
of deletions; both directions of (9.3).

Section 10. The averaging lemma: telescoping, equivariance, the bijection
`(Y,gx) -> g^(-1)Y`, uniform restriction of a uniform ordering, the weight
`|S|!(m-|S|)!/(m+1)!`, and that weights sum to one. Freeness on
indecomposables from torsion-freeness. (10.4) from Gabriel 3.6(b),(d) and
Bongartz--Gabriel 3.2. (10.5) from Bongartz--Gabriel 3.1(c) applied to the
deleted orbit and Gabriel 3.6 applied to `C/(O)`, with the note's own
density argument. Identity (10.6) and the equality case (10.8).

Sections 11--13. The induction; thinness on the cover; representability of
`P_x` in `A_K`; B1; pushdown of uniserials by induction on length and of
the sum sequence; `beta_L=max b_i` by duality; B2. The weighted identity
(13.1) including the injective case of the `Hom(-,S)` sequence; (13.2);
the rejection count under (1.2); the order inequality-then-converse.

## Source checks made in this audit

Read against the local derivatives named in Appendix A of F1:

- Iyama II, Section 1.4(2)--(3): factor tau-category and restricted
  species (I1). See A1.
- Iyama IV, TeX lines 379--401 (tau-sequence axioms, uniqueness,
  `(X]=[tau^+ X)`, mutually inverse bijections), 403--405 (additive
  functions, defect sets), 707--736 (the realization theorem with all
  opposite-side versions and its proof chain), 1296--1300 (factor
  species restatement) (I2).
- Gabriel, Theorem 3.6(a)--(d) and its multiplicity convention (C1, C2).
- Bongartz--Gabriel, Section 3.1(c) (object-deleted covering is a covering
  functor) and Proposition 3.2 (exact pushdown, representables, radicals,
  projectivity) (C2).
- Bretscher--Gabriel, Section 3.1 (standard form, same AR quiver, Galois
  covering by the projective points of the universal mesh category) (C1).
- Pogorzały--Skowroński, definition of biserial (p. 464) and
  Proposition 1 (B1).
- Skowroński--Waschbüsch, definitions of `beta_L`, `beta_R`, `beta`
  (p. 172), Corollary to Theorem 1 (p. 173), and the socle reduction
  (p. 178) (B2, B3).
- Børve--Horiatakis--Kalck, the similarity matrix and magnitude of
  `ind`, the product formula, the Drozd--Kiričenko rejection lemma and its
  magnitude and rank consequence (Section 1 and B3).

Not re-verified in this audit, inherited from earlier source checks: the
height function of Bongartz--Gabriel 1.6 as the reason `mod C` is directed,
Theorem 2.9 there, the free fundamental group (only the corollary
statement in Section 4.2 was read), the existence of the standard form in
every characteristic, and the proof of Pogorzały--Skowroński
Proposition 1.

## Canonical implications

None for claim status. Claim 21 remains `proved/agent`. F1 stays
unchanged; the corrections suggested in A1--A9 are exposition and
interface repairs for a later version, not mathematical changes.
