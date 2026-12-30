# Removing finite canonical wide subcategories

Date: 2026-09-23T13:05:04+09:00
Agent: /root
Status: proved/agent

## Result

Let A be finite-dimensional over a field k, with n simple isomorphism
classes. Let W be a nonzero wide subcategory with a finite projective
generator P, and assume

    pd_A P<=1.

Write r for the number of simple objects of W. Then

    E={X:Hom_A(P,X)=Ext_A^1(P,X)=0}

is exactly equivalent to mod Gamma for a finite-dimensional algebra
Gamma with n-r simple isomorphism classes.

Suppose D is a finite semibrick containing the simple objects D_0 of W.
The torsion pair with T=T_A(D) restricts to E, preserving and reflecting
both bicompactness and functorial finiteness. Its lower semibrick is
obtained by removing D_0 and universally extending the remaining labels
by objects of W. When the pair is bicompact, its upper semibrick is
unchanged. The dual statement uses a finite injective cogenerator I
of an upper canonical wide subcategory with id_A I<=1.

This strictly extends the [exceptional-label reduction](2026-09-23-125020-exceptional-reduction-preserves-approximation-and-drops-rank.md).
The simple objects of W need not be rigid or have finite ambient
projective dimension. The homological assumption is on their joint
projective generator P. All the arguments and the small examples below
are proofs; no finite computation is being promoted to a general claim.

In particular, an Asai counterexample with the fewest possible simple
modules has no nonempty subset D_0 of its lower canonical semibrick
whose filtered category has such a P. The upper dual holds as well.
Existence of a removable subcategory in every hypothetical counterexample
is not proved. The full conjecture remains open.

## The wide category has a fully faithful derived inclusion

Choose an exact equivalence

    Phi:mod C -> W

with Phi(C)=P. Compose it with the exact inclusion into mod A.
The algebra C is finite-dimensional and has r simple isomorphism
classes. Because W is extension-closed and P is projective in W,

    Ext_A^1(P,Phi(N))=0

for every C-module N. The assumed projective dimension kills all
higher Ext groups too. Consequently the usual derived adjunction has

    R=RHom_A(P,-):D^b(mod A)->D^b(mod C),
    R Phi(N)=N                                                (1)

for every finite C-module N. The functor R is bounded because pd_A P<=1.
The exact functor Phi extends to bounded derived categories; its
adjunction unit is an isomorphism on modules by (1), hence on all bounded
complexes by truncation triangles. Thus the derived Phi is fully faithful
and its image is right-admissible.

This derived full faithfulness concerns W. It will not be assumed for
the new perpendicular E. In particular, it does not assert that the
projective generator P thickly generates D^b(W) when C has infinite
global dimension: the entire category D^b(W) is used in the adjunction.

## Universal extensions by objects of W

For X with Hom_A(P,X)=0, the complex R(X) has only one nonzero
cohomology module, Ext_A^1(P,X), in degree one. Regard that Ext group
as a C-module by the natural endomorphism action and put

    Y_X=Phi(Ext_A^1(P,X)).

The counit triangle for the fully faithful derived Phi takes the form

    Y_X[-1] -> X -> X^+ -> Y_X.

The cone is right perpendicular to the derived image of W. Ordinary
cohomology shows that it is a module and gives the natural exact sequence

    0 -> X -> X^+ -> Y_X -> 0,       Y_X in W,   X^+ in E.       (2)

Its connecting map Hom_A(P,Y_X)->Ext_A^1(P,X) is the natural
isomorphism. Thus (2) is the universal extension appropriate to the
whole wide category. Its quotient need not be a direct sum of copies
of P or of the simple objects of W.

For Z in E, derived adjunction gives vanishing of Hom_A(Y_X,Z)
and Ext_A^1(Y_X,Z). Applying Hom(-,Z) to (2) therefore yields

    Hom_A(X^+,Z)=Hom_A(X,Z).                                  (3)

The functor X->X^+ is exact on Hom_A(P,-)=0. Indeed Ext_A^1(P,-)
is exact on short exact sequences inside that Hom perpendicular, since
pd_A P<=1. Phi is exact, so the quotients Y_X in (2) form a short
exact sequence too. The natural diagram of (2) then proves exactness
of the middle terms.

On the two-sided Hom perpendicular to W it is fully faithful:
for X,Z there, (3) and Hom_A(X,Y_Z)=0 give

    Hom_A(X^+,Z^+)=Hom_A(X,Z^+)=Hom_A(X,Z).                     (4)

It consequently injects first-extension spaces on that exact category.
As in the one-label case, full faithfulness is not asserted on the
entire one-sided Hom perpendicular.

## Finite model and rank drop

The subcategory E is wide by the long exact Hom(P,-) sequences and
pd_A P<=1. Let f_P be the torsion-free quotient for
(T_A(P),Hom_A(P,-)=0). Equations (2)--(3) make

    L(M)=(f_P M)^+

a finite left adjoint to the inclusion of E. In particular Q=L(A)
is an intrinsic projective generator of E: Hom_E(Q,-)=Hom_A(A,-)
is exact, and any A^m->>Z with Z in E factors through Q^m->>Z.
Its finite endomorphism model gives E=mod Gamma.

The right-admissible derived image of W supplies

    K_0(D^b(mod A))
       = K_0(D^b(mod C)) direct-sum K_0(ker R).                 (5)

Only columns zero and one can occur in the hyper-Ext spectral sequence
Ext_A^p(P,H^q(X)). It degenerates, so R(X)=0 exactly when every
ordinary cohomology module of X belongs to E. The standard bounded
t-structure therefore restricts to ker R, with heart E. Taking ranks
in (5) gives

    number of simple Gamma-modules = n-r.                       (6)

This uses the restricted t-structure on ker R, without identifying it
with D^b(E). The distinction remains relevant to higher extensions.

## Transport of the torsion pair and its labels

Let F=D^perp. Since P belongs to W=Filt(D_0), it belongs to T.
For an E-object, the exact torsion decomposition stays in E by the
same Hom--Ext argument as in the one-label proof. Thus (T',F'), with
F'=F intersect E, is a torsion pair.

For X in F, equation (2) has X^+ in F' as well. If S is in D_0,
then S is a quotient of a finite sum of copies of P, so Hom(S,X^+)=0.
For R in D outside D_0, Hom(R,W)=0 by the semibrick property and
extension closure. Equation (2) now gives Hom(R,X^+)=0 from
Hom(R,X)=Hom(R,Y_X)=0. Consequently

    F=Sub_A(F').                                               (7)

Each remaining label R is in the two-sided Hom perpendicular to W.
Equation (4) makes the R^+ a semibrick. Equation (3) identifies its
right perpendicular inside E with F', so

    T'=T_E({R^+:R in D outside D_0}).                           (8)

These are its canonical lower labels. Both T and T' are compact.

When the original pair is bicompact, each upper canonical label U has
Hom_A(P,U)=Ext_A^1(P,U)=0: P is filtered by D_0, and the canonical
cross Hom--Ext vanishings extend along that filtration. Thus U is
already in E. Since T=^perp U, the restricted torsion-free class is
F_E(U), retaining the entire upper canonical semibrick.

## Preservation and reflection of approximation

The proof of the [finite-cogenerator equivalences](2026-09-23-125020-exceptional-reduction-preserves-approximation-and-drops-rank.md)
now applies with the quotient Y_X in W in place of a J-power. Its
required facts have been checked: (+) is exact on F, X embeds into
X^+ in F', and it is the identity on E. Explicitly, for finite modules,

    F=F_A(N)       implies  F'=F_E(N^+),
    F'=F_E(N')     implies  F=F_A(N'),
    F=Sub_A(N)     implies  F'=Sub_E(N^+),
    F'=Sub_E(N')   implies  F=Sub_A(N').                        (9)

For the first implication, apply (+) to a filtration with factors in
Sub_A(N). For the second, use (7) and the fact that an E-filtration
is also an A-filtration. The last two use embeddings into the displayed
finite cogenerators. Hence cocompactness and functorial finiteness are
each preserved and reflected. Together with (8), this proves the stated
bicompactness equivalence. Vector-space duality proves the upper version.

## Gain and remaining limitation

For W=add J with J a split rigid brick, P=J and r=1. This recovers
the whole previous theorem, including exact full faithfulness on the
two-sided Hom perpendicular. The new scope allows finite local or
multi-simple wide categories whose simple objects have self-extensions
or infinite projective dimensions.

Here is a proper wide subcategory showing the gain. Let A have vertices
1,2, a loop t at 1 and an arrow a:1->2, with relations t^2=ta=0.
It has basis e_1,e_2,t,a. The category W of modules supported at 1
is mod k[t]/(t^2), with intrinsic projective generator

    P=e_1 A/(k a).

The exact sequence 0->e_2 A->e_1 A->P->0 shows pd_A P=1.
Its simple S_1 has infinite projective dimension: its first syzygy
is S_1 direct-sum S_2. It also has a nonzero self-extension, represented
by P. Thus the individual-label reduction does not apply to S_1.

Applying Hom(-,X) to the displayed projective presentation identifies
Hom(P,X) and Ext^1(P,X) with the kernel and cokernel of X(a).
Hence E is the category where X(a) is an isomorphism. The relation
ta=0 then forces X(t)=0, so E=add B for the brick with dimensions
(1,1), a=1 and t=0. This is the predicted one-simple model.
The compact class T(S_1)=W has F=Sub_A(B): absence of an S_1
submodule forces t=0, because im t is contained in ker t intersect
ker a, and then forces a to be injective. The whole-category
reduction is consequently applicable to an actual canonical boundary
that its individual-label special case cannot remove.

The bound on pd_A P cannot be discarded merely because W is finite.
Take instead the three-vertex algebra 1 --a--> 2 --b--> 3 with ab=0,
and W=add S_1. Its generator has projective dimension two. For a
representation X, the first three terms of its Hom complex are

    X_1 --a--> X_2 --b--> X_3.

Thus Hom(S_1,X)=Ext^1(S_1,X)=0 means that a is injective and
ker b=im a. Both P_1=(1,1,0), with a=1, and P_2=(0,1,1), with
b=1, satisfy these conditions. The map P_2->P_1 that is the identity
at vertex 2 has cokernel S_1, which does not. Therefore this
Hom--Ext perpendicular is not wide. This failure already occurs for
a representation-finite algebra and prevents a direct extension of
the present argument to projective dimension two.

In a minimum-rank Asai counterexample, no nonempty lower canonical
subset can generate a finite wide category with projective generator
of ambient projective dimension at most one. Dually, no nonempty upper
subset can have a finite injective cogenerator of ambient injective
dimension at most one. The earlier exclusion of individual lower labels
of projective dimension at most one, or upper labels of injective
dimension at most one, follows using their open-orbit rigidity.

The theorem does not produce such a finite wide subcategory in an
arbitrary hypothetical counterexample, nor bound the homological
dimensions of its possible generators. These remain actual gaps.
All eight campaign nodes remain unresolved.

## Canonical implications

Claim 136 is strengthened to this wide-subcategory reduction rather
than retaining a separate strictly weaker exceptional-label entry.
The earlier proofs and all concrete branching-bypass exclusions remain
valid. No new computation or data output is used in this argument.
