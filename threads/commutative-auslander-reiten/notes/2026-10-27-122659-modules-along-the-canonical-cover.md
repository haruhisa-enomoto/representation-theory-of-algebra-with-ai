# Modules along the tensor--subalgebra--socle-quotient construction

Date: 2026-10-27 12:26:59 JST
Agent: /root/dg_realization, with /root construction and width arguments; promoted by /root

Status: proved/agent deductions from the lead's ring construction and previously recorded source data. Not independently audited or owner-checked. No witness to ARC is produced.

## Ring construction supplied by the lead

Let A be the 30-dimensional graded commutative Gorenstein algebra over F_2, with Hilbert function 1+14t+14t^2+t^3 and socle generator sigma. For nonzero l in (m_A/m_A^2)^*, let d_l:A -> k be the residue-valued derivation induced by l, and choose u_l in A_2 with x u_l=l(x)sigma for x in A_1.

Inside B=A tensor_k k[epsilon]/(epsilon^2), put

C_l={a+epsilon b : b mod m_A=d_l(a)},
c=sigma+epsilon u_l,
R_l=C_l/(c).

The lead's construction proves that R_l is a 58-dimensional commutative Gorenstein algebra, with square-zero kernel D(A/soc A) over A/soc A. The grading deg epsilon=1 gives

H_{R_l}(t)=1+14t+28t^2+14t^3+t^4.

Its radical grading need not be this grading: the lead and the computation agent obtain radical layers (1,15,27,14,1) for l=e_1. The weighted grading above is the one used in the Euler obstruction below.

This note uses the ring construction as an input supplied by `/root`; it does not independently audit it.

## Three actual changed modules

Let X be an A-module annihilated by sigma, and form V=X tensor_k k[epsilon]/(epsilon^2). After restriction to C_l, multiplication by c is

c(x+epsilon y)=epsilon u_l x.

Consequently all three modules

Q_l(X)=coker(c:V -> V),
K_l(X)=ker(c:V -> V),
H_l(X)=ker(c)/im(c)

are R_l-modules. Write n=dim X and r=rank(u_l:X -> X). Their dimensions are 2n-r, 2n-r, and 2n-2r, respectively. There is an exact sequence of R_l-modules

0 -> X/u_lX -> Q_l(X) -> X -> 0.

Here the two end modules are inflated along R_l -> A/soc A; the middle module usually has a nonzero action of the canonical kernel epsilon m_A. In particular these are actual module changes, not another copy of the inflated original X.

For X=U, the original 31-dimensional source module, r<=2 because u_l kills m_A U and dim top U=2. The dimensions of Q_l(U) and K_l(U) are therefore 60, 61, or 62; the middle homology has dimension 58, 60, or 62.

## Exact tensor and Hom descriptions

Put W_l=B/(cB), with its natural left R_l and right A actions. Then

Q_l(X)=W_l tensor_A X.

This follows by associativity of ordinary tensor products: R_l tensor_{C_l} B=B/(cB), and tensoring the quotient with X is exactly the cokernel of c on B tensor_A X.

There is also an ungraded natural isomorphism

K_l(X)=Hom_A(W_l,X).

Indeed B is a Frobenius extension of A, with the A-linear functional selecting the epsilon coefficient. Its pairing gives B tensor_A X=Hom_A(B,X). Under this identification, annihilation by c is equivalent to factoring the A-linear map through B/(cB).

The bimodule W_l is therefore an explicit relative interface for both natural operations. It does not preserve projectivity on the R_l side in general, and boundedness of its derived tensor or Hom functor is an additional substantive condition.

## The missing derived comparison is an explicit length-two Tor condition

As an A-module, cB has basis c and epsilon sigma. For x in A_1,

x c=l(x)epsilon sigma,  x(epsilon sigma)=0.

Therefore, for nonzero l,

cB = T_l := A/(m_A^2+ker l),

the two-dimensional directional quotient of A. There is an exact sequence of A-modules

0 -> T_l -> A^2 -> W_l -> 0.                         (1)

For all i>=2 this gives the exact comparisons

Tor_i^A(W_l,X)=Tor_{i-1}^A(T_l,X),
Ext_A^i(W_l,X)=Ext_A^{i-1}(T_l,X).                   (2)

Here is a useful uniform bound. If beta_i(X) are the minimal Betti numbers of X, then

dim Tor_i^A(T_l,X)>=beta_i(X)-beta_{i-1}(X).          (3)

To prove this, tensor a minimal resolution of X with T_l. Each differential has entries in the one-dimensional radical of T_l, so its rank from T_l^{beta_i} to T_l^{beta_{i-1}} is at most beta_{i-1}; the incoming differential has image dimension at most beta_i. The middle vector space has dimension 2beta_i. Subtracting the two rank bounds proves (3).

Thus eventual Tor vanishing against W_l or T_l forces the Betti numbers of X to be eventually nonincreasing, hence eventually constant or zero. In particular every X with unbounded Betti numbers fails this bounded-derived-tensor requirement.

The original U has exponential Betti growth by the previously recorded proved/agent theorem in `threads/auslander-questions/notes/2026-09-12-074115-betti-growth-excludes-the-commutative-rigid-syzygy-orbit.md`. Equations (2)--(3) therefore show that W_l tensor_A^L U has unbounded homology for every nonzero l. Taking the ordinary cokernel Q_l(U) discards an unavoidable infinite Tor tail; it cannot be justified by a bounded derived base-change comparison.

The analogous derived Hom has an unbounded tail as well. Since A is symmetric, k-duality gives D Ext_A^i(T_l,U)=Tor_i^A(T_l,DU). The dual source has dimension 31 and top dimension 4. Let a_i=beta_i(DU). Its first syzygy has dimension 4*30-31=89, so the general cover inequality gives

a_1>=15*4-31=29,
a_2>=15a_1-89.

For the sharper first bound, the graded source has H_U=2+25t+4t^2 and soc U equal to its last graded piece. Thus the dual is generated in its lowest degree and has first radical layer 25, giving a_1>=14*4-25=31. Therefore a_2>=376 and a_2>=12a_1. The usual cover recurrence a_{i+1}>=15a_i-30a_{i-1} propagates a_{i+1}>=12a_i. Equations (2)--(3) consequently imply that RHom_A(W_l,U) has infinitely many nonzero positive cohomology groups.

### The universal-extension seed has both unbounded tails as well

The lead `/root` supplied the following quantitative tensor-tail argument, using a new native-QPA input supplied by `/root/structural_route`: beta_3(U)=212. This is the actual top dimension of Omega^3 U, not an inference from its lowest Hilbert coefficient. Its certificate is `data/commutative-auslander-reiten/quartic-seed-width.json`, field `results.Omega3_top`, produced by [quartic_seed_width.py](../../../experiments/commutative-auslander-reiten/quartic_seed_width.py).

The universal extension is

0 -> U^d -> N -> Omega^3 U -> 0.

The minimal generator count d is at most dim Ext_A^4(U,U). Since the cosyzygy Sigma U has dimension 4*30-31=89, we have

d<=dim stable-Hom_A(Omega^3 U,Sigma U)
 <=dim Hom_A(Omega^3 U,Sigma U)<=212*89=18868.

The long Tor sequence gives

beta_i(N)>=beta_{i+3}(U)-d beta_{i-1}(U).

For i>=4, the previously proved growth beta_{j+1}(U)>=12 beta_j(U), j>=3, consequently gives

beta_i(N)>=1868 beta_{i-1}(U).                      (4)

Deleting free summands does not change positive Betti numbers, so N_0 has exponential Betti growth. Equation (3) now implies that Tor^A(T_l,N_0), and hence the higher Tor of W_l with N_0, cannot vanish eventually. More precisely, eventual vanishing would force its Betti numbers to be eventually nonincreasing, contradicting (4).

The Hom-tail argument is a separate constructing deduction. Dualize the universal extension:

0 -> Omega^{-3}(DU) -> DN -> (DU)^d -> 0.

For i>=4 its long Tor sequence gives

beta_i(DN)>=d beta_i(DU)-beta_{i-4}(DU).

The exponential lower ratio for DU proved above therefore gives, for i>=5,

beta_i(DN)>=(d*12^4-1) beta_{i-4}(DU).

Again free-summand deletion has no effect on positive Betti numbers. Duality and (2)--(3) show that Ext_A^{>0}(W_l,N_0) cannot vanish eventually.

Thus neither ordinary tensor nor ordinary Hom in this diagram is the truncation of a bounded derived comparison on U or on the new universal-extension seed N_0. This does not by itself exclude the ordinary output modules; it identifies the infinite derived tails that a proposed Ext-transfer proof must handle.

## Uniform graded obstruction for all three outputs from U

The lead `/root` identified the following decisive argument during this construction. Give epsilon degree 1. Then c is homogeneous of degree 3, and

H_V(t)=H_U(t)(1+t)=2+27t+29t^2+4t^3.

Multiplication by c can only map V_0 to V_3 and has rank r. Hence

H_{Q_l(U)}=2+27t+29t^2+(4-r)t^3,
H_{K_l(U)}=(2-r)+27t+29t^2+4t^3,
H_{H_l(U)}=(2-r)+27t+29t^2+(4-r)t^3.

All three nonzero outputs have grading width at most 3, whereas R_l has top graded degree 4.

For completeness, the width consequence of the recorded graded Euler identity is immediate. If a nonzero graded module M supported in degrees [0,w] is positively self-orthogonal over a connected positively graded algebra R of top degree s, then

H_End(M)(t)=t^{s-w} M_rev(t) H_M(t)/R_rev(t),

where the reversed polynomials have nonzero constant terms. The right side has lowest Laurent exponent s-w. Since the identity endomorphism contributes in degree zero, this forces w>=s. The finite-window form of the same identity is proved in `threads/commutative-auslander-reiten/notes/2026-10-27-111719-graded-euler-bounds.md`.

Applying that result here shows that all three constructions from U fail positive self-orthogonality for every nonzero l. A failure already occurs among degrees 1,...,10. If r=2, K_l(U) and H_l(U) begin in degree 1 and have width 2, so their failure occurs among degrees 1,...,8. This conclusion holds even when the middle homology has dimension exactly 58.

The computation agent `/root/canonical_engineering` evaluates the l=e_1 case as a new finite calculation, not an audit of the preceding proof. It reports r=1, dimensions (61,61,60) for (Q,K,H), and first self-Ext dimensions (90,451,486). Their tops are (3,14,14) and all three socles have dimension 4. These numerical results are not needed for the uniform argument. The construction, program, and certificate are in [the finite computation record](../../../results/commutative-auslander-reiten/canonical-cover-modules.md) and retain that computation agent's provenance.

## What a changed input must accomplish

If a graded nonprojective A-module X is supported in [a,b], the three output modules are supported in [a,b+1]. Thus a prospective output must start with an input of grading width at least 3. Replacing a failed output by a syzygy over the self-injective R_l does not repair it: positive self-Ext is invariant under that operation.

At the first possible input width b-a=3, there are precise endpoint tests:

- Q_l(X) has width 4 only if X_{a+3}/u_l X_{a+1} is nonzero; its bottom degree always survives.
- K_l(X) has width 4 only if ker(u_l:X_a -> X_{a+2}) is nonzero; its top degree always survives.
- H_l(X) requires both conditions.

They follow directly from c=epsilon u_l and the two endpoint components of X tensor k[epsilon]/epsilon^2. They are necessary and sufficient for the endpoints of the stated range to survive, not sufficient for any Ext vanishing.

The lead and structural agent further obtain a graded model of the minimal universal extension supported inside [2,5]. Its degree-two component comes only from copies U(-2). The other possible shifted summands in its kernel are U(-3); denote their minimal multiplicities by d_{-2} and d_{-3}. Neither multiplicity is inferred merely from the dimensions of the unquotiented Ext groups: the action of the graded endomorphism radical must be taken into account.

In this model sigma annihilates N: it kills the embedded U(-2) pieces, and multiplication by sigma on degrees at least 3 would land outside degree 5. Thus no free A-summand occurs, so N=N_0. This observation was supplied by `/root` during construction.

One endpoint is now explicit:

dim ker(u_l:(N_0)_2 -> (N_0)_4)
  =d_{-2}(2-rank(u_l:U -> U)).

Therefore, when rank(u_l|U)=2, the kernel and middle outputs lose their lowest possible degree and have width at most 3, so the graded Euler obstruction excludes them. For l=e_1, rank(u_l|U)=1, and this endpoint survives exactly when d_{-2}>0. The highest-degree quotient is a separate map, but its determination is unnecessary for the stronger obstruction below.

Both derived comparison functors have the infinite tails proved above. A further [Hilbert divisibility argument](2026-10-27-122659-universal-seed-output-obstruction.md) excludes all three ordinary outputs of the universal-extension seed as well, uniformly in the remaining multiplicities and matrices. Thus neither varying those matrices nor the direction l repairs this specific construction.
