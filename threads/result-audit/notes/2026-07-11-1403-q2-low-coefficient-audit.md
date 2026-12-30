# Q2: universal low-rank coefficient audit

Date: 2026-07-11 14:03 JST
Agent: codex
Type: proof

## Verdict

**Pass with minor repair**, over an algebraically closed field. All three selected pieces independently reconstruct:

1. bottom ranks `0,1,2,3` and their formulas;
2. top coranks `0,1,2` and their formulas;
3. OP for `n=|ind A|<=6`.

The necessary repairs are scope and exposition, not new mathematics: the ledger's unrestricted field wording must be narrowed; the rank-3 five-type classification and its direct-sum closure checks need a clean written lemma; and the top-corank proof should cite the no-loop and trivial-valuation inputs for the AR quiver. Corank 3 and general rank 4 remain open and are not included.

## Setup

By Morita invariance take `A` basic, finite-dimensional, and representation-finite over an algebraically closed field. Let

- `v` be the number of simple modules;
- `Q` be the Gabriel quiver, with `m=|Q_1|`;
- `out_x` and `in_x` be the arrow degrees at vertex `x`;
- `U_3` be the number of isomorphism classes of uniserial length-3 modules;
- `n=|ind A|`.

Representation-finiteness implies `dim Ext^1(S,T)<=1` for simples `S,T`: otherwise projective extension classes give infinitely many pairwise nonisomorphic length-2 middle terms. Thus `Q` has no parallel arrows, including parallel loops.

## Bottom ranks 0--3

The quotient-side coefficients are

`a_0=1`,

`a_1=v`,

`a_2=C(v,2)+m`,

`a_3=C(v,3)+m(v-1)+sum_x(C(out_x,2)+C(in_x,2))+U_3`.  (1)

### Ranks 0 and 1

The empty set is closed. A quotient-closed singleton must be a simple: every nonsimple has a simple top quotient. Hence `a_0=1`, `a_1=v`.

### Rank 2

Besides two simples, the only possibility is `{M,S}`, where `M` is a nonsplit length-2 extension with simple top `S`. Such modules are in bijection with Gabriel arrows because the relevant `Ext^1` spaces have dimension at most one.

This is closure under quotients of direct sums, not merely individual quotients. The quotient algebra acting faithfully on `M` is either the one-arrow `A_2` algebra or `k[x]/(x^2)`; `Fac(M)` has precisely the indecomposables `M` and its top. Thus every arrow contributes one closed 2-set and there are no others.

### Rank 3: exhaustive five-type lemma

Every quotient-closed set contains every simple summand of the tops of its members. Repeatedly quotienting a nonsimple member by submodules of its radical forces a smaller nonsimple quotient until Loewy length two is reached. With only three available isomorphism classes, this leaves exactly:

1. three simples;
2. one length-2 arrow module, its top, and one other simple;
3. two distinct length-2 arrow modules with common simple top, together with that top;
4. a uniserial length-3 module `U`, its length-2 quotient `U/soc U`, and `top U`;
5. a Loewy-length-2 two-peak module with two distinct simple top summands and simple radical, together with the two top simples.

Why the list is exhaustive:

- With three simple members there is no nonsimple.
- With two simple members and one nonsimple, simple top gives type 2; a decomposable top can fit only two distinct simples and a simple radical, giving type 5. Repeated top multiplicity or multiple radical directions would require parallel arrows or force another nonsimple quotient.
- With one simple member, the other two members have that common simple top. If both have length two, type 3 results. Otherwise the larger one must have length three and the smaller must be its unique length-2 quotient. Two radical branches would give two different length-2 quotients, while repeated branches would give parallel arrows; hence the length-3 member is uniserial, giving type 4.

Each listed set is closed under quotients of arbitrary sums:

- Types 1 and 2 are immediate from semisimplicity and the local-top epimorphism argument.
- In type 3, a top-covering map from either length-2 local module to an indecomposable target with simple top is epic. If several source maps were needed to cover a higher-dimensional top, their distinct arrows have distinct endpoints (no parallel arrows), so the generated module splits by arms rather than producing a new indecomposable.
- In type 4, `U/soc U` is already a quotient of `U`, and the faithful quotient algebra on the uniserial chain is Nakayama; indecomposable quotients of sums of `U` are the three displayed uniserial quotients.
- In type 5, the two top directions share one radical line. Killing either top direction forces that radical line to vanish, so neither arm module is generated; the standard socle-line compatibility shows that `Fac(M)` has only `M` and its two top simples.

Counting the five types gives (1): respectively `C(v,3)`, `m(v-1)`, `sum C(out_x,2)`, `U_3`, and `sum C(in_x,2)`.

For submodule-closed sets, apply `k`-duality or repeat the argument with socles. Opposites preserve `v,m,U_3` and exchange `in` with `out`, so (1) is unchanged. Therefore the quotient and submodule coefficients agree through rank 3.

## Top coranks 0--2

Write `b_j=[q^{n-j}]R_Q(A;q)`.

Clearly `b_0=1`. Removing one indecomposable leaves a quotient-closed set exactly when the removed object is projective: an epimorphism to a projective splits, while a nonprojective is generated by the middle term of its almost split sequence. Hence `b_1=v`.

For corank 2:

> If `P` is indecomposable projective and `Y` indecomposable nonprojective, then `ind A\{P,Y}` is quotient-closed iff `Irr(P,Y) != 0`.

Two projectives can always be removed; two nonprojectives cannot, since their projective covers remain. For the mixed pair, let `g:E(Y)->Y` be minimal right almost split.

- If `P` is not a summand of `E(Y)`, the no-loop theorem ensures every summand of `E(Y)` remains, so `g` generates `Y` and the complement is not closed.
- If `P^r` is the `P`-isotypic part of `E(Y)`, every map from a remaining indecomposable into `P^r` lands in `rad(P^r)`. If the remaining objects generated `Y`, passage to the quotient by the other middle summands would give `P^r=rad(P^r)+K`, where `K` is the image of the left almost-split term in `P^r`; irreducibility puts `K` in `rad(P^r)`, contradicting Nakayama. Thus the complement is closed.

Consequently

`b_2=C(v,2)+a_Q(A)`,

where `a_Q(A)` is the number of AR-quiver adjacencies `P->Y` with `P` projective and `Y` nonprojective.

Dually, the submodule-side answer is `C(v,2)+a_S(A)`, where `a_S(A)` counts adjacencies `X->I` with `X` noninjective and `I` injective.

AR translation gives an adjacency bijection

`(X->Y, Y nonprojective) <-> (tau Y->X, tau Y noninjective)`.

Counting all arrows ending at nonprojectives and all arrows starting at noninjectives, then cancelling the common noninjective-to-nonprojective arrows, gives

`#(injective->nonprojective)=#(noninjective->projective)`.

Restricting the translation bijection to the left side gives

`#(injective->nonprojective)=#(noninjective->injective)`.

The first translation of `a_Q` is `#(noninjective->projective)`, so `a_Q=a_S`. Therefore top coranks 0, 1, and 2 agree.

For the alternative radical/socle description, “number of summands” must mean distinct isomorphism classes. Over an algebraically closed representation-finite algebra this agrees with multiplicity because AR arrows have trivial valuation. Auslander--Reiten--Smaloe, *Representation Theory of Artin Algebras*, Chapter VII, Proposition 1.3 and Lemma 1.4 give middle-term multiplicities and mesh symmetry; Chapter VII, Proposition 2.2 and Corollary 2.3 give trivial AR valuation in the algebraically closed finite-type case. Local extraction: `references/derived/text/auslander-reiten-smalo-representation-theory-of-artin-algebras.ocr-pymupdf.txt`, published pages 230--231 and 238.

The additional no-loop input used above is the standard no-loop theorem for the AR quiver of a representation-finite algebra over an algebraically closed field; it should receive an explicit Bautista/ARS citation in a paper write-up.

## The `n<=6` consequence

Bottom equality covers degrees `0,1,2,3`; top equality covers degrees `n-2,n-1,n`. If `n<=6`, their union is every degree from `0` through `n`. Hence `R_Q(A;q)=R_S(A;q)` for every representation-finite algebra over an algebraically closed field having at most six indecomposable modules.

This is a genuine corollary, not an equivalent-strength reduction.

## Reconciliation with the recorded proofs

The reconstruction confirms `2026-07-09-2100-bottom-ranks-theorem.md`, `2026-07-08-2100-level2-theorem.md`, the earlier verification in `2026-07-08-0602-rank23-audit.md`, and Theorem A of `2026-07-10-0100-class-theorems.md`.

The existing record correctly leaves top corank 3 open. General rank 4 is also open; the separate radical-square-zero rank-4 claim was not selected in Q2 and receives no verdict here.

## Repairs and publication status

1. Narrow “all representation-finite algebras” to “over an algebraically closed field” in the ledger and package map. A valued/arbitrary-field version is not audited.
2. State the five-type rank-3 lemma and the direct-sum closure arguments explicitly; the current main memo compresses the load-bearing classification into a paragraph.
3. In the top-corank proof, cite the AR no-loop theorem and trivial-valuation/mesh results precisely.
4. Clarify that radical/socle summand counts are by distinct isomorphism class; trivial valuation makes multiplicity harmless in the audited scope.
5. These coefficient theorems and the `n<=6` corollary are absent from `op_theorem.tex`; a paper-facing theorem requires an explicitly authorized write-up later.

## Proposed ledger changes

- Narrow `op-invariance` row 10 to the algebraically closed-field scope and add `independently verified: codex 2026-07-11` with this audit note.
- Record Q2 as `pass with minor repair`; activate Q3.
- Do not alter row 29: corank 3 and general rank 4 remain open.
