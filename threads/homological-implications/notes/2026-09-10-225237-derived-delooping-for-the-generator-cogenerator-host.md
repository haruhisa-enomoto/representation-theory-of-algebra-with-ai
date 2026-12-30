# The generator-cogenerator host has derived delooping at most three

Date: 2026-09-10T22:52:37+09:00
Agent: /root/dell_generator_cogenerator
Status: proved/agent; complete proof independently audited by /root/last_layer_audit and checked by /root
Scope: every field; LEFT A-modules and RIGHT E-modules.
Provenance: /root supplied the closing argument in Section 2 and the
all-degree induction in Section 4, after this
agent proved the all-degree bound for S_A and the radical sequence for
S_I. This agent independently checked that closing argument and supplied
the Loewy-length proof in Section 3. All prerequisite proofs are included below. No conjecture beyond this concrete
family is resolved.

## 1. The exact ingredients

### 1.1. Algebra, dual and dimensions

Let A have basis 1,a,b,c,w0,w1 and only nonzero radical products

    ac=ba=w0, bc=ca=w1.

Put J=rad A, W=span(w0,w1), S=A/J, I=DA, G=A direct_sum I,
E=End_A(G) with ordinary composition, and F=Hom_A(G,-). Write
P_A=F(A), P_I=F(I) and S_A,S_I for their simple tops.
Use the dual basis p,q,alpha,beta,gamma,t of I corresponding to
w0,w1,a,b,c,1. Its nonzero radical-generator actions are

    ap=beta, aq=gamma, cp=alpha, cq=beta,
    a alpha=b beta=c gamma=t.

Thus rad I=span(alpha,beta,gamma,t), soc I=kt and top I=k².
The left socle of A is kb direct_sum W.

Every map I->A kills rad I and sends p,q independently to arbitrary
elements of kb direct_sum W. Indeed bp=bq=0, whereas ker(b:A->A)
is exactly kb direct_sum W, and J kills that kernel. Hence

    dim Hom_A(I,A)=6.

The other three Hom blocks have dimension six, by regularity and duality.
Consequently dim E=24. Both A and I are indecomposable, their endomorphism
rings have residue field k, and they are nonisomorphic (their socle
dimensions differ). The Cartan matrix, using either row/column convention,
has all four entries six and has rank one.

Both simple right E-modules have infinite projective dimension. A finite
projective resolution would express the dimension vector of a simple as
an integral combination of the two projective dimension vectors (6,6),
which is impossible for (1,0) and (0,1).

The simple S_A embeds in P_A: for any nonzero z in soc(_A A), take
the element of F(A) whose A component is right multiplication by z and
whose I component is zero. It is killed by rad E, since Jz=0 and
(kb+W)z=0. In contrast S_I does not embed in either projective. An
element of an I-labelled simple submodule of F(X), X=A or I, would
have zero A component and an I component f:I->X killed by every
precomposition A->I. Every element of I is the image of 1 under some
such map, so f must be zero.

### 1.2. Two modules are summands of arbitrarily high syzygies

Set N=span(a,c,w0,w1), H=F(S), K=F(N). Then J=S direct_sum N.

The map A²->N sending its basis generators to a and c is a right
add(G)-approximation. It is onto, hence handles maps from A. Every
map I->N kills rad I and lands in W, because ker(b:N->N)=W. Such
maps lift to A² by using arbitrary b components: ba=w0 and bc=w1.

The kernel is N². To see this directly, write a_j,b_j,c_j,w0_j,w1_j
for the corresponding vectors in the jth A summand. Two disjoint
copies of N in the kernel have bases

    a_1, c_1-b_2, w0_1, w1_1;
    a_2-b_1, c_2, w0_2, w1_2.

Their actions are exactly those of the ordered basis a,c,w0,w1 of N.
They span the eight-dimensional kernel in every characteristic.
The approximation is minimal because it is already the ordinary
projective cover. Therefore

    Omega_E K = K².                                      (A)

For H, take the epimorphism pi:I²->S given on top generators by

    pi(p_1)=1, pi(q_2)=1, pi(q_1)=pi(p_2)=0.

It is a right add(G)-approximation. It handles maps from A by its
surjectivity and from I because the two top functionals span Hom(I,S).
End_A(I) acts by scalars on top I, so these two top functionals give a
minimal approximation. Let L=ker pi. Its top has representatives

    q_1, p_2, p_1-q_2,

and direct use of the displayed actions shows

    rad L = rad(I²).

Indeed a and c on the three representatives span all six middle
vectors alpha_j,beta_j,gamma_j, and subsequent actions generate t_1,t_2.
In particular b kills all three chosen top representatives.

Every map I->L lands in rad L. Compose it with L->I². The induced
maps on the two summand tops are scalar multiples lambda_1,lambda_2
of the identity. Composing further with pi gives the functional
lambda_1 p*+lambda_2 q*, so both scalars vanish.

Choose a right add(G)-approximation

    rho:A³ direct_sum I^m -> L

whose A³ component is the ordinary projective cover taking its three
generators to the three chosen top representatives. Finite m exists
by adjoining a basis of the remaining maps from I. If Q=ker rho,
the A³ component of every vector of Q lies in J³ (three copies of J),
since the I^m component maps into rad L. For each of the three A
summands, the vector b_j with all other components zero lies in Q,
is killed by J, and does not lie in JQ: the A³ components of JQ are
contained in W³, which excludes b_j.

The three b_j span a direct summand S³ of Q. Explicitly a linear
retraction from top Q onto their three independent classes yields an
A-linear retraction Q->S³ and splits their inclusion. Applying F,
and allowing removal of redundant projective summands from rho, gives

    H³ is a stable direct summand of Omega_E² H.           (B)

Equations (A) and (B) imply q-dell_E H=q-dell_E K=0 for every q>=1:
iteration gives stable retracts of syzygies of arbitrarily high order,
and an order greater than q can be rewritten as q syzygies of another
finite module. No inference from mere torsionlessness is used here.

Every noninvertible map A->A has image in J, and every map I->A
also has image in J. Thus

    Omega_E S_A=F(J)=H direct_sum K,
    q-dell_E S_A<=1 for every q>=1.                       (1)

### 1.3. The radical sequence of the remaining simple

Put Z=rad I and O=span(alpha,gamma,t) inside I. The latter is a
three-dimensional module with a alpha=c gamma=t and all other
generator actions zero.

Every map I->Z has image in O: bp=bq=0 forces the images of p and q
into ker(b:Z->Z)=O. Therefore F applied to O->Z->Z/O=S yields an
actual short exact sequence

    0 -> F(O) -> F(Z) -> S_A -> 0.                       (C)

Here the quotient has A component S and I component zero. Every
radical endomorphism of I lands in Z, so a second actual sequence is

    0 -> F(Z) -> Omega_E S_I -> S_A² -> 0.               (2)

Indeed the I components in F(Z) and rad P_I are both rad End(I),
and the A-component quotient is I/Z of dimension two. The sequence (2), together with the all-degree bound (1), is the exact
input used in the closing argument below. The module F(O) is not needed
for that argument.


## 2. The closing argument

For every finite left A-module Z, choose an injective copresentation

    0 -> Z -> I0 -> I1,

with I0,I1 in add(I). Applying the left exact F gives

    0 -> F(Z) -> F(I0) -> F(I1),

with both displayed F(Ij) projective over E. On adjoining the cokernel
of the last map, this makes F(Z) a second E-syzygy, up to projective
summands if minimal syzygies are required. Therefore

    2-dell_E F(Z)=0.                                     (3)

No exactness at a further term is required, and no conclusion about
q-dell F(Z) for q>2 is used.

Apply the degree-two extension estimate to (2), using (1) and (3):

    2-ddell_E(Omega S_I)
      <= 2-ddell_E F(rad I) + 2-ddell_E(S_A²) + 1
      <= 0+1+1=2.

Adjoining the projective-cover sequence of S_I to the resulting
degree-two certificate gives

    ddell_E S_I <= 3.                                    (4)

Also ddell_E S_A<=1 by (1). Hence the derived delooping level of
the algebra, the supremum of ordinary ddell over its simples, is

    ddell E <= 3.                                        (5)

The bound is not claimed to be optimal. The proof uses the second-
syzygy property exactly at degree two; requiring every positive
derived degree to be finite was unnecessary for the ordinary DDLC
question posed for this host.

## 3. Loewy length and a bound for all finite modules

In the dual basis p,q,alpha,beta,gamma,t of I, corresponding to
w0,w1,a,b,c,1, the nonzero actions are

    ap=beta, aq=gamma, cp=alpha, cq=beta,
    a alpha=b beta=c gamma=t.

Write J=rad A, L=soc(_A A)=kb direct_sum W, and let

    H0=Hom_A(I,A), HW=Hom_k(top I,W),
    T=Hom_k(top I,soc I), J'=rad End_A(I).

Maps in H0 kill rad I and send its two top generators arbitrarily
to L. The maps in HW and T are viewed as A-linear maps through top I.
Maps A->I are identified with their values at 1. Elements of End(A)
are right multiplications, and the subspaces J,L,W below denote their
corresponding endomorphisms.

With rows targets and columns sources, R=rad E has blocks

    R = [[J,H0],[I,J']].

Direct composition gives the following containments (in fact the
listed nonzero spaces are attained):

    R² subset [[L,HW],[rad I,T]],
    R³ subset [[W,0],[soc I,T]],
    R⁴ subset [[0,0],[soc I,0]],
    R⁵=0.                                                (6)

Here is a check of every type of product. The radical of End(I) maps
I into span(alpha,gamma,t) contained in rad I, so H0 J'=0; its
square consists of T. Composition through I sends A into L, while
postcomposing H0 with radical right multiplication sends L into W.
Precomposing maps A->I with radical right multiplications gives JI
=rad I, and postcomposing them with J' gives a subspace of rad I.
Composing I->A with A->I sends top I into soc I because L I is
contained in soc I. These establish the first line of (6).

For the next line, J L=0, HW(I) is contained in W, L L=0,
HW J'=0, J(rad I)=soc I, J'²(I)=soc I, and L(rad I) is contained
in soc I. Also T J'=0. The next multiplication uses JW=0,
L W=0, J(soc I)=0, L(soc I)=0 and T J'=0. This gives the last
two lines of (6). These identities check composition in the ordinary
End convention; in particular r_z after r_j is right multiplication
by jz.

The fourth power is nonzero. Let Q_p:A->I send 1 to p, let h:I->A
send p to b and q to zero and kill rad I, and let r_a:A->A be
right multiplication by a. All four maps in the composite

    A --Q_p--> I --h--> A --r_a--> A --Q_p--> I

are radical morphisms between the two indecomposable summands. They
send 1 successively to p, b, ba=w0 and w0 p=t, which is nonzero.
Therefore LL(E)=5 exactly, over every field.

Every finite right E-module has a Loewy filtration of length at most
five. The simple bound (5), the direct-sum property and the ordinary
derived-delooping extension inequality yield

    ddell_E M <= 5*(3+1)-1 =19                            (7)

for every finite right E-module M.

## 4. Every positive derived degree is finite

For q>=1 put G_q(E)=sup_M q-ddell_E M, where the supremum is over
all finite right E-modules. Equation (7) gives G_1(E)<=19.

Suppose q>=2 and G_(q-1)(E) is finite. The second-syzygy construction
in (3) gives a finite right E-module C_Z with F(Z) stably isomorphic
to Omega² C_Z. Apply the established degree-shifted syzygy estimate
twice to obtain

    (q+1)-ddell_E F(Z) <= (q-1)-ddell_E C_Z
                        <= G_(q-1)(E).                 (8)

Apply the extension inequality to (2) at degree q+1, use
(q+1)-ddell S_A<=1, and adjoin the projective cover of S_I. This gives

    q-ddell_E S_I <= G_(q-1)(E)+3.

The same Loewy-filtration argument as before then gives

    G_q(E) <= 5 G_(q-1)(E)+19,
    G_q(E) <= 19*(5^q-1)/4 for every q>=1.               (9)

This uses the ordinary bound as the base of an induction in q. It
does not infer higher ordinary syzygy status for F(Z). The values in
(9) are finite for each positive q; a single bound independent of q
is not asserted.

## 5. Scope and audit

The closing inference (3)--(5) was supplied by /root and independently
checked by this agent against the exact definition of degree-two
delooping and the degree shift in the projective-cover operation.
The root also supplied (8)--(9); this agent independently checked its
two degree shifts, the simple bound, and the resulting recurrence.
The second-relative-kernel calculation in the neighboring note is not
needed for this proof. No QPA output is load-bearing here.

This closes the 24-dimensional generator-cogenerator host as a DDLC
counterexample candidate, in every positive derived degree. It does
not resolve universal DDLC, FDC, or the active resolution goal.

## Canonical implications

This strengthens HI138 to include E=End_A(A direct_sum DA), closing
that algebra as a DDLC counterexample candidate in every positive
derived degree. The second-syzygy argument and induction avoid any
assumption that an injective-periodic A-module becomes a periodic
E-module under Hom_A(A direct_sum DA,-). Neither universal DDLC
nor the active full-resolution goal is resolved.

[The full independent audit](2026-09-10-225237-generator-cogenerator-independent-proof-audit.md) checked the exact combined Sections 1–5. Root read both the full proof and audit before this checkpoint.

The certificate operations are HI136: the extension inequality,
projective stabilization, and degree-shifted syzygy estimate. Their
primary source is Ruoyu Guo and Kiyoshi Igusa, *Derived Delooping Levels
and Finitistic Dimension*, arXiv:2311.00661v2, local
`source/GIrevise3.tex`, lines 889–954; HI136 records the exact source
match and the operations used here. No second-relative-kernel output
or numerical decomposition is part of the evidence for this theorem.
