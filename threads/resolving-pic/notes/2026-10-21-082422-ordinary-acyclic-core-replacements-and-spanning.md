# Ordinary acyclic core replacements and the spanning obstruction

Date: 2026-10-21T08:24:22+09:00
Agent: `/root/ar_boundary`.
Status: `proved/agent`; not independently audited or owner-checked.
Scope: arbitrary Artin algebras, except the explicitly indicated field examples.

The construction below develops the adaptive criterion, taken as an input
from claim 37. The ordinary-acyclic replacement, the spanning test, and
the approximation statements were constructed here. `/root` observed
the ambient-generator corollary after receiving the replacement proof.
The four-cycle pair and its successful smaller component are inputs from
`/root/tensor_goodness`, not independently audited here. No computation
or data outputs were used.

## 1. Notation

Let (C,V) be a complete hereditary cotorsion pair in mod A, with core
add T. Put

    D=D_2(V)=K_2(V)/Ac_2(V).

Here Ac_2(V) means acyclic complexes whose cycles belong to V.
In contrast, an ordinary acyclic complex need only be acyclic as a
complex of A-modules; its cycles need not belong to V.

Let P be the full subcategory of D represented by finite periodic
complexes Q on add T such that

    Hom_K(Q,Z[j])=0  for Z in Ac_2(V), in both parities.       (1)

Localization is fully faithful on maps out of these representatives.
Consequently P is Hom-finite. It is closed under shifts, cones, and
summands. The summand assertion follows by lifting the idempotent to
the homotopy category of finite add T-term complexes; this homotopy
category is Krull--Schmidt. For instance, first remove contractible
summands, after which null-homotopic endomorphisms lie in the radical
of the finite endomorphism ring. Idempotents then lift. Property (1)
passes to summands.

All stalks on add T belong to P, by Ext_A^1(C,V)=0 and the cycle
conflations of an acyclic V-complex.

Write O for the full subcategory of D consisting of objects with an
ordinary acyclic representative in K_2(V). Ordinary homology is
unchanged by the localization defining D, so this condition is
independent of the representative.

## 2. Finite replacement of ordinary acyclic objects

**Theorem.** Every ordinary acyclic finite periodic complex Y on V
admits a chain epimorphism

    0 -> W -> Q -> Y -> 0,                                 (2)

where W belongs to Ac_2(V), Q has terms in add T, Q is ordinary
acyclic, and its cycles belong to C. Moreover Q satisfies (1).
In particular Y is isomorphic in D to an object of P.

**Construction.** Write Z_i=Z_i(Y), with indices modulo two. Choose
finite special C-precovers

    0 -> W_i -> C_i -> Z_i -> 0.

Thus C_i belongs to C and W_i belongs to V. Pull back the cycle
extension

    0 -> Z_i -> Y_i -> Z_(i+1) -> 0

along C_(i+1)->Z_(i+1). Its class in Ext_A^1(C_(i+1),Z_i)
lifts to Ext_A^1(C_(i+1),C_i), because
Ext_A^2(C_(i+1),W_i)=0. Choose the lifted extension

    0 -> C_i -> Q_i -> C_(i+1) -> 0.                       (3)

It maps epimorphically to the original cycle extension, with end
maps the chosen precovers. The kernel D_i of Q_i->Y_i fits into

    0 -> W_i -> D_i -> W_(i+1) -> 0.

Hence D_i belongs to V. Also Q_i belongs to C by (3), and to V
because both D_i and Y_i belong to V. Thus Q_i belongs to add T.

Define the differential of Q as the composite
Q_i->C_(i+1)->Q_(i+1). These maps square to zero and assemble the
maps Q_i->Y_i into a chain epimorphism. Its kernel W has terms
D_i and cycles W_i. This gives (2), with W in Ac_2(V).

Here is the promised orthogonality, including the finite periodic
homotopy rather than an unbounded induction. Let Q be any ordinary
acyclic complex with cycles C_i in C and terms in C, and let Z
belong to Ac_2(V). For a chain map f:Q->Z, the restriction of f_i
to C_i lands in Z_i(Z). Lift this restriction to Z_(i-1), using
Ext_A^1(C_i,Z_(i-1)(Z))=0. Extend the lift to a map
h_i:Q_i->Z_(i-1), using Ext_A^1(C_(i+1),Z_(i-1))=0.

The remainder g=f-dh-hd vanishes on the cycles C_i. It therefore
factors as g_i=alpha_i pi_i, where pi_i:Q_i->C_(i+1). The chain
equation, together with pi_(i+1)d_Q=0, shows that alpha_i lands
in Z_i(Z). Lift alpha_i to beta_i:C_(i+1)->Z_(i-1), again using
Ext_A^1(C_(i+1),Z_(i-1)(Z))=0. Set k_i=beta_i pi_i. Then
d_Z k_i=g_i and k_(i+1)d_Q=0. Thus g=dk+kd, and f is null-homotopic.
The same proof applies after either shift. This proves (1). QED.

## 3. The kernel of ordinary-derived localization

The inclusion of V into mod A induces an exact functor

    L:D_2(V) -> D_2(mod A).

Its object kernel is exactly O: zero objects of the ordinary periodic
derived category are precisely ordinary acyclic complexes. Therefore
O is thick.

The theorem gives a fully faithful, essentially surjective functor
onto O from the full homotopy subcategory

    {Q on add T : Q is ordinary acyclic and Z_i(Q) belongs to C}.
                                                               (4)

Indeed every object in (4) satisfies (1), so localization preserves
all of its outgoing Hom groups; essential surjectivity is (2).
Thus O is Hom-finite and is contained in P. Description (4) includes
the exact cycle data 0->C_0->T_0->C_1->T_1->C_0->0.

This identifies the kernel and its core representatives. It does
not prove that the induced functor D_2(V)/O->D_2(mod A) is fully
faithful. A roof in the ordinary derived category may pass through
a complex outside V, and the present construction only replaces
ordinary acyclic complexes already having terms in V. No stronger
embedding or adjoint is used below.

## 4. A spanning result when the core is an ambient generator

Take right orthogonals in both parities. By Section 2,

    P^perp intersect O = 0.                                (5)

If A belongs to add T, then in fact

    P^perp=0.                                             (6)

For a representative Y of an object in P^perp, stalk T belongs to
P, so H Hom_A(T,Y)=0. If A belongs to add T, this implies H(Y)=0.
Thus Y belongs to O, and (5) applies.

This includes every complete base pair over a self-injective Artin
algebra: A belongs to C by resolvingness and to V because it is
injective. This corollary is due to `/root` from the replacement
construction. It proves a spanning property, not an approximation
or admissibility property.

## 5. The finite outer tests detect any remaining invisible object

Use the fixed simple-envelope data of claim 37:

    0 -> S -> V_S -> C_S -> 0,
    0 -> C_S -> T_S -> M_S -> 0,
    M=direct-sum_S M_S.

Let U_M denote the common kernel of the two cohomology tests
H Hom_A(M,-), as in that claim. Then, without the ambient-generator
assumption,

    P^perp intersect U_M = 0.                              (7)

To prove this, suppose Y has terms in V and both Hom_A(T,Y) and
Hom_A(M,Y) are acyclic. Write h^j(C)=H^j Hom_A(C,Y). Applying
Hom_A(-,Y_i) to any conflation in C is exact, since its cokernel
belongs to C and Y_i belongs to V. Thus h^0,h^1 have the usual
two-periodic long exact sequences.

The second simple-envelope sequence gives h^j(C_S)=0. Apply the
finite special-envelope horseshoe to a composition series of any
C in C, using the first simple-envelope sequences. It gives

    0 -> C -> V_C -> D_C -> 0,

where D_C is an iterated extension of the C_S and V_C belongs to V.
Since C and D_C belong to C, V_C belongs to C intersect V=add T.
Therefore h^j(D_C)=h^j(V_C)=0, hence h^j(C)=0. Taking C=A shows
that Y is ordinary acyclic.

For Y in P^perp the stalk-T tests vanish automatically. If also
Y belongs to U_M, the preceding argument puts Y in O. Now (5)
proves (7).

Consequently every nonzero object of P^perp, if one exists, has
nonzero ordinary homology and a nonzero outer simple-envelope test.
Such an object would obstruct *every* compatible interval class:
if U were reflective with N=left-perp U contained in P, then
P^perp would be contained in N^perp=U. Adaptive outer
representability by objects in P intersect U would make all outer
tests vanish on P^perp. Equation (7) would force P^perp=0.

Thus the spanning condition P^perp=0 is necessary for universal
interval existence, and is already proved whenever A belongs to
add T. Vanishing of the outer tests on P^perp is equivalent to
this spanning condition; no automatic vanishing is claimed when
T is not an ambient generator.

## 6. Why spanning does not supply the maximal core approximation

Here is the precise approximation fact used to separate these
issues. In a triangulated category D let P be thick, with finite
Artinian endomorphism rings and split idempotents, and suppose
P^perp=0. Then an object X has a right P-approximation if and only
if X belongs to P.

Only the forward implication needs proof. Remove zero summands
from a right approximation p:P_0->X until it is right minimal;
the finite Artinian endomorphism ring and the Fitting decomposition
justify this finite removal. Complete it to

    P_0 -> X -> Y -> P_0[1].

For a:P_1->Y with P_1 in P, form the pullback triangle
P_0->E->P_1->P_0[1]. Since P is extension-closed, E belongs to P.
The induced map E->X factors through p. Its restriction to P_0
is an endomorphism u with p u=p, so u is invertible by minimality.
Hence P_0->E splits, and the composite P_1->Y->P_0[1] is zero.
Thus a lifts through X. That lift factors through p, so a=0.
This proves Y belongs to P^perp, hence Y=0 and X belongs to P.

Equivalently, the pointwise finite restricted Yoneda functor
Hom_D(-,X)|_P is finitely generated exactly when X belongs to P.
Finite generation means an epimorphism from a finite sum of
representables, and is exactly the existence of a right
P-approximation. This is an approximation obstruction, not just a
failure of strong generation or of representing an individual
outer test.

For (C,V)=(proj A,mod A) and A=k[epsilon]/(epsilon^2), (6) applies,
but the simple stalk k does not belong to P: its Euler dimension
is one, whereas a finite projective-term complex has even Euler
dimension. Euler dimension is unchanged by the localization.
Thus this stalk has no right P-approximation, despite finite type
and the base category's full AR theory. The successful choice here
is the smaller left component N=0.

## 7. The same obstruction where nonzero outer tests must be retained

Use the established four-cycle/Loewy-four pair

    C=add(A,S_1,M_2,S_3,M_4),
    V=add(A,U_1,U_3),   T=A.

The input is the canonical note
[established input](2026-10-21-080457-coinduced-periodic-rescue-and-large-density.md);
its finite pair and interval construction, not its discussion of
the adaptive theorem, are used here. The canonical outer kernel
U_M is zero, while its successful smaller component U_new contains
the stalk X=S_0(U_1).

Equation (6) gives P^perp=0. The Euler vector of X is
(1,1,0,0), whereas every projective-term complex has Euler vector
in Z(1,1,1,1), the Cartan image for this algebra. Consequently
X is not in P and Section 6 shows that X has no right
P-approximation. Nevertheless X belongs to U_new, and some outer
test on X is nonzero because U_M=0. The adaptive theorem represents
those restricted tests by objects of P intersect U_new; it does
not approximate X by all of P.

Thus the maximal-core approximation obstruction persists on an
object retained by a successful component with nonzero outer
tests. It is not confined to the zero-component endpoint. This
does not refute existence of a smaller admissible N or termination
of a suitably different finite construction.

## 8. Remaining construction problem

An internally admissible decomposition restricts to

    P = <N, P intersect U>,

in the sense that reflecting an object of P has both components
in P: the left component is in P by hypothesis, and the triangle
then puts the right component in P. The adaptive outer functors
must be represented by objects in its right piece.

For a fixed finite Y in P^perp, the functors
H^j Hom_A(-,Y)|_C are finitely presented: Hom_A(-,Y_i)|_C has a
finite presentation from C-approximations, and mod C is abelian
by the established dualizing property. They vanish on add T and
form a two-periodic cohomological functor on the exact category C.
This finite presentation does not yet construct the required
semiorthogonal decomposition or its representing objects.

The remaining gap is therefore genuine admissibility and restricted
representability, already in the ambient-generator scope where
the spanning obstruction has disappeared. Finite extension
generation and AR theory have not supplied termination of an
adaptive construction. No universal interval class or PIC proof
is asserted.


## Evidence

The [adaptive criterion](2026-10-21-080457-adaptive-outer-periodic-representability.md),
[canonical outer data](2026-10-21-063112-periodic-derived-converse-and-simple-envelope-candidate.md),
and [four-cycle rescue](2026-10-21-080457-coinduced-periodic-rescue-and-large-density.md)
are established inputs with the constructing-agent provenance stated above.

## Canonical implications

Claim 43 records the finite ordinary-acyclic replacement and the necessary
spanning condition for a compatible periodic interval class. Spanning is
proved when the core is an ambient generator, including every self-injective
base pair. Even then the full core category need not give approximations;
this fails on an object with nonzero outer tests in the four-cycle example.
The unresolved task is a smaller admissible decomposition with restricted
representability, not detection of objects in the ambient-generator case.
