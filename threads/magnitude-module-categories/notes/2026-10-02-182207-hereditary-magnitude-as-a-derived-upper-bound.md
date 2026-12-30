# Does a hereditary heart maximize magnitude?

Date: 2026-10-02T18:22:07+09:00
Agent: Codex (Astra, high)
Status: question for discussion; exact finite evidence, no general inequality proved.

Follow-up: [decisive formula/literature check](2026-10-02-183230-derived-magnitude-formula-check-and-decision.md)
settles type A by known results, specifies the module-heart class and proves
the limited characteristic-5 scalar-extension deduction. D/E remain questions.

This note assumes finite-dimensional representation theory and basic derived
categories. It records a bounded question-discovery cycle authorized by the
owner's coordinating assistant. It does not change the frozen manuscript,
claim statuses, or the thread's existing campaign.

## Question and why it arises

Let k be algebraically closed, Q a connected Dynkin quiver of type Delta,
and h_Delta its Coxeter number. For a representation-finite algebra A, put
chi(mod A) = 1^t H_A^{-1} 1, where H_A has entries dim_k Hom_A(X,Y),
indexed by the indecomposable finite-dimensional right modules.

**Candidate question.** If a finite-dimensional k-algebra B satisfies
D^b(mod B) equivalent to D^b(mod kQ), must

    chi(mod B) <= h_Delta - 1?

The first, narrower test is B = End_H(U), with H = kQ and U a basic
classical tilting right H-module. Right End_H(U)-modules use precomposition
on Hom_H(U,-). Opposite conventions leave magnitude unchanged.

The known formula chi(mod kQ) = h_Delta - 1 is striking because the right
side belongs to the derived Dynkin type, while the left side depends on
the chosen module heart. Tilting is already known to change magnitude.
The question is whether the hereditary value still has an extremal meaning.
This is a structural comparison question, not a proposed new invariant.

All B in this particular derived equivalence class are representation-finite:
every derived indecomposable is a shift of one of the finitely many Dynkin
indecomposables, and a heart cannot contain two different shifts of the same
indecomposable, by vanishing of negative Hom in a heart. Thus magnitude is
defined here. This observation does not assert representation-finiteness
for arbitrary derived equivalence classes.

## Known results and preliminary novelty check

Borve, Horiatakis and Kalck, *Magnitude of module categories*,
[arXiv:2607.07555v1](https://arxiv.org/html/2607.07555v1), prove the Dynkin
formula and explicitly give a tilted D4 Nakayama algebra of magnitude 4,
as opposed to the hereditary value 5. Neither the failure of derived
invariance nor a strict decrease is new.

Local primary source:
`references/items/arxiv/2607.07555v1/source/magnitude.tex`,
labels `thm:Dynkin` and `rem:tilting` (lines 952-968 and 995-1001
in the checked snapshot). Its generic upper bound by the number of
indecomposables is weaker than the proposed bound. The thread's
[standard-constructions note](2026-09-04-150000-magnitude-under-standard-constructions.md)
also already records non-invariance under tilting.

A targeted check of this source, the current manuscript, relevant thread
records, and public searches for magnitude/hereditary/tilting/maximal did
not find this exact upper-bound question. This is a preliminary novelty
check, not a claim that the question is new or that no theorem implies it.
No broad independent audit was started.

The heart construction used below is standard Brenner-Butler/HRS tilting:
Happel-Reiten-Smalo, *Tilting in Abelian Categories and Quasitilted Algebras*,
introduction pp. 1-4. Local primary-source extraction:
`references/derived/text/happel-reiten-smalo-tilting-in-abelian-categories.txt`,
lines 128-159 and 251-269. No new tilting equivalence is claimed.

## A precise comparison and its obstruction

For U as above, let

    T = {M : Ext^1_H(U,M) = 0},
    F = {N : Hom_H(U,N) = 0}.

The tilted heart equivalent to mod End_H(U) has indecomposables T and F[1].
Hereditary splitting of complexes gives this description. Some old
indecomposables can belong to neither T nor F. In the order T, F[1], its
Hom matrix is

    H_heart = [ H_T   E   ],   E_MN = dim_k Ext^1_H(M,N).
              [  0    H_F ]

Here H_T and H_F are Hom matrices of the full additive subcategories.
They are invertible: the Dynkin category is directed and its indecomposable
endomorphism rings are k. Empty blocks contribute zero. Block inversion gives

    chi(heart) = chi(T) + chi(F) - 1^t H_T^{-1} E H_F^{-1} 1.

This identity is an elementary verified derivation from standard facts,
not a proof of the desired upper bound. Although E is nonnegative, the
inverse-matrix weights can have either sign. The following finite witness
rules out a naive nonnegative-cross-correction argument.

## Small discriminating experiment

The source-faithful QPA experiment uses GF(5), right modules and row actions.
For D4 with arrows 0 -> 1, 0 -> 2, 0 -> 3, AR knitting exhausts the 12
indecomposables. Filtering the 495 four-element subsets by Ext-rigidity
gives all 20 basic classical tilting modules for this orientation.
The script computes all Hom and Ext dimensions and inverts every heart
matrix over the rationals, without floating-point approximations.

| Heart magnitude | Number of tilting modules |
| --- | ---: |
| 5 | 17 |
| 4 | 3 |

This is one orientation and one classical-tilting chamber, not all hearts
of D^b(D4). The executed field is GF(5); no characteristic-zero run is
claimed. The main algebraically closed-field question remains open here.

For one explicit U the summand dimension vectors, ordered central vertex
first, are

    (0,1,0,0), (1,1,0,0), (1,1,0,1), (1,1,1,0).

The result is chi(T)=2, chi(F)=1, cross correction=-1, chi(heart)=4.
The unique omitted old indecomposable has vector (1,1,1,1).
For an independently inspectable signed certificate, order T as

    (0,1,0,0), (1,0,0,0), (1,1,0,0), (1,0,1,0),
    (1,0,0,1), (1,1,0,1), (1,1,1,0), (2,1,1,1),

and F as (0,0,1,0), (0,0,0,1), (1,0,1,1). Then

    1^t H_T^{-1} = (1,-1,0,1,1,0,0,0),
    H_F^{-1} 1   = (0,0,1)^t,
    E H_F^{-1} 1 = (0,1,1,0,0,0,0,0)^t.

Their product is -1: adding the cross Hom block increases the sum of the
two component magnitudes from 3 to 4.

A single A3 control separates loss of objects from loss of magnitude.
For 1 -> 2 -> 3 and U with vectors (1,1,1), (0,0,1), (1,0,0), the tilted
heart has five rather than six indecomposables, omitting (0,1,1), yet
magnitude stays 3. In D4 the displayed one-object loss accompanies a
drop from 5 to 4. Thus an explanation based only on the number of omitted
objects fails even in these minimal examples.

The JSON contains every dimension vector, Hom/Ext matrix, tilting subset,
heart matrix and exact value. See the
[execution manifest](../../../results/magnitude-module-categories/tilting_magnitude_probe.md)
and [script](../../../experiments/magnitude-module-categories/tilting_magnitude_probe.py).

## Handoff and stopping point

**Established within this cycle:** the standard block formula; exact GF(5)
outputs for the stated 20 tilts and one control; failure of the proposed
sign and object-count shortcuts.

**Not established:** the bound for all classical tilts, its extension to
iterated tilts or arbitrary equivalent module hearts, an equality
classification, or novelty of the general question.

The useful next question is whether the change in the AR meshes gives a
compensation inequality bounding the signed block expression by h_Delta-1,
first for classical tilts. A negative cross correction alone is not a
counterexample to the upper bound. Conversely, a one-step bound from a
hereditary heart would not establish the all-hearts question.

This candidate is returned for discussion now. Do not automatically expand
the enumeration or begin a new proof campaign. If the direction is chosen,
first check whether existing derived-directed/mesh formulas already imply
the inequality, then examine one iterated tilt only to resolve a specific
obstruction. There are no operational blockers.
