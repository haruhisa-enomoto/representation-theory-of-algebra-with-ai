# Perfect-reflexive minima and failure of finite enlargement

Date: 2026-09-14T18:42:25+09:00
Agent: /root
Status: proved/agent; the accompanying QPA certificate is verified-computationally over GF(5)

## Scope and definitions

After the elementary-generation minimum obstruction, the owner authorizes
continuing beyond that family. This note tests the finite-resolution
operation Θ, whose minimum question was still open in the thread.

For a finite-dimensional algebra A write

    Θ_r(A)={X∈ref A : pd_A X<∞},
    Θ_l(A)={X∈ref A : pd_{Aᵒᵖ} X*<∞},
    Θ(A)=Θ_r(A)∩Θ_l(A).

Here X*=Hom_A(X,A), all modules are right modules unless specified, and
endomorphism algebras multiply by ordinary composition. On general
Hom-finite categories, perfection means existence of a finite resolution
by finitely generated projectives. Each of these three operations is
already proved uniformly idempotent. None has a general minimum theorem:
the counterexample below applies to all three, including their unpointed
k-linear equivalence classes.

The investigation also finds a separate failure: adjoining an object already
in Θ(A) need not preserve Θ-equivalence. This does not contradict either
idempotence or the weaker restriction condition (R).

## Module-category values and finite global dimension

**Theorem 1.** Let R be any finite-dimensional algebra and T be any one of
Θ_r, Θ_l, Θ. Then T(A)≃mod R k-linearly if and only if

    A≅End_R(M)

for a finite generator-cogenerator M with gl.dim End_R(M)<∞. Repetitions
in M are allowed; the corresponding basic formulation is up to Morita
equivalence. In particular these three operations have the same algebra
representatives whenever the specified value is an entire module category.

First take a generator-cogenerator M, set B=End_R(M), and use the established
equivalence

    H=Hom_R(M,−):mod R ≃ ref B,
    (HX)*≅Hom_R(X,M).                                  (1)

Then

    Θ_r(B)=ref B ⇔ gl.dim B<∞,
    Θ_l(B)=ref B ⇔ gl.dim B<∞,
    Θ(B)=ref B   ⇔ gl.dim B<∞.                         (2)

**Proof of (2).** Finite global dimension gives both finite-projective-
dimension conditions; left and right global dimensions of a finite-dimensional
algebra agree. Conversely assume all reflexive right B-modules have finite
projective dimension. A projective presentation of any finite B-module Y
has the form

    H(M_1)→H(M_0)→Y→0,       M_0,M_1∈add M.

Full faithfulness lifts its first map to f:M_1→M_0. Left exactness of H
identifies the second syzygy in this presentation with H(ker f), which is
reflexive by (1). Thus every finite B-module has finite projective dimension.
Applying this to the finitely many simples gives a finite bound on gl.dim B.

For the left condition use the opposite generator-cogenerator DM over Rᵒᵖ,
whose endomorphism algebra is Bᵒᵖ. Duality identifies all reflexive left
B-modules with the duals of reflexive right B-modules, so the same argument
applies. This proves (2).

To prove the full theorem, an equivalence T(A)≃mod R extends to a reflexive
equivalence, using the established extension theorem for intermediate
categories and the realization mod R≃ref End_R(R⊕DR). Because its restriction
already covers the entire target, T(A)=ref A. The generator-cogenerator
reconstruction of an algebra with reflexive category mod R then gives
A≅End_R(M). Apply (2). The converse follows directly from (1)–(2). ∎

The generator-cogenerator reconstruction and its elementary proof are in
the [earlier higher-minimum note](2026-09-14-133944-no-least-symmetric-higher-representatives.md#generator-cogenerators-and-the-ambient-reflexive-category).
No assumption that R is representation-finite is used in Theorem 1.

## Relative resolutions used below

For a generator M and X∈mod R, let p_X:M_X→X be a minimal right
add M-approximation, and put Ω_M X=ker p_X. This means M_X∈add M
and every map from an object of add M to X factors through p_X. The map
is surjective because M is a generator. Applying H gives

    0→H(Ω_M X)→H(M_X)→H(X)→0.

The last map is a projective cover: it is surjective and right minimal,
and H is fully faithful. Thus these kernels calculate the ordinary
projective resolution of H(X). H(X) is projective exactly when X∈add M.

If each X has relative projective dimension at most d, the projective-
presentation argument above gives gl.dim End_R(M)≤d+2. These are the
classical relative-resolution mechanisms behind Auslander's lemma. A
checked exposition is Claus Michael Ringel, *The representation dimension
of artin algebras*, preliminary survey, 4 March 2008, section “The Auslander
Lemma”, https://www.math.uni-bielefeld.de/~sek/2008/survey.html. It states the
equivalence with a uniform bound d on M-resolution length. The proofs needed
here are supplied above; no novelty is asserted for the relative-resolution
lemma.

## Two explicit generators

Let R be the truncated path algebra on the oriented two-cycle

    0 --a→ 1 --b→ 0,      R=kQ/J³.

It is symmetric. Write S_i for the simple at i, P_i for its projective
cover, and L_i for the length-two module with top S_i and socle S_{1−i}.
The six indecomposables are P_0,P_1,S_0,S_1,L_0,L_1, with

    P_i=[S_i/S_{1−i}/S_i],       rad P_i=L_{1−i}.

All statements about the short uniserial modules below hold over every
field. Put

    M_s=R⊕S_0,        A_s=End_R(M_s),
    M_l=R⊕L_1,        A_l=End_R(M_l).

Both are generator-cogenerators since R is self-injective. Their dimensions
are

    dim A_s=6+1+1+1=9,
    dim A_l=6+2+2+1=11.

Here dim Hom_R(R,X)=dim Hom_R(X,R)=dim X, by symmetry, and
End_R(S_0)=End_R(L_1)=k. Each endomorphism algebra is basic with three
simple modules.

The minimal approximation tables are:

| Generator | Target X | Source M_X | Kernel Ω_M X |
|---|---|---|---|
| M_s | S_1 | P_1 | L_0 |
| M_s | L_0 | P_0 | S_0 |
| M_s | L_1 | P_1⊕S_0 | L_0 |
| M_l | S_0 | P_0 | L_1 |
| M_l | S_1 | L_1 | S_0 |
| M_l | L_0 | P_0 | S_0 |

Targets already in add M have relative dimension zero.

**Verification over any field.** All maps from one projective source in
the table are the natural quotients. The map L_1→S_1 is its top quotient.
The map P_1⊕S_0→L_1 combines the projective quotient and the socle
inclusion. With the path basis e_1,b,ba of P_1, its kernel has basis
(b,−s),(ba,0), where s generates S_0. Multiplication by a sends the first
basis vector to the second, so the kernel is L_0.

Maps from projectives factor through each displayed surjection. For M_s,
the only additional source to check is S_0. It has no map to S_1 or L_0;
its map to L_1 is the included socle map. Neither component of this last
approximation factors through the other: Hom_R(S_0,P_1)=0, and the
projective quotient has nonzero top image. This also proves right minimality.

For M_l, Hom_R(L_1,S_0)=0. Every map from L_1 to S_1 factors through
its top quotient. Every map L_1→L_0 is a scalar multiple of the map onto
soc L_0 and factors through L_1=rad P_0↪P_0→L_0. The remaining
approximations have one indecomposable source and a nonzero map, hence
are right minimal. This proves the table without computation.

All relative resolutions terminate in at most two steps, so both global
dimensions are at most four. They are exactly four. Over A_s, the simple
at the summand S_0 has a minimal presentation

    H_s(P_0)→H_s(S_0)→simple_{S_0}→0

whose second syzygy is H_s(L_1), of projective dimension two by the table.
The image of the first map is the radical of H_s(S_0): End_R(S_0)=k,
Hom_R(P_1,S_0)=0, and Hom_R(P_0,S_0) is spanned by the top quotient.

Over A_l, the simple at L_1 has a minimal presentation

    H_l(P_1)→H_l(L_1)→simple_{L_1}→0.

Its second syzygy is H_l(S_1), again of projective dimension two. Here
End_R(L_1)=k; maps from P_0 to L_1 factor through P_1→L_1; and maps
L_1→P_1 have image in soc P_1, which that quotient kills. Thus its
image is precisely the radical of H_l(L_1). This proves

    gl.dim A_s=gl.dim A_l=4.                            (3)

## Exactly two minimal Morita representatives

For every T∈{Θ_r,Θ_l,Θ}, equations (1)–(3) give

    T(A_s)≃T(A_l)≃mod R.                               (4)

The two basic algebras have different dimensions, so they are not Morita
equivalent. To exclude a smaller representative and identify all minima,
use Theorem 1. Every representative is End_R(M) for a generator-cogenerator
M with finite-global-dimension endomorphism algebra. Passing to basic M,
it contains P_0⊕P_1=R. It must also contain a nonprojective indecomposable:
End_R(R)=R is nonsemisimple self-injective, hence has infinite global
dimension and T(R)=proj R≠mod R.

Every nonprojective indecomposable is S_i or L_i. Rotation of the quiver
interchanges the two indices. Thus every three-summand possibility is
isomorphic, at the endomorphism-algebra level, to A_s or A_l; both pass
by (3). Every larger passing M contains one of these three-summand
generators. The corresponding natural corner is T-preserving: both sides
have finite global dimension, so their T-categories are their entire
reflexive categories and the reflexive corner equivalence applies.

Consequently the class (4) has exactly two minimal Morita representatives,
A_s and A_l. Both attain the least number of simples, namely three.
There is no least representative. The endomorphism algebra of the sum
of all six indecomposable R-modules is the canonical maximum representative.
No exhaustive list of every intervening Morita class is asserted.

This refutes a general minimum theorem for all three finite-resolution
operations, while retaining their previously proved idempotence.

## Adjoining a perfect reflexive object can shrink the completion

Set N=R⊕S_0⊕S_1 and B=End_R(N), of dimension 12. Under ref B≃mod R,
the only nonprojective reflexive objects correspond to L_0 and L_1. Their
minimal right add N-approximations are

    P_0⊕S_1→L_0,       kernel L_1,
    P_1⊕S_0→L_1,       kernel L_0.                     (5)

These are the quotient-plus-socle maps already checked, with indices
interchanged. They are right minimal by the same nonfactorization argument.
They give a nontrivial two-periodic minimal projective resolution over B.
Thus both corresponding reflexives have infinite right projective dimension,
and Θ_r(B)=Θ(B)=proj B.

The left assertion also holds. The anti-isomorphism R→Rᵒᵖ fixing vertices
and interchanging a with bᵒᵖ identifies D(S_i) with S_i, D(P_i) with P_i,
and D(L_i) with L_{1−i}. It preserves add N. The dual approximation
calculation therefore has the same nonprojective period, so

    Θ_l(B)=Θ_r(B)=Θ(B)=proj B.                          (6)

Now put X=H_s(S_1). Since A_s has finite global dimension,
X∈Θ(A_s), and full faithfulness gives

    B≅End_{A_s}(A_s⊕X).

Yet T(A_s) has six indecomposables and T(B) has four, for each of the
three operations. They are not equivalent even as additive categories.
This disproves stability under arbitrary finite enlargement by selected
objects. Condition (R) gives only an embedding of the new value into the
old one, which is exactly what happens here.

## Computational certificate and evidence limits

The all-field proof above is independent of the finite-field verification.
The certificate checks the three specified generators M_s,M_l,N over GF(5):
their dimensions, minimal approximation sources and kernels, the two finite
global dimensions, and the nonprojective period on both sides for N.
It does not infer infinite dimension from a bounded unresolved calculation.

- Program: `experiments/reflexive-categories/verify_perfect_reflexive_minima.py`.
- Certificate: `data/reflexive-categories/perfect-reflexive-minima.json`.
- Manifest: `results/reflexive-categories/perfect-reflexive-minima.md`.

The pilot over the sixteen subsets of the four nonprojective R-modules
remains scratch; no complete enumeration claim depends on that pilot.

## Canonical implications

The minimum question for Θ and its one-sided perfection variants is now
answered negatively in general. Their module-category values admit the
finite-global-dimension generator-cogenerator characterization in Theorem 1.
Their idempotence remains intact; arbitrary selected finite enlargement is
strictly stronger and fails. The minimum questions for intersections
Θ_{p,q} with positive Ext conditions remain separate and unresolved here.
