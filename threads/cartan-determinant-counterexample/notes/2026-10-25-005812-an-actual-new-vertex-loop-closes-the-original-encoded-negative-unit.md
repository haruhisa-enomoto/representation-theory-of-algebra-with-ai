# The encoded augmentation object has an actual loop

Date: 2026-10-25T00:58:12+09:00
Agent: /root/field_reductions
Recorded by: /root
Constructing attribution: /root/field_reductions.
Status: proved/agent over Q, not independently audited or owner-checked.
This is a new endomorphism-ideal and radical argument, using the supplied
stable-map calculation of /root/graded_realization. It does not repeat that
calculation. Scratch evidence only; no computation of resolutions is used.

## 1. Construction and supplied input

Use the eleven-object algebra Lambda of
`2026-10-25-004405-a-two-generator-morita-encoding-gives-an-explicit-eleven-simple-negative-unit-algebra.md`.
Its actual basic Cartan determinant is -1 and its dimension is
13,468,285,894,425. The coefficient algebra T is the controlled Morita
enlargement of the seven-vertex one-point algebra. The augmentation
idempotent f has multiplicity one; the added idempotent g is distinct.
The two terminal left actions u,v are the original two nilpotent column
copies, not the later idempotent-action modification.

Write C_i=e_iT for one representative of each indecomposable coefficient
projective, U_i=C_i tensor_T U, X_i=C_i tensor_T X, and K_i=C_i tensor_T K.
Every U_i is an ordinary R-projective. The balanced B-module is

    E_i=U_i(first) + U_i(second),

with evaluation action from the second copy into K_i in the first copy.
The actual basic generator is

    G=R + sum_i E_i + Z,

where Z is the inflated two-vertex path module. Put Lambda=End_B(G),
with right represented modules Hom_B(G,-).

The all-pairs operator theorem in
`2026-10-24-235531-evaluation-operators-are-controlled-by-a-split-coefficient-inclusion.md`
gives the canonical coefficient operators and all four zero-operator
blocks. The encoding construction supplies basicness and distinctness
of the eleven summands.

The new stable correspondence supplied by /root/graded_realization is
`2026-10-25-005812-the-encoded-stable-correspondence-retains-an-augmentation-class.md`, SHA256
`210df06dbbaa55220af5b21c333b4a00ab7ce0d044b846a6a7d9897ee166a74c`.
Its Sections 1--4 construct the actual bimodule identification

    Hom_R(X,K)/[add(R+Z)] = _epsilon Q_T,
    Q=T/(uT+k zeta),                                      (1)

where zeta spans the augmentation socle in gTf. Both u and zeta have
augmentation zero. Its Section 4 also supplies a concrete reverse map:
the coefficient parameter f tensor f, restricted to X_f -> K_f.
In particular its class corresponds to [f] in Q.

## 2. The exact quotient algebra

Let e_old select the inflated R+Z summands. We compute

    Lambda_bar=Lambda/Lambda e_old Lambda.

An E_i -> E_j map with zero coefficient operator has four blocks

    alpha: X_i -> U_j,       beta: U_i -> U_j,
    gamma: X_i -> K_j,       delta: U_i -> K_j.             (2)

The first source copy is read through its quotient X_i; the second
source copy is read as U_i. The two target copies receive values in
U_j and K_j, respectively. These are actual R-maps and actual B-maps
under this prescription.

The alpha block factors through the inflated projective U_j. The beta
and delta blocks factor through the inflated projective U_i. All of
these therefore vanish in Lambda_bar. A gamma block factors through
inflated R precisely when its ordinary R-map factors through an
ordinary projective: the reverse block of any such composite is
X_i -> P -> K_j, and every such composite is realized by the first-copy
quotient and second-copy inclusion. Adding Z replaces the factorization
class by add(R+Z). This also proves that no larger subspace of gamma is
silently removed.

Every map through an inflated object has zero coefficient operator.
Consequently the canonical tensor operators give an algebra section
of the quotient onto

    A=End_T(sum_i C_i).

The surviving reverse blocks multiply to zero: their output lies in
the second copy, whereas another reverse block reads only the first
copy. Their products with canonical operators are ordinary pre- and
postcomposition. Hence the quotient is the actual split extension

    Lambda_bar = A semidirect N,       N^2=0,              (3)

with entries N_ji=Hom_R(X_i,K_j)/[add(R+Z)]. This is a multiplication
statement, not merely a vector-space or Cartan identity.

For clarity about the nonbasic amplified coefficient algebra, choose
one primitive representative per type and let p be their sum. Then
A=pTp and N=p(_epsilon Q)p. Taking this corner is legitimate because
the coefficient projective family is exactly the chosen basic family.
The representative p contains f, and epsilon(p)=1. Thus (1) supplies
the full bimodule and its actual multiplication needed in (3).

## 3. The reverse map survives the radical square

For a finite-dimensional split extension A semidirect N with N^2=0,

    rad(A semidirect N)=rad A + N,
    rad(A semidirect N)^2=(rad A)^2 + (rad A)N + N(rad A).

In the present case (rad A)N=0, because the left action in (1) is
epsilon. The augmentation map Q -> k is well-defined and takes [f]
to 1. It vanishes on Q rad T, hence [f] is not in N rad A after taking
the basic corner. The supplied reverse endomorphism

    E_f -> X_f -> K_f -> E_f

therefore defines a nonzero element of

    f rad(Lambda_bar) f / f rad(Lambda_bar)^2 f.            (4)

The map is square-zero as an ordinary endomorphism, but the stronger
point is (4): it cannot be expressed as a sum of two radical factors.

The quotient map Lambda -> Lambda_bar maps rad Lambda onto
rad Lambda_bar and its square onto rad Lambda_bar squared. Thus any
lift of the element (4) is outside rad Lambda squared. There is no
ambiguity caused by the removed vertices: since Lambda is basic and
E_f is distinct from all inflated summands, every factor
E_f -> add(R+Z) -> E_f is already a product of radical maps. We obtain

    Ext^1_Lambda(S_f,S_f) != 0,                            (5)

where S_f is the one-dimensional simple supported at the balanced
object E_f. This S_f is not the old inflated source simple and is not
the coefficient augmentation module merely viewed by restriction.

## 4. Infinite projective dimension and the exact scope

The literature implication used now is the strong no-loop theorem for
a one-dimensional simple: finite projective dimension implies absence
of self-extensions in degree one. The precise primary source is
Igusa--Liu--Paquette, *A proof of the strong no loop conjecture*,
arXiv:1103.5361v1, Theorem 2.2. The preserved local TeX is
`references/items/arxiv/1103.5361v1/source/arxiv-source.tex`, lines
509--527 (the theorem labelled `main2` immediately after the definition
of elementary algebras). Its hypotheses allow an arbitrary field and
only require the relevant simple to be one-dimensional. Thus it applies
over Q here; no algebraic-closure passage is needed.

By (5), pd_Lambda S_f is infinite. Therefore the specified encoded
eleven-simple algebra has infinite global dimension and is not a CDC
counterexample. This conclusion uses the actual reverse-map quotient
and a primary-source homological theorem. It does not infer infinite
global dimension from an infinite-global-dimension quotient alone.

The later alteration u=f, v=h changes (1), removes the augmentation
top from this reverse bimodule, and is outside this conclusion. Its
possible higher derived return requires a separate full-algebra
argument. No ordinary self-syzygy of S_f is claimed here.

## Canonical implications

The original nilpotent-action encoded algebra is excluded by its actual
new-vertex loop. The specified idempotent-action repair has the same
Cartan matrix and determinant minus one; its global dimension remains
open. Quotient singularity and a conditional tensor splitting do not
settle that repaired algebra. These arguments remain proved/agent,
unaudited and not owner-checked.

Source provenance: frozen scratch SHA256 `b60ecddb7e3d5d2e51ea0e07c272799ad90a734129883a9d5a024248ed41291e` before date, link, and
record normalization.
