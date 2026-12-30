# Q4: hereditary faithful, Bruhat, and Schubert audit

Date: 2026-07-11 14:15 JST
Agent: codex
Type: proof

## Verdict

**Pass with minor repair** for the theorem portion of P06, over an algebraically
closed field where the audited Oppermann--Reiten--Thomas source applies.  The
following claims independently reconstruct:

1. for a `c`-sortable element `v`, sorting-support containment below `v` is
   exactly the lower Bruhat interval `[e,v]`;
2. hereditary Dynkin faithful quotient and submodule profiles agree;
3. hereditary Dynkin sincere profiles agree, support by support;
4. the faithful quotient profile is the reversed Poincare polynomial of
   `X(c^{-1}w_0)`, shifted by the rank, and also the rank polynomial of the
   upper Bruhat cone above `c^{-1}`;
5. in type `A_m`, this profile is palindromic exactly when the orientation bit
   string has at most two runs;
6. for run lengths `a,b`, `a+b=m-1`, the profile is
   `q^m [a+1]_q [b+1]_q [m-1]!_q`;
7. the two minimal faithful degrees agree for every representation-finite artin
   algebra by Ringel's torsionless duality.

The type-D/E assertions are explicitly computational data, not part of this
proof verdict.  Their existing scoped `verified-computationally` statuses should
remain unchanged; the missing original scratch scripts prevent promotion to a
durable certificate audit.

Required repairs are bibliographic and boundary-case clarifications, not proof
gaps: cite Ringel's Corollary 5 for the exact counting claim; state the
algebraically closed ORT scope; cite the exact Schubert inputs; and restrict the
displayed two-run one-line formula to `b>0` before treating `b=0` separately.

## Independent reconstruction

### 1. Sortable support is a Bruhat ideal

Let the sorting word of the `c`-sortable element `v` have nested letter sets
`K_1 superset K_2 superset ...` in successive copies of the Coxeter word.  A
sorting support contained in that of `v` is a reduced subword of a reduced word
for `v`, hence gives an element below `v`.

Conversely take `w <= v` and greedily scan `c^infinity`, removing a current
letter `s` from each remainder precisely when it is a left descent.  The lifting
property preserves the Bruhat comparison except for one apparently dangerous
case: `s` is a left descent of the `w`-remainder but not of the `v`-remainder.
At the current occurrence, sortable nestedness then says that `s` occurs in no
remaining block of the sorting word of the `v`-remainder.  That remainder lies
in the standard parabolic omitting `s`.  The subword property forces the
`w`-remainder into the same parabolic, where `s` cannot be a left descent, a
contradiction.  Thus every position selected for `w` is selected for `v` and

`{w : supp_c(w) subset supp_c(v)} = [e,v]_Bruhat`.

This proof uses only the subword and lifting properties and works in an
arbitrary Coxeter system.

### 2. Hereditary faithful and sincere identities

In the ORT sorting grid for a sink-first Coxeter word, sorting support records
the indecomposables missing from the quotient-closed class.  The occurrences of
each simple reflection run along one Auslander--Reiten orbit from projective to
injective, so the injective is the last occurrence.  If

`w_0 = c_{K_1} c_{K_2} ... c_{K_t}`, with `K_1=S` and nested `K_i`,

deleting the last occurrence of every letter changes the block in copy `i`
from `K_i` to `K_{i+1}`.  The retained word is therefore the `c`-sorting word
of `c^{-1}w_0`.  By the independently verified faithful normal form, a
quotient-closed class is faithful exactly when it contains all injectives, so
its missing support is contained in this retained support.  The lemma above
gives

`F_Q(A;q) = sum_{w <= c^{-1}w_0} q^{|Phi^+|-ell(w)}`.  (1)

For the opposite quiver, a sink-first Coxeter element is `c^{-1}`.  Inversion
followed by conjugation by `w_0` is a length-preserving Bruhat automorphism
carrying the interval below `c^{-1}w_0` to the interval below `cw_0`.  This
proves the faithful identity.

For sincerity, classes supported inside a vertex subset `S` are precisely the
closed classes for the vertex-deleted quotient.  A full subquiver of a Dynkin
quiver is a product of smaller Dynkin quivers; ORT makes the total profile of
each product orientation-independent.  Boolean-lattice inversion over the
vertex subsets therefore extracts equal exact-support, hence sincere,
profiles.  This is genuinely coarser than faithfulness.

The audited ORT input is Theorem 2.1 of Steffen Oppermann, Idun Reiten, and
Hugh Thomas, *Quotient closed subcategories of quiver representations*,
Compositio Mathematica 151 (2015), 568--602, DOI
`10.1112/S0010437X14007623`.  Its exact audited scope here is algebraically
closed Dynkin quivers, and its grading counts the missing modules.

### 3. Schubert dictionary

Put `n=rank(W)` and `v=c^{-1}w_0`.  Since
`ell(v)=|Phi^+|-n`, equation (1) becomes

`F_Q(A;q)=q^n sum_{w<=v} q^{ell(v)-ell(w)}`.

Right multiplication by `w_0` reverses Bruhat order and complements length,
giving the equivalent upper-cone formula

`F_Q(A;q)=sum_{u>=c^{-1}}q^{ell(u)}`.

Carrell's 1994 Bruhat-graph theorem records the Carrell--Peterson criterion:
the lower-interval Poincare polynomial is palindromic exactly when the Schubert
variety is rationally smooth.  Carrell--Kuttler, Inventiones 151 (2003),
353--379, proves Peterson's simply-laced result, so in type A rational
smoothness and smoothness coincide.  Lakshmibai--Sandhya, Proc. Indian Acad.
Sci. Math. Sci. 100 (1990), 45--52, characterizes the smooth type-A
permutations by avoidance of `3412` and `4231`.

### 4. Type-A run classification

For orientation bits `epsilon`, direct tracking through a sink-first word gives
the paper's up-capture/down-capture formula for the one-line notation of `c`.
Reversal takes the forbidden set for `c^{-1}w_0` from
`{3412,4231}` to `{2143,1324}`; inversion fixes both latter patterns.  Hence
smoothness is equivalent to `c` avoiding `2143` and `1324`.

If, after complementing, `epsilon=0^a1^b`, the one-line of `c` has only the two
distinguished displaced values `N` and `1`.  The possible inversions cannot
form either forbidden pattern.  If there are at least three runs, take the
first factor `0 1^k 0`.  The capture formula supplies the four entries used in
the paper's three exhaustive tail cases: a further immediate `1` gives a
`2143`; a later `1` gives a `1324`; and no later `1` gives a `2143`.  The index
inequalities and both boundary cases check directly.  Thus the bit string has
at most two runs exactly in the smooth/palindromic cases.

As calibration only, I also exhaustively checked every orientation through
`A_10`; the pattern classification agrees in every case.  The written pattern
argument, not this calculation, is the proof.

### 5. Two-run product formula

For `b>0`, the displayed permutation `v=c^{-1}w_0` has a parabolic
factorization relative to `J=S-{s_1}`.  Its minimal representative is

`v^J=s_a s_{a-1} ... s_1`.

The relative lower interval below `v^J` is the chain of its prefixes, with
polynomial `[a+1]_q`.  Moreover
`supp(v^J) intersect J={s_2,...,s_a}` lies in the left descent set of `v_J`.
Richmond--Slofstra Proposition 4.2(d) therefore makes this a BP decomposition
and factors the Poincare polynomial.  Inside `v_J`, the analogous relative
factor at the other end has polynomial `[b+1]_q`; the residual factor is the
longest element of the parabolic of type `A_{m-2}`, with polynomial
`[m-1]!_q`.  Hence

`P_v(q)=[a+1]_q[b+1]_q[m-1]!_q`.

The factors are palindromic, so reversal does not change this polynomial, and
the Schubert dictionary supplies the shift `q^m`.  For `b=0`, one has instead
`v=(m,m-1,...,1,m+1)` and the same first peel gives
`P_v=[m]_q[m-1]!_q=[m]!_q`.

The exact source checked is Edward Richmond and William Slofstra,
*Billey--Postnikov decompositions and the fibre bundle structure of Schubert
varieties*, arXiv:1408.0084, Definition 3.1 and Proposition 4.2.  The support/
left-descent condition used by the paper is precisely Proposition 4.2(d), and
the polynomial multiplication is the definition/equivalent multiplication-map
criterion.  Exhaustive Bruhat enumeration of every two-run case through `A_7`
agrees with the formula; again this is calibration, not proof.

The paper's displayed general one-line for `v` duplicates an endpoint if read
literally at `b=0`; it should be introduced under `b>0`.  The following linear
paragraph already uses the correct boundary permutation and conclusion.

### 6. Ringel's minimal-degree equality

Ringel's Theorem 1 and Corollary 1 give a bijection between indecomposable
torsionless left and right modules.  Applying the artin duality identifies
torsionless right modules with factor modules of injectives.  The exact desired
cardinality statement is stated explicitly as Corollary 5 (under the
torsionless-finite hypothesis, automatic for representation-finite algebras):

`# indecomposable torsionless modules = # indecomposable factor modules of injectives`.

Thus the claim passes as `proved/literature`, but the paper's citation
"Corollary 1" should be changed to "Corollary 5" or to
"Theorem 1 and Corollaries 1 and 5".  Source: Claus Michael Ringel,
*The torsionless modules of an artin algebra*, Selected Topics notes, WS
2007/08.

## Reconciliation and scope

The theorem proofs in `op_theorem.tex` are substantively correct.  Before
publication they need a bibliography containing ORT, Ringel, Carrell,
Carrell--Kuttler, Lakshmibai--Sandhya, and Richmond--Slofstra, with the exact
theorem/proposition pointers above.  The module-theoretic theorem verdict is
currently limited to algebraically closed `k` by the exact audited ORT input;
an arbitrary-field statement would need a separate source or proof.

The D/E paragraph correctly labels itself as computation without proof.  No
part of the present pass promotes those data or supplies the missing
certificates.

## Proposed ledger changes

- Mark Q4 `pass with minor repair` and activate Q5.
- Add `independently verified: codex 2026-07-11` to `op-invariance` rows 14--15
  and the corresponding `faithful-coefficient` rows 15--20, with the
  algebraically closed/source and D/E exclusions stated explicitly.
- Upgrade the minimal-core cardinality claim in `op-invariance` row 13 and
  `faithful-coefficient` row 3 to `proved/literature`, citing Ringel Corollary 5.
- Preserve the existing computational-only status of the D/E data.
