# Preserving generic extensions through a supplied overlap

Date: 2026-10-03T06:42:34+09:00
Agent: Codex, Windows/WSL bounded extension-diagram cycle
Status: proved/agent restricted corollary and explicit family calculation, based on checked primary literature; no independent audit, owner check, or novelty certification. The universal elementary-monoid presentation remains open.

## Outcome and scope

Changing the endpoint pair need not destroy genericity, provided a supplied overlap satisfies two opposite Ext orthogonalities and the two quotient orbits are open. This is a short consequence of standard degeneration-to-extension machinery. The actual correspondence is a family of middle-term isomorphisms carrying two exact sequences, not a canonical map between Ext spaces.

The existing loop-and-tail example satisfies these conditions. Its correspondence has an explicit dominant chart (lambda,nu) |-> nu on lambda!=0. The entire lambda=0 stratum is excluded from this fixed endpoint change. Thus the calculation resolves the conditional preservation gap in the [preceding note](2026-10-03-062753-selecting-overlaps-for-generic-extensions.md), but supplies neither universal overlap selection nor control of all nongeneric strata. Further conditional local variants would have low research value; retain this corollary and shelve this particular route to universal iteration.

## Restricted preservation corollary

Let k be algebraically closed and A a finite-dimensional representation-finite algebra. Fix a sequence

    eta: 0 -> U -> N=X+Y -> V -> 0.

No string or indecomposability hypothesis is required for the following statement. Assume

    Ext^1(X,U)=0,       Ext^1(U,X)=0,                         (1)
    the orbits of V and Y are open in their representation varieties. (2)

Rigidity of V and Y is sufficient for (2). Let Old be the isomorphism classes of middles of extensions of V by U, and New those of extensions of Y by X. Then

    New is contained in Old,
    the generic middle G of Old belongs to New,
    the generic middles of Old and New are isomorphic.       (3)

An elementary overlap is one way of supplying eta. Conditions (1)--(2) are sufficient, not necessary, and are not asserted to hold for an available overlap at every stage.

**Proof.** Representation finiteness and the irreducibility of each extension-middle family give a unique dense middle orbit. Its representative degenerates to every middle in that family. Here M degenerates to N means N lies in the orbit closure of M.

First take any M in New. Scaling its extension class gives M degenerating to the split middle N. Applying Hom(U,-) to its sequence and using Ext^1(U,X)=0 gives

    h(U,M)=h(U,X)+h(U,Y)=h(U,N).

Apply Bongartz's Lemma 4.4 to this degeneration, the supplied sequence eta, and the open orbit of V. It gives 0->U->M->V->0. This proves New is contained in Old.

Next the old generic middle G degenerates to N. Applying Hom(X,-) to both old sequences, with Ext^1(X,U)=0, gives

    h(X,G)=h(X,U)+h(X,V)=h(X,N).

Apply the same lemma to the split sequence 0->X->N->Y->0 and the open orbit of Y. It gives 0->X->G->Y->0, so G belongs to New. If H is the new generic middle, H degenerates to G; since H belongs to Old, G degenerates to H. Mutual orbit-closure inclusion gives G isomorphic to H. This proves (3).

The proof uses two directions of the same standard lemma. It is not a new general theorem about degeneration order, nor an argument that genericity survives arbitrary changes of endpoints.

## Actual diagrams and dominant correspondence

Choose linear cocycle representatives for

    E_old=Ext^1(V,U),       E_new=Ext^1(Y,X),

and identify the underlying middle vector spaces at each vertex. Their matrix families are denoted E_xi and F_zeta. Consider the algebraic incidence variety

    I = { (xi,zeta,g) : g:E_xi -> F_zeta is an A-isomorphism }.

The equations are intertwining equations together with invertibility at every vertex. A point carries the old exact sequence through g and the new exact sequence on F_zeta; it preserves actual embeddings and quotients. The chosen eta and the split new class zeta=0 give an anchor in I after choosing an isomorphism of their middles.

Under (1)--(2), the projection I->E_new is surjective on k-points by New subset Old. The other projection contains the dense open old generic locus. Restricting to triples where both parameters have generic middle, each projection is onto its corresponding generic locus: the middles are isomorphic by (3), and such an isomorphism supplies g. Thus this actual correspondence is dominant in both directions, including on generic loci. This assertion concerns a correspondence; it does not assert a canonical single-valued map, equality of Ext dimensions, or surjectivity to every old class.

There is also a useful deformation interpretation anchored at eta. Over the affine space E_new form

    H = { (zeta,f) : f in Hom_A(U,F_zeta) }.

Condition Ext^1(U,X)=0 makes the dimension of these Hom spaces constant, so H is a vector bundle, the constant-rank construction used by Bongartz in Section 2.4. Inside it, let J consist of injective f with cokernel isomorphic to V. Injectivity is open. After local choices of quotient frames, the second condition is the inverse image of the open orbit of V, hence is open too. The anchor (0,i_eta) belongs to J, so J is a nonempty irreducible open subset of H. The projection J->E_new is open and dominant (in fact surjective by the preceding proof). Quotient identifications with V turn its points into exact old sequences inside the new family. Consequently the overlap diagram really deforms to generic new extensions; the argument does not merely equate middle-term labels.

This construction uses the familiar constant-Hom bundle and open quotient-orbit argument. It does not select an elementary overlap or provide a universal iteration algorithm. No assertion about a distinguished component or canonical parametrization of the full incidence variety I is needed.

## The existing two-parameter example

Keep A given by a:0->0, b:0->1, c:1->2, with a^2=0. All representations use maps in the arrow direction. Let U=P1=(0,k,k), c=1; let S=S1. Let V have dimensions (2,1,0), with a(e1)=e0, b(e0)=v, b(e1)=0. Its extensions by U have middle E_(lambda,nu) given by

    vertex 0: e0,e1;    vertex 1: u,v;    vertex 2: w;
    a(e1)=e0, a(e0)=0;
    b(e0)=v, b(e1)=nu*u;
    c(u)=w, c(v)=lambda*w.

These coordinates identify Ext^1(V,U) with k^2. Let P have dimensions (2,1,1), a(e1)=e0, b(e0)=p, b(e1)=0, c(p)=w. The overlap eta=(1,0) has middle N=S+P. Choose X=S and Y=P.

The preceding note proves Ext^1(S,U)=0 and Ext^1(P,P)=0 by their projective presentations. The additional crossed vanishing Ext^1(U,S)=0 follows because U=P1 is projective. Finally V is rigid. Indeed, using traversal-order path names, P0 has bases (1,a), (b,ab), (bc,abc), and the map P0->V sending 1 to e1 has kernel spanned by b,bc,abc. Hence

    0 -> U+P2 -> P0 -> V -> 0.

The induced Hom(P0,V)->Hom(U+P2,V)=k+0 is onto: sending 1 to alpha*e0+beta*e1 sends b to alpha*v. Therefore Ext^1(V,V)=0. All four sufficient conditions hold, by symbolic exact arguments rather than a new enumeration.

The presentation 0->U->P0->P->0 gives Ext^1(P,S)=k since Hom(P0,S)=0 and Hom(U,S)=k. Write its new family H_t as

    vertex 0: f0,f1;    vertex 1: s,p;    vertex 2: z;
    a(f1)=f0, a(f0)=0;
    b(f0)=p, b(f1)=t*s;
    c(p)=z, c(s)=0.

Here H_0=N and H_t is the common generic middle G for t!=0. On lambda!=0 there is the following explicit isomorphism H_nu -> E_(lambda,nu):

    f0 |-> e0,
    f1 |-> e1-(nu/lambda)*e0,
    s  |-> u-(1/lambda)*v,
    p  |-> v,
    z  |-> lambda*w.

Each vertex map is invertible; substitution in a,b,c verifies intertwining. Inverting this isomorphism gives the convention for g in I above. The chart is regular on D(lambda), and its parameter projection is

    D(lambda) in A^2 -> A^1,       (lambda,nu) |-> nu.

It is surjective and sends the old generic locus lambda*nu!=0 onto the new generic locus t!=0. In H_nu the transported copy of U has generator s+(1/lambda)*p at vertex 1 and (1/lambda)*z at vertex 2. At (lambda,nu)=(1,0) this is the original overlap embedding into the split new middle. Thus the formula keeps track of the exact diagram, not only an isomorphism type. These explicit formulas work over every field; the abstract geometric corollary above retains its algebraically closed hypothesis.

For clarity the entire old parameter plane, already established in the earlier note, is:

| Old parameters | Middle | In the new endpoint family? |
|---|---|---|
| lambda!=0, nu=0 | N=S+P | yes, new split class |
| lambda*nu!=0 | G | yes, new generic classes |
| lambda=0, nu!=0 | F, the original elementary arrow middle | no |
| lambda=nu=0 | U+V | no |

Hence the image of I in the old Ext plane is exactly D(lambda), while its image in the new Ext line is the whole line. The missing F-axis is a genuine failure of total transport even though all the sufficient conditions hold. In F, the only S submodule is ker(c)=k*v; its quotient P' has b(im a)=0, unlike P. At the origin Hom(S,U+V)=k also forces the S submodule to be the V vertex-1 line; the quotient has b=0 and is not P. This proves directly that neither missing stratum fits 0->S->M->P->0.

## Primary sources and what is standard

Bongartz, *On degenerations and extensions of finite dimensional modules*, Advances in Mathematics 121 (1996), 245--287, https://doi.org/10.1006/aima.1996.0053:

- Section 2.4, printed p. 252: constant-Hom vector bundle, open injective locus, and quotient morphism. The source page was visually checked in this cycle at `references/derived/pages/bongartz-extension-realization/on-degenerations-and-extensions-of-finite-dimensional-modules_p8.png`.
- Lemma 4.4, printed p. 261: a degeneration M to N, an exact sequence U->N->V, an open orbit of V, and h(U,M)=h(U,N) yield an exact sequence U->M->V. This is the load-bearing conversion in both directions. Checked primary image: the same directory and filename prefix, `_p17.png`.
- Section 6.3, printed p. 273: irreducible constructible extension-middle families. The same section's Lemma 6.3 handles a supplied endpoint epimorphism inducing a surjection on Ext; it is not an overlap-selection theorem. Checked primary image: the same prefix, `_p29.png`.

The two applications of Lemma 4.4, the framed incidence construction, and the explicit chart are recorded as proved/agent deductions/calculations. The source results have literature provenance; no separate novelty claim is attached to these deductions. Focused literature searches supplied no checked universal selection theorem, which is not evidence of nonexistence or an exhaustive novelty search. No claim from a search snippet is used in the proof.

## Boundary and recommendation

The original gap split into two different questions: can a useful overlap be selected, and does changing endpoints preserve the target's genericity? The second is now resolved under (1)--(2). The first remains open in the required universal scope; no argument ensures such an overlap exists, or that a subsequent pair again meets the conditions. Even when it does, the whole old extension space is not transported, as the explicit excluded divisor demonstrates.

The genericity condition cannot simply be removed by specialization. Increasing the list of local orthogonality conditions would give more standard sufficient corollaries without addressing the main completeness obstacle. I recommend stopping this local generic-overlap route here and leaving the universal monoid presentation in background. This is a research recommendation, not an owner-authorized change of thread status.

A worthwhile reason to reopen it would be genuinely new input that controls a whole exact filtration or the nongeneric strata, or a structural theorem forcing acceptable overlaps to exist. Neither a larger census nor another numerical greedy score supplies that input. No theorem establishing the necessity of a global method is claimed. The older completed-chain field descent remains valid only in its recorded scope and does not descend arbitrary individual residual sequences.

## Canonical implications

Update the owning ledger's route boundary: endpoint-change genericity is no longer an unqualified open gap, but has the precise sufficient corollary above. Universal selection, nongeneric transport, and the general monoid presentation remain open. The explicit example warrants recommending that this conditional local route be shelved, without changing owner priorities or durable thread status.

This is a proof-route checkpoint rather than a new catalog claim. No new thread, data files, verification script, source derivative, broad enumeration, manuscript, remote push, or unrelated modification was made.
