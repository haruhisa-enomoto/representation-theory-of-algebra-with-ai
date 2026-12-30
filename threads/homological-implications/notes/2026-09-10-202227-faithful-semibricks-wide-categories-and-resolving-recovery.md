# Faithful semibrick framing and its wide category of finite-pd modules

Date: 2026-09-10T20:22:27+09:00
Agent: /root, with /root/fresh_arc_route, /root/fresh_gsc_route, and /root/fresh_nakayama_route
Status: proved/agent; independently audited
Scope: arbitrary fixed field k, nonzero finite-dimensional k-algebras, finite LEFT modules

## 1. The fixed algebra and the statement

Let A be a nonzero finite-dimensional k-algebra. There is one algebra

    Lambda = [[H,0],[W,A]],
    H = k(0 ---> 1), with THREE parallel arrows,
    W = A tensor_k e_0 H,                                      (1)

with

    dim_k Lambda = 2 dim_k A + 5,
    Z(Lambda)=k,
    findim_left Lambda = max(1,findim_left A).                  (2)

For any finite or countably infinite sequence of nonzero finite
left A-modules M_i, there are faithful Lambda-modules N_i with

    End_Lambda(N_i)=k,
    Hom_Lambda(N_i,N_j)=0 for i != j,
    pd_Lambda N_i=max(1,pd_A M_i),                             (3)

where the last equality includes infinite projective dimension.
Each N_i has regular grade exactly one. The algebra in (1) is
independent of the sequence, the module dimensions and the numbers
of generators.

If all M_i have finite pd, set S={N_i} and let W_S=Filt(S) consist
of the modules with a finite filtration whose factors belong to S.
Then W_S is a length wide subcategory of mod Lambda, with simple
objects precisely S. All its objects have finite AMBIENT projective
dimension. Every nonzero object is faithful and has regular grade
exactly one. For every two nonzero E,F in W_S,

    dim_k Ext_Lambda^1(E,F) >= t_E t_F > 0,                   (4)

where the H-restriction of E has dimension vector (t_E,t_E).
Thus W_S has no nonzero projective or injective objects in its own
exact structure. No assertion identifies its higher intrinsic Ext
groups with ambient Ext groups.

In particular, if findim_left A is infinite, one may arrange that
the ambient projective dimensions of the SIMPLE objects of this
single length wide category are unbounded, although every object
of that category has finite ambient pd. This is an exact conditional
reduction of FDC, not a proof that such an A exists or cannot exist.

## 2. Actual projective-dimension comparison

Use right-to-left path multiplication, so left H-representations
have their three arrow maps from vertex 0 to vertex 1. Put e=e_0.
Since no nontrivial path ends at 0, the RIGHT projective eH is ke.
The A-H bimodule W is free of rank one on the left and projective
on the right. In particular W tensor_H X=A tensor_k eX.

A left Lambda-module is a triple E=(X,U,phi), where phi is an
A-linear map W tensor_H X -> U. Write

    i(U)=(0,U),
    F(X)=(X,W tensor_H X,id).

The functor i is exact and preserves projectives. Restriction to
the A corner is exact and also preserves projectives: it sends
F(P) to W tensor_H P, which is A-free, and sends i(Q) to Q.
Consequently pd_Lambda i(U)=pd_A U, including infinity.

The functor F is exact because W_H is projective and preserves
projectives by induction. Restriction to H is exact and preserves
projectives as well. Thus pd_Lambda F(X)=pd_H X <= 1.

For EVERY triple, without any condition on phi, there is the exact
sequence

    0 -> i(W tensor_H X)
      -> F(X) direct_sum i(U) -> E -> 0.                     (5)

Its A-corner maps are z |-> (z,-phi(z)) and
(z,u) |-> phi(z)+u. The H-corner final map is id_X. These maps
satisfy the actual structure-map equations for Lambda-morphisms.
The kernel is Lambda-projective, since W tensor_H X is A-free.
It follows that

    max(pd_H X,pd_A U) <= pd_Lambda E
                      <= max(1,pd_A U),                     (6)

where the upper assertion is needed only when pd_A U is finite.
If pd_A U is infinite, restriction proves pd_Lambda E is infinite.
Thus E has finite pd precisely when U does. These bounds give
the upper bound in (2). The modules i(U), together with a module
F(X) of pd one, give the lower bound, also when the supremum is
infinite.

For the center assertion, commuting with the two block idempotents
forces a central element to be diagonal. The center of H is k:
the vertex idempotents kill arrow coefficients and each arrow
equates the two remaining vertex scalars. A central element is
therefore (lambda 1_H,z_A). Its action on W requires
z_A w=lambda w; left faithfulness of W=A gives z_A=lambda 1_A.
This also proves that Lambda is connected.

## 3. A faithful semibrick over the three-arrow corner

For each integer r>=2, let J_r be the r-by-r matrix with ones on
the first superdiagonal and zeros elsewhere. Thus J_r e_i=e_(i-1)
for i>1 and J_r e_1=0. Define

    X_r=(k^r,k^r; I_r,J_r,J_r^t).                            (7)

These three matrices are linearly independent over every field,
including characteristic two and r=2. The two vertex scalars act
on different summands. Hence the action map H -> End_k(X_r) is
injective: X_r is a faithful H-module.

The following are actual identities, with E_ij the matrix units:

    I_r-J_r J_r^t=E_rr,
    J_r^(r-i) E_rr (J_r^t)^(r-j)=E_ij.                       (8)

Thus J_r and J_r^t generate Mat_r(k) as a unital algebra. An
endomorphism of X_r is a pair (S,T); compatibility with its first
arrow forces S=T, and the other arrows force this matrix to
commute with all of Mat_r(k). Therefore End_H(X_r)=k.

A morphism X_r -> X_s likewise has the same matrix on both
vertices, say B:k^r->k^s, satisfying

    B J_r=J_s B,    B J_r^t=J_s^t B.

Its kernel is invariant under all of Mat_r(k), and its image is
invariant under all of Mat_s(k). A nonzero B must therefore be
both injective and surjective. If r!=s this is impossible. Hence

    Hom_H(X_r,X_s)=0 for r!=s.                               (9)

The canonical cover at vertex 0 gives the actual minimal
H-projective resolution

    0 -> (H e_1)^(2r) -> (H e_0)^r -> X_r -> 0.              (10)

At vertex 0 the last map is the identity. At vertex 1 it is the
surjection (I_r,J_r,J_r^t):(k^r)^3 -> k^r, whose kernel has
dimension 2r. The kernel is supported at 1 and is contained in
the radical of the middle projective. It is nonzero, proving
pd_H X_r=1. In particular all framed modules below are
nonprojective.

## 4. Faithful framings and every pair of Hom groups

For each prescribed M_i put U_i=M_i direct_sum A. Choose distinct
integers r_i>=2 large enough for an A-generating tuple of U_i of
length r_i, and explicitly take one vector in this tuple to be
(0,1_A). Pad the remaining tuple with zeros if needed. Let

    phi_i:A^(r_i)=W tensor_H X_(r_i) -> U_i

be the resulting epimorphism, and define

    N_i=(X_(r_i),U_i,phi_i).                                 (11)

An endomorphism of N_i has H-component lambda id by (8). Its
A-component b satisfies b phi_i=lambda phi_i. Surjectivity of
phi_i forces b=lambda id. Thus End_Lambda(N_i)=k.

For i!=j a morphism N_i->N_j has H-component zero by (9), and
its A-component b satisfies b phi_i=0. Again the epimorphism
forces b=0. This proves both ordered Hom vanishings in (3).

The lower restriction U_i is faithful over A. If a triangular
element (h,w,a) annihilates N_i, its action on the upper component
gives h=0 because X_(r_i) is faithful. Its action on the lower
component gives a=0. Write w=b tensor e. Act on the source basis
vector designated for (0,1_A): its lower component is

    phi_i(b tensor x_j)=b(0,1_A)=(0,b).

Thus b=0, and N_i is faithful over Lambda. An arbitrary generating
tuple was not used in this argument; the specified regular-summand
generator is part of the construction.

By (6), (10), and U_i=M_i direct_sum A, the projective dimension
of N_i is max(1,pd_A M_i), including infinity. A projective-factor
endomorphism of a nonprojective ordinary brick must be zero:
otherwise it would be invertible and the brick would be a direct
summand of a projective. Therefore every N_i is also projective-free
and has stable endomorphism ring k. This extra observation is not
needed for the semibrick assertion.

## 5. The wide category and its ambient projective dimensions

For a semibrick S in an exact category, Enomoto's semibrick--wide
correspondence states that Filt(S) is a length wide subcategory
with simple objects precisely S. Here a semibrick is an arbitrary
SET of pairwise Hom-orthogonal bricks, and Filt uses finite
filtrations. There is no finite-cardinality or field hypothesis.
The exact source statement and proof are recorded in Section 8.
Apply it to the standard exact category mod Lambda and (11).

Suppose every M_i has finite pd. Then every N_i has finite pd by
(3), and finite-pd modules are closed under finite extensions.
More explicitly, a module E with filtration factors
N_(i_1),...,N_(i_l) satisfies

    pd_Lambda E <= max_j pd_Lambda N_(i_j) < infinity.        (12)

Only closure under extensions is used here; no closure of all
finite-pd modules under arbitrary submodules is asserted. Wide
closure gives kernels and cokernels of morphisms BETWEEN objects
of this particular category, whose objects already satisfy (12).

If findim_left A is infinite, choose M_i of finite, unbounded
projective dimensions. Then the simple objects N_i of W_S have
unbounded ambient pd. Conversely, any such wide category with
unbounded ambient finite pd already witnesses infinite little
finitistic dimension of its ambient algebra.

Thus, for each fixed field, FDC is equivalent to boundedness of
ambient finite pd in every category obtained by this construction.
Equivalently, it suffices to bound the ambient finite projective
dimensions of faithful grade-one bricks in each ONE semibrick
over every finite-dimensional algebra with center k. These are
universal statements involving an actual enlargement of A.
No same-algebra brick reduction or resolution of FDC follows.

## 6. Grade one throughout the wide category, and no relative projectives

First recall an elementary fact. If L is a faithful nonprojective
ordinary B-brick, then Hom_B(L,B)=0. Every composite L->B->L
is zero, because a nonzero such endomorphism would be invertible
and would split L off B. For f:L->B and m in L, compose f with
the map B->L, b |-> b m. This gives f(x)m=0 for every x,m.
Faithfulness forces f(x)=0. Apply this to every N_i.

The class Hom_Lambda(-,Lambda)=0 is extension-closed. Therefore

    Hom_Lambda(E,Lambda)=0 for every E in W_S.                (13)

Every nonzero E in W_S has a faithful submodule N_i as the first
nonzero step of a filtration, so E itself is faithful.

Restrict an S-filtration of E to H. Its restriction X_E has equal
vertex dimensions t_E>0, namely the sum of the r_i of the factors.
The first arrow of X_E is invertible: this property holds on the
factors and is preserved by extensions, by the actual diagram of
the two short exact sequences of vertex spaces. It follows that

    Hom_H(X_E,H e_1)=0.

For any H-module X with dimension vector (t,t) and invertible
first arrow, the same cover as in (10) gives

    0 -> (H e_1)^(2t) -> (H e_0)^t -> X -> 0.                (14)

Indeed the first arrow alone makes the lower-corner cover onto.
Since Hom_H(H e_0,H e_1)=0, (14) gives

    Ext_H^1(X,H e_1)=k^(2t).                                 (15)

Put J=F(H e_1)=(H e_1,0); it is an actual summand of the left
regular Lambda-module. All Hom and Ext from any old-corner module
i(U) to J vanish, as follows from its old-corner projective
resolution. In particular Hom_Lambda(i(W tensor_H X),J)=0.
Applying Hom_Lambda(-,J) to (5) and using induction-adjunction
therefore gives the actual vector-space isomorphism

    Ext_Lambda^1(E,J)=Ext_H^1(X_E,H e_1)=k^(2t_E).            (16)

Together with (13), this proves that every nonzero E in W_S has
regular grade exactly one.

For arbitrary E=(X_E,U_E,phi_E) and F=(X_F,U_F,phi_F), applying
Hom_Lambda(-,F) to (5) and using its projective kernel gives an
epimorphism

    Ext_Lambda^1(E,F)
      -> Ext_H^1(X_E,X_F) direct_sum Ext_A^1(U_E,U_F).         (17)

These identifications use actual projective resolutions for the
two exact projective-preserving functors F(-) and i(-).
In the three-arrow hereditary algebra the Euler identity is

    dim Hom_H(X,Y)-dim Ext_H^1(X,Y)
      = dim X_0 dim Y_0 + dim X_1 dim Y_1
        -3 dim X_0 dim Y_1.

It follows directly as well by applying Hom_H(-,Y) to (14).
For X_E and X_F it equals -t_E t_F. Hence

    dim Ext_H^1(X_E,X_F)
      =dim Hom_H(X_E,X_F)+t_E t_F >= t_E t_F.

This proves (4). In particular Ext_Lambda^1(E,E)>0 for every
nonzero E in W_S. Since W_S is full and extension-closed, its
Yoneda Ext^1 agrees with the ambient Ext^1: every extension
middle term is again in W_S, with the same equivalence of
extensions. Therefore it has no nonzero projective or injective
objects. When S is infinite, it also has no single object that
generates it: a finite-length object has only finitely many simple
composition factors, and has no nonzero map to a simple outside
that finite set.

This category is not asserted to be mod B for a finite-dimensional
B. The conclusion concerns ambient finite pd, despite the lack of
relative projectives or injectives. No assertion identifies higher
intrinsic Ext with ambient Ext or claims self-orthogonality of its
objects; (4) explicitly rules out rigidity.

## 7. Resolving closure recovers the original modules

### 7.1. Recovery by an actual extension

Retain the notation of Sections 1--6:

    Lambda=[[H,0],[W,A]],  W=A tensor_k e_0H,
    i(U)=(0,U),  F(X)=(X,W tensor_H X,id),
    N_i=(X_i,U_i,phi_i),  U_i=M_i direct_sum A.

The H-module X_i has dimension vector (r_i,r_i), and phi_i is
the chosen epimorphism A^(r_i)->U_i. A resolving subcategory means
a full subcategory containing all finite projectives and closed
under extensions, kernels of epimorphisms between its objects,
and direct summands.

For every Lambda-module E=(X,U,phi), its actual exact sequence is

    0 -> i(W tensor_H X)
      -> F(X) direct_sum i(U) -> E -> 0.                     (R1)

The A-corner maps are z |-> (z,-phi(z)) and
(z,u) |-> phi(z)+u; the final H-corner map is id_X. The first
term is projective, since W tensor_H X=A tensor_k e_0X is A-free.

Therefore ANY resolving subcategory containing E contains both
F(X) and i(U): it contains the kernel and quotient of (R1), hence
the middle term by extension closure, and then its two direct
summands. In particular a resolving subcategory containing N_i
contains i(M_i) and F(X_i). This does not require phi to be
surjective, finite pd, a derived quotient, or an inverse syzygy.

### 7.2. The exact old-corner intersection

Let the family be nonempty, let S={N_i}, and put

    R=res_Lambda(S),
    C=res_A({M_i}),

where res denotes the smallest resolving subcategory containing
the indicated modules. Since Filt(S) is contained in every
extension-closed category containing S,

    res_Lambda(Filt(S))=R.

There is an exact equality of full subcategories

    R intersection i(mod A)=i(C).                            (R2)

Indeed Section 7.1 gives i(M_i) in R. The functor i is exact,
preserves projectives, and preserves direct summands and kernels.
Consequently i(C) is contained in R.

For the reverse inclusion, lower-corner restriction

    rho:mod Lambda -> mod A,  (X,U,phi) |-> U

is exact and preserves projectives. On an induced H-projective
F(P), its value W tensor_H P is A-free; on an old-corner
projective i(Q), its value is Q. Hence rho^(-1)(C) is a resolving
subcategory of mod Lambda. It contains N_i because
rho(N_i)=M_i direct_sum A belongs to C. Thus R is contained in
rho^(-1)(C), and i(U) in R implies U in C. This proves (R2).

In fact rho restricts to an exact functor R->C with exact section
i:C->R and rho i=id_C. Thus rho(R)=C, and the original category
is recovered through actual ordinary modules and module maps.
No complete description of the other triples in R is asserted.

### 7.3. The finite-pd consequence is the original bound

Suppose all M_i have finite pd, and put

    b=sup_i pd_A M_i in {0,1,2,...,infinity}.

Resolving closure stays inside finite-pd modules. If b is finite,
the class of modules of pd at most b is resolving: extension
closure is standard, and a short exact sequence 0->K->B->D->0
gives pd K <= max(pd B,pd D-1). Therefore

    sup{pd_A U: U in C}=b,
    sup{pd_Lambda E: E in R}=max(1,b).                       (R3)

The first upper bound follows from that resolving closure, and
the lower bound from the generators. The second follows in the
same way from pd_Lambda N_i=max(1,pd_A M_i). When b is infinite,
the generators themselves supply both unbounded suprema. Every
individual module in either category still has finite pd, since
the finite-pd class is resolving and contains the generators.

Thus passing from the faithful semibrick's wide category to its
resolving closure restores the old-corner resolving category
exactly, and introduces no new boundedness assertion for FDC.
It does not discard the original modules through a syzygy shift:
the ordinary projective-kernel extension (R1) already recovers them.

## 8. Source, provenance, and verification scope

The three-arrow construction, faithful semibrick formulation, and
filtered-object grade and Ext refinements were proposed by /root.
/root/fresh_arc_route independently derived and wrote Sections 1--6;
/root/fresh_gsc_route independently audited their full exact text.
/root/fresh_nakayama_route also checked the matrix-unit and mixed-Hom
arguments and supplied the faithful-brick regular-Hom lemma.
/root/fresh_arc_route supplied the resolving-intersection argument in
Section 7; /root and /root/fresh_gsc_route independently checked its
actual extensions and full categorical statement. The complementary
minimal-syzygy formulas are proved in the [fixed two-arrow note](2026-09-10-202227-fixed-kronecker-framing-and-finite-projective-dimension.md).

The source used for the arbitrary-set semibrick--wide correspondence is:

Haruhisa Enomoto, *Schur's lemma for exact categories implies abelian*,
Journal of Algebra 584 (2021), 260--269,
DOI 10.1016/j.jalgebra.2021.05.017,
[arXiv:2002.09241v1](https://arxiv.org/abs/2002.09241v1).
The existing local versioned source is
`references/items/arxiv/2002.09241v1/source/arxiv-source.tex`.
Lines 293--321 give the exact-structure conventions, arbitrary-set
semibricks, and finite Filt; lines 333--355 state the wide correspondence;
lines 424--470 prove the map-from-a-brick lemma; lines 471--546 prove
that Filt(S) is length wide with simples exactly S. These source ranges
were read and matched to the present arbitrary-field and countable-set
scope. The proof proceeds by induction on individual finite filtrations
and does not require that S be finite.

All algebra and module arguments here are symbolic. No computational
engine or finite census is used. Publication novelty is not asserted.

## Canonical implications

HI134 records this faithful-semibrick reduction, the wide category's
exact first-Ext properties, and recovery of the old resolving category.
The resulting FDC equivalence changes the algebra; it supplies no
uniform projective-dimension bound and no counterexample to FDC.
The absence of relative projectives or injectives alone is compatible
with bounded ambient projective dimension: one may already take A=k.
