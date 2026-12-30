# Q1: radical-square-zero OP theorem audit

Date: 2026-07-11 13:54 JST
Agent: codex
Type: correction

## Verdict

**Pass with minor repair**, in the scope actually assumed in `paper/op_invariance/op_theorem.tex`: finite-dimensional algebras over an algebraically closed field (reduced by Morita equivalence to a basic algebra `A = kQ/R_Q^2`).

The independently reconstructed result is:

> Let `k` be algebraically closed and let `A` be a finite-dimensional representation-finite `k`-algebra with `(rad A)^2=0`. Replace `A` by its basic algebra. If `G` is the full separated graph, including isolated copies, and `v` is the number of simple `A`-modules, then
> `R_Q(A;q)=R_S(A;q)=P_{W(G)}(q)/(1+q)^v`.

The formula, the OP consequence, and palindromicity all pass. The existing generic-field ledger wording does not: the proof and the cited ORT input are algebraically closed-field statements. A valued-species/folded-Weyl formulation may extend the result, but the present simply-laced separated-graph formula has not been proved for arbitrary fields and is not even the correct formulation for a general nonsplit basic algebra.

No computation was needed for the verdict. Existing computations remain calibration only.

## Independent reconstruction

Let `J=rad A`, so `J^2=0`, and write `A=kQ/R_Q^2` after passing to a basic algebra. Let `Q^s` have source copies `v'`, sink copies `v''`, and an arrow `v' -> w''` for every arrow `v -> w` of `Q`; put `B=kQ^s`.

### 1. The nonsimple indecomposables on the two sides agree

For an `A`-module `M`, set

`sigma(M)_{v'}=e_v(M/rad M)` and `sigma(M)_{w''}=e_w rad M`,

with the arrow maps induced by the action of `A`. After choosing vector-space splittings of the tops, an `A`-map is uniquely a separated-representation map plus a shift map

`M/rad M -> rad N`

at the same original vertices. The shift maps form a square-zero ideal in the module category.

For a nonsimple indecomposable `M`, every sink-side vector of `sigma(M)` is in the sum of the arrow images; otherwise a sink simple splits off. Likewise the outgoing maps are jointly injective on each source space; a common-kernel vector would give a source simple direct summand. Conversely, any indecomposable representation of `Q^s` meeting both sides has these two properties, hence reconstructs a unique nonsimple indecomposable `A`-module. Thus nonsimple indecomposable `A`-modules are in bijection with the indecomposable `B`-modules supported on both sides.

The square-zero Hom kernel also shows that decompositions are preserved: idempotents lift modulo nilpotent ideals. This supplies the justification omitted after `eq:homsplit` in the paper.

### 2. Generation is exactly top coverage

For any finite-dimensional algebra and any set `C`, let `tau_C(Y)` be the trace of `add C` in `Y`. Then

`Y in Fac(add C) <=> tau_C(Y)=Y <=> tau_C(Y)+rad Y=Y`,

the last equivalence being Nakayama's lemma. This handles quotients of arbitrary finite direct sums, not merely quotients of individual modules.

For nonsimple indecomposable `Y`, shift maps land in `rad Y` and do not affect top coverage. Maps from simples are also top-inert: they may exist as socle embeddings, but any image outside `rad Y` would produce a simple direct summand. Equivalently, the separated part of a map from a source simple to `sigma(Y)` is zero by joint injectivity, leaving only a radical-valued shift.

Consequently, generation of a nonsimple `Y` is determined entirely by the source/top components of separated maps from nonsimple members.

For a simple `S_v`, generation is equivalent to the presence of some member having `S_v` in its top. Hence, if `X` is a set of nonsimple indecomposables and `TS(X)` is its top support, quotient-closed subsets of `ind A` are exactly

`X union T`,

where `X` is closed under the separated top-coverage rule and `T` is any set of simples containing `TS(X)`. Therefore

`R_Q(A;q) = sum_X q^{|X|+|TS(X)|}(1+q)^{v-|TS(X)|}`.  (1)

### 3. Compare with the hereditary separated algebra

For `B=kQ^s`, the nonsimple indecomposables and their top-coverage relation are the same `X`. Its `v` source simples behave exactly like the `A`-simples, while all `v` sink simples are free: a both-sided indecomposable has no top on the sink side. Thus

`R_Q(B;q) = sum_X q^{|X|+|TS(X)|}(1+q)^{2v-|TS(X)|}`.  (2)

Comparing (1) and (2) term by term gives

`R_Q(A;q)=R_Q(B;q)/(1+q)^v`.  (3)

Representation-finiteness of `A` implies representation-finiteness of `B`: the two categories have the same nonsimple indecomposables and only finitely many different simples. Over an algebraically closed field, Gabriel's theorem then says that every nontrivial component of the underlying graph `G` is Dynkin.

### 4. Insert the exact ORT input

For each Dynkin component, Oppermann--Reiten--Thomas give a bijection between `W(G)` and quotient-closed subcategories. Their element `w` of length `ell(w)` corresponds to a subcategory missing exactly `ell(w)` indecomposables. Hence ORT directly grades by the complement:

`|C_w|=N-ell(w)`,

where `N=|ind B|=ell(w_0)`. Since `ell(w_0w)=N-ell(w)`, the size profile is nevertheless the ordinary Poincare polynomial:

`R_Q(B;q)=sum_w q^{N-ell(w)}=sum_w q^{ell(w)}=P_{W(G)}(q)`.

Together with (3), this proves the quotient formula.

Finally, the full separated graph of `Q^op` is isomorphic to that of `Q` by exchanging prime and double-prime copies. Therefore

`R_S(A)=R_Q(A^op)=P_{W(G)}(q)/(1+q)^v=R_Q(A)`.

This is an independent line-by-line reconstruction of the argument recorded in `2026-07-10-1200-r2z-theorem-proved.md` and the paper; no computational assertion or unproved intermediate claim from those sources is used as a substitute for a proof.

## Exact literature audit

The input is Steffen Oppermann, Idun Reiten, and Hugh Thomas, *Quotient closed subcategories of quiver representations*, Compositio Mathematica 151 (2015), no. 3, 568--602, DOI `10.1112/S0010437X14007623`, arXiv:1205.3268.

Exact local source:

- `references/items/papers/oppermann-reiten-thomas-quotient-closed-subcategories-of-quiver-representations/source/arxiv_2014-01-10.tex`, lines 249--267: algebraically closed field, finite acyclic quiver, finite-dimensional right modules, and the Weyl-group/quotient-closed bijection.
- Same file, lines 269--287: an element of length `t` corresponds to a category missing exactly `t` indecomposables.
- Same file, lines 404--420: Theorem `two.one`, the formal bijection.

For Dynkin `Q`, every subcategory is cofinite, so ORT's cofinite qualifier imposes no restriction. Their right-module convention agrees with the OP paper. Orientation independence follows because the finite Weyl group and its Poincare polynomial depend only on the underlying Dynkin graph. The only convention translation is the grading reversal just displayed.

The separated-graph finite-type criterion is also consistent with Auslander--Reiten--Smaloe, *Representation Theory of Artin Algebras*, Chapter VIII notes, published page 312; the local extraction `references/derived/text/auslander-reiten-smalo-representation-theory-of-artin-algebras.ocr-pymupdf.txt`, lines 15438--15456, states Gabriel's Dynkin criterion and its application to radical-square-zero algebras over algebraically closed fields.

Verdict on the actual ORT dependency: **proved/literature**, algebraically closed Dynkin scope.

## Repairs required in the paper

These are local and do not require a new proof idea.

1. **Overbroad inverse claim after `def:separated`.** The construction from an arbitrary representation of `Q^s` is not inverse to `sigma` on all objects. A sink simple `S_{v''}` reconstructs as the `A`-simple `S_v`, whose separated representation is the source simple `S_{v'}`. Restrict the inverse claim to both-sided indecomposables (or to representations whose sink spaces are generated by arrow images), which is exactly the scope later used.
2. **Missing idempotent-lifting sentence.** `M` is indecomposable iff `sigma M` is indecomposable because the kernel on endomorphism rings is square-zero and idempotents lift modulo nilpotent ideals, not merely because of the displayed vector-space decomposition.
3. **False sentence about maps from simples.** Nonsimple indecomposables generally do admit maps from simples (socle embeddings). The correct assertion is that every such map has image in the radical and hence is top-inert.
4. **ORT grading reversal should be explicit.** ORT length counts missing indecomposables; the profile by included size equals `P_G` only after longest-element reversal.
5. **Field scope.** The theorem/abstract/ledgers should say algebraically closed field unless and until a valued-species version is proved. Basicness is harmless by Morita invariance.
6. **Parabolic remark.** If `i` is the number of isolated original vertices and `k` the number having both incoming and outgoing arrows, the number of nonisolated separated copies is `v-i+k`, not `v+k`. More simply, in the full separated graph all `v` radical-side vertices form a standard parabolic of type `A_1^v`, so `P_G/(1+q)^v` is directly the Poincare polynomial of that parabolic quotient. The present reference to an `A_1^k` parabolic only works after silently removing already-cancelled isolated factors.
7. **Bibliographic completion.** `op_theorem.tex` currently has no bibliography; the exact ORT item above must be added before external circulation.

## Scope outside the verdict

ORT Section 9 extends its correspondence to hereditary algebras over finite fields using Frobenius folding. That suggests a finite-field valued-species extension of the radical-square-zero theorem, but the present proof does not formulate or check the necessary separated species, folded Weyl group, or grading. No such extension is certified by Q1.

## Proposed ledger changes

- Narrow `op-invariance` row 4 to the algebraically closed-field scope, retain `proved/agent`, and add `independently verified: codex 2026-07-11` with this audit note.
- Mark the algebraically closed Dynkin clause of row 1 `proved/literature` from ORT Theorem 2.1 plus the explicit missing-set grading; leave the bundled finite-field clause unverified until separately audited.
- Narrow the cross-thread palindromicity statements in `bh-campaign` rows 2 and 28 to the audited algebraically closed-field scope.
- Record Q1 as `pass with minor repair`; activate Q2.
