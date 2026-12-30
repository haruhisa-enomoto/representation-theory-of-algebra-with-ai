# A nonzero DHKK-complexity interval for a three-dimensional local algebra

Date: 2026-09-27T16:53:33+09:00
Agent: /root/homological_candidates (constructing proof and finite certificate);
/root (source eligibility and canonical integration)
Status: proved/agent; conjecture refuted; not independently audited or owner-checked.

The full constructing argument below is preserved from the author's frozen
handoff without a lead proof recheck. Its original SHA256 is
`ae1a604cb0e3a875b396ee68d538fa1640910234f133c0fa93ee2559e23f821e`.
Only the record header and the source/canonical appendices were added.
The fixed F_2 computation checks the algebra and first syzygy; the
all-field categorical conclusion is supplied by the symbolic argument.
The [certificate manifest](../../../results/homological-implications/takahashi-dhkk.md)
records the author-run checks and reproduction commands.

## Statement and exact target

Let k be any field and put

    R = k[x,y]/(x,y)^2,       S = R/(x,y),       T = Dsg(R).

Use cohomological suspension [1], so that a short exact sequence
0 -> Omega(M) -> P -> M -> 0 gives M[-1] isomorphic to Omega(M) in T.
Then S is a thick generator of T and

    delta_t(S,S) = 1  if -log(2) <= t <= 0,
    delta_t(S,S) = 0  if t < -log(2) or t > 0.                 (1)

Moreover, in the notation of Araya--Iima--Takahashi,

    Delta(T) = [-log(2),0].                                  (2)

In particular delta_{-log(2)}(S,S)=1 at a nonzero real parameter.
This refutes Takahashi's conjecture as formally restated in
Araya--Iima--Takahashi, *Vanishing of DHKK complexities for singularity
categories and generation of syzygy modules*, arXiv:2310.15475v1,
Conjecture 1.1, local source `arxiv-source.tex:130--138`. That statement
quantifies over commutative noetherian rings R, thick generators G of
Dsg(R), all objects X and all t != 0. The original conjecture is in
Takahashi, *Remarks on complexities and entropies for singularity
categories*, DOI 10.5802/crmath.482. The present ring is also complete,
local, singular and has an isolated singularity, so these narrower local
hypotheses are satisfied as well. No Gorenstein hypothesis is being added.

R is a connected commutative finite-dimensional k-algebra of dimension
three. Its radical m has k-basis x,y and satisfies m^2=0. Consequently

    Omega_R(S) = m = S^2,    S[-1] = S^2 in T.                 (3)

The same assertion applied to direct sums gives a nonterminating minimal
projective resolution of S. In particular R is singular. Its spectrum
consists of its unique maximal ideal, so the isolated-singularity
condition has no additional punctured-spectrum requirement here. Every
finite R-module has a finite filtration by S, which proves that S
generates Db(mod R), and hence T, as a thick subcategory.

## The semisimple singularity model and a positive rank

We use Xiao-Wu Chen, *The singularity category of an algebra with radical
square zero*, arXiv:1104.4006v1, Theorem B (local
`arxiv-source.tex:520--528`). It gives a triangle equivalence

    T  ->  (proj Gamma, Sigma),

sending S to the regular right module Gamma, where

    Gamma = colim_j End_k(m^{tensor j})
          = colim_j M_{2^j}(k).

Here m^{tensor 0}=k and the transition maps are induced by tensoring
with the two-dimensional vector space m; after choosing bases they are
a -> I_2 tensor a. The embeddings are
injective and unital. Gamma is a von Neumann regular algebra and proj Gamma
is a semisimple abelian category: all its short exact sequences split.
This statement does not assert that Gamma is an artinian semisimple ring
or that its projectives decompose into a finite collection of simple
objects.

Define a positive real-valued rank mu on the objects of proj Gamma.
Represent a finitely generated projective by an idempotent
e in M_l(Gamma). Its entries belong to some M_{2^m}(k). View e as an
ordinary idempotent matrix of size l*2^m and set

    mu(e Gamma^l) = rank_k(e)/2^m.                             (4)

Increasing m doubles both the matrix rank and denominator. Isomorphic
projectives are represented by equivalent idempotents, and the finite
matrices exhibiting their equivalence occur at a common finite stage;
their ordinary ranks are equal there. Thus (4) is well-defined. It is
additive on direct sums, is positive for every nonzero projective, and
satisfies mu(Gamma)=1. Transport mu to T by Chen's equivalence. In
particular mu(S)=1.

We next establish, for every X in T,

    mu(X[1]) = mu(X)/2.                                      (5)

Equation (3) implies S = (S[1])^2, so additivity first gives
mu(S[1])=1/2. To extend this to every projective, let E_m denote the
projective associated to a rank-one idempotent in M_{2^m}(k). Then
Gamma = E_m^{2^m}. Any idempotent at this finite stage is conjugate to a
diagonal idempotent over k, so each projective represented at this stage
is isomorphic to E_m^r for some nonnegative integer r. Additivity of
Sigma gives

    2^m mu(Sigma E_m) = mu(Sigma Gamma) = 1/2.

Therefore mu(Sigma E_m^r)=r/2^{m+1}=mu(E_m^r)/2, proving (5).
Since suspension is invertible, for every integer n we have

    mu(X[n]) = 2^{-n} mu(X).                                 (6)

## Triangle subadditivity

For every distinguished triangle A -> B -> C -> A[1] in T,

    mu(B) <= mu(A)+mu(C).                                    (7)

Here is the full reason. In a semisimple abelian category every morphism
splits as a direct sum of an isomorphism I -> I, a zero map K -> 0,
and a zero map 0 -> Q. Chen's Lemma 3.4
(`arxiv-source.tex:425--447`) states that the triangulated structure with
the specified suspension is uniquely the one whose triangles are direct
sums of their trivial triangles. Consequently any triangle is isomorphic
to one with

    A = I direct_sum K,
    B = I direct_sum Q,
    C = Q direct_sum K[1].

Additivity and positivity of mu prove (7). This also explains why no
additive positive function on the triangulated Grothendieck group is
being asserted: mu is subadditive on triangles, while suspension scales
its value by 1/2 rather than changing its sign.

For each real alpha with 0 < alpha <= 1, put w_alpha(X)=mu(X)^alpha.
The elementary inequality (a+b)^alpha <= a^alpha+b^alpha for a,b>=0
shows, using (7), that

    w_alpha(B) <= w_alpha(A)+w_alpha(C).                      (8)

Also w_alpha is monotone under taking direct summands. By (6),

    w_alpha(S[n]) = 2^{-alpha*n}.                            (9)

## Computing the complexity

Use the exact DHKK convention in arXiv:2310.15475v1, Definition 2.4 and
Remark 2.5 (`arxiv-source.tex:263--280`): delta_t(G,X) is the infimum
of sum_i exp(n_i*t) over finite extension towers with successive
factors G[n_i] whose final object has X as a direct summand.

Fix -log(2)<=t<0 and set alpha=-t/log(2), so 0<alpha<=1.
If a tower with factors S[n_1],...,S[n_r] ends in S direct_sum Y,
repeated application of (8), followed by summand monotonicity and (9),
gives

    1 = w_alpha(S)
      <= w_alpha(S direct_sum Y)
      <= sum_i w_alpha(S[n_i])
       = sum_i exp(n_i*t).

Every admissible tower therefore costs at least 1. The one-factor tower
S itself costs 1, proving delta_t(S,S)=1 throughout this half-closed
interval. At t=0 every cost is the nonnegative integer r; since S is
nonzero, r cannot be zero. The same one-factor tower proves
delta_0(S,S)=1.

For t>0, equation (3) implies S[-n]=S^{2^n} for every n>=1.
Hence S is a direct summand of the single factor S[-n], so

    0 <= delta_t(S,S) <= exp(-n*t) -> 0.

For t<-log(2), shifting that same isomorphism by n gives
S=(S[n])^{2^n}. The direct sum is an extension tower with 2^n
factors S[n], using split triangles. Therefore

    0 <= delta_t(S,S) <= 2^n exp(n*t)
                       = exp(n*(log(2)+t)) -> 0.

This proves (1). Finally the standard multiplicative inequality for
DHKK complexity gives, for any thick generator G and any object X,

    delta_t(G,X)
      <= delta_t(G,S) delta_t(S,S) delta_t(S,X).

The two outer terms are finite because G and S are thick generators.
Thus (1) implies vanishing for every G,X outside [-log(2),0]. Inside
the interval, G=X=S already gives a nonzero value. This proves (2).
The exact transfer principle is also recorded as Lemma 2.8 in
arXiv:2310.15475v1, source lines 322--334.

## Finite author certificate and its scope

The accompanying `verify_takahashi_dhkk.py` uses the source-faithful
Python QPA engine to construct the one-vertex two-loop quotient with
relations xx=xy=yx=yy=0 over F_2. It checks dimension three, the unique
one-dimensional simple, the three-dimensional indecomposable projective,
the radical-square-zero property, and the exact module isomorphism
Omega(S)=S direct_sum S. Its output is `takahashi-certificate.json`.

These finite checks certify the fixed presentation and first syzygy.
They do not numerically certify the infinite regular algebra, the
all-triangle inequality or the real-parameter complexity calculation;
those assertions are proved above. The field-independent theorem
therefore rests on the symbolic proof, with the F_2 computation as a
fixed-instance author certificate. No independent mathematical audit
or owner checking has been performed.

## Source eligibility and literature screen

This section records source identification by /root on 2026-09-27. It is
separate from the constructing author's mathematical argument above.

The primary target is Ryo Takahashi, *Remarks on complexities and entropies
for singularity categories*, Comptes Rendus Mathématique 361 (2023),
1611–1623, DOI [10.5802/crmath.482](https://doi.org/10.5802/crmath.482),
**published Conjecture 1, printed page 1611**. The preceding paragraph
assumes a commutative noetherian singular local ring. The conjecture
asserts δ_t(G,X)=0 for every split generator G, every X in Dsg(R), and
every nonzero real t. There is no Gorenstein or complete-intersection
assumption in the conjecture. The published PDF, including this paragraph
and the displayed formal conjecture, was visually checked. It is preserved
at `references/items/papers/takahashi-complexities-2023/original/published.pdf`,
SHA256 `f1c275b548a5c4e7a99832dd274ace83099963e94b8910d80e574503864fdab0`.
Its official URL is
<https://comptes-rendus.academie-sciences.fr/mathematique/item/10.5802/crmath.482.pdf>.
Repository preparation tools produced the page-delimited derivative
`references/derived/text/takahashi-complexities-2023.txt` and rendered
physical page 2 (the first printed page).

Tokuji Araya, Kei-ichiro Iima and Ryo Takahashi, *Vanishing of DHKK
complexities for singularity categories and generation of syzygy modules*,
[arXiv:2310.15475v1](https://arxiv.org/abs/2310.15475v1), formally restates
the target as **Conjecture 1.1**. The source `arxiv-source.tex:130–138`
gives the commutative noetherian hypothesis and the complete statement.
Version v1, dated 2023-10-24, was the only arXiv version listed when checked.
The downloaded source archive SHA256 is
`0b718ec984467e964f131a43a50a5fc4f17ee97fd34c5e222b284e552af5536b`.
The current [author-hosted version](https://www.math.nagoya-u.ac.jp/~takahashi/bdd8.pdf)
retains precisely this formal Conjecture 1.1 on page 1. That page was
visually checked as well. The downloaded artifact is preserved at
`references/items/papers/araya-iima-takahashi-dhkk-author-2026/original/bdd8.pdf`,
SHA256 `abaeea4d772a0c6130c2a6467b1f6c7e6d4416319d0b4ca490734f383b0536c8`;
its derivative is `references/derived/text/araya-iima-takahashi-bdd8.txt`.
The formal target survives this later version.

The local catalog was checked before new source acquisition. Internal
searches across the research threads for DHKK, the two target identifiers,
the original title and Takahashi complexity found no existing allocation
or closure. The selected result concerns the singularity category of an
explicit finite-dimensional algebra and is within the owner's homological
representation-theory scope. The original papers' commutative-algebra
classification does not change the finite-dimensional algebra and module
category studied here. No separately owned target was resumed.

Forward citations were queried independently for the original DOI and
arXiv:2310.15475v1 using `tools/reference_citations.py --json`.
In both runs the resolved title, author identity and identifiers matched.
Semantic Scholar returned one citing work and OpenAlex returned none;
both providers exhausted their pagination successfully. The deduplicated
result was the same single work in each case. Raw records are preserved as
`data/homological-implications/takahashi-dhkk/takahashi-citations.json` and
`data/homological-implications/takahashi-dhkk/ait-citations.json`.

The returned paper is Souvik Dey and Yuki Mifune, *Ranks of Verdier
quotients of derived categories over local rings*,
[arXiv:2609.06456v1](https://arxiv.org/abs/2609.06456v1), dated 2026-09-06.
The current version was checked, fetched and read at the relevant source
passages, especially `rvq8.tex:365–413`. Its Remark `entropy` at lines
397–400 invokes AIT Lemma 2.11 to establish **boundedness** of Δ(T) from
an extension-generation hypothesis. It does not prove Δ(T)⊆{0}, refute
the conjecture, or compute the example in this note. The source archive
SHA256 is `c9871b59556686056247ef37095ea7b475511340548ec81abdad8d8118a37922`.

Focused public searches for DHKK vanishing counterexamples, Takahashi
singularity complexity counterexamples, square-zero DHKK complexity,
and refutations of singularity-category complexity found no matching
resolution. This is a source-eligibility screen, not a certification of
publication priority. Citation-graph coverage is incomplete even when
pagination succeeds: in particular the original DOI graph omitted AIT
despite its explicit citation of Takahashi. The exact primary statements
and the actual returned later paper were therefore checked directly.

## Canonical implications

Claim 200 records the complete nonvanishing interval and refutation of
Takahashi's formal conjecture, at constructing-agent evidence level.
The implication map, ledger and settled-conjecture index carry the same
scope. This completes the thirteenth owner-directed resolution campaign.
Independent audits, lead proof rechecks and owner checking were not
performed. No manuscript was edited.
