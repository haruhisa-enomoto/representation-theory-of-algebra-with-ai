# A compact right section and the finite-host mate boundary

Date: 2026-10-10T09:38:40+09:00
Agent: /root/abels_tor; Section6 by /root.
Status: proved/agent; not independently audited or owner-checked.
Scope: the stabilized derived Abels source and its finite-host interface.
This is not an eventual finite-host counit or a GSC counterexample.

## 1. Inputs and statement

Use the stabilized finite derived presentation A and the specified dg map
f:A->A constructed in the companion notes

- [finite relation stabilization clears the retained tor comparison](2026-10-10-092927-finite-relation-stabilization-clears-the-retained-tor-comparison.md);
- [full derived counit and noncompact stabilized restriction](2026-10-10-093208-full-derived-counit-and-noncompact-stabilized-restriction.md).

Thus A is a semi-free nonpositive dg Q-algebra with finitely many generators
x_i in degree zero and rho_j in degree minus one; d rho_j is a word in the
x_i. Closed added generators are included among the rho_j. Put R=H^0(A),
T=H^-1(A), and H^0(f)=psi. The actual scalar-extension functor

    F=A_f tensor_A^L -

has right adjoint G=Res_f, and its actual counit FG->Id is invertible on
D(A). For e=e_1 and q=q_0=1-e in R, the homology map induced by f gives an
isomorphism eTe->T after transport through psi:eR->R. In particular
H^-1(f):T->T is surjective as a map of abelian groups. The proof that G(A)
is noncompact is an input from the second companion note.

The inherited Abels source supplies a multiplicative inverse

    theta:R -> eR,       psi theta=Id_R,
    theta psi(r)=er,     theta(1)=e.

We construct a dg endomorphism g:A->A and a dg-algebra homotopy

    f g ~ Id_A.                                        (1)

Consequently S=A_g tensor_A^L - preserves compact objects, FS is naturally
isomorphic to Id, and its adjunction mate beta:S->G has F beta invertible.
The cone of beta is therefore F-mortal after one step. This constructs a
compact-preserving functorial approximation to G, despite noncompactness
of G(A). It does not realize S as the descent of the finite-host adjoint.

## 2. A unital section of the ordinary source

Because e and q are complementary central idempotents of R, the formula

    s(r)=theta(r)+qr                                   (2)

defines a unital algebra homomorphism R->R. Products between its two
summands vanish, each summand is multiplicative, and s(1)=e+q=1. Also
psi(q)=0 and psi theta=Id, so

    psi s=Id_R.                                       (3)

Choose words g(x_i) representing s([x_i]). Since each r_j(g(x)) vanishes in
H^0(A), choose a degree-minus-one element g(rho_j) satisfying

    d g(rho_j)=r_j(g(x)).

These assignments extend freely to a dg algebra endomorphism g. At this
stage f g induces Id_R but need not be homotopic to Id_A.

## 3. Correcting all relation homotopies

Write p=fg. By(3), for every degree-zero generator choose u_i in A^-1 with

    d u_i=p(x_i)-x_i.

On words in degree-zero generators define the degree-minus-one twisted
Leibniz map H by H(x_i)=u_i and

    H(ab)=H(a)b+(-1)^|a| p(a)H(b).                      (4)

Here the right endpoint is Id_A and the left endpoint is p. On these words,

    dH+Hd=p-Id_A.

For each degree-minus-one generator the residual

    Delta_j=p(rho_j)-rho_j-H(d rho_j)                  (5)

is closed: applying d gives p(d rho_j)-d rho_j-dH(d rho_j)=0.
Surjectivity of H^-1(f) permits a closed c_j in A^-1 with

    [f(c_j)]=-[Delta_j].

Replace g(rho_j) by g(rho_j)+c_j. The dg-map property is preserved, the
values g(x_i) remain unchanged, and the residual(5) changes by f(c_j).
Thus every new Delta_j is exact. Choose v_j in A^-2 with d v_j=Delta_j.
Set H(rho_j)=v_j and extend(4) freely to all words, now using the corrected
map p. The generator identities imply

    dH+Hd=p-Id_A                                      (6)

on the whole algebra: both sides obey the same twisted Leibniz identity.

For precision,(6) is a dg-algebra homotopy, not just an unrelated chain
homotopy. An explicit semi-free cylinder has two copies v^0,v^1 of every
free generator v and a generator sv of degree |v|-1, with differential

    d(sv)=v^1-v^0-S(dv),

where S is the (i_1,i_0)-twisted derivation and S(v)=sv. Differentials on the
two copies are the original differential. The cylinder projection sends
both copies to v and sv to zero. It is a quasi-isomorphism: first filter
by the degree-zero generators, whose extra copy and suspension form
contractible pairs; next add the degree-minus-one generators, whose
extra copy and suspension again form contractible pairs modulo the earlier
stage. This is the usual triangular elimination proof for a semi-free
cylinder. Its endpoint maps are dg algebra maps.

Send the zeroth copy to Id_A, the first copy to p, and sv to H(v).
Equation(6) says exactly that this is a dg algebra map from the cylinder
to A. Hence p and Id_A define the same map in the homotopy category of
dg algebras, which proves(1). In particular their derived scalar-extension
bimodules are isomorphic, with the isomorphism and its coherences supplied
by this cylinder.

Only finitely many choices were required: lifts of the finitely many x_i,
fillings for the finitely many rho_j, and one closed correction and one
primitive for each rho_j. No finite-generation assertion about T is used.

## 4. The compact section and its actual mate

Let S=A_g tensor_A^L -. It preserves arbitrary coproducts and compact
objects. Indeed S(A) is the regular left A-module, and an exact functor
sending the compact generator A to a compact object sends thick(A) into
thick(A).

Composition of the two extension functors and(1) give a specified natural
isomorphism

    alpha: F S -> Id.                                 (7)

Let beta:S->G be its mate under F left adjoint to G. The adjunction identity
for mates is

    epsilon composed_with F(beta)=alpha,

where epsilon:FG->Id is the ACTUAL counit. Since epsilon and alpha are
isomorphisms, F(beta) is an isomorphism. Therefore

    F Cone(beta)=0.                                   (8)

In general beta itself is not invertible: evaluating it at A would identify
the compact S(A) with the noncompact G(A). The statement is exactly the
one-step mortality(8), with the specified natural mate retained.

## 5. Why this is weaker than descent of the finite-host adjoint

Let q_B:D(B')->D(A) be the enhanced two-unit-arrow localization and Q' the
constructed compact finite return. The companion construction retains

    q_B Q' = F q_B.

Write R_Q=(Q')^R. The actual adjunction mate is

    rho:q_B R_Q -> G q_B.                             (9)

The root's constructing observation is retained as input: simultaneous
exact descent q_B R_Q=S q_B cannot hold. If it did, Q' and R_Q would both
preserve the localization kernel, and their adjunction would descend to
F left adjoint to S. Uniqueness of right adjoints would force S=G, contrary
to compactness of S(A) and noncompactness of G(A). This argument is not
independently audited here.

Thus(7) is a source-level compact section, not a construction of the
actual finite-host mate(9). What remains viable is a finite-host return
whose actual mate has an F-mortal cone. No such finite-host correction is
constructed in this note.

The root supplies a sharper finite test for that next step. Let K_0,K_1
be the two compact unit-arrow cones generating ker(q_B) as a localizing
subcategory. For the specified return Q' and any a>=0, the following
conditions are equivalent:

    q_B (Q')^a epsilon_Q(X) is invertible for every X in D(B');
    F^(a+1) q_B R_Q(K_i)=0 for i=0,1.                  (10)

Section6 gives the root constructing proof. The criterion retains the
actual counit epsilon_Q and the ACTUAL right adjoint R_Q. The objects
q_B R_Q(K_i) are compact, but their F-mortality has not been established.
Even a positive result in(10) would still leave the finite-host counit
cone in the denominator category; it would not make that cone zero.

No module computation or data output was needed.

## 6. Proof of the two-generator mate criterion

This section is /root's constructing proof of(10). Write q=q_B, j=q^R,
Q=Q', and R_Q=Q^R. Work on the unbounded derived categories. The
localization is smashing, its kernel is Loc(K_0,K_1), and the finite
perfect endokernels Q and R_Q preserve coproducts. Taking right adjoints
of qQ=Fq gives R_Q j=jG.

For any X form the actual localization triangle

    K_X -> X -> j qX -> K_X[1].

Here K_X belongs to Loc(K_0,K_1). Apply F q R_Q. The third term identifies
with FG qX, whose actual counit to qX is invertible. Naturality of the
finite-host counit, together with the mate identity, identifies the second
map of this triangle with q epsilon_Q(X):F q R_Q X->qX. Therefore

    q Cone(epsilon_Q(X)) = F q R_Q(K_X)[1].

Iterating qQ=Fq gives the actual cone identity

    q Q^a Cone(epsilon_Q(X)) = F^(a+1) q R_Q(K_X)[1].

If F^(a+1) q R_Q kills K_0 and K_1, exactness and preservation of coproducts
make it zero on their localizing closure. This proves sufficiency in(10).
For necessity set X=K_i. Then qX=0 and K_X=K_i, and the same identity
forces F^(a+1) q R_Q(K_i)=0. This proves both directions, without assuming
that G preserves compact objects or that a quotient-level zero cone
vanishes in the finite host.

## Canonical implications

Claim77 has a compact right section whose actual mate to the noncompact right adjoint has one-step mortal cone. Claim76 reduces its quotient-level eventual counit to two actual compact quotient objects. Their mortality and the full finite-host counit remain open.
