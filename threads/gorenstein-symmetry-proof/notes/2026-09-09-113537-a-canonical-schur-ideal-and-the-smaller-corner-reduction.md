# A canonical Schur ideal and the smaller-corner reduction

Date: 2026-09-09T11:35:37+09:00
Agent: /root, with /root/gsc_n2
Status: proved/agent; source-evaluation, ideal, finite-pd, and triangular-reduction steps independently audited by /root/gsc_n2/tau_orbit_transport_audit
Scope: the actual residual canonical branch over C. No occurrence of a nonzero canonical W is asserted.

## 1. The actual setup

Use the canonical n=2 data and the residual case in
[the canonical bimodule cogeneration theorem](2026-09-09-105935-canonical-bimodule-cogeneration-and-its-internal-limit.md):

    pd(D(A)_A)=id(_A A)=2,
    S=End_A(W)/[injectives], E=Ext_A^1(W,W),
    alpha:A->S, N=D E, X=Hom_left-A(N,A),
    F={}_alpha(D S)_S,
    gl.dim S<=2, F*=Hom_left-A(F,A)=0, W!=0.

The existing full-action evaluation theorem gives

    Ext_left-A^1(F,A)=0,
    Ext_left-A^2(F,A)=X

as left S--right A modules. The left A-module N is torsionless and
semi-Gorenstein-projective, meaning Ext_A^{>0}(N,A)=0. Its right S
action commutes with its left A action. The canonical X is left S--right
A, is torsionless on the right, and E_left belongs to Fac X.

Assume additionally that X is indecomposable injective as a left
S-module and End_S(X)=C. Choose a primitive idempotent e of S with

    X=D(eS).

Then eSe=C and eX=C. The commuting right A-action on X factors
through a character chi:A->C. The right module C_chi is torsionless.
We write Res X for the LEFT A restriction of X along alpha; this
must not be confused with X's right character action.

## 2. Exact original-algebra dual of Res X

The full right S action on F is essential. It gives

    F e=D(e S_alpha)=Res X

as left A-modules. Applying the canonical Ext identity to this
idempotent summand gives

    Ext_A^2(Res X,A)=eX=C_chi,
    Hom_A(Res X,A)=Ext_A^1(Res X,A)=0.

There are no higher groups because id(_A A)=2. Consequently

    RHom_A(Res X,A)=C_chi[-2]                       (1)

as a complex of right A-modules. The shift is cohomological: its
nonzero cohomology lies in degree two. This is stronger than the
earlier grade bound. It uses the actual source-evaluation action and
does not follow from an abstract S-bimodule tensor return.

It follows that

    pd_left-A(Res X)=infinity.                     (2)

Here is the finite-pd guard. If a nonzero finite module M has finite
positive projective dimension d, its last projective differential
P_d->P_(d-1) is injective and

    Ext_A^d(M,A)=coker(P_(d-1)*->P_d*).

The opposite ring dual of this cokernel is the kernel of
P_d**->P_(d-1)**, hence is zero. A minimal finite projective resolution
over a finite-dimensional algebra also makes this top Ext nonzero:
the dual last differential has image in the radical of P_d* and
cannot be onto. Therefore finite pd under id(_A A)=2 is at most two.
For M=Res X, (1) would force d=2 and

    Hom_right-A(C_chi,A)=0,

contradicting torsionlessness of C_chi. No finite injective dimension
of Res X, or finite projective dimension of its S-module restriction,
has been silently transferred to the other algebra.

## 3. A two-sided ideal with one-dimensional ring dual

The summand N e is a torsionless semi-Gorenstein-projective left
A-module, and ordinary adjunction for an idempotent gives

    Hom_A(N e,A)=eX=C_chi.                         (3)

Every component of a torsionless embedding N e->A^r is a scalar
multiple of a fixed nonzero map f:N e->A. Thus f is injective.
Identify its image with I. Then

    I is a nonzero left ideal of A,
    Hom_A(I,A)=C*(inclusion),
    Ext_A^{>0}(I,A)=0,
    End_A(I)=C.                                   (4)

The final assertion follows by composing an endomorphism of I with
its inclusion into A. In fact I is a TWO-SIDED ideal. Equation (3)
retains its right A action, so

    i*a=chi(a)*i  for every i in I and a in A.       (5)

In particular every right multiplication preserves I. Its isomorphism
class as a left module is the actual canonical summand N e; its image
inside A is independent of the nonzero scalar used to choose f.

The quotient A/I is also semi-Gorenstein-projective on the left.
Indeed every map I->A extends to A by a scalar multiple of the
identity. The long exact sequence of 0->I->A->A/I->0, together with
(4), gives

    Ext_A^{>0}(A/I,A)=0,
    (A/I)*=ker chi                                 (6)

as right A-modules. The last equality follows directly from
Hom_A(A,A)=A and (5).

There is a useful elementary dichotomy. If chi(I)!=0, choose u in I
with chi(u)=1. Then u^2=u and I=Au, so I is projective. Conversely,
if I is projective, (4) implies I is indecomposable and isomorphic
to Ap for a primitive p with dim pA=1. The unique embedding into A
then has image Ap, so chi(p)=1 and chi(I)!=0. Thus

    I projective iff chi(I)!=0;
    if I is not projective, then I^2=0.            (7)

In the first case uA=C*u=C_chi is projective on the right, and
`A/I=A(1-u)` is projective on the left. Indeed (5) gives uA=C*u,
and A=Au direct-sum A(1-u) as left modules. These statements do not
identify the separate left restriction of X with the character.

Section 5 reduces the projective alternative to a smaller algebra.
Equation (4) does not assert that I is self-orthogonal: only its Ext
into A is known to vanish.

## 4. The selected injective really occurs inside E

The primitive e chosen from X satisfies eX!=0. By (3), N e!=0,
so eE!=0. Thus the zero-row alternative at THIS e cannot occur.
Since X=D(eS), duality gives a nonzero map E->X. Compose it with
an epimorphism X^r->E supplied by E_left in Fac X. One component
of the resulting nonzero map X^r->X is a nonzero endomorphism of
the Schur module X, hence is invertible. The map E->X splits:

    X is a direct summand of E_left.               (8)

This does not contradict (1); it recovers the target-left grade bound
for X and identifies the actual remaining A-dual more precisely.
The primitive e here belongs to S. It must not be substituted for
the primitive idempotent of A selected by the character chi.

## 5. The projective-ideal branch reduces the original algebra

The projective case can be excluded for a counterexample of minimal
number of simple modules. This conclusion does not claim that the
inclusion I->D(W_e) splits; projectivity of a submodule alone would
not justify that assertion.

Use a for the idempotent of A constructed in Section 3, to distinguish
it from the primitive e of S. Then

    I=Aa, aA=C*a, f=1-a,
    B=fAf, M=fAa,
    A = [ C  0 ; M  B ].                           (10)

Here a is primitive, since aAa=C, and the one-dimensional simple
right projective aA has multiplicity one in the regular module. Thus
the corner B has one fewer simple type. Left A-modules
are triples (V,Y, M tensor_C V->Y). Their old-corner subcategory
consists of (0,Y). Inflation from B is exact and preserves projective
resolutions because Af=(0,B) is projective as a left A-module and
free on the right over B. Consequently, for every finite left B-module Y,

    Ext_A^n((0,Y),Af)=Ext_B^n(Y,B),
    Ext_A^n((0,Y),Aa)=Ext_B^n(Y,M).

Both Af and Aa are summands of the left regular A-module. Thus

    id(_B B)<=2, id(_B M)<=2.                      (11)

Suppose B satisfies Gorenstein symmetry. Since its left self-injective
dimension is finite, its right self-injective dimension is also finite.
Equivalently pd_left-B(DB) is finite. Every finite left B-injective is
a summand of a finite sum of DB. A finite injective coresolution of M,
which exists by (11), therefore implies pd_left-B M<infinity.

The left A-injective corresponding to a is

    D(aA)=(C,0).

The exact sequence

    0 -> (0,M) -> Aa=(C,M) -> (C,0) -> 0

shows that it has finite projective dimension. For any primitive old
idempotent b in B, the other left A-injective fits into

    0 -> (0,D(bB)) -> D(bA) -> (D(bM),0) -> 0.      (12)

The first term has finite A-projective dimension, since D(bB) is
B-injective and pd_B(DB)<infinity. The last term is a finite direct
sum of D(aA), already shown to have finite projective dimension.
Hence every left A-injective has finite projective dimension. In
particular pd_left-A(DA)<infinity, so id(A_A)<infinity.

Contrapositively, if A is a Gorenstein-symmetry counterexample with
id(_A A)<=2 in this projective-ideal branch, then B is a smaller
Gorenstein-symmetry counterexample satisfying (11). The argument is
also valid with any finite bound in place of two.

Therefore a counterexample of minimal number of simple modules among
ALL counterexamples, or among those with finite left self-injective
dimension at most two, cannot lie in this branch. The minimality must
not be restricted to those with dimension exactly two without a
separate justification that the corner cannot have a smaller finite
dimension.

For a minimal counterexample in the allowed at-most-two class, the
injective-Schur residual branch must consequently have a nonprojective
square-zero ideal I, with both I and A/I left semi-Gorenstein-projective
and with the exact dual data (1), (3), and (6). This is a reduction of
the remaining case, not a resolution or an existence assertion.

## Canonical implications

This gives gorenstein-symmetry-proof:99 in the residual canonical
branch of claim 97 when the actual X is injective and Schur. Its
left restriction has infinite projective dimension and a specified
nonzero degree-two ring dual. The canonical summand Ne is a two-sided
Schur ideal I with semi-Gorenstein-projective quotient. A minimal
counterexample in the at-most-two class requires I to be nonprojective
and square-zero. Existence of this canonical configuration and
Gorenstein symmetry remain unresolved.

No algebra computation or data output was used.
