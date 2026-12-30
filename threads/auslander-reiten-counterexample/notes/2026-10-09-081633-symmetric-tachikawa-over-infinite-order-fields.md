# Symmetric Tachikawa counterexamples over infinite-order fields

Date: 2026-10-09T08:16:33+09:00
Agent: /root
Status: proved/agent

## The result and its dependencies

Let k be a field containing an element of infinite multiplicative order.
There is a finite-dimensional symmetric k-algebra A and a finite
nonprojective left A-module M such that

    Ext_A^a(M,M)=0 for every a>0.

Thus Tachikawa II fails even for symmetric algebras over every such field.
Since A is self-injective, M is Gorenstein-projective and its positive
regular Ext also vanishes, giving an ARC/GPC counterexample in this
stronger algebra class. The field-preserving three-fold transfer further
gives a finite-dimensional nonselfinjective k-algebra B with

    domdim B=infinity,    Ext_B^a(D_k B,B)=0 for every a>0.

Here D_k=Hom_k(-,k). These statements include every characteristic-zero
field, and precisely the positive-characteristic fields not algebraic
over their prime fields. They do not settle the remaining fields.

This is an extension of the constructing-agent
[fourth-root ARC construction](2026-10-07-205211-quartic-twist-arc-construction.md),
using its characteristic-two interpretation from Section 6 of the
[one-parameter note](2026-10-07-212149-characteristic-two-one-parameter-arc.md).
Those arguments supply the finite Frobenius algebra, derived-induction
bimodule, nonzero evaluated lifts for every nonzero scalar, and signed
triangular complete resolution. They are used at their recorded
proved/agent evidence level, without a new independent audit.

The additional work here is the negative-degree calculation for that
Frobenius construction and the ensuing symmetric transfer over k. The
architecture and the symmetric characteristic-two calculation come from
OpenAI, *A counterexample to Tachikawa's second conjecture*, September 23,
2026, at frozen commit adc7f1241b42e322a6451854ab7e4b4c146bf78a in
openai-math. The relevant source files are
build/sections/stable.tex, bimodule.tex, triangular.tex, and transfer.tex
in that paper's preprint directory. Its source theorem and Lean check
retain their original three-parameter characteristic-two scope.

Stable duality is used in its Frobenius form: the Serre functor is
Omega nu, where nu is the Nakayama functor. See Alex Dugas,
*Resolutions of mesh algebras: periodicity and Calabi–Yau dimensions*,
[arXiv:1003.4960v2](https://arxiv.org/abs/1003.4960v2), Section 2;
the local source is references/items/arxiv/1003.4960v2/source/arxiv-source.tex,
line 145. That statement precedes the algebraically closed restriction
and is translated from right modules by opposition.

The present proof is not independently audited, owner-checked, or
Lean-formalized. It makes no claim of publication priority. No new
computational certificate is used: the added assertions are all-degree
arguments, rather than extrapolations from finite Ext calculations.

## 1. The existing construction over a suitable finite extension

Choose q in k of infinite order. In characteristic two put ell=k and
iota=1. Otherwise let ell=k(iota), with iota²=-1; this is a field
extension of degree at most two. We first work over ell, and write
D=Hom_ell(-,ell). The element -q also has infinite order, since
(-q)^n=1 would imply q^(2n)=1.

Use the ten-dimensional signed seed C from the
[seed note](2026-10-07-202606-signed-seed-and-lifting-obstruction.md),
with its f-simple s. Its grading gives the automorphism
alpha(c)=iota^deg(c)c. Put

    T=C⋉(DC)_alpha,    E=T⊗_ell T,    X=s⊗_ell s.

The subscript twists the right action. The algebra E is Frobenius;
its Nakayama automorphism is the tensor square of

    nu_T(a,phi)=(alpha^(-1)(a), phi∘alpha).

Its Nakayama functor fixes the one-dimensional character module X.
This does not assert that the functor is the identity on the stable
category or on all morphisms.

Write [1] for cosyzygy in the stable category of E and put

    H^a=stableHom_E(X,X[a]),
    P=ell<tau_1,tau_2>/(tau_2 tau_1+tau_1 tau_2),
    P_m=span{tau_1^u tau_2^v : u+v=m},    P_m=0 for m<0.

The generators have cohomological degree three. The existing proof gives
H^(3m)=P_m for m≥0, with all other nonnegative degrees zero. In particular
X is nonprojective and H^0=ell.

For H in ell^× let h_H fix C and multiply its dual ideal by H, and set

    sigma_H=h_H⊗h_H,    U_H=E_(sigma_H).

Tensoring with U_H identifies with restriction along sigma_H^(-1).
Use the character identification U_H X=X. It acts on P_m by H^(-m).

Let I be the stable image of E⊗^L_(C⊗C) E. The existing construction
gives a finite E-bimodule Y, projective on both sides, representing
I[-1], and, for every H≠0, a bimodule map

    g_H:U_H→Y

whose evaluated class in stableHom_E(X,YX) is nonzero. Here YX means
Y⊗_E X. The weighted trace argument proving this fact works with
iota=1 in characteristic two as well. All these choices are made
over ell itself, without specializing arbitrary generic matrices.

## 2. Negative self-extensions and their twist weights

Frobenius stable duality and nu(X)≅X give

    H^(-3m-1)≅D P_m for m≥0,

with all other negative groups zero. We need the composition actions,
not only the dimensions.

Choose a nonzero functional lambda:H^(-1)→ell. Serre duality at the
fixed object X makes the following pairing perfect:

    (beta,p)_m=lambda(p[-3m-1] beta),
    beta in H^(-3m-1),    p in P_m.

Indeed the Serre target of X is nu(X)[-1]≅X[-1]. A choice of that
isomorphism supplies the trace, and any nonzero lambda differs from
it by a scalar. For m≥1, associativity of shifted composition gives

    (tau_i beta,p)_(m-1)=(beta,p tau_i)_m.

Thus postcomposition on negative groups is dual to right multiplication
on P. This uses neither symmetry of E nor triviality of nu on Ext.
Keeping right multiplication here is essential outside characteristic two.
The map from H^(-1) to H^2 is zero because its target is zero.

The action in degree -1 can be computed directly. Put p_f=f⊗f and
zeta=f*⊗f*, using the dual character vector in each factor of T.
The map X→Ep_f sending 1 to zeta lands in rad(E)p_f=Omega X.
It is nonzero stably. To see this in the Frobenius setting, write
J=rad E and t for its Frobenius functional. If Jb=0, then for j in J
and a in E,

    t(abj)=t(nu_E^(-1)(j)ab)=0.

Nondegeneracy implies bJ=0. Consequently every composite
X→E→Jp_f is zero, and the same holds through any finite projective.
The nonzero socle map therefore spans H^(-1).

The comparison of the twisted projective cover with Ep_f is sigma_H.
It induces the identity on X and sends zeta to H²zeta. Hence U_H acts
on H^(-1) by H². Applying the exact functor to the pairing gives

    (U_H(beta),H^(-m)p)_m=H²(beta,p)_m.

Its nondegeneracy proves the full action formula

    U_H|H^(3m)=H^(-m) id,
    U_H|H^(-3m-1)=H^(m+2) id.                         (1)

This holds in every characteristic under the present construction.

## 3. The evaluated induction bimodule in every degree

Put W^a=stableHom_E(X,YX[a]). We prove

    W^a=ell for a=-3,0, and W^a=0 otherwise.            (2)

The filtered model in Section 4 of the fourth-root note is the stable
image L_0=IX[-4] of the tensor square of the coefficient triangle,
shifted by -4. Its three successive quotients are

    X,    X[-2]⊕X[-2],    X[-4].

With signed tensor-complex conventions, the adjacent attaching maps are
(tau_1,tau_2) and (tau_2,tau_1)^t. Their composite vanishes by
anticommutation. Set

    d_l:(H^(l-2))²→H^(l+1),     (u,v)↦tau_1 u+tau_2 v,
    d'_l:H^(l-4)→(H^(l-1))²,    w↦(tau_2 w,tau_1 w).

On the nonnegative groups these are the skew-polynomial Koszul maps.
For m≥0 the sequence

    0→P_(m-1) --w↦(tau_2 w,tau_1 w)→ P_m²
      --(u,v)↦tau_1 u+tau_2 v→ P_(m+1)→0

is exact. Ordered monomials show that P is a domain, dim P_m=m+1,
and the row is onto. The column is injective, its composite with the
row is zero, and the dimensions give middle exactness.

The right-hand sequence

    0→P_(m-1) --w↦(w tau_1,w tau_2)→ P_m²
      --(u,v)↦u tau_2+v tau_1→ P_(m+1)→0

is exact by the same argument. Section 2 identifies its dual with the
maps on negative groups. At m=0 the last negative target is the actual
zero group H^2, so the argument includes the transition out of H^(-1).
It follows in every integer degree that

    ker d_l=im d'_(l-1),
    coker d_(l-1)=ell if l=0 and zero otherwise,
    ker d'_l=ell if l=3 and zero otherwise.             (3)

We must also control the full top attachment. Let L_1 be the lower
two levels and N^l=stableHom_E(X,L_1[l]). Their triangle gives

    0→coker d_(l-1)→N^l --q_l→ker d_l→0.

For the actual top attaching map r_l:H^(l-4)→N^(l+1), naturality
gives q_(l+1) r_l=d'_l. Thus ker r_l is zero except possibly at l=3.
At that degree N^4=0, by (3) and H^2=0, so ker r_3=H^(-1)=ell.
Moreover q_l(im r_(l-1))=ker d_l. For l≠0, q_l is an isomorphism,
so r_(l-1) is onto. At l=0, N^0=ell, while the incoming source
H^(-5) is zero. Hence coker r_(l-1) is ell only at l=0.

The final triangle now gives stableHom_E(X,L_0[l])=ell exactly at
l=0,3. Since YX=L_0[3], this proves (2). This calculation permits
an additional component of the top attaching map into the bottom level;
the endpoint vanishings above control it without an extra assumption.

## 4. The two twists cancel every required degree

Choose H_1=q and H_2=q². Rescale the two maps g_(H_i) so their
evaluations equal a fixed nonzero w in W^0. With a finite free
E-bimodule Q surjecting onto Y, form the finite side-projective kernel

    0→F→U_(H_1)⊕U_(H_2)⊕Q→Y→0.

Evaluation gives FX→X⊕X→YX→FX[1]. For
V^a=stableHom_E(X,FX[a]), its long exact sequence and (2) give

    V^0=ell v, with projection p^0(v)=(1,-1);
    p^a:V^a→(H^a)² is an isomorphism for a>0 and a≤-3;
    V^(-2)=ell,    V^(-1)=(H^(-1))².

The a=1 assertion uses surjectivity of ell²→W^0. The a=-3 assertion
uses W^(-4)=H^(-3)=0. These account for the adjacent exceptional
degrees; V^(-2) is not zero.

Use the signed triangular construction from the fourth-root note:

    Lambda=[[E,0],[F,E]],
    Z=(X,N_Z,inclusion),
    N_Z=(FX⊕Ep_f)/{(v_0(x),-j(x)):x in X},

where v_0 represents v and j(1)=zeta. It supplies a totally acyclic
complex P_Z of finite Lambda-projectives with degree-zero cokernel Z.
The upper component X excludes projectivity of Z.

The full endomorphism complex of this signed cone gives, in every
integer degree, an exact sequence

    0→coker Delta^(a-1)→H^a End(P_Z)→ker Delta^a→0,     (4)

where Delta^a:(H^a)²→V^a. Naturality of F→U_(H_i) identifies its
projected matrix, up to invertible signs on rows and columns, with

    [[H_1^(-m),1],[H_2^(-m),1]]   in degree 3m,
    [[H_1^(m+2),1],[H_2^(m+2),1]] in degree -3m-1.     (5)

The cone signs depend on a, but the two branch projections have the
same signs. The computation in Section 8 of the fourth-root note
therefore applies in negative degrees as well. Formula (1) supplies
the additional scalar action needed there.

For m≥1 the positive determinant is

    q^(-m)-q^(-2m)=q^(-2m)(q^m-1)≠0.

For m≥0 the negative determinant is

    q^(m+2)-q^(2m+4)=q^(m+2)(1-q^(m+2))≠0.

No algebraic independence is used. Thus Delta^a is an isomorphism for
a>0 and a≤-3, and Delta^(-1) is an isomorphism too. At a=0 it is
onto with one-dimensional kernel. At a=-2 its source is zero and its
target is ell, so it is injective, as required.

Equation (4), with complete-resolution comparison, now gives

    H^a Hom_Lambda(P_Z,Z)=ell for a=-1,0,
                         =0 otherwise.                (6)

In particular the a=-2 vanishing uses the isomorphism Delta^(-3)
and injectivity of Delta^(-2). The nonzero cokernel of Delta^(-2)
contributes in degree -1, not degree -2.

## 5. Symmetric transfer and the original ground field

Regard Lambda, Z and P_Z as objects over k. Their underlying ring,
module homomorphisms and projectivity are unchanged. Since ell/k is
finite, the algebra and modules remain finite-dimensional over k.
Total acyclicity and the vanishings in (6) therefore still hold;
only the vector-space dimensions of the two surviving groups change.

Now use the dual over the requested field and set

    A=Lambda⋉D_k Lambda,    M=A⊗_Lambda Z.

This makes A symmetric over k directly. To recall the transfer without
any characteristic assumption, total acyclicity identifies

    D_k Lambda⊗_Lambda P_Z ≅ D_k Hom_Lambda(P_Z,Lambda)

as an exact complex of finite injectives. Hence A⊗_Lambda P_Z is
exact, has finite projective A-terms, and resolves M in nonnegative
degrees. Put N=D_k Lambda⊗_Lambda Z. The negative tail of the
injective complex is an injective coresolution of N. Finite-projective
evaluation gives, for a>0,

    Ext_Lambda^a(Z,N)≅D_k H^(-a-1) Hom_Lambda(P_Z,Z)=0.

The case a=1 uses precisely degree -2. Induction–restriction
adjunction consequently gives

    Ext_A^a(M,M)
      ≅Ext_Lambda^a(Z,Z)⊕Ext_Lambda^a(Z,N)=0.

Flatness of A over Lambda is unnecessary: exactness was proved on the
chosen resolution. If M were A-projective, tensoring its split
projective presentation with A→Lambda would make
Lambda⊗_A M≅Z projective. This is impossible. The symmetric theorem
over k follows.

Finally apply the field-preserving theorem
[homological-implications:90](../../homological-implications/CLAIMS.md#90-marczinziks-three-fold-witness-proves-universal-tc1-implies-arc)
to an ARC witness. Use its opposite-algebra right-module form and
translate the output back to left modules. It gives a nonselfinjective
finite-dimensional k-algebra B with infinite dominant dimension and
Ext_B^(>0)(D_k B,B)=0. This TC1 conclusion already follows from the
previous uniform ARC result; the new symmetric construction supplies
another eligible input.

## Canonical implications

The field hypothesis for symmetric Tachikawa II is reduced to the same
infinite-order assumption as ARC. Claim 3 is strengthened to a symmetric
witness, rather than retaining a separate weaker existential ARC claim.
Claim 4 records the TC1 consequence over the same fields. The prior
untwisted lifting obstruction remains valid and does not exclude this
Frobenius intermediate algebra.

The original OpenAI statements retain their proved/literature evidence
and recorded formal-verification scope. This broader-field conclusion
has proved/agent status and inherits that status from the fourth-root
construction as well. It gives no finite-field or algebraic-over-finite-field
counterexample. No existing parked campaign is resumed by these transfers.
