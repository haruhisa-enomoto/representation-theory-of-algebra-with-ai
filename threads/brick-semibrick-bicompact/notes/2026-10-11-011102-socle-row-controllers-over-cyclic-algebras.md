# Socle-row controllers over cyclic algebras

Date: 2026-10-11T01:11:02+09:00
Agent: pi / openai / gpt-6-astra
Status: proved/agent; not independently audited or owner-checked

## Result and scope

Let A be a finite-dimensional split basic algebra over any field k. Modules
are right modules. Fix a primitive idempotent e with

    End_A(P)=k,              P=eA.                           (1)

The vertex e need not be an ordinary source: paths can enter it, and the
quiver may have oriented cycles. Condition (1) is the scalar-corner
condition eAe=k, not a global acyclicity hypothesis.

For each j in a nonempty set J of other vertices choose linearly independent
maps

    z_(j,1),...,z_(j,p_j): S_j -> P,         p_j>=1.

Define the socle-row controller

    M_j = coker(S_j --(z_(j,1),...,z_(j,p_j))--> P^(p_j)),
    M   = direct-sum_(j in J) M_j.                           (2)

These controllers form a semibrick. Put

    f=e+sum_(j in J)e_j,       C=fAf,       P'=eC,
    d_j=dim Hom_C(S_j,P').                                  (3)

The chosen maps remain independent socle maps over C, so d_j>=p_j. Then

    T_A(M) is cocompact
       iff T_A(M) is functorially finite
       iff p_j=d_j for every j in J.                        (4)

If any p_j<d_j, the reduced torsion class over C has infinitely many upper
canonical labels over **every field**. The proof constructs them over
k[t]/(g) for every monic irreducible g, not just at scalar parameters.

When the selected rows already span the entire socle of P over A, the
finite opposite generator is particularly simple:

    N=P direct-sum (direct-sum_(l!=e) S_l),
    T_A(M)^perp=F_A(N).                                     (5)

In this case an explicit finite Q satisfies T_A(M)=Fac Q and

    dim Q <= (dim P)(dim P-1).                              (6)

Thus (5) really is a compatible finite pair, but not a counterexample:
its torsion class is functorially finite. Partial rows instead leave
finite objects in the common Hom-orthogonal category, followed by an
infinite upper boundary. This closes a controller mechanism on genuinely
cyclic algebras, rather than merely adding cycles in a source–sink middle.

## 1. The row modules and their Hom test

Because j!=e, Hom_A(P,S_j)=0. Any map M_j->M_l therefore lifts uniquely to
a map P^(p_j)->P^(p_l). By (1), the lifted map is a scalar matrix. For j!=l
it must kill the j-socle row, and independence of the z_(j,r) makes it zero.
For j=l it must take that row to a scalar multiple of itself; independence
makes its matrix the same scalar times the identity. Hence

    End(M_j)=k,                Hom(M_j,M_l)=0 for j!=l.       (7)

The defining short exact sequence gives, for every X,

    0 -> Hom(M_j,X) -> (Xe)^(p_j)
       --phi_j--> Hom(S_j,X) -> Ext^1(M_j,X) -> 0,           (8)

where phi_j composes the p_j maps P->X with the chosen socle maps and
sums them. Thus M^perp is exactly the class where every phi_j is injective.
No Ext-two vanishing is used.

## 2. Why the relevant socle is the corner socle

Restrict each row to C=fAf and form M'_j by the same cokernel over C.
Induction L=- tensor_C fA is right exact, L(P')=P, and the induced row has
image the original simple S_j: its entries were in soc_A(P), so adjoining
paths cannot enlarge that image. Therefore

    L(M'_j)=M_j,
    M^perp = E^(-1)((M')^perp),             E(X)=Xf.          (9)

The torsion-free form of Claim 70 preserves and reflects finite generation
and functorial finiteness for this inverse image. It suffices to work over
C. Its only vertices are e and J. The socle of P' has no S_e summand:
P'e=k, and such a summand would contain the generator and make P' simple,
contrary to the existence of the chosen rows. Consequently

    soc(P') = direct-sum_(j in J) S_j^(d_j).                 (10)

This is why (4) uses d_j from the **corner**, not just the original socle.
Deleting vertices can reveal additional socle vectors in P'. Independently,
(8) and Claim 115 show that every omitted ordinary simple S_l, l not in
J union {e}, is an upper label of T_A(M). This agrees with the canonical
corner descent, but (9) does not require prior bicompactness.

## 3. Full socle rows give an explicit finite pair

Work for now over an algebra satisfying (1), with rows covering every
simple type and every multiplicity in soc(P). For X consider the natural
projective evaluation

    ev_X: (Xe) tensor_k P -> X.                              (11)

Its restriction to the socle of its domain is exactly the collection of
maps phi_j in (8). A map from a finite-length module is injective precisely
when it is injective on its socle. Hence

    F=M^perp={X : ev_X is injective}.                        (12)

Because tensoring over k and evaluation at e are exact, this condition is
closed under submodules and extensions. It holds for P and for all S_l
with l!=e. Conversely an X satisfying it has an exact sequence

    0 -> P^(dim Xe) -> X -> Y -> 0,         Ye=0.

The quotient Y is filtered by the other ordinary simples. This proves (5)
and the compatibility Hom(M,N)=0. In particular the pair is bicompact.
It remains important to prove functorial finiteness, not infer it from
bicompactness.

By (5), its torsion half has the elementary description

    T = {X in Gen P : Hom(X,P)=0}.                           (13)

Indeed vanishing of Hom(X,S_l) for l!=e says that the top of X is supported
at e, equivalently X is generated by P. The other summand of N supplies
the remaining vanishing.

For each l!=e, put q_l=dim Hom(P_l,P)=dim Pe_l, choose a basis h_(l,r) of
that Hom space, and define

    Q_l=coker(P_l --(h_(l,1),...,h_(l,q_l))--> P^(q_l)),
    Q=direct-sum_(l!=e, q_l>0) Q_l.                          (14)

The restriction map Hom(P^(q_l),P)->Hom(P_l,P) is an isomorphism. Thus
Hom(Q_l,P)=0; since Q_l is generated by P, it belongs to T.

Here is a direct proof that every X in T is a quotient of a sum of copies
of Q. Take its projective cover P^n->X with kernel K. Its e-component is
an isomorphism, so Ke=0. Fix bases p_(l,r) of Pe_l. Write each element of
K e_l in the tensor form

    u=sum_r p_(l,r) tensor v_r,       v_r in k^n.

The scalar matrix with columns v_r defines P^(q_l)->P^n. Its composition
with the row map from P_l in (14) has image in K, because the image of its
projective generator is u. It therefore induces a map Q_l->X.

Let V_K be the span in k^n of all these coefficient vectors, over all u
and l. If V_K were proper, a nonzero linear functional annihilating it
would define a map P^n->P killing K. It would descend to a nonzero map
X->P, contrary to (13). Thus V_K=k^n. Finitely many of the constructed
maps from Q_l span Xe, and hence generate X as a module. Their sum is
epic. We have proved

    T=Fac Q.                                                (15)

A torsion class of the form Fac of a finite module is functorially finite.
The dimension estimate (6) follows by summing

dim Q_l<=q_l dim P and sum_(l!=e)q_l=dim P-1.

Applying this argument to C in Section 2 proves the positive half of (4).
Claim 70 transports functorial finiteness back to A. In fact induction of
the corner generator in (14) also gives a finite quotient generator: for
X in the lifted torsion class, X is generated by Xf, Xf belongs to the
corner torsion class, and L(Xf)->X is epic.

## 4. A missing socle direction gives scalar upper labels

Continue over the corner C, and abbreviate P' to P. Suppose some
p_j<d_j. Let I_j be the injective hull of S_j, and put

    H=direct-sum_(j in J) I_j^(p_j).

Choose a map soc(P)->soc(H) taking the selected z_(j,r) to the respective
coordinate basis of S_j^(p_j). Its values on the remaining socle vectors
are free. Injectivity of H extends this prescribed map to a map

    b:P->H,          U=im b.                                (16)

Then soc(U)=soc(H), since the selected socle images already span soc(H).
Also Ue=k: it is a nonzero quotient of P and P e=k. Every endomorphism of U
is determined by its scalar value at e, because U is generated there.
Thus U is a brick. Equation (8) is an isomorphism for every j, giving

    Hom(M,U)=Ext^1(M,U)=0.                                  (17)

Every nonzero proper quotient V of U is in Fac M. Its kernel meets
soc(U), so contains a nonzero vector of some S_j^(p_j). Express that
vector as a nonzero scalar combination of the selected socle images.
The corresponding scalar row P^(p_j)->V kills the defining S_j in (2),
and thus factors through M_j. Some coefficient is nonzero, so this map is
epic: V is generated by its one-dimensional e-component. Claim 115 now
makes U an upper canonical label.

Vary the value of one unused socle vector z_* of type j as
lambda times the first selected coordinate of that type, while fixing all
other values. Distinct lambda give distinct kernels on soc(P), hence
distinct kernels in P. Quotients of P with one-dimensional e-component
are isomorphic only if their kernels agree: an isomorphism takes the
projective generator to a nonzero scalar multiple of itself. Thus the
U_lambda are pairwise nonisomorphic upper labels. This already proves
noncocompactness over every infinite field.

## 5. Closed points, including finite fields

To keep the full arbitrary-field scope, fix extensions b_0,b_1:P->H of
the following two socle maps. The first is the chosen-coordinate map in
Section 4, with all unused coordinates zero. The second takes z_* to the
first coordinate of its type and kills all other socle basis vectors.
For a finite vector space G and T in End_k(G), set

    U(T)=im(b_0 tensor 1_G + b_1 tensor T : P tensor G -> H tensor G).
                                                                    (18)

Its e-component is G, because the chosen socle coordinates prevent any
source vector from being killed. Its socle is soc(H) tensor G. Each phi_j
is still an isomorphism. A module map U(T)->U(T') is determined by a map
g:G->G' at e. The selected socle coordinates force the same g on every
socle copy. The unused coordinate z_* then forces g T=T' g. Conversely,
that equation makes 1_H tensor g carry the image in (18) into U(T'). Thus

    Hom_C(U(T),U(T')) = Hom_(k[t])((G,T),(G',T')).             (19)

This does not assert that the image functor (18) is exact in general;
full faithfulness and the following kernel argument suffice.

Suppose (G,T) is simple over k[t]. Then U(T) is a brick. If K is a
submodule of U(T) with Hom(M,K)=Ext^1(M,K)=0, (8) identifies its socle of
type j with (Ke)^(p_j) in G^(p_j), for every j. Acting on Ke by the unused
socle vector z_* shows that Ke is T-invariant. Hence Ke=0 or Ke=G.
In the first case the entire socle of K is zero, since K is a submodule
of H tensor G, so K=0. In the second case K contains the e-component
which generates U(T), so K=U(T).

For any nonzero map U(T)->Y with Hom(M,Y)=0, the kernel lies in this
Hom/Ext perpendicular by the long exact sequence. The map is therefore
monic. As in Claim 115, this forces every proper quotient of U(T) into
T(M), and makes U(T) an upper label.

Take G=k[t]/(g) with T multiplication by t for each monic irreducible g.
There are infinitely many such g over every field. Formula (19) gives
pairwise nonisomorphic upper labels with endomorphism field k[t]/(g).
This completes the negative half of (4), including finite fields.

## 6. Cyclic fixtures and the corner-growth warning

The [verification manifest](../../../results/brick-semibrick-bicompact/socle-row-controllers.md)
records the exact finite scope. There are eight base algebras: seven have
oriented cycles, including looped and nonmonomial cases; the three-arrow
Kronecker algebra is a control. Full and partial rows are checked, as are
two omitted-vertex examples. Over each of Q,F_2,F_3 the complete run checks
15 specifications, including eight full-socle finite pairs and seven
infinite-boundary fixtures. It checks 48 lower controllers in those
specifications, six original controllers for the corner comparisons, and
63 upper modules. The proofs above, not these checks, establish (4).

The corner-growth example has arrows a,b:0->1, c:1->2 and ac=0. Its
cyclic version adds d:2->0 and kills all length-three paths. In both,
P=e_0 A has just one S_1 in its socle, generated by a, as well as an S_2
socle component. With J={1} and p_1=1, the controller is the brick supported
on the b,c path. After taking the corner on 0,1, both a and b are socle
vectors of P'. Thus d_1=2>p_1: using the original socle multiplicity would
incorrectly call the row full. In the cyclic version the corner has a
return arrow t=cd, with all products of two corner arrows zero.

The acyclic example is also the established failure of closure of left
finite semibricks under subsets in Asai, *Semibricks*, arXiv:1610.05860v5,
`source/arxiv-source.tex`, lines 754–755 and Example `MS_ex`, 4027–4111.
That literature observation was used to reject a shortcut, not to infer
our new criterion. A subset of a left finite semibrick need not itself be
left finite.

## Research consequence and a scope correction

These are finite Hom controllers with explicit cyclic tests, and their
compatibility is settled rather than merely sampled. The full-socle pair
(5) always exists but is functorially finite. Leaving a direction within
a retained socle multiplicity space forces the infinite opposite boundary.
For the direct full/partial tests, those upper modules also satisfy
Hom(U,N)=0, so they are explicit finite witnesses against completing the
partial pair with the proposed N in (5).

The scalar-endomorphism hypothesis is essential to this proof: it gives
both the simple controller calculation and the exact evaluation in (11).
It does not rule out arbitrary cyclic constructions. Controllers using
several interacting projectives, projectives with nontrivial local
endomorphism rings, or presentations with nonsemisimple kernels remain
outside this criterion.

A load-bearing wording in the ledger also needed narrowing. Claim 100
says that a canonical brick whose **homogeneous wide category is not
functorially finite** has at least two self-extension directions. It does
not say that every canonical label of an Asai counterexample has that
property. Rigid labels and finite homogeneous blocks must not be discarded
from a cyclic finite-pair search merely by quoting Claim 100.

No source conjecture has been refuted, and the counterexample goal remains
active and unachieved.

## Canonical implications

- Record the scalar-projective socle-row criterion and explicit finite
  generator. It is independent of the previously classified interfaces:
  its hypothesis allows cycles through every vertex, but restricts the
  distinguished projective and the chosen presentations.
- Correct the ledger's overstatement of the self-extension restriction.
- Continue outside the scalar-corner/simple-kernel controller mechanism;
  the new obstruction is not a prohibition on arbitrary cyclic algebras.
