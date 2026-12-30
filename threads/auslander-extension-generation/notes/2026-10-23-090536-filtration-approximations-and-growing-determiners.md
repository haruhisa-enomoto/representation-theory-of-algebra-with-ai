# Filtration approximations and growing determiners

Date: 2026-10-23T09:05:36+09:00
Agent: Codex (constructing agent)

Status: proved/agent, not independently audited or owner-checked. These are
applications of established Auslander theory. No novelty is claimed for the
general approximation criterion, the non-finiteness of homogeneous tubes, or
Ringel's parametrization of cyclic regular modules. The useful outcome is an
explicit connection between semibrick filtration depth, approximation failure,
and the size and coordinates of minimal determiners. No computations or data
outputs were used.

## 1. Approximations from finite Auslander data

Let A be a finite-dimensional k-algebra, X an additive, summand-closed full
subcategory of mod A, and Y a module. Define its trace subfunctor by

    T_X(Z,Y) = sum_{X in X} Im(Hom(Z,X) x Hom(X,Y) -> Hom(Z,Y)).

The sum means finite sums of composites. Since X is additive, each element
factors through one object of X. For a fixed module C, this is an
End(C)^op-submodule of the finite-dimensional space Hom(C,Y).

Take the right-minimal map h_C: H_C -> Y corresponding to T_X(C,Y) under
the Auslander bijection. Then:

1. Every map X -> Y with X in X factors through h_C.
2. Y has a right X-approximation if and only if H_C belongs to X for some C.

For (1), if g:X->Y and a:C->X, then ga belongs to T_X(C,Y). Right
C-determination of h_C gives the factorization of g. Thus if H_C belongs
to X, h_C is a right approximation. Conversely, a minimal right
X-approximation f has source in X and has a finite right determiner C.
Its image under Hom(C,-) is exactly T_X(C,Y), so uniqueness identifies
it with h_C up to source isomorphism.

There is also a finite certificate for a proposed approximation f:X_0->Y,
where X_0 belongs to X. If f is right C-determined, then

    f is a right X-approximation
      iff Im Hom(C,f) = T_X(C,Y).

This does not make the trace automatically computable. It replaces the
universal factorization test by one submodule equality once the determiner
and the trace are available. In particular, merely matching the trace at
an arbitrary test module is insufficient: the determination hypothesis
is essential.

## 2. A criterion for an increasing sequence of subcategories

Suppose X_1 is contained in X_2, and so on, with X their union. Suppose
Y has a right X_n-approximation f_n:X_n'->Y for each n. Their equivalence
classes are increasing in the factorization order: f_n factors through
f_(n+1). The following conditions are equivalent:

1. Y has a right X-approximation.
2. The classes [f_n] are eventually constant.
3. There is a finite module D such that infinitely many f_n are right
   D-determined.

Proof. If f:X'->Y approximates X, then X' lies in X_N for some N. For
n>=N, f and f_n factor through each other. Conversely, if the classes
stabilize at N, a map from an object of X factors through some f_n and
therefore through f_N. This proves (1) iff (2). Every map has a finite
determiner, and right determination is invariant under right equivalence,
so (2) implies (3).

For (3), choose an increasing subsequence n_j on which D determines f_n.
The submodules Im Hom(D,f_(n_j)) form an ascending chain inside the
finite-length End(D)^op-module Hom(D,Y). The chain stabilizes. Injectivity
of the Auslander bijection implies that the corresponding maps are right
equivalent. Since the subsequence is cofinal and the whole sequence is
increasing, the whole sequence stabilizes. QED.

Consequently, if Y has no right X-approximation, then for every D all
sufficiently large f_n fail to be right D-determined. Equivalently, their
minimal determiners eventually leave add D. This is a statement about a
cofinal family of approximations, not about all maps from X: even mod A
has maps with arbitrarily many different determiners when A is of infinite
representation type.

There is a precise limitation. For every fixed C the spaces
Im Hom(C,f_n) still stabilize, because Hom(C,Y) is finite-dimensional;
their union is T_X(C,Y). Thus pointwise stabilization of all finite Hom
tests is automatic and does not imply the existence of an approximation.
The changing determiners distinguish this from stabilization of maps.

## 3. A semibrick and its extension layers

Work in rep_k(1 ==> 2), with k algebraically closed. Let P_m have spaces
k^m and k^(m+1), with arrows x |-> (x,0) and x |-> (0,x); P_0=S_2.
Let Y=S_1=(k,0), the simple injective. For lambda in k, let

    R_(lambda,j) = (k^j, k^j; I, J_j(lambda)),

where J has ones on its superdiagonal. Put ell_j=(1,0,...,0), a cyclic
covector for J_j(lambda).

Fix distinct lambda_1,...,lambda_r, where r>=1, and let
B={R_(lambda_i,1):1<=i<=r}. This is a semibrick. Let B_n denote the
summand closure of n successive extensions of add B. These are filtration
layers with factors in add B; n is not the total number of simple factors.
Then

    B_n = add{R_(lambda_i,j): 1<=i<=r, 1<=j<=n}.

Indeed, representations with first arrow invertible identify with finite
k[t]-modules. The subcategory supported at these eigenvalues is a direct
sum of nilpotent primary categories. A filtration with n semisimple
factors implies Loewy length at most n, and the radical filtration gives
the converse. This also proves that

    W = Filt B = union_n B_n

is a wide, extension-closed subcategory.

Consider

    f_n : direct_sum_i R_(lambda_i,n) -> S_1,

whose vertex-1 functional is the sum of the ell_n on the blocks.
This is the minimal right B_n-approximation of Y. To see universality,
the inclusion R_(lambda,j)->R_(lambda,n), j<=n, restricts ell_n to
ell_j, and the rows ell_j q(J_j(lambda)) exhaust every linear functional
on k^j. Hom between different primary components is zero. These facts
give all maps from every indecomposable in B_n.

For minimality, put N=rn and T=direct_sum_i J_n(lambda_i), acting on V=k^N,
and let ell be the indicated row. Its annihilator polynomial is

    p_n(t)=product_i (t-lambda_i)^n,       degree p_n=N.

The rows ell,ell T,...,ell T^(N-1) form a basis of V*. One can see this
from cyclicity in each block and the Chinese remainder theorem. If an
endomorphism a of the source satisfies ell a=ell, it commutes with T,
so all these rows satisfy ell T^j a=ell T^j. Thus a=1.

## 4. The exact determiner and its coordinates

The kernel of f_n has dimension vector (N-1,N) and is P_(N-1).
For justification, a regular submodule of this kernel would give a
nonzero T-invariant subspace inside ker ell. Cyclicity of ell excludes
that. A submodule of a regular Kronecker module has only preprojective
and regular summands, so the kernel is preprojective. Its dimension
difference is one, hence it is one indecomposable, P_(N-1). This is also
the special case of Ringel's proposition `main0` cited below.

The determiner formula for a minimal epimorphism gives

    C(f_n)=tau^(-1) P_(N-1)=P_(N+1).

There is no additional projective summand in this formula for an
epimorphism. In particular, the exact minimal determiner is P_(rn+1).

The Auslander coordinates can be written explicitly. Identify
Hom(P_m,Y) with k^m. A map P_m->(V,V;I,T) is specified by v in V:
its vertex-1 map has columns v,Tv,...,T^(m-1)v. Consequently

    Im Hom(P_m,f_n)
      = {(ell v, ell Tv, ..., ell T^(m-1)v): v in V},
    dim Im Hom(P_m,f_n) = min(m,rn).

At the minimal determiner m=N+1 this image is a hyperplane. If
p_n(t)=c_0+c_1 t+...+c_N t^N, then that hyperplane is

    c_0 x_0+c_1 x_1+...+c_N x_N=0.

The identity follows from ell p_n(T)=0, and dimension proves equality.
Thus this particular Auslander coordinate records both the support of
the semibrick, through the roots, and its filtration stage, through their
multiplicities. It is more information than the integer N alone.

For one tube at lambda=0, the successive hyperplanes are simply
x_n=0 in Hom(P_(n+1),Y)=k^(n+1). For one arbitrary tube they are the
linear recurrence with characteristic polynomial (t-lambda)^n.
For example n=2 gives x_2-2 lambda x_1+lambda^2 x_0=0.
These formulas remain valid in positive characteristic; no assertion
about an embedded rational normal curve is needed.

## 5. Approximation failure and a derived consequence

At m=rn+1, the image for f_n has dimension rn, whereas the image for
f_(n+1) has dimension rn+1. Hence f_(n+1) does not factor through f_n,
although f_n factors through f_(n+1). The approximation sequence never
stabilizes, and Y has no right W-approximation.

On the other hand, for each fixed preprojective P_m the image becomes all
of Hom(P_m,Y) once rn>=m. A calculation using any fixed finite list of
these test modules eventually reports no further change. The minimal
determiners P_(rn+1) supply the missing tests exactly. For arbitrary fixed
test modules the images likewise stabilize at the trace, as in Section 2;
they need not stabilize at the whole Hom space.

There is a derived-category consequence with the same witness. In
T=Db(rep_k(1 ==> 2)), let U=thick B. Since the algebra is hereditary and
W is wide, U consists of finite direct sums of shifts of objects of W:
cones have cohomology given by kernels, cokernels and extensions in W,
and every bounded complex splits into its cohomology shifts. Since Y is
injective, maps from an object of U to Y come only from its unshifted
W-summands. Thus a right U-approximation of Y would give a right
W-approximation. None exists. In particular, U->T has no right adjoint.
This is an explicit obstruction to right admissibility, not a new
classification of thick subcategories or admissible subcategories.

## 6. Literature boundary and next use

The main checked source is Ringel, *The Auslander bijections: how morphisms
are determined by modules*, [arXiv:1301.1251v2](https://arxiv.org/abs/1301.1251v2).
The local source is
`references/items/arxiv/1301.1251v2/source/arxiv-source.tex`.
The relevant checked locators are lines 788--818 for the minimal determiner
formula; the Kronecker calculations and lemma `extension` near lines
3790--3890; and proposition `main0` and the following cyclic-module
discussion, lines 4360--4468. The last part already parametrizes strongly
regular modules by hyperplanes in Auslander lattices. The polynomial
formula above is an explicit coordinate calculation inside that known
parametrization, not a new parametrization theorem.

Sections 1--2 are elementary consequences of the full Auslander bijection.
They are equivalent criteria for approximation existence, not solutions
of a general functorial-finiteness problem. Sections 3--5 supply the
specific application and a quantitative witness. Literature search did
not establish novelty, and none is asserted.

The next substantive use would be a structural bound on the minimal
determiners of approximations to filtration layers for a class of
semibricks or extension-closed subcategories. Such a bound would force
stabilization by Section 2. The homogeneous-tube calculation rules out
any bound depending only on the number of bricks: r=1 already has
unbounded determiners. No broader finiteness theorem is proved here.

## Canonical implications

Extend this thread's current application map from extension membership
to approximation existence for increasing extension layers. Record the
general stabilization criterion and the explicit semibrick calculation.
Retain the existing ghost results and their source credit. No existing
question-driven program, excluded relative bridge, or manuscript is changed.
