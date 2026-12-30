# Symmetric inflation and the first negative resolution term

Date: 2026-09-10T17:30:25+09:00
Agent: /root/fresh_arc_route
Status: proved/agent; full proof independently audited by /root; stable-Hom and Tate formulas also checked by /root/fresh_nakayama_route
Scope: arbitrary finite-dimensional k-algebras, finite LEFT modules

## 1. The entire regular-orthogonal input

Let Gamma be finite-dimensional and suppose a nonzero finite module X satisfies

    RHom_Gamma(X,Gamma)=0,

including degree zero. Put W=D Gamma and R=T(Gamma)=Gamma direct_sum W, with W^2=0. Finite duality gives

    W tensor^L_Gamma X=0.

Consequently the induced module R tensor_Gamma X is literally the inflated X, with W acting by zero. Inducing a minimal Gamma-projective resolution gives an exact minimal R-projective resolution. For any finite inflated Gamma-module Z, derived induction--restriction therefore gives

    Ext_R^n(X,Z)=Ext_Gamma^n(X,Z), n>=0.                 (1)

Give R its standard grading, Gamma in degree zero and W in degree one, and put X in degree zero. Every projective in this induced minimal resolution is generated in degree zero; all its differentials have entries in rad Gamma. The hypothesis controls this entire nonnegative homological half, without a Betti-number bound.

Every R-map X->R has image in W: projection R->Gamma would otherwise give a nonzero Gamma-map X->Gamma. Every R-map R->Z kills W for inflated Z. Thus every map X->Z factoring through a finite R-projective is zero, and

    underline Hom_R(X,Z)=Hom_Gamma(X,Z).                 (2)

In particular X is nonprojective, and its stable endomorphism ring is its full ordinary Gamma-endomorphism ring. Also Hom_R(X,R)=Hom_Gamma(X,W)=D X is nonzero. The original regular-dual vanishing does not transport to regular-dual vanishing over the symmetric host.

Since the stable Serre functor for symmetric R is [-1], (1)--(2) determine the entire negative self-Hom half:

    Tate Ext_R^(-m)(X,X)=D Ext_Gamma^(m-1)(X,X), m>=1.    (3)

At m=1 the right side is D End_Gamma(X), which is nonzero. This is compatible with the induced ordinary resolution. No self-orthogonality is assumed, and neither side of (3) is asserted to vanish.

## 2. The first negative term necessarily changes its generator degree

Let X->I be the actual minimal Gamma-injective envelope. Choose the Gamma-projective P corresponding to I under the Nakayama equivalence proj Gamma -> inj Gamma, so I=W tensor_Gamma P. The graded R-injective

    J=Hom_Gamma(R,I)

has its I component in degree zero and its P=Hom_Gamma(W,I) component in degree -1. The W-action is the usual evaluation W tensor P->I, which is an isomorphism here. Thus J is the R-projective R tensor_Gamma P with its generators placed in degree -1.

The natural map X->J is supported in the degree-zero component I. It is the actual R-injective envelope. Indeed all R-simples are W-annihilated, and adjunction identifies the socle of J with the socle of I in degree zero. Essentiality of X->I makes the image contain that entire socle, so it is essential in the finite R-module J.

Splice this envelope to the induced projective resolution from Section 1. The complete-resolution boundary

    R tensor P_0 -> X -> J

is homogeneous of degree zero, but its source is generated in degree zero and its target in degree -1. Hence its coefficients lie in W, of degree one; its image is exactly X. The negative half therefore changes generator degree at its first term. Exactness of the nonnegative half does not require a complete resolution generated in degree zero. An argument imposing that extra support would fail already at this actual envelope.

## 3. The tempting uniform coresolution has an opposite-direction defect

Take the actual Gamma-injective resolution I^bullet of X, placing every term in internal degree zero. Coinduction gives a complex of graded R-injectives

    C^bullet=Hom_Gamma(R,I^bullet).

Its augmentation is the inflated X->C^0, x |-> [r |-> rx]. On restriction to Gamma, the two internal strands are

    internal degree 0:   I^bullet,
    internal degree -1:  Hom_Gamma(W,I^bullet).

Thus the augmentation is an R-injective resolution of X if and only if

    RHom_Gamma(W,X)=0,                                  (4)

including Hom_Gamma(W,X). Its degree-zero cohomology has the extra summand Hom_Gamma(W,X), and its higher cohomology is Ext_Gamma^q(W,X), q>0, all in internal degree -1. Every term is generated in degree -1, but this uniform candidate need not be exact.

The original hypothesis is RHom_Gamma(X,Gamma)=0, equivalently W tensor^L_Gamma X=0. It does not supply (4). Passing from the induced projective resolution to this proposed injective resolution without verifying (4) reverses the actual Hom direction. Ordinary finite duality does not make that reversal.

This is the precise stopping point. Symmetric inflation retains the full positive self-Ext and completes it by the dual negative family (3). Its genuine first envelope changes the internal support as described, and the proposed uniform continuation requires (4). No contradiction to the existence of X follows from these facts. The degree-zero algebra of R is Gamma, not a self-injective algebra to which HI80 automatically applies; Hom_R(X,R)=DX already explains why graded regular detection over R would not contradict the starting hypothesis. No radical degeneration, finite cyclic grading repair, bounded Betti assumption or finite-window substitute is used.

## 4. Evidence scope

The actual induction and tensor-duality ingredients are HI27/HI128. Stable Serre duality for symmetric finite-dimensional algebras is the already matched HI91 ingredient. All additional assertions above have direct proofs in the text. The independent peer audit checked (1)--(3) and the projective-factor cancellation in both directions. No new literature assertion, algebra computation or data output is used. This note does not resolve Strong Nakayama or give a nonzero witness.

## Canonical implications

Claim 130 records the exact symmetric inflation and the first change of internal generator degree in the actual complete resolution. The proposed uniform coinduced continuation requires regular orthogonality in the opposite Hom direction; it does not follow from the original hypothesis.
