# First local steps for mixed extensions: a certificate and a greedy obstruction

Date: 2026-10-03T06:17:38+09:00
Agent: Codex, Windows/WSL focused follow-up
Status: proved/agent for the explicit two-parameter calculation and elementary deductions; the geometric certificate is a direct application of a checked literature lemma. No independent audit, owner check, or novelty certification.

## 1. Outcome

The universal first-step extraction lemma is not proved. The loop-and-tail example gives a precise obstruction to two tempting replacements for it: an arbitrary nonzero elementary component of an Ext class cannot serve as the first step, and a decrease of endomorphism dimension together with a degeneration toward that component does not fix the problem.

There is, however, a usable sufficient certificate for an overlap to be a valid first step: a degeneration to its two-summand middle, an open quotient orbit, and one Hom-dimension equality. Bongartz's Lemma 4.4 supplies the remaining actual short exact sequence. What is still missing is a reason that some overlap satisfies these conditions for every non-elementary mixed extension. The certificate is not promoted as a new recognition theorem or a solution of that existence problem.

No enumeration or QPA calculation was run. The all-field example below is a symbolic calculation of the entire Ext space for the previously recorded endpoints.

## 2. Scope, moves, and three different assertions

The proposed general target concerns A=kQ/I, finite-dimensional and representation-finite, where I is monomial, every vertex has at most two arrows in and two out, and every arrow has at most one nonzero successor and predecessor. Thus A is a string algebra; arbitrary-length monomial relations and repeated occurrences in strings are allowed. C is a full additive, isomorphism-, summand- and extension-closed subcategory of finite-dimensional representations, with its inherited exact structure. Arrows act from source to target; words use traversal order.

The permitted forward moves replace two indecomposable summands, keeping an arbitrary common direct-sum context:

- Arrow move: X+Y -> Z for an admissible arrow-extension sequence 0->X->Z->Y->0 (or the opposite endpoint orientation). Z is the concatenated nonzero string.
- Overlap move: X+Y -> P+S for an admissible overlap-extension sequence. At a common occurrence m, including a vertex string, exchange the complementary arms. The occurrence must be a factor occurrence in the subobject endpoint and a submodule occurrence in the quotient endpoint, with the standard two-sided boundary conditions. Both crossed words must obey every relation of I. Both middle strings are nonzero.

These are the same moves as in [the local-closure theorem](2026-10-02-220233-local-extension-closure-for-finite-string-algebras.md). All multiplicities are retained.

Keep separate:

1. A linear identity xi=sum c_i*eta_i in Ext^1(V,U), with fixed endpoint identifications. Baer addition does not identify the middle of xi with a direct sum or a sequence of middles of its components.
2. A forward chain U+V -> ... -> E of the displayed module replacements, ending at the actual isomorphism class E. This is stronger than a degeneration or a support implication.
3. Equality [U]+[V]=[E] in the monoid presented by the elementary sequences. It permits either direction of a relation and contexts. It is weaker than (2), and it must not be inferred by cancellation from a relation with an added summand or by division from a multiple relation.

The original question is (3) for every actual exact sequence. A universal extraction argument for (2) would be sufficient, but its failure would not refute (3).

## 3. Termination is available; selecting a continuing move is not

For a module M put mu(M)=dim_k End_A(M). If 0->L->N->R->0 is nonsplit and W is any common context, then

    mu(N+W) < mu(L+R+W).

Here is the algebraic proof, requiring no algebraic closedness. Left exactness in both Hom variables gives [T,N]<=[T,L+R] and [N,T]<=[L+R,T] for all T, where brackets mean Hom dimension. At T=L in the second inequality the connecting map sends id_L to the nonzero extension class, so the inequality is strict. Summing at the summands of L+R yields

    [L+R,L+R] > [N,L+R] >= [N,N].

The cross terms with W are weak inequalities, so strictness survives adding W. This is the same elementary termination mechanism in the existing binary-reduction note, not a new invariant.

For a chain from U+V to E, its number of nonsplit moves is at most mu(U+V)-mu(E). A strict decrease therefore proves termination once a continuing move is known; it does not prove that any proposed first move can still reach E.

There is a useful immediate restriction. Starting with exactly two indecomposable summands, an overlap preserves that number and an arrow reduces it to one. No nontrivial forward move is possible from a single indecomposable. Thus every nonterminal move of such a chain must be an overlap, and an arrow move, if used, must be its last move. This applies to the proposed binary-string route without using the literature bound on general extension middles.

A sufficient strong extraction assertion would be: for every binary extension with non-elementary middle E, choose an elementary overlap U+V -> X+Y such that E is itself the middle of a short exact sequence with endpoints X,Y in one orientation. Applying this assertion recursively to that remaining sequence terminates by mu. Existence of such a direct residual sequence is an extra demand: an arbitrary forward chain need not leave E as a single extension of the first intermediate pair. No equivalence is asserted.

## 4. The whole loop-and-tail Ext space

Use the existing gentle algebra

    a:0->0, b:0->1, c:1->2, a^2=0.

It is finite-dimensional and representation-finite: its strings cannot traverse the square-zero loop twice, and the tail can only be traversed once on each side of that loop. In particular there is no band. No finite catalog is needed below.

Let U=(0,k,k), with c=1. Let V=(k^2,k,0), with basis e0,e1 at 0 and v at 1, and a(e1)=e0, a(e0)=0, b(e0)=v, b(e1)=0. These are the endpoints in [the previous example](2026-10-02-225406-mixed-extension-and-monoid-frontier.md).

Every extension of V by U has a unique representative, up to equivalence inducing identity on U and V, of the form E_(lambda,nu):

    at 0: k e0 + k e1;  at 1: k u + k v;  at 2: k w;
    a(e1)=e0, a(e0)=0;
    b(e0)=v, b(e1)=nu*u;
    c(u)=w, c(v)=lambda*w.

The subobject U uses u,w and the quotient uses e0,e1,v. To check exhaustiveness, an arbitrary lift v initially gives b(e0)=v+r*u, b(e1)=s*u, c(v)=t*w. Replace the lift by v+r*u, obtaining lambda=t+r and nu=s. No remaining change inducing identity on the endpoints changes these two parameters. The extension cocycle quotient is linear, so this identifies Ext^1(V,U) with k^2 and Baer addition with coordinate addition.

Let P be the string (k^2,k,k) with a(e1)=e0, b(e0)=v, b(e1)=0, c(v)=w, and let S=S1. The complete middle-isomorphism table is

| Parameters | Middle | Reason |
|---|---|---|
| lambda=nu=0 | U+V | split |
| lambda!=0, nu=0 | P+S | the line k(u-lambda^(-1)*v) is the isolated S summand |
| lambda=0, nu!=0 | F, word c^(-1)b^(-1)ab | arrow concatenation of U,V |
| lambda*nu!=0 | E, word c^(-1)b^(-1)a^(-1)b | the non-elementary middle of the earlier note |

For the last row, replace e1 by e1-(nu/lambda)e0. Its b-image has c-image zero, while b(e0)=v has nonzero c-image. Rescale the basis at 2. These are exactly the matrices of the previous E. All operations are valid in every characteristic.

The axis (1,0) is the elementary overlap at vertex 1 with middle P+S. The axis (0,1) is the elementary arrow sequence with middle F. They form an elementary basis of this two-dimensional Ext space. In the last row both coefficients in this basis are nonzero.

For every mixed row, the overlap first step continues:

    U+V -> P+S -> E.

The last arrow sequence is 0->S->E->P->0: in E_(lambda,nu), use the submodule at vertex 1 spanned by b(e1-(nu/lambda)e0), with zero spaces elsewhere. The quotient is P. The first overlap already puts P and S in every extension- and summand-closed C containing U,V. Thus both moves stay inside the required C, without invoking the global local-closure theorem.

Choosing the other nonzero component gives

    U+V -> F,

and this cannot continue to E. F is indecomposable and F is not isomorphic to E. More explicitly, c composed with b composed with a is zero on F and has rank one on E.

The relevant endomorphism dimensions are

    mu(U+V)=3,  mu(P+S)=2,  mu(F)=2,  mu(E)=1.

Indeed End(U)=End(V)=End(P)=k, Hom(U,V)=k, Hom(V,U)=0, and Hom(P,S)=Hom(S,P)=0. For F and E, b is invertible and an endomorphism at vertex 0 is r*I+t*a. The c equation allows arbitrary t for F, giving End(F)=k[epsilon]/(epsilon^2), but forces t=0 for E, giving End(E)=k. This also directly proves both indecomposable assertions.

Consequently the greedy statement "any nonzero elementary basis component can be chosen first" is refuted over every field. Minimizing the endomorphism dimension of the first elementary middle does not distinguish the good and bad choices: they tie at 2.

There is an additional geometric warning over an algebraically closed field. The polynomial family E_(t,1) has generic middle E and special middle F at t=0. Therefore E degenerates to F. Even knowing this degeneration and the strict End-dimension decrease from U+V to F does not make F a valid first step toward E in extension order. This is a concrete instance of the difference between degeneration and extension orders, not a counterexample to the original monoid question.

## 5. A defensible first-step certificate

Let k be algebraically closed and A any finite-dimensional algebra. Suppose an admissible elementary overlap for the proposed starting strings has middle X+Y. Suppose

    (i) E degenerates to X+Y;
    (ii) the orbit of Y is open in its module variety;
    (iii) dim Hom(X,E)=dim End(X)+dim Hom(X,Y).

Then 0->X->E->Y->0 exists. In particular U+V -> X+Y is a valid first elementary move leaving an actual binary extension with the prescribed final middle E. Rigidity Ext^1(Y,Y)=0 is a sufficient way to establish (ii), not an assumed equivalence in arbitrary generality. One can swap X,Y and test the other orientation.

**Proof.** Apply Bongartz's Lemma 4.4 to M=E, N=X+Y and the split sequence 0->X->N->Y->0. Conditions (i)--(iii) are exactly its hypotheses. Both endpoints are in C because the first elementary sequence has endpoints in C and C is extension- and summand-closed. If E is not isomorphic to X+Y, the remaining sequence is nonsplit. The first move strictly decreases mu, so a recursive procedure would terminate if such certificates could always be found. No existence claim for those certificates is proved here.

This certificate uses a genuine degeneration and a Hom equality, not just a dimension-vector or support comparison. Under the separately established representation-finite Hom-order theorem, (i) can be replaced by all incoming Hom inequalities with equal K0 class, as already recorded in [the rigid-endpoint note](2026-09-16-080548-ar-realization-by-approximations-and-rigid-endpoints.md). That replacement is not needed for the present deduction and is not independently audited here.

The loop example meets the certificate with X=S and Y=P. The displayed exact sequence gives (i), and Hom(S,E)=k=Hom(S,P+S), since the permitted image is ker c. The projective presentation 0->U->P0->P->0 has Hom(P0,P)->Hom(U,P) surjective, so Ext^1(P,P)=0 and (ii) holds. Here P0 denotes the indecomposable projective at vertex 0, not the module P. Thus the certificate accepts the useful overlap on the required example. It cannot turn the other, indecomposable arrow middle F into a continuing step.

This is a source-based sufficient lemma with a meaningful exact-sequence conclusion. It is not a structural class theorem that every mixed string extension admits such an overlap.

## 6. Check of earlier closure and field descent before use

The statements needed from earlier work have the following exact scope.

- [Local closure](2026-10-02-220233-local-extension-closure-for-finite-string-algebras.md): over any field and for the monomial representation-finite string algebras of Section 2, a support is closed under all admissible arrow/overlap middles iff its additive hull is extension-closed. The proof uses a finite regular bound-quiver cover with no short undirected cycles, the forest Ext calculation, binary detection, and exact pull-up/push-down. Pull-up of a string is the direct sum of its lifts even for repeated vertices; push-down yields E^(direct-sum d). Summand closure, rather than division by d or averaging, then recovers E. The field characteristic need not be prime to d.
- The binary-detection proof in [the September note](2026-09-15-222757-binary-extension-implications-and-hom-hammocks.md), Sections 2--3, applies to arbitrary Artin algebras and full additive summand-closed subcategories. It uses length followed by the strict End-length decrease; no degeneration/extension-order identification is hidden in that step.
- Finite string type persists on scalar extension because the bound quiver has finitely many strings and no bands, and these are the same indecomposable labels over every field. The field-independent arrow/overlap rules then preserve the same closed support.
- The [previous scalar-extension reduction](2026-10-03-060442-discovery-local-exact-relations-and-field-descent.md), Section 4, uses R_el subset R_k subset R_L on the SAME free monoid of string labels. Equality R_el=R_L implies equality over k. A completed word-level forward chain also descends directly.

The relevant assumptions and these load-bearing proof steps were inspected for this follow-up. The prior closure and binary theorems retain proved/agent status; this is not an independent full audit or an upgrade to proved/literature. In particular the finite-cover splitting only proves summand membership and multiple monoid relations; it supplies no cancellation of the multiplier.

Crucially, the reduction does NOT descend an individual residual exact sequence furnished by Section 5 over an algebraic closure. Only a completed elementary chain, or a completed elementary-monoid presentation, has the stated descent property. No arbitrary-field version of the geometric first-step certificate is asserted.

The all-field calculation in Section 4 and its successful two moves do not depend on the prior global closure theorem at all.

## 7. Primary sources and boundaries

1. Bongartz, *On degenerations and extensions of finite dimensional modules*, Adv. Math. 121 (1996), 245--287, https://doi.org/10.1006/aima.1996.0053. Lemma 4.4 on p. 261 was read directly from the existing rendered primary page `references/derived/pages/bongartz-extension-realization/on-degenerations-and-extensions-of-finite-dimensional-modules_p17.png`, including all three hypotheses and its proof. This, not the more restrictive Theorem 4.5, is the input to Section 5.
2. Brüstle--Douville--Mousavand--Thomas--Yildirim, *On the combinatorics of gentle algebras*, https://arxiv.org/abs/1707.07665v2. Local `source/arxiv-source.tex:205` specifies arbitrary fields; 214--232 defines string/gentle scope; 316--323 gives the string labels and string/band distinction; 1915--1947 states the elementary Ext basis for gentle algebras. An Ext basis does not supply first-step completeness, as Section 4 demonstrates explicitly.
3. Marquardt, *Degenerations of families of bands and strings for gentle algebras*, https://arxiv.org/abs/2507.13945v3. `source/sections/preliminaries.tex:9` assumes algebraic closedness; `sections/introduction.tex:19-29` and `sections/outlook.tex:9` leave completeness questions for degeneration moves open. Even a degeneration statement must retain the distinction illustrated by E degenerating to F above.
4. The optional Hom-order implementation in the existing rigid-endpoint note cites Zwara, Proc. AMS 127 (1999), 1313--1322, https://doi.org/10.1090/S0002-9939-99-04714-0, Theorem 1 and its corollary. Its earlier source audit is inherited; this cycle does not need or re-audit that replacement.

No theorem from the excluded material was consulted. No forward-citation or novelty certification is claimed for this bounded route analysis.

## 8. Recommendation and canonical consequence

The broad monoid question still deserves a focused conceptual attempt, but the next question must be overlap selection, not arbitrary Ext-basis elimination. Seek a structural reason that some elementary overlap of a mixed binary extension has a Hom-equality certificate of Section 5, or a different explicit diagram producing its residual exact sequence. The difficult cases may have nonrigid overlap summands; the present certificate does not classify them. Failure of this sufficient test would not refute the monoid question, or even necessarily refute forward-chain existence.

Do not expand enumeration. A further cycle is worthwhile only if it constructs an overlap-selection mechanism that survives repeated occurrences and long monomial relations, or finds a specific mixed extension where the proposed stronger direct-residual extraction fails. Otherwise the route should return to background without claiming resolution.

Record the greedy obstruction, the source-based sufficient certificate, and the distinction between completed-chain descent and individual-sequence descent in the owning ledger. They refine a proof route, so no new numbered catalog claim or thread-status change is needed. No data/ outputs, scripts, manuscript edits, publication, or push were made.
