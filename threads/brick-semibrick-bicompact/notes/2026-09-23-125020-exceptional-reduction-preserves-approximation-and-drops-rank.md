# Exceptional reduction preserves approximation and drops rank

Date: 2026-09-23T12:50:20+09:00
Agent: /root
Status: proved/agent

## Result

Let A be finite-dimensional over a field k, with n simple isomorphism
classes. Suppose J satisfies

    End_A(J)=k,   Ext_A^1(J,J)=0,   pd_A J<=1.

The full subcategory

    E={X:Hom_A(J,X)=Ext_A^1(J,X)=0}

is exactly equivalent to mod Gamma for a finite-dimensional algebra
Gamma with n-1 simple isomorphism classes. The finite-model hypothesis
in the [previous transport theorem](2026-09-23-122910-exceptional-perpendicular-transport-and-the-tail-injective.md)
is therefore automatic.

Let D be a finite semibrick containing J, let T=T_A(D), and let
F=D^perp. Its restriction (T',F') to E is a torsion pair, with the
universal-extension lower semibrick given in the preceding theorem.
Then

    T is bicompact  iff  T' is bicompact,
    T is functorially finite  iff  T' is functorially finite.       (1)

Consequently an Asai counterexample with such a lower canonical label
produces a counterexample with one fewer simple. The dual statement
uses an upper canonical label of injective dimension at most one.
Over an algebraically closed field, an Asai counterexample having the
fewest possible simple modules has no lower canonical label of
projective dimension at most one, and no upper canonical label of
injective dimension at most one.

This is a reduction, not a proof of Asai's conjecture. It leaves
canonical boundaries with the indicated larger homological dimensions.

## The universal extension is exact on the Hom perpendicular

Write F_J={X:Hom(J,X)=0}. For X in F_J, take the universal extension

    0 -> X --eta_X--> X^+ -> J^(dim Ext^1(J,X)) -> 0.              (2)

Its connecting map from Hom(J,J^(dim Ext^1(J,X))) to Ext^1(J,X)
is an isomorphism. As in the preceding proof, X^+ belongs to E, and
for every Y in E one has naturally

    Hom_A(X^+,Y)=Hom_A(X,Y).                                    (3)

Thus X->X^+ is a functor on F_J with a natural monic unit. It is
the identity on E. Moreover it is exact on all of F_J, not just
on its intersection with ^perp J. Indeed, for a short exact sequence
in F_J the long exact Hom(J,-) sequence gives a short exact sequence
of Ext^1(J,-) spaces, using pd J<=1. In the diagram of natural
extensions (2), both the submodule column and the J-power quotient
column are short exact. Hence so is the middle column.

On F_J intersect ^perp J the functor is also fully faithful, by
the Hom calculation in the preceding note. Its injection on first
extensions retains exactly that smaller two-sided Hom-perpendicular
scope; no full faithfulness on all of F_J is asserted.

## A finite model exists automatically

The long exact Hom sequences show that E is wide. Let f_J be the
torsion-free quotient for the torsion pair

    (T_A(J),F_J).

For an arbitrary finite module M, define

    L(M)=(f_J M)^+.

Every map from M to an E-object kills its T_A(J)-torsion radical.
Together with (3), this gives

    Hom_E(L(M),Y)=Hom_A(M,Y),       Y in E.                       (4)

Thus L is a finite left adjoint to the inclusion of E. Put P=L(A).
By (4), Hom_E(P,-)=Hom_A(A,-) on E, so P is projective in E.
It generates E: any epimorphism A^r->Y with Y in E factors through
P^r->Y, and this latter map is still an epimorphism. Every E-object
therefore has a finite presentation by sums of P, since its kernel
is again a finite object of the wide category E.

The finite endomorphism algebra of P now gives an exact equivalence
E=mod Gamma. The zero category, which can occur when n=1, is included.
No extra finiteness of a localization is needed.

## The model has exactly one fewer simple

In D^b(mod A), J is exceptional: its endomorphism ring is k and all
nonzero-degree self-Hom spaces vanish. Since J is perfect, RHom(J,-)
is bounded and finite-dimensional on bounded complexes. Evaluation
therefore gives a right-admissible exceptional subcategory and a decomposition
of Grothendieck groups

    K_0(D^b(mod A)) = Z[J] direct-sum K_0(J^perp_der),            (5)

where J^perp_der means vanishing of Hom(J,-[i]) for every integer i.
Explicitly, the evaluation triangle removes the finite complex of
copies of J; its cone lies in J^perp_der. The resulting projection
is the identity on that perpendicular and kills J, giving the split
decomposition (5).

The standard bounded t-structure restricts to J^perp_der. To check
this rather than assume it, use the hyper-Ext spectral sequence with
terms Ext_A^p(J,H^q(X)). Only columns p=0,1 can be nonzero. There
are therefore no nonzero differentials from its second page onward.
All total Hom spaces vanish exactly when every H^q(X) belongs to E.
Thus standard truncations stay in the perpendicular, and its heart is E.

The Grothendieck group of a bounded t-structure is the Grothendieck
group of its heart: the inverse to inclusion sends a complex to the
alternating sum of its cohomology classes. Applying this to (5) gives

    rank K_0(E)=n-1.

Since E=mod Gamma, this rank is the number of simple Gamma-modules.
The argument uses the restricted t-structure. It does not assume that
D^b(E)->D^b(mod A) is fully faithful or that the finite ring epimorphism
for E is homological.

## Every torsion-free object embeds into the restricted half

The torsion decomposition of an E-object stays in E, by the earlier
long-exact-sequence argument using J in T and pd J<=1. For completeness,
if 0->tX->X->fX->0 is that sequence, Hom(J,tX)=Hom(J,fX)=0 and
Ext^1(J,X)=Ext^2(J,tX)=0 force both other Ext^1 groups to vanish.
This gives the restricted torsion pair (T',F').

For X in F, equation (2) is a monomorphism into an object X^+ of E.
It is also an object of F. For each R in D other than J, both
Hom(R,X) and Hom(R,J) vanish, so Hom(R,X^+)=0 by (2).
The remaining Hom(J,X^+)=0 holds by construction. Hence

    X^+ in F',
    F = Sub_A(F').                                             (6)

Here Sub_A(F') means the A-submodules of objects of F'; finite sums
are already allowed in F'. The reverse inclusion in (6) follows
because F is closed under submodules. This embedding property is the
step needed to return approximation data to the original algebra.

For Y in E, equation (3) identifies Hom(R,Y) with Hom(R^+,Y).
The R^+ form a semibrick by full faithfulness on the two-sided Hom
perpendicular. It follows that

    T'=T_E({R^+:R in D other than J}).                           (7)

Thus both T and T' are compact.

## Cocompactness is preserved and reflected

Suppose F=F_A(N) for a finite N. The module N belongs to F, so
N^+ belongs to F'. Every object X in F' has a finite filtration
whose factors are submodules of finite sums of N. All its terms and
factors belong to F, hence to F_J. Applying the exact functor (-)^+
to this filtration, and using X^+=X, expresses X as an E-filtration
by submodules of finite sums of N^+. Consequently

    F'=F_E(N^+).                                               (8)

Conversely, suppose F'=F_E(N') for a finite N'. An E-filtration by
submodules of copies of N' is also an A-filtration of that form.
Therefore F' is contained in F_A(N'), and submodule closure together
with (6) gives F contained in F_A(N'). The opposite inclusion follows
from N' in F. Thus

    F=F_A(N').                                                (9)

Equations (8)--(9) prove the first equivalence in (1). When the pair
is bicompact, its upper canonical semibrick is unchanged on restriction,
as proved in the preceding note.

## Functorial finiteness is preserved and reflected

A torsion-free class is functorially finite exactly when it has the
form Sub(N) for one finite module N. One can see the finite-cogenerator
criterion directly. A right approximation of an injective cogenerator
by the class gives such an N: any embedding X->I^r factors through
N^r and makes that factorization monic. Conversely, for Sub(N), take
a right add(N)-approximation of an injective envelope I_X and pull
it back along X->I_X. The pullback is in Sub(N) and gives a right
Sub(N)-approximation of X, since maps from submodules of N-powers
extend to I_X. Covariant finiteness is supplied by the torsion-free
quotient of the associated torsion pair.

If F=Sub_A(N), then N^+ lies in F'. Every X in F' embeds into a
finite sum of copies of N, hence into the same sum of N^+. Both
X and N^+ are in E, so this is a monomorphism in E. It follows that

    F'=Sub_E(N^+).

If F'=Sub_E(N'), equation (6) immediately gives

    F=Sub_A(N').

This proves the second equivalence in (1), using also the standard
equivalence between functorial finiteness of the two halves of a
torsion pair. Thus a bicompact non-functorially-finite pair remains
one after the rank drop.

## Low homological dimension cannot occur on a minimal counterexample

We first recall why an open-orbit module M of projective dimension at
most one is rigid, with an argument valid in arbitrary characteristic.
Take its minimal projective presentation

    0 -> P_1 --sigma--> P_0 -> M -> 0.

Injective maps in Hom(P_1,P_0) form an open set. Their cokernels form
a regular representation family after locally choosing bases for the
vertexwise quotients. If the orbit of M is open, the maps in this
open set with cokernel isomorphic to M form an open neighborhood of
sigma. That fiber is the orbit under Aut(P_0) times Aut(P_1): a
surjection from this P_0 onto M is a projective cover, and isomorphisms
of the cokernels lift to isomorphisms of these presentations.

The infinitesimal orbit map has image

    {a sigma-sigma b:a in End(P_0), b in End(P_1)}

with composition interpreted according to the chosen map convention.
Its cokernel in Hom(P_1,P_0) is Ext^1(M,M). This follows by first
quotienting out maps through sigma and then lifting Hom(P_0,M) to
End(P_0), using projectivity of both P_i. The stabilizer of sigma is
an open subset of the linear space of pairs satisfying a sigma=sigma b;
it is smooth. Thus an open orbit makes the displayed orbit map
surjective and gives Ext^1(M,M)=0. The dual statement holds for
injective dimension at most one.

Now assume k is algebraically closed and choose an Asai counterexample
with the least possible number of simple modules. Every canonical
label has an open orbit by Claim 99. A lower label of projective
dimension at most one would therefore be a split rigid brick J.
The reduction above would produce a counterexample with one fewer
simple, a contradiction. The dual proof excludes an upper label of
injective dimension at most one. Infinite homological dimensions are
not excluded by this statement.

## Canonical implications

Claim 136 now includes automatic existence of the finite perpendicular
model, its exact rank drop, and preservation and reflection of both
bicompactness and functorial finiteness. Its former conditional transport
statement is strictly contained in this version; the earlier proof and
applications remain valid. No separate catalog entry is needed.

This supplies an unrestricted rank reduction when a suitable canonical
label exists. Some functorially finite pairs have no such label:
for A=k[t]/(t^2), the pair (mod A,0) has the unique simple as its
lower label, of infinite projective dimension, and no upper labels.
The remaining induction question concerns non-functorially-finite
bicompact pairs; no existence theorem for a removable label in such
a pair has been proved.
The crossing-label problem for the branching bypass and the full eight
campaign nodes remain unresolved. No computation is needed for this proof.
