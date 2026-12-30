# Negative resolution support is exactly Gorenstein-projectivity

Date: 2026-09-10T16:57:29+09:00
Agent: /root/fresh_arc_route
Status: proved/agent; full proof independently audited by /root and /root/fresh_nakayama_route; evaluation and envelope steps also checked by /root/fresh_gsc_route
Scope: arbitrary finite-dimensional k-algebras and finite LEFT modules

The argument was first written by /root/fresh_arc_route at 16:45:52 on this date. The lead checked the evaluation pairing, all actual envelope maps, iteration, projective cancellation and the complete periodic example before recording it.

## 1. The support question

Use the actual two-fold trivial extension

    Lambda=[Gamma D Gamma; D Gamma Gamma],
    e=diag(1,0),       f=diag(0,1),
    F X=Lambda e tensor_Gamma X=[X; D Gamma tensor_Gamma X].

Both off-diagonal products are zero. The preceding transport theorem gives a Frobenius algebra Lambda, with Nakayama automorphism sigma interchanging e and f. It preserves every self-Ext degree for a source X with Ext_Gamma^{>0}(X,Gamma)=0. The entire minimal projective resolution of F X then has terms in add(Lambda e).

The negative half has the following precise interpretation:

**For such a semi-Gorenstein-projective X, every term of the minimal Lambda-injective resolution of F X lies in add(Lambda e) if and only if X is Gorenstein-projective.**

More precisely, its first injective envelope is supported there if and only if X is torsionless. Iteration is described below by actual minimal projective covers of the successive dual modules. Thus the complete same-block support is automatic for the matched-case generator of HI126 and gives no extra condition on that generator.

There is also a restriction in the other direction: after discarding projective summands, a nonzero induced module cannot be Nakayama-stable, even stably. Its Nakayama transform has its top and its projective cover in the other block. Finite order two of the Nakayama automorphism does not identify these two modules.

## 2. The first opposite-block term measures the evaluation kernel

Put X^*=Hom_Gamma(X,Gamma), a right Gamma-module, and let

    ev_X:X -> X**

be ordinary evaluation. Finite k-duality gives a natural identification

    D Gamma tensor_Gamma X = D(X^*),

with the pairing (phi tensor x)(h)=phi(h(x)). Therefore the following conditions on x in X are equivalent:

    phi tensor x=0 for every phi in D Gamma;
    h(x)=0 for every h:X->Gamma;
    x belongs to ker(ev_X).                              (1)

The radical of Lambda is [rad Gamma D Gamma;D Gamma rad Gamma]. The lower-left D Gamma acts on the e-component X by tensor multiplication, and the upper-right D Gamma acts by zero on F X. Hence

    e soc_Lambda(F X)=soc_Gamma ker(ev_X),
    f soc_Lambda(F X)=soc_Gamma D(X^*).                   (2)

These are actual submodules, with the indicated corner actions. Every nonzero finite module has nonzero socle, so the first term in (2) vanishes exactly when ev_X is monic, that is, when X is torsionless.

The indecomposable Lambda-injectives with f-supported socle are exactly the summands of Lambda e; those with e-supported socle are the summands of Lambda f. This follows either from the explicit Frobenius block swap or directly from Lambda e=D(f Lambda) and Lambda f=D(e Lambda). Thus

    E_Lambda(F X) belongs to add(Lambda e)
      iff X is torsionless.                              (3)

No regular-Ext vanishing was needed for (1)--(3). In particular, the multiplicities of opposite-block injectives in the first envelope are exactly the simple multiplicities of soc_Gamma ker(ev_X), under the matching block labels. No splitness of the simple endomorphism rings is required.

## 3. The actual envelope is the dual minimal approximation

Now suppose X is semi-Gorenstein-projective and torsionless. Choose a minimal projective cover of the right module X^*:

    p:P -> X^*.

Set Q=P^*=Hom_right-Gamma(P,Gamma), a finite left projective, and define

    j=p^* ev_X:X -> Q.                                   (4)

Both factors in (4) are monic, so j is monic. Under the canonical projective evaluation Q^*=P, the dual map is precisely

    j^*=p:P -> X^*.                                      (5)

For z in P and x in X, evaluating j^*(z) at x gives j(x)(z)=p(z)(x), which proves (5) without an abstract bidual identification. In particular every map X->Gamma extends across j, and the same holds for every finite projective target.

Let Y=coker j. Applying Hom_Gamma(-,Gamma) to 0->X->Q->Y->0 and using (5) gives Ext_Gamma^1(Y,Gamma)=0. For i>=1, dimension shifting gives

    Ext_Gamma^(i+1)(Y,Gamma)=Ext_Gamma^i(X,Gamma)=0.

Thus Y is again semi-Gorenstein-projective. The Tor vanishing in the transport theorem makes

    0 -> F X --Fj--> F Q -> F Y -> 0                     (6)

an actual short exact sequence.

Its middle term is Lambda-projective and hence Lambda-injective. Moreover Fj is an essential embedding. In the f-component it is exactly

    Dp:D(X^*) -> DP,

by (5). This is an essential Gamma-injective embedding because p is a minimal projective cover. The Lambda-module FQ has no e-supported socle by (2), since Q is projective. Its entire socle is therefore in the f-component and lies in the image of Dp. Consequently Fj contains soc_Lambda(FQ), proving its essentiality. Equation (6) is the actual injective-envelope sequence, and

    Omega_Lambda^(-1)(F X)=F Y.                          (7)

This identifies the maps and cokernels, rather than merely their dimensions or stable classes.

Iterate: start with X_0=X, take p_j:P_j->X_j^* and j_j:X_j->P_j^*, and put X_(j+1)=coker j_j whenever X_j is torsionless. The first m terms of the minimal Lambda-injective core stay in add(Lambda e) exactly when this construction is monic for j=0,...,m-1. At every successful step X_j remains semi-Gorenstein-projective, and the actual Lambda-cosyzygy is F X_j.

If the iteration succeeds forever, it gives an infinite exact Gamma-projective coresolution whose successive short exact sequences remain Hom_Gamma(-,Gamma)-exact. Splicing with the projective resolution of the semi-Gorenstein-projective X gives a totally acyclic complex of finite Gamma-projectives with X as a cycle. Hence X is Gorenstein-projective.

Conversely a Gorenstein-projective X has an exact projective coresolution with Gorenstein-projective cokernels. Induction F is exact on these sequences and gives a Lambda-injective coresolution through add(Lambda e). Its minimal injective resolution is a termwise summand of this coresolution, so every term remains in add(Lambda e). Alternatively, the construction (4)--(7) stays inside the Gorenstein-projectives. This proves the equivalence in section 1.

For projective-free X, splicing the minimal one-sided resolutions gives the usual minimal complete resolution of F X, so the equivalence is literally a statement about every term of that complete resolution. If X has projective summands, discard them before using that terminology; the assertions about the ordinary injective resolution remain valid as written.

## 4. Nakayama moves a nonprojective image to a different block

For every finite X, the top of F X is entirely e-supported. Indeed the f-component D Gamma tensor X is generated by the action of the lower-left D Gamma on X, and the remaining quotient at e is top_Gamma X. Thus the minimal projective cover of F X lies in add(Lambda e).

The Nakayama functor nu_Lambda is the block swap sigma, since sigma is its own inverse. It sends Lambda e to Lambda f, and sends the top of F X to the other block. After removing projective summands, the nonzero modules F X and nu_Lambda F X cannot be isomorphic: their nonzero tops have disjoint block support. Nor can they be stably isomorphic, since stable isomorphisms between finite projective-free modules over a self-injective algebra lift to ordinary isomorphisms after projective cancellation.

More generally no nonzero projective-free module in the image of F can lie in the additive closure of the Nakayama transforms of other such image modules. Their indecomposable projective covers would have to be in both disjoint blocks. Therefore a nonprojective induced module has a genuine two-element Nakayama orbit when indecomposable, and adjoining regular projectives does not make it Nakayama-stable.

One may adjoin its other orbit member, but retaining self-orthogonality of that sum requires the mixed positive Ext groups. These are not given by the original self-orthogonality assumption. The separate symmetric-pushdown calculation of the Nakayama agent addresses that mixed term; no vanishing or nonvanishing of it is assumed here.

## 5. An exact all-degree support countertest

Let Gamma=k[epsilon]/(epsilon^2) over any field and take X=k=Gamma/(epsilon). Gamma is symmetric via the functional taking the epsilon coefficient. Hence D Gamma is the regular bimodule, and

    Lambda=T_2(Gamma)=Gamma tensor_k C,

where C is the radical-square-zero algebra on a two-cycle. It has dimension eight. The induced M=F X has dimension two, with top in the e-block, socle in the f-block, and End_Lambda(M)=k.

Put Q=Lambda e. As a Gamma-module in each of its two components, Q is free of rank one. Multiplication by epsilon therefore has kernel equal to image on Q, both of dimension two. The doubly infinite complex

    ... -> Q --epsilon--> Q --epsilon--> Q -> ...         (8)

is exact, minimal, and stays entirely in add(Lambda e). Its cycle and cokernel are isomorphic to M. Since Lambda is self-injective, (8) is totally acyclic. This is the actual minimal complete resolution of a nonprojective module.

Applying Hom_Lambda(-,M) gives k in every degree with zero differential: epsilon acts by zero on M and Hom_Lambda(Q,M)=eM=k. Consequently

    End_st-Lambda(M)=k,
    Ext_Lambda^n(M,M)=k                 for every n>0.    (9)

The Nakayama transform has the corresponding complete resolution entirely through Lambda f and is not stably isomorphic to M. Thus even finite two-sided projective support, an order-two block-swapping Nakayama automorphism, a stable brick, and an actual complete resolution do not force projectivity.

This countertest does not satisfy self-orthogonality; (9) records its failure in every positive degree. It therefore rules out a support-only or block-swap-only contradiction while retaining exactly the input that a successful Tachikawa argument must still use. It is not a counterexample to ARC or Tachikawa II and does not replace full self-orthogonality by finite rigidity.

## 6. Scope and provenance

The only construction input is the already fully audited two-fold transport proof, now recorded in `threads/homological-implications/notes/2026-09-10-163013-two-fold-trivial-extension-and-universal-nakayama-equivalences.md`. The socle calculation, evaluation comparison, and explicit complete complex above are elementary module calculations. No new literature theorem is needed. The local source catalog was checked for complete-resolution support before this proof; no new source discovery or source modification was required.

The GSC agent independently checked the natural equality j^*=p and the essentiality argument through Dp, including the no-splitness scope. The current result does not derive torsionlessness from the full ARC hypothesis over an arbitrary algebra. In the matched Auslander--Gorenstein case the source is already Gorenstein-projective, so the whole same-block complete resolution is expected and the full classical question remains open.

No algebra computation or data output is used.

## Canonical implications

Claim 128 records the exact injective-support characterization and its symmetric-induction comparison. Same-block support for a complete resolution supplies precisely Gorenstein-projectivity of the source, which is already present in the matched case of claim 126. The example shows why support and the order-two Nakayama automorphism cannot alone settle Tachikawa II. Full self-orthogonality remains essential; the classical goal is unresolved.
