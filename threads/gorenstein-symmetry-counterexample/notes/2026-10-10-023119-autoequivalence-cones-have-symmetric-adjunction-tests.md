# Cones of autoequivalence maps have symmetric intrinsic tests

Date: 2026-10-10T02:31:19+09:00
Agent: /root/regular_ext_construction (torsion and adjunction proofs); /root (equal-kernel formulation)
Status: `proved/agent`, not independently audited or owner-checked.
No QPA computation, bar-cycle allocation, or expanded endomorphism
algebra was used.

Let C be an enhanced triangulated category, let F:C->C be an
autoequivalence, and let alpha:Id->F be an enhanced natural map. Assume
Q=Cone(alpha) has its actual right adjoint R. Then

    ker(Q^n)=ker(Q)=ker(R)=ker(R^n)     for every n>=1,     (1)

and its actual eventual-counit and eventual-unit conditions are
equivalent. When either holds, both hold already at exponent one:

    Q epsilon is invertible  iff  R eta is invertible,   (2)

where epsilon:QR->Id and eta:Id->RQ are the actual adjunction maps.
In particular the two tests cannot have asymmetric termination for
Q=Cone(Id_P->S_P^2[-q]), for any q or any chosen transformation.

This does not assert that the tests always fail. It rules out this
cone itself as an intrinsically asymmetric return. A periodic object
killed by Q would not change (1)--(2).

## 1. The actual right adjoint and the common kernel

Right-adjointing the defining triangle gives

    R -> F^(-1) --alpha^R--> Id -> R[1].

The actual mate alpha^R is

    F^(-1) --alpha F^(-1)--> F F^(-1)
             --epsilon_F--> Id.

Since epsilon_F is an isomorphism, this identifies the functor R as

    R = Q F^(-1)[-1].                                  (3)

The inverse-equivalence units and counits are part of the formula.
No unsupported commutation QF=FQ is used.

Put K=ker Q. Its objects are exactly the alpha-invertible objects.
This class is F-invariant in BOTH directions. If alpha_X is invertible,
naturality at alpha_X gives

    alpha_(F X) alpha_X=F(alpha_X) alpha_X,

so alpha_(F X)=F(alpha_X) is invertible. For the reverse direction,
apply naturality to the isomorphism f=F^(-1)(alpha_X):F^(-1)X->X:

    alpha_X f=F(f) alpha_(F^(-1)X)
             =alpha_X alpha_(F^(-1)X).

Cancel alpha_X to obtain alpha_(F^(-1)X)=f. Equation(3) now gives

    ker R=F(K)=K.                                      (4)

These assertions concern actual object components; no centrality of
alpha, no numerical invariant, and no localization are required.

## 2. Equal kernels stabilize immediately

The following general observation was independently developed by root
while the torsion proof in section4 was being completed.

Let U be left adjoint to V, with ker U=ker V=K. For every X and every
Z in K, adjunction gives

    Hom(U X,Z)=Hom(X,V Z)=0,
    Hom(Z,V X)=Hom(U Z,X)=0,

in every shift. Thus im U is contained in the left orthogonal of K,
and im V in its right orthogonal. Each orthogonal intersects K only
in the zero object: use the identity of an object in the intersection.

If U^2 X=0, then U X belongs to both K and im U, hence U X=0.
The reverse implication is automatic. The same argument applies to V.
Induction gives

    ker U^n=K=ker V^n       (n>=1).                     (5)

Apply this with U=Q and V=R, using (4), to prove (1).

## 3. Direct proof for the actual two adjunction tests

We retain the maps in the proof instead of replacing either test by
an unspecified objectwise isomorphism. Let U be left adjoint to V as
in section2, with counit epsilon and unit eta.

Suppose U^a epsilon is invertible for some a>=0. If a=0, applying U
gives the same assertion at a=1. If a>=1, (5) says that every counit
cone belongs to K. Hence U epsilon is invertible in either case.

The triangle identity

    epsilon_(U X) U(eta_X)=1_(U X)

after applying U shows that U^2(eta_X) is inverse to
U(epsilon_(U X)), which is already invertible. Thus the unit cone
belongs to ker U^2=K=ker V, proving V eta invertible.

Conversely suppose V^b eta is invertible. Again (5) reduces this to
V eta invertible. Apply V to the other triangle identity

    V(epsilon_X) eta_(V X)=1_(V X).

It follows that V^2(epsilon_X) is invertible. The counit cone therefore
belongs to ker V^2=K=ker U, proving U epsilon invertible.

This proves (2), including exponent one and both directions. It is a
specialization of the earlier stabilization principle recorded in
`2026-10-09-233740-phantom-projectors-and-two-serre-twist-boundaries.md`,
section2. Here the new ingredient is that every cone of Id->an
autoequivalence automatically has the required common stable kernel.

## 4. The original torsion proof, retained with its provenance

The earlier note
`2026-10-10-023119-twisted-square-localization-and-finite-modules.md` constructs
the actual central square beta=F(alpha)alpha:Id->F^2. Let N be the
compact beta-torsion subcategory, and L its localization. Its local
objects are precisely the alpha-invertible objects.

Since alpha becomes invertible after L, the image of Q lies in N.
Moreover Q is conservative on N: if QX=0, alpha_X is invertible, so
beta_X is invertible; if also beta_X^n=0 then X=0. Consequently

    Q^2X=0  =>  QX in N and Q(QX)=0  =>  QX=0.

Equation(3), together with F-invariance of N, gives im R contained in
N and conservativity of R on N as well, hence stabilization for R.
This is the first route by which this strand found the cone boundary.
Section2 supplies the shorter proof, with weaker prerequisites.

Neither proof claims that alpha acts null-homotopically on Cone(alpha),
or that Q^2 has a global direct-sum decomposition. In particular it
does not upgrade a homotopy-central action to a strict bimodule action
without retaining its coherences.

## 5. Consequences and limits for the campaign

For the Liu--Shen phantom P, all exact perfect-kernel functors have
compact right adjoints. Thus the theorem applies to every actual map

    alpha:Id_P -> S_P^2[-q],

including the degree-four space of dimension330. It also applies to
the cone of beta, since F^2 is another autoequivalence. Finding a
nonzero object where alpha is invertible would produce a nonzero
kernel object of Q, but no strict second kernel layer and no
asymmetric intrinsic adjunction test.

Any ordinary conversion whose two regular dimensions are governed
exactly by these two intrinsic tests therefore cannot give a GSC
counterexample from Q. A conversion carrying additional auxiliary
seeds still requires its own seed analysis; the present theorem does
not silently identify those extra conditions with the intrinsic tests.

The finite localized-module interface remains a possible coefficient
construction for a DIFFERENT return functor. Nonproper localization
may have finite-cohomology modules, and no nonexistence of those
modules is asserted here.

The normal-Hochschild cycle work was stopped before QPA allocation.
The source Liu--Shen arXiv:2609.27191v1 gives the three length-one
degree-four blocks of sizes5*23,31*4,7*13. Kuznetsov's exact bar
differential is in arXiv:1211.4693v2, local source lines1882--1930.
Neither source's dimension formulas alone specify the characteristic
restriction or the resulting natural chain map, and no such map was
claimed to have been constructed during this stopped calculation.
