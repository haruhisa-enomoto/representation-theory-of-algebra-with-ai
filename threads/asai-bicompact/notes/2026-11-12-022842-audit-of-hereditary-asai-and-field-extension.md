# Audit of hereditary Asai and field extension

Date: 2026-11-12T02:28:42+09:00
Agent: OpenAI Codex, hereditary-audit session
Status: arbitrary-field hereditary proof fails; corrected separable case and
endpoint repair proved/agent; not owner-checked

This is the owner-requested audit of the recent hereditary result, including
the scalar-extension input and the adjacent conclusions depending on it. The
audited package is Codex session 01a1c5c1's
[November 12 note](2026-11-12-022017-semistable-endpoints-and-hereditary-over-arbitrary-fields.md),
committed in `bccd54a18`. Its original proof is preserved unchanged.

## Verdict

The claimed proof for hereditary algebras over **every** field fails. Its first
step, that a hereditary algebra remains hereditary after algebraic scalar
extension, is false over imperfect fields. This is a counterexample to a proof
step, not to Asai's conjecture. The arbitrary-field hereditary question remains
open in the repository.

The argument does prove Asai for hereditary A with A/rad A separable over the
base field, in particular over every perfect field. The earlier bicompact
scalar-extension theorem passes this audit without a separability assumption.
The adjoining semistable endpoint theorem also survives, after the proof
repairs below. The blanket extensions to radical-square-zero,
piecewise-hereditary and tame algebras require additional hypotheses and are
withdrawn in their stated unrestricted form.

We use finite-dimensional right modules, except when explicitly discussing
projective resolutions. For a module M, T(M) is its closure under finite sums,
quotients and extensions. Dually F(N) is the submodule-and-extension closure
of N. A torsion pair (T,F) is bicompact when T=T(M), F=F(N) for finite M,N.

## 1. The hereditary step is false

The audited note, line 170, asserts that A hereditary implies A_Kbar hereditary.
Let

```text
K = F_3(t),       A = K[u]/(u^3-t),       L = Kbar.
```

The polynomial u^3-t is irreducible: a root in K would have t-adic valuation
1/3, and a reducible cubic has a linear factor. Thus A is a field, so it is a
three-dimensional semisimple, hence hereditary, K-algebra. Choose a in L with
a^3=t. Then

```text
A_L = L[u]/(u^3-t) = L[epsilon]/(epsilon^3),   epsilon=u-a.
```

This algebra B is not hereditary. Its simple module S=B/(epsilon) has the
infinite projective resolution with alternating maps multiplication by epsilon
and epsilon^2:

```text
... -> B --epsilon--> B --epsilon^2--> B --epsilon--> B -> S -> 0.
```

Exactness follows from ann(epsilon)=(epsilon^2) and
ann(epsilon^2)=(epsilon). Applying Hom_B(-,S) gives zero differentials and
Ext_B^n(S,S)=L for every n>=0. In particular its global dimension is infinite.
Also (rad B)^2=(epsilon^2) is nonzero, although rad A=0.

If global dimension exactly one is desired, replace A by its product with the
path algebra of 1->2 over K; the same obstruction remains in the first factor.
The field A itself has only the zero and whole torsion classes, so it satisfies
Asai. No counterexample to the conjecture is claimed.

The same example invalidates the note's assertion that radical-square-zero
algebras are closed under arbitrary algebraic scalar extension. It also
invalidates closure of piecewise-hereditary algebras: A is hereditary, while B
cannot be derived equivalent to a hereditary abelian category. In the bounded
derived category of such a category, Hom(X,X[n]) vanishes for sufficiently
large n for each fixed bounded X, contrary to the displayed self-Ext groups.

## 2. Bicompact scalar extension passes

I checked the complete proof in
[the September 5 scalar-extension note](../../brick-semibrick-bicompact/notes/2026-09-05-090643-algebraic-scalar-extension-asai.md).
Its key distinctions are correct:

- For finite E/K, the A-torsion radical of Res X is invariant under E, so
  the restriction-defined classes T^E,F^E form an A_E-torsion pair.
- Induction and its surjective counit identify T^E with T(M_E).
- Coinduction and its injective unit identify F^E with F(N_E). For any
  finite field extension E/K, a nonzero K-linear functional lambda on E
  gives the nondegenerate pairing lambda(ab), so induction and coinduction
  are isomorphic even for inseparable E/K. No separable trace is used.
- A finite-dimensional module and its finite matrices descend from any
  algebraic extension L/K to a finite intermediate E. This proves the
  bicompact assertion over L without restricting infinite-dimensional
  K-vector spaces into mod A.
- If T_L=Fac P, descend P to P_0 over finite E. Membership implies
  Q=Res P_0 lies in T. For X in T, the evaluation map from copies of P_0
  to X_E is surjective after extension to L, hence already over E.
  Restriction and projection X^[E:K]->X give T=Fac Q. The forward
  implication follows by induction of generators.

Thus Asai for A_L implies Asai for A for every algebraic L/K. This does not
say that a particular class of algebras is preserved by L/K. Confusing these
two assertions caused the hereditary error.

## 3. Correct positive hereditary scope

**Proposition.** If A is hereditary and A/rad A is a separable K-algebra,
then every bicompact torsion class of mod A is functorially finite.

Proof. Put J=rad A and L=Kbar. The ideal J_L is nilpotent and
A_L/J_L=(A/J)_L is semisimple by separability. Thus rad(A_L)=J_L.
Since A is hereditary, A/J has a projective resolution of length at most one.
Scalar extension gives such a resolution of (A/J)_L. Every simple A_L-module
is a direct summand of the semisimple regular module (A/J)_L, so every simple
has projective dimension at most one. By induction on composition length,
A_L is hereditary. Apply Asai's algebraically closed hereditary theorem and
the scalar-extension result of Section 2. This proves the proposition.

Over a perfect field, every finite-dimensional semisimple algebra is
separable, so the proposition includes all hereditary algebras over perfect
fields, including every characteristic-zero field. It also includes split
hereditary algebras over arbitrary fields. The proof neither assumes nor proves
that all hereditary algebras over imperfect fields have separable semisimple
quotient.

## 4. The semistable endpoints admit a corrected proof

This neighboring result is mathematically distinct from the hereditary claim.
It does not require hereditary scalar-extension invariance.

For theta=[P_0]-[P_1] in K_0(proj A), define
theta(X)=dim_K Hom_A(P_0,X)-dim_K Hom_A(P_1,X), and let theta_E be its
scalar extension. The torsion classes T_theta and Tbar_theta require,
respectively, positive weight on every nonzero quotient and nonnegative weight
on every quotient. Their orthogonals Fbar_theta and F_theta require,
respectively, nonpositive weight on every submodule and negative weight on
every nonzero submodule.

There are two local defects in the original proof. At lines 103--105,
membership in F(N) is incorrectly treated as an embedding into a finite sum
of N. Only a filtration by such submodules is available. For example,
F(S)=mod K[x]/(x^2) for its unique simple S, but the regular module cannot
embed in S^r. At lines 131--133, the inequality needed for F_theta is
strictly negative, not merely nonpositive. The passage to an infinite
algebraic extension and descent of functorial finiteness also need details.
Here is a proof covering these points without using the common-orthogonal
criterion for infinite modules.

For finite E/K and X in mod A_E, adjunction gives

```text
theta(Res X) = [E:K] theta_E(X).
```

Form the restriction-defined torsion pair T^E,F^E for either semistable pair
over K, as in Section 2. Restricting each A_E-quotient shows T^E is contained
in the corresponding semistable torsion class over E. Restricting each
A_E-submodule shows F^E is contained in its semistable torsion-free class.
The strict inequalities remain strict for nonzero modules. Since both pairs
are torsion pairs, these two inclusions force equality of both halves.

Consequently, for every finite E/K, X belongs to any of the four semistable
classes over E if and only if Res X belongs to its counterpart over K.
For a finite A-module Y, Res(Y_E)=Y^[E:K], so Y_E belongs to a class if and
only if Y does.

These assertions extend to algebraic L/K by finite descent. Indeed, every
finite module over L descends to finite E/K. Every submodule or quotient of
an extended module also descends, after enlarging E finitely to include its
defining matrices. The finite-extension assertion then tests all required
inequalities. Reflection can alternatively be seen by extending any submodule
or quotient violating an inequality. The analogous statements apply with any
finite intermediate E in place of K.

If Fbar_theta=F(N) over K, its extension over finite E equals F(N_E):
coinduction of a filtration by submodules of sums of N gives a filtration
by submodules of sums of N_E, and the coinduction unit is injective.
This is the filtration argument from Section 2, not an assertion that
F(N)=Sub N. Finite descent then gives Fbar_theta_L=F(N_L). Dually,
Tbar_theta=T(M) implies Tbar_theta_L=T(M_L). Hence the respective
cocompactness and compactness hypotheses survive extension to Kbar.

Asai's algebraically closed endpoint theorem now makes the corresponding
torsion class over L=Kbar functorially finite. Write it as Fac P and descend
P to P_0 over finite E/K. The semistable membership equivalences just proved
imply Res P_0 belongs to the original torsion class. The evaluation-map
descent from Section 2 shows that this class is Fac(Res P_0), hence
functorially finite. This descent works for either semistable torsion pair;
it does not presuppose bicompactness over K.

Conversely, functorially finite torsion classes are bicompact. Thus, for
integral theta over every field, T_theta is cocompact exactly when it is
functorially finite, and Tbar_theta is compact exactly when it is functorially
finite. The corrected endpoint theorem is proved/agent, not owner-checked.

## 5. Source check and class-extension scope

The local source checked is Sota Asai, *Bicompact torsion classes and conjectures
on brick infinite algebras*, [arXiv:2604.04505v2](https://arxiv.org/abs/2604.04505v2),
`references/items/arxiv/2604.04505v2/source/bicompact_tors4_arXiv2.tex`:

- lines 648--669: the weight and the four semistable classes;
- lines 732--755: `Thm_sst_bicpt`, conditions (a)--(g) over any field;
- lines 877--943: the algebraically closed endpoint argument, with the
  lattice-point restriction stated in the surrounding text;
- lines 1160--1205: `Prop_dis_irr_comp`, `Thm_hered`, and the explicit
  question about extending the hereditary theorem to arbitrary fields.

The new note correctly identifies the hereditary question in the source;
it does not answer that question at full scope. This audit does not claim
an exhaustive survey of subsequent literature or novelty for the repaired
positive statements.

The abstract class-extension implication in Corollary 3 is valid when its
closure hypothesis is actually satisfied; it is already a consequence of
the earlier scalar-extension theorem. The advertised list does not verify
that hypothesis:

- Gentle algebras given by their usual split quiver presentations and the
  geometrically irreducible class as defined in Claim 4 keep their existing
  arbitrary-field conclusions.
- For radical-square-zero and piecewise-hereditary algebras, the universal
  closure assertions fail by Section 1. Their algebraically closed theorems
  and descent to algebras whose closures satisfy those hypotheses remain.
- The phrase "tame algebras because the algebraic closure is tame" assumes
  what must be checked. Without an explicit geometric definition or a
  separate base-change theorem, it does not prove a claim about every
  arbitrary-field notion of tameness. The safe retained statement is Asai
  for A whenever A_Kbar is tame, using the existing agent theorem there.

No new audit of the older algebraically closed tame or piecewise-hereditary
proofs is claimed here.

## Canonical implications

- Claim 5 gains an independent agent-audit record, with its full
  inseparable scope unchanged.
- Claim 34 retains its arbitrary-field integral-weight statement, with
  Section 4 replacing the defective proof passages and removing its
  dependence on Claim 27.
- Claim 35 becomes the open arbitrary-field hereditary frontier. The
  positive case with separable semisimple quotient is recorded under Claim 4(b),
  whose geometric hypothesis it satisfies. The bundled unsupported
  arbitrary-field class extensions are withdrawn.
- The ledger, active route map and brick overview no longer describe the
  hereditary question as settled over every field. No owner direction or
  campaign status is changed.

This audit uses mathematical proofs, not computational certificates. No
`data/` files were produced.
