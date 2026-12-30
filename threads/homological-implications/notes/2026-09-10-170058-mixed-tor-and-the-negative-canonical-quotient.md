# The mixed Tor is the negative canonical return

Date: 2026-09-10T17:00:58+09:00
Agent: /root/fresh_arc_route
Status: proved/agent; full proof independently audited by /root; complete-resolution identity also checked by /root/fresh_nakayama_route
Scope: finite-dimensional algebras over an arbitrary field; finite LEFT modules unless indicated

## 1. The exact question in the matched case

Use the actual HI126 pair

    Gamma=eAe,     N=eA,     N*=Hom_Gamma(N,Gamma)=Ae,
    A=End_Gamma(N)^op.

Here Gamma is d-Auslander--Gorenstein, N is a basic self-orthogonal Gorenstein-projective generator, A satisfies the full Auslander condition, and its two finite supports agree with e. Conversely every such pair (Gamma,N) reconstructs this configuration. Thus the full Auslander inequalities of A are already consequences of these generator hypotheses.

The ordinary symmetric induction Y=T(Gamma) tensor_Gamma N has

    Ext_T(Gamma)^n(Y,Y)
      = Ext_Gamma^n(N,N) direct_sum D Tor_n^Gamma(N*,N).

The first summand is zero for n>0. We identify the second summand using the actual complete resolution and actual corner multiplication. The result does not establish its vanishing.

## 2. Complete resolutions identify every positive Tor group

Let X be any finite Gorenstein-projective left Gamma-module, and choose a totally acyclic complex of finite projectives

    ... -> P_1 -> P_0 -> P_(-1) -> P_(-2) -> ...,
    X=coker(P_1 -> P_0)=im(P_0 -> P_(-1)).

Write X*=Hom_Gamma(X,Gamma), a right module. Dual exactness supplies the actual right projective resolution

    ... -> P_(-3)* -> P_(-2)* -> P_(-1)* -> X* -> 0.

Its degree-i term is P_(-i-1)*. For any finite left module Z the projective evaluation isomorphisms give

    P_(-i-1)* tensor_Gamma Z = Hom_Gamma(P_(-i-1),Z).

They commute with the differentials. For n>=1, neither adjacent term is lost in the truncation defining this right resolution. Therefore

    Tor_n^Gamma(X*,Z)
      = H^(-n-1) Hom_Gamma(P_bullet,Z)
      = Tate Ext_Gamma^(-n-1)(X,Z).                       (1)

If Z is also Gorenstein-projective, the stable Frobenius-category description gives

    Tor_n^Gamma(X*,Z)
      = underline Hom_Gamma(X,Omega^(n+1) Z),  n>=1.      (2)

The stable Hom in (2) is modulo maps through finite projectives. This is an actual all-degree identity; it does not identify positive and negative self-Ext. In particular, full positive self-orthogonality of X gives no vanishing directly in the displayed negative degrees.

Degree zero has a different formula. Restricting maps along X->P_(-1) gives the natural exact sequence

    0 -> Tate Ext_Gamma^(-1)(X,Z)
      -> X* tensor_Gamma Z -> Hom_Gamma(X,Z)
      -> underline Hom_Gamma(X,Z) -> 0.                 (3)

The middle map sends h tensor z to the map x |-> h(x)z. Its image is exactly the projective-factor ideal: any map X->Q to a finite projective extends along X->P_(-1), since the cokernel is Gorenstein-projective and hence has zero Ext^1 into Q. Thus (3) does not require an unsupported lifting of a stable map.

The isomorphisms are natural in the first, contravariant variable and in the second, covariant variable. They therefore retain both endomorphism actions. For X=Z=N and A=End_Gamma(N)^op, the left A action is precomposition on N*, and the right A action is postcomposition on N. For a in A corresponding to b in End_Gamma(N), these read

    (a h)(x)=h(b(x)),       x a=b(x).

These are precisely the A--Gamma and Gamma--A actions on Ae and eA.

## 3. The same groups are the actual canonical quotient cohomology

Consider the actual bimodule triangle

    Ae tensor^L_Gamma eA -> A -> R ->,

where the first map is multiplication. In the endomorphism description, its ordinary degree-zero map sends h tensor n to the opposite-ring element represented by x |-> h(x)n. Thus its image is exactly AeA, the endomorphisms factoring through add(Gamma).

The long exact cohomology sequence, together with (1)--(3), gives action-preserving identifications

    H^0 R = A/AeA = End_st-Gamma(N)^op,
    H^(-1) R = Tate Ext_Gamma^(-1)(N,N),
    H^(-n-1) R = Tor_n^Gamma(N*,N)
                = Tate Ext_Gamma^(-n-1)(N,N), n>=1.     (4)

In the last two lines the outside A actions use the precomposition/postcomposition convention just specified. No dg-algebra formality, equivalence of arbitrary quotient hearts, or cohomological truncation preservation is claimed.

Consequently the proposed symmetric closure is exactly

    H^j R=0 for every j<=-2.                             (5)

It is not merely a consequence of vanishing positive cohomology: the positive part of R vanishes from the idempotent construction itself, while the positive self-Ext of N vanishes by hypothesis. These two facts leave the degrees in (5) uncontrolled.

For N=Gamma direct_sum M, all positive Tor contributions involving either projective Gamma summand vanish, so

    Tor_n^Gamma(N*,N)=Tor_n^Gamma(M*,M), n>0.

Thus retaining the actual generator does not conceal an additional positive Tor cancellation involving the regular summand.

## 4. What the full endomorphism Auslander condition does force

For n>0 let Z_n=Tor_n^Gamma(Ae,eA). Exact corner restriction yields

    e Z_n=Tor_n^Gamma(Gamma,eA)=0,
    Z_n e=Tor_n^Gamma(Ae,Gamma)=0.

Hence Z_n is an actual A/AeA-bimodule. Under the matched full Auslander condition, e consists of the finite-grade simple labels on BOTH sides. The already proved exact-grade theorem therefore implies

    Ext_left-A^q(Z_n,A)=0=Ext_right-A^q(Z_n,A)
      for every q>=0.                                   (6)

If Z_n is nonzero, it has infinite projective dimension on both A sides: a nonzero finite-pd module has a nonzero top regular Ext, by a final nonzero term of its minimal projective resolution. Thus no finite-pd consequence of the actual finite core can be inserted into this argument for Z_n.

Equation (6) uses all the endomorphism Auslander hypotheses and preserves the actual outside actions. It places any surviving mixed Tor in the same two-sided regular-orthogonal residual class already occupied by A/AeA; it does not make that class zero. Invoking Strong Nakayama to erase it would add another unresolved classical statement rather than prove the required closure.

The bounded attack therefore identifies an exact obstruction: for this matched configuration, the missing symmetric self-orthogonality is precisely the negative Tate self-Hom of the canonical generator, or equivalently the lower cohomology of its canonical idempotent quotient. Neither the automatic endomorphism Auslander condition nor the same-block complete-resolution property supplies the missing vanishing. No counterexample retaining full positive self-orthogonality is claimed.

## 5. Dependencies and audit scope

Canonical inputs are HI126's forward and converse notes `2026-09-10-154626-canonical-corner-symmetry-and-exact-homological-descent.md` and `2026-09-10-160628-self-orthogonal-generators-reconstruct-the-matched-auslander-stratum.md`, together with the exact-grade/canonical quotient note `2026-09-10-152237-the-finite-homological-core-and-its-two-regular-duals.md`.

The ordinary symmetric induction formula is proved and independently audited in [the cyclic completion note](2026-09-10-170058-cyclic-symmetric-completion-retains-the-mixed-tor.md). Equations (1)--(2) were independently checked by /root/fresh_nakayama_route directly on the same complete-resolution indexing. The lead independently checked the complete-resolution indexing, degree-zero evaluation sequence, both outside actions and the matched grade argument before recording the proof. No new literature assertion, algebra computation or data output is used.

## Canonical implications

Claim 128 identifies the mixed Tor obstruction, in the matched configuration of claim 126, with the lower cohomology of the actual canonical idempotent quotient. Each surviving group is regular-orthogonal on both sides and has infinite projective dimension on both sides. This controls its class but does not establish its vanishing. The full classical goal remains open.
