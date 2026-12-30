# Unique minimum projective quotients can have dependent exact classes

Date: 2026-10-21T04:07:01+09:00
Agent: /root/ar_boundary (construction); /root (integration)
Status: proved/agent; not independently audited or owner-checked.
Scope: every field k; finite left modules over an explicitly defined
finite-dimensional endomorphism algebra.

This construction refutes the following proposed strengthening of the
minimum-quotient lemma: if C is contravariantly finite resolving and X_a
is a minimum-length nonzero C-quotient of each indecomposable ambient
projective, then the classes [X_a] are rationally independent in K_0(C).
In the example each such quotient is unique up to isomorphism, so changing
the choices does not restore independence.

The example satisfies PIC: there are four projective and four injective
classes. Its exact Grothendieck group has rank four, while the selected
classes span rank three. Thus it does not refute the desired general
rank bound rank K_0(C)≥s(A).

## Six explicit modules

Let B be the path algebra of the oriented two-cycle

    1 → 2 → 1

modulo all paths of length three. A representation can be regarded as a
Z/2-graded vector space with an odd linear operator d satisfying d³=0.
We use left modules with the convention that the arrows act in the
displayed representation direction. Write [i,j,...] for a uniserial
module with those composition factors from top to socle.

The indecomposable modules are

    S_1=[1],       S_2=[2],
    X_1=[1,2],     X_2=[2,1],
    P_1=[1,2,1],   P_2=[2,1,2].

This list is exhaustive over every field: a homogeneous Jordan-chain
basis for the nilpotent odd operator decomposes any representation into
alternating chains of lengths one, two or three. There is one chain of
each length starting at each vertex. Such a chain has local endomorphism
ring and is indecomposable. The length-three chains are the
indecomposable projectives.

Both P_i are also ambient injectives. For example, the linear functional
on B that is one on each of the two paths of length two and zero on the
other path-basis elements gives a nondegenerate symmetric associative
bilinear form (a,b)↦t(ab). Thus B is symmetric.

Set

    Q=P_1⊕P_2⊕S_1⊕S_2.

## The exact structure and its two generating conflations

On the additive category mod B, declare an ambient short exact sequence
to be a conflation when it remains exact after both Hom_B(Q,−) and
Hom_B(−,Q). Denote the resulting exact category by E.

This is an exact structure. Indeed, the ambient short exact sequences
on which Hom_B(Q,−) is exact form an exact structure: lifting maps from
Q is preserved by pullback and pushout, by composition of deflations,
and by composition of inflations. For the last assertion, given nested
subobjects L⊆M⊆N, a map Q→N/L first lifts modulo N/M, and its remaining
map into M/L lifts to M. This proves the required lifting to N. The
dual argument treats Hom_B(−,Q). Their intersection satisfies the same
axioms. The underlying additive category remains idempotent complete.

There are conflations

    0 → X_2 → P_1⊕S_2 → X_1 → 0,                 (1)
    0 → X_1 → P_2⊕S_1 → X_2 → 0.                 (2)

Here is a direct description of (1). Give P_1 a homogeneous basis
e_0,e_1,e_2 in vertices 1,2,1, with d(e_0)=e_1,
d(e_1)=e_2 and d(e_2)=0. Give S_2 a basis s and X_1 a chain
x_0,x_1 in vertices 1,2. The epimorphism is

    e_0↦x_0,  e_1↦x_1,  e_2↦0,  s↦x_1.

Its kernel has basis e_1−s,e_2 and is X_2. This description works in
every characteristic. The sequence is nonsplit, since an isomorphism
P_1⊕S_2≅X_1⊕X_2 would contradict their distinct indecomposable
decompositions.

To check Hom_B(Q,−)-exactness, the P_i need no check because they are
ambient projective. Hom_B(S_1,X_1)=0, while Hom_B(S_2,X_1) is generated
by the socle inclusion, which lifts through the displayed S_2 summand.

To check Hom_B(−,Q)-exactness, the P_i need no check because they are
ambient injective. Hom_B(X_2,S_1)=0, while Hom_B(X_2,S_2) is generated
by the top quotient. That quotient extends to P_1⊕S_2: its restriction
from the projection onto S_2 sends e_1−s to −s and e_2 to zero.
Thus (1) is a conflation. Interchanging the two vertices proves the
same statements for (2).

Every summand of Q is projective and injective in E by the definition
of its conflations. The two displayed conflations supply deflations
from add Q to X_1,X_2 and inflations from X_1,X_2 into add Q. Identities
supply these for the other four indecomposables. Taking direct sums
therefore gives enough projectives and injectives, with finite
generator and cogenerator Q. Conversely, a projective splits its
deflation from add Q, and an injective splits its inflation into add Q.
Consequently

    proj E=inj E=add Q,
    |proj E|=|inj E|=4.

## The only nonzero admissible quotient of a Q-summand is itself

Let R be one of P_1,P_2,S_1,S_2. There is no deflation R→X_1 or R→X_2
in E.

An ambient epimorphism from such an R to X_1 must have R=P_1:
the simples are too short, and P_2 has the wrong simple top. Every map
P_1→X_1 is a scalar multiple of the canonical quotient. That quotient
does not lift the socle map S_2→X_1, since

    Hom_B(S_2,P_1)=0.

It is therefore not a deflation in E. The proof for X_2 is obtained by
interchanging the vertices.

Now let R→Y be any nonzero deflation in E. If Y had an X_i summand,
composition with the split projection to X_i would give the deflation
just excluded. The complete indecomposable list implies Y∈add Q.
Since Y is projective in E, this deflation splits. Since R is
indecomposable and Y≠0, it follows that Y≅R.

In particular the four Q-summands are exact-simple. The other two
indecomposables are exact-simple as well. The only possible nontrivial
ambient short exact sequence with middle object X_1 is

    0 → S_2 → X_1 → S_1 → 0.

It is not Hom_B(S_1,−)-exact, because Hom_B(S_1,X_1)=0. The statement
for X_2 is symmetric. Hence E has exactly six exact-simple classes,
namely all its indecomposable objects.

## A direct resolving realization

Put

    A=End_B(Q)^op,
    F=Hom_B(Q,−): E → mod A,
    C=the essential image of F.

The left A-action on Hom_B(Q,X) is precomposition. We spell out why
C is resolving with its inherited exact structure; no relative
equivalence or bridge theorem is needed.

First, F is fully faithful. The ordinary B-generator B=P_1⊕P_2 is a
summand of Q. An A-linear map α:F(X)→F(Y) restricts at its idempotent
to an End_B(B)-linear map Hom_B(B,X)→Hom_B(B,Y), hence is induced
there by a unique B-map f:X→Y. For g:Q→X and b:B→Q, linearity with
respect to endomorphisms of Q gives

    α(g)b=f g b.

Maps b:B→Q detect every element of Q, so α(g)=fg. This proves fullness;
faithfulness follows because B is a summand of Q.

By construction F sends every E-conflation to an A-short exact
sequence. Its image contains all projective A-modules, because
F(add Q)=proj A. It is summand closed, because F is fully faithful and
E is idempotent complete.

To prove extension closure, consider an A-short exact sequence

    0 → F(X) → M → F(Y) → 0.

Choose an E-conflation 0→Z→Q_0→Y→0 with Q_0∈add Q. The projective
F(Q_0) lifts to M, and its restriction F(Z)→M lands in F(X).
Fullness makes this restriction F(h) for a map h:Z→X. Push out the
chosen E-conflation along h. Applying F gives the original extension,
up to the isomorphism fixing its endpoints, so M∈C. The same argument
shows that every short exact sequence with all three terms in C
comes from an E-conflation: the obtained middle-term isomorphism and
all its structure maps lift through the fully faithful F. Thus the
inherited exact structure on C is exactly the transported structure.

To prove closure under kernels of epimorphisms, take an A-epimorphism
F(X)→F(Y), and choose the same projective epimorphism F(Q_0)→F(Y).
Let D be their pullback and K the kernel of F(X)→F(Y). There are
short exact sequences

    0 → F(Z) → D → F(X) → 0,
    0 → K → D → F(Q_0) → 0.

Extension closure gives D∈C. The second sequence splits, so summand
closure gives K∈C. This proves that C is resolving.

Finally, C is contravariantly finite. It is the additive closure of
the finite module

    F(P_1⊕P_2⊕S_1⊕S_2⊕X_1⊕X_2).

For any finite A-module M, choose bases of the finite-dimensional
spaces Hom_A(F(R),M), with R running through these six objects.
Their direct-sum evaluation map is a right C-approximation.

The four pairwise nonisomorphic indecomposable Q-summands correspond
under F to all four indecomposable projective A-modules. Thus s(A)=4.
Since F is an exact equivalence onto C, its four injective classes
are the same four objects.

Suppose now that F(R)→N is any nonzero ambient quotient with N∈C,
where R is an indecomposable Q-summand. As C is resolving, its kernel
also belongs to C. The inherited short exact sequence therefore
comes from an E-conflation R→Y. The preceding section forces Y≅R.
Thus F(R) itself is, up to isomorphism, the only nonzero C-quotient
of F(R). In particular it is its unique minimum-length C-quotient.
This statement is about ambient A-quotients, not merely a selected
class of epimorphisms.

## The exact lattice calculation

The two actual conflations (1) and (2) give

    [X_1]+[X_2]=[P_1]+[S_2]=[P_2]+[S_1].

Hence the four selected minimum-quotient classes satisfy the nonzero
integral relation

    [P_1]+[S_2]−[P_2]−[S_1]=0.                  (3)

Here and below we identify K_0(E) with K_0(C) using F.
No assertion that mesh relations generate all exact relations is used.

We can also determine the entire group directly. Every object is a
sum of the six indecomposables, and the displayed conflations express
P_1,P_2 in terms of S_1,S_2,X_1,X_2. These four classes generate K_0(E).
For R=P_1,P_2,S_1,S_2, the function

    M ↦ dim_k Hom_B(R,M)

is additive on E-conflations. Their values on the proposed ordered
basis (S_1,S_2,X_1,X_2) are

                     S_1  S_2  X_1  X_2
    Hom_B(P_1,−)      1    0    1    1
    Hom_B(P_2,−)      0    1    1    1
    Hom_B(S_1,−)      1    0    0    1
    Hom_B(S_2,−)      0    1    1    0

The first two rows are the dimensions at vertices 1 and 2. The last
two count the corresponding simple socles. Subtracting the first row
from the third and the second from the fourth makes this matrix
upper triangular with diagonal 1,1,−1,−1. Its determinant is one.
Thus these four additive functions separate the four generators
integrally, proving

    K_0(E) ≅ Z[S_1]⊕Z[S_2]⊕Z[X_1]⊕Z[X_2].

In this basis,

    [P_1]=[X_1]+[X_2]−[S_2],
    [P_2]=[X_1]+[X_2]−[S_1].

The selected sublattice therefore has rank exactly three, generated
by [S_1],[S_2],[X_1]+[X_2]. It is a direct summand, and the quotient
of K_0(E) by it is infinite cyclic. The remaining direction can be
represented by [X_1].

This explicit calculation proves the surviving rank equality

    rank K_0(C)=4=s(A)

for this example independently of the general rank formula.

## Scope and provenance

The refuted assertion is independence of the minimum-quotient classes,
even allowing a favorable choice for each projective: every choice
here is forced. Neither PIC nor the general lower rank bound is
refuted. The six exact-simple classes contain a basis, but the four
selected classes do not.

The construction and all arguments above are due to /root/ar_boundary.
They are hand proofs over an arbitrary field, with no QPA operation,
search certificate or computational scope restriction. No independent
audit or owner check has occurred. The note is a bounded construction
addressing the selected-quotient assertion; it does not initiate the
excluded Auslander–Solberg relative bridge program.

## Canonical implications

The minimum-quotient lemma and Jordan–Hölder counting theorem in
[claim 31](../CLAIMS.md)
remain valid. The proposed independence extension is refuted, including
the version permitting a favorable choice of minimum quotients. The ledger
therefore replaces that attack with the surviving universal lower-bound
problem for rank K_0(C). The lead preserved the constructing agent's proof
and integrated its scope without an independent mathematical audit.
