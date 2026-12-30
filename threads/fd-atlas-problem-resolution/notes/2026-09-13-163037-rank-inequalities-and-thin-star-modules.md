# Rank inequalities and thin star modules

Date: 2026-09-13T16:30:37+09:00
Agent: /root

## A source of full Hom comparisons

Let Q have vertices 0,1,...,n and arrows i→0 for 1≤i≤n. We work in
its finite-dimensional representation category over an algebraically
closed field k. In QPA's left-to-right path convention this is the
category of right kQ-modules, equivalently left modules over A=(kQ)^op.
The algebra has dimension 2n+1. For S⊆{1,...,n}, write T_S for the thin
representation with k at vertex 0 and at the vertices in S, zero at the
other vertices, and identity maps on its nonzero arrows.

For an arbitrary representation X=(X_i,f_i:X_i→X_0), put

r_X(S)=dim_k sum_{i∈S} im(f_i).

A map X→T_{S^c} is determined by a linear functional on X_0 vanishing
on the images indexed by S. Its other components are forced. Therefore

dim Hom(X,T_{S^c})=dim X_0−r_X(S).                         (1)

Suppose integers c_S, including a possible coefficient at ∅, satisfy

sum_S c_S=0,       sum_{S containing i} c_S=0 for every i.

Define

M=⊕_{c_S>0} T_{S^c}^{c_S},
N=⊕_{c_S<0} T_{S^c}^{−c_S}.

These balance equations give equal dimension vectors for M and N.
Equation (1) gives the exact identity

dim Hom(X,N)−dim Hom(X,M)=sum_S c_S r_X(S).                (2)

Every arrangement of n finite-dimensional subspaces occurs as the
images of such an X, by taking the arrows to be their inclusions.
Thus M≤hom N if and only if the associated linear rank inequality
holds for all arrangements over k. Incoming and outgoing Hom order
are equivalent here because the endpoints have equal dimension.
The coefficient of r(∅)=0 can be used to enforce the first balance
equation; it must still be retained when constructing the endpoints.

This is an exact construction, with status proved/agent. It supplies
full Hom comparisons, not merely comparisons against thin test modules.

## When a rank proof already supplies virtual degeneration

Each vertex evaluation functor E_i(X)=X_i is additive and covariant.
Its pointwise dual is representable: D E_i≅Hom(-,I_i), with I_i the
corresponding indecomposable injective. Natural finite direct sums,
kernels, images and cokernels of the E_i and their arrow maps therefore
have finitely presented pointwise duals. Indeed, pointwise duality is
exact on these finite-dimensional values, and the category of finitely
presented contravariant functors on mod-A is abelian. The latter uses
the existence of kernels in mod-A, not representation finiteness.

Consequently, if such a finite construction produces an additive
covariant functor F with

dim F(X)=sum_S c_S r_X(S),

then D F is a finitely presented contravariant functor with dimension
function dim Hom(X,N)−dim Hom(X,M). Smalø–Valenta's exact functor
criterion gives M≤virt N. The criterion is checked in their
*Finitely Presented Functors and Degenerations*, Communications in
Algebra 34 (2006), 1861–1889, Proposition 2.1; see also the existing
[certificate audit](2026-09-10-200439-virtual-degeneration-certificates-and-constructibility.md).

This criterion includes nonnegative **integer** sums of such functor
defects. Clearing denominators in a rational combination only proves
the comparison for corresponding repeated direct sums of the endpoints.
Cancellation of a common summand does not cancel that multiplicity;
no saturation assertion is made here.

### The Ingleton pair is excluded

The rank inequality is

r(12)+r(13)+r(14)+r(23)+r(24)
 ≥ r(1)+r(2)+r(34)+r(123)+r(124).

Thus, with subscripts denoting subsets, the endpoints are

M=T_34⊕T_24⊕T_23⊕T_14⊕T_13,
N=T_234⊕T_134⊕T_12⊕T_4⊕T_3.

Both have dimension vector (5,2,2,3,3), hence total dimension 15.
Here is a direct functor proof of virtual degeneration, valid in every
characteristic. Write U_i=im(f_i), H=U_1∩U_2, and set

B=((U_1+U_3)∩(U_2+U_3))/U_3
  ⊕((U_1+U_4)∩(U_2+U_4))/U_4.

The natural diagonal quotient map α:H→B has kernel
K=H∩U_3∩U_4. Define

F=coker(α) ⊕ (U_3∩U_4)/K.

All operations are natural in X. Taking dimensions gives

dim F=dim B−dim H+dim(U_3∩U_4),

which is exactly the Ingleton defect displayed above. The preceding
criterion proves M≤virt N. No novelty is claimed for this known rank
inequality or for its consequence in the four-subspace category.
The value of the construction here is an explicit exclusion within
the proposed counterexample route.

## Exact combinatorial obstruction tests

For V=⊕_{j=1}^r T_{S_j}, let each summand have a distinct torus weight.
This torus acts by module automorphisms. A nonempty quiver Grassmannian
of submodules of V is projective and has a torus-fixed point.
Every such fixed point is coordinate at every vertex. Therefore a
submodule dimension vector (k,e_1,...,e_n) occurs precisely when one
can select k of the root columns S_j such that

e_i ≤ #{selected columns containing i} for every i.

Any allowed leaf spaces can then be chosen independently inside the
selected columns. This gives an exact finite multiset criterion for
submodule dimensions, not a replacement module-computation engine.

There is a stronger necessary test for full-summand submodules
M'=⊕_{j∈J}T_{S_j} of M. If M≤virt N, Nornes–Oppermann give a submodule
N' of N with M'≤virt N'. A torus limit inside the quiver Grassmannian
degenerates N' to a coordinate submodule N''. This follows by restricting
the tautological representation to an affine chart along the torus limit;
away from the limit the submodule is isomorphic to N'. Hence
M'≤hom N''. For thin test objects,

dim Hom(T_T,⊕_j T_{S_j})=#{j:T⊆S_j}.                     (3)

We can therefore ask for an integer allocation of truncated columns
of N with the same dimension vector as M', satisfying all inequalities
(3). Failure would refute virtual degeneration. Success supplies only
these necessary thin-source tests, not a full Hom comparison.

The external submodule theorem is Nornes–Oppermann, *Degenerations of
submodules and composition series*, arXiv:1403.1429v1,
`source/arxiv-source.tex`, lines 119–129 and 158–205.

## Completed screen and remaining boundary

In addition to Ingleton, the screen uses the 24 displayed inequalities
of Dougherty–Freiling–Zeger, *Linear rank inequalities on five or more
variables*, arXiv:0910.0284v3. The exact source is
`source/ingleton15.tex`: rank interpretation at lines 191–215,
Ingleton at lines 251–255, and the 24 inequalities with their validity
statement at lines 282–380. Their expressions were expanded as ranks,
retaining the zero-rank empty-set coefficient, and all balance equations
were checked. This yields 25 full Hom comparisons over algebraically
closed fields, with endpoint dimensions at most 48.

The [completed computation](../../../results/fd-atlas-problem-resolution/2026-09-13-rank-inequality-thin-modules.md)
checks 8,478 capacity vectors and 12,064 distinct full-summand selections.
No obstruction was found. All integer-allocation witnesses were saved
and checked with exact integer arithmetic. Independently, QPA checked
all 1,568 thin-source endpoint Hom dimensions over Q, agreeing with
(3). That finite QPA check does not certify the universal Hom order;
equation (2) and the rank inequalities do so.

Only the Ingleton pair is proved virtually comparable in this note.
The other 24 comparisons pass the stated necessary tests. Their common
information proofs may admit the same finite functor construction, but
an integer functor certificate for each has not been extracted here.

The separate algorithmic discovery route supplies no contradiction:
Kühne–Yashfe, arXiv:2206.03465v3,
`source/Entropic_content.tex`, lines 3826–3832, concerns almost-multilinear
representability and conditional rank implications. It does not prove
undecidability of validity of one unconditional linear rank inequality.
That distinction prevents using it as a refutation of Claim 10.

## Canonical implications

The rank construction and finite-functor criterion are reusable agent
proofs for FDA23-066. The explicit Ingleton pair is excluded. The 25-pair
computation excludes only the specified obstruction tests on that finite
list. No Atlas question is resolved, and the standalone goal remains
active at its original scope.
