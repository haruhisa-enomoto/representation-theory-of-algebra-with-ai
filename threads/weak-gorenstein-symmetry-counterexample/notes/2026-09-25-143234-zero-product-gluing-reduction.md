# Zero-product two-way gluing reduces to one combined attachment

Date: 2026-09-25T14:32:34+09:00
Agent: /root
Status: proved/agent
Scope: Split local cores and a field at the second vertex; novelty not certified.

## Statement

Let C be a finite-dimensional split local k-algebra with nonzero radical.
Let U be a nonzero finite-dimensional left C-module and V a nonzero
finite-dimensional right C-module. Put D=Hom_k(-,k), and form

    A = [[C,U],[V,k]],      N=V direct-sum DU,
    B = [[k,N],[0,C]],

where both connecting multiplication maps in A are zero. Then

    A is left weakly Gorenstein  iff B is left weakly Gorenstein;
    A is right weakly Gorenstein iff B is right weakly Gorenstein.

On each side separately, all semi-Gorenstein-projective A-modules are
projective iff the same holds for B.

If U or V is semisimple, all semi-Gorenstein-projective modules are
projective on both sides of both algebras. If C is the Ringel--Zhang
algebra Lambda(q) with q of infinite multiplicative order, A either has
this projectivity property on both sides or fails weak Gorensteinness on
both sides. Thus arbitrary zero-product two-way gluing over that core
cannot refute weak Gorenstein symmetry.

The argument concerns zero multiplication maps, not zero tensor products.

## 1. The simple at the new vertex

Write e,f for the idempotents of A, with eAe=C, and S_f for the simple
at f. Suppose first that U and V are both nonsemisimple.

The right projective-cover sequence of S_f is

    0 -> (V,0) -> fA -> S_f -> 0.

Let I={c in C : cU=0}. Directly applying Hom_A(-,A) gives

    dim Ext_A^1(S_f,A)
      = dim Hom_C(V,I) + dim End_C(V) - 1.

Indeed Hom_A((V,0),A)=Hom_C(V,I) direct-sum End_C(V),
dim Hom_A(fA,A)=dim U+1, and dim Hom_A(S_f,A)=dim U.

Every nonsimple finite module over a split local algebra has at least
two linearly independent endomorphisms: besides the identity, compose
a simple quotient with a simple submodule. The resulting rank-one map
cannot be a scalar multiple of the identity. Thus the displayed Ext
group is nonzero. Applying the same argument to A^op, using U in
place of V, proves the left assertion as well.

Consequently S_f is not semi-Gorenstein-projective on either side.

## 2. Projective resolutions eventually use only the old vertex

Consider right modules first. Since both products are zero, multiplication
by V is zero on rad(eA) and rad(fA). Thus it is zero on every first
syzygy. A module with this property has components X at e and Y at f,
with just a structural map X tensor_C U -> Y. Splitting off a vector
space complement to its image expresses the module as a module generated
at e plus a direct sum of copies of S_f.

Every syzygy of a semi-Gorenstein-projective module is itself
semi-Gorenstein-projective. Section 1 excludes the S_f summands. Hence
every positive syzygy is generated at e, and every term P_i, i>=1,
of a minimal projective resolution is a sum of eA.

For left modules the same proof uses multiplication by U, which vanishes
on all first syzygies. It follows that all positive resolution terms
are sums of Ae.

In particular a left first syzygy has the form

    F(W)=Ae tensor_C W=(W,V tensor_C W),

and a right first syzygy has the form

    G(L)=L tensor_C eA=(L,L tensor_C U).

To check these identifications, use the presentation between two sums
of the e-projective. Taking the e component gives a C-projective
presentation, and tensoring it back gives the original cokernel.

## 3. The two vanishing conditions

A C-projective resolution of a left module W induces an A-projective
resolution of F(W) exactly when its positive tensor homology against V
vanishes. Adjunction gives

    F(W) is semi-Gorenstein-projective over A iff
    Ext_C^{>0}(W,C)=0,
    Tor_{>0}^C(V,W)=0, and Ext_C^{>0}(W,U)=0.             (1)

For the implication from left to right, F(W) is generated at e, so
its projective cover uses only Ae, and Section 2 gives the same
conclusion for all later terms. Taking e components therefore gives
a minimal C-projective resolution of W. Conversely the three
displayed conditions suffice by tensoring and adjunction.
The duality between finite-dimensional Tor and Ext identifies the last
two conditions with Tor_{>0}^C(N,W)=0. These are exactly the conditions
for the induced left B-module

    F_B(W)=(N tensor_C W,W,id)

to be semi-Gorenstein-projective, by the corrected one-point formula
in claim 3.

Likewise, for the right syzygies in Section 2,

    G(L) is semi-Gorenstein-projective over A iff
    Ext_C^{>0}(L,C)=0,
    Tor_{>0}^C(L,U)=0, and Ext_C^{>0}(L,V)=0.             (2)

These say exactly Ext_C^{>0}(L,C direct-sum N)=0, the condition for
J_B(L)=(0,L) to be semi-Gorenstein-projective over B. Conversely the
displayed conditions construct the required induced A-resolution.

Every semi-Gorenstein-projective left B-module is F_B(W) plus a
projective at the new vertex. Every semi-Gorenstein-projective right
B-module has first syzygy J_B(L). These are the one-point formulas.

## 4. Complete resolutions obey the same conditions

For the left side, the following complexes correspond:

- a totally acyclic A-projective complex using only Ae;
- an exact complex P of finite C-projectives such that Hom_C(P,C),
  V tensor_C P, and Hom_C(P,U) are exact;
- a totally acyclic B-projective complex using only the projective
  at the C vertex.

The first equivalence is restriction and adjunction. The second uses
D Hom_C(P,U)=DU tensor_C P and N=V direct-sum DU. The corresponding
cycles are F(W) and F_B(W).

These complexes detect all nonprojective Gorenstein-projective modules
at issue. In a minimal complete A-projective resolution, every cycle
is a first syzygy and is semi-Gorenstein-projective. Section 2 forces
every term to use Ae. For B, each left cycle without projective
summands is induced from C by claim 3, and its projective cover uses
only the projective at C. On the right, each cycle is of the form
J_B(L), by the first-syzygy description. These arguments also allow
the usual splitting off of projective and contractible summands.

Thus, for W satisfying (1),

    F(W) is Gorenstein-projective iff F_B(W) is.

On the right the same argument uses exactness of

    P, Hom_C(P,C), P tensor_C U, Hom_C(P,V).

Dualizing the third complex identifies it with Hom_C(P,DU), so
G(L) is Gorenstein-projective iff J_B(L) is, for L satisfying (2).

To pass from first syzygies back to the original modules, use the
following standard consequence of the projective pushout argument:
a semi-Gorenstein-projective module with a Gorenstein-projective
syzygy is Gorenstein-projective. Its proof is recorded in
the [attachment note](2026-09-05-101746-ultimately-closed-attachment-obstruction.md).
This proves the two weak-Gorenstein equivalences.

The projectivity equivalences follow in the same way. An induced
e-generated module here is projective exactly when its underlying
C-module is projective. Indeed a projective at f cannot be a summand:
it has a nonzero connecting action that vanishes on the induced
module. Finally a semi-Gorenstein-projective module with projective
first syzygy is projective, since its projective-cover sequence splits.

## 5. Semisimple bridges and the Ringel--Zhang consequence

If U or V is semisimple, the
[semisimple-bridge theorem](2026-09-25-142337-two-way-gluing-obstructions.md)
makes A semi-Gorenstein-projective-free on both sides. The module N
then has a nonzero simple direct summand. Positive Tor with that
summand, or positive Ext into it, forces a minimal C-free resolution
to terminate immediately. The one-point formulas therefore make B
semi-Gorenstein-projective-free on both sides as well. This proves
the stated equivalences in the remaining case.

For C=Lambda(q), apply claim 7 to the combined attachment N. Its two
alternatives transfer to A by the equivalences just proved. No
restriction on the dimensions or projective dimensions of U and V
is needed.

## Canonical implications

- Strengthen claim 8 from semisimple-bridge freeness to the general
  zero-product gluing reduction; retain the former theorem as a
  projectivity corollary and part of the proof.
- Close arbitrary zero-product two-way gluing over the infinite-order
  Ringel--Zhang core, including two nonsemisimple bridges.
- For this core, a surviving two-way route needs a nonzero connecting
  product. Other cores may still be approached through the combined
  one-point attachment. The general conjecture remains open.
