# Durable claims: tau-Hochschild conjectures

### 1. Monomial algebras of infinite global dimension have infinite co+ global dimension

Status: proved/agent

Statement: Let `Lambda = kQ/I` be a monomial bound quiver algebra over a
field.  If `gldim Lambda = infinity`, then there is a pair of vertices
`(y,x)` with `y Lambda x != 0` and `Tor^Lambda_*(k_y, _x k)` nonzero in
infinitely many degrees (infinite co+ global dimension in the sense of
Cibils--Lanzilotta--Marcos--Solotar, arXiv:2509.05135v2, TeX lines
993--999).  The witness can be taken with `x` a vertex carrying a relation
whose simple has infinite projective dimension over a minimal overlying
cycle algebra, `y` a vertex strictly inside that relation, and the
connecting nonzero path a proper prefix of that relation.

The proof is agent work (interior-endpoint lemma on antichain staircases of
relation occurrences; basic-cycle case; transfer along overlying cycle
algebras) with two statement-verified literature inputs: Igusa--Zacharia,
J. Algebra 151 (1992) 502--521, Definition 3.1 and Proposition 3.2 (printed
pp. 511--512; derived text lines 570--595 of
`references/derived/text/igusa-zacharia-cyclic-monomial.txt`; proof not
audited), and Bardzell's associated-path minimal resolution, J. Algebra 188
(1997) 69--89, Section 3 and Theorem 4.1 (derived texts
`bardzell-alternating-syzygy*.txt`), orientation-normalized and validated
against the Rust QPA port (claim 3).

Evidence:
- [`2026-07-21-104456-monomial-tau-hochschild-theorem.md`](notes/2026-07-21-104456-monomial-tau-hochschild-theorem.md)

Dependencies: 3 (implementation validation); homological-implications:48

### 2. tauHC and tauHan hold for monomial algebras

Status: proved/agent

Statement: For every monomial bound quiver algebra `Lambda`, eventual
vanishing of the tau-Hochschild cohomology `HH_tau^n(Lambda)` (resp.
homology `HH_n^tau(Lambda)`) forces `gldim Lambda < infinity`; combined
with the source's finite-global-dimension vanishing,

```text
gldim Lambda < infinity <=> HH_tau^*(Lambda) finite
                        <=> HH_*^tau(Lambda) finite.
```

Every monomial algebra of infinite global dimension is also of infinite +
global dimension.  The cohomology half is claim 1 plus the CLMS
equivalence (arXiv:2509.05135v2, TeX lines 1007--1023); the homology half
is the degreewise surjection `HH_n^tau ->> HH_n` (lines 350--362) plus
Han's monomial theorem (arXiv:math/0408402v1, Theorem 2, TeX lines
670--688, `proved/literature`).  This is the first positive class result
for these conjectures beyond the source's own classes; the universal tau
conjectures remain open (`homological-implications:48`).

Evidence:
- [`2026-07-21-104456-monomial-tau-hochschild-theorem.md`](notes/2026-07-21-104456-monomial-tau-hochschild-theorem.md)

Dependencies: 1; homological-implications:48

### 3. Exact monomial decision procedure and verified finite scopes

Status: verified-computationally

Statement: For monomial bound quiver algebras, admissibility, Peirce
nonvanishing, the set of Ext-infinite vertex pairs, and hence the co+/+
verdicts are decided exactly by finite automata (factor-avoiding-path
automaton; Bardzell chain automaton with greedy vetoes).  Verified scopes,
all over the implementation in `experiments/tau-hochschild/`:

- Differential validation: `dim Ext^n(S_x,S_y)` for all vertex pairs and
  `n <= 8` matches the source-faithful Rust QPA port (right modules over
  `GF(2)`; field-independent for monomial algebras since Bardzell's minimal
  resolution is combinatorial) on 40 random monomial algebras with 2--4
  vertices; deterministic seed 7.
- Exhaustive: every admissible monomial algebra with infinite global
  dimension has both a co+ and a + witness in the scopes: 2 vertices,
  `<= 4` arrows, `<= 3` relations of length `<= 4` (333 infinite-gldim
  algebras); 3 vertices, `<= 4` arrows, `<= 3` relations of length `<= 3`
  (3844); basic cycle algebras with `N <= 8` vertices and `<= 4` relations
  of length `<= N+2` (19,655; additionally every infinite chain start
  carries its own witness).  Predicate (diamond) of the discovery notes
  holds on the two exhaustive bound-quiver scopes.
- Randomized: 4 vertices, `<= 5` arrows, `<= 5` relations of length `<= 5`,
  seed 1, 502,994 sampled presentations: all 112,767 infinite-gldim
  algebras witnessed both ways.

No tauHC counterexample and no tauHan alarm occurred in any scope.  Exact
invocations, versions, and machine-readable outputs:
`data/tau-hochschild/` and `results/tau-hochschild/`.

Evidence:
- [`../../results/tau-hochschild/monomial-coplus-search.md`](../../results/tau-hochschild/monomial-coplus-search.md)
- [`2026-07-21-104456-monomial-tau-hochschild-theorem.md`](notes/2026-07-21-104456-monomial-tau-hochschild-theorem.md)

Dependencies: none

### 4. Syzygy-return criterion and SCC reduction for infinite +

Status: proved/literature

Statement: Let `Lambda=kQ/I` be an elementary finite-dimensional algebra.
Then `Lambda` has infinite + global dimension if and only if there is a vertex
`x` such that the `x`-component `e_x Omega^n(S_x)` of the minimal left-simple
syzygy is nonzero for infinitely many `n`.  Infinite global dimension is
detected on a strongly connected component corner, and infinite + on such a
corner lifts to `Lambda`.  Consequently a minimal Gap-A failure has strongly
connected quiver, and no algebra all of whose strongly connected components
have at most two vertices is a Gap-A failure.  The corresponding statements
for co+ follow by passing to the opposite algebra.

Evidence:
- Armenta, arXiv:2607.20849v1, TeX lines 142--160 and 217--265
- [`2026-08-04-170056-kls-left-syzygy-pivot.md`](notes/2026-08-04-170056-kls-left-syzygy-pivot.md)

Dependencies: homological-implications:48

### 5. Protected-corner theorem

Status: proved/literature

Statement: Let `Lambda=kQ/I` be elementary and let `x` be a vertex with
nontrivial corner `Gamma=e_x Lambda e_x != k`.  If
`y Lambda x=0` for every external in-neighbour `y` of `x`, then for every
`n>=1`,

```text
dim Ext^n_Lambda(S_x,S_x) >= dim Ext^n_Gamma(k,k) >= 1.
```

Hence the extension conjecture holds at `x` and `Lambda` has infinite + global
dimension.

Evidence:
- Armenta, arXiv:2607.20849v1, TeX lines 747--771
- [`2026-08-04-170056-kls-left-syzygy-pivot.md`](notes/2026-08-04-170056-kls-left-syzygy-pivot.md)

Dependencies: 4

### 6. Hochschild-homology chi-law at finite homological dimension

Status: proved/literature

Statement: Let `Lambda` be a finite-dimensional algebra over a
characteristic-zero field and suppose `HH_n(Lambda)=0` for all sufficiently
large `n`.  Then

```text
sum_i (-1)^i dim HH_i(Lambda) = dim (Lambda/rad)/[(Lambda/rad),(Lambda/rad)].
```

For an elementary algebra with `v` vertices the right side is `v`.  In
particular, if all positive Hochschild homology vanishes, then
`dim HH_0(Lambda)=v` and every positive-length closed-path class is a
commutator.

Evidence:
- Armenta, arXiv:2607.20849v1, TeX lines 313--365
- [`2026-08-04-170056-kls-left-syzygy-pivot.md`](notes/2026-08-04-170056-kls-left-syzygy-pivot.md)

Dependencies: none

### 7. Strongly connected reduction for both tau-Hochschild questions

Status: proved/agent

Statement: Let A=kQ/I be a finite-dimensional split basic algebra and let
A_C=e_C A e_C for the strongly connected components C of Q. For vertices
x,y in C, Tor_n^A(S_x^r,S_y^l) is isomorphic to
Tor_n^{A_C}(S_x^r,S_y^l) for every n. The algebra A has finite global
dimension exactly when all A_C do; in that case
`gldim A <= sum_C gldim A_C + number_of_components - 1` for nonzero A.
If every corner A_C satisfies tauHC (respectively tauHan), then A does.
Thus a counterexample to either question has a strongly connected corner
that is itself a counterexample. Both questions hold if all Peirce
components within each C are nonzero, in particular if every C has at
most two vertices.

Evidence:
- [`2026-08-07-093102-scc-reduction-independent-proof.md`](notes/2026-08-07-093102-scc-reduction-independent-proof.md)
- [Independent bar-complex proof, homology transport, and dimension bound](../homological-implications/notes/2026-09-06-164508-tau-hochschild-strongly-connected-reduction.md)

Dependencies: `homological-implications:48`

### 8. The full separable scope reduces to the split-basic case

Status: proved/agent

Statement: Suppose `tauHC` holds for every split basic bound-quiver algebra
over every algebraically closed field.  Then it holds for every
finite-dimensional algebra `A` over an arbitrary field `k` such that
`A/rad(A)` is separable over `k`.

More precisely, with `E=A/rad(A)` and

```text
C_n(A)=Hom_{E-E}(Tor_n^A(E,E),A),
```

extension to an algebraic closure `K` gives

```text
C_n(A tensor K)=C_n(A) tensor K,
```

and passage to a full basic idempotent gives `C_n(A tensor K)=C_n(B)` for
the split basic Morita representative `B`.  Infinite global dimension is
preserved through both steps.  Since eventual tau-Hochschild vanishing is
equivalent to eventual vanishing of the `C_n`, nonvanishing for `B` descends
to `A`.

Together with claim 7, the universal conjecture reduces to split basic
strongly connected bound-quiver algebras.

Evidence:
- [`2026-08-07-093731-separable-scope-reduction.md`](notes/2026-08-07-093731-separable-scope-reduction.md)

Dependencies: `homological-implications:48`, `tau-hochschild:7`

### 9. A tauHC counterexample has a totally invisible bimodule-syzygy tail

Status: proved/agent

Statement: Let `A` be a finite-dimensional algebra over a field with
separable semisimple quotient.  If `gldim(A)=infinity` but
`HH_tau^n(A)=0` for all sufficiently large `n`, then, for every sufficiently
large `m`, the nonzero bimodule `X_m=Omega_{A^e}^m(A)` is projective on both
sides and the minimal projective resolution of `X_m` satisfies

```text
Hom_{A^e}(P_j(X_m),A)=0                 for every j>=0.
```

In particular,

```text
Ext_{A^e}^i(X_m,A)=0                    for every i>=0,
X_m tensor_A - ~= Omega_A^m(-)          in D_sg(A).
```

Thus the tensor functor is a nonzero singular autoequivalence even though
the whole ordinary projective tail is invisible to `A`.  The identity of
`X_m` in the singular bimodule category is a map `X_m -> X_m`, not a map
`X_m -> A`; consequently Keller's singular-Hochschild comparison alone does
not contradict this configuration.

Evidence:
- [`2026-08-07-223121-invisible-bimodule-syzygy-obstruction.md`](notes/2026-08-07-223121-invisible-bimodule-syzygy-obstruction.md)

Dependencies: `homological-implications:48`, `tau-hochschild:8`,
`keller-singular-hochschild-proof:1`

### 10. Cartan support elimination and a three-vertex positive class

Status: proved/agent

Statement: Let A=kQ/I be finite-dimensional split basic, use right simples,
and put C_ij=dim e_i A e_j and R_ij=C_ij-delta_ij. Start with
Z_0={(i,j):C_ij=0} for tauHC, or Z_0={(i,j):C_ji=0} for tauHan, and iterate

    Z_(t+1)={(i,j) in Z_t:
               some h has R_ih>0 and (h,j) in Z_t,
               some l has R_lj>0 and (i,l) in Z_t}.

If the resulting stable set is empty, A satisfies the corresponding
tau-Hochschild question. More precisely, under the corresponding eventual
vanishing hypothesis, every pair (i,j) with Ext_A^n(S_i,S_j) nonzero for
infinitely many n lies in that stable set. Both questions hold when C has
exactly one zero C_ab and (C_aa=1 or C_bb=1). They also hold when Q is strongly
connected with three vertices and at most one diagonal corner e_i A e_i
different from k. Combined with Claim 7, the latter test may be applied
component by component, allowing components of at most two vertices without
any restriction on their diagonal corners.

Evidence:
- [Proof and a binomial-relation example showing the test is only sufficient](notes/2026-09-06-171225-cartan-support-pruning-and-syzygy-return.md)

Dependencies: 7; `homological-implications:48`.
