# Faithful supports can have infinitely many unrealized critical pairs

Date: 2026-09-11T20:19:24+09:00
Agent: /root
Status: proved/agent; obstruction and example, not a resolution of allocation 48

## Result and scope

Let k be algebraically closed. There is a representation-finite algebra B
of dimension eight and an indecomposable B-module E such that the functor
Hom_B(E,−) is faithful on add(E), but the following occurs. On old parts
E^m, for every m≥1, both (m,2m−1) and (m,2m+1) are numerical critical
pairs, and (m,2m) is a numerical strict pair. Among all pairs whose old
part is E^m, the only one realized by a mixed brick is (1,1).

Thus even an entire faithful support may have infinitely many numerical
critical pairs and strict pairs, with none of the latter realized. This
strengthens the source's examples using nonfaithful old parts. It does
not refute Wang's conjecture, which requires infinitely many *realized*
critical pairs in the absence of a realized strict pair.

For this example Λ=B[E] has dimension fifteen and does have a realized
strict pair on a different old support. We give an explicit family of
pairwise Hom-orthogonal bricks of dimension vector (2,2,1,2), stable
for the single weight (5,−2,−2,−2). The family verifies Wang's assertion
for this algebra; it is not a full-scope campaign resolution.

The source and definitions remain Qi Wang, *On bricks of one-point
extension algebras*, arXiv:2608.00395v1, locally
`references/items/arxiv/2608.00395v1/source/3._main-arxiv-v1.tex`:
E-faithfulness at lines 553–570, admissibility at line 645, numerical
positivity at lines 789–969, and the conjecture at lines 1299–1301.
The source's unrealized-strict example starts at line 983.

## The base algebra and extension module

Use right modules and matrices acting on row vectors. The quiver of B
has vertices 1,2,3, loops t_i at i, and arrows c_1:1→2, c_2:2→3.
All paths of length two are zero. Thus dim B=8. Its separated quiver
is the six-vertex path

```text
1− — 1+ — 2− — 2+ — 3− — 3+,
```

with arrows from plus to minus. The standard separated-quiver
classification for radical-square-zero algebras and Dynkin A6 imply
that B is representation-finite. In particular B is brick-finite and
E-visible finite for every E. Only this qualitative finite-type fact
is needed; a numerical census is not part of the proof.

Put k² at each vertex of E and give every loop and both c_i the matrix

```text
J = [0 1]
    [0 0].
```

All relations hold because J²=0. Commutation with t_i makes an
endomorphism at vertex i equal to a_i I+b_i J. Commutation with c_1
and c_2 makes a_1=a_2=a_3. Therefore

```text
R=End_B(E)=k·1 ⊕ k u_1 ⊕ k u_2 ⊕ k u_3,    u_i u_j=0,
```

where u_i is J at vertex i and zero elsewhere. This ring is local,
so E is indecomposable. For every m,

```text
Hom_B(E,E^m)=R^m,       End_B(E^m)=Mat_m(R),
```

with the natural faithful action. In fact Hom_B(E,−) identifies add(E)
with the finite free R-modules and is fully faithful onto that category.

## All scalar-stabilizer subspaces of a free R-module

The following elementary argument works for any nonzero finite-dimensional
k-vector space J_0 and R=k⊕J_0 with J_0²=0. If an l-plane L⊂R^m
has scalar stabilizer under Mat_m(R), then m=l=1 and L is a unit line.

Identify R^m=k^m⊕J_0^m. Suppose the image U of L in k^m is proper.
A nonzero linear map k^m/U→J_0^m gives an R-linear endomorphism of
R^m which annihilates L. It is nonzero and nonscalar, a contradiction.
Hence U=k^m.

Write K=L∩J_0^m. Choose a complement of K in L and express it as
the graph of a linear map k^m→J_0^m. An automorphism 1+g, with
g:k^m→J_0^m and g(J_0^m)=0, sends L to k^m⊕K by subtracting that
graph. If K≠0, a nonzero map k^m→K is an R-linear nonscalar
endomorphism preserving this subspace. Thus K=0 and l=m.

The stabilizer of the resulting standard k^m contains Mat_m(k), so
it is scalar only when m=1. For m=1 the unit lines are indeed
scalar-stabilizer lines, and R^× acts transitively on them. This
proves the assertion and its single-orbit statement.

Apply this with dim J_0=3. For old part E^m we have h=4m and r=4m².
The critical equation becomes

```text
4m²−1 = l(4m−l),       equivalently (l−2m)²=1.
```

The asserted critical pairs follow. At l=2m the strict inequality
is 4m²−1<4m². The scalar-stabilizer calculation proves that only
m=l=1 is realized, despite faithfulness for every m.

## A strict family on another support

Adjoin vertex 0 and arrows a_i:0→i to present Λ=B[E]. Besides the
old length-two zero relations, impose

```text
a_1 c_1 = a_2 t_2,       a_2 c_2 = a_3 t_3.
```

These are exactly the relations of E, and dim Λ=dim B+dim E+1=15.
For λ∈k^×, define M_λ by dimensions (2,2,1,2), in vertex order
0,1,2,3, and matrices

```text
t_1=t_3=J,     t_2=0,     c_1=0,     c_2=[0 1],
a_1=I_2,      a_2=[0; λ],             a_3=T_λ=[0 1; λ 0].
```

Here semicolons separate rows. The first new relation is zero on
both sides, and a_2 c_2=T_λ J verifies the second. All old products
of length two vanish.

The old part is N=U⊕V, where U has k² at vertex 1 with loop J,
and V has dimensions (1,2) at vertices 2,3, with c_2=[0 1] and
t_3=J. Their supports are disjoint, so they are Hom-orthogonal.
Each endomorphism ring is k[t]/(t²). The quotient E→N kills just
the radical line at vertex 2. Directly solving its arrow equations
gives dim Hom_B(E,N)=4=dim End_B(N). With l=2 the pair is strict:
3<2(4−2)=4.

We also check the brick and orthogonality assertions explicitly.
A map M_λ→M_μ has old components

```text
f_1=aI+bJ,       f_2=d,       f_3=dI+eJ.
```

The arrow a_1 makes f_0=f_1. The equation for a_3 is

```text
(aI+bJ) T_μ = T_λ(dI+eJ).
```

Comparing entries gives b=e=0, a=d and (μ−λ)a=0, since λ,μ≠0.
These conditions also satisfy the remaining arrow equations. Thus
End_Λ(M_λ)=k and Hom_Λ(M_λ,M_μ)=0 for λ≠μ.

Finally use θ=(5,−2,−2,−2), with stability convention θ(dim U)<0
for every nonzero proper submodule U. The whole module has weight zero.
A submodule with zero new component has negative weight. If its new
component is a line k(s,t), the images and loop closures at the old
vertices have total dimension at least three: when s≠0,t=0 they
have dimensions (2,0,1); when s=0,t≠0 they have (1,1,2); and when
both are nonzero they have (2,1,2). Its weight is therefore at most
5−2·3<0. If the new component is all k², the surjective a_i force
all old components, giving the whole module. This proves stability.

All matrix and stabilizer arguments work in every characteristic.
The algebraically closed hypothesis supplies the infinite parameter set
and matches the conjecture's field scope.

## Verification and next decision

The [QPA fixture record](../../../results/brick-conjectures/wang-faithful-support.md)
checks the presentations, End_B(E), radical products and displayed family
Hom spaces over Q, F2 and F3. Those finite checks passed. The proof above,
not the checks, establishes the all-m and infinite-family conclusions.

A cap-100 AR knitting diagnostic of Λ over F3 was stopped after the
explicit family established brick-infiniteness. It returned no census
or coverage result; its only completed output was dim Λ=15. The scratch
program remains in `.research-scratch/brick-conjectures/wang-faithful-support/`.
Its process terminated with exit code 143; no job remains running.

This closes the attempt to replace realizability by numerical
admissibility plus faithfulness on a selected support. Wang's full
question remains open: realizing strict pairs may require moving to
different visible types, as it does here. Further work must use that
interaction or select another eligible recorded question, rather than
assuming positive numerical bounds on every faithful support.

## Canonical implications

Add Claim 47 for the faithful-support obstruction and explicit stable
family. Claim 46 remains the general lifting test and is not subsumed.
No new allocation or full resolution is counted. The free-choice goal
stays active, with all exclusions retained. The data file produced is
`data/brick-conjectures/wang-faithful-support.json`.
