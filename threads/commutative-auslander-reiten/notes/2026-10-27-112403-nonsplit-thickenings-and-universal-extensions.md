# Singular pushforward, truncation, and a degree-two seed

Date: 2026-10-27T11:24:03+09:00
Agent: /root/dg_realization, with stated contributions by /root

Status: proved/agent; not independently audited or owner-checked. No counterexample to ARC is produced.

## The unavoidable conormal class

Let R -> S=R/I be a proper quotient of commutative Artinian local rings, and let M be a nonzero finite S-module. The change-of-rings spectral sequence gives the five-term exact sequence

0 -> Ext_S^1(M,M) -> Ext_R^1(M,M)
  -> Hom_S((I/I^2) tensor_S M,M) --delta--> Ext_S^2(M,M)
  -> Ext_R^2(M,M).

Indeed, its E_2 page is Ext_S^p(Tor_q^R(S,M),M), converging to Ext_R^{p+q}(M,M); Tor_0=M and Tor_1=(I/I^2) tensor_S M follow by tensoring 0 -> I -> R -> S -> 0 with M.

In particular, if Ext_S^1(M,M)=Ext_S^2(M,M)=0, then

Ext_R^1(M,M)=Hom_S((I/I^2) tensor_S M,M) != 0.

For nonvanishing, I/I^2 is nonzero by nilpotence of I, and its tensor product with the nonzero finite module M is nonzero by reduction modulo the maximal ideal. Every two nonzero finite modules over an Artinian local ring have a nonzero homomorphism: compose a quotient onto the residue field with an inclusion of the residue field into the target's socle.

Thus singular pushforward along a proper Artinian quotient necessarily destroys the rigidity of an already 2-rigid ordinary module. The source's degree-two vanishing leaves no transgression target in which to cancel this class.

Suppose the rings are finite-dimensional split local k-algebras. Put

r=dim_k I/m_R I,  t=dim_k M/m_S M,  s=dim_k soc_S(M).

Then Hom_S((I/I^2) tensor M,M) contains the rts-dimensional space of maps from the source top to the target socle. Consequently Ext_R^1(M,M)=0 requires Ext_S^1(M,M)=0 and dim_k Ext_S^2(M,M)>=rts. If one also requires Ext_R^2(M,M)=0, exactness forces delta to be an isomorphism, so necessarily

dim_k Ext_S^2(M,M)=dim_k Hom_S((I/I^2) tensor M,M)>=rts.

The improvement from injectivity to bijectivity was pointed out by the lead agent `/root` and is recorded with that provenance.

## Explicit nonsplit square-zero multiplication and transgression

Now fix a commutative k-algebra S and a finite S-module I. A k-split square-zero extension has underlying vector space R=S direct-sum I and multiplication

(a,u)(b,v)=(ab, av+bu+mu(a,b)),

where mu:S tensor_k S -> I is normalized, symmetric, and satisfies

a mu(b,c)-mu(ab,c)+mu(a,bc)-mu(a,b)c=0.

These equations say exactly that the displayed multiplication is unital, commutative, and associative. Changing the k-linear section changes mu by a Hochschild coboundary. Symmetric cocycles modulo such changes describe the commutative extension classes (the degree-two Harrison description in characteristic zero). The associative class lies in HH^2(S,I).

For f in Hom_S(I tensor_S M,M), the transgression is represented, up to the conventional overall sign, by the explicit bar cochain

c_f(a,b)(m)=f(mu(a,b) tensor m).

It is a cocycle in the bar complex computing Ext_S^2(M,M). Equivalently, apply the coefficient map I -> End_k(M), u |-> (m |-> f(u tensor m)), to the Hochschild extension cocycle mu. Thus the first rigidity screen is an injectivity test for a linear map whose entries depend linearly on the coefficients of mu. A two-degree screen asks whether this map is an isomorphism. Associativity and commutativity of R have already been enforced by the cocycle equations.

In particular mu=0 gives delta=0. A split square-zero extension cannot remove any conormal self-extension. A nonsplit extension must deliberately start with nonzero Ext_S^2(M,M); applying this stage only after all positive self-Ext has already been killed is impossible.

The change-of-rings spectral sequence and the general Yoneda interpretation of d_2 are given by Mariano Suarez-Alvarez, *Applications of the change-of-rings spectral sequence to the computation of Hochschild cohomology*, arXiv:0707.3210v1, source `change.tex`, lines 48--57 and 404--415. The extension-class description is at lines 518--537 and 596--612. The concrete cochain above follows directly by applying f to the multiplication error of a k-linear section; it is included here as the constructing argument, not merely attributed to a general spectral-sequence slogan.

## Regular-target vanishing remains separate

The same pushforward must satisfy Ext_R^{>0}(M,R)=0. There is a derived adjunction

RHom_R(M,R)=RHom_S(M,D),  D=RHom_R(S,R).

This is an independent condition on the cocycle mu and the resulting extension ring. In particular H^0(D)=Ann_R(I), and the low-degree spectral sequence gives

0 -> Ext_S^1(M,Ann_R I) -> Ext_R^1(M,R)
  -> Hom_S(M,Ext_R^1(S,R)) -> Ext_S^2(M,Ann_R I)
  -> Ext_R^2(M,R).

Thus Ext_S^1(M,Ann_R I)=0 is a necessary first test, followed by a second transgression condition. The self-Ext transgression test does not imply these conditions or any higher regular-target vanishing. No Gorenstein hypothesis on the final R is imposed.

## Direct-summand obstruction to a seed

If M has a nonzero direct summand C with Ext_S^2(C,C)=0, the conormal transgression cannot be injective. Restrict its source to the nonzero block Hom_S(I tensor C,C), and extend maps by zero on the other summands. Naturality shows that this block maps to Ext_S^2(C,C), so it maps to zero. Hence every indecomposable summand of a useful seed must have nonzero degree-two self-Ext.

For the 48-dimensional non-Gorenstein example S of Bohmler--Marczinzik, the literature supplies Ext_S^1(DS,S)=0 and Ext_S^2(DS,S)!=0. Therefore S direct-sum DS is rigid with nonzero degree-two self-Ext. But both of its summands have zero degree-two self-Ext, so this tempting seed fails the preceding block test. The source is arXiv:2608.09701v1, `Mainfilenew_revised_1_.tex`, lines 708--828. Its numerical calculation is not repeated or independently audited here.

## A universal extension produces the missing degree-two classes

Let S be a finite-dimensional symmetric algebra and U an indecomposable nonprojective module with

Ext_S^1(U,U)=Ext_S^2(U,U)=0,
Ext_S^4(U,U)!=0,  Ext_S^5(U,U)!=0.

The recorded 30-dimensional commutative Gorenstein algebra and 31-dimensional module U meet these hypotheses. The first two vanishings come from Bohmler--Marczinzik, arXiv:2608.09701v1, source `Mainfilenew_revised_1_.tex`, lines 831--1120. The higher nonvanishing is the proved/agent theorem in `threads/auslander-questions/notes/2026-09-12-074115-betti-growth-excludes-the-commutative-rigid-syzygy-orbit.md`: Ext^n(U,U) is nonzero for every n>=3. This use preserves that constructing provenance and does not audit the result.

Set A=Omega_S^3 U and B=U. In the stable category of a symmetric algebra, Tate duality gives

Ext_S^1(B,A)=TateExt_S^{-2}(U,U)=D Ext_S^1(U,U)=0.

Also Ext_S^1(A,A)=Ext_S^1(B,B)=0 and

V=Ext_S^1(A,B)=Ext_S^4(U,U)!=0.

Choose an extension

0 -> B^d --i--> N --p--> A -> 0

whose connecting map Hom_S(B^d,B) -> Ext_S^1(A,B) is surjective. For example, take d=dim_k V and an extension vector consisting of a k-basis of V. A smaller minimal generating set over End_S(B) also suffices.

Applying Hom_S(-,B) shows Ext_S^1(N,B)=0 by universality. Applying Hom_S(-,A) shows Ext_S^1(N,A)=0 because Ext_S^1(A,A)=Ext_S^1(B,A)=0. Applying Hom_S(N,-) to the extension now shows Ext_S^1(N,N)=0.

At the same time there is an injection

Ext_S^2(A,B^d) -> Ext_S^2(N,N).

To see this, first apply Hom_S(-,B^d). The term preceding Ext_S^2(A,B^d) is Ext_S^1(B^d,B^d)=0, so pullback along p injects it into Ext_S^2(N,B^d). Then apply Hom_S(N,-). The term preceding Ext_S^2(N,B^d) is Ext_S^1(N,A)=0, so pushout along i injects it into Ext_S^2(N,N). The composite is the claimed injection.

Its source is Ext_S^5(U,U)^d, which is nonzero. Thus this construction provably yields a new rigid module N with nonzero degree-two self-Ext. It uses a larger module over the existing ring; it is not the original 2-rigid U. Since S is Gorenstein, regular-target Ext vanishes for this seed, although it must be rechecked after constructing R.

### A minimal choice yields an indecomposable seed

The lead agent `/root` proposed the minimal-approximation argument below during construction. The quotient by K in the endomorphism argument records the possible nonuniqueness of an induced map on A.

Work in the stable category of S and choose f:A -> Sigma B^d to be a minimal left add(Sigma B)-approximation. This is achieved by taking a minimal generating set of Ext^1(A,B) over the local algebra stable-End(B), instead of an arbitrary k-basis. Complete it to the triangle

B^d --i--> N --p--> A --f--> Sigma B^d.

Tate duality and Ext^2(U,U)=0 give Hom_st(B,A)=TateExt^{-3}(U,U)=D Ext^2(U,U)=0.

First, N has no stable summand isomorphic to B. If u:B -> N and v:N -> B split such a summand, then p u=0, so u=i c for a map c:B -> B^d. Consequently (v i)c=id_B. Splitting this summand of B^d decomposes the triangle into the identity triangle B -> B and a second triangle. Then f has a zero component on one Sigma B summand, contradicting left minimality.

For any n in End_st(N), Hom_st(B,A)=0 gives an a in End_st(A) with p n=a p. Put

K=ker(End_st(A) -> Hom_st(N,A)),  a |-> a p.

The class a modulo K is unique. It defines a ring map

End_st(N) -> End_st(A)/K.

This map is surjective: for a in End_st(A), the approximation property factors f a through f, and the morphism-of-triangles axiom provides the desired n. In particular every endomorphism of A lifts across p; this also shows that K is a two-sided ideal, so the displayed ring quotient is well-defined. Its kernel consists of maps N -> B^d -> N. Since N has no B summand and the stable category is Krull--Schmidt, this kernel is contained in the radical of End_st(N).

The ideal K is proper. Otherwise p=0, and the triangle makes N a summand of B^d. This contradicts Ext^2(N,N)!=0, since Ext^2(B,B)=0. Because A is indecomposable in the stable category, End_st(A) is local; its quotient by the proper ideal K is local. The surjection with radical kernel therefore makes End_st(N) local.

Delete the projective summands of the module representative N and call the remaining module N_0. It is nonzero and indecomposable. Positive Ext groups are unchanged because S is self-injective. Thus the construction gives an indecomposable nonprojective module satisfying

Ext_S^1(N_0,N_0)=0,  Ext_S^2(N_0,N_0)!=0,
Ext_S^{>0}(N_0,S)=0.

This supplies a usable type of source for a nonsplit thickening. The explicit transgression for a chosen square-zero ideal remains to be constructed, and the inequality involving its top and socle has not been numerically checked. This proof provides no assertion that a thickening kills all higher self-Ext or preserves regular-target Ext.

## A concrete 29-dimensional calibration and its whole-family obstruction

There is also a smaller exact calibration of the transgression. Denote the original Bohmler--Marczinzik Gorenstein algebra by R_0, its socle by J, and set S_0=R_0/J. The Hilbert function of S_0 is 1+14t+14t^2, and J is one-dimensional with J^2=0. The original module U has radical layers (2,25,4), so J=m_{R_0}^3 annihilates U and U is an S_0-module. It remains indecomposable because its endomorphism ring is unchanged.

The recorded numbers also determine its socle dimension exactly, without a new computation. We have dim soc(U)>=4. The existing graded calculation gives dim top(Omega^2 U)>=18, while the source gives dim Hom(Omega^2 U,U)=78. All maps from that top to soc(U) are module maps, so 18 dim soc(U)<=78. Hence dim soc(U)=4.

The five-term sequence for R_0 -> S_0, using the recorded Ext_{R_0}^1(U,U)=Ext_{R_0}^2(U,U)=0, now gives

Ext_{S_0}^1(U,U)=0,
Hom_{S_0}(k tensor U,U) --delta_0--> Ext_{S_0}^2(U,U) is an isomorphism.

In particular dim_k Ext_{S_0}^2(U,U)=2*4=8. Thus S_0 and U are a fully explicit non-Gorenstein source with nonzero degree-two self-Ext, and the original ring R_0 gives an invertible 8-by-8 transgression. This does not just posit enough degree-two classes: the required cancellation already occurs in a known extension. The multiplication cocycle is obtained from any k-linear section of R_0 -> S_0 by subtracting the S_0 product.

However varying only that socle extension while retaining U can never resolve ARC. Here is an entire-family obstruction, developed concurrently with `/root` from the earlier Betti-growth mechanism.

Let R be ANY commutative Artinian local k-algebra fitting into a square-zero socle extension

0 -> k -> R -> S_0 -> 0,

and let U retain its fixed S_0-module structure. Then dim R=30, its embedding dimension e is at least 14, and U still has dimension 31, top dimension 2, socle dimension 4, and first radical layer dimension 25. Write b_n=dim top(Omega_R^n U). Minimal covers give

b_1>=2e-25>=3,  dim Omega_R U=29,
b_2>=(e+1)b_1-29>=15b_1-29,
b_3>=15b_2-30b_1+29.

The last two inequalities imply

b_3-10b_2>=45b_1-116>0.

For every n>=1, the same cover argument gives

b_{n+1}>=15b_n-30b_{n-1}.

Thus b_n>=10b_{n-1} for every n>=3, and b_{n+1}>=12b_n thereafter. The top-to-socle Hom estimate gives

dim Ext_R^n(U,U)>=4b_n-27b_{n-1}>0  for every n>=3.

In particular

dim Ext_R^3(U,U)
 >=4(15b_2-30b_1+29)-27b_2
 >=375b_1-841>=284.

These estimates do not assume that R is graded or Gorenstein, or that the first two self-Ext groups vanish. Therefore they cover every commutative square-zero socle cocycle of S_0 by k, including nonsplit and nonhomogeneous extensions. The fixed-module socle-extension family is a calibration of degree-two cancellation, not a candidate family for all-degree vanishing. A further stage must change the module as well as the ring.

## Taking H_0 of a perfect complex

Let P=(P_1 -> P_0) be a two-term complex of finite free R-modules, let M=H_0(P), and let K=H_1(P). Thus

0 -> K -> P_1 -> P_0 -> M -> 0

is exact. For T=M or T=R put

E(P,T)=coker(Hom_R(P_0,T) -> Hom_R(P_1,T)).

Restriction from P_1 to K induces a map rho_T:E(P,T) -> Hom_R(K,T). Dimension shifting gives the exact sequence

0 -> Ext_R^1(M,T) -> E(P,T) --rho_T--> Hom_R(K,T)
  -> Ext_R^2(M,T) -> 0,

and Ext_R^n(M,T)=Ext_R^{n-2}(K,T) for n>=3.

Therefore taking H_0 can preserve the full required vanishing only if BOTH rho_M and rho_R are isomorphisms and Ext_R^{>0}(K,M direct-sum R)=0. These are exact necessary and sufficient data. The two-scalar mechanism could conceivably engineer the two maps rho_T, but a determinant calculation for rho_M alone would leave rho_R and the infinite tail unresolved.

There is also an explicit reason why an intermediate perfect object cannot retain positive self-orthogonality after a nontrivial Artinian local realization. If a bounded minimal finite-free complex P has nonzero terms in homological degrees a<b, then

Ext_R^{b-a}(P,P)!=0.

Indeed, maps from the top term P_b to the bottom term P_a form the extreme component of the Hom complex; all are cycles, and boundaries have entries in m because P is minimal. Their quotient is nonzero modulo m. Hence a positively self-orthogonal perfect complex over a local ring is concentrated in one degree after removing contractible summands. Its H_0 is free or zero.

This does not prohibit taking H_0 of a nonrigid perfect complex. The exact rho_T formula identifies the additional maps that such a truncation must arrange. It is an interface for engineering, not a proof that the interface can be satisfied.

## Canonical consequences and remaining gap

The useful new constructions are the indecomposable rigid-but-not-2-rigid seed N_0 and the explicit S_0,U calibration of a nonzero commutative square-zero transgression. The conormal criterion gives an exact necessary isomorphism for any stage intended to remove first and second self-Ext. The whole-family growth estimate closes the proposal to vary only a one-dimensional socle extension while retaining the original U.

A further construction must couple a ring extension to a changed module, arrange all higher self-Ext, and check the independent regular-target complex. No such complete coupled construction is supplied here. These findings are progress within the campaign, not a counterexample or a universal positive proof.
