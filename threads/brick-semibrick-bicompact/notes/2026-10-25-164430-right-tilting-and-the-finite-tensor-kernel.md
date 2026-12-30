# Right tilting and the finite tensor kernel

Date: 2026-10-25T16:44:30+09:00
Agent: OpenAI coding assistant (/root)
Status: proved/agent; not independently audited or owner-checked.

The relative generator of the finite-boundary intersection is a classical
tilting module over its endomorphism algebra. Its tensor functor is fully
faithful on a larger torsion-free class than the original cotilting model.
The torsion class killed by tensor embeds fully faithfully into the finite
outer boundary. These statements do not assert that the generator is
tilting over A, or that U passes to the model algebra.

## 1. Setting and conclusions

Use finite left modules over a finite-dimensional algebra A over any field.
Retain the general construction of the
[cotilting-model note](2026-10-25-143028-cotilting-model-for-the-finite-boundary-intersection.md).
Thus T_0 subset T_1 are functorially finite torsion classes, F_i=T_i^perp,
and

    H=T_1 intersect F_0,
    Gamma=End_A(P)^op,
    F=Hom_A(P,-),                 E=P tensor_Gamma -,
    C=F(H)=Sub_Gamma N.

Here P is the finite Ext-progenerator of H. The class H is extension- and
image-closed. The equivalence F:H -> C is exact and fully faithful, C is
torsion-free and contains all projectives, and pd(P_Gamma)<=1. In
particular every first Gamma-syzygy belongs to C. These are inputs from
the earlier note, not newly audited claims.

Write V=D_k(P), a left Gamma-module, and set

    Y={M : Tor_1^Gamma(P,M)=0},
    X={M : E(M)=0}.

Then:

1. V is a classical cotilting Gamma-module and P_Gamma is a classical
   tilting right module. Moreover

       Y=Sub_Gamma V={}^perp_1 V,       X={}^perp V,

   and (X,Y) is a functorially finite torsion pair.
2. E is exact and fully faithful on Y, with image contained in T_1.
   The original class C is contained in Y. The adjunction unit gives
   the torsion-free quotient of every Gamma-module:

       0 -> Ext_A^1(P,Tor_1^Gamma(P,M)) -> M
         -> F(E(M)) -> 0.                              (1)

   In particular the first term is the X-torsion radical of M, and
   F(E(M)) belongs to Y.
3. Tor_1^Gamma(P,-) is exact and fully faithful on X, with image in
   F_1. Its inverse on that image is Ext_A^1(P,-). The image consists
   exactly of modules K in F_1 admitting an exact sequence

       0 -> K -> Z -> P_0 -> 0                         (2)

   with Z in H and P_0 in add P.

For the canonical cofinite-faithfulness setting of Claim 152, suppose A
has n simple classes and u unfaithful brick classes, with u finite. Then
Gamma has n simple classes, and the following bounds hold:

- X has at most u+n brick classes. Consequently [0,X] in tors Gamma,
  and dually [Y,mod Gamma] in torf Gamma, have at most 2^(u+n) elements.
- Y has at most u+n brick classes outside C. Thus [C,Y] in torf Gamma
  also has at most 2^(u+n) elements.
- If U(A) holds, every semibrick in Y has at most n-1 members. Over C,
  Y is brick-discrete. It is brick-infinite because C is.

These finite intervals do not control torsion classes incomparable with
their endpoints. A brick outside Y need not belong to X: it can have
both a nonzero X-torsion part and a nonzero Y-quotient.

## 2. The unit is always an epimorphism

Choose a projective presentation

    0 -> L -> Q -> M -> 0

over Gamma. Both L and Q belong to C. Let

    K=Tor_1^Gamma(P,M),          J=im(E(L) -> E(Q)).

The resulting sequences over A are

    0 -> K -> E(L) -> J -> 0,
    0 -> J -> E(Q) -> E(M) -> 0.                       (3)

The objects E(L), E(Q), and J belong to H; the last assertion uses image
closure. Also K belongs to F_1. Indeed K is a submodule of E(L), hence
is in F_0, while F(K)=0 because F applied to E(L) -> E(Q) is the
monomorphism L -> Q. The submodule t_1(K) lies in H and also has F=0.
Faithfulness of F on H gives t_1(K)=0.

Because P is Ext-projective in H, applying F to (3) gives

    0 -> L -> F(J) -> Ext_A^1(P,K) -> 0,
    0 -> F(J) -> Q -> F(E(M)) -> 0.

Comparison with the chosen presentation gives (1), with its last map
equal to the adjunction unit eta_M. Thus every eta_M is epic.

Furthermore,

    eta_M is an isomorphism  iff  Tor_1^Gamma(P,M)=0.    (4)

Only the forward implication needs explanation. If eta_M is an
isomorphism, Ext_A^1(P,K)=0, so F(E(L)) -> F(J) is an isomorphism.
Both source objects are in H, and F is fully faithful there. Therefore
E(L) -> J is an isomorphism and K=0.

## 3. The larger cotilting class

The bound pd(P_Gamma)<=1 makes Y closed under submodules and extensions.
It contains every projective. The unit calculation also shows that
R=F E is a reflection onto Y. To see that R(M) belongs to Y, use the
adjunction identity

    epsilon_(E(M)) E(eta_M)=1_(E(M)).

The map E(eta_M) is epic by right exactness and has a left inverse, so
is an isomorphism. The other adjunction identity then makes eta_(R(M))
an isomorphism. Now use (4). The usual adjunction isomorphism and (4)
give the universal property of this reflection.

A reflective submodule- and extension-closed class in a finite-length
module category is the torsion-free half of a torsion pair, and its
reflection is the torsion-free quotient. For clarity, the kernel K' of
M -> R(M) has no maps to an object W in Y: push out along such a map
to get an extension of R(M) by W, which lies in Y; the reflection
property makes the induced map from K' zero. Thus K' belongs to
{}^perp Y.

The kernel of R equals the kernel of E. If F(E(M))=0, the module E(M),
which is generated by P, must be zero. Hence the torsion class is X.
Since

    D_k E(M)=Hom_Gamma(M,V),

we have X={}^perp V. In particular V belongs to X^perp=Y.

For M in Y, the unit identifies M with Hom_A(P,E(M)). An embedding
E(M) -> (D_k A)^a therefore gives

    M -> Hom_A(P,D_k A)^a = V^a.

Conversely, Y contains V and is submodule-closed. This proves
Y=Sub V, and hence functorial finiteness. Duality gives

    id_Gamma V<=1,
    Ext_Gamma^1(M,V)=D_k Tor_1^Gamma(P,M),

so Y={}^perp_1 V and V is Ext-injective in Y.

Here is a direct verification of the remaining cotilting axiom. Every
M in Y has a monic left add V-approximation M -> V_M: include a chosen
embedding into a finite sum of V among the approximation components.
Its cokernel belongs to Y, by the surjectivity of
Hom(V_M,V) -> Hom(M,V) and the displayed Ext criterion. Every
Ext-injective object of Y is therefore a summand of a sum of V.

Take 0 -> L -> Q -> D_k Gamma -> 0 with Q projective, and an admissible
embedding 0 -> L -> V_1 -> L' -> 0 with V_1 in add V and L' in Y.
The pushout gives

    0 -> V_1 -> W -> D_k Gamma -> 0,
    0 -> Q -> W -> L' -> 0.

The second sequence puts W in Y. The first makes W Ext-injective in Y,
so W belongs to add V. This is the classical cotilting resolution of
D_k Gamma. Thus V is cotilting and its dual P_Gamma is tilting.

Finally, eta is an isomorphism on Y, so adjunction makes E fully faithful
there. Tor vanishing makes it exact on short exact sequences in Y. Its
values are quotients of sums of P and therefore lie in T_1. Extension
closure of its image in mod A is not claimed.

## 4. Full faithfulness on the tensor kernel

For M in X, (3) takes the form

    0 -> K_M -> E(L_M) -> E(Q_M) -> 0,                  (5)

where K_M=Tor_1^Gamma(P,M) belongs to F_1, E(L_M) belongs to H, and
E(Q_M) belongs to add P. The connecting map gives a natural isomorphism

    M = Ext_A^1(P,K_M).                                (6)

Tensor's long exact sequence, pd(P_Gamma)<=1, and E(X)=0 show that
Tor_1(P,-) is exact on X.

To prove fullness, let f:K_M -> K_N be an A-map. Push out (5) along f.
Under

    Ext_A^1(E(Q_M),K_N)
       = Hom_Gamma(Q_M,Ext_A^1(P,K_N))
       = Hom_Gamma(Q_M,N),

the resulting extension is represented by a map Q_M -> N. Lift this
map to Q_N, using projectivity of Q_M. The lift corresponds to a map
E(Q_M) -> E(Q_N). Equality of the extension classes supplies a map
E(L_M) -> E(L_N) completing a morphism of (5) with first map f.
Full faithfulness on H turns this into a map of the projective
presentations over Gamma. The induced map M -> N has Tor map f.
Faithfulness follows immediately from the natural isomorphism (6).

Conversely, suppose K in F_1 has (2). Applying F gives

    0 -> F(Z) -> F(P_0) -> Ext_A^1(P,K) -> 0.

Tensoring this projective presentation identifies its cokernel with
zero and its Tor kernel with K. This proves the claimed description
of the essential image and its inverse.

## 5. Consequences of the finite outer boundaries

Now take the canonical T_0=T(D_k A) and T_1={}^perp A under the
cofinite-faithfulness hypotheses. The earlier finite-boundary theorem
gives at most u+n bricks in F_1=F(A). The fully faithful Tor functor
therefore bounds the bricks in X by u+n. Torsion classes are determined
by their bricks, giving the first interval bound.

Let M be a brick in Y outside C. Full faithfulness makes E(M) an A-brick.
It belongs to T_1, but not to F_0: otherwise it would lie in H and its
image F(E(M))=M would belong to C. Thus

    Hom_A(D_k A,E(M)) != 0.

If E(M) is faithful, the earlier separation lemma makes it injective.
There are at most n such classes, and at most u unfaithful brick
classes. Full faithfulness now gives the bound u+n for Y outside C.
Every torsion-free class between C and Y is determined by which of
these finitely many additional bricks it contains, giving the second
interval bound.

Under U(A), an n-element semibrick in Y would be carried by E to the
n ordinary A-simples. This is impossible because E(Y) is contained in
T_1={}^perp A, whereas a simple submodule of A is not. Thus every
semibrick in Y has size at most n-1. The dimension estimate

    dim_k E(M) <= (dim_k P)(dim_k M)

and brick-discreteness of A under U(A) over C show brick-discreteness
inside Y.

This leaves a precise additional obstruction to transferring U to Gamma.
The class X is brick-finite, and Y adds only finitely many bricks to C,
but a Gamma-brick can be a mixed extension

    0 -> X_M -> M -> Y_M -> 0

with both terms nonzero. Neither term has to be a brick, and these
mixed bricks are outside the full-faithfulness assertion for E.
Finiteness of the bricks in X does not bound their multiplicities in
X_M or control those extensions.

## Source and scope

The proof uses the earlier exact model and its right projective-dimension
bound. The classical tilting/cotilting convention agrees with
Adachi--Iyama--Reiten, *Tau-tilting theory*,
[arXiv:1210.1036v4](https://arxiv.org/abs/1210.1036v4),
`source/TAUTILTING5.tex`, lines 355--414. The unit calculation, the
larger class Y, and the fully faithful boundary functor above are
constructing-agent deductions.

The statement concerns P as a right Gamma-module. It is compatible with
the [six-simple example](2026-10-25-154550-rank-preservation-does-not-make-the-generator-tilting.md)
where the same relative generator has infinite projective dimension over
A. The finite tests for pd_A P<=1 remain unresolved in the canonical
case. No conclusion about U(Gamma), the mixed bricks, or the general
finite-size uniqueness conjecture is asserted.

## Canonical implications

Strengthen Claim 152 and the active route with right tilting, the larger
Hom-preserving torsion-free class, and the finite tensor kernel. Keep
the unresolved mixed-extension problem explicit. No new data file or
module computation was used or produced.
