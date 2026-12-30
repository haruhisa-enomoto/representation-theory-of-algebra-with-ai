# Finite support quotients and two-sided equality transfer

Date: 2026-09-10T12:26:36+09:00
Agent: Codex (GPT-6)

## Result and scope

Status: `proved/agent`; the new reductions have not been independently
reviewed or formalized.

Two reductions shorten the local-to-global and equality parts of the
magnitude proof.

Throughout k is algebraically closed and modules are finite-dimensional.

1. A finite quotient obtained by killing all objects outside a prescribed
   finite support replaces convex enlargement. It gives both exact
   localization of a primitive-deletion cost and the finite algebra needed
   to read a projective's biserial radical decomposition.
2. The full AR translation quiver determines both left and right beta
   invariants separately. Carrying both bounds from the standard form to
   the original algebra lets the equality proof use the published
   two-sided biseriality criterion directly. No comparison between the two
   invariants is needed.

The second point is an elementary consequence of module duality and the
already used AR invariance; it is not a new classification theorem. The
[direct Gabriel comparison](2026-09-04-161547-gabriel-beta-comparison-proof.md)
remains valid and useful for a one-sided hypothesis, but is unnecessary in
this version of the magnitude proof. Likewise the previous convex-window
arguments remain valid alternatives.

## 1. The finite algebra supported on an object set

Let C be a locally bounded k-category and K a finite set of its objects.
Define

```text
A_K = C/[objects outside K],                            (1)
```

discarding the zero objects and taking the algebra of the remaining finite
category. The quotient ideal consists of sums of maps factoring through
objects outside K. Local boundedness makes A_K finite-dimensional.

Inflation identifies mod A_K with the full exact subcategory of mod C
consisting of finite-dimensional modules supported on K. To see this, a
module vanishing outside K kills every morphism factoring through those
objects, and conversely a module over (1) vanishes there. Morphisms,
submodules, quotients, and exact sequences are unchanged. In particular,
indecomposability and the whole submodule lattice are unchanged.

This construction works for arbitrary K. It is a quotient, not the full
subcategory of C on K. For example, in the path category of 1 -> 2 -> 3,
the full subcategory on {1,3} retains the composite 1 -> 3, whereas (1)
kills it and gives k times k. No extension-by-zero assertion for arbitrary
full subcategories is being made.

If C is locally representation-finite, then A_K is representation-finite:
every indecomposable supported on K is nonzero at some member of K, and
there are only finitely many such indecomposables at each member. If mod C
is directed, so is mod A_K, since its modules and maps form a full
subcategory. If all indecomposable C-modules are multiplicity-free, the
same is true over A_K.

For any object set S, successive object deletions commute:

```text
A_K/(S intersect K) = C/[objects outside K union S].     (2)
```

This identifies the corresponding full exact module subcategories, and
requires no convexity condition on either K or S.

## 2. Exact finite localization of deletion costs

Assume C is locally representation-finite, and fix an object x. Use the
finite sets from the
[incoming-Hom locality lemma](2026-09-10-085127-deletion-order-average-without-finite-covers.md),
Section 1:

```text
H_x = {Z indecomposable : Z(x)!=0},
W_x = {Y indecomposable : Hom_C(Z,Y)!=0 for some Z in H_x},
V_x = union_(Y in W_x) {Z indecomposable : Hom_C(Z,Y)!=0}.
```

Take K to be the union of the supports of V_x; any larger finite set also
works. For S not containing x, put A=A_K/(S intersect K). Then

```text
Delta_x(C/(S)) = sigma(A)-sigma(A/(x)),                  (3)
sigma(A)=2(number of indecomposables-rank(A))
           -(number of AR arrows, with multiplicity).
```

Indeed, the density at Y is

```text
rho(Y)=2[Y is nonprojective]-indeg(Y),
```

extended by zero for deleted objects. For Y in W_x, all indecomposables
mapping nontrivially into Y have support in K. Their survival after S is
the same on the two sides of (3), and all their Hom spaces and module maps
are unchanged by inflation. The locality lemma therefore identifies their
densities, before and after deletion of x. This includes the projectivity
flag: the sum of all radical maps into Y is epic exactly when Y is
nonprojective, and epimorphy is unchanged on the fixed module spaces.

Every C-module nonzero at x belongs to H_x and has support in K. Hence a
density change inside A must receive a nonzero map from a surviving member
of H_x, and its target already belongs to W_x. There are no extra terms
on the finite side. Summing the density differences proves (3).

If mod C is directed, A is a finite representation-directed algebra.
The finite directed-deletion theorem therefore proves the local
nonnegativity and equality-to-thinness implication through (3). Every
surviving C-indecomposable nonzero at x is included in A. In particular,
the passage from the finite directed theorem to its locally bounded
version needs no finite convex hull theorem. The averaging weights and
orbit argument are unchanged.

## 3. Reading a projective radical in its support quotient

Suppose now that every indecomposable finite-dimensional C-module is
multiplicity-free. Fix a right representable P_x=C(-,x) and take
K=supp P_x, which is finite by local boundedness. This projective is
unchanged by (1): a map into x factoring through an object z outside K
is zero because C(z,x)=0. Thus P_x is also the representable at x over
A_K, and in particular remains indecomposable projective.

Every indecomposable A_K-module is multiplicity-free. The established
Pogorzaly--Skowronski theorem makes A_K biserial. It follows that

```text
rad P_x=U+V,       U,V uniserial,       U intersect V simple or zero.
                                                               (4)
```

Inflation preserves the entire submodule lattice, so (4) is also the
decomposition in mod C. Applying the same argument to C^op supplies the
left projectives: finite-dimensional duality carries the multiplicity-free
hypothesis to that side. Consequently C is biserial.

This proof uses only the projective's actual support, with no enlargement.
It replaces Section 1 of the
[projective-descent proof](2026-08-26-105655-projective-descent-equality-transfer.md).
The input from Z. Pogorzaly and A. Skowronski, *On algebras whose
indecomposable modules are multiplicity-free*, Proc. London Math. Soc. (3)
47 (1983), 463--479, Proposition 1, printed pp. 464--466, remains in use;
see the local text,
lines 94--98 for the statement and the following proof. We do not replace
that theorem by an assertion about the shape of an arbitrary thin module.

For the standard universal cover C -> Abar, exact pushdown preserves
projectives, radicals, simple modules, and uniseriality, as in Section 2 of
the projective-descent proof. Pushing down (4) and its intersection sequence
on both sides therefore gives biseriality of Abar. This is still a
projective-radical pushdown argument, not an assertion that special
biseriality descends through arbitrary orbit constructions.

## 4. Carry both beta invariants through the same quiver

Let A be representation-finite over an algebraically closed field. For a
right-module almost-split sequence m with indecomposable middle occurrences
Y_1,...,Y_t, define

```text
b_p(m) = number of Y_i which are nonprojective,
b_i(m) = number of Y_i which are noninjective.
```

All counts include multiplicity. Take the maximum of an empty set of
meshes to be zero. By definition and finite-dimensional module duality,

```text
beta_R(A) = max_m b_p(m),
beta_L(A) = max_m b_i(m).                               (5)
```

For the second equality, duality sends
0 -> X -> direct_sum Y_i -> Z -> 0 to the left-module almost-split
sequence 0 -> D_k Z -> direct_sum D_k Y_i -> D_k X -> 0. The module
D_k Y_i is nonprojective precisely when Y_i is noninjective. Duality
bijects all right and left meshes, proving (5).

The full right-module AR translation quiver records the middle
multiplicities and both boundary sets: projectives are the vertices where
tau is undefined, and injectives those where tau^(-1) is undefined. Thus
an isomorphism of these translation quivers preserves both quantities in
(5), separately. In particular,

```text
beta_R(Abar)=beta_R(A),       beta_L(Abar)=beta_L(A)      (6)
```

for the standard form and original algebra. This needs the translation
structure and its injective boundary as well as the projective boundary;
it is stronger input than merely a directed graph with projective labels.

Skowronski--Waschbusch define beta(A)=max(beta_L(A),beta_R(A)) and prove
for representation-finite A that beta(A)<=2 is equivalent to biseriality.
By Section 3, Abar is biserial, so both of its beta invariants are at most
two. Equation (6) gives both bounds for A. The two-sided criterion makes A
biserial, and the finite-type special-biserial structure theorem finishes
the equality implication, exactly as in the established proof.

The source is A. Skowronski and J. Waschbusch, *Representation-finite
biserial algebras*, J. Reine Angew. Math. 345 (1983), 172--181: the beta
definition is on printed p. 172 and the corollary of Theorem 1 on p. 173.
Both statements were checked against the original page images in this
session:
definition,
corollary.
The local text
has the corresponding passages at lines 15--29 and 53--69. The
special-biserial presentation statement is also Theorem 2, printed p. 466,
of the Pogorzaly--Skowronski paper cited above.

We have used no implication from a one-sided bound to the other side.
The separate Gabriel comparison and its proof remain correct; their role
in a proof starting with only one bound is unchanged. This route carries
both bounds from the outset.

## Canonical implications

Claims 9 and 20 can use (3) for their finite local input, avoiding finite
convex enlargement. Claim 21's equality proof can use the actual support
quotients in Section 3 and the two-sided transfer (5)--(6), omitting both
the projective-support convex-hull lemma and the separate Gabriel
comparison argument. The universal cover, exact radical pushdown,
multiplicity-free biseriality theorem, and finite-type two-sided criterion
remain inputs. The direct Gabriel comparison is not retracted or downgraded.

The local Iyama realization and mesh grading are unaffected. Status remains
`proved/agent`, with independent review and formalization of the new route
pending. No live manuscript or Lean source was edited. Two source-page
images were added to the ignored reference workspace, and the source
catalog title was corrected from the journal name to the article title.
No computation or data output was produced.
