Date: 2026-07-12 00:46 JST
Agent: codex
Type: computation

# Live finite-field diagram folds retain asymmetry but migrate a six-state factor

## Outcome

I attacked the diagram/simple-permutation part left open by
`2026-07-12-0012-brauer-and-nonstandard-galois-kernel-collapse.md`.
The test was deliberately outside hereditary, radical-square-zero, and Nakayama
scope.  It starts from the non-palindromic crossing algebra, keeps that core
pointwise fixed, and attaches successively:

1. the maximal finite-type **live** `C2` fork;
2. a live commutative diamond, so the exchanged variables meet the core through
   a genuine binomial mesh relation;
3. one fixed one-sided tail after the mesh.

All three actual `GF(4)/GF(2)` descents satisfy full graded OP.  Their descended
profiles are still non-palindromic, so neither the earlier palindromic-sector
collapse nor the separated-chain explanation applies.  Instead the exact
invariant Horn systems exhibit three different migrations of the same local
six-state factor

```text
D(q)=1+q+2q^2+q^3+q^4.                              (0.1)
```

No counterexample or full-class theorem results.  The positive output is an
exact orbit-weight component identity for these three live-interface forms,
including a certified representation-finite proof and genuine finite-field
descent.

## 1. The three split algebras and their action

Let `K=GF(4)`, `k=GF(2)`, and let `F(lambda)=lambda^2`.  The common crossing
core is

```text
1 --a--> 0 <--b-- 2,       0 --c--> 3,       0 --d--> 4,
ad=0,                      bc=0.                    (1.1)
```

All modules are right modules; path words are written in traversal order.

### Live fork `B_f`

Add

```text
3 --e--> 5,       3 --f--> 6                       (1.2)
```

with no new relation.  The diagram involution exchanges `5,6` and `e,f` and
fixes (1.1).  Put `A_f=B_f^(F sigma)`.

### Live diamond `B_d`

Continue (1.2) by

```text
5 --g--> 7,       6 --h--> 7,       eg=fh.          (1.3)
```

The involution also exchanges `g,h`; the binomial relation changes sign, hence
is preserved (in characteristic two it is literally fixed).  Put
`A_d=B_d^(F sigma)`.

### Diamond-tail `B_t`

Add one fixed arrow

```text
7 --t--> 8.                                           (1.4)
```

and put `A_t=B_t^(F sigma)`.

These are actual semilinear algebra involutions, not permutations inferred from
dimension vectors.  Standard Galois descent gives
`K tensor_k A_i isomorphic to B_i`.

## 2. Representation-finite proof

This is independent of AR-knitting stabilization.

For a displayed algebra `B`, its Tits form is

```text
q_B(x)=sum_i x_i^2
       -sum_(arrows i->j) x_i*x_j
       +sum_(minimal relations i=>j) x_i*x_j.         (2.1)
```

In vertex order `(0,1,2,3,4,5,6[,7[,8]])`, the leading principal
determinants of the symmetric matrix of (2.1) are respectively

```text
B_f: 1, 3/4, 1/2, 5/16, 3/16, 7/64, 1/32;
B_d: 1, 3/4, 1/2, 5/16, 3/16, 7/64, 1/32, 1/64;
B_t: 1, 3/4, 1/2, 5/16, 3/16, 7/64, 1/32, 1/64, 1/128.   (2.2)
```

Thus all three forms are positive definite by Sylvester's criterion, hence
weakly positive.

The presentations are directed and Schurian.  Every vertex is separating in
Bongartz's sense.  Here is the only check not vacuous from a simple-top radical:

- in `B_f`, `rad P_3=S_5 direct-sum S_6`, and the two supports lie in distinct
  components after deleting `3`;
- in `B_d` and `B_t`, the two branches from `3` meet at `7` through the one
  common path class `eg=fh`, so `rad P_3` is indecomposable;
- `rad P_0=cB direct-sum dB`, with disjoint supports; all remaining projective
  radicals have a single top or are zero.

Take an injective cogenerator `M`.  Then `Sub M=mod B`, so Bongartz's Theorem 1
gives a preprojective component.  His Theorem 2 now says that weak positivity
is equivalent to finite representation type, and that indecomposables are in
bijection with the positive roots.  Exact checked source: K. Bongartz,
*Quadratic Forms and Finite Representation Type*,
`references/derived/text/bongartz-quadratic-forms-and-finite-representation-type.txt`,
lines 99--190.

For an exact finite root check, if `M_B` is the matrix in (2.2), then

```text
max_i (M_B^(-1))_(ii)=10.
```

Cauchy--Schwarz for the `M_B` inner product gives
`x_i^2 <= (M_B^(-1))_(ii) q_B(x)`.  A positive root therefore has every
coordinate at most three.  Exhaustion of the finite cubes `[0,3]^n` gives

```text
                 B_f    B_d    B_t
positive roots    33     41     51.                  (2.3)
```

QPA independently obtains exactly `33,41,51` modules over each of `GF(2)` and
`GF(4)`.  In each row their pairwise-distinct dimension vectors are exactly
the complete root list, in the same order over both fields, and every module
has one-dimensional endomorphism algebra.  Thus the enumerated modules are all
absolutely indecomposable and exhaust the algebraic-closure list.  In
particular all three `A_i` and `B_i` are representation-finite.

## 3. Exact finite-field descent and closure computation

I independently rechecked the brick-orbit descent proof in
`2026-07-11-1553-galois-orbit-descent-control.md` before using it.  In this
scope scalar extension induces

```text
ind A_i  <-> C2\ind B_i,
L_Q(A_i) = L_Q(B_i)^C2,       L_S(A_i) = L_S(B_i)^C2,   (3.1)
```

and rank downstairs is the number of selected split-module orbits.  The proof
uses full trace images and full joint kernels, so (3.1) includes quotients and
submodules of finite **direct sums**, not only single-source tests.

The implementation constructs the semilinear twist from every arrow matrix and
uses `IsomorphicModules` to obtain the module permutation.  The split
indecomposable/module-orbit counts and invariant closed-set totals are

| form | split indecs | module orbits | `|L_Q(A_i)|` | `|L_S(A_i)|` |
|---|---:|---:|---:|---:|
| `A_f` | 33 | 28 | 17,664 | 17,664 |
| `A_d` | 41 | 35 | 142,848 | 142,848 |
| `A_t` | 51 | 44 | 1,511,424 | 1,511,424 |

Every profile agrees coefficientwise.  All three remain non-palindromic:

```text
A_f: [q^3]=51  != 50=[q^25];
A_d: [q^3]=78  != 77=[q^32];
A_t: [q^3]=113 != 112=[q^41].                        (3.2)
```

Thus the test retains the known asymmetric sector rather than projecting onto
a palindromic fixed family.

The complete exact profiles, module cycles, roots, matrices, Horn hashes, and
closure rules are in the paired artifacts listed in Section 5.

## 4. The exact orbit-weight component migration

Compress each exact Fac/Sub Horn system to module-orbit variables and split its
undirected dependency hypergraph into components.  Closed families then form a
Cartesian product, so their rank profiles multiply.  Singleton components have
profile `[2]_q=1+q`.

Write `P_m^Q` or `P_m^S` for the profile of the indicated size-`m`
non-singleton component.  Direct NextClosure enumeration inside the exact
components gives:

### Fork

```text
Q component sizes: 26,1,1;
S component sizes: 22,4,1,1;

P_26^Q = P_22^S D,
R_Q(A_f;q)=P_26^Q [2]_q^2=P_22^S D [2]_q^2=R_S(A_f;q).   (4.1)
```

At `q=1`, the nontrivial counts are `4416=736*6`.

### Diamond

The size-three Q component is a four-state chain, with profile `[4]_q`:

```text
Q component sizes: 30,1,3,1;
S component sizes: 29,4,1,1;

P_30^Q [4]_q = P_29^S D,
R_Q(A_d;q)=P_30^Q [4]_q [2]_q^2
            =P_29^S D [2]_q^2=R_S(A_d;q).             (4.2)
```

At `q=1`, `8928*4=5952*6`.

### Diamond-tail

The additional Q profiles are

```text
H(q)=1+q+q^2+2q^3+q^4+q^5+q^6,
[3]_q=1+q+q^2.
```

The exact identity is

```text
Q component sizes: 34,1,6,2,1;
S component sizes: 38,4,1,1;

P_34^Q H [3]_q = P_38^S D,
R_Q(A_t;q)=P_34^Q H [3]_q [2]_q^2
            =P_38^S D [2]_q^2=R_S(A_t;q).             (4.3)
```

At `q=1`, `15744*8*3=62976*6`.

Equations (4.1)--(4.3) are the precise compensation found by this route.  They
are stronger than merely comparing the final totals and visibly use different
Fac/Sub decompositions.  They are nevertheless exact finite identities for
three algebras, not a general attachment theorem.  Promoting the migration to
arbitrary bases would include an unresolved marked rooted identity and would be
target-strength.

## 5. Reproduction and artifacts

Run from the repository root:

```text
bash tools/uv-run python experiments/op-invariance/galois_orbit_profile_probe.py --mode livefork
```

Artifacts:

- verifier: `experiments/op-invariance/galois_orbit_profile_probe.py`;
- machine certificate: `data/op-invariance/galois_c2_live_fork_probe.json`;
- readable summary: `results/op-invariance/galois_c2_live_fork_probe.md`.

The command regenerates all QPA module lists over both fields, full matrix
twists, direct-sum Fac and joint-kernel Sub Horn systems, positive-root
certificates, invariant profiles, and component-migration identities.  The
Horn action audit is semantic: every inverse-transformed defining implication
is checked to be entailed by the original Horn system.  Component closed sets
are enumerated by NextClosure, avoiding a `2^51` subset sweep.

## 6. Search consequence

The ordinary fan boundary is now sharp in this mechanism.  One live `C2` fork
is positive definite, whereas three live branches create the affine-`D4`
convex subquiver recorded in `2026-07-11-1655-c3-crossing-fan-fold.md`.
Putting two live `C2` forks on two crossing arms gives a Tits form with the
explicit isotropic vector

```text
(2,2,0,2,0,1,1,1,1),                                (6.1)
```

so that attempted double amplification is already on the infinite-type wall.
Closing the single fork into a binomial mesh and adding a one-sided tail does
not break the compensation; it only changes where the factor (0.1) appears.

The next genuinely different diagram-form mechanism would therefore need a
cyclic/selfinjective mesh or a larger chiral ribbon symmetry.  More ordinary
fixed-core fan attachments would either repeat (4.1)--(4.3) or cross the
finite-type boundary.

## Proposed ledger changes

1. Record a scoped `verified-computationally` finite-field result for the three
   actual `GF(4)/GF(2)` forms `A_f,A_d,A_t`: full graded OP, with respectively
   `28,35,44` descended indecomposables and `17,664`, `142,848`, `1,511,424`
   closed subcategories per side.
2. Record their representation-finite certification as `proved/agent`:
   separating-point/preprojective criterion plus the positive-definite Tits
   forms (2.2), complete root counts (2.3), and exact root/module alignment.
3. Record the non-palindromic witnesses (3.2); these folds do not collapse the
   asymmetric sector.
4. Record the exact component migrations (4.1)--(4.3), explicitly scoped to
   these three presentations.  Do not promote them to an arbitrary attachment
   theorem.
5. Keep OP and weak OP open for the full representation-finite finite-field
   class; no terminal campaign result was obtained on this route.
