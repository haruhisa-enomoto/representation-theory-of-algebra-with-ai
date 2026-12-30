Date: 2026-09-08T00:47:59+09:00
Agent: Codex; bounded independent audit by /root/audit_two_object_return
Status: proved/agent for the stated local results; global two-sided normalization is open

# Internal gauge freedom in two-sided cyclic normalization

## 1. The established one-sided result

Let A0=kP be the categorical companion in characteristic two, fix a
residual character chi, and let R be its full diagonal algebra.
Let B_chi be the direct product of its primitive-character cyclic
return corners and the diagonal rings at the remaining objects.
The earlier [one-sided proof](2026-09-07-220443-relative-cocycles-and-left-cyclic-corner-actions.md)
has now passed a bounded independent correctness audit. Every
ordinary weight-chi Hochschild two-class has a representative mu with

```text
mu(b,a)=0 for b in B_chi and a in A0,
mu(r,a)=mu(a,r)=0 for r in R.                         (1)
```

It retains the internal cyclic path products and is left B_chi-linear.
The proof uses the established endpoint normalization, one-sided
uniserial Hom spaces, and the scalar equations on the single cycle
of each return corner. On an available cycle its exponent sum is
one; its normalized full-cycle action detects and kills the sum
of the remaining coefficients. Otherwise the available edges form
paths. The auditor checked the active-edge analysis, the exponent
sum, and the preservation of the stated products.

This result had not previously been promoted to the claim catalog.
It does not claim simultaneous vanishing on all two-object corners
as in claim 31, and does not give right B_chi normalization.

The issue in applying the dual argument is that both procedures
change the same spaces A0(S,T) between two cyclic corners. This
note identifies an actual limitation of gauges fixing their internal
bases, and a correction that removes that limitation in the smallest
model. It does not establish the full two-sided theorem.

## 2. Four actions with an undetected cycle sum

Put K=k[q]/(q^2). Let S and T each have two cyclic arrows and
let every cross Hom H_ij, i,j in {0,1}, be K with generator f_ij.
Choose left actions a_i:H_(i+1,j)->H_ij and right actions
b_j:H_ij->H_(i,j+1), with indices modulo two, by the exponents

```text
left exponents:                  right exponents:
              j=0 j=1                          j=0 j=1
i=0            0   1             i=0            1   0
i=1            1   0             i=1            0   1.
```

An exponent p means multiplication by q^p. Every full left and
right cycle acts by q. Both orders around every mixed square have
exponent one, so these are commuting cyclic actions. They define
a bimodule for the two-vertex cyclic Nakayama algebras with paths
of length four zero.

A first-order correction on an exponent-zero edge is
1+epsilon kappa q. An exponent-one edge has no possible next-power
correction, since q^2=0. The four exponent-zero edges form an
undirected cycle. Their corrections still commute: the mixed
composites have correction divisible by q^2 and hence zero.
The same observation preserves the full-cycle actions.

Changing only cross generators by f_ij->f_ij+epsilon u_ij q f_ij
changes each coefficient by the difference of its endpoint u-values.
The signed sum around the four-edge cycle is consequently invariant,
and it is the only obstruction to these four scalar equations.
This proves that fixed-internal cross-Hom gauges alone need not
normalize both sides. The model is an abstract bimodule example;
no representation-finite companion realizing it is asserted.

## 3. An internal automorphism removes that sum

Write a,b for the arrows in S, with local cycles q_0=a b and
q_1=b a. The change

```text
a'=a+epsilon c q_0 a,       b'=b                    (2)
```

is an infinitesimal automorphism of S. Both cycles remain unchanged,
because their correction is epsilon c q_i^2=0. Every relation
of path length four remains zero. Let d denote this derivation
of S, and extend its linear cochain by zero on T and on the
cross bimodule. Its coboundary is zero on both internal algebras
and on all pairs involving diagonal endomorphisms.

On the two actions of a in Section 2 it adds c to the coefficient
of the exponent-zero edge and adds zero to the exponent-one edge.
Thus (2) changes the previously invariant cycle sum arbitrarily.
Choose c to make it zero. The cross-generator changes then kill
all four coefficients, without changing either internal algebra or
its endpoint actions. The model therefore admits full two-sided
normalization once internal automorphisms are allowed.

In a longer cyclic Nakayama corner the analogous arrow change is
still a change of internal path basis, but its local generator becomes

```text
q_S'=q_S+epsilon c_S q_S^2.                           (3)
```

For a normalized bitransit cross Hom between corners S and T,
preserving the equality q_S f=f q_T imposes

```text
(c_S-c_T)q^2 f=0.                                    (4)
```

Hence length-two Homs impose no equality on c_S,c_T, whereas
lengths at least three impose c_S=c_T. These are the existing
endpoint-transport constraints. New cycle-sum equations must be
solved together with them throughout the algebra. Claim 28 solved
the earlier transport equations; it does not automatically solve
this larger system.

The fixed-internal obstruction in Section 2 is therefore not a
counterexample to two-sided normalization. It instead shows why
the available internal automorphisms must be included.

## 4. An elementary infinite family for the associated triangular model

For possible later finite-type exclusions, there is a direct
infinite family for T2(C), where C is the two-vertex cyclic
Nakayama algebra with all paths of length four zero.

Write M(i,l) for its uniserial right module with top vertex i and
length l, and P_i=M(i,4), with vertices numbered modulo two.
Take

```text
X=P_1 direct-sum M(0,2),
Y=P_0 direct-sum M(1,2),
F_lambda = [[t,t^2],[1,lambda t]],       lambda in k*. (5)
```

An entry t^j denotes the admissible homomorphism sending the source
top to layer j of the target; t switches vertex parity. Thus the
four matrix entries in (5) are well-defined. Objects of mod T2(C)
are precisely morphisms of C-modules, with commuting squares as
their homomorphisms.

Each row module has two nonisomorphic indecomposable summands, so
its endomorphism ring modulo its radical is k times k. In the
four cross Hom spaces, the admissible layer bases are respectively

```text
Hom(P_1,P_0):       t,t^3;
Hom(M(0,2),P_0):    t^2;
Hom(P_1,M(1,2)):    1;
Hom(M(0,2),M(1,2)): t.
```

Composition with a radical source or target endomorphism changes
only the t^3 coefficient in the upper-left entry. This follows
directly by adding layer exponents and applying the length-two or
length-four truncation; the off-diagonal maps inside each row have
layers t or t^3. Consequently the four displayed leading
coefficients in (5) transform only by independent scalar changes
on the two source and two target summands. Their cross ratio is
lambda and is invariant under arbitrary isomorphisms.

For an endomorphism of F_lambda, all four coefficients being
nonzero forces those four scalars to agree. The kernel of this
scalar map lies in rad End(X) times rad End(Y), a nilpotent ideal.
It follows that End(F_lambda) is local. Thus all (5) are
indecomposable and pairwise nonisomorphic as lambda varies.
This proves representation-infiniteness in every characteristic.

There is also a transparent graded version. For the line
1->2->3->4->5 with paths of length four zero, take domain
I[2,5] direct-sum I[3,4] and codomain
I[1,4] direct-sum I[2,3]. The two strictly nested intervals
within either row are Hom-orthogonal bricks, and each of the four
cross Hom spaces is one-dimensional. The matrix [[1,1],[1,lambda]]
has endomorphism ring k and invariant cross ratio lambda.

This prototype is not an exclusion theorem for arbitrary companion
corners. Nonzero cycle action alone does not propagate length-two
activity to every intermediate Hom: projection K->k followed by
socle inclusion k->K has composite q. Also, killing reverse cross
Homs may impose extra internal socle relations even when every
same-endpoint reverse return is zero. Any use of (5) needs an
actual quotient, full corner, or checked cleaving argument.

## 5. Audit and current consequence

The fresh-context auditor `/root/audit_two_object_return` independently
checked the one-sided lemma, the four-edge calculation, its repair
by (2), condition (4), and the infinite families. The auditor also
identified the two scope gaps just recorded in the attempted
general triangular-quotient exclusion. The audit did not establish
global two-sided normalization or re-audit all upstream results.

The local arguments above use only the established endpoint and
cyclic-corner theory and the displayed elementary module calculations.
No computation, standardness theorem, or classification catalogue
is an input. A literature search on triangular matrix algebras
suggested looking for the interval family, but its proof here is
explicit and independent of those classification results.

## Canonical implications

The one-sided cyclic-corner normalization is now a checked reusable
input. A potential two-sided proof must allow internal corner
automorphisms and solve their new coefficient equations together
with endpoint transport. The smallest fixed-internal cycle is
removable with that freedom. Compatibility across the full algebra,
universal detector occurrence, and the full characteristic-two
normed-basis theorem remain open.
