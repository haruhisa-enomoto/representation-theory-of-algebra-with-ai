# Finite dimensions and an admissible span inside the common kernel

Date: 2026-10-21T08:33:39+09:00
Agent: /root/nakayama_extension.
Status: proved/agent; not independently audited or owner-checked.
Scope: finite modules over Artin algebras, with Matlis duality over
the common commutative Artin base. Division endomorphism rings need
not equal a ground field.

This is a constructing continuation of claim 42. The three-pair
construction, quotient adjoints, AR rotation, and common Serre kernel
are inputs from the
[quotient-adjoint note](2026-10-21-082422-core-quotient-adjoints-and-ar-rotation.md)
and [functor-localization note](2026-10-21-082422-stable-functor-localizations-and-common-serre-kernel.md). The [universal
AR-tail theorem](2026-10-21-015526-universal-functor-tails-and-finite-singularity-corners.md) is used as an input to interpret the conclusion, not
independently audited. The question about its effect on the common
kernel was proposed by /root.

## 1. Setup and conclusions

Keep the notation of the stable functor-localization note. Thus A is
basic self-injective Artin, (C,V) is a finite complete hereditary
pair with basic core T, and

    B=End_A(T)^op, p=s(A), i=|T|, Lambda=B/BfB.

The idempotent f selects the A-summands. Over B we have the three
pairs (Y,Z), (Q,R), (P,S), with

    P0=Y intersect Z=add Bf=add D(fB),
    P={W:fW in C}, R={W:fW in nu V}.

Write

    E=mod B/[P0], AY=Y/[P0], AZ=Z/[P0], M=mod E.

The full inclusions a:AY->E and b:AZ->E have adjoints

    a left adjoint to r, l left adjoint to b,

with object kernels AZ and AY respectively. The exact functor
restrictions on M have common Serre kernel

    K=ker(a*) intersect ker(b*).

For X in E, write H_X=E(-,X), and let

    L_X=H_X/rad_E(-,X)

when X is indecomposable and nonzero.

**Theorem.** Let N be any nonzero indecomposable finite Lambda-module,
viewed as a B-module. Then:

1. L_N lies in K, and pd_M L_N=id_M L_N=2.
2. For every F in K and n>=2,

       Ext_M^n(L_N,F)=0=Ext_M^n(F,L_N).

3. If M_N->N is the ambient right almost-split map, then
   r(M_N)->r(N) is an isomorphism between nonzero objects. Dually,
   the ambient left almost-split map N->M^N is taken by l to an
   isomorphism between nonzero objects. Thus these quotient adjoints
   invert particular radical AR maps.

Let S_1,...,S_d be the ambient simple B-modules killed by f, where
d=i-p. Their functors L_1,...,L_d are mutually orthogonal exceptional
objects in D^b(M), with division endomorphism rings. Their finite
derived span is a semisimple admissible subcategory, with both
adjoints bounded on D^b(M).

In particular, this entire rank-d span is killed by both the
singularity and cosingularity quotients of D^b(M). These statements
do not force d=0.

## 2. AR resolutions survive this particular ideal quotient

Since fN=0 and P0=add Bf=add D(fB),

    Hom_B(P0,N)=0=Hom_B(N,P0).                         (1)

Every Y-object embeds in an object of P0, and every Z-object is a
quotient of an object of P0. Thus N belongs to neither Y nor Z.
In particular it is neither an ambient projective nor an ambient
injective. It remains a nonzero indecomposable in E, with its
endomorphism ring unchanged by the quotient. No Y- or Z-object
has N as a summand, so L_N restricts to zero on both classes.

Take the ambient AR sequence

    0 -> tau N --u--> M_N --v--> N -> 0.              (2)

It induces an exact sequence in M

    0 -> H_(tau N) -> H_(M_N) -> H_N -> L_N -> 0.     (3)

Here exactness at the first two terms must be checked after passing
to the ideal quotient. For an arbitrary X, suppose uh:X->M_N
factors through I in P0, say uh=ab with a:I->M_N. By (1), va=0,
so a lifts through u. Monicity of u then shows that h already
factors through I. This proves injectivity at H_(tau N)(X).
If vh is zero modulo [P0], it is actually zero because every map
through P0 into N vanishes. Hence h factors through u, giving the
middle exactness. Finally a retraction onto N in E is already an
actual retraction, since the error in its splitting equation would
factor through P0 into N. The right almost-split property of v
therefore identifies its quotient-representable image with the
radical of H_N. This proves (3).

The radical maps in (2) remain radical after deleting P0-summands.
Indeed, on the complement of P0 the quotient ideal lies in the
radical, so a nonisomorphism between indecomposables does not become
an isomorphism. Thus (3) is a minimal projective resolution after
zero projective summands have been discarded. Its left term is
nonzero: tau N cannot lie in P0, since it would then be an ambient
injective and (2) would split. Consequently pd_M L_N=2.

Apply the dual argument to the ambient AR sequence

    0 -> N -> M^N -> tau^-1 N -> 0.                  (4)

The covariant simple at N has a minimal projective resolution

    0 -> E(tau^-1 N,-) -> E(M^N,-) -> E(N,-)
      -> L_N^cov -> 0.                              (5)

Pointwise Matlis duality takes L_N^cov to a functor isomorphic to
L_N and turns (5) into a minimal injective resolution. Its last
term is nonzero, since tau^-1 N is not an ambient projective and
therefore is not in P0. Hence id_M L_N=2.

This argument also explains why the general universal tail theorem
cannot simply be applied to E as an exact category: E has no
asserted inherited exact structure. The displayed resolutions are
instead proved directly in its abelian functor category.

## 3. Rotation identifies the last terms and the inverted maps

The condition fN=0 puts N in both P and R. The established AR
equivalences

    tau:P/[proj B] ~= Z/[inj B],
    tau:Y/[proj B] ~= R/[inj B]

therefore imply

    tau N in Z, tau^-1 N in Y.                       (6)

Ambient injective or projective summands cause no qualification
here: those already belong to Z or Y, respectively, and N is
neither projective nor injective.

For F in K, applying Hom_M(-,F) to (3) computes its degree-two
cohomology from F(tau N), which is zero by (6). The resolution
has length two, so

    Ext_M^n(L_N,F)=0 for n>=2.

Dually, the last term in the injective resolution obtained from
(5) is D E(tau^-1 N,-). The injective Yoneda identity is

    Hom_M(F,D E(X,-)) ~= D F(X).

Its value at X=tau^-1 N is zero by (6), proving the other Ext
vanishing. These are Ext groups in M; no assertion of higher-Ext
fullness for the Serre inclusion K->M is being made.

Now apply the exact restriction a* to (3). The adjunction gives
a*H_X=AY(-,rX). Since r(tau N)=0 and a*L_N=0, the remaining map

    AY(-,r(M_N)) -> AY(-,r(N))

is an isomorphism. Yoneda gives r(v):r(M_N)->r(N) invertible.
The target is nonzero because N does not belong to Z, the object
kernel of r. Dually, restrict (5) to AZ and use l(tau^-1 N)=0:
the map l(N)->l(M^N) is an isomorphism, and its source is nonzero.

Thus quotient adjunctions are compatible with AR factorization but
need not retain minimality of the maps themselves. Finite radical
nilpotence cannot be transported through these adjoints as though
they preserved radical morphisms.

## 4. The selected simple functors form an admissible semisimple span

Let S_1,...,S_d be the distinct simple B-modules killed by f, and
put L_j=L_(S_j). The preceding common-kernel theorem proves that
their finite direct sums form a semisimple Serre subcategory of M.
An extension of L_j by L_k in M is therefore split. Thus

    Ext_M^1(L_j,L_k)=0.

Section 3 supplies vanishing in every degree >=2. In degree zero,
the L_j are distinct simple functors, so

    Hom_M(L_j,L_k)=0 for j!=k,
    End_M(L_j)=Delta_j

for division rings Delta_j finite over the common Artin base.
Negative derived Hom groups vanish because the L_j are objects of
the abelian heart M. This proves mutual orthogonality and the
exceptional property over these division rings.

Set L=direct-sum_j L_j and Delta=End_M(L)=product_j Delta_j.
Use finite right Delta-modules. The exact functor

    J:mod Delta -> M,  N |-> N tensor_Delta L

extends to a fully faithful functor

    J:D^b(mod Delta) -> D^b(M).                       (7)

Indeed the source is semisimple, so its bounded complexes are sums
of shifts of simple objects; the derived Hom calculations just
given prove full faithfulness. Its image is exactly thick(L),
and is closed under direct summands.

For clarity, both adjoints in (7) are bounded finite-module functors.
The right adjoint is

    X |-> RHom_M(L,X),

with its natural right Delta action. A projective resolution of L
of length two proves boundedness. All its terms and cohomology are
finite over the Artin base: Hom from a finitely presented functor
to another is finite, as follows from a finite representable
presentation and finite evaluation modules.

The left adjoint is obtained from the bounded complex of finite
left Delta-modules RHom_M(X,L) by the semisimple dual

    V |-> Hom_Delta(V,Delta).

The injective resolution of L of length two proves boundedness and
finiteness. The ordinary finite-dimensional double-dual identity
over each division ring supplies the adjunction. No commutative
ground-field or split-division-ring assumption is needed. This
proves admissibility of the semisimple span.

Its objects are bounded complexes of finite-projective-dimension
functors and also bounded complexes of finite-injective-dimension
functors. Hence thick(L) is contained in both

    K^b(proj M), K^b(inj M)

inside D^b(M), and its image in both singularity quotients is zero.

## 5. What this does and does not remove

The d=i-p distinguished common-kernel simples have nonzero,
independent exact Grothendieck classes in M, as proved by evaluation
in the preceding note. Nevertheless both unbounded tail invariants
kill their entire admissible derived span. This is the precise loss
of counting information here: the missing directions are already
simultaneously perfect and of finite injective dimension. Better
control of those two tails alone cannot distinguish these objects
from zero.

Removing thick(L) is a legitimate operation on D^b(M), but no
construction here identifies the resulting complement with the
derived category of a new finite complete pair of modules over an
Artin algebra. In particular there is no transferred core with a
proved change in its number of indecomposable summands. The
admissible semisimple category is therefore not a deletable block
of the original pair (C,V) in any established sense.

Neither a contradiction to d>0, a new numerical inequality for p
and i, nor a compatible periodic lift follows from this package.
Its positive conclusions are the explicit finite resolutions,
the cross-Ext vanishing inside the common kernel, the admissible
semisimple span, and the exact radical maps inverted by r and l.


## Canonical implications

Claim 42 now identifies finite projective and injective resolutions for
the common-kernel simples, their cross-Ext vanishing, and the admissible
semisimple derived span of the distinguished boundary labels. Both
singularity invariants kill this span. The AR quotient adjoints invert
explicit radical maps, so they do not preserve AR minimality. No finite
complete pair realizing deletion of this span has been constructed.
