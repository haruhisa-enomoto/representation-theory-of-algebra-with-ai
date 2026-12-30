# Direct boundary multiplicities and an elementary Ext arrow bound

Date: 2026-09-19T19:14:54+09:00
Agent: Codex (GPT-6)
Status: proved/agent; independent mathematical audit pending

## Result

Two arguments in the directed part of the magnitude proof can be replaced.

* Boundary multiplicity one follows directly in mod A from a finite-kernel
  argument and AR duality. The proof no longer requires realizing the
  primitive factor category as modules with projective socle first.
* The bound on the two Ext dimensions attached to a new arrow follows from
  the fact that irreducible module maps are monic or epic. In fact the bound
  holds for every arrow over B, and needs no comparison of ambient and
  relative source maps.

The second replacement also gives an alternative proof of the new-sequence
Ext identity and its two vanishing maps. With that ordering, the separate
Hom--Ext vanishing lemma can be omitted from the compensation proof.

Use finite-dimensional right modules. Let A be basic, representation-finite,
and representation-directed over an algebraically closed field k. Fix a
primitive e, its simple E, and B=A/AeA. Write D_k for vector-space duality
and I=I_A(E)=D_k(Ae). We have

    Hom_A(V,I) = D_k(Ve),       [V:E]=dim_k Ve.

Every indecomposable A-module is Schur: its endomorphism ring is k, since a
nonzero noninvertible endomorphism would itself be a directed cycle. These
are the same assumptions as the live manuscript's directed deletion setting.

## 1. A finite-kernel Hom bound

**Lemma.** Let A be representation-finite over an infinite field k. Suppose
Z and I are modules with End_A(Z)=End_A(I)=k, I is injective, and

    Ext_A^1(U,Z)=0 for every submodule U of I.              (1.1)

Then dim_k Hom_A(Z,I)<=1.

Proof. Let f,g:Z -> I be nonzero maps with isomorphic kernels K_f and K_g.
If these kernels are nonzero, choose an isomorphism a:K_f -> K_g and
compose it with K_g -> Z. The sequence

    0 -> K_f -> Z -> Im f -> 0

and (1.1) show that this composite extends to an endomorphism of Z. It is
nonzero and hence a nonzero scalar. Therefore K_f=K_g as actual submodules
of Z. This equality is automatic if the kernels are zero.

The map f(z) -> g(z) is consequently a well-defined isomorphism from Im f
to Im g. Injectivity of I extends it to an endomorphism of I, again a
nonzero scalar. Thus g is a scalar multiple of f.

Distinct points of the projective space of Hom_A(Z,I) therefore give
distinct isomorphism classes of kernels. Only finitely many such classes
exist: A has finitely many indecomposables, and a submodule of the fixed
module Z has bounded length. A vector space of dimension at least two over
an infinite field has infinitely many projective points. This proves the
lemma.

The two extension steps have different justifications: vanishing of
Ext_A^1(Im f,Z) extends the map on the kernel; injectivity of I extends the
map on the image. Neither Z's projectivity nor I's simple socle is assumed
in the lemma.

## 2. Boundary multiplicity without an auxiliary realization

Let Z be indecomposable. Suppose either Z is injective or tau_A^- Z is a
B-module. For every submodule U of I, we claim Ext_A^1(U,Z)=0.
This is immediate when Z is injective. Otherwise AR duality gives

    D_k Ext_A^1(U,Z) = underline_Hom_A(tau_A^- Z,U).

Since U is a submodule of I and (tau_A^- Z)e=0, even the ordinary Hom
space vanishes:

    Hom_A(tau_A^- Z,U) subset Hom_A(tau_A^- Z,I)=0.

The lemma, applied inside mod A, now gives

    [Z:E] = dim_k Hom_A(Z,I) <= 1.                         (2.1)

Apply the same argument to A^op and dual modules to obtain

    Z projective or (tau_A Z)e=0  ==>  [Z:E]<=1.           (2.2)

In particular, an ambient almost split sequence 0 -> X -> V -> Y -> 0
satisfies

    Ye=0 ==> [X:E]<=1,       Xe=0 ==> [Y:E]<=1.             (2.3)

All indecomposable projectives and injectives also have multiplicity at
most one at E, by (2.1)--(2.2).

For the primitive factor category D=(mod A)/[mod B], the existing
tau-factor proposition identifies a surviving tau-injective with an ambient
injective or a module Z whose ambient tau_A^- Z is killed in the quotient.
Thus (2.1) gives multiplicity exactly one on its tau-injectives. The dual
statement gives the tau-projectives. This proves all three assertions of
manuscript Proposition `prop:unit-boundary` directly.

The old proof's use of Iyama's realization, the faithful quotient algebra,
and its restricted Yoneda equivalence is unnecessary for this proposition.
Those constructions may still be used for the separate poset realization
and intrinsic surplus argument; this note does not remove them from those
parts of the proof.

## 3. Opposite Ext contributions cannot meet across an irreducible map

For indecomposable B-modules X put

    F(X)=Ext_A^1(E,X),       eta_X=dim_k F(X),
    G(X)=Ext_A^1(X,E),       zeta_X=dim_k G(X).

Retain the short AR-duality argument identifying the relevant stable Hom
spaces with ordinary Hom spaces at the simple E. Together with (2.3), it
gives the manuscript's bounds eta_X,zeta_X in {0,1}.

First, F(X) and G(X) cannot both be nonzero. In a directed module category,
Ext_A^1(U,V)!=0 forces a path of nonzero nonisomorphisms from V to U:
AR duality supplies a nonzero map V -> tau_A U, followed by the two
components through a middle summand of the almost split sequence ending
at U. An isomorphism step can be removed. Ext in both directions between
E and X would therefore give a cycle. Hence

    eta_X zeta_X = 0.                                     (3.1)

**Arrow bound.** If Irr_B(X,Y)!=0, then

    eta_X + zeta_Y <= 1.                                  (3.2)

Choose an irreducible representative f:X -> Y. Factoring through its image
shows that f is either monic or epic: irreducibility forces the
corestriction or the inclusion of the image to be an isomorphism.

If f is monic, its cokernel is a B-module. Since Hom_A(E,coker f)=0, the
long exact sequence gives an injection F(X) -> F(Y). Thus eta_X>0 and
zeta_Y>0 would contradict (3.1) at Y. If f is epic, its kernel is a
B-module and Hom_A(ker f,E)=0. The dual exact sequence gives an injection
G(Y) -> G(X), and the same two positive contributions would contradict
(3.1) at X. The binary bounds prove (3.2).

This applies to all B-arrows. In particular c_XY>0, where
c_XY=dim Irr_B(X,Y)-dim Irr_A(X,Y), implies (3.2). It replaces the entire
proof of manuscript Lemma `lem:new-arrow-unit`, including its trace Ext
vanishing argument and its treatment of B-injective source modules.

The irreducibility fact is proved above from the definition; no new
literature theorem is an input. For comparison, Ringel's
[definition of irreducibility](https://www.math.uni-bielefeld.de/~ringel/lectures/rs/ar-def.htm)
states precisely the factorization property used here. The new conclusion
(3.2) and its application are agent proofs, not claims attributed to that
reference.

## 4. Optional reordering of the new-sequence argument

The arrow bound also implies that for every almost split B-sequence

    0 -> M -> U -> N -> 0,

we have eta_M+zeta_N<=1. Indeed Hom_A(E,N)=0 gives an injection
F(M) -> F(U). If eta_M>0, some indecomposable middle summand X has
eta_X>0. Its component X -> N is irreducible, so (3.2) gives zeta_N=0.
The binary bounds prove the assertion.

Now assume this sequence is new, meaning that it is not an almost split
A-sequence. Retain the existing relative almost split sequence lemma and
put q=tau_A N. It identifies R_B(q)=M, and (2.3) gives [q:E]=1. The
module Q=q/M has no nonzero B-submodule, so its socle is precisely E.
Applying Hom_A(E,-) gives

    0 -> Hom_A(E,q) -> Hom_A(E,Q) -> F(M) -> Ext_A^1(E,q).

Here dim Hom_A(E,q)=zeta_N and dim Hom_A(E,Q)=1. Exactness gives
eta_M+zeta_N>=1. Combining with the preceding upper bound yields

    eta_M+zeta_N=1.                                       (4.1)

Moreover, F(M) -> Ext_A^1(E,q) is zero. If eta_M=0 this is immediate;
otherwise eta_M=1 and zeta_N=0, and the connecting map from the
one-dimensional Hom_A(E,Q) is an isomorphism onto F(M). Dually, with
p=tau_A^- M and L_B(p)=N, the map G(N) -> Ext_A^1(p,E) is zero.

Thus the new-sequence identity and both vanishing maps can be proved
without using the separate implication Hom_A(V,W)!=0 => Ext_A^1(V,W)=0.
The compensation proof's final injections into new middle summands remain
as before. Summing them gives, with r the number of new B-sequences and
c=sum_XY c_XY,

    r <= sum_XY c_XY(eta_X+zeta_Y) <= c.

For a minimal manuscript replacement, one may instead retain the current
new-sequence argument and replace only the arrow-bound proof by Section 3.
The more uniform ordering in this section removes the separate Hom--Ext
lemma as well. Both are complete proof alternatives, not additional
assumptions about the compensation inequality.

## Canonical implications

These are proof-internal replacements for Claims 3, 9, and 21; their
statements and proved/agent statuses do not change. The first removes the
auxiliary realization from the boundary multiplicity proof, and the second
replaces the detailed new-arrow analysis by module exactness and
irreducibility. The relative almost split sequence lemma and the intrinsic
poset surplus argument remain inputs. The standard-form dependency of the
global alternatives is unaffected.

The comparison manuscript is `paper/magnitude-conjecture/main.tex` at
source blob `b8bae236f92b9bdf02568ed76c01cfe2dbef4bf8`. No live manuscript,
F1, or Lean source is edited. These arguments are separate from the owner's
other theory directions, which were not pursued. No computational evidence
or data output is produced; independent mathematical audit is pending.
