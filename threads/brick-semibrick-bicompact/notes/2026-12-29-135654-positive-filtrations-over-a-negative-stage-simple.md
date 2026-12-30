# Positive filtrations over a negative stage simple

Date: 2026-12-29T13:56:54+09:00
Agent: Codex, ring discovery subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check. No independent audit.

Work at a sufficiently late finite stage S of the algebraically closed
minimum model. Use the notation of the
[filtration theorem](2026-12-29-124702-filtrations-at-every-stage-and-inverse-matrices-of-the-two-tilting-faces.md),
the [shifted interval](2026-12-29-134258-morphisms-between-exact-simples-of-the-shifted-interval.md)
and [finite subobject lattices](2026-12-29-134258-exact-simples-at-a-stage-and-finite-subobject-lattices.md).
In particular H₋ has simple objects L_i,T_s, H₊ has simple objects
U_i,R_s, and ℰ=H₋∩H₊ is filtered by the negative and positive
stage simples U_i,T_s. Put 𝒲=Filt(T_s), a Serre subcategory of H₋,
with its ordinary exact structure. We use t and f for the original
two signs and p for the absolute value of the strict separator.

## The first change of sign

Fix i. The functor Ext¹_B(−,U_i) on 𝒲 is represented by an object
I_i∈𝒲. For P⊆I_i in 𝒲 write E_P for the middle of the extension
of P by U_i given by this inclusion. As in
[partial extensions by an orthogonal list](2026-12-29-124702-the-sign-of-every-partial-extension-by-the-orthogonal-positive-list.md),
representability follows from Hom_B(𝒲,U_i)=0, left exactness and
the finite module category description of 𝒲. In particular the
extension of any P∈𝒲 by U_i has zero Hom from 𝒲 precisely when
the corresponding map P→I_i is monic. Here we allow nonzero maps
in the other direction U_i→𝒲.

* Every E_P belongs to exactly one of t,f, according as p(P)>p(U_i)
  or p(P)<p(U_i).
* In the latter case E_P is a negative label admitting S.
* At every inclusion-minimal P with p(P)>p(U_i), E_P is a positive
  label admitting S.
* All P in the second and third cases together form a finite
  collection. Such a P is determined as a subobject by its class.
  Each interval of these subobjects is distributive.

In fact consider any ordinary extension

    0 → U_i → X → P → 0,                P∈𝒲.

If X has a nonzero f-quotient, take a negative label quotient Q
by minimizing its ordinary dimension. The composite U_i→Q is nonzero
since P∈t. It is monic, Q admits S by the
[largest-stage test](2026-12-15-235429-the-largest-stage-acting-on-one-label-and-a-quadratic-bound.md),
and the map is S-linear. Thus Q/U_i∈ℰ, and the map P→Q/U_i
is epic in H₋ with kernel ker(X→Q) there. Indeed this is an ordinary
surjection from P∈J^⊥, whose kernel also belongs to J^⊥ by inclusion.
By the Serre property the kernel belongs to 𝒲, and is therefore
exactly tX. In particular X/tX=Q. For X=E_P this gives the first
two assertions by vanishing of Hom from 𝒲.

At a minimal P on the positive side take a simple quotient T_s in
𝒲 with kernel P'. Then E_P is an extension of T_s by the negative
label E_(P'). Thus E_P admits S by the
[comparison of extensions](2026-12-12-222204-double-derivations-zero-cyclic-contractions-and-extension-of-actions.md).
The inclusion U_i→E_P is S-linear by the negative target on the
first step U_i→E_(P') and the construction. Hence P admits S,
and its S-composition factors are all among the T_s by the stage
coordinates. The S-socle of E_P is U_i since P has no negative
factors and Hom(𝒲,E_P)=0. A nonzero t-subobject of E_P is S-stable
by the stage tests, so contains U_i. A proper such subobject would
correspond to a proper 𝒲-subobject of P, and would have negative
weight by minimality. This proves the positive label assertion.

In the negative case U_i→E_P is also S-linear and U_i is again the
entire S-socle. Two indicated P's of equal class give E_P's of equal
class and of the same label sign. They are isomorphic by the
equal-class test and the label properties. The isomorphism is
S-linear by the source or target sign and identifies the U_i copies.
Consequently it identifies the subobjects of I_i by representability,
as a nonzero scalar fixes every subobject. This proves finiteness
and uniqueness. The family is closed under subobjects and a diamond
in a subobject interval would have equal classes at the three
intermediate terms. The assertion on distributivity follows.

## Subobjects of A_i and a bound on the part that fails to lift

Take an active i and use the two exact sequences

    0 → L_i → U_i → Y_i → 0       in H₋,
    0 → U_i → Y_i → A_i → 0       in H₊,       A_i=L_i[1].

For each H₊-subobject P⊂A_i with P∈𝒲, write W=A_i/P. Distinct
such subobjects have distinct classes. In particular there are only
finitely many. Moreover

    Hom(P,A_i) ≅ End(P)

by composition with the inclusion. The quotient W is nonzero, exact
simple in 𝒟, with hom(A_i,W)=1.

Indeed W is a nonzero member of 𝒟 by torsion closure and ℰ∩𝒟=0.
In H₋ we have 0→L_i→W[−1]→P→0. The only possible simple in its
socle is L_i with multiplicity one, since W[−1] has no T_s-subobject.
Every nonzero subobject of W in the exact structure on 𝒟 therefore
contains the image of A_i→W after shifting. This map is epic in H₊,
so W is exact simple as claimed. The
[uniqueness by classes](2026-12-29-134258-exact-simples-at-a-stage-and-finite-subobject-lattices.md)
for W now gives the assertion on P by taking the kernel of the
unique quotient up to scalar. The monomorphisms in Hom(P,A_i)
form a nonempty open set in a vector space, since H₊ is a finite
module heart. They have the same image, so every morphism has
image in that subobject. This proves the Hom assertion.

Pull back P along Y_i→A_i in H₊ to get X. Then X∈ℰ and
0→U_i→X→P→0 is an ordinary extension. Let P₀ be the largest 𝒲-subobject of P on which this
extension splits, namely the kernel of P→I_i. The lift to X is
unique by Hom(𝒲,U_i)=0. We claim X∉t. Otherwise X/P₀ is a member
of t of the form E_D for D=P/P₀⊆I_i, so contains a positive S-label E_C from the
first change of sign, containing U_i as an S-submodule. Observe that P₀→Y_i is monic in H₋.
In fact it is monic in H₊, and any nonzero H₋-kernel would contain
a T_l mapping nontrivially to P₀ and hence nontrivially to Y_i.
Consequently Y_i/P₀ belongs to ℰ, and the sequence is also exact
in H₊. It is a nonzero quotient, since otherwise Y_i→A_i would
be monic in H₊. It belongs to t since the sequence is ordinary.
Choose a nonzero Y_i/P₀→T_s. The composite from U_i remains
nonzero. But now it extends to E_C→T_s, which is S-linear by the
positive source and must vanish on U_i. This contradiction proves
the claim.

It follows from the general extension argument that P₀=tX under
the unique lift. Indeed tX belongs to 𝒲 and maps into P as a
𝒲-subobject by the Serre calculation for X→Q. We obtain

    Q=X/P₀,       D=P/P₀,         0 → U_i → Q → D → 0,

where Q is a negative S-label. The part P₀ which lifts to Y_i is
an H₋-subobject in 𝒲 as above. The map Q→Y_i/P₀ is monic in H₊.
For every nonzero Y_i/P₀→T_s its composite from Q is nonlinear
over S by the restriction to U_i. Therefore **every** S-factor T_l
of D is a strict successor of s in the M-order, by the
[nonlinear map inequalities](2026-12-29-130818-opposite-label-maps-which-fail-linearity-over-a-stage.md).
In particular D vanishes if any such s is a sink.

Finally Hom(D,Y_i/P₀)=0. Otherwise vary the inclusion Q→Y_i/P₀
by maps Q→D→Y_i/P₀. On a nonempty open subset these are still
monomorphisms in H₊, coinciding on U_i. They induce subobjects D
of A_i/P₀ with the same class. The preimages in A_i are extensions
of D by P₀, hence in 𝒲. Their images are fixed by the uniqueness
already proved. Taking preimages again in Y_i/P₀ shows that the
images of Q are fixed. Every variation therefore lands in Q,
contradicting Hom(D,Q)=0 by signs.

## The largest possible residual subobject

In fact all the H₊-subobjects P of A_i in 𝒲 are parametrized
without repetition by pairs

    (P₀,D),      P₀ a proper H₋-subobject of Y_i in 𝒲,
                 D⊆D_max(P₀) as a 𝒲-subobject of I_i.

The order is componentwise inclusion. Each D_max(P₀) is on the
negative side p(D_max)<p(U_i). The assignment P₀↦D_max(P₀)
is increasing. The class of P is [P₀]+[D], so distinct allowable
pairs have distinct such sums.

To prove this fix P₀ and let D run through the subobjects of I_i
for which the map U_i→Y_i/P₀ extends to a map

    E_D → Y_i/P₀.                                                  (1)

The map from U_i is monic in H₊ since it is nonzero by the H₋
epimorphism and U_i is simple in H₊. All such D have p(D)<p(U_i)
by the same first change of sign argument using a simple quotient
T_s of Y_i/P₀ in the stage tests. In particular E_D is a negative
label with S-socle U_i. The map (1) is automatically monic in H₊.
In fact its kernel belongs to ℰ by subobject closure. If nonzero,
this kernel has a simple subobject in H₊, necessarily a U_j or
a common simple T_l by the shifted interval theorem. The latter
cannot map nontrivially to E_D by signs, and the former can only
embed onto the U_i by S-linearity and the S-socle calculation.
This contradicts the nonzero restriction. Thus (1) gives an
H₊-subobject D of A_i/P₀. Its preimage in A_i is an extension of
D by P₀, hence lies in 𝒲, and the construction above recovers P₀
since E_D∈f. It also recovers D by the representing property.
The zero Hom conclusion shows uniqueness of (1).

The possible D are closed under passing to subobjects, by restriction.
They are also closed under sums. For two choices the two maps (1)
agree on E_(D∩D') by uniqueness. Inside E_(I_i) the intersection
of E_D,E_(D') is E_(D∩D') and their sum is E_(D+D'), by pullback
in ordinary modules. This supplies (1) for D+D'. Finite length now
gives a largest D_max. Monotonicity follows by further projection
on the right in (1).

Finally inclusion of P in P' implies inclusion of their pullbacks
in Y_i, hence sends the t-radical into the t-radical by taking
ordinary Hom. The induced map between the negative quotients
preserves the U_i inclusions. It therefore gives D⊆D' by
representability. Conversely suppose P₀⊆P₀' and D⊆D'. Comparing
the two maps E_D→Y_i/P₀' gives equality by uniqueness. Passing
to the quotients by U_i and then taking preimages in A_i proves
the required inclusion. This proves the description.

## A bound by the individual columns of M

For any negative label L and positive label T_s admitting S,
every map L→T_s which is nonlinear over S gives an ordinary
embedding L→Z_s with cokernel in ℰ, where Z_s=rad_(H₊)(T_s).
In particular

    u(L) ≤ u(Z_s),               v(L) ≤ M e_s.                    (2)

Dually any nonlinear map U_i→P to a positive S-label gives
u(P)≤N e_i and v(P)≤v(Y_i). These bounds require **immediate**
successors in the indicated orders.

Indeed the map to T_s is monic in H₊ by the nonlinear map theorem.
Its image is proper by signs, so it factors through Z_s since
T_s has simple top there. The resulting nonzero ordinary map
L→Z_s is an embedding by the negative label property and Z_s∈f.
Its cokernel belongs to J^⊥ by the quotient lemma since L admits S,
and to V by quotient closure. This proves (2) by exactness in ℰ.

Consequently the multiplicity vector of D_max(P₀) is bounded by
M e_s for **each** s with Hom(Y_i/P₀,T_s) nonzero. In the opposite
case of a nonlinear map between arbitrary S-labels L→P of the two
signs, restricting to any S-simple subobject U_i and projecting
to any S-simple quotient T_s still gives nonlinear maps U_i→P
and L→T_s by the deviation test. Apply both bounds.

If Y_i/P₀=T_s, the object D_max(P₀) is isomorphic to the largest
H₋-subobject in 𝒲 of Z_s/U_i, where the inclusion U_i→Z_s is
the factorization of U_i→T_s. For (1) gives an ordinary embedding
E_D→Z_s with cokernel in ℰ by (2), and consequently D gives the
indicated subobject. Conversely the preimage of such a subobject
in Z_s belongs to f. As an extension of a 𝒲-object by U_i it is
necessarily an E_D by vanishing of Hom from 𝒲, and the map to T_s
gives (1). Taking the largest on both sides proves the assertion.
