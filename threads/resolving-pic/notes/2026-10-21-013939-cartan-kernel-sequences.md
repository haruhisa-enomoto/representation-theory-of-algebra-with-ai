# Cartan factorizations and the remaining kernel pairing

Date: 2026-10-21T01:39:39+09:00
Agent: /root/tensor_goodness; integrated by /root

Status: proved/agent; not independently audited or owner-checked.
The two short exact Grothendieck presentations and the perfect Hom
pairing are inputs from the [Hom-pairing construction](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md), not independently
audited here. This note gives kernel sequences and a sharp description
when one Cartan matrix is nonsingular. It does not prove counting.

## Maps and adjunction identities

Let (C,V) be a complete hereditary pair in finite modules over an
Artin R_0-algebra A, with basic core T. Set

    B=End_A(T)^op,       p=s(A),       i=|T|=s(B),
    X=K_0(C),           Y=K_0(V),     r=(p+i)/2.

The groups X and Y are free of rank r. The pairing

    h(x,y)=length_{R_0} Hom_A(x,y)

is interpreted additively and is rationally perfect.

Let L_A=Z^p and L_B=Z^i, in the corresponding projective/simple
orderings. Name the eight homomorphisms as follows:

    P:L_A->X,       P(e_a)=[P_a],
    J:L_A->Y,       J(e_a)=[D Hom_A(P_a,A)],
    R:L_B->X,       R(e_j)=[T_j],
    S:L_B->Y,       S(e_j)=[T_j],

    f:X->L_A,       f(x)=[x]_A,
    g:Y->L_A,       g(y)=[y]_A,
    u:X->L_B,       u(x)=[DT tensor_A x]_B,
    v:Y->L_B,       v(y)=[Hom_A(T,y)]_B.

All tensor and Hom functors above
are exact on the indicated categories, as supplied by the established
good-Wakamatsu counter-pair.

Let D_A and D_B be the positive diagonal simple division-length
matrices used in the Hom-pairing theorem. The adjunction identities are

    h(Pa,y)=a^t D_A g(y),       h(x,Ja)=a^t D_A f(x),             (1)
    h(Rb,y)=b^t D_B v(y),       h(x,Sb)=b^t D_B u(x).             (2)

The two short exact sequences are

    0 -> L_B --(R,-S)--> X+Y --(f,g)--> L_A -> 0,                (3)
    0 -> L_A --(P,-J)--> X+Y --(u,v)--> L_B -> 0.                (4)

Write C_A and C_B for the projective Cartan matrices. Then

    C_A=fP,           C_A^I=gJ,
    C_B=vS,           C_B^I=uR,                                 (5)

where the superscript I denotes the corresponding injective Cartan
matrix. In particular D_A C_A^I=C_A^t D_A, and the same identity
holds over B.

## Four integral kernel--cokernel sequences

Projection onto the two factors of (3) and (4) gives the following
exact sequences of abelian groups:

    0 -> ker S --R--> X --f--> L_A -> coker S -> 0,              (6)
    0 -> ker R --S--> Y --g--> L_A -> coker R -> 0,              (7)
    0 -> ker J --P--> X --u--> L_B -> coker J -> 0,              (8)
    0 -> ker P --J--> Y --v--> L_B -> coker P -> 0.              (9)

For example, if f(x)=0, exactness of (3) expresses (x,0) uniquely
as (Rb,-Sb). Thus b lies in ker S and Rb=x. Moreover, (3)
identifies the quotient L_A/f(X) with Y/S(L_B): represent an
element of L_A by (x,y) and send its class modulo f(X) to the
class of y modulo S(L_B). Changing the representative by
(Rb,-Sb) does not change that class. This proves (6). The same
argument proves the other sequences.

In particular these are integral isomorphisms of kernels and
cokernels, not only rank equalities:

    ker f ~= ker S,       coker f ~= coker S,
    ker g ~= ker R,       coker g ~= coker R,
    ker u ~= ker J,       coker u ~= coker J,
    ker v ~= ker P,       coker v ~= coker P.                   (10)

Possible finite torsion in the cokernels is retained.

Over Q, the adjunction identities also give

    rank P=rank g,        rank J=rank f,
    rank R=rank v,        rank S=rank u.                         (11)

Thus ambient numerical kernels are dual to missing projective or
injective class directions. For example, ker g is the annihilator
of image P, and ker f is the annihilator of image J. Claiming that
projective classes span X is therefore the additional assertion
that g is rationally injective, not a consequence of perfectness
of h.

## The transverse pairing controlling the B-Cartan kernel

All vector spaces in the rest of this section are rationalizations.
Put

    K_P=ker P,          K_J=ker J,
    a=dim K_P,         b=dim K_J.

Define a bilinear pairing

    kappa:K_P x K_J -> Q,
    kappa(z,w)=h(Pw,Jz)=z^t D_A C_A w.                           (12)

Although C_A z=0 for z in K_P, z occurs in the first argument of
the matrix expression in (12). Likewise w in K_J supplies a
weighted left-null vector of C_A but occurs in its second
argument. Thus the pairing need not vanish. Write t=rank kappa.

There is a short exact sequence

    0 -> ker S -> ker C_B -> ker(kappa:K_P->K_J^*) -> 0.         (13)

The map in the middle is the following explicit one. For
z_B in ker C_B, equation C_B=vS gives S z_B in ker v.
By (9), there is a unique z in K_P with

    Jz=S z_B.

Send z_B to z.

Its kernel is exactly ker S. Its image consists of those z in
K_P for which Jz lies in image S. By (2) and perfectness of h,

    image S = annihilator in Y of ker u.

By (8), ker u=P(K_J), with P injective on K_J. Therefore
Jz lies in image S exactly when

    h(Pw,Jz)=0 for every w in K_J.

This is precisely the kernel of kappa in (13), proving exactness
and surjectivity.

Taking dimensions gives the exact formula

    nullity C_B
       = (i-p)/2 + dim K_P + dim K_J - rank kappa.               (14)

Indeed, (11) gives

    dim ker S=dim ker f
             =r-rank J=r-p+dim K_J,

and (13) supplies the remaining dim K_P-rank kappa.

The integral version of the first step is

    0 -> ker S -> ker C_B --S--> ker v intersect image S -> 0.

One must not replace the intersection condition by vanishing of
kappa integrally without controlling saturation of image S.
Equations (6)--(9) are integral; (12)--(14) are asserted over Q.

Formula (14) separates two effects that an ambient Cartan-rank
bound alone does not distinguish: relations among projective or
injective classes in the exact categories, and the pairing
between those two kinds of relation. It does not force the count
difference to vanish.

## Nonsingularity on A identifies the entire remaining defect

Assume now that C_A is nonsingular over Q. Then C_A^I is
nonsingular as well. From (5),

    P,J are injective,        f,g are surjective.

Equations (6)--(9) consequently give

    R,S are surjective,       u,v are injective.

In particular C_B=vS has rank r. Hence

    rank C_B=(p+i)/2,
    nullity C_B=(i-p)/2,       i>=p.                            (15)

Thus every possible count defect in this case is exactly twice
the nullity of the other Cartan matrix. Goodness does not, by the
arguments here, force this nullity to be zero.

There is additional structure on this kernel. Set

    K=ker C_B=ker S,
    L=ker(C_B^t D_B)=ker R.                                    (16)

The equalities use injectivity of v, the first identity in (2),
and surjectivity of S. They identify the right kernel and the
weighted left kernel of C_B as subspaces of the same Q^i.
Because (R,-S) is injective,

    K intersect L=0.                                          (17)

Moreover the pairing

    K x L -> Q,
    (z,w) |-> z^t D_B C_B w=h(Rz,Sw)                           (18)

is perfect.

To prove this, the restriction of h to image P x image J is
perfect: its matrix is a transpose of D_A C_A, which is
nonsingular. The adjunction identities give orthogonal
decompositions

    X=image P direct-sum ker f,
    Y=image J direct-sum ker g.

Perfectness of h on X x Y therefore makes its restriction to
ker f x ker g perfect. By (6)--(7), R identifies K with ker f,
and S identifies L with ker g. This is exactly (18).

Consequently the remaining singularity is not an arbitrary
common nullspace. It consists of disjoint right and weighted
left kernels of equal dimension, paired nondegenerately by
the reverse Cartan form.

For example, either of the following additional conditions on
C_B would force equality of the counts in the nonsingular-A
case:

* its right kernel equals its weighted left kernel;
* the pairing (18) is identically zero.

Indeed, (17) or perfectness of (18), respectively, then forces
K=L=0. These are sufficient extra linear-algebra hypotheses;
neither is proved to follow from goodness.
In the first condition the precise matrix is D_B C_B: its
right kernel is K and the kernel of its transpose is L.
Thus symmetry of D_B C_B is one sufficient instance. No
unweighted transpose identification is being used over a
general Artin base.

## Scope of the obstruction

No nonsingularity-transfer theorem has been established. In the
nonsingular-A case, such a transfer would settle counting for
that case by (15). The exact obstacle is the possible nonzero
pair (K,L) in (16)--(18).

No categorical exclusion of this paired kernel has been obtained from
these identities. The additional module-theoretic or approximation
input needed to eliminate it remains open.

The new information here is the integral comparison (6)--(10),
the rational kernel sequence (13), and the explicit transverse
pairing in the nonsingular specialization. These are structural
constraints and a precise location of the remaining obstruction,
not a resolution or a counterexample to resolving PIC.

## Canonical implications

The ambient numerical kernels and core/projective class relations are
compared integrally by (6)--(10). If A has nonsingular Cartan matrix,
the complete-pair count discrepancy is exactly twice the nullity of
Cartan(B), with the disjoint perfectly paired kernels described above.
This refines the exact-rank theorem. It gives a sufficient counting
criterion under an additional kernel condition on B, without proving
that condition or nonsingularity transfer from goodness.
