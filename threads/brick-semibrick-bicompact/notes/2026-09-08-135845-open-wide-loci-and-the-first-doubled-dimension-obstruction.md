# Open wide loci and the first doubled-dimension obstruction

Date: 2026-09-08T13:58:45+09:00
Agent: codex
Status: proved/agent

## What the example distinguishes

In the 14-dimensional algebra of Claim 101, there is an open wide
subcategory L: membership in L is open in every fixed-dimension
representation variety. Nevertheless L is not functorially finite,
because it has infinitely many simple objects.

Its Serre subcategory W=Filt_A(B) has just one simple object B, whose
orbit is open. But W is not open in dimension 2 dimvec B. This is
the first nonzero multiple of dimvec B at which openness fails.

Thus neither openness of all membership loci without a finite-simple
hypothesis, nor openness of the simple orbits alone, reverses Claim
100. The conjunction of finitely many simple objects and openness
of every membership locus is not decided here.

## Algebra and the open wide category

Use the algebra, left-module convention, and composition products of
[Claim 101](2026-09-08-112049-open-brick-with-infinite-extension-category.md):

    e_1,x_1,y_1:1 -> 2,       e_2,x_2,y_2:2 -> 3,
    x_2 e_1=e_2 x_1,         y_2 e_1=e_2 y_1,
    x_2 x_1=y_2 y_1=0.

Let L consist of representations in which e_1 and e_2 are
isomorphisms. Their invertibility is preserved by extensions and
by kernels and cokernels of morphisms between such representations.
Hence L is wide. In dimension vector (n,n,n) its membership locus
is det(e_1)det(e_2)!=0, and in all other dimension vectors it is
empty. In particular every membership locus is open.

Identifying the three vertex spaces through e_1,e_2 gives an exact
equivalence

    L = finite-dimensional modules over R=k<X,Y>/(X^2,Y^2).

The algebra R here is infinite-dimensional. Under this equivalence,
B is the one-dimensional augmentation module X=Y=0, and W consists
of the R-modules on which the ideal (X,Y) acts nilpotently. It is
the Serre subcategory of L with sole simple object B.

## One polynomial family

For t in k, let M_t have the common two-dimensional vertex space,
e_1=e_2=I_2, and

    x_1=x_2=X=[0 1; 0 0],
    y_1=y_2=Y_t=[0 0; t 0].

These matrices satisfy the defining relations in every characteristic
and define a morphism of varieties A^1_k -> rep_A(2,2,2).

At t=0, the common line spanned by the first basis vector gives
the nonsplit sequence

    0 -> B -> M_0 -> B -> 0.

Thus M_0 belongs to W. If t!=0, the operators generate all of
Mat_2(k): X=E_12, Y_t=t E_21, XY_t=t E_11, and Y_t X=t E_22.
So M_t is a simple object of L. It is not in W, since XY_t has
nonzero eigenvalue t and the ideal (X,Y_t) is not nilpotent.
Consequently the inverse image of W along this polynomial family
is exactly {0}. This is not open in A^1_k. Therefore the W-locus
in rep_A(2,2,2) is not open.

In dimension (1,1,1), its locus is precisely the invertible-e chart:
after normalization the relations force the scalar X=Y=0. It is
the open orbit of B, as already proved in Claim 101. Thus the
failure above occurs at the first doubled dimension, not at B itself.

## The punctured family is an infinite semibrick

For s,t nonzero, any morphism M_t -> M_s has the same matrix F
at all vertices, by the e-arrow equations. Commuting with X forces

    F=[a b; 0 a].

The remaining equation F Y_t=Y_s F gives b=0 and a(t-s)=0.
Hence

    End_A(M_t)=k,
    Hom_A(M_t,M_s)=0          for t!=s.

Thus {M_t : t in k^*} is an infinite semibrick of L-simple objects
of dimension vector (2,2,2). In particular L has infinitely many
simple objects and cannot have a finite generator: the finite
composition-factor set of any fixed finite-dimensional R-module
cannot supply all these simple quotients. Therefore L is not
functorially finite in mod A.

## Canonical implications

Claim 100's open-membership conclusion has no converse without
additional hypotheses: L has that conclusion but is not functorially
finite. Openness also need not pass from a wide category to a Serre
subcategory with finitely many simples: W inside L is an explicit
failure. These statements do not contradict the finite-wide theorem,
because L has no finite module-category model.

For searches based on open bricks, the example supplies a small
test beyond the simple orbit: deformation of B-filtered modules in
twice the brick's dimension can already leave the homogeneous
category and produce an infinite semibrick. No assertion that this
always happens, or that a uniform doubled-dimension test suffices,
has been proved. No full campaign conjecture is resolved. All
calculations are direct proofs; no computation or data files were used.
