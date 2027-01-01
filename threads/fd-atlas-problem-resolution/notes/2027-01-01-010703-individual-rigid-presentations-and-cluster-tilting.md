# Individual rigid presentations and simultaneous cluster tilting

Date: 2027-01-01T01:07:03+09:00
Agent: Codex /root/iyama, constructing subagent
Status: proved/agent. No independent audit or owner check.

Let T be a Hom-finite Krull–Schmidt triangulated k-category, with
suspension [1]. Suppose W is a triangle autoequivalence and

    D Ext¹(X,Y) ≅ Ext¹(Y,WX),          Ext¹(X,Y)=Hom(X,Y[1]).   (1)

Here D denotes k-duality. Write add for closure under finite sums,
isomorphisms and direct summands. In what follows rigid means
vanishing of first extensions between every pair. A finite
subcategory means add P for a single object P. Put

    A*B = {X : there is a triangle A→X→B→A[1], A∈A, B∈B}.

This operation is associative by the octahedral axiom. Say that X
has a **rigid presentation** if X∈C*C[1] for some finite rigid
subcategory C with WC=C. The choice of C may depend on X.

## The individual criterion

**Theorem.** Suppose there are at most countably many indecomposable
isomorphism classes and every W-orbit of indecomposables is finite.
Then T has a 2-cluster tilting subcategory if and only if **each
object has a rigid presentation**.

For sufficiency the assumption on W-orbits can be dropped, and an
arbitrary prescribed finite W-stable rigid subcategory may be
included in the resulting subcategory. The construction uses
universal extensions as in Bongartz completion and applies only
under the individual hypothesis **for every object**, including
objects produced along the way. Presentability of a small set of
generators alone is insufficient.

First, for any finite rigid C, the class C*C[1] is closed under
summands. In a triangle C₁→C₀→X→C₁[1] the map C₀→X is a right
C-approximation. Remove redundant summands, leaving C₁ in C.
The direct sum of minimal right approximations of two objects is
a minimal right approximation of their sum: equivalently apply
Hom(C_*,−) with C=add C_*, taking projective covers over the
finite-dimensional endomorphism algebra. Thus the two corresponding
triangles are summands of the minimal triangle for the sum.

Fix a finite rigid P with WP=P. For any X there is a triangle

    P₀ → Y → X → P₀[1]

where the last map is a left P[1]-approximation. It follows by
applying Hom(−,P) and rigidity that Ext¹(Y,P)=0, hence
Ext¹(P,Y)=0 by (1). Take a rigid presentation Y∈C*C[1]. For each
indecomposable C in C choose a triangle

    C → C' → P_C → C[1]

whose last map is a minimal right P-approximation. Set
C'=add{C'} and R=add(P,C'). These constructions are W-stable by
uniqueness of minimal approximations. Then R is rigid. Indeed
Ext¹(P,C')=Ext¹(C',P)=0 by approximation and (1). For two choices
C,D in C any morphism C'→D'[1] lifts to C'→D[1] by the latter
vanishing. Its restriction to C vanishes by rigidity, so the lift
factors through P_C. Every map P_C→D[1] factors through the chosen
P_D→D[1], hence dies on passage to D'[1].

The same triangles give

    Y ∈ P[−1]*C'*P*C'[1] ⊂ P[−1]*R*R[1],

since C'*P splits. The first map from P[−1] to Y vanishes. Thus
Y is a summand of an object of R*R[1] and itself lies there.
Consequently X∈R*R[1]*P[1]⊂R*R[1]. This proves that starting
with **any** finite reservation P, we can add a finite number of
objects retaining W-stability and rigidity and present the next
tester X.

Starting from the prescribed P, apply this to all indecomposables
in succession and take the increasing union U. It is W-stable and
rigid. Every X lies in U*U[1], by finite sums of the acquired
triangles. Hence U has right approximations. Applying the same
inclusion to X[1] gives left approximations of X by rotation.
Also if Ext¹(X,U)=0 the right approximation triangle splits off X
as a summand of its term in U. The other perpendicular agrees by
(1). Thus U is 2-cluster tilting.

For necessity let U be 2-cluster tilting. Equation (1) and the two
perpendicular equalities give WU=U. The right approximation triangle
has its remaining object in U by the approximation property and
the perpendicular equality, so X belongs to U*U[1]. Retain the
finitely many W-orbits of summands of its two terms, which suffice
by the orbit assumption.

## Reduction of an individual tester

The following observation gives a way to use a presentation of a
smaller object in the criterion. Here no countability or orbit
finiteness is required.

Suppose P is finite rigid with WP=P and

    P₀ → X → Y → P₀[1],           P₀∈P,    Hom(P,Y)=0.          (2)

If Y has a rigid presentation then so does X. Indeed write
Y∈C*C[1]. Dualize the universal extension construction above,
using triangles P^C→C''→C→P^C[1] given by minimal left
P[1]-approximations. Then R=add(P,C'') is W-stable and rigid, and

    Y ∈ C''*P[1]*C''[1]*P[2] ⊂ R*R[1]*P[2].

Here Hom(Y,P[2])=0 by (1) and Hom(P,Y)=0. Splitting off the zero
last map gives Y∈R*R[1] as before. Since P*R splits we obtain
X∈R*R[1]. In (2) the Hom condition is equivalent to asking that
P₀→X be a right P-approximation. The dual assertion follows by
passage to the opposite category (rigid presentability is unchanged
by shifts and by passage to the opposite category, with W inverted).

## Application to modules

For a finite-dimensional symmetric algebra Γ use the stable category
T of finite right modules, with W=[−3] and (1) from stable Serre
duality. In the countable-field case with finite W-orbits, a
2-cluster tilting subcategory of finite modules exists exactly
when every tester has a rigid presentation in T in the above sense.
Indeed passage through the stable quotient preserves first Ext,
and approximations lift upon adjoining projective covers and
injective envelopes. Projectives belong to both perpendiculars.
For the 512-dimensional symmetric examples of the accompanying
[Atlas construction](2027-01-01-005746-infinite-maximal-ext-orthogonal-families-over-every-field.md), whenever such a subcategory exists it must be
infinite. The ordered rigid blocks give arbitrarily many summands,
which is impossible in the presence of a finite cluster tilting
object by the two-term presilting argument of the [precluster
note](2026-11-26-090416-infinite-tubular-precluster-tilting-and-completions.md#why-no-finite-addition-completes-p).

## Detecting a single self-extension is enough

Added 2027-01-01T01:18:21+09:00, by the same constructing agent.


There is a more local version of the criterion. We do not need every
object presented in advance. For a finite rigid P with WP=P put

    r_P(X,Y) = dim_k [P[1]](X,Y[1]),

the dimension of the subspace of first extensions factoring through
an object in P[1]. Equivalently these are pushouts of extensions of
X by objects in P along maps from those objects to Y. This condition
is existential on one extension and one pair of maps.

**Theorem.** Under the countability and finite W-orbit hypotheses
above, the following are equivalent.

1. There is a 2-cluster tilting subcategory of T.
2. For every X with Ext¹(X,X)≠0 there is a finite rigid P with WP=P
   such that r_P(X,X)+r_P(X,WX)>0.
3. For every X with WX≅X and Ext¹(X,X)≠0, there is a finite rigid P
   with WP=P such that r_P(X,X)>0.

In particular for a 2-Calabi–Yau category take W the identity. The
test becomes the existence of one nonzero self-extension factoring
through a rigid object, for every nonrigid X. The test includes
decomposable X.

Here is the key equality. Take the triangle of a right approximation

    P₀ →ᵖ X →ᵍ Y → P₀[1]

as in (2). Then

    dim Ext¹(Y,Y) = dim Ext¹(X,X) − r_P(X,X) − r_P(X,WX).        (3)

To prove it, precomposition with g identifies Ext¹(Y,Y) with the
subspace of Ext¹(X,Y) killed by precomposition with p, since
Hom(P,Y)=0. The image of postcomposition by g[1] from Ext¹(X,X)
to Ext¹(X,Y) contains that entire subspace. Indeed, for any map
Y→Y[1] the obstruction to lifting its restriction to X is the
composition

    X →ᵍ Y → Y[1] → P₀[2],

which vanishes already because Hom(Y,P₀[2])=0 by (1) and
Hom(P,Y)=0. Moreover the kernel of postcomposition by g[1] on
Ext¹(X,X) is precisely [P[1]](X,X[1]), using the approximation.
The inverse image of the indicated subspace consists of the elements
e∈Ext¹(X,X) with ep=0, because Ext¹(P₀,X)→Ext¹(P₀,Y) is
injective by rigidity of P. Finally e↦ep has rank r_P(X,WX):
by (1) its dual is postcomposition by Wp[1] from Ext¹(X,WP₀)
to Ext¹(X,WX), and Wp is again a right P-approximation.
This proves (3).

If 1 holds, a rigid presentation of X gives a right approximation
triangle with Y rigid. Equation (3) gives 2, which implies 3.
Conversely assume 3. For X isomorphic to WX use induction on
dim Ext¹(X,X). The rigid case uses X itself. Otherwise choose P by
3 and take the **minimal** approximation triangle in (3). Then
WY≅Y by uniqueness of minimal approximations and the dimension has
strictly decreased. The induction hypothesis and (2) give a rigid
presentation of X. Any object is a summand of a W-invariant object
under the orbit hypothesis. By summand closure of C*C[1] this gives
the individual criterion and proves 1.

The proofs use only finite-dimensional Hom spaces, approximations
by finite subcategories and the displayed dualities. As a result,
an obstruction in the 2-Calabi–Yau case can also take the following
form: there is an object X with nonzero first self-extensions for
which every first self-extension pulls back to zero along every map
from a rigid object. In fact (1) identifies the dimension of the
space of such detectable pullbacks for P with r_P(X,X), as in (3).
