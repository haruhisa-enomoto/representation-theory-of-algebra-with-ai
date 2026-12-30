# Positive magnitude excess: vertex supports and quantitative stability

Date: 2026-09-12T18:14:32+09:00
Agent: Codex (GPT-6)

## Scope and status

The owner authorized mathematical exploration beyond the conjecture, inside
this thread. The frozen research proof F1 and the paper are unchanged. No
subagent was launched. The results below concern basic finite-dimensional
representation-finite algebras over an algebraically closed field, with
finite-dimensional right modules, unless a computation's field is specified.
Write sigma(A)=chi(mod A)-n(A), and put sigma(0)=0.

The support coefficient formulas and the directed deletion bound below are
`proved/agent`. The positivity statement for all representation-finite
algebras, the exact Dynkin-monomial formula, and the quadratic bound on the
number of nonthin indecomposables are `open` conjectures. Computations are
`verified-computationally` only over the fields and families recorded below.
These are new developments in this thread. No exhaustive literature novelty
claim or independent audit is made.

## 1. The excess of every vertex quotient

Fix a complete set of primitive idempotents indexed by a finite set V. For
S subset V, define

```
A_S = A / A(sum_{v notin S} e_v)A,
f_A(S) = sigma(A_S),
mu_A(T) = sum_{S subset T} (-1)^(|T|-|S|) f_A(S).
```

These are vertex quotients, not the corners e_S A e_S. Inflation identifies
mod A_S with the A-modules whose support is contained in S. Quotienting twice
agrees with taking the smaller support directly. Boolean Möbius inversion gives

```
f_A(S) = sum_{T subset S} mu_A(T).
```

Thus the multiaffine polynomial

```
P_A(z) = sum_{T subset V} mu_A(T) product_{v in T} z_v
```

records the excess of every vertex quotient: P_A(1_S)=f_A(S), and
P_A(1,...,1)=sigma(A). Its coefficients are integers, but their signs are
not automatic from nonnegativity of f_A.

If A_T is disconnected, then mu_A(T)=0. Indeed, its quotient excess is
additive on the nonempty component vertex sets. In the alternating sum for
T, each component contribution is multiplied by the zero alternating sum
over the vertices in another component. Also mu_A(empty)=0, and coefficients
at singletons vanish by the magnitude-one formula for representation-finite
local algebras [BHK, cor:Local, source lines 818–823]. Opposite algebras have
the same support coefficients, because their Hom matrices are transposes.

## 2. An explicit positive formula for hereditary Dynkin algebras

**Theorem (`proved/agent`).** Let A=kQ for any orientation of a disjoint union
of simply laced Dynkin diagrams. Then mu_A(T) depends only on the induced
unoriented diagram Q[T]. It is zero unless Q[T] is connected of type D or E,
and in the remaining cases it is

| Diagram Q[T] | mu_A(T) |
| --- | ---: |
| D_j, j>=4 | 1 |
| E_6 | 2 |
| E_7 | 4 |
| E_8 | 10 |

*Proof.* BHK's hereditary formula gives excess zero on A_j, j-3 on D_j,
and 5,10,21 on E_6,E_7,E_8, respectively. Define w on connected diagrams by
the table, and by zero on type A. We check that each Dynkin tree has excess
equal to the sum of w(Q[U]) over its connected induced vertex subsets U.
For D_j there is exactly one induced D_i for each 4<=i<=j, giving j-3.
For E_6, the induced D diagrams contribute 1+2=3, and its own weight gives
3+2=5. For E_7 the D contributions total 4, and the unique E_6 and E_7
contribute 2+4, giving 10. For E_8 the D contributions total 5, and its
unique E_6,E_7,E_8 contribute 2+4+10, giving 21. Type A contributes zero.
Every induced subgraph is a disjoint union of these diagrams, so the same
identity holds on every vertex subset. Uniqueness of Möbius inversion proves
the table. This is a refinement of the known Coxeter-number formula, not a
new proof of that formula.

For example, P_(kD4)=z_1 z_2 z_3 z_4. For D_j, excess counts the nested
induced D_4,...,D_j subdiagrams. For E_6 it counts three D subdiagrams and
adds weight two on the full diagram.

## 3. Node splitting and radical-square-zero algebras

A node is a vertex through which every product of two composable arrows is
zero, allowing sources and sinks. Let B be obtained from A by splitting
one or several nodes into an incoming sink and an outgoing source, and let
p:ob B -> V identify the split copies with the original vertices.

**Proposition (`proved/agent`).**

```
mu_A(T) = sum_{U subset ob B, p(U)=T} mu_B(U).
```

In particular, coefficient nonnegativity for B implies it for A.

*Proof.* Node splitting preserves sigma by the
[September 5 node-splitting theorem](2026-09-05-091058-node-splitting-magnitude-surplus.md).
It commutes with vertex quotienting when both split copies of a retained
node are retained and both copies of a deleted node are deleted. A retained
node can become a source or sink, which is allowed by that theorem. Hence
f_A(S)=f_B(p^(-1)(S)). Substitute the support expansion for f_B and group
its terms by p(U); Möbius inversion gives the asserted formula.

If rad(A)^2=0, splitting every vertex gives the path algebra of the separated
quiver. Representation finiteness makes its components Dynkin [BHK,
cor:radsq0, source lines 1002–1033]. Combining the proposition and the table:

**Corollary (`proved/agent`).** Every representation-finite radical-square-zero
algebra has nonnegative support coefficients. Explicitly, mu_A(T) is the sum
of weights 1,2,4,10 of the connected induced D_j,E_6,E_7,E_8 subdiagrams of
its separated quiver whose image under i^+,i^- -> i is exactly T.
The same conclusion holds for every algebra that becomes hereditary Dynkin
after finitely many node splittings.

## 4. A global contribution of arbitrarily large size

The [separate family proof](2026-09-12-181432-global-excess-nonstandard-family.md) shows that the characteristic-two
opposite of Dugas's nonstandard cycle-with-loop representative A_m, m>=2,
satisfies (relabeling its vertices as 1,...,m)

```
sigma(A_m)=2(m-1),
sigma((A_m)_S)=0 for every proper S subset {1,...,m}.
```

Consequently P_(A_m)=2(m-1) z_1 ... z_m. Every proper vertex quotient is
special biserial (in fact a string algebra after an explicit arrow change).
The entire positive excess can therefore require all m vertices. There is
no uniform bound on the size of a smallest vertex support with positive
excess, even when every proper vertex quotient has excess zero.

Deleting any one vertex in this family reaches special biseriality, while
sigma tends to infinity. Thus excess cannot be bounded above by a function
of the minimum number of vertex deletions needed to reach special biseriality.

## 5. A deletion bound for directed algebras

Call a module thin if each of its vertex dimensions is at most one.

**Theorem (`proved/agent`).** If A is representation-directed and sigma(A)=s,
there is a set D of at most s vertices such that every indecomposable module
over A_(V\D) is thin. In particular that quotient is special biserial.
Moreover, any family of nonthin indecomposable A-modules with pairwise
disjoint supports has size at most s.

*Proof of the deletion bound.* If a nonthin indecomposable X exists, choose
a vertex v with dim X_v>=2. The directed deletion theorem of F1 says that
sigma(A)>=sigma(A/Ae_vA), and equality would force dim X_v=1. Thus this
integer decreases by at least one. The quotient is still representation-directed
and representation-finite. Repeat while a nonthin indecomposable exists.
The excess is a nonnegative integer at every step, so the process takes at
most s steps. If it reaches zero, the equality assertion in the directed
proof ensures thinness, so it cannot require a further step. An algebra
all of whose indecomposables are thin is biserial by the imported
Pogorzały–Skowroński criterion and special biserial in finite type.

*Proof of the packing bound.* Choose one vertex of dimension at least two
in each module of the given family. Delete these vertices one at a time.
Disjointness of supports ensures that each later module survives, with its
indecomposability and dimension vector, until its chosen deletion. Every
step therefore decreases the excess by at least one. Nonnegativity of the
final excess gives the bound.

Both constants are sharp on direct products of copies of kD_4: each component
has excess one, is not special biserial, and contains a nonthin indecomposable.
For the orientation with three arrows out of the central vertex, that module
has dimension two at the center and one on the leaves, with arrow matrices
(1,0)^T, (0,1)^T, (1,1)^T. Its endomorphisms are scalar. Every D_4 component
requires at least one deleted vertex.

## 6. What excess one already forces

Let A be directed with sigma(A)=1, and let v be a vertex at which some
indecomposable has dimension at least two. Then sigma(A/Ae_vA)=0. It follows
that **every nonthin indecomposable has v in its support**. Thus all nonthin
indecomposables contain the entire set of vertices at which a dimension
at least two occurs in any indecomposable.

There is a further restriction on the poset T_v in Claim 3's realization of
(mod A)/[mod A/Ae_vA]. The directed identity gives

```
1 = Delta_v = epsilon(T_v)+(c_v-r_v),
epsilon(T_v)=1, c_v=r_v.
```

Here epsilon is positive because the quotient category has a nonthin object.
The poset T_v has **exactly one three-element antichain**.

To prove the last assertion, use Claim 3's identity epsilon=sum(delta_i-1)
along every saturated chain of upward-closed supports. Each element added
as the middle of a three-element antichain in the addition order contributes
at least one, by the irreducibility criterion of the linked September 10 note.
Any poset with two distinct three-element antichains has a linear extension
in which their middle elements differ. For disjoint antichains this is
immediate. Otherwise choose a common element t. Its incomparable elements
form a subposet I. The two antichains give distinct unordered pairs in I.
Fix an extension of I. Put t before all of I, or after all of I, placing
all elements below t first and all elements above t last in both cases.
Both orders extend the poset: an element incomparable with t cannot lie
below a predecessor of t or above a successor of t. If the two pair minima
coincide, their maxima differ; otherwise the minima already differ. Thus one
of these two orders gives distinct antichain middle elements. Apply the same
argument to the opposite poset for the upward-closed addition convention.
Two such contributions contradict epsilon=1. Finally T_v must have width
at least three, since width at most two makes every T_v-space thin.

This does not yet prove uniqueness of the nonthin indecomposable. Turning
this poset restriction into that conclusion is a concrete remaining question.

## 7. Conjectures suggested by the computations

**Support positivity (open).** For every representation-finite A as above,
mu_A(T)>=0 for every T. This implies every higher mixed difference of f_A
is nonnegative. In particular,

```
f_A(S union T)+f_A(S intersection T) >= f_A(S)+f_A(T).
```

It also implies monotonicity under vertex deletion, by the one-element mixed
difference. It is stronger than that monotonicity. This is not Claim 114's
comparison with the corner eAe; no implication to that recollement conjecture
is claimed here.

If support positivity holds and sigma(A)=s, there are at most s subsets with
positive coefficient. Choosing one vertex from each of them kills all excess.
For s=1 there would be a unique set C with f_A(S)=1 exactly when C subset S:
a unique smallest vertex quotient with positive excess.

**Exact formula for Dynkin monomial quotients (open).** If A=kQ/I, Q is
Dynkin, and I is monomial, then mu_A(T) equals the hereditary weight in
Section 2 when Q[T] is connected and no minimal relation is wholly contained
in T; it is zero otherwise. This matches every case in the 848-algebra tree
stratum. It predicts exactly which contributions relations remove, not only
their nonnegativity. No proof for arbitrary Dynkin monomial quotients is
claimed.

**Quadratic bound on nonthin indecomposables (open).** If A is directed and
sigma(A)=s, then

```
#{X in ind A : X is not thin} <= s(s+1)/2.
```

It holds in all 1,635 directed algebras of the durable computation. In the
202 excess-one cases, the nonthin count is exactly one. The bound would be
sharp for every nonnegative s: take hereditary D_(s+3) for s>=1. Its excess
is s, and its number of nonthin indecomposables is (s+1)s/2. Indeed D_n has
n(n-1) positive roots. Its thin roots correspond to connected subtrees; with
arms 1,1,n-3 their number is 4(n-2)+2+(n-3)(n-2)/2. Subtracting gives
(n-2)(n-3)/2. For s=0 use type A. This sharp family makes the proposed bound
more specific than an unspecified finiteness assertion. The proof of Section 6
is a first restriction toward the case s=1; it is not its resolution.

## 8. Evidence and reproducibility

[The computation record](../../../results/magnitude-module-categories/support-excess.md)
gives commands and exact scopes. QPA performs all algebra, module, Hom,
and almost split computations. SymPy inverts the rational Hom matrices.
Every selected knitting run exhausts without a cap; H times the mesh matrix
is checked to be the identity, every quotient magnitude is required to be
integral, and every support function is reconstructed from its coefficients.
The directed strata also have acyclic AR quivers. These computational
statements are over GF(5), with a separate six-algebra check over GF(2).
They are not universal or characteristic-independent proofs.

Theorem inputs were read at these exact sources:

- Børve–Horiatakis–Kalck, *Magnitude of module categories*, arXiv:2607.07555v1,
  `references/items/arxiv/2607.07555v1/source/magnitude.tex`: hereditary formula
  `thm:Dynkin`, lines 950–971; local formula, lines 818–823; separated-quiver
  formula `cor:radsq0`, lines 1002–1033; self-injective formula, lines 1124–1142.
- The node-splitting comparison is the proved/agent September 5 note linked
  in Section 3; no claim of literature novelty is made for that comparison.
- Directed deletion, its equality assertion, and the poset realization are
  F1 Sections 4–8 and Claims 3,9,10. The chain-depth irreducibility criterion is
  [the September 10 note](2026-09-10-093756-intrinsic-term-and-thin-support-inclusions.md).
- The family identification and its proper-quotient proof are in the
  separate note linked in Section 4, with Dugas's versioned source locators.

## Canonical implications

Add support coefficients and their established positive cases, the directed
stability/packing theorem, and the universal positivity conjecture to the
catalog. Preserve the quadratic and exact monomial predictions here as further
questions. Strengthen the old finite nonstandard surplus record using the
separate family proof. Correct Claim 114's inherited attribution: F1 proves
primitive deletion for directed and standard algebras, not directly for an
arbitrary nonstandard presentation. The family proof verifies that primitive
case for the displayed A_m, but does not prove it for all nonstandard algebras.
