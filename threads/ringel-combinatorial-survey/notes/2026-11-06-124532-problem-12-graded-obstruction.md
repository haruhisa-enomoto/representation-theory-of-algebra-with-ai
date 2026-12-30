# A graded polynomial obstruction for Problem 12

Date: 2026-11-06T12:45:32+09:00
Agent: Codex

Status: proved/agent. This is a consequence and usable reformulation of
claims 4–5, not a resolution of Problem 12. The argument has not been
independently audited or owner-checked. No computation is used.

## 1. Polynomial form of an exact functor

Let k be algebraically closed, let A=kQ/I be a basic finite-dimensional
algebra with an admissible presentation, and use the Kronecker category L
and functors H_0,...,H_3 from the
[exactness note](2026-11-06-113226-problem-12-exactness-test.md).

Every k-linear exact functor F:L→mod A admits the following description.
For each vertex v of Q, choose multiplicities m_(v,i)≥0, 0≤i≤3.
For an arrow a:v→w, choose a block matrix P_a(x,y), with block

```text
P_(a,j,i)(x,y): k^(m_(v,i)) → k^(m_(w,j))
```

whose entries are homogeneous binary forms of degree j−i if j≥i,
and whose block is zero if j<i. The matrices satisfy all relations in I
as polynomial identities. These data determine F. Conversely, every
such collection defines a k-linear exact functor. It is faithful exactly
when some m_(v,1) or m_(v,2) is nonzero.

To prove this, restrict F to the projective pair P_1,P_2. At vertex v,
claim 5 identifies its pencil Z_v with

```text
Z_v = ⊕_(i=0)^3 P_i^(m_(v,i)).
```

An A-arrow is a morphism of these pencils. The polynomial Kronecker
models identify Hom(P_i,P_j) with homogeneous binary forms of degree
j−i when j≥i, and with zero otherwise. Composition is multiplication
of forms. The required A-relations are therefore precisely the displayed
polynomial identities. Conversely these matrices define an A-action on
the pencil data, to which the exactness and faithfulness theorem applies.
Uniqueness in that theorem identifies the resulting functor with F.

On the finite-parameter regular module R_(t,n)=(k^n,k^n;1,J_n(t)),
each H_i has value k^n, and a homogeneous form q of degree j−i acts by
q(1,J_n(t)). This follows directly for consecutive i,j from the
polynomial presentations; their compositions give every monomial, hence
every form. Consequently F(R_(t,n)) has arrow matrices

```text
P_a(1,J_n(t)).
```

Equivalently the family of regular simples is a family on P¹ with
vertex bundles ⊕_i O(i)^(m_(v,i)). This bundle language is optional:
the block polynomial description already gives all the data and bounds.

## 2. A necessary filtration of the whole tube

Suppose an additive controlled exact embedding contains a homogeneous
tube T with quasi-length-n modules S_n and mouth M=S_1. By claim 4
and section 7 of the exactness note, after a source arrow change there
is a k-linear faithful exact functor F_g with

```text
F_g(R_(0,n)) ≅ S_n    for every n≥1.
```

Control is not asserted for F_g. Apply section 1 to this linear functor.
Then

```text
Σ_i m_(v,i) = dim e_v M.
```

In particular there are only finitely many multiplicity patterns for a
fixed mouth dimension vector. The remaining polynomial coefficients are
algebraic variables, not a finite list of module choices.

Let N_i be the A-module with vertex spaces k^(m_(v,i)) and the constant
diagonal blocks P_(a,i,i). These blocks satisfy the relations because
all blocks below the indicated grading are zero. In each S_n the sums
of blocks with indices at least r are A-submodules. They give a filtration

```text
0 = W_4(n) ⊂ W_3(n) ⊂ W_2(n) ⊂ W_1(n) ⊂ W_0(n) = S_n,
W_i(n)/W_(i+1)(n) ≅ N_i^n.
```

Zero factors are permitted. The four modules N_i do not depend on n.
This is stronger information than the equality dim S_n=n dim M: it
requires compatible fixed module structures on four successive factors.
Failure of this necessary condition excludes even additive controlled
embeddings in the survey's convention.

## 3. The almost split self-extension must respect the grading

Expand the matrices on the affine parameter chart as

```text
P_a(1,t) = M_a + t E_a + t² C_a + t³ D_a.
```

Here M_a gives the mouth M. A coefficient of t^s in a block i→j can
occur only when j−i≥s. Thus E raises the filtration index by at least
one, C by at least two, and D by at least three. The polynomial
relations impose the corresponding deformation identities, not just the
linear cocycle equations for E.

Evaluation at J_2(0) gives an extension of M by M represented by E.
The first-extension argument in section 6 of the exactness note shows
that, with the identifications of the end terms induced by the functor,
this is the almost split self-extension of M. Hence a necessary condition
is the existence of a four-step filtration of M and a representative of
its almost split extension with precisely this degree-raising property,
extending to the polynomial matrices above.

The choice of identifications of the two end terms matters when M is
not a brick. One may not fix an arbitrary coordinate representative of
the almost split class and reject it solely because that representative
fails to respect a chosen filtration. The obstruction concerns all
allowed filtrations, coordinate changes, and end-term identifications.

## 4. A test using one-dimensional vertex spaces

There is a particularly small necessary test when selected mouth vertex
spaces have dimension one. Suppose v_0,...,v_4 are vertices with
dim e_(v_l)M=1. For each l=1,...,4, choose two paths p_l,q_l from
v_(l−1) to v_l. Represent an almost split self-extension of M by arrow
cocycles E_a, and extend them to paths by the Leibniz rule. At the
specified endpoints both the mouth and cocycle maps are scalars. Put

```text
Δ_l = M_(p_l) E_(q_l) − M_(q_l) E_(p_l).
```

If Δ_l≠0 for all four l, no additive controlled exact embedding can
contain T.

Indeed, a one-dimensional vertex space occurs in exactly one grade,
say r_v∈{0,1,2,3}. The polynomial matrices of each path p_l,q_l
between these vertices are scalar homogeneous forms of degree
r_(v_l)−r_(v_(l−1)), or zero if that difference is negative. If the
difference is zero, both are constant and Δ_l=0. If it is negative,
both paths vanish identically and again Δ_l=0. Thus each nonzero Δ_l
forces r_(v_l)>r_(v_(l−1)). Four strict increases are impossible in
{0,1,2,3}.

This nonvanishing test is independent of the chosen extension coordinates.
A change of splitting changes E_p by

```text
E_p ↦ E_p + Z_w M_p − M_p Z_v
```

for a path p:v→w. At one-dimensional endpoints Z_v,Z_w are scalars,
and their contribution cancels in Δ. The same cancellation works even
if the paths pass through higher-dimensional vertex spaces. Changing the
bases rescales Δ by a nonzero factor.

For completeness, independent automorphisms of the two end terms of the
extension also preserve this nonvanishing property. Every automorphism
of the indecomposable M acts by a common scalar modulo a nilpotent
endomorphism. At a one-dimensional vertex a nilpotent endomorphism is
zero, so the endpoint actions of such an automorphism are the same
nonzero scalar. Pullback and pushout therefore rescale every Δ by
nonzero scalars. Here we use that End(M) is local with residue field k.
Thus the test applies to an arbitrary representative of the almost split
self-extension after identifying both end terms with M.

## 5. What this does and does not establish

These conditions reduce the search for a counterexample to explicit
module and extension data. For a fixed mouth dimension vector, the
four-grade multiplicities have finitely many possibilities, and each
possibility gives polynomial equations in finitely many coefficients.
The two-layer evaluation must match an almost split sequence; checking
that condition alone still does not prove realization at every length
or global control.

No tame counterexample satisfying the four-successive-increases test has
been identified. Arbitrary polynomial matrix families over wild algebras
would not establish a counterexample to Problem 12. Likewise, high-degree
entries in one chosen presentation do not violate the criterion: the
criterion permits changes of bases, parameter, and filtration.

## Canonical implications

Problem 12 remains unresolved. The exactness criterion now has a form
that can reject candidate tubes from their mouth and almost split
extension, without first classifying all pairs U,V. This is recorded as
an application of claim 5 rather than as a separate equivalent-strength
claim. The outstanding counterexample task is to find a connected tame
algebra and an actual homogeneous tube violating this necessary condition,
or to exploit the condition in a universal construction.
