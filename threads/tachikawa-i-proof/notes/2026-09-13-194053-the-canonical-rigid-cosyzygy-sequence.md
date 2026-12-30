# The canonical rigid cosyzygy sequence

Date: 2026-09-13T19:40:53+09:00
Agent: /root
Status: proved/agent; conditional structure, not a proof of Tachikawa I

Let A be finite-dimensional over any field k, D=Hom_k(-,k), and assume

    Ext_A^i(DA,A)=0 for every i>0.                    (TC1)

Use finite left modules. Write the minimal injective resolution of A as

    0 -> C_0=A -> I^0 -> C_1 -> 0,
    0 -> C_j -> I^j -> C_(j+1) -> 0  for j>=1.

Thus C_j is the actual j-th injective cosyzygy. Put tau=tr_A(DA), the
trace of the left injective cogenerator in A, and Q=A/tau.

The purpose is to extract a consequence of the full hypothesis without
assuming that DA or the diagonal embeds in a projective module.

## 1. The last nonzero regular Ext is exactly determined

Every finite injective is in add(DA), so

    Ext_A^{>0}(I^j,A)=0 for all j>=0.                 (1)

For n>=1, the truncated injective resolution

    0 -> A -> I^0 -> ... -> I^(n-1) -> C_n -> 0        (2)

is therefore an Ext(-,A)-acyclic resolution of C_n. Applying Hom(-,A)
computes its derived Hom into A by the finite complex

    Hom(I^(n-1),A) -> ... -> Hom(I^0,A) -> End(A),

in degrees 0,...,n. This assertion also follows by repeatedly using
the long exact Ext sequences; it does not assert that any I^j is
projective. Consequently

    Ext_A^p(C_n,A)=0 for p>n,
    Ext_A^n(C_n,A)=coker[Hom_A(I^0,A)->End_A(A)].      (3)

Identify End_A(A) with the underlying right A-module A by evaluating
at 1. The image in (3) is tau. In fact a map A->an injective module
extends over its injective envelope I^0, so this image is exactly the
ideal of regular endomorphisms factoring through finite injectives.
For a factorization A->DA->A, its value at 1 is a value of a map
DA->A; conversely every such value is obtained by mapping 1 to the
chosen element of DA. Finite sums give the trace ideal.

Thus, naturally as right A-modules,

    Ext_A^n(C_n,A)=Q.                                (4)

With the connecting-map convention defined by Yoneda splicing, the
class of (2) corresponds to 1+tau. Properness of tau is equivalent to
failure of self-injectivity: tau=A gives a split surjection (DA)^r->A,
whereas an injective A belongs to add(DA) and has full trace.

In particular, if A is not self-injective then Q!=0, every C_n is
nonzero, and n is exactly the largest degree of nonzero Ext_A(C_n,A).
This excludes termination of the minimal injective resolution, but
does not exclude an infinite resolution.

## 2. Self-orthogonality and the nonzero mixed extensions

Dimension shifting in the second variable uses injectivity of each
I^j and gives, for every finite X and p>0,

    Ext_A^p(X,C_n)=Ext_A^(p+n)(X,A).                  (5)

Combining (3)--(5) proves

    Ext_A^{>0}(C_n,C_n)=0,
    Ext_A^{>0}(DA,C_n)=Ext_A^{>0}(C_n,DA)=0.          (6)

Thus DA direct_sum C_n is self-orthogonal for each n. For m>=1,
n>=0 and p>0, the same calculation proves

    Ext_A^p(C_m,C_n)=0 when p>m-n,
    Ext_A^(m-n)(C_m,C_n)=Q when m>n.                 (7)

The second is an isomorphism of k-vector spaces; no multiplication on
this positive-degree Ext group is being asserted. In particular, the
canonical segment

    0 -> C_n -> I^n -> ... -> I^(m-1) -> C_m -> 0

is nonzero when m>n and Q!=0. Under (5) its class maps to the full
splice (2), whose class is 1+tau. Successive segments compose by
Yoneda splicing to the longer nonzero segment.

This also shows why adjoining many C_n's is not a self-orthogonal
construction. For distinct m>n, the mixed Ext in degree m-n is
nonzero. Even adjacent terms have Ext_A^1(C_(n+1),C_n)=Q. The sequence
does not produce arbitrary self-orthogonal summand counts.

For completeness, C_n has no nonzero injective summand for n>=1.
If an injective J were a summand, the inclusion J->C_n would lift to
I^(n-1), because

    Ext_A^1(J,C_(n-1))=Ext_A^n(J,A)=0.

This lift is monic and its image is disjoint from C_(n-1), contrary
to the essentiality of C_(n-1)->I^(n-1) in the minimal resolution.

## 3. The dimensions tend to infinity in any counterexample

Assume A is not self-injective. Formula (4), together with (3), makes
the C_n pairwise nonisomorphic: their last nonzero regular Ext degrees
are different. Each is rigid by (6), meaning Ext_A^1(C_n,C_n)=0.

Here is the finite-dimensional geometric fact needed to pass from
pairwise nonisomorphism to growth. Over an algebraically closed field,
there are only finitely many rigid modules of any fixed vector-space
dimension d. Indeed their algebra actions are points of the affine
scheme of d-dimensional representations. The quotient of the tangent
space at M by the tangent space to its GL_d orbit is Ext_A^1(M,M):
first-order changes of an action are derivations into End_k(M), and
first-order changes of basis are inner derivations. If this quotient
vanishes, the orbit has the full local dimension and is open in an
irreducible component. There are finitely many components, and two
distinct open orbits cannot lie in the same component. Taking the
finite union over d<=b gives finiteness for every fixed bound b.

For arbitrary k, extend scalars to an algebraic closure l. Ext of
finite modules commutes with this extension, by applying scalar
extension to a projective resolution with finite terms. Thus
l tensor_k C_n remain rigid, and (3)--(4) keep them pairwise
nonisomorphic: Q tensor_k l is still nonzero. They have the same
vector-space dimensions over l as the C_n have over k. Finiteness of
the rigid orbits now gives

    dim_k C_n -> infinity as n->infinity.             (8)

Minimality need not survive the scalar extension; it is not used in
this orbit argument. Duality identifies (TC1) with its opposite-side
version. Applying (8) to A^op and dualizing its minimal injective
resolution also gives

    dim_k Omega_A^n(DA) -> infinity.                  (9)

These conclusions concern a hypothetical counterexample on one fixed
finite-dimensional algebra, not a family of changing algebras.

## 4. What this does not prove

The construction supplies a canonical sequence of rigid modules and
nonzero mixed extension classes that would have to exist in a
counterexample. No bound on the dimensions of these particular modules
has been proved. Rigidity alone supplies finiteness at each fixed
dimension, not a bound across all dimensions. The mixed classes in
(7) involve different modules, so they do not contradict the zero
self-Ext in (6).

The regular-tail argument is related to
[homological-implications:103](../../homological-implications/notes/2026-09-09-220658-regular-tail-self-extensions-and-the-auslander-reiten-branch.md).
That catalog statement assumes finite projective dimension of its
Wakamatsu module. Here no finite projective dimension of DA is assumed,
and none follows from the calculation. The proof above is given
directly to keep that distinction explicit. The trace quotient agrees
with the opposite-side version of the stable quotient in
homological-implications:99. No novelty claim is made for the
dimension-shifting or rigid-orbit ingredients.

The full-resolution goal remains open. This note does not resume the
separate Boundedness campaign. There were no algebra-engine runs or
new data files.

## Canonical implications

The canonical cosyzygies in a hypothetical Tachikawa I counterexample
are individually self-orthogonal, have the exact mixed Ext boundary
(7), and must grow beyond every fixed dimension. These give a
full-hypothesis constraint without the diagonal embedding assumption;
they do not force the trace quotient Q to vanish.
