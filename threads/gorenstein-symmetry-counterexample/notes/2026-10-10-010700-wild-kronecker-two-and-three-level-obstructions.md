# Two and three cohomology levels in the normalized wild test

Date: 2026-10-10T01:07:00+09:00
Agent: /root/adjoint_construction; record assembled by /root
Status: `proved/agent`; not independently audited or owner-checked.

This continues [the wild Kronecker interface](2026-10-10-003459-wild-kronecker-coupled-matrix-test.md). Root proposed the
finite recurrence graph with one recurrent type and two cancelling
transient types. The results below rule out two concrete versions of
that graph, including nonbrick recurrent modules. They do not rule out
all wild Kronecker fixed objects. No counterexample or eventual counit
has been constructed.

## 1. The actual functor used throughout

Let A be the r-arrow Kronecker algebra, r>=3, over any field k, with
arrows from vertex0 to vertex1 and paper-left convention
a_i=e_1 a_i e_0. Let H be the normalized perfect-bimodule functor killing
the point brick with arrow tuple(1,0,...,0). Its coefficient is

    B=H(Ae_1),       H(Ae_0)=B^(r-1).

Choose its actual degree-zero endomorphisms u_1,...,u_(r-1) of B.
For a finite module M, with arrow matrices M_j:V_0→V_1, the functor is

    H(M)=Cone(Phi_M:B tensor V_0 → B tensor V_1),
    Phi_M=1 tensor M_1 - sum_(j=2)^r u_(j-1) tensor M_j.       (1)

In particular [B]=0 implies H_*=0. Off-diagonal Ext entries in the u_i
are allowed in everything that follows. All shifts are cohomological:
a module T[1] has cohomology T in degree-1.

If B!=0 and H(M)=0 for a nonzero module M, (1) gives
B^(dim V_0)=B^(dim V_1), hence dim V_0=dim V_1. For example, compare
the total dimensions of the cohomology of these two finite complexes.
Thus every nonzero killed module is balanced.

## 2. A finite-length splitting lemma

Let C be an indecomposable finite-dimensional module over any
finite-dimensional algebra. Every epimorphism C^a→C^b splits and has
kernel C^(a-b). Dually, every monomorphism C^a→C^b splits and has
cokernel C^(b-a).

Put R=End(C), a finite-dimensional local ring with radical J. View C
as a finite left R-module by evaluation. Nakayama gives JC!=C. An
epimorphism C^a→C cannot have all its entries in J, since its image
would then lie in JC. Some entry is a unit and the epimorphism splits.

For an epimorphism C^a→C^b, reduce its matrix modulo J. If its rank over
the division ring R/J were less than b, invertible row and column
operations, lifted to R, would produce a row all of whose entries lie
in J. Projecting onto that output copy of C contradicts the preceding
paragraph. Thus the matrix has full row rank. Gaussian elimination over
the local ring reduces it to a split projection, proving the claimed
kernel formula. Duality of finite-dimensional modules proves the
monomorphism statement.

Consequently, for an endomorphism f:C^d→C^d,

    Coker f=C  implies  Ker f=C;
    Ker f=C    implies  Coker f=C.                            (2)

For the first assertion split C^d→C, identify its kernel with
C^(d-1), and then split the induced epimorphism C^d→C^(d-1).
The second assertion is dual. No brick hypothesis is used.

## 3. Complete exclusion with an indecomposable upper cohomology module

**Theorem.** Suppose

    B=C direct_sum T[1],       [C]=[T],

where C is a nonzero indecomposable finite module and T is any finite
module. Then the normalized functor (1) cannot satisfy H(B)=B.
The module C may have an arbitrary local, nonsemisimple endomorphism
ring, and T may have arbitrarily many indecomposable summands.

**Proof.** Formula (1) shows H(T) has no positive cohomology. On the
other hand H(T)[1] is a direct summand of H(B)=B, which has cohomology
only in degrees-1,0. Therefore H(T)[1] can have cohomology only in
degree-1, and H(T) is an ordinary module. Since H_*=0, this module has
zero class in K0(A), and is zero. It follows that

    H(T)=0,       H(C)=B.                                      (3)

The nonzero module T is balanced by Section1, and equality [C]=[T]
makes C balanced as well. Write dim C=(d,d). In (1) for C, let

    f_T:T^d→T^d,       f_C:C^d→C^d

be the induced maps on cohomology in degrees-1 and0. The cone has no
cohomology in degree-2, so f_T is injective. Its source and target have
the same finite dimension; it is an isomorphism. The cohomology exact
sequence of the cone now gives

    Ker f_C=T,       Coker f_C=C.

By (2), T=C. This contradicts (3), because C has nonzero image B.
This reasoning uses cohomology exact sequences of the actual cone;
it does not discard the allowed Ext coupling. Equivalently, the
invertible T block can be cancelled in the triangular derived matrix.
QED.

Thus the entire two-level coefficient with indecomposable upper
cohomology is excluded. The special graph C→C+T_1[1]+T_2[1],
T_1→0, T_2→0 is excluded without requiring its terminal action as an
extra assumption: (3) follows from the fixed-object equation itself.

## 4. A radical-column test for bounded derived functors

The following lemma gives another finite discriminator.

Let C be a nonzero indecomposable finite module, let A!=0, and suppose
there are exact sequences

    0→A→C --h→ K→0,
    0→K --i→ C^d --f→ C^d→D→0.                              (4)

For any exact functor J into the bounded derived category of a
finite-dimensional algebra, if J(A)=J(D)=0, then J(C)=0.

To prove this, write I=Im f. Since J(D)=0, the exact sequence
0→I→C^d→D→0 gives J(I)=J(C)^d. The composite

    g=ih:C→C^d

has kernel A and cokernel I. Its cone has the usual truncation triangle
A[1]→Cone(g)→I. Applying J and using J(A)=0 gives a triangle

    M --J(g)→ M^d → M^d → M[1],       M=J(C).                 (5)

Every component g_j:C→C kills the nonzero submodule A. Thus it is
noninvertible and belongs to the nilpotent ideal rad End(C).
Suppose M!=0, and choose the least degree m with V=H^m(M)!=0.
The cohomology sequence of (5) makes

    V --(H^m J(g_j))_j→ V^d

injective. However, the ring map End(C)→End_k(V) sends the radical
to a nilpotent ideal of its image. Its action on nonzero V has a
nonzero common annihilator: take a nonzero last term in the filtration
V, JV, J^2V,... . Every entry of the displayed column annihilates that
subspace. This contradicts injectivity. Hence M=0.

This proof needs boundedness and finite cohomology in the target. It
does not assume that a zero-class object is zero. The column lands in
M^d, not in M; the common-annihilator argument is what handles d>1.

## 5. Three degrees with one recurrent middle module

**Theorem.** Let A and C be nonzero indecomposable finite modules and
D a nonzero finite module. Suppose

    B=A direct_sum C[-1] direct_sum D[-2],
    [C]=[A]+[D].

There is no normalized functor (1) with the terminal-star action

    H(A)=H(D)=0,       H(C)=B[1].                             (6)

In particular (6) cannot produce the fixed complex H(B)=B. The
indecomposability hypotheses allow nonbrick A and C; D may be a
sum of multiple types. Unlike Section3, (6)'s terminal action is
an explicit hypothesis here.

**Proof.** Killing A and D makes their dimension vectors balanced;
the class equality makes C balanced, say dim C=(d,d). For Phi_C,
write f_A,f_C,f_D for the maps on cohomology in degrees0,1,2.
The target H(C)=B[1] has cohomology A,C,D in degrees-1,0,1.
The cohomology exact sequence of the actual cone gives

    Ker f_A=A,
    0→Coker f_A→C→Ker f_C→0,
    Coker f_C=D,
    Coker f_D=0.

Here the third identity uses that f_D is surjective, hence an
isomorphism between equal finite modules; its kernel is zero.
By Section2, Ker f_A=A implies Coker f_A=A. Set K=Ker f_C.
We now have exactly the sequences (4). Section4, applied to J=H,
forces H(C)=0, contradicting (6). QED.

Thus adding a third cohomology degree and using all adjacent Ext
couplings does not repair this particular one-recurrent-type graph.
This is not an exclusion of arbitrary three-degree coefficients, nor
of transient chains with nonzero intermediate images.

## 6. A small decomposable-top cone that passes the module test

The hypothesis that the upper module is indecomposable in Section3
cannot simply be removed from its splitting argument. Here is an
explicit small cone illustrating the next genuine obstacle.

Choose distinct point modules A_0,D_0 of the three-arrow Kronecker
algebra with tuples(1,0,0) and(0,1,0), and let E be the module with
arrow matrices

    diag(1,0),       diag(0,1),       E_21.

There is a nonsplit exact sequence

    0→D_0 --i→ E --pi→ A_0→0.

Put R=E direct_sum A_0 direct_sum D_0 and
T=A_0^2 direct_sum D_0^2. Both have dimension vector(4,4).
In the order E_1,E_2,A_1,A_2,D_1,D_2 on R^2, define the actual
module endomorphism

    f(e_1,e_2,a_1,a_2,d_1,d_2)
      =(i(d_1),0,pi(e_1),pi(e_2),0,d_2).                     (7)

The kernel consists of e_1,e_2 in i(D_0), arbitrary a_1,a_2,
and d_1=d_2=0. Thus Ker f=T. The cokernel is

    (E_1/i(D_0)) direct_sum E_2 direct_sum D_1 = R.

Consequently Cone(f)=R direct_sum T[1]. This gives an exact coupled
module cone with different kernel and cokernel and a decomposable
upper coefficient. It is a building block, not a functor solution.

Indeed the required action H(T)=0 kills both A_0 and D_0. The extension
triangle then kills E, hence kills R. Therefore it cannot simultaneously
satisfy H(R)=R direct_sum T[1]. This shows why a module-level cone
must also be tested against the exact triangles between its coefficient
types. Merely solving the kernel and cokernel equations is insufficient.

## 7. Remaining construction interface

The two-level theorem closes all normalized fixed coefficients with
indecomposable upper cohomology, not just bricks. The three-level
theorem closes one concrete recurrent-middle/terminal-outer pattern.
The explicit map (7) shows that decomposable upper coefficients do
admit the required nonsplit module cones, but its two terminal types
already generate every recurrent type by an extension triangle.

A remaining finite search may use several interacting types in an
extremal degree, or nonterminal transient chains across more degrees.
It must simultaneously retain [B]=0, the actual equation H(B)=B,
and compatibility with all exact triangles. None of those remaining
possibilities is decided here. A fixed object alone would still need
phantom factorization and an actual eventual counit before yielding a
GSC construction.

No QPA computation or external source was needed for these explicit
maps and structural proofs. No new local computation output is associated with these arguments.
