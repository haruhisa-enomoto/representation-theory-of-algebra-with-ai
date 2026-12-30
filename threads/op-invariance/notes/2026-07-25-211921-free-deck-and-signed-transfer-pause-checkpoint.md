# Free-deck and signed-transfer pause checkpoint

Date: 2026-07-25T21:19:21+09:00
Agent: codex
Type: proof, computation, route delimiter, and campaign handoff
Strand: S3 equivariant covering
Campaign: universal OP covering campaign

## Outcome and evidence status

The owner paused the universal OP campaign on 2026-07-25.  The conjecture is
not proved.  This note records the coherent progress made after claim 139 and
the exact restart point.

The following are `proved/agent`.

1. Standard representation-finite algebras in the residual class can have
   universal-cover deck group `F_m` for every `m >= 2`.  Thus a cyclic
   circular-sorting theorem would settle only a rank-one stratum.
2. For an arbitrary free deck group `G`, equivariant local sorting has an
   exact finite voltage-matrix formulation over the incidence completion of
   `Z[G]`.  Left and right validity have a common principal inverse and differ
   only by incoming versus outgoing boundary current.
3. The translation-quiver axiom gives the exact ladder identity
   `K e_x = K^dagger e_(tau x)` away from the projective/injective boundary.
   It proves same-mask reciprocity for `tau`-saturated boundary-free masks and
   for the stated boundary-annihilating extension.
4. In the cyclic finite-rank Coxeter model, all-horizon locality has equivalent
   finite-power, root-orbit, partial-operator, and deterministic-automaton
   formulations.
5. Alternating signed exterior powers count each recurrent periodic mask
   exactly once, independent of the number and holonomy of its automaton
   lifts.

The following are `verified-computationally` only in the recorded scopes.

- The cyclic left/right profile identity has no failure among all
  `40,556,544` masks in `316,848` locally reduced length-seven periods on all
  `728` connected labelled rank-five graphs, through horizon `20`.
- Bulk normalization stabilized in all `10,150` tested left-local masks from
  `668` random locally reduced periods.
- For the exact 16-state affine-`A2` reduced-word automaton, the
  label-separated signed exterior operators satisfy all 0-Hecke idempotent and
  braid relations in every positive exterior degree, coefficientwise in the
  selection variable.

The cyclic reversal theorem, the arbitrary-free-group network identity, and
universal OP remain `open`.

## 1. Arbitrary free deck groups really occur

For `m >= 2`, let `Q_m` have vertices `1,...,m`, a loop `x_i` at each vertex,
and arrows

```text
a_i : i -> i+1                    (1 <= i < m).
```

Let `I_m` kill every length-two path except `x_1^2`, and kill `x_1^3`.  Put

```text
A_m = C Q_m/I_m.
```

This is a monomial special-biserial algebra.  It has no band.  A cyclic
reduced string using a connecting edge must turn around at an outermost such
edge; the required loop then creates either a killed path `a_i x_(i+1)` or
its inverse.  A cyclic string supported on one loop is excluded by `x_1^3=0`
and `x_i^2=0` for `i>1`.  The string/band classification therefore makes
`A_m` representation-finite.  Over `C` it is standard by the
Bautista--Gabriel--Roiter--Salmerón standardness theorem.

For a connected standard representation-finite algebra, let

```text
s = number of indecomposable projectives,
d = sum_P number of indecomposable summands of rad P.
```

Bongartz--Gabriel's associated graph gives

```text
pi_1(Gamma_A) ~= F_(d-s+1).                            (1.1)
```

Indeed, if there are `c` periodic stable components, its associated graph has
`s+c` vertices and `d+c` edges: nonperiodic `tau`-orbits end uniquely at
projectives, and nonperiodic arrow orbits end uniquely at irreducible arrows
into projectives.  The periodic contributions cancel in
`|E|-|V|+1`.

For `A_m`,

```text
rad P_1 = x_1 A_m direct-sum a_1 A_m,
rad P_i = x_i A_m direct-sum a_i A_m       (1<i<m),
rad P_m = x_m A_m.
```

Hence `s=m`, `d=2m-1`, and

```text
pi_1(Gamma_(A_m)) ~= F_m.                              (1.2)
```

The smallest member `A_2` has eleven indecomposables.  It is non-directed,
non-Nakayama, not radical-square-zero, not a Dynkin quotient, and not an
in-degree-at-most-one string algebra.  Consequently noncyclic holonomy cannot
be dismissed by the already-proved classes.

## 2. Exact finite quotient for arbitrary deck group

Let `R` be as in claim 139 and let `G` act freely and cocompactly.  Choose
representatives `X_1,...,X_N` of the object orbits.  For a `G`-equivariant
locally finite matrix `A`, set

```text
Ahat_(i,j) = sum_(g in G) A_(X_i,gX_j) g.
```

Matrix multiplication becomes convolution.  The orbit Hom and mesh matrices
satisfy

```text
Hhat Khat = I.                                         (2.1)
```

They lie in `Mat_N(Z[G])`; mixed inverses live a priori in the equivariant
incidence completion.  The involution `dagger` combines transpose with
`g -> g^(-1)`.

Let `D` be the deleted orbit set, `E=D^c`, and

```text
A_D = K_DD^(-1).
```

Block inversion of the mixed matrices from claim 139 gives

```text
left(D)  iff A_D >= 0 and -K_ED A_D >= 0,
right(D) iff A_D >= 0 and -A_D K_DE >= 0.              (2.2)
```

All inequalities are coefficientwise.  Thus principal-carrier positivity is
common to both sides; the residue is precisely incoming versus outgoing
boundary current.  When a mixed inverse is nonnegative, claim 139's Hom
support argument forces its positive support to be finite, so a valid inverse
returns to finite orbit support.

For every nonprojective lift `x`, the mesh column is

```text
K e_x = e_x - sum_(y->x)e_y + e_(tau x).
```

The translation-quiver incidence equality
`#(y->x)=#(tau x->y)` therefore gives

```text
K e_x = K^dagger e_(tau x).                           (2.3)
```

Complete each finite `tau`-chain by a monomial unitary `U`, mapping its
projective endpoint to its injective endpoint with the correct deck voltage.
Then

```text
C = K-K^dagger U
```

is supported exactly at the projective/injective boundary.

If `C=0` and the diagonal mask projector `P` commutes with `U`, put

```text
V=(I-P)+P U^dagger.
```

Then direct multiplication gives

```text
M_R(P)=M_L(P)V.
```

Since `V` is monomial unitary, it and its inverse preserve coefficientwise
positivity.  Hence the same `tau`-saturated mask is left-valid iff it is
right-valid.  The proof also works when `C U^dagger P=0`.  General faithful
masks fail both conditions, so this is a genuine theorem but not the missing
universal comparison.

## 3. Exact cyclic reductions

Let `R=(s_1,...,s_n)` be a finite Coxeter period whose bi-infinite repetition
is locally reduced.  For a mask `b`, let

```text
u = product_i s_i^(b_i).
```

For every `m>=1`, `b` passes the left periodic tests through horizon `m-1`
iff `b^m` is the finite greedy-left support of `u^m` in `R^m`.  Dually it
passes the right tests through that horizon iff `b^m` is the finite
greedy-right support.  This is immediate by restricting the finite
recognition tests to the first block and observing that all later tests are
shorter instances.  Thus all-horizon cyclic reciprocity is exactly the
comparison of block-periodic finite sorted supports for every power.

For phase `i`, put

```text
P_i = product_(j<i,b_j=1) s_j,
T_i = product_(j>i,b_j=1) s_j,
rho_i = P_i(alpha_i),
lambda_i = T_i^(-1)(alpha_i).
```

Then

```text
lambda_i =  u^(-1)rho_i   if b_i=0,
lambda_i = -u^(-1)rho_i   if b_i=1.
```

After separating the selected-word reducedness tests,

```text
left-local
 iff selected biword locally reduced and
     u^(-m)rho_i>0 for every omitted i and m>=1;

right-local
 iff selected biword locally reduced and
     u^m rho_i>0 for every omitted i and m>=0.          (3.1)
```

Equivalently, with `U_s` the partial up operator on Coxeter group elements and
`E_s=U_s^*U_s` its ascent projection, define `O_i=U_(s_i)` at selected
positions and `O_i=E_(s_i)` at omitted positions.  The left and right
predicates are nonvanishing of all powers of the products in the two orders.
The naive transpose proof fails sharply because `U_s^*` is the down operator,
not `U_s`.

The finite Bruhat bijection does not preserve block-periodicity.  In the exact
primitive example with graph edges `03,12,13,23`, period `013023`, and
left-only mask `011110`, the finite right normal form is

```text
011010 | (111010)^(m-2) | 111110                      (m>=2).  (3.2)
```

The stationary bulk `111010` is the right-only partner.  This motivates the
still-open bulk-normalization lemma: finite opposite normal forms should have
bounded seam layers and a unique one-periodic bulk, with inverse
normalization.  Automaticity alone does not prove bounded boundary or inverse
uniqueness.

## 4. Signed exterior normalization

Let a finite right-resolving labeled graph have state set `X`, and let a
periodic label word induce the partial map `F:X partial->X`.  Its functional
digraph contains a cycle iff `det(I-F)=0`; otherwise a topological ordering
makes `F` nilpotent.  Therefore

```text
1_(F has a cycle)
 = 1-det(I-F)
 = sum_(k>=1)(-1)^(k+1) tr(Lambda^k F).                (4.1)
```

For occurrencewise omit/select maps `T_i^0,T_i^1`, distributivity and
functoriality of exterior powers give the exact weighted enumerator

```text
sum_b q^|b| 1_(F_b has a cycle)
 =
sum_(k>=1)(-1)^(k+1)
tr product_i (Lambda^k T_i^0 + q Lambda^k T_i^1).      (4.2)
```

For each label word, the recurrent state fiber is a finite permutation set;
the alternating trace is the Lefschetz number of its full simplex and equals
one.  Thus (4.2) removes both gauge multiplicity and nontrivial lift holonomy
without choosing a preferred state.

The reduced-word automaton supplies such a right-resolving presentation for
finite-rank cyclic Coxeter sorting.  Hence the cyclic problem is reduced
exactly to reversal invariance of the signed transfer supertrace.

For the 16-state affine-`A2` cone automaton, exact polynomial computation
shows that the label-separated operators

```text
B_s^(k)=Lambda^k E_s + q Lambda^k U_s
```

satisfy every 0-Hecke idempotent and length-three braid relation in every
positive exterior degree.  (Degree zero is not part of the signed resolution
and gives the scalar `1+q`, not an idempotent.)  Exterior images with repeated
targets are zero; an earlier
apparent failure came from incorrectly treating such collisions as binary
carries.  This affine-`A2` result is computational evidence, not a proof of
the general 0-Hecke representation or of reversal invariance.  Even if the
general relations hold, one must still prove that the resulting virtual
character is fixed by the anti-involution reversing words.

## 5. Sharp restart point

There are two nested open targets.

1. **Cyclic theorem.**  Prove either the bulk-normalization lemma from
   Section 3 or the signed virtual-character identity from Section 4.  The
   most precise algebraic subproblem is:

   ```text
   prove the label-separated exterior operators give a 0-Hecke action
   and prove its alternating character is invariant under word reversal.
   ```

2. **Arbitrary free deck group.**  Lift the signed simplex resolution from a
   cyclic trace to the finite voltage-network contraction over `Z[G]`, and
   use the ladder identity (2.3) to cancel the boundary current.  This step is
   indispensable because the family `A_m` realizes every `F_m`.

Ordinary determinant, Jacobi, principal-pivot, or cyclic-trace identities are
insufficient: they hold for abstract mesh-shaped matrices whose left and
right positivity profiles differ.  The translation-ladder identity and a
signed resolution of the nonlinear positivity predicate are both
load-bearing.

## Evidence and reproduction

Detailed proof and computation packages:

- `.research-scratch/op-invariance/fundamental-group-residual-20260725/REPORT.md`;
- `.research-scratch/op-invariance/periodic-sorting-invariant-20260725/REPORT.md`;
- `.research-scratch/op-invariance/cyclic-mask-reciprocity-20260725/REPORT.md`;
- `.research-scratch/op-invariance/sofic-resolution-20260725/REPORT.md`;
- `.research-scratch/op-invariance/cyclic-mask-reciprocity-20260725/exhaustive_rank5.cpp`;
- `.research-scratch/op-invariance/periodic-sorting-invariant-20260725/exterior_zero_hecke_certificate.py`.

The exact commands and scopes are recorded in those reports.  The interrupted
affine-`A2` braid-context profile search was stopped during campaign cleanup
and is not cited as evidence.

Literature locators:

- Bongartz--Gabriel, *Covering Spaces in Representation-Theory*,
  `references/derived/text/bongartz-gabriel-covering-spaces-ocr.txt`, lines
  2093--2186;
- Bautista--Gabriel--Roiter--Salmerón,
  *Representation-finite algebras and multiplicative bases*,
  `references/derived/text/bautista-gabriel-roiter-salmeron-representation-finite-multiplicative-bases.ocr.txt`,
  lines 58--65;
- Butler--Ringel, *Auslander--Reiten sequences with few middle terms and
  applications to string algebras*, Section 3.

## Canonical implications

- Add claim 140 with the proved reductions, the exact finite computational
  scopes, and the two open restart targets.
- Mark the 2026-07-25 universal covering campaign paused by owner.
- Update O18 so that cyclic sorting is explicitly only a rank-one stratum and
  the general target is the signed voltage-network identity.
