# Rigid endomorphism rings and commutative Artinian realizations

Date: 2026-10-27 12:26:59 JST
Agent: /root/structural_route; promoted by /root

Status: proved/agent for the arguments below. Not independently audited
or owner-checked. No novelty claim is made.

The main new obstruction is specific enough to guide a construction:
the certified 15-dimensional endomorphism ring of the known witness
cannot be retained as the ordinary endomorphism ring of any rigid module
over a commutative Artinian ring. This does not exclude constructions
which change the endomorphism algebra, or stable-category realizations
which retain only a quotient by projective-factor maps.

## Rigid modules over a commutative radical-square-zero algebra

Let k be algebraically closed and let B=k direct_sum J be a finite
commutative local k-algebra, with J^2=0 and r=dim_k J.

**Lemma.** If M is a finite indecomposable B-module and
Ext_B^1(M,M)=0, then End_B(M) is commutative and its radical has
square zero.

Here is an elementary proof, including the separated-quiver step.
If M is simple, End_B(M)=k and there is nothing to prove. Otherwise
soc M is contained in rad M: a socle element outside rad M would split
off a simple summand, by choosing a functional M/rad M -> k which is
nonzero on that element. Since J^2=0, rad M is contained in soc M, so
the two spaces agree. Put

    V=M/JM, W=JM=soc M, t=dim V, s=dim W.

Choose a vector-space splitting M=V direct_sum W and a basis of J.
The action is a tuple of linear maps X_1,...,X_r:V->W. Their joint
image spans W, and their common kernel in V is zero. Let K be the
endomorphism algebra of this generalized Kronecker representation:

    K={(A,B) in End_k(V) x End_k(W): B X_i=X_i A for every i}.

Every B-endomorphism of M has diagonal pair (A,B) in K and an
arbitrary lower block D:V->W. Consequently there is an exact sequence
of algebras

    0 -> Hom_k(V,W) -> End_B(M) -> K -> 0,             (1)

whose kernel has square zero. A decomposition of the Kronecker
representation would decompose M, so that representation is
indecomposable.

The kernel of a minimal projective cover B^t -> M is semisimple of
dimension rt-s. Applying Hom_B(-,M) gives

    dim Ext_B^1(M,M)
       = (rt-s)s - t(t+s) + dim End_B(M)
       = rts-s^2-t^2+dim K.

Rigidity therefore implies

    q(t,s):=t^2+s^2-rts=dim K>0.                     (2)

We show directly that an indecomposable r-Kronecker representation
with q>0 has K=k. For r=0 this is immediate. For r=1, a nonsimple
indecomposable with joint injection and surjection has t=s=1.
Assume r>=2. At any nonsimple indecomposable representation, the joint
map V^r -> W is surjective (otherwise split off a sink simple), and
the joint map V -> W^r is injective (otherwise split off a source
simple).

If s>=t, inequality q>0 implies 2s>rt: otherwise rts>=2s^2 and
q<=t^2-s^2<=0. Reflect at the sink, replacing W by the kernel of
V^r -> W and reversing the arrows. Its new dimension is rt-s, so
the total dimension decreases. Reflection preserves the endomorphism
algebra: a compatible pair (A,B) induces the restriction of A^r to
the kernel; conversely, an endomorphism of the reflected representation
is a map A on V whose r-fold map preserves that kernel, and therefore
induces the unique map B on the quotient W. The construction has the
inverse cokernel reflection on representations without a source simple.
It consequently preserves indecomposability. It also preserves q, by
substitution.

If t>=s, the dual source reflection applies and decreases total
dimension because 2t>rs. Repeating terminates at a representation
supported on one vertex. Indecomposability makes that representation
one-dimensional. Its endomorphism algebra is k, and hence K=k for
the original representation. In (1), the remaining endomorphisms are
exactly scalar multiples of the identity plus the lower block D.
Those lower blocks multiply to zero. This proves the lemma.

## The center detects an impossible rigid realization

**Theorem.** Let E be a finite-dimensional split local k-algebra whose
center has square-zero radical. Suppose E is the endomorphism algebra
of a rigid finite module M over a commutative finite-dimensional
k-algebra R. Then E is commutative and rad(E)^2=0.

Proof. The image B of R in End_k(M) lies in Z(E), because R is
commutative and its action commutes with every R-endomorphism. Its
radical is contained in rad Z(E), so rad(B)^2=0. The quotient action
does not change endomorphisms: End_B(M)=End_R(M)=E.

Restriction of scalars along R -> B induces an injection

    Ext_B^1(M,M) -> Ext_R^1(M,M).                     (3)

Indeed a B-extension is an R-extension, and an R-linear splitting is
B-linear because every b in B is the image of an element of R.
Thus M is rigid as a B-module. After extension to an algebraic closure,
B remains a local radical-square-zero algebra: its semisimple quotient
embeds in E/rad E=k. Also End(M_K)=E_K is still local, so M_K remains
indecomposable. Hom and first Ext commute with this field extension.
The preceding lemma makes E_K commutative with square-zero radical.
The same conclusions descend to E.

The split-local hypothesis on E matters in this formulation. It ensures
absolute indecomposability after field extension. No assertion is made
here for arbitrary nonsplit endomorphism division algebras.

## The recorded E15 fails this theorem

The certified algebra E=(End_Lambda Z)^op has basis

    1,a,b,c1,c2,c3,c4,d1,d2,d3,ab,ac1,ac2,ac3,ac4

and relations ab=ba, with every ordered quadratic monomial other than
ab,ba,ac1,...,ac4 zero. Its center is spanned by

    1,b,d1,d2,d3,ab,ac1,ac2,ac3,ac4,

and the radical of that center squares to zero. E is split local,
noncommutative, and rad(E)^2 has dimension five. The same assertions
hold with E replaced by E^op where appropriate. These are existing
certified inputs from
results/commutative-auslander-reiten/witness-endomorphism.md; no
independent audit of the computation was performed here.

Therefore neither E nor E^op is End_R(M) for any rigid finite module
over a commutative finite-dimensional Q-algebra R. This is independent
of the dimension, grading, Gorenstein property, or Loewy length of R.

In fact allowing an arbitrary commutative Artinian R does not enlarge
this particular realization problem. An isomorphism End_R(M)=E makes
M indecomposable and therefore supported on one local factor of R.
The image B of that factor in Z(E) is Artinian local. Its residue field
embeds in E/rad E=Q, and every positive integer is a unit in B; hence
B contains Q and is a finite-dimensional Q-subalgebra of Z(E).
The finite R-generators of M are finite B-generators, making M a
finite-dimensional Q-vector space. The preceding proof then applies
to B, using injection (3). Thus no commutative Artinian ring supplies
such a rigid realization, even without a chosen coefficient field.

This is stronger than failure of the earlier evaluated End/Hom modules:
it excludes every rigid commutative module with this exact ordinary
endomorphism algebra. It does not exclude retaining a stable quotient
of E, changing E by further constructions, or abandoning ordinary
endomorphism preservation before extracting the final module.

## A bounded-derived realization cannot hide the obstruction in amplitude

Let R be commutative Artinian local and let X be a nonzero bounded
complex of finite R-modules. Write l=inf H(X) and u=sup H(X).
If l<u, then Hom_D(R)(X,X[l-u]) is nonzero.

Proof. Any two nonzero finite modules over a commutative Artinian local
ring have a nonzero homomorphism: pass from the source to the residue
field and then embed it into the target's socle. Choose a nonzero
f:H^u(X)->H^l(X). The canonical truncation maps give a composite

    X -> H^u(X)[-u] --f--> H^l(X)[-u] -> X[l-u].      (4)

On cohomology in degree u this composite induces f, so it is nonzero.
Its degree l-u is negative.

Consequently an indecomposable object of D^b(mod R), for commutative
Artinian R not necessarily local, with no negative self-Hom is a
shift of a module on one local factor. Indecomposability first selects
one factor, and (4) then selects one cohomology degree.

Apply this to a hypothetical fully faithful triangle functor

    thick_{D^b(Lambda)}(Z) -> D^b(mod R).              (5)

The ordinary module Z has no negative self-Hom, is rigid, and has
local endomorphism algebra E^op. Full faithfulness and (4) force its
image to be a shifted rigid R-module with endomorphism algebra E^op.
The theorem above excludes this. Thus (5) cannot exist for the recorded
witness. This obstruction does not assume that the target object is
perfect, so it goes beyond the previously recorded perfect-pullback
obstruction.

## Ordinary matrix factorizations also force a positive self-extension

Let S be a commutative ring, f a nonzerodivisor, and let finite free
modules P0,P1 have maps alpha:P0->P1 and beta:P1->P0 satisfying
beta alpha=f id and alpha beta=f id. Over R=S/(f) the corresponding
two-periodic complex is exact. For example, if alpha x=f y=alpha beta y,
then alpha(x-beta y)=0, and alpha is injective over S because
beta alpha=f id; hence x=beta y. The other exactness follows similarly.
The dual matrices form another factorization, so the dual complex is
also exact. Its cokernel M is totally reflexive and periodic of period
two in the stable category.

Therefore, if M is nonprojective,

    Ext_R^2(M,M)=stable Hom_R(Omega^2 M,M)
               is isomorphic to stable End_R(M) != 0.

The nonzero class is the stable identity. This argument does not
require S to be regular. Replacing a regular ambient hypersurface by
a singular base does not remove this particular periodicity obstruction.
Graded matrix factorizations can hide the periodicity in an internal
shift, but forgetting the grading restores the ordinary positive
self-extension. A useful matrix-factorization-based construction would
have to leave this two-periodic module class before its final step.

## A remaining stable-category interface

The obstructions above suggest preserving stable endomorphisms rather
than the ordinary algebra E. Here is the exact compatibility needed.
Let T be an algebraic triangulated category with a nonzero object z
such that Hom_T(z,z[i])=0 for every i>0. If one constructs a fully
faithful triangle functor

    thick_T(z) -> stable Gproj(R)                    (6)

for a commutative Artinian ring R, then the image is represented by
a finite nonprojective Gorenstein-projective module N. By the defining
totally acyclic resolution, Ext_R^{>0}(N,R)=0, while the Frobenius
stable-category comparison gives

    Ext_R^i(N,N)=Hom_stable-Gproj(R)(N,N[i])=0,
    i>0.

Nonzeroness under full faithfulness ensures that N is not projective.
Thus (6) would finish the ARC construction. R need not be Gorenstein;
using Gorenstein-projective modules is one possible realization
mechanism, not a restriction of the campaign target.

What is absent is an actual functor (6) for a commutative Artinian R.
A representation embedding preserving isomorphism classes or
degree-zero morphisms is insufficient: it must preserve the positive
shifted Hom groups. A functor merely landing in Dsg(R) is also
insufficient when R is not Gorenstein: its image must lie in the
essential image of stable Gproj(R), otherwise regular-target Ext is
not supplied. Ordinary End(N) may be a strictly larger extension of
its stable endomorphism ring by maps factoring through projectives;
that freedom is exactly what avoids the E15 obstruction.

For a Gorenstein final algebra one must also respect its symmetric
stable duality and avoid two-periodic images. The previously recorded
agent theorem for all split commutative Artinian local Gorenstein
rings with m^4=0 excludes that entire short final class:
threads/homological-implications/notes/2026-09-13-061034-tachikawa-for-all-short-commutative-gorenstein-algebras.md.
Its original proved/agent provenance is retained without a new audit.

This note constructs no functor (6) and no new ARC witness. Its concrete
contribution is the rigid End-center obstruction, the resulting ban on
a fully faithful Artinian derived realization of the unchanged Z, and
the precise distinction between a possible stable realization and a
degree-zero representation embedding.
