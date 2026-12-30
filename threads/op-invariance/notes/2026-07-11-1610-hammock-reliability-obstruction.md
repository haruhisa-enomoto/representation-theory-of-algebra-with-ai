Date: 2026-07-11 16:10 JST
Agent: codex
Type: proof

# Hammock reliability: the exact subspace state, a marked contraction law, and the mesh-cancellation obstruction

## Scope and conclusion

This is the HAMMOCK-RELIABILITY route of the approved full OP campaign.  It
starts from the proved boundary formulas (Q-del)/(S-del) in
`2026-07-11-1518-faithful-duality-boundary-obstruction.md`; those formulas are
not reproved here.  All algebras below are finite dimensional over a field and
the right-module conventions of the OP ledger are in force.

There is a clean exact result: each deletion problem is the reliability
polynomial of a tuple of representable subspace polymatroids.  The tuple of
accumulated subspaces is not merely sufficient state: its generated
join-semilattice canonically reconstructs the corresponding faithful closure
lattice.  This gives an exact marked deletion--contraction law, but also proves
that carrying the entire state is an equivalent-strength reformulation of the
faithful target.

No independent row/column identity emerged from mesh additivity,
deletion--contraction, or a matrix-tree construction.  The smallest obstruction
to ordinary graph reliability is already a two-arm mesh (a commutative
diamond): deleting one middle object kills the morphism represented by the
other, graph-theoretically surviving, path.  The exact repair must retain
composition subspaces, or equivalently all of their contracted rank functions,
as well as vertices protected from deletion.  Hereditary D4 then rules out a
coordinate row/column pairing of those states.

## 1. The row hammock is a tuple of representable polymatroids

Let `B` be a finite dimensional basic algebra, let `(e_x)` be its primitive
idempotents, and let `p` be an idempotent.  Put

```text
X = { y : p B e_y != 0 },
H_y = p B e_y,
M_(u,y) = p B e_u B e_y       (u,y in X).
```

For `U subset X`, write `J_U=B e_U B` and define

```text
r_y(U) = dim_k sum_(u in U) M_(u,y),
h_y    = dim_k H_y.
```

Then the quotient hammock value has the exact formula

```text
dim_k p(B/J_U)e_y = h_y - r_y(U).                    (1)
```

For each fixed `y`, `r_y` is a representable polymatroid rank function:
it is the rank of a sum of a fixed family of subspaces of `H_y`.  In
particular it is normalized, monotone, and submodular.  The row-deletion
condition is therefore

```text
r_y(U) < h_y for every y in X-U.                     (2)
```

The useful point is that the whole closure operator is already encoded by the
subspaces in (1).  In the product of subspace lattices

```text
P_p = product_(y in X) Sub_k(H_y),
```

with coordinatewise sum as join, put

```text
a_u = (M_(u,y))_(y in X),
K_p = { join_(u in U) a_u : U subset X },
cl_p(U) = { y in X : r_y(U)=h_y }.
```

**Hammock-state lemma.**  For all `U subset X` and `y in X`,

```text
y in cl_p(U)  <=>  a_y <= join_(u in U) a_u.         (3)
```

Consequently `cl_p` is a closure operator, the Q-del admissible subsets are
exactly its fixed points, and

```text
Phi_p: K_p -> Fix(cl_p),
Phi_p(s) = { y : a_y <= s }
```

is a canonical order isomorphism.  Its inverse sends a closed set `C` to
`join_(u in C)a_u`.

**Proof.**  First

```text
M_(y,y)=p B e_y B e_y=p B e_y=H_y,                  (4)
```

using the identity `e_y`.  Thus the `y` coordinate of the right side of
(3) implies `H_y=sum_(u in U)M_(u,y)`.  Conversely, if that equality holds,
then for every `z`

```text
M_(y,z) = p B e_y B e_z
        = (p B e_U B e_y) B e_z
        subset p B e_U B e_z
        = sum_(u in U) M_(u,z).
```

This proves (3).  A closure of the form
`{y:a_y <= join_(u in U)a_u}` is extensive and monotone; it is idempotent
because adjoining all generators already below the join does not change that
join.  Thus it is `cl_p`.  If `s=join_(u in U)a_u`, then
`Phi_p(s)=cl_p(U)` and `join_(y in cl_p(U))a_y=s`, proving the asserted
isomorphism.  Finally, (2) says exactly that no point outside `U` belongs to
`cl_p(U)`, while extensivity gives `U subset cl_p(U)`.  Hence (2) is exactly
`cl_p(U)=U`.  ∎

This proof uses the full direct-sum trace: the sum over `u in U` is essential.
No single-object generation test has been substituted.

## 2. The column hammock has the same form, not the same coordinates

For a second idempotent `t`, put

```text
X^t = { z : e_z B t != 0 },
K_z = e_z B t,
N_(u,z) = e_z B e_u B t,
s_z(V) = dim_k sum_(u in V) N_(u,z).
```

Then

```text
dim_k e_z(B/J_V)t = dim K_z - s_z(V).                (5)
```

Define `b_u=(N_(u,z))_(z in X^t)` and

```text
cl_t(V) = { z : s_z(V)=dim K_z }.
```

The exact column analogue of (3) holds:

```text
z in cl_t(V)  <=>  b_z <= join_(u in V)b_u.          (6)
```

Indeed `N_(z,z)=e_zBt`, and if `e_zBt=e_zBe_VBt`, then for every `w`

```text
e_w B e_z B t
 = e_w B e_z(e_z B e_V B t)
 subset e_w B e_V B t.
```

Thus the generated column subspace semilattice `K_t` is canonically
order-isomorphic to `Fix(cl_t)`, and the S-del admissible subsets are exactly
the fixed points of `cl_t`.

Applied to the marked stable Auslander boundary algebra

```text
B=Gamma/Gamma i Gamma,
```

with the `p,t` of the boundary note, (1)--(6) give

```text
q^(-m)F_Q(A;q) = sum_(C in Fix(cl_p)) q^|C|,
q^(-m)F_S(A;q) = sum_(C in Fix(cl_t)) q^|C|.          (7)
```

Ringel/FL0 supplies only `|X|=|X^t|`.  An isomorphism of the two marked
subspace states would prove (7) term by term, but the state lemmas show why
this is not a reduction: each state semilattice reconstructs the entire
faithful closure lattice.  Merely asserting equality of the two reliability
polynomials in (7) is the full faithful target and, through localization, is
OP-strength.

## 3. Exact deletion--contraction has a compulsory marked branch

The subspace formulation gives a precise contraction operation.  Fix `x in X`
and put

```text
F=cl_p({x}).
```

Then

```text
p B e_F B = p B e_x B.                               (8)
```

For if `f in F`, (3) at the `f` coordinate says
`pBe_f=pBe_xBe_f`, and multiplication on the right gives
`pBe_fB subset pBe_xB`; the reverse inclusion follows from `x in F`.

Let

```text
B_x = B/B e_F B
```

and let `p_x` be the image of `p`.  Its row-hammock ground set is exactly
`X-F`, and its closure is the contracted closure

```text
(cl_p/F)(D) = cl_p(D union F)-F.                      (9)
```

This follows directly by taking the image of the subspaces in (1) modulo
`pBe_FB`; equation (8) also shows that deleting the whole forced set `F` has
the same effect on the `p` row as deleting `x`.

There is also an exact polynomial recurrence, but it is not an unmarked
two-minor recurrence.  Define the deletion restriction on `X-{x}` by

```text
(cl_p\x)(D)=cl_p(D)-{x},
```

and its span correction by

```text
S_x(q) = sum q^|D|,
```

where the sum is over `D in Fix(cl_p\x)` with `x in cl_p(D)`.  Partitioning
the closed sets according to whether they contain `x` gives

```text
R(cl_p;q)
 = R(cl_p\x;q) - S_x(q)
   + q^|F| R(cl_p/F;q).                               (10)
```

The last term counts the interval of closed sets containing `F`, via (9).
The first two terms count closed sets omitting `x`: a set closed after
restriction is genuinely closed in `X` exactly when it does not span the
protected point `x`.

Thus the omission branch must remember a protected vertex and the predicate
“do the chosen deletion subspaces span it?”  Under iteration the natural exact
state at a closed forced set `F` is the tuple of contracted ranks

```text
r_y/F(D)=r_y(F union D)-r_y(F)                        (11)
```

together with the residual capacities `h_y-r_y(F)` and the protected set.
Current hammock dimensions alone are not Markovian.  Already in one
two-dimensional coordinate, a current line `L` and a new one-dimensional
contribution `M` have identical dimension data whether `M=L` or `M` is
transverse to `L`, but the updated residual dimensions are respectively one
and zero.  Intersections, hence contracted subspace ranks, are indispensable.

The column side has the identical contraction formalism with the `N_(u,z)`.

## 4. Smallest graph obstruction: one two-arm mesh

Ordinary vertex reliability would replace

```text
p(B/J_U)e_y != 0
```

by the existence of a directed path from the `p` support to `y` which avoids
`U`.  This is false even for the smallest simple two-route diagram.  Consider
the four-object `k`-linear category

```text
       a
      / \
     r   y
      \ /
       b
```

with arrows `alpha:r->a`, `gamma:a->y`, `beta:r->b`, `delta:b->y` and
one-dimensional `Hom(r,y)=k omega`, subject to

```text
gamma alpha = omega = delta beta.                    (12)
```

Take `p=e_r` and delete `a`.  In the quotient by maps factoring through `a`,
`gamma alpha` is zero.  Relation (12) therefore also kills `delta beta`, so

```text
p(B/B e_a B)e_y=0,                                   (13)
```

although the underlying directed graph still contains the path
`r->b->y`.  With the usual mesh sign, the relation is
`gamma alpha + delta beta=0` and the same argument works over every field.

This is exactly how an Auslander--Reiten mesh defeats path reliability:
deleting one middle summand can kill the class represented through the other
summand.  The standard finite-type radical theorem only says that a radical
morphism is a **sum** of compositions of irreducibles, not that a nonzero
morphism is equivalent to the existence of a path.  A local source is
Auslander--Reiten--Smaloe, *Representation Theory of Artin Algebras*,
`references/derived/text/auslander-reiten-smalo-representation-theory-of-artin-algebras.ocr-pymupdf.txt`,
lines 9212--9221 (Theorem 7.8).

The same diamond also blocks a direct matrix-tree interpretation.  Even before
relations, the matrix-tree determinant weights the full diamond by its two
rooted arborescences, whereas vertex reliability weights the reachable survivor
set once.  After imposing (12) and deleting one arm, graph reachability gives
one while the categorical quotient gives zero.  A determinant can encode
linear ranks or arborescence multiplicities, but the desired predicate is the
nonlinear threshold `r_y(U)<h_y` simultaneously for every survivor.

## 5. Why mesh additivity does not repair the deletion recursion

There are two precise literature checks.

First, Iyama's quotient theorem says that a quotient of a tau-category by a
subcategory is again a tau-category, but its meshes are deletion-dependent.  A
mesh ending at `X` becomes `0->0->X` when its whole middle term is deleted and
otherwise becomes the image of the old mesh; the new boundary sets also depend
on whether `tau X` or the middle term was deleted.  Exact source: O. Iyama,
*Rejective subcategories of artin algebras and orders*,
`references/items/papers/iyama-rejective-subcategories/source/CHAIN.tex`, lines
1365--1372.  Therefore the quotient `B/Be_UB`, viewed as the category quotient
by `add U`, has AR structure, but not the fixed AR quiver or fixed boundary
needed for a single Laplacian recurrence.

Second, Schmidmeier's hammock theorem for a **fixed** finitely presented
functor makes its dimension function additive on meshes away from the
presentation terms, with sources, sinks, and tangents controlled by that
presentation (M. Schmidmeier, *Hammocks to Visualize the Support of Finitely
Presented Functors*, arXiv:2111.06525v3, Theorem 1.2).  In the present problem
both the quotient category and the representable functor change with `U`.
Moreover (Q-del)/(S-del) retain only positivity of the values.  Additive
dimension identities do not linearize that simultaneous positivity threshold.
The exact quotient theorem and the diamond calculation above are load-bearing;
the hammock paper is used only as a diagnostic consistency check.

## 6. Mandatory controls: D4 first, then bowtie and crossing

The hereditary D4 certificate over `GF(2)` (right modules, field-independence
unchecked) has eight outsiders on each side and singleton forced-set sizes

```text
Q: [1,1,1,1,1,1,1,5],
S: [1,1,1,1,1,1,1,4].                                (14)
```

These are exactly the sizes `|cl_p({x})|` and `|cl_t({z})|` entering the
contraction exponent in (10).  Thus no ground-set bijection can intertwine the
row and column closures, and no coordinate anti-duality or termwise matching
of contraction branches can be the general identity.  Exact certificate and
conventions: `data/faithful-coefficient/faithful_defect_hypergraph.json`, lines
857--950 and 1206--1265; the comparison is summarized in
`results/faithful-coefficient/faithful_defect_hypergraph.md`, lines 3--15 and
31--43.

The base bowtie and crossing cases are useful warnings against overreading a
weak pass.  Their Q/S singleton multisets happen to agree:

```text
bowtie:  [1,2,2,4],
crossing: [1,1,1,2,2,4].                             (15)
```

Nevertheless the natural `Sigma tau` singleton transport matches only `3/4`
bowtie outsiders and `5/6` crossing outsiders; see
`results/faithful-coefficient/faithful_defect_hypergraph.md`, lines 45--57, and
`results/faithful-coefficient/faithful_defect_hypergraph_extended.md`, lines
55--72.  The exact arrays in (15) are at
`data/faithful-coefficient/faithful_defect_hypergraph.json`, lines
10422--10434 and 10620--10632, and
`data/faithful-coefficient/faithful_defect_hypergraph_extended.json`, lines
12198--12213 and 12470--12485.

The apparent local agreement is not stable under attachment.  Existing exact
certificates give

```text
crossing_tail Q: [1,1,1,1,2,2,2,3,4,6],
crossing_tail S: [1,1,1,1,2,2,2,3,4,4],

crossing_two_tails Q: [1,1,1,1,1,2,2,2,2,3,3,4,6,6,9],
crossing_two_tails S: [1,1,1,1,1,2,2,2,2,3,3,4,4,4,5]. (16)
```

Locators are
`data/faithful-coefficient/faithful_defect_hypergraph_extended.json`, lines
20268--20301, 20761--20794, 40437--40480, and 41267--41310.  These are not new
computations.  They show concretely that the protected/span correction in
(10) is nonlocal and cannot be inferred from the isolated bowtie or crossing
mesh.

## 7. Outcome and exact remaining wall

The reliability viewpoint does produce two reusable structural facts:

1. the row and column deletion closures are generated by tuples of composition
   subspaces, equivalently by representable polymatroid ranks;
2. their contraction branch is an honest idempotent quotient, while their
   omission branch necessarily carries a protected-span correction.

But the only generally sufficient recursive state found is the tuple of all
contracted ranks (11), or the equivalent accumulated subspaces.  By the
hammock-state lemma this state reconstructs the full faithful closure lattice.
Therefore an equality of the two state sums without an independent transform
is exactly the original faithful-polynomial equality, not progress past it.

The route leaves a sharply delimited possible continuation: find a genuinely
non-coordinate, signed summation which cancels the protected-span corrections
across all contraction branches.  Fixed mesh balance, ordinary path
reliability, and matrix-tree multiplicities do not provide such a summation.
I do not claim FL1, the full faithful identity, or OP.

## Proposed ledger changes

- Add a `proved/agent` structural lemma: the Q-del and S-del hammocks are tuples
  of representable subspace polymatroids, and their generated subspace
  semilattices canonically reconstruct the faithful closure lattices.
- Add the exact marked deletion--contraction formula (10), including the
  protected-span correction and the realization of contraction by
  `B/Be_FB`.
- Record ordinary AR-path reliability and a direct matrix-tree determinant as
  blocked proof shapes: a two-arm mesh relation gives the four-object exact
  obstruction (12)--(13), and quotient meshes vary with the deletion set.
- Do not promote this as an OP reduction: the generally sufficient contracted
  polymatroid state is equivalent-strength because it reconstructs the target
  closure lattice; D4 rules out a coordinate row/column state pairing.
