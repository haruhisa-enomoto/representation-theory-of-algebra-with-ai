# The contraction space at an indecomposable submodule

Date: 2026-12-29T18:16:42+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check.

Use a finite-dimensional basic algebra A over an algebraically
closed field, a finite A-module W, and a configuration

    K ⊂ W⊗V,      r=dim V>0.

Here K is an A-submodule, and we assume:

1. Its linear stabilizer algebra on V consists of scalars, and its
   orbit under GL(V) is open in the submodule Grassmannian.
2. Its coefficient contractions (1⊗λ)K for λ in V* span W.
3. There is no nonzero w with w⊗V⊆K.

The last two normalizations are achieved by trimming W to a section.
We assume them on the configuration under discussion. Write

    H=Hom_A(K,W),     C=End_A K,     h=dim H−r.

Identify V* in H by contraction. This is indeed injective: a
nonzero λ killing K would give a nonscalar rank-one stabilizer
for r>1. We exclude the degenerate case W=K=0 when r=1.

The [open orbit calculation](2026-12-29-121842-coefficient-flags-and-open-orbits-of-submodule-configurations.md)
gives dim C=1+rh, and C-units act with an open orbit at V* on
the Grassmannian of r-spaces in H, by precomposition. Indeed
varying the embedding of K gives an open orbit on the Hom space
under GL(V) times these units, and one can pass from injective
maps V*→H to their images.

## All submodule tests

For every A-submodule I⊆W, put H_I=Hom_A(K,I). Then

    dim{λ∈V* : (1⊗λ)K⊆I} = max(0,dim H_I−h).                    (1)

In fact H_I is a C-submodule in H for the right action by
precomposition. Its dimension of intersection with V* is therefore
the minimum on the Grassmannian. Dually write N=(W⊗V)/K and
h'=dim Hom_A(W,N)−r. Applying (1) to N*⊂W*⊗V* gives

    dim{v∈V : I⊗v⊆K} = max(0,dim Hom_A(W/I,N)−h').               (2)

Here both formulas are simultaneous for all I. In particular
whenever neither right-hand side is positive the two tests
lose all vectors at once. For an indecomposable K and h>0 the
subspaces in (1) satisfy an additional constraint below.

## A fixed complement for indecomposable K

Suppose K indecomposable. Then H has a unique right C-submodule L
of dimension h, and every right C-submodule is comparable with L.
Moreover L has the following properties.

* H=V*⊕L, and every complement of L is carried onto V* by a unit of C.
* Writing D for the sum of all images of maps in L, every I with
  nonzero left-hand side in (1) contains D. For the other I all
  maps K→I have image in I∩D.
* If the A-socle of W is multiplicity-free, each map in L
  lowers the socle filtration by at least one. If W is
  distributive, it also lowers the occurrence index at each vertex.

The first assertion follows from the open orbit and locality of C.
Indeed a composition series gives some submodule L of dimension h,
and V* is transverse to L by openness. On the affine complement
chart the scalar subgroup acts trivially and the unipotent radical
has closed orbits by the same theorem as in the
[local complement calculation](2026-12-29-121842-transverse-graphs-and-radical-actions-on-marked-coefficients.md).
The open orbit is therefore the whole chart. The intersection
dimension of any C-submodule with all complements is constant,
forcing comparability with L. Apply this to H_I for the second
assertion.

## Lowering every occurrence index

First assume only that the socle of W is multiplicity-free. Then
L kills the socle of K. Indeed for x in a single vertex of
that socle, all g∈H send x into one line. If some ℓ∈L is
nonzero on x, the kernel of evaluation at x contains a
complement to L. But every complement separates the points
of K, since V* does and all complements are conjugate by units
of C. Therefore L kills x. Applying this to (rad A)^{a−1} x
gives

    ℓ(soc^a K) ⊆ soc^{a−1} W.

Now assume W distributive. At vertex i let R=e_i A e_i. By the
[local chain criterion](2026-12-22-055144-hom-between-distributive-modules-and-common-sections.md)
W_i=e_i W has a unique R-submodule W_{i,a} of length a for
0≤a≤d_i=dim W_i. Write

    K_{i,a}=K ∩ (W_{i,a}⊗V).

Then each g∈H carries K_{i,a} into W_{i,a}. Indeed K_{i,a}
is killed by (rad R)^a, and the subspace of W_i killed by this
power is precisely W_{i,a}, by uniseriality. For K indecomposable,

    ℓ(K_{i,a}) ⊆ W_{i,a−1}        (ℓ∈L, 1≤a≤d_i).                (3)

To see this consider first the socle line W_{i,1}=k w. If
ℓ(x)≠0 for x∈K_{i,1} and some ℓ∈L, the H-functional
g↦g(x)/w (meaning the coefficient on w) does not kill L.
Its kernel thus contains a complement to L. But every complement
separates the points of K, since V* does and all complements are
conjugate by units of C. Hence such ℓ,x cannot exist.
For a>1 use an element of (rad R)^{a−1} mapping W_{i,a}
onto W_{i,1}. Its kernel on W_{i,a} is W_{i,a−1}, giving (3).
In fact the proof of (3) needs neither the second nor the third normalization.

In particular D⊆⊕_i W_{i,d_i−1}, omitting zero components.
More precisely the same strict drop holds on every A-submodule
J of W, by applying (3) with a=dim e_i J. This gives a finite
filtration of coefficients. Put D₀=W and let D_{j+1} be the
sum of the images of K∩(D_j⊗V) under all maps in L. Then all
D_j are A-submodules and D_j=0 for j≥max_i d_i.

For an explicit rank estimate let U_{i,a}⊆V be the subspace
specified by K_{i,a}/K_{i,a−1} in
(W_{i,a}/W_{i,a−1})⊗V=V. Put u_{i,a}=dim U_{i,a}.
Equation (3) gives

    h ≤ Σ_i Σ_{a=2}^{d_i} (a−1) u_{i,a}.

There is also a simultaneous constraint. The map H→⊕_{i,a} U_{i,a}*
given by the diagonal actions on the successive layers has image
exactly that of V* by restriction, since L contributes zero.
On this image the C-action is a quotient of its action on H/L,
so after a common choice of basis every operator from C acts
triangularly with a constant diagonal.

The statements for indecomposable N are dual. They do not require
indecomposability of K as well.

## Consequence in a triangular heart with a scalar negative corner

Use the [upper heart over the largest stage](2026-12-29-175143-the-tilt-at-a-supported-list-on-its-largest-stage.md) at a
supported singleton U and assume its algebra Γ has eΓe=k at the
only negative simple U. Its projective at e is then simple:
otherwise its top and a simple socle would both have type U,
contrary to the one-dimensional e-part. Write A=Γ/ΓeΓ and
W=I_e/U for the quotient of the injective hull of U. Thus a
module cogenerated by I_e is equivalently a configuration
K⊂W⊗V, with V the e-space. Indeed one embeds it into I_e⊗V
by the adjunction at e. Its e-trace is precisely U⊗V, so each
intermediate submodule is a configuration and the morphisms
are exactly the maps on V preserving them.

Let X be a sufficiently long old label
which is a brick in G with socle supported at U. For its
configuration K, the open orbit hypothesis holds. Indeed at
fixed dimensions the construction takes a point of the submodule
Grassmannian to an intermediate object of I_e⊗V with fixed
composition vector in G. The property that this object is
ordinary is open: it is right Hom-perpendicular to the shifted
torsion class of G, which has a finite generator by functorial
finiteness of the chamber. Shrink to the open locus on which the ordinary module lies
in the functorially finite torsion class of the
[stage transfer](2026-12-13-035704-the-minimum-rank-hypotheses-at-finite-stages-and-on-images-of-tilting-modules.md)
containing long labels. This is a Hom vanishing against a fixed
module. The ordinary module varies algebraically locally on
the ordinary locus. For example apply ordinary cohomology to the
derived inverse of the classical tilting equivalence, using a
finite projective resolution of its fixed bimodule on the side
that is tensored. The two-term projective computation has fixed
dimensions and zero negative cohomology there. Ordinary bricks
in this torsion class of fixed vector are finite by its
equal-class test and the brick-finiteness per vector there.
Thus near the chosen point we have finitely many orbits of the
same dimension, and each is open there.

The socle of W is multiplicity-free without assuming that W
is distributive. Indeed if a simple S_i occurs twice, the
infinitely many different lines give pairwise Hom-orthogonal
length-two configurations. Each one is either ordinary or
shifted in G. In fact a nonzero proper shifted subobject would
have to be its socle U, which is ordinary. This proves the
dichotomy by the cohomology sequence. Each extension in question also has one of the two signs at
the cut of G since its only proper nonzero subobject is U, hence its
torsion radical is zero or everything. The ordinary objects
therefore belong to t_S or f_S, while the shifted objects come
from g_S^⊥⊆f_S. Infinitely many members thus give a common-class
orthogonal family on one pure sign of the largest stage, by the
unimodular class transformation. This contradicts the pure-sign
equal-class test.

For each S_i in the socle of W one has
H_{S_i}=Hom_G(X,S_i) nonzero. For an ordinary S_i this follows
from the [fixed tests](2026-12-29-135725-linear-growth-for-fixed-tests-in-the-tilted-heart.md)
over the stage. For a shifted S_i=J[1] use the first-extension
version for fixed J∈f_S. In fact this dimension is bounded
below by a fixed multiple of the ordinary length of X.

Suppose now W is distributive as well. Then for each simple
submodule S_i of W the corresponding rank-one configuration
X(S_i) lies in f′. Indeed Γ acts faithfully on I_e
since every projective has socle supported on U. Dually W is
faithful over A as can also be seen from the embedding of
each projective with top away from e into a power of I_e.
Use a rank-one element of e_i A e_i carrying the top local
occurrence of W_i onto S_i and killing lower ones, available
by uniseriality, using the identity at multiplicity one.
Its image on W is S_i. The projective with top S_i identifies
in the e-adjunction with the configuration over W_i* whose
A-part is A e_i acting on W_i. The element just chosen
generates across this configuration a copy of X(S_i):
it is a vector in S_i tensored by a nonzero fixed functional
on W_i. Thus X(S_i) is a submodule of a negative projective.

Consequently for sufficiently long X there are no maps
X→X(S_i). In the case of negative labels this follows by
the label property, and for positive ones by signs. Thus
H_{S_i}⊆L if K is indecomposable. It follows from (3) that each simple in the socle of W has
multiplicity at least two in W. Moreover any I with
Hom_G(X,X(I)) nonzero contains the whole socle of W,
by the assertion on D above. When applying (3), the second
normalization is harmless: faithfulness on Γ is not needed
there, since the proof of (3) uses only that all complements
separate K and that there is no linear relation on the
contractions. The third normalization was likewise unnecessary.

The last conclusions use distributivity and indecomposability.
The strict drop in the socle filtration uses only indecomposability. In particular the argument
does not assume that all configurations are ordinary.

Correction (2026-12-29, brick subagent). The restriction and equal-class
arguments above now specify the sign or the transferred class used. A map
from a negative to a positive may fail to be linear over the stage.
