# Hereditary canonical endomorphisms force a rigid canonical summand

Date: 2026-09-09T09:12:40+09:00
Agent: /root/gsc_n2 and /root/gsc_n2/tau_orbit_transport_audit; independently checked and finalized by /root
Status: proved/agent; independently audited.
Origination: /root originated the full canonical evaluation package;
the actual left action on its cokernel and its first Ext vanishing
were derived by /root/gsc_n2/tau_orbit_transport_audit;
/root/gsc_n2 proposed the hereditary coinduction and summand extraction;
all load-bearing steps were independently checked here.

## 1. Statement and canonical inputs

Let A be a finite-dimensional algebra over an arbitrary field k,
let T=D A be a right A-module, and suppose pd(T)=2. Use the
canonical right injective coresolution and minimal approximation

    0 -> A -> I0 -> I1 -> Z2 -> 0,
    0 -> W -> T0 -> Z2 -> 0,

where T0->Z2 is a minimal right add(T)-approximation. Put

    B=T^{perp>0},
    S=End_A(W)/[injective factorizations],
    E=Ext_A^1(W,W).

If W is nonzero and S is hereditary, then W has a noninjective
indecomposable direct summand W_i such that

    pd(W_i)<=2,    W_i belongs to B,
    Ext_A^n(W,W_i)=0 for every n>0.                    (1)

In particular W_i is self-orthogonal. The assertion needs neither
surjectivity of the canonical map alpha:A->S nor a splitness or
algebraic-closure assumption on the field.

We use the following established canonical facts, recording the
ones whose exact conventions matter. The action and grade facts
are in the canonical note
[canonical action and grade proof](2026-09-09-045428-canonical-ext-actions-diagonal-corners-and-target-grade.md).
The full evaluation sequence is proved in
[the finite-complex evaluation proof](2026-09-09-084719-the-full-canonical-evaluation-cokernel.md).

The kernel W has no injective direct summand, pd(W)<=2, and W
belongs to B. For every Y in B,

    Ext_A^{n}(W,Y)=0 for n>=2.                        (2)

Indeed, the two cosyzygy sequences and the approximation sequence
give Ext^n(W,Y)=Ext^{n+1}(Z2,Y)=Ext^n(Z1,Y), and the last group
is zero for n>=2 because A is projective and I0 belongs to add(T).
The approximation is Hom(T,-)-exact, which gives W in B. The
projective-dimension bounds follow from pd(Ij),pd(T0)<=2 and
pd(Z2)<=3. An injective summand in W would split inside T0 and
contradict right minimality.

There is a canonical algebra map alpha:A->S induced by double
cosyzygy and the identification of the costable endomorphisms of
Z2 with those of W. The group E is an S-bimodule: the left action
is pushout in the target W and the right action is pullback in
the source W. Both actions kill injective factorizations, using
W in B on the source side. As an A-bimodule E has its actual
actions through alpha on the two sides. The canonical grade and
generation assertions imply

    M={}_S E satisfies Hom_A(M,A)=0,
    N=D(E_S), restricted to A, embeds into A^t         (3)

for some finite t. The second statement is the dual of the right
module assertion E belongs to Fac(D A).

For clarity, nonzero W implies E is nonzero. If E=0, (2) makes
T direct-sum W a finite-projective-dimension self-orthogonal
module. Pull back T0->Z2 along I1->Z2. The pullback is W direct-sum
I1 because Ext^1(I1,W)=0, and supplies

    0 -> A -> I0 -> W direct-sum I1 -> T0 -> 0.

This is an add(T direct-sum W)-coresolution of A, so T direct-sum
W is a classical tilting module. The standard tilting summand count,
and the fact that T already contains every indecomposable injective
type, force W to be injective. Minimality then forces W=0. Thus,
under the theorem's nonzero hypothesis, N in (3) is nonzero.

## 2. The evaluation cokernel with its actual left A-action

Put J={}_A D A, V=Omega^2 J=D Z2 and E0=D W. Dualizing the
canonical sequences gives

    0 -> V -> P1 -> P0 -> J -> 0,
    0 -> V --a--> P -> E0 -> 0,

with Pj and P projective and a*:P*->V* onto. A star denotes the
appropriate A-dual Hom_A(-,A), and phi denotes evaluation.
The full evaluation sequence is

    0 -> G -> E0 --phi_E0--> E0** -> F -> 0,
    F=Ext_right^1(V*,A),                              (4)

where G=ker(phi_E0). For the argument it is crucial that

    F is isomorphic to D(S_alpha) as a LEFT A-module,  (5)
    (a lambda)(s)=lambda(s alpha(a)).

Here is a finite Tor proof including the action. Finite duality
identifies D F with Tor_1^A(V*,J). For a finite projective left
module Q, evaluation gives

    V* tensor_A Q=Hom_left(V,Q).

In the displayed projective resolution of J, degree-one cycles
therefore identify with End_left(V): they are maps V->P1 landing
in ker(P1->P0)=V. Continuing the resolution with a projective
epimorphism onto V shows that the boundaries are the evaluation
images of V* tensor V. These are exactly the maps V->A^r->V.
Consequently

    Tor_1^A(V*,J)=underline End_left(V)=S^op           (6)

as vector spaces with the indicated anti-identification of rings.

The left A-action on F is induced by left multiplication L_a on
the target A of Ext. Its dual action on Tor is induced by D L_a
on J; this is the right multiplication r_a:f->f a on D A. A
projective chain lift acts on the cycle h in End(V) by

    h |-> (Omega^2 r_a) h.

Write h=D z. Since Omega^2 r_a corresponds to D alpha(a), this
cycle is sent to

    (D alpha(a))(D z)=D(z alpha(a)).

Lifts give the same stable action because their differences are
homotopies. Thus, under (6), D F is precisely S with right A-action
s a=s alpha(a). Dualizing proves (5), including its side convention.

## 3. The first Ext of F into A vanishes

More generally, for any finite left A-module Q, if id(_A A)<=2,
then Ext_left^1(coker(phi_Q),A)=0. Applying this to E0 gives

    Ext_left^1(F,A)=0.                                (7)

The proof below works with an arbitrary Q in place of E0 and
needs no semi-Gorenstein-projectivity of Q. It uses id(_A A)<=2,
not any finite injective dimension for Q**.
To see it, put B0=im(phi_E0) and use

    0 -> G -> E0 -> B0 -> 0,
    0 -> B0 -> E0** -> F -> 0.

Every map E0->A kills ker(phi_E0), so B0*=E0*. Under this
identification the restriction E0***->B0* is (phi_E0)*. It is
split onto, with right inverse phi_(E0*):

    (phi_E0)* phi_(E0*)=id_(E0*).

Every finite dual left A-module is a second syzygy, by dualizing
a finite projective presentation of its right dual input. Since
id(_A A)=2, all positive Ext of a left dual into A vanish. Hence
Ext_left^1(E0**,A)=0. The Hom sequence of the second displayed
short exact sequence, and the split surjection just proved,
give (7). Together with (5), it says

    Ext_A^1(Res_alpha D S,A)=0.                       (8)

## 4. A hereditary coinduction lemma

Let alpha:A->S be any unital homomorphism of finite-dimensional
algebras and suppose S is hereditary. Set

    J_S=Hom_A({}_A S,{}_A A),
    (s f)(u)=f(u s).

If Ext_A^1(Res_alpha D S,A)=0, then J_S is an injective left
S-module.

Indeed restriction is exact and its right adjoint Hom_A(S,-)
sends injectives to injectives. The low-degree coinduction sequence
therefore gives, for any left S-module X, a natural injection

    Ext_S^1(X,J_S) -> Ext_A^1(Res_alpha X,A).

Taking X=D S gives Ext_S^1(D S,J_S)=0. Use a finite injective
coresolution

    0 -> {}_S S -> I0 -> I1 -> 0;

both I0 and I1 are injective because S is hereditary. Since I1
belongs to add(D S), the vanishing just obtained makes

    Hom_S(I0,J_S) -> Hom_S(S,J_S)

onto. Lifting finitely many generators of J_S therefore gives an
epimorphism from a finite direct sum of I0 onto J_S. A quotient
of an injective is injective over a hereditary algebra: apply
Hom_S(X,-) to its defining short exact sequence and use
Ext_S^2(X,-)=0. Thus J_S is injective, as claimed.

This proof assumes neither surjectivity of alpha nor splitness
of S. All adjunctions concern the actual restricted A-actions.

## 5. Injective coinduction selects a zero target row

Apply the lemma using (8). By adjunction and (3),

    Hom_S(M,J_S)=Hom_A(M,A)=0,
    Hom_S(N,J_S)=Hom_A(N,A) is nonzero.                (9)

For the second assertion, an embedding of nonzero N into A^t
has at least one nonzero component N->A.

Decompose the finite injective S-module J_S into indecomposable
injectives D(e_i S), where the e_i are primitive idempotents.
Over any field there are natural isomorphisms

    Hom_S(M,D(e_i S))=D(e_i M),
    Hom_S(N,D(e_i S))=D(e_i N).

The two assertions in (9) therefore supply an index i with

    e_i M=0,    e_i N is nonzero.

In terms of the actual S-bimodule E this means

    e_i E=0,    E e_i is nonzero.                     (10)

Thus one entire target row of Ext^1(W,W) is zero. This is stronger
than merely finding a zero diagonal entry.

## 6. Lifting the row to an actual canonical summand

The ideal of injective factorizations in End_A(W) lies in its
Jacobson radical. To check this, decompose W into indecomposables.
No summand is injective. An endomorphism of such a summand factoring
through an injective cannot be invertible, since invertibility
would make the summand a direct summand of that injective. Thus
on each indecomposable type the ideal has zero image in its
division endomorphism quotient. The matrix-block description of
the semisimple quotient of End(W) puts the full ideal in the
radical, including when summand types repeat.

This is a nilpotent ideal because End(W) is finite-dimensional.
Primitive idempotents of S consequently lift to primitive
idempotents of End(W). Lift the e_i selected in (10), and let
W_i be its actual indecomposable direct summand. It is nonzero
and noninjective. Since the left action on E is target pushout,

    e_i E=Ext_A^1(W,W_i)=0.

Equation (2) supplies the higher-degree vanishings, proving (1).
Membership in B and the projective-dimension bound pass to direct
summands. This completes the theorem.

## 7. Consequences and scope

The resulting T direct-sum W_i is self-orthogonal: Ext(T,W_i)
vanishes because W_i belongs to B, while Ext(W_i,T) vanishes
because T is injective. It has finite projective dimension and
strictly more indecomposable types than A has simple types,
since W_i is noninjective. Thus an actual nonzero canonical W
with hereditary S would supply a finite-projective-dimension
Boundedness counterexample. Its dual D W_i would also be a
nonprojective left ARC witness by finite Ext duality.

No such nonzero canonical W is constructed here. The theorem is
a conditional extraction statement, not a resolution of GSC,
Boundedness, or ARC. Its improvement is the removal of the
alpha-surjectivity hypothesis and the extraction of a summand
of W itself, of projective dimension at most two.

As a short special case, suppose S is split parallel-arrow and
im(alpha) is a proper same-vertices arrow subalgebra. Then
S_R=R direct-sum (e_Y R)^(r-s), so F=DR direct-sum L_Y^(r-s).
Equation (7) gives Ext_A^1(L_Y,A)=0. If the left Ext module M
is sincere, its sequence 0->L_X^a->M->L_Y^b->0 with a,b>0,
together with Hom_A(M,A)=0, forces Hom_A(L_Y,A)=Hom_A(L_X,A)=0.
Every inflated R-module then has zero Hom into A, contradicting
the nonzero torsionless N. The full hereditary proof above also
handles nonsincere Ext modules and arbitrary images directly.

## Canonical implications

Claim 97 now gives a direct canonical summand under heredity alone,
without a surjectivity or field-splitting hypothesis. Claim 91 gains
the actual restricted A-action on its evaluation cokernel and the
first-Ext vanishing. The former proper-arrow canonical configuration
with two nonzero diagonal Ext corners is impossible, so its weaker
conditional obstruction leaves the claim catalog. The exact general
source obstruction is retained as claim 98. No classical resolution
or new canonical occurrence is asserted. No algebra computation or
data output was used.
