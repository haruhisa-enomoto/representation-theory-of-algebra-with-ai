# Core-summand periodic lifting with bounded homological dimension

Date: 2026-10-21T07:38:30+09:00
Agent: `/root/ar_boundary` and `/root`, as specified below.
Status: `proved/agent`; not independently audited or owner-checked.
Scope: Artin algebras and finite complete hereditary cotorsion pairs.
Sections 5, 9 and 11 also prove all-modules conclusions and finite density.

Provenance: `/root/ar_boundary` constructed the internal core-summand
adjunction and the relative second-kernel obstruction. `/root` proposed
the equivalent two-envelope formulation and the arbitrary-algebra
injective endpoint; their constructing proofs are included here.
The Loewy-filtration construction of the large pair in Section 9 was
proposed by `/root` and developed here by `/root/ar_boundary`.
The finite-projective-dimension extension in Sections 10--11 was
proposed by `/root`; the replacement, tensor-exactness and large-density
arguments are developed here by `/root/ar_boundary`.
The optional detector equality and later-envelope scope in Section 12
were proposed by `/root` and proved here by `/root/ar_boundary`.
The Tor-to-projective-dimension observation was reached independently
by both agents; `/root` supplied the concluding finite core-coresolution
argument. The [periodic finite converse](2026-10-21-063112-periodic-derived-converse-and-simple-envelope-candidate.md),
[relative corner transport](2026-10-21-070234-tor-relative-corner-transport-and-defect-preserving-enlargement.md),
[finite right-class density criterion](2026-10-21-053644-finite-right-class-density-and-periodic-telescope.md),
and [second-syzygy tensor detector](2026-10-21-070745-selfinjective-canonical-endpoint-and-syzygy-tensor-detection.md)
are inputs, not independently audited.

The strongest sufficient condition is the following. Its notation is
introduced in Section 1. Choose a core summand T_e, put
R=End_A(T_e)^op and F=Hom_A(T_e,-), and let d>=0. Assume

    pd_R F(G_V)<=d

for one finite extension-and-summand generator G_V of V. Assume
also that, after finitely many arbitrary core-envelope steps, the
canonical test module M admits d+2 successive core-envelope sequences
whose middle terms lie in add T_e.
Then there is a finite complete hereditary periodic pair with core
the contractible complexes on add T, and PIC holds for the base pair.
More precisely the construction has the large right class

    Rhat_d={X in dw(Ind V):pd_(Gamma_R) F(X)<=d},

where Gamma_R is the Artin algebra of two-periodic R-complexes.
This is a complete hereditary right class, and has an explicit
finite Add-filtration generator of filtration length at most the
Loewy length of the periodic algebra G. In particular its finite
restriction is complete and Rhat_d=Ind(Rhat_d intersect mod G).

Sections 10--11 prove this version when the support block starts at M;
Section 12 allows the finitely many preliminary steps. Sections 2--4 and 9
give its d=0 case in the simpler language of contractible complexes.
Section 8 refutes universal availability of a support for d=0;
the same witness satisfies the stronger theorem with e=1 and d=1.
The strongest theorem's hypotheses remain unproved universally.
The separate Tor criterion in Section 6 lies in the bounded
projective-dimension regime and does not remove that restriction.

## 1. Setup and established inputs

Let A be an Artin algebra, (C,V) a complete hereditary cotorsion pair
in mod A, and C intersect V=add T. Set

    B=End_A(T)^op,        H=Hom_A(T,-):V -> mod B.

The established counterpart theorem says that H is an exact fully
faithful equivalence onto a resolving subcategory Y of mod B. It is
the left class of a complete hereditary pair whose core is add DT,
where D is Matlis duality over the Artin base. The counts are

    s(B)=|T|_A,          |DT|_B=s(A).

Let M be the finite test module of claim 37. Explicitly, for each
simple left A-module S choose

    0 -> S -> V_S -> C_S -> 0,
    0 -> C_S -> T_S -> M_S -> 0,

where V_S is in V, C_S and M_S are in C, and T_S is in add T;
put M=direct-sum_S M_S. The canonical choice takes both envelopes
minimal. None of Sections 2--4 requires their minimality.

Write N=Hom_A(M,T), viewed as a right B-module. Claim 39 supplies
natural isomorphisms and vanishings

    N tensor_B H(V) ~= Hom_A(M,V),
    Tor_i^B(N,H(V))=0          (i>0, V in V).             (1)

For the periodic categories put

    K=K_2(V),       Ac=Ac_2(V),       Dper=K/Ac.

Here Ac consists of acyclic complexes whose cycles are in V. Let
G be the rank-four periodic extension of A, so mod G=C_2(mod A).
Claim 37 associates a coresolving class R_U in mod G to each thick
subcategory U of Dper. It constructs a finite complete hereditary
pair with right class R_U and core the contractible complexes on
add T under the following three hypotheses:

1. U is reflective in Dper;
2. every object of left-perp U has a finite representative on add T
   that is homotopy-orthogonal to Ac in both parities;
3. U is contained in U_M, the kernel of the two cohomology functors
   of Hom_A(M,-).

The proof below verifies these hypotheses using a core summand.

## 2. Two finite conditions on a core summand

Choose a nonzero summand T_e of T, corresponding to e in B, and put

    R=eBe=End_A(T_e)^op,
    F=Hom_A(T_e,-)=eH(-):V -> mod R.

The zero support is also allowed when M=0: take the zero target
category, U=Dper, and left-perp U=0. Claim 37 then applies directly.
In particular this covers the projective endpoint
(C,V)=(proj A,mod A). The nonzero-support notation below only avoids
having to write modules over the zero ring. If M is nonzero, the
cogenerator property of T gives Hom_A(M,T) nonzero, so the inducedness
condition cannot hold with e=0.

Choose a finite extension-and-summand generator G_V for V. Thus
every V-object is a summand of a finite iterated extension of objects
in add G_V. Such a generator is an established consequence of finite
completeness. Assume:

    F(G_V) is projective over R;                         (2)

    Ne tensor_R eB -> N is an isomorphism.               (3)

The map in (3) is multiplication. In terms of A-modules it is the
composition map

    Hom_A(M,T_e) tensor_R Hom_A(T_e,T)
        -> Hom_A(M,T).

The identification eB=Hom_A(T_e,T) respects the indicated R-B
bimodule structure. Condition (3) includes the relations between
factorizations; surjectivity alone is weaker.

Since T_e belongs to C, F is exact on V. Projective R-modules are
closed under summands and extensions, the latter because extensions
between projectives split. Condition (2) therefore gives

    F(V) contained in proj R.                           (4)

In particular (2) is a finite-object test for the full inclusion (4).

## 3. The periodic adjunction constructs a finite complete pair

Apply F termwise to finite periodic complexes on V. If Z belongs
to Ac, its cycle sequences are short exact sequences in V. By
(4), F sends them to split exact sequences of projective R-modules.
Thus FZ is contractible, and F descends to an exact functor

    F:Dper -> K_2(proj R).                              (5)

For a projective left R-module Q, set LQ=T_e tensor_R Q. This lies
in add T_e. The additive equivalence add T_e ~= proj R gives
FLQ~=Q. Applying L termwise defines

    L:K_2(proj R) -> Dper.                              (6)

No flatness assumption on T_e as a right R-module is needed: only
projective R-modules and their split exact structure are used here.

Tensor--Hom adjunction on the terms and on the complexes gives

    Hom_K2(V)(LQ,Z) ~= Hom_K2(proj R)(Q,FZ).             (7)

For Z in Ac the right side vanishes, as it does after either shift.
Consequently localization K->Dper is fully faithful on maps out of
LQ. Formula (7) descends to an adjunction L left-adjoint to F, and
the unit is an isomorphism because FL~=id. In particular L is fully
faithful.

Set U=ker F in Dper. The counit completes to a triangle

    LF(X) -> X -> R_X -> Sigma LF(X).                    (8)

The first map becomes an isomorphism after F, so R_X belongs to U.
Adjunction gives Hom_Dper(LQ,U[j])=0 for every Q and every j.
Applying Hom_Dper(-,U) to (8), with both neighboring shifted terms
zero, shows that X->R_X is a reflection into U. Thus U is reflective.
Moreover

    left-perp U = image L.                              (9)

For the reverse inclusion in (9), if X is left-orthogonal to U,
then (8) puts R_X in both left-perp U and U; hence R_X=0.
Every image object LQ is represented by a finite complex on add T_e,
and its homotopy-orthogonality to Ac was proved in (7). This verifies
the first two conditions from claim 37 without an idempotent-completion
enlargement of K_2(proj R).

Finally (1) and (3) give an isomorphism of periodic complexes

    Hom_A(M,X)
       ~= N tensor_B H(X)
       ~= Ne tensor_R eH(X)
       =  Ne tensor_R F(X).                             (10)

If X represents an object of U, then F(X) is contractible. Tensoring
a contracting homotopy preserves it, so (10) is acyclic. Thus
U is contained in U_M, which verifies the third condition.

**Theorem.** Under (2) and (3), the class

    R_U={X in C_2(V):Hom_A(T_e,X) is contractible}

is the right class of a complete hereditary cotorsion pair in finite
G-modules. Its core is the contractible complexes on add T. Hence it
supplies the finite goodness ascent required for this base pair.
The fixed rank-four ascent/counting implication then gives

    |T|_A=s(A).

The theorem requires no ambient projectivity of T_e, no global
flatness for the corner induction functor, and no bound on the
projective dimensions of the counterpart objects Y. No assertion
that its hypotheses hold for every complete pair is made. Section 9
extends the construction to all modules and proves its finite density.

There is also a precise sufficient condition to identify this
constructed right class with the actual canonical right class.
Suppose Ne has the detector property

    Ne tensor_R Q acyclic => Q contractible
    for every finite Q in C_2(proj R).                  (11)

Then (10) proves U_M=U, and the canonical R_M itself is finite
complete. By claim 40, (11) holds if

    Omega_R^2((R/rad R)_right) belongs to add(Ne)

and the top of this second syzygy is sincere. Here membership in
add(Ne) suffices because acyclicity survives finite sums and summands.

## 4. Inducedness is equivalent to two core-envelope steps

Condition (3) has a finite exact-category formulation.

**Proposition.** For M in C, (3) is equivalent to the existence of
two short exact sequences

    0 -> M -> T_e^0 -> M_1 -> 0,
    0 -> M_1 -> T_e^1 -> M_2 -> 0,                       (12)

where T_e^0,T_e^1 belong to add T_e and M_1,M_2 belong to C.

**Proof from (3).** Take a finite projective presentation of the
right R-module Ne. Tensoring it with eB, and using (3), gives a
presentation of right B-modules

    (eB)^s -> (eB)^r --q--> N -> 0.                     (13)

By additive Yoneda, q is Hom_A(h,T) for a morphism
h:M->T_e^r. This assertion only uses that T_e is a summand of T:
Hom_B(eB,N)=Ne=Hom_A(M,T_e).

Choose any core embedding j:M->T^a. Surjectivity of q makes each
component of j factor through h, so j=g h for some g. Since j is
monic, h is monic. Let M_1 be its ambient cokernel.

Tensor q with H(V) for V in V. Right exactness and (1), including
its natural version for the object T_e^r, show that

    Hom_A(T_e^r,V) -> Hom_A(M,V)

is onto. The long exact Ext sequence and Ext_A^1(T_e^r,V)=0 give
Ext_A^1(M_1,V)=0 for every V in V. Completeness of the base pair
therefore puts M_1 in C.

Applying Hom_A(-,T) now identifies ker q with Hom_A(M_1,T).
Presentation (13) supplies a surjection (eB)^s->Hom_A(M_1,T).
Repeat the preceding monomorphism and evaluation argument for M_1.
This gives the second sequence in (12), with M_2 in C.

**Proof from (12).** Apply Hom_A(-,T) to the two sequences. The
cokernels belong to C and T belongs to V, so the resulting sequences
are exact. Splicing them gives a presentation

    Hom_A(T_e^1,T) -> Hom_A(T_e^0,T) -> N -> 0            (14)

whose first two modules belong to add(eB). Restricting to e is exact
and turns (14) into a projective R-presentation of Ne. Tensor this
presentation with eB. Multiplication is an isomorphism on the first
two modules in add(eB), so right exactness identifies the resulting
cokernel with N. This is precisely (3). QED.

Thus the theorem in Section 3 can be stated using (2) and the two
core-envelope steps (12), with no bimodule condition left implicit.

## 5. The canonical injective endpoint for arbitrary Artin algebras

This application was proposed by `/root`. Take

    (C,V)=(mod A,inj A),       T=DA.

Then B=End_A(DA)^op is naturally isomorphic to A, and
H=Hom_A(DA,-) identifies inj A with proj B. Its extension identifies
arbitrary injectives with arbitrary projectives. Choose e=1.
Conditions (2) and (3) hold automatically, and U=0. Thus this endpoint
always has the successful right class inj G. The following extra
hypothesis identifies the canonical class itself.

Assume every simple right A-module has injective dimension at least
two, allowing infinity. Equivalently, by claim 40,

    top Omega^2((A/rad A)_right) is sincere.             (15)

For the minimal canonical construction, the two envelopes are the
first two injective envelopes of each simple left module. Hence

    0 -> S -> I_S^0 -> I_S^1 -> M_S -> 0.

Matlis duality takes these to minimal right projective sequences.
The natural isomorphism Hom_A(M,DA)~=DM therefore gives

    add N=add Omega^2((A/rad A)_right).                  (16)

The multiplicities in the regular semisimple quotient need not be
one; they do not affect (16). For any finite or arbitrary complex X
of injective A-modules, evaluation gives

    Hom_A(M,X) ~= N tensor_B H(X).                      (17)

For finite terms this follows from (1). For arbitrary terms it
follows by writing injectives over the Artin algebra as sums of
finite indecomposable injectives: M and DA are finite, so Hom from
them commutes with these sums, as does tensor.

The arbitrary-projective version of claim 40, (15), and (16) show
that (17) is acyclic exactly when H(X) is contractible. The additive
equivalence H and its inverse preserve contracting homotopies, so
this is equivalent to X being contractible. Contractible complexes
on injective A-modules are precisely the injective modules over G.
Consequently

    canonical R_M = inj G                 in finite modules,
    canonical R_M = Inj G                 in all modules.              (18)

The large equality is the actual density assertion here. Over an
Artin algebra arbitrary injectives are direct sums of finite
indecomposable injectives, hence filtered unions of finite sums.
Conversely filtered colimits of injectives are injective: finite
modules are finitely presented and their Ext^1 commutes with filtered
colimits, while the Artin version of the ideal criterion detects
injectivity. Thus the large class in (18) is Ind(inj G).

Condition (15) holds for every nonsemisimple local Artin algebra,
by the local corollary of claim 40. This application therefore
includes non-self-injective local algebras. It identifies the
canonical periodic candidate, rather than asserting a new existence
theorem for the base injective endpoint. Semisimple blocks are
excluded by (15); there the canonical M is zero and its test imposes
no condition on the corresponding periodic component.

## 6. Ordinary syzygy containment returns to bounded projective dimension

This observation records a limitation of an ordinary-syzygy route.
Retain (1), and suppose for some d>=0 that

    Omega^d((B/rad B)_right)
        belongs to res_(B^op)(B direct-sum N).          (19)

For the fixed class Y=H(V), the finite right modules L satisfying
Tor_i^B(L,Y)=0 for all i>0 and every Y in Y form a resolving class.
This follows from the long exact Tor sequences for extensions and
kernels of epimorphisms, together with closure under summands.
It contains B and N by (1). Therefore (19) gives

    Tor_n^B(B/rad B,Y)=0        for every n>d, Y in Y.

A minimal projective resolution of a finite left B-module becomes
a complex with zero differentials after tensoring with B/rad B.
The displayed vanishing consequently implies

    pd_B Y <= d              for every Y in Y.           (20)

Here is the resulting direct counting argument. Put U=DT, the
injective core of the exact category Y. In particular pd_B U<=d,
and U is self-orthogonal. Relative Ext in Y agrees with ambient Ext
on its objects: Y is resolving, contains the projectives, and
projective resolutions remain in Y. By (20),

    Ext_Y^{d+1}(X,B)=0             for every X in Y.

Take d successive core embeddings, with B_0=B,

    0 -> B_j -> U_j -> B_(j+1) -> 0,
    U_j in add U, B_j in Y.

Dimension shifting in the second variable gives

    Ext_Y^1(X,B_d)=Ext_Y^{d+1}(X,B)=0.

The shift uses the displayed short exact sequences and the
injectivity of each U_j in Y.
Thus B_d is a relative injective, hence belongs to add U. For d=0
the same statement means B itself is relative injective. We have
constructed a finite add U-coresolution of B. Together with finite
projective dimension and self-orthogonality, this says that U is a
classical tilting B-module. The classical tilting count gives

    |U|_B=s(B),        hence s(A)=|T|_A.

Condition (19) is a finite right-module certificate for the bounded
projective-dimension situation. It does not yield a new unbounded
case. In particular, putting the ordinary second syzygy in add N
would already force the bound pd_B Y<=2 by this argument.

## 7. Why the canonical module is only a relative second kernel

Applying Hom_A(-,T) to the two sequences defining M_S gives

    0 -> N_S -> Hom_A(T_S,T) -> Hom_A(V_S,T)
                -> Hom_A(S,T) -> 0,                    (21)

where N_S=Hom_A(M_S,T). Exactness uses
Ext_A^1(M_S,T)=Ext_A^1(C_S,T)=0.

The module Hom_A(T_S,T) is projective as a right B-module. In
contrast, Hom_A(V_S,T) need not be projective, and Hom_A(S,T) need
not be semisimple over B. Thus (21) does not identify N with the
ordinary second syzygy of the right semisimple B-generator.
The Tor vanishing in (1) controls precisely the counterpart class
Y; it supplies neither of these missing properties. Sections 2--4
give one finite way around this obstruction, but do not prove that
a suitable core summand exists for every pair. In fact the next
section gives a finite-type pair for which no such summand exists.

## 8. A representation-finite pair for which every support fails

This example was constructed by `/root/ar_boundary` as a discriminator
for the criterion above. It does not refute periodic goodness ascent
or PIC. All arguments below are symbolic and valid over any field;
no QPA calculation was used.

Let k be any field, R=k[epsilon]/(epsilon^2), and S=R/(epsilon).
Take the six-dimensional algebra

    A=R tensor_k k(1 -> 2).

Finite left A-modules are morphisms f:X->Y of finite R-modules,
with commutative squares as morphisms. The quiver description has
loops epsilon_1,epsilon_2 at its two vertices and an arrow a:1->2,
with relations epsilon_i^2=0 and a epsilon_1=epsilon_2 a, using
right-to-left path composition. Define

    C={f:X->Y : f is monic},
    V={f:X->Y : X and Y are finite free R-modules}.

Write i:S->R for the socle inclusion, i(1)=epsilon, and put

    P=(R --1--> R),       Q=(0 -> R),
    J=(R -> 0),           E=(R --epsilon--> R),
    Z=(S --i--> R),       B_0=(0 -> S),
    A_0=(S -> 0),         D_S=(S --1--> S).

The projective A-modules are add(P direct-sum Q). We show that
(C,V) is a finite complete hereditary pair with this same core.

### The pair and its finite completeness

R is self-injective, so a component extension of an arbitrary
f:X->Y by an object g:U->W in V splits over R at both vertices.
Its remaining extension datum is a map delta:X->W, modulo maps
of the form g alpha-beta f. If f is monic, injectivity of W makes
every delta extend to Y. Hence Ext_A^1(C,V)=0.

Conversely, testing Ext_A^1(f,Q) gives

    Ext_A^1(f,Q)
       = coker[Hom_R(Y,R) -> Hom_R(X,R)].                (22)

Surjectivity in (22) forces f to be monic: otherwise a nonzero
map ker f->R extends to X, since R is an injective cogenerator,
and cannot factor through f. Thus left-perp_1 V=C.

The two exact vertex-induction functors give

    Ext_A^1(B_0,g)=Ext_R^1(S,W),
    Ext_A^1(D_S,g)=Ext_R^1(S,U).                         (23)

Since B_0,D_S belong to C, (23) forces both U and W to be free
whenever g belongs to C^perp_1. Indeed every finite R-module is a
sum of R and S, and Ext_R^1(S,S)=k. This proves C^perp_1=V.

C is resolving directly: projective representations are monic,
extensions of monomorphisms are monic, and kernels of epimorphisms
between them are monic. Hence the cotorsion pair is hereditary.

Here is a finite special V-preenvelope of any f:X->Y. Choose
embeddings j_X:X->I_X and j_Y:Y->I_Y into finite injective R-modules,
and an embedding h:I_X/j_X(X)->I' into a finite injective R-module.
Extend j_Y f across j_X to g:I_X->I_Y, and let q:I_X->I_X/j_X(X)
be the quotient. Then the commutative square

    (j_X,(j_Y,0)):
    (X --f--> Y) -> (I_X --(g,hq)--> I_Y direct-sum I')

is a monomorphism of representations. Its target lies in V. The
induced arrow in its cokernel is monic, because its I'-component
is h on I_X/j_X(X). Thus the cokernel lies in C. Orthogonality
makes this a special V-preenvelope.

To obtain a special C-precover of a finite A-module L, take a
projective presentation 0->K->P_L->L->0 and push out K->P_L along
the special V-preenvelope 0->K->V_K->C_K->0 just constructed.
The pushout gives 0->V_K->C_L->L->0 and
0->P_L->C_L->C_K->0, so C_L belongs to C. This proves finite
completeness on both sides.

An injection between free R-modules splits, because its domain is
injective. Therefore C intersect V=add(P direct-sum Q). Put

    T=P direct-sum Q=A.

Thus PIC holds here: |T|=s(A)=2.

### Finite representation type

C has precisely five indecomposable objects

    P, Q, Z, B_0, D_S,

and V has precisely four,

    P, Q, J, E.

For C, split off each free summand of the domain of a monomorphism;
its image splits in the codomain by injectivity of R. The remaining
domain is semisimple and lies in the socle of its codomain. Linear
basis changes separate its intersection with epsilon R^a and its
projection to the semisimple summand of the codomain, giving the
five displayed types. For V, the ordinary diagonal form for a
matrix over R has entries 1, epsilon, or 0, giving the four types.

For completeness, A itself is representation-finite: its nine
indecomposables are the above types together with A_0 and

    (R -> S), the quotient map.

One elementary reduction proves this full list. Write an arbitrary
map R^a direct-sum S^b -> R^c direct-sum S^d in block form

    [ A       epsilon B ]
    [ C           D     ],

where B,C,D are matrices over k. A unit entry in A splits off P;
a nonzero entry in D splits off D_S. After removing those summands,
A=epsilon A_1 and D=0. Reduce B to rank normal form. Changes of
source using maps R->S remove the corresponding rows of A_1,
splitting off copies of Z. Reduce C to rank normal form; changes
of target using maps S->R remove the corresponding columns of A_1,
splitting off quotient maps R->S. The remaining A_1 is a matrix
over k, whose rank normal form splits off E. The residual zero
maps are sums of the four stalks. All nine listed objects have
local endomorphism rings and are pairwise nonisomorphic.

### Both simple envelopes and the canonical test module

The two simple A-modules are A_0 and B_0. For A_0 the first
minimal special V-envelope is

    0 -> A_0 -> E -> Z -> 0,                            (24)

where the domain map A_0->E is i and the codomain map is zero.
The quotient arrow is i:S->R. An endomorphism of E consists of
multiplications u,v in R with v epsilon=epsilon u. Thus u and v
have the same residue modulo epsilon. If it fixes A_0, this common
residue is 1, so both are units. This proves minimality of (24).

A minimal core envelope of Z is

    0 -> Z --z--> P direct-sum Q -> Z -> 0,             (25)

with domain map i:S->R and codomain map

    R -> R direct-sum R,       r |-> (r,epsilon r).

The quotient codomain identifies with R by (x,y)|->y-epsilon x;
the induced quotient arrow is -i:S->R, so the quotient is Z.
The sequence is therefore a special core envelope. To see that
it is minimal, write an endomorphism of P direct-sum Q on its
codomain as

    [ u  b ]
    [ 0  v ],

with domain map u. The lower-left entry is zero since Hom_A(P,Q)=0.
Fixing z imposes u+b epsilon=1 and v epsilon=epsilon. Hence u,v
are units, so the endomorphism is invertible. Both core types
really occur in this minimal envelope.

For B_0 both steps of the minimal construction are

    0 -> B_0 -> Q -> B_0 -> 0,                          (26)

using i on the codomain. Minimality follows because a multiplication
fixing epsilon has residue 1. Consequently the canonical test module is

    M=Z direct-sum B_0.                                 (27)

### Failure of every support

Suppose a summand T_e satisfies the inducedness condition (3).
By Section 4, M has a core envelope with target in add T_e.
Restriction to the Z-summand of (27) is a left add T-approximation
of Z. Minimality of (25) implies that its target P direct-sum Q
is a summand of the target of any such approximation. Explicitly,
factor the two approximations through each other; their composite
on P direct-sum Q fixes z and is therefore invertible. Thus both
P and Q must belong to add T_e. Up to additive equivalence, e=1.
The zero support fails too, since M is nonzero.

For e=1, however, F=Hom_A(A,-) is the ordinary identification with
A-modules. It sends J=(R->0), an object of V, to a nonprojective
module. Nonprojectivity is witnessed by the nonsplit sequence

    0 -> Q -> P -> J -> 0.

A section J->P would have zero codomain map, and commutativity
would force its domain map to be zero. Thus F(V) is not contained
in projectives, so condition (2) fails for every finite extension
generator G_V. No support e satisfies the internal criterion.

This refutes universal availability of a support e for the fixed
pair, including when e=0 is permitted. It does not refute the
existence of a different periodic construction, or of a different
base pair with the same core. Here the core is A itself, so the
projective endpoint (proj A,mod A) has the same core and supplies
periodic goodness ascent immediately. Both the original finite
count and the existence of ascent for its core are already true.

## 9. A large pair with an explicit finite filtration generator

This section develops `/root`'s Loewy-filtration extension of the
sufficient criterion. Assume (2) and (3), or equivalently (2) and
the two-envelope condition (12). Let (Ahat,Bhat) be the established
large extension of the base pair, so

    Bhat=Ind V,         Ahat intersect Bhat=Add T.

Here Add allows arbitrary direct sums and their summands. The
construction below gives an actual complete hereditary pair in
all G-modules, with right class

    Rhat={X in dw(Bhat):Hom_A(T_e,X) is contractible}.   (28)

It also gives a finite filtration generator of this right class,
and therefore establishes Rhat=Ind(Rhat intersect mod G).

### The exact functor on the large base class

The module T_e is finite, so F=Hom_A(T_e,-) commutes with filtered
colimits. By (4), it sends Bhat=Ind V to filtered colimits of finite
projective R-modules. These are flat, hence projective over the
Artin algebra R. Moreover F is exact on Bhat, because
Ext_A^1(T_e,Bhat)=0. Consequently

    F:Bhat -> Proj R

is exact. The tensor functor L=T_e tensor_R - is defined on all
projective R-modules, takes values in Add T_e, and still satisfies
FL~=id there. Tensor--Hom adjunction applies to arbitrary periodic
complexes with these terms. Formula (1) also extends to Bhat:
Hom from the finite modules M and T, and tensor with N, commute
with filtered colimits. Thus (10) holds for degreewise-Bhat complexes.

The class Rhat is closed under arbitrary sums and summands and is
rotation-stable. It is coresolving. To verify extension and cokernel
closure, apply F to the corresponding short exact sequence of
degreewise-Bhat complexes. The resulting sequence has projective
components and splits in each degree. Contractible complexes are
both projective and injective for this degreewise split exact
structure, so extensions of contractibles and cokernels of
monomorphisms between contractibles remain contractible. Rhat
contains the injective G-modules, since these are contractible
complexes on injective A-modules. It also contains Psi(Bhat): the
exact cycle sequences of such a complex become split exact
sequences of projectives under F.

Put Lhat=left-perp_1 Rhat. Since Rhat is coresolving, dimension
shifting through ambient injective modules gives

    Ext_G^n(Lhat,Rhat)=0          for every n>0.         (29)

Thus Lhat is resolving and extension-closed.

### Finite envelopes that work against the entire large class

For each simple A-module S, take the finite complexes of claim 37,

    B_S=(V_S -> T_S),       Q_S=(C_S -> T_S),

with the displayed arrows in degrees zero to one. They fit into

    0 -> S_0(S) -> B_S -> Q_S -> 0.                    (30)

Apply the finite counit to B_S and set

    R_S=Cone(LF(B_S) -> B_S),
    N_S=Sigma LF(B_S).

There is a componentwise split sequence

    0 -> B_S -> R_S -> N_S -> 0.                       (31)

All three terms are finite. The map becomes an isomorphism under
F, so R_S belongs to Rhat. Also N_S has terms in add T_e.

For any X in Rhat, the componentwise split extension formula from
claim 37 and the periodic tensor--Hom adjunction give

    Ext_G^n(N_S,X)
       = Hom_K2(N_S,Sigma^n X)=0           (n>0).       (32)

Indeed these Hom groups identify, after the harmless shift of
N_S, with Hom groups from F(B_S) to the contractible complex F(X).
For Q_S, the same extension formula and the two-envelope identity
of claim 37 identify the vanishing of these groups with the two
cohomology groups of Hom_A(M_S,X). The latter complex is acyclic
by (10), because F(X) is contractible. Therefore

    Ext_G^{>0}(Q_S,Rhat)=0.                             (33)

Compose S_0(S)->B_S with (31), and call its cokernel E_S. Equations
(30)--(31) give

    0 -> Q_S -> E_S -> N_S -> 0.

By (32)--(33), E_S belongs to Lhat and is orthogonal to Rhat in
every positive degree. We have a finite special preenvelope

    0 -> S_0(S) -> R_S -> E_S -> 0.                    (34)

Rotate to obtain the same for S_1(S). These are all the simple
G-modules. Let R_* be the finite direct sum of the middle terms
in (34) and their rotations, and E_* the corresponding sum of
cokernels.

### Arbitrary modules and the uniform filtration bound

Let ell be the Loewy length of G. Every G-module has a filtration
of length at most ell with semisimple layers, each an arbitrary
direct sum of the finitely many simple G-modules. Taking direct
sums of (34) constructs special preenvelopes of all these layers;
their middle terms belong to Add R_*, and their cokernels belong
to Add E_*. The cokernels remain orthogonal in all positive
degrees, because Ext from a direct sum is the product of the
corresponding Ext groups.

The hereditary horseshoe works in arbitrary modules just as for
finite ones. For clarity, if 0->X_1->X->X_2->0 is given together
with 0->X_j->R_j->L_j->0, push out along X_1->R_1. The resulting
extension 0->R_1->P->X_2->0 lifts to an extension of R_2 by R_1,
because Ext_G^2(L_2,R_1)=0 by (29). Its middle term R_X contains
X, with cokernel L_X fitting into 0->L_1->L_X->L_2->0.

Induction through the Loewy filtration gives, for every module X,

    0 -> X -> R_X -> L_X -> 0,                          (35)

where R_X is an extension of at most ell objects in Add R_*,
and L_X an extension of at most ell objects in Add E_*.
In particular R_X belongs to Rhat and L_X belongs to Lhat.
As usual, (35) identifies Rhat with Lhat^perp_1 by splitting
the special sequence for any object of that orthogonal. Pushing
out projective presentations along (35) gives special Lhat-precovers.
Thus (Lhat,Rhat) is a complete hereditary pair in all G-modules.

If X is already in Rhat, sequence (35) splits. Conversely Rhat
is closed under sums, summands and extensions. Hence

    Rhat = summand-closure Filt_ell(Add R_*).            (36)

This is an explicit finite Add-filtration generator with a uniform
bound, not a claim that any periodic homotopy category has a finite
classical or strong generator.

For the core, disk tests against Bhat put every component of an
object of Lhat intersect Rhat in Ahat intersect Bhat=Add T.
Rotation-stable orthogonality then makes the identity of such a
complex null-homotopic: Ext_G^1(X,Sigma^(-1)X) identifies with
Hom_K2(X,X). Thus the core consists exactly of contractible
complexes on Add T; the converse follows from disk adjunction.

Finally claim 35 applies to the complete large pair and (36). It
gives the actual density equality

    Rhat=Ind(Rhat intersect mod G)=Ind R_U.              (37)

The finite intersection is R_U because Bhat intersect mod A=V.
Its core is the contractible complexes on add T, as already
constructed in Section 3. This proves the large-density extension
of that theorem.

If the detector condition (11) holds also for arbitrary projective
periodic R-complexes, (10) identifies Rhat with the large canonical
candidate R_can. The sincere-top second-syzygy hypothesis of claim
40 has precisely this arbitrary-projective scope. A merely finite
detector condition is not asserted to extend automatically.

All these are consequences of the sufficient hypotheses (2)--(3).
Section 8 shows that no support satisfies them for some finite-type
pairs, even though ascent and PIC already hold for their core.

## 10. The stronger finite-projective-dimension theorem

This extension was proposed by `/root`. Fix d>=0. In place of (2),
assume

    pd_R F(G_V)<=d.                                    (38)

Projective-dimension bounds are preserved under extensions and
summands, so (38) implies pd_R F(V)<=d for all V in V. In place
of the two steps (12), assume d+2 successive sequences

    0 -> M_j -> T_e^j -> M_(j+1) -> 0,
    M_0=M, M_j in C, T_e^j in add T_e,
    0<=j<=d+1.                                        (39)

The first two imply (3) by Section 4. We prove that these
hypotheses suffice for finite periodic completeness.

### Periodic replacement over an arbitrary Artin algebra R

Let Pfd R denote the exact category of finite R-modules of finite
projective dimension, and let Gamma_R be the Artin algebra with
mod Gamma_R=C_2(mod R). The inclusion induces an equivalence

    K_2(proj R) ~= D_2(Pfd R).                          (40)

The acyclic subcategory on the right consists of acyclic periodic
complexes whose cycles have finite projective dimension. It is
closed under cones, shifts and summands, and therefore is thick.
Ordinary acyclicity alone is not its defining condition.

Here are the requisite elementary facts and the proof of (40).
For finite or arbitrary modules one has

    pd_(Gamma_R) Z < infinity
      iff Z is acyclic and its two cycles have finite pd_R.        (41)

In that event pd_(Gamma_R) Z is the maximum of the projective
dimensions of its cycles. One direction follows by applying the
cycle functors to a finite Gamma_R-projective resolution: projective
Gamma_R-modules are disks on projective R-modules, and short exact
sequences of acyclic complexes are exact on cycles. For the reverse
direction, take projective epimorphisms onto the two cycles and lift
them across the two maps onto cycles. The resulting map from a sum
of projective disks onto Z is onto both terms and both cycles. Its
kernel is acyclic and its cycles are syzygies of the original cycles.
Induction on their finite projective dimensions proves the bound.
The zero-dimensional case says precisely that acyclic complexes
with projective cycles are contractible projective Gamma_R-modules.

Every periodic complex Q with projective R-terms is Gorenstein
projective over Gamma_R. Indeed the degreewise split disk sequences

    0 -> Sigma^(-1)Q -> D(Q) -> Q -> 0

and their shifts splice into a bi-infinite exact sequence of
Gamma_R-projectives. Applying Hom into any projective disk leaves
it exact, by disk adjunction and the split component sequences.
Thus this is a totally acyclic projective resolution. In particular

    Ext_(Gamma_R)^{>0}(Q,Z)=0
    if pd_(Gamma_R) Z < infinity.                      (42)

Since the terms of Q are projective over R, all component
extensions of Q by an arbitrary periodic complex split. Hence
the componentwise extension formula and (42) give

    Hom_K2(Q,Z[j])=0

for all j whenever Z is acyclic with finite-pd cycles. Localization
is therefore fully faithful on maps out of Q. This proves full
faithfulness in (40).

For essential surjectivity, let X have termwise projective
dimension at most n. Take n successive projective covers in mod
Gamma_R. Their middle terms are sums of projective disks, and the
last kernel Q has projective R-terms. All earlier kernels have
finite-pd R-terms. The short exact sequences give triangles in
D_2(Pfd R); the disk middle terms are zero already in homotopy.
It follows that X is isomorphic there to Sigma^n Q. Full
faithfulness on maps out of projective-term complexes makes this
isomorphism representable by an actual chain map

    q:Q_X -> X,

where Q_X has finite projective R-terms. Its cone is acyclic with
finite-pd cycles. This proves (40), including the chain-map form
needed below. It does not assert that acyclic complexes of
projective R-modules are contractible.

We also need a bound within (41). If a periodic complex Z has
termwise pd_R<=d and is acyclic with finite-pd cycles, then

    pd_R Z_i(Z)<=d,       pd_(Gamma_R) Z<=d.             (43)

For n>d the cycle sequences identify
Ext_R^n(Z_i(Z),W) with Ext_R^(n+1)(Z_(i+1)(Z),W).
Iterate until the latter group vanishes by finite projective
dimension. Thus Ext_R^(d+1)(Z_i(Z),W)=0 for every W, proving
the first bound; (41) gives the second. This argument also applies
to arbitrary modules with finite projective dimensions.

### The required relative Tor vanishing

Put K=Ne=Hom_A(M,T_e), a right R-module. Apply Hom_A(-,T_e)
to (39). The resulting exact sequences splice into the beginning
of a projective resolution of K with terms

    P_j=Hom_A(T_e^j,T_e),      0<=j<=d+1.               (44)

For every V in V, tensoring P_j with F(V) identifies it naturally
with Hom_A(T_e^j,V). The original sequences (39) remain exact
under Hom_A(-,V), since all M_j belong to C. Hence the tensor
complex of (44) is exact in degrees 1 through d. These degrees
have both neighboring projective terms available, including
P_(d+1) to compute Tor_d. It follows that

    Tor_j^R(K,F(V))=0           for 1<=j<=d.

All higher groups vanish because pd_R F(V)<=d. Therefore

    Tor_j^R(K,F(V))=0           for all j>0.             (45)

For d=0 this is automatic; the two steps in (39) are still needed
to establish inducedness (3). The latter and (1) give the same
evaluation isomorphism (10).

Let Z be an acyclic periodic complex whose terms satisfy the
Tor vanishing in (45) and whose cycles have finite projective
dimension. The cycle sequences give, for j>=1,

    Tor_j^R(K,Z_i(Z)) ~= Tor_(j+1)^R(K,Z_(i+1)(Z)).

Iterating kills these groups by finite projective dimension of
the cycles. Tensoring each cycle sequence with K is consequently
exact. Thus

    K tensor_R Z is acyclic.                            (46)

This uses finite projective dimension of the cycles, not merely
the bound on the terms.

### The adjunction and the finite periodic pair

The exact functor F on V sends its objects into Pfd R and its
acyclic periodic complexes to acyclic complexes with finite-pd
cycles. It therefore induces, using (40),

    Fbar:Dper -> K_2(proj R).

Keep L=T_e tensor_R - on periodic projective R-complexes. For
Q in K_2(proj R) and Z in Ac_2(V), Hom_K(LQ,Z[j]) identifies
with Hom_K(Q,FZ[j]), which vanishes by (41)--(42). Localization
is fully faithful on maps out of LQ. Combined with (40), the
termwise adjunction therefore descends to L left-adjoint to Fbar,
and Fbar L~=id. In particular L is fully faithful.

Set U_d=ker Fbar. The counit triangle supplies a reflection into
U_d exactly as in (8), and left-perp U_d=image L. Its objects
have finite representatives on add T_e, homotopy-orthogonal to
Ac_2(V). An object X lies in U_d precisely when F(X) is acyclic
with finite-pd cycles, equivalently, by (38) and (43), when

    pd_(Gamma_R) F(X)<=d.                               (47)

Its terms satisfy (45), so (46) and the evaluation (10) show
that Hom_A(M,X) is acyclic. Thus U_d is contained in U_M.
All hypotheses of claim 37 are satisfied. We have proved:

**Finite-pd core-summand theorem.** Conditions (38)--(39) construct
a finite complete hereditary periodic pair with right class

    R_d={X in C_2(V):pd_(Gamma_R) F(X)<=d}

and core the contractible complexes on add T. Consequently
|T|_A=s(A). For d=0 this is exactly the theorem of Section 3.

The witness in Section 8 satisfies this stronger theorem with
e=1 and d=1. Indeed every object (X->Y) of its V has X,Y free
over the dual numbers and has a projective A-resolution

    0 -> (0->X) -> (X->X) direct-sum (0->Y)
                   -> (X->Y) -> 0.

Thus pd_A V<=1. Sequences (25)--(26) repeat indefinitely for
M=Z direct-sum B_0, so the three required core-envelope steps
exist. The d=0 failure does not obstruct this extension.

## 11. Large density for the finite-pd extension

The construction in Section 9 extends to (38)--(39). We give the
changes explicitly, retaining its finite Loewy horseshoe.
For Bhat=Ind V, filtered colimits and (38) imply that every
F(Bhat)-object has flat dimension at most d over R. Over the
Artin algebra R a flat module is projective; applying this to
the d-th syzygy gives

    pd_R F(Bhat)<=d.                                   (48)

The functor F is exact on Bhat, as before. Formula (45) and
evaluation (10) extend to Bhat by filtered colimits.

Define

    Rhat_d={X in dw(Bhat):pd_(Gamma_R) F(X)<=d}.          (49)

By (41), this equivalently requires F(X) to be acyclic with
cycle projective dimensions at most d. The class is closed
under sums and summands and is rotation-stable. It contains
Psi(Bhat) and all injective G-modules. It is coresolving:
finite-pd Gamma_R-modules are closed under extensions and
cokernels of monomorphisms; the resulting F-complex still has
termwise pd_R<=d by (48), so (43) restores the bound d.
Put Lhat_d=left-perp_1 Rhat_d. Coresolvingness gives all positive
Ext orthogonality, as in (29).

For the finite complex B_S from (30), choose the replacement

    q_S:Q'_S -> F(B_S)

of Section 10, with Q'_S a finite projective-term R-complex and
cone acyclic with finite-pd cycles. By termwise adjunction it is
the image of a chain map

    f_S:LQ'_S -> B_S.

Set R_S=Cone(f_S) and N_S=Sigma LQ'_S. The finite complex R_S
has terms in V. Its F-image is isomorphic to Cone(q_S), so
(43) puts R_S in Rhat_d. Moreover, for arbitrary X in Rhat_d,
the Gorenstein-projectivity of Q'_S and the finite projective
dimension of F(X) give

    Hom_K(LQ'_S,X[j]) ~= Hom_K(Q'_S,F(X)[j])=0.

Thus N_S is orthogonal to Rhat_d in every positive Ext degree.
The complex Q_S in (30) is also so orthogonal: its test is
Hom_A(M_S,X), which is acyclic by (46), evaluation (10), and
the extended Tor vanishing. Therefore the finite cokernel E_S
of S_0(S)->B_S->R_S satisfies

    0 -> Q_S -> E_S -> N_S -> 0,
    Ext_G^{>0}(E_S,Rhat_d)=0.

Rotate these finite envelopes and form their finite sums R_*
and E_*. Exactly the arbitrary-sum and Loewy-filtration horseshoe
of Section 9 constructs all special preenvelopes and precovers.
It yields a complete hereditary pair (Lhat_d,Rhat_d) and

    Rhat_d=summand-closure Filt_ell(Add R_*),
    ell=Loewy length of G.                             (50)

The disk and rotation argument again identifies its core with
the contractible complexes on Add T. Claim 35 then gives

    Rhat_d=Ind(Rhat_d intersect mod G)=Ind R_d.          (51)

This is the asserted large-density form of the finite-pd
core-summand theorem. It uses finite projective replacements
only for the finitely many B_S; it asserts neither that arbitrary
periodic objects have finite core representatives nor that
K_2(Proj R) is strongly generated.

## 12. Detector equality and a block after finitely many envelope steps

### Equality with the finite canonical candidate

Assume (38)--(39), and put K=Ne. Suppose K detects contractibility
of finite periodic projective R-complexes as in (11). Then

    U_M=U_d,           R_M=R_d.                         (52)

Only U_M contained in U_d needs proof. Let X represent an object
of U_M, and choose a finite projective-term replacement
q:Q->F(X) as in Section 10. Its cone Z is acyclic with finite-pd
cycles. Its terms are direct sums of projectives and terms of
F(X), so their positive Tor with K vanishes by (45).
Consequently (46) makes K tensor_R Z acyclic. Thus K tensor_R q
is a quasi-isomorphism. By evaluation (10), K tensor_R F(X) is
acyclic, so K tensor_R Q is acyclic. The detector hypothesis
makes Q contractible, whence F(X)=0 in D_2(Pfd R). This puts
X in U_d and proves (52).

For example, claim 40 supplies this detector when the second
right syzygy of R/rad R has sincere top and belongs to add K.
The equality asserted in (52) is the finite equality. Independently,
the canonical large right class of claim 37 is colimit-closed and
complete. By its finite-completeness/density equivalence, (52)
also identifies that canonical large class with Ind R_d, hence
with Rhat_d from (51). No separate arbitrary replacement argument
is needed for this consequence.

### Starting the support block later

The criterion need not use the first core-envelope steps of M.
For a fixed r>=0, take any r further core-envelope sequences of
each M_S, writing M_S^(0)=M_S and

    0 -> M_S^(j) -> T_(j+1,S) -> M_S^(j+1) -> 0,
    0<=j<r,       T_(j+1,S) in add T.

Put M^(r)=direct-sum_S M_S^(r), and write T_(0,S)=T_S for
the original second envelope term. Replace the two finite folded
complexes from (30) by the folds of

    B_S^(r)=(V_S -> T_(0,S) -> ... -> T_(r,S)),
    Q_S^(r)=(C_S -> T_(0,S) -> ... -> T_(r,S)).

Their consecutive maps are the quotient maps followed by the
next core embeddings. They compose to zero, and there remains
a short exact sequence of finite periodic modules

    0 -> S_0(S) -> B_S^(r) -> Q_S^(r) -> 0.             (53)

The terms of B_S^(r) lie in V and those of Q_S^(r) in C.
For a degreewise-Bhat complex Y, applying Hom_A(-,Y_i) to each
of the finitely many envelope sequences is exact, since its
cokernel lies in C. Splicing these exact sequences shows that
the total Hom complex from Q_S^(r) has the same two cohomology
groups, up to a parity shift, as Hom_A(M_S^(r),Y). Equivalently,
one successively replaces each short exact core sequence in the
bounded source by its cokernel; exactness in every target degree
preserves total Hom cohomology, and only finitely many replacements
are involved.

Thus the simple-envelope argument, all-positive Ext vanishing,
and finite or large Loewy horseshoe apply verbatim with (53) and
M^(r). We obtain the following broader sufficient condition:

    pd_R F(G_V)<=d,
    M^(r) admits d+2 successive core-envelope steps
    through add T_e.                                   (54)

Condition (54) gives the same finite periodic goodness ascent,
PIC for the base pair, and actual large density established in
Sections 10--11. The first r envelope terms may use the entire
core; only the subsequent block of d+2 terms must use T_e.
The zero-support convention applies if M^(r)=0.

For r>0 the auxiliary test is M^(r), so this conclusion does not
by itself identify the original minimal canonical candidate.
It constructs a successful periodic class. No existence theorem
for such a support, bound d, and starting position r for every
base pair is claimed.


## Canonical implications

Claim 41 records the sufficient condition using bounded projective
dimension after restriction to a core summand and a finite block of
core envelopes through that summand. It gives finite periodic ascent,
PIC for the original pair, and an actual large right class with finite
right-class density. No universal existence of the required summand,
bound, and block is established. The representation-finite witness
rules out universal availability of the projective version, but satisfies
the finite-projective-dimension version with bound one.

Claim 37's canonical endpoint extends to (mod A,inj A) whenever every
simple right A-module has injective dimension at least two. The actual
large canonical class is then Inj G=Ind(inj G). In particular this covers
all nonsemisimple local Artin algebras without assuming self-injectivity.
