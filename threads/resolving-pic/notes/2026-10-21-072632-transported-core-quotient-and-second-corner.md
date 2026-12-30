# The transported core modulo its induced part

Date: 2026-10-21T07:26:32+09:00
Agent: /root/tensor_goodness; integrated by /root.
Status: `proved/agent`; not independently audited or owner-checked.

This continues the [Tor-relative transport theorem](2026-10-21-070234-tor-relative-corner-transport-and-defect-preserving-enlargement.md).
The transport theorem and its finite pushout construction are inputs.
The quotient equivalence, killed-simple description of the additional
core summands, and second-corner consequence are constructed here. The
extension description in the final section was suggested by `/root`.
All statements concern finite modules over Artin algebras, without a
split-field assumption.

## 1. Setup and the quotient functor

Let E be an Artin algebra, e an idempotent, and B=eEe. Let (C_B,V_B)
be a complete hereditary cotorsion pair with core add T_B. Assume

    Tor_1^B(Ee,C)=0 for every C in C_B.

Use the previously constructed pair

    R={X in mod E : eX belongs to V_B},
    C_E=perp_1 R,
    W=C_E intersect R.

Write

    L=Ee tensor_B -,
    Bbar=E/EeE,
    Q=Bbar tensor_E -.

Thus QX=X/(EeX), where EeX denotes the trace of the e-supported
projectives. The subcategory K=mod Bbar consists of the E-modules
killed by e. It lies in R. The induced objects L(T_B) belong to W,
and QL=0. The functor L is fully faithful, though generally not exact
on all B-modules.

For a full additive subcategory A_0, the notation [A_0] denotes the
ideal of maps factoring through its objects.

**Theorem.** Restriction of Q induces an additive equivalence

    W/[add L(T_B)]  ~=  proj Bbar.                       (1)

This determines the additional core summands without using the exact
Grothendieck-rank formula.

## 2. Proof of the quotient equivalence

First, QJ is projective over Bbar for every J in W. For X in K,
tensor-Hom adjunction gives

    Hom_Bbar(QJ,X)=Hom_E(J,X).

The right side is exact in X on short exact sequences in K because
Ext_E^1(J,K)=0. Hence Hom_Bbar(QJ,-) is exact and QJ is projective.

The functor Q is dense onto the projectives. For any finite projective
E-module P, the transport construction provides a special R-envelope

    0 -> P -> W_P -> LC -> 0                            (2)

with C in C_B. Since both P and LC belong to C_E, W_P belongs to
W. Recall that (2) is the pushout of

    0 -> L(eP) -> LV -> LC -> 0

along the counit L(eP)->P. Applying the right exact functor Q to its
explicit cokernel description gives QW_P~=QP: both L(eP) and LV
are killed by Q. Every indecomposable projective Bbar-module is QP
for an appropriate indecomposable projective E-module P. Thus Q(W)
contains an additive generator of proj Bbar.

Next Q is full on W. For J' in W, put I'=EeJ'. There is an exact
sequence

    0 -> I' -> J' -> QJ' -> 0.                          (3)

Here eI'=eJ' lies in V_B, so I' belongs to R; QJ' belongs to K and
hence to R. For J in W, applying Hom_E(J,-) to (3) is exact.
Therefore every map

    QJ -> QJ'

lifts, by adjunction and (3), to an E-map J->J'.

It remains to identify the kernel ideal. Suppose a:J->J' is killed
by Q. Then a factors through I'. The counit yields an epimorphism

    L(eJ') -> I'

whose kernel is killed by e and therefore belongs to R. Since J is
left orthogonal to R, the map J->I' lifts to J->L(eJ'). Choose a
finite projective deflation in the exact category V_B,

    0 -> V_0 -> T_0 -> eJ' -> 0,
    T_0 in add T_B,
    V_0 in V_B.

Such a sequence exists by completeness of the original pair. Applying
right exact L gives an epimorphism LT_0->L(eJ'). Its kernel H has
eH~=V_0, because applying exact e recovers the displayed sequence.
Thus H belongs to R. The map J->L(eJ') consequently lifts through
LT_0. We have proved that a factors through an object of add L(T_B).
Conversely every such factorization is killed by Q. Hence

    ker[Hom_E(J,J')->Hom_Bbar(QJ,QJ')]
      =[add L(T_B)](J,J').                              (4)

Fullness, density, and (4) prove (1).

For later use, the kernel objects can also be identified directly.
Suppose J in W satisfies QJ=0. Its counit

    L(eJ) -> J

is then an epimorphism with kernel K_0 killed by e. Since K_0 lies
in R, projectivity of J inside R splits this epimorphism. But

    Hom_E(L(eJ),K_0)=Hom_B(eJ,eK_0)=0,

so the resulting direct summand K_0 must vanish. Thus J~=L(eJ).
We claim eJ is projective in the exact category V_B. Given a
conflation 0->V_1->V_2->V_3->0 in V_B, the epimorphism
LV_2->LV_3 has kernel whose restriction is V_1, hence a kernel in
R. Projectivity of J in R and the adjunction for J=L(eJ) give

    Hom_B(eJ,V_2) -> Hom_B(eJ,V_3)

surjective. Consequently eJ is projective in V_B, so it belongs
to add T_B. This proves

    {J in W : QJ=0}=add L(T_B).                         (5)

## 3. The additional indecomposables are killed-simple precovers

For each simple Bbar-module S, regard S as an E-module in K. Choose
a minimal special C_E-precover

    0 -> R_S -> J_S --p_S--> S -> 0.                    (6)

Both R_S and S belong to R, so J_S belongs to R by extension
closure. Thus J_S lies in W. No nonzero summand of J_S can belong
to add L(T_B): every map from L(T_B) to S is zero by adjunction,
and such a summand would contradict right minimality of p_S.

The induced epimorphism

    QJ_S -> S                                            (7)

has projective source. It is right minimal. To see this, an
endomorphism of QJ_S fixing (7) lifts by fullness of Q on W to an
endomorphism b of J_S. The equality after Q implies p_S b=p_S,
because maps from J_S to S identify with maps from QJ_S to S.
Right minimality of p_S makes b invertible, so its image under Q
is invertible. Hence (7) is the ordinary projective cover of S.

In particular QJ_S is indecomposable. If J_S decomposed nontrivially,
one of its summands would be killed by Q; (5) would place that
summand in add L(T_B), which was excluded by minimality. Thus J_S
is indecomposable.

Every indecomposable of W outside add L(T_B) is isomorphic to exactly
one J_S. Indeed, (1) identifies its image with an indecomposable
projective Bbar-module. To justify lifting this identification back
to W, recall the elementary Krull--Schmidt argument: on an
indecomposable outside add L(T_B), every endomorphism factoring
through add L(T_B) is a nonunit and hence lies in the radical of
its local endomorphism ring. An isomorphism modulo this ideal
therefore lifts to an actual isomorphism between the indecomposables.

We obtain a basic core generator

    T_E = L(T_B^basic) direct-sum (direct-sum_S J_S),       (8)

where S runs over the simple Bbar-modules. The count follows directly:

    |T_E|=|T_B|+s(Bbar).                                 (9)

This recovers the earlier integral-K_0 count by a different construction
and strengthens it to explicit approximation-theoretic labels for all
additional core summands.

## 4. The second endomorphism corner retains the quotient algebra

Let F=End_E(T_E)^op and let f be the idempotent corresponding to
the induced summand L(T_B^basic). Fully faithful induction gives

    fFf ~= End_B(T_B^basic)^op.                          (10)

Equations (1) and (8) give

    F/FfF ~= End_Bbar(QT_E)^op.                          (11)

Since QT_E is a basic projective generator of Bbar, the algebra in
(11) is Morita equivalent to Bbar. Thus counterpart formation on
the transported pair changes the corner from B to its core
endomorphism algebra while preserving the quotient algebra up to
Morita equivalence.

Apply this to the construction from a complete pair (C,V) over A,
with core T, and a finite M in C:

    B=End_A(T)^op,
    E=End_A(T direct-sum M)^op.

The input pair on B is its good counterpart, with core DT. Its
core endomorphism algebra is Morita equivalent to A, by the
established good-bimodule correspondence and the choice of a basic
core. Therefore the second algebra F has

    fFf Morita equivalent to A,
    F/FfF Morita equivalent to
      (End_A(M)/[add T](M,M))^op.                        (12)

The first algebra E has corner B and exactly the same quotient
in (12). This is an ordinary algebra statement, not a claim that
either ordinary quotient is a homological epimorphism or that
either associated derived recollement has finite-dimensional
correction terms.

There is a concrete specialization M=A, which is always allowed
because C is resolving. Put

    I_T=trace_T(A)=sum_{g:T->A} image g.

The trace is a two-sided ideal: it is an A-submodule on the left
and is preserved by every right-multiplication endomorphism of the
left regular module. Under End_A(A)^op=A, maps factoring through
add T identify with I_T. Hence

    E/EeE ~= A/I_T,
    F/FfF Morita equivalent to A/I_T.                   (13)

If r is the number of indecomposable projective A-modules contained
in add T, then s(A/I_T)=s(A)-r. Indeed, a primitive projective is
removed by this ideal exactly when its identity factors through
add T. The new core summands in this case are labeled by precisely
the remaining projective vertices of A.

Formula (13) does not assert that A/I_T has finite global dimension.
Nor does it assert that passage to either quotient preserves the
complete pair. The shared quotient gives no automatic decrease in
its number of simple modules or its homological complexity under
the counterpart step. The unresolved issue is still finding an
extra property of this explicit two-corner construction that forces
counting; the quotient equivalence alone supplies no inequality
between s(A) and |T|.

## 5. A useful description of the transported left class

The following description was suggested by `/root`. For subcategories
A_1,A_2, write A_1*A_2 for the objects X occurring in a short exact
sequence 0->A_1'->X->A_2'->0 with A_i' in A_i. Then

    C_E=add(proj E * L(C_B)).                            (14)

The right side lies in C_E because projectives and L(C_B) do and
C_E is extension- and summand-closed. For the reverse inclusion,
apply the finite Salce construction to X in C_E. It gives

    0 -> R_X -> E_X -> X -> 0,
    0 -> P -> E_X -> LC -> 0,

with R_X in R, P projective, and C in C_B. The first sequence
splits by orthogonality. Hence X is a summand of an object in
proj E * L(C_B), proving (14).

Suppose C_B=add Filt(G) for a finite G. Induction is exact on
conflations in C_B, since their cokernels satisfy the Tor condition.
Thus (14) gives the concrete finite extension generator

    C_E=add Filt(E direct-sum LG).                       (15)

The inclusion from right to left is immediate. For the other
inclusion, first lift a chosen filtration of an object having C
as a summand, then use add closure and (14). If objects of C_B
have filtrations of length at most d by add G, up to taking a
direct summand, the same argument gives length at most d+1 for
C_E using add(E direct-sum LG). This is a finite-module statement;
identifying a separately specified all-module inverse-image class
still requires its own density argument.

## 6. A Tor comparison for the reverse corner

The second corner does not automatically satisfy the hypothesis needed
to repeat the same construction. There is an exact comparison measuring
this issue.

For this section choose T_B itself as a core generator, allowing repeated
summands, and choose a finite core generator W of the transported pair
which has L(T_B) as a specified summand. Put

    F=End_E(W)^op,
    f=the idempotent for L(T_B),
    A'=End_B(T_B)^op=fFf,
    H'=Hom_B(T_B,-).

These possibly nonbasic choices affect none of the conclusions. For
every V in V_B there are natural isomorphisms

    Ff tensor_A' H'(V) ~= Hom_E(W,LV),                    (16)

    Tor_n^A'(Ff,H'(V))
      ~= Hom_E(W,Tor_n^B(Ee,V))       for n>0.            (17)

All the modules Tor_n^B(Ee,V), n>0, are killed by e. In particular
they belong to R, and the right side of (17) vanishes if and only
if the original Tor module vanishes.

**Proof.** Choose a proper resolution of V by the projectives of its
exact category V_B:

    ... -> T_2 -> T_1 -> T_0 -> V -> 0,

where T_j lies in add T_B and every successive kernel lies in V_B.
Applying H' gives a projective A'-resolution of H'(V).

Each T_j also lies in C_B, so Tor_n^B(Ee,T_j)=0 for n>0 by the
original transport hypothesis and dimension shifting. Hence applying
L to this resolution computes Tor^B(Ee,V). This can be seen without
an unbounded comparison assertion: in each sequence

    0 -> K_{j+1} -> T_j -> K_j -> 0,

the long exact Tor sequence identifies the higher Tor groups of K_j
with those of K_{j+1}, shifted by one, and identifies Tor_1(Ee,K_j)
with the kernel of L(K_{j+1})->L(T_j). These are exactly the
successive homologies of the displayed L-complex.

The cycles and boundaries of L(T_*) have e-restrictions equal to
the corresponding cycles and boundaries of T_*, which belong to
V_B. Thus all these cycles and boundaries lie in R. The positive
homology modules have zero e-restriction, so lie in K and hence
in R. The degree-zero homology LV also belongs to R.

The functor Hom_E(W,-) is exact on the inherited exact category R.
Applying it to the short exact sequences through these cycles and
boundaries therefore commutes with their homology. On each T_j,
the usual composition map gives

    Ff tensor_A' H'(T_j) ~= Hom_E(W,LT_j).

Taking homology proves (16) and (17). Finally, W is a projective
generator of the exact category R: every R-object is the target of
a deflation from add W. Thus Hom_E(W,-) detects zero objects in R.

The good counterpart of the pair on B has left class H'(V_B).
Consequently the reverse-corner Tor condition

    Tor_1^A'(Ff,H'(V))=0 for every V in V_B

is equivalent to the additional condition

    Tor_1^B(Ee,V)=0 for every V in V_B.                   (18)

As usual the reverse left class is resolving, so either condition
also gives the corresponding all-positive-degree vanishing in (17).
In fact, under the standing hypothesis, (18) is equivalent to
absolute projectivity of the right B-module Ee. For any finite
B-module X choose a special envelope

    0 -> X -> V -> C -> 0,
    V in V_B,
    C in C_B.

The long exact Tor sequence contains

    Tor_2^B(Ee,C) -> Tor_1^B(Ee,X) -> Tor_1^B(Ee,V).

Both outside groups vanish under (18) and the standing hypothesis.
Thus Tor_1^B(Ee,X)=0 for every finite X. Over an Artin algebra this
makes the finite right module Ee projective. The converse is
immediate. Consequently

    reverse relative Tor transport is available
    <=> Tor_1^B(Ee,V_B)=0
    <=> (Ee)_B is projective
    <=> the original induction L is exact on all modules. (19)

The original theorem only assumed Tor vanishing on C_B; it does
not supply these equivalent additional properties. For the natural
endomorphism enlargement, they are equivalent to projectivity of
Hom_A(M,T) as a right End_A(T)^op-module.

For a concrete failure, let B=k[epsilon]/(epsilon^2), take
(C_B,V_B)=(proj B,mod B), and put

    E=End_B(B direct-sum k)^op

with e the B-summand idempotent. Then

    (Ee)_B ~= B_B direct-sum k_B.

The original hypothesis on C_B holds, but Tor_1^B(Ee,k)~=k is
nonzero. Here the transported pair has R=mod E and core inj E,
so the example satisfies all the hypotheses of (17). It shows
that the second corner can fail the same relative Tor hypothesis
on its relevant counterpart left class, even though both original
counting problems have equality. This is an obstruction to naive
iteration, not to another choice of auxiliary algebra or pair.

## Scope of the advance

The genuine new conclusions are (1), with the explicit summands (6),
the shared quotient in (11)--(13), and the reverse-corner comparison
(17)--(19). They supply a direct core count, identify what counterpart
formation retains, and show that repeating the transport through the
other corner requires absolute exactness of the original induction.
They do not
yet produce a choice of M for which counting follows independently,
prove finite proper resolutions, or establish the universal periodic
lift.

## Canonical implications

Claim 39 gains the additive core quotient, its killed-simple labels,
the corresponding quotient algebra after taking the core endomorphism
algebra, and the direct description of the transported left class.
The return through the second corner satisfies the required relative
Tor condition exactly when the original induction is already exact
on all modules. Thus this return cannot supply the missing exactness
by iterating the weaker transport hypothesis.
