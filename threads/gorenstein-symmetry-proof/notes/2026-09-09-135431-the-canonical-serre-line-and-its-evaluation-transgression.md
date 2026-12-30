# The canonical Serre line and its evaluation transgression

Date: 2026-09-09T13:54:31+09:00
Agent: /root/gsc_n2, with /root; independently audited by /root/gsc_n2/tau_orbit_transport_audit
Status: proved/agent; independently checked and finalized by /root.
Scope: the actual injective-Schur residual branch over C from
[the full-action factorization theorem](2026-09-09-124101-the-actual-dual-forces-schur-factorization-and-reflexivity.md).
No occurrence of this branch is asserted.

## 1. The Serre line survives restriction

Keep the full action conventions

    alpha:A -> S, X=D(eS), End_S(X)=C,
    I=K*, K=C_chi, E=X tensor_C D I,
    C_A=RHom_left-A(S,A)=nu X[-2].

Here nu=DS tensor_S^L -, and C_A is a left S--right A complex.
For brevity X and I denote also their left A restrictions when
they occur in A-Ext. The actual canonical identifications are

    RHom_A(I,A)=K[0],
    RHom_A(X,A)=K[-2],
    RHom_S(X,I)=C[-2].

Let i:I -> A be the actual ideal inclusion. Its adjoint is the
nonzero morphism

    u:I -> C_A.

In degree zero this is the coinduction unit with values in A,
u(x)(s)=i(sx). Evaluation at 1 recovers i; in particular u is
not the zero morphism.

### The nonzero restriction class

Choose a generator

    xi:X -> I[2]

of Ext_S^2(X,I). The shifted map

    u[2]:I[2] -> C_A[2]=nu X

spans Hom_S(I[2],nu X), which is the Serre dual of
Hom_S(X,I[2]). Both spaces are one-dimensional. The perfect
Serre pairing is given by composition and trace. Consequently

    u[2] xi != 0 in Hom_S(X,nu X)=D End_S(X)=C.       (1)

Derived restriction--coinduction adjunction identifies the target
with Ext_A^2(X,A). Naturality of that adjunction sends the composite
in (1) exactly to

    i_* Res(xi) in Ext_A^2(X,A)=K.

Thus the actual sequence of maps

    Ext_S^2(X,I) --Res--> Ext_A^2(X,I)
                         --i_*--> Ext_A^2(X,A)       (2)

has nonzero composite. Since the outer spaces have dimension one,
restriction is injective and i_* maps the resulting canonical line
isomorphically onto K. No flatness of alpha, surjectivity of alpha,
or arbitrary Ext-restriction injectivity is being assumed.

Equivalently the final map in (2) is onto, and its kernel is
Ext_A^1(X,A/I) by the long exact sequence of 0->I->A->A/I->0.
There is a split vector-space exact sequence

    0 -> Ext_A^1(X,A/I) -> Ext_A^2(X,I)
                            -> K -> 0.              (3)

The section is the line supplied by (2), after choosing its scalar
normalization. This is not asserted to split with any additional
unrecorded bimodule actions.

### The actual degree-two Hochschild comparison

For the actual outer tensor A-bimodule E=X tensor_C D I, the
derived trace identity gives

    HH_n(A,E)=Tor_n^A(D I,X)=D Ext_A^n(X,I).

In particular

    HH_2(A,E) != 0.                                  (4)

Moreover the map HH_2(A,E) -> HH_2(S,E)=C induced by alpha is
dual to restriction in (2). It is therefore onto. This supplies
an actual nonzero comparison in degree two; it does not assert
any general higher Hochschild transfer theorem.

The coefficient map X tensor D(A) -> E induced by D i gives
another useful description. Its source degree-two Hochschild
homology is D Ext_A^2(X,A)=D K, and the induced map

    D K -> HH_2(A,E) -> HH_2(S,E)

has nonzero composite. Thus a one-dimensional canonical source
already detects the surviving class.

The corresponding outer-tensor calculation also makes

    Tor_2^A(E,E) -> Tor_2^S(E,E)=E

onto: the map between middle factors is the dual of restriction
in (2), and the outer factors are X and DI. This statement uses
the actual factorization and the checked Serre line, not a
general descent assertion for Tor.

### Exact scope of the new information

The established canonical Hochschild vanishings are in degrees
zero and one. Equation (4) is therefore compatible with them.
The earlier cyclic trace argument uses derived coefficients
Delta tensor_A^L D(A), whereas E=Delta tensor_A D(A) is its
zeroth homology. Their degree-two Hochschild homology cannot
be identified by omitting the higher source Tor groups and the
possible transgression. In particular the low-degree vanishing
proof does not make (4) a contradiction.

No vanishing of E or Ext_right-A^1(K,A), and no actual nonzero
canonical occurrence, is asserted. This note gives a detected
degree-two class and its exact comparison maps.


## 2. The actual source evaluation decides the transgression

### Source duality and target Ext are different operations

Put T=D(A) and

    Delta=Ext_right-A^2(T,A).

Its LEFT A action is the target action on A; its RIGHT A action is
the source End_right-A(T)=A action by precomposition. The canonical
source ring dual and its next dual are

    N=Hom_right-A(Delta,A)=D E,
    X=Hom_left-A(N,A).

These are not vector-space duals of Delta. In the branch under
consideration,

    X=D(eS) as a left S-module, End_S(X)=C,
    X_right-A=K^d, K=C_chi, d=dim_C X,
    I=K*, N=I tensor_C eS,
    E=X tensor_C D I.

Restrict left S actions along alpha:A -> S throughout. The evaluation

    pi:Delta -> Delta**=X                              (1)

is an actual A-bimodule EPIMORPHISM. Its surjectivity uses the specific
semisimple-image argument in the Schur proof: im(pi)=K^b on the source
side, dualizing identifies N=(K*)^b, and I=K* together with N=I^d
forces b=d. Reflexivity of N alone would not prove (1) onto.

Write

    V=ker pi,
    H=Ext_left-A^2(Delta,A).                           (2)

The Ext in H uses the TARGET LEFT action on Delta. By the canonical
target-grade theorem and id(_A A)=2,

    RHom_left-A(Delta,A)=H[-2].                        (3)

H carries the source-left and target-right A actions after dualizing.
Concretely, put P=Omega_right T, using the actual minimal projective
resolution of T. Then P has projective dimension one, Delta=Tr P
as a target-left module, and the Auslander--Bridger sequence gives

    H=coker[P -> P**]

as a right A-module. The full bimodule action used below is the
one on Ext in (2), rather than an unspecified action on this
underlying cokernel description.
The other actual identity is

    RHom_left-A(X,A)=K[-2],                            (4)

where K here has chi on both bimodule sides: its left action comes
from the scalar source-right action on X, and its right action is
the original canonical target dual identified in claim 99.

Thus the pullback of (1) gives a specific A-bimodule map

    pi*: K=Ext_left-A^2(X,A) -> H.                     (5)

It is either zero or injective, since K has dimension one. Its value
on a generator is central in H, since K has the same character on
both sides. This is the map that decides survival below.

### An intermediate derived coefficient with exactly one total class

Define the coefficient complexes in nonnegative homological degrees:

    Lambda=Delta tensor_A^L T,
    B=X_chi tensor_A^L T
     =X_left tensor_C (K tensor_A^L T).

The subscript chi only emphasizes the actual right action on X.
Evaluation induces

    Lambda -> B -> E.                                 (6)

Both H_0(Lambda) and H_0(B) are E, and the first map induces their
canonical isomorphism. Indeed its vector dual is the isomorphism
Hom_right-A(X,A) -> Hom_right-A(Delta,A). For B, the identification
is K tensor_A T=D I, giving H_0(B)=X tensor D I.

Finite-dimensional tensor-Hom duality and the two-sided bar
adjunction give, for an A-bimodule M,

    D HH_*(A,M tensor_A^L T)=Ext^*_(A^e)(M,A).          (7)

The totalizations used in each fixed degree have finitely many
terms; no interchange of unbounded products is required. Applied
to X_chi=X_left tensor_C K_right, (7) and derived adjunction give

    RHom_(A^e)(X_chi,A)
       =RHom_right-A(K,RHom_left-A(X,A))
       =RHom_right-A(K,K)[-2].                        (8)

Consequently

    HH_2(A,B)=D End_right-A(K)=C,
    HH_0(A,B)=HH_1(A,B)=0.                            (9)

### The B-edge is exactly the previously detected line

Use the equivalent adjunction

    RHom_(A^e)(X_chi,A)
       =RHom_left-A(X,RHom_right-A(K,A)).

Its coefficient edge from degree-zero source dual is induced by

    I=Hom_right-A(K,A) -> RHom_right-A(K,A).

Precomposition along the character quotient A -> K gives a map
RHom_right-A(K,A) -> A. On degree zero its restriction to I is the
actual ideal inclusion i:I -> A. On total degree two in (8), it
is evaluation

    Hom_right-A(K,K) -> K, f |-> f(1),

an isomorphism. Therefore the dual of the coefficient edge

    HH_2(A,B) -> HH_2(A,E)

is exactly the map i_*:Ext_left-A^2(X,I) -> Ext_left-A^2(X,A)=K,
up to the harmless common scalar identification of its one-dimensional
target. Section 1 above proves i_* onto
by the actual Serre pairing. Hence this edge is injective and its
image is precisely the canonical line

    ell=im[D K -> HH_2(A,E)].                         (10)

This identifies a particular line, not just an unspecified nonzero
functional on HH_2(A,E).

### The total comparison is pullback along the actual evaluation

Using (3), the other derived bar adjunction gives

    Ext^2_(A^e)(Delta,A)=HH^0(A,H).

Equivalently, by cyclicity,

    HH_2(A,Lambda)=HH_0(A,D H)=D HH^0(A,H).            (11)

There are no lower target Ext groups to contribute or support
differentials in this degree. The coefficient map Lambda -> B is
dual, in degree two, to pullback

    Ext^2_(A^e)(X_chi,A) -> Ext^2_(A^e)(Delta,A).

The forgetful edge to target-left Ext identifies this map with (5)
on central elements. More explicitly, the one-dimensional source
in (8) is End_right-A(K); forgetting its right-linearity evaluates
at 1 and identifies it with K in (4). Naturality then gives pi*.
Its image lies in HH^0(A,H) by its bimodule linearity.

It follows that HH_2(A,Lambda) -> HH_2(A,B)=C is onto exactly when
pi* is nonzero. When pi* is zero this total comparison is zero.
Combining (6) and the injective edge (10) proves

    im[HH_2(A,Lambda) -> HH_2(A,E)]
      = ell if pi*!=0, and 0 if pi*=0.                (12)

### Exact transgression and grade alternatives

For the source coefficient spectral sequence,

    E^2_(p,q)=HH_p(A,Tor_q^A(Delta,T))
       ==> HH_(p+q)(A,Lambda),

the term (2,0)=HH_2(A,E) has no incoming differential and has only
the possible outgoing differential

    d_2:HH_2(A,E) -> HH_0(A,Tor_1^A(Delta,T)).

Thus its permanent cycles are ker d_2, exactly the edge image in
(12). We obtain the precise dichotomy

    ker d_2=ell if pi*!=0,
    ker d_2=0   if pi*=0.                             (13)

In the first case the canonical Serre line lifts to total Hochschild
homology and every additional degree-two class is transgressive.
In the second case the Serre line itself is killed and d_2 is
injective on all of HH_2(A,E). No source Tor_1 vanishing is used.

Finally apply target-left Hom(-,A) to 0 -> V -> Delta -> X -> 0,
using (3)--(4). Its exact sequence is

    Hom_A(V,A)=0,
    0 -> Ext_A^1(V,A) -> K --pi*--> H
                             -> Ext_A^2(V,A) -> 0.    (14)

Hence survival of the canonical line is equivalent to
Ext_left-A^1(V,A)=0. If the line is killed, this first Ext is
exactly the bimodule K. This uses the concrete SOURCE evaluation
kernel V but TARGET Ext; interchanging those actions would invalidate
the conclusion.

No additional established canonical condition makes the map (5)
nonzero or zero. In particular the target-grade theorem applies
to Delta and X, not automatically to their kernel V in degree one.
Reflexivity of the source dual N controls the source evaluation,
not the target pullback (5). The displayed dichotomy is the stopping
point of this bounded attack. Neither alternative is itself a
contradiction or a resolution of Gorenstein symmetry.

No literature search, algebra computation, or data output was used.

## Canonical implications

This establishes gorenstein-symmetry-proof:100. The degree-two Serre line
survives restriction to A. Its survival in the derived source-coefficient
trace is decided by the explicit target-Ext pullback of the source evaluation.
Neither alternative is forced or contradicts the established canonical
vanishings. The full classical conjecture remains unresolved.
