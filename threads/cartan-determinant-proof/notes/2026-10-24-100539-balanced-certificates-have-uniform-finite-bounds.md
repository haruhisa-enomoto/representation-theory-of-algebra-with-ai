# Balanced contraction certificates have uniform finite size

Date: 2026-10-24T10:05:39+09:00
Agent: /root
Constructing agent: /root
Status: proved/agent; not independently audited or owner-checked.

This argument extends and bounds the actual module certificates in
[Claim 110](../CLAIMS.md#110-balanced-exact-sequences-certify-simultaneous-determinant-preserving-contractions). It does not assert that a certificate exists. Both the extension and
the bounds hold over every field.
They yield a terminating existence test over finite fields and a
constructible geometric existence condition over algebraically closed
fields. Unrestricted auxiliary copies of modules cannot be added to the
certificate without losing its determinant implication.

We use finite-dimensional right modules. Let B be a finite-dimensional
split basic algebra with primitive idempotents e_1,...,e_n. Write h=dim B.
Fix endpoint modules X_i of dimensions D_i>=dim(e_iB), and put

    N=sum_i D_i,  K=N-h,  Z=sum_i D_i^2.

A balanced certificate starts at T_i=e_iB, ends at X_i up to isomorphism,
and changes one tuple entry at each step by an actual exact sequence

    0 -> W -> W plus T_i plus T_j^b -> T_i' -> 0,
    W=direct_sum_l T_l^(a_l) plus direct_sum_l (e_lB)^(c_l), (1)

or

    0 -> T_i -> T_i' -> T_j^b -> 0,                       (2)

where i!=j and a_l,c_l,b>=0. Maps and exactness are required. The former
Claim 110 move is the case c_l=0 for all l and a_l=0 for l!=i. The
original B-projectives remain available inside W even after the mutable
tuple entries have changed; they are not extra mutable tuple entries.
This covers every W in add(B plus T_1 plus ... plus T_n): choose a
complement W' making W plus W' a sum of the displayed modules and add
the identity sequence of W' to the kernel and middle term. The output
module and row operation are unchanged.

This broader move is still a determinant certificate: cancellation of
[W] gives [T_i']=[T_i]+b[T_j]. If every current tuple entry has projective
dimension at most q, both W and the middle module have projective
dimension at most q, and the new entry has projective dimension at most
q+1. Ordinary extension moves do not increase the maximum.

Consequently, for a simultaneous row subalgebra B of a finite-global-
dimension source A as in Claim 110, a certificate with q moves of form
(1) still proves

    pd_B A<=q,  gldim B<=gldim A+q,
    C_A=F_r ... F_1 C_B,  det C_A=det C_B,

where F_l=I+b_l E_(i_l,j_l). Restrict source simple resolutions to B;
their terms have projective dimension at most q, and their simples
exhaust the B-simples. This gives the stated global-dimension bound
without assuming finite global dimension of B. Thus cancellation of
auxiliary modules inside a sequence is safe, in contrast with arbitrary
extra tuple entries in Section 5.

## 1. Repeated kernel copies can be bounded

Lemma. If (1) exists, then one exists with the same current tuple,
T_i',b and

    0<=a_l<=dim_k Ext_B^1(T_i',T_l)
           <=h dim_k(T_i') dim_k(T_l) for every l,
    0<=c_l<=dim_k Ext_B^1(T_i',e_lB)
           <=h dim_k(T_i') dim_k(e_lB).                 (3)

Proof. Fix l, put T=T_l, a=a_l, V=T_i', and write W=T^a plus W_0.
The extension class of (1) belongs to

    Ext_B^1(V,W)=Ext_B^1(V,T)^a plus Ext_B^1(V,W_0).

Let r be the dimension of the span of its a components. An invertible
k-linear change of coordinates among the a copies of T transforms the
T-components into (xi_1,...,xi_r,0,...,0), leaving the W_0 component
unchanged. The middle module is consequently isomorphic to H plus
T^(a-r), where

    0 -> T^r plus W_0 -> H -> V -> 0

represents the remaining extension class. Its original middle module
was T^a plus W_0 plus T_i plus T_j^b. Krull--Schmidt cancellation gives

    H ~= T^r plus W_0 plus T_i plus T_j^b.

This reduces a_l to r<=dim Ext_B^1(V,T) without changing the other
multiplicities. Repeat for every l and then for the fixed projective
summands, by exactly the same argument.
For the last bound, choose a surjection B^(dim V)->V with kernel L.
The long exact Hom sequence gives a surjection Hom_B(L,T)->Ext_B^1(V,T).
Since dim L<=h dim V, (3) follows. Neither finite global dimension nor
an algebraically closed base field is used.

## 2. Zero-growth moves have a strictly increasing invariant

Lemma. Suppose

    0 -> W -> W plus T -> V -> 0.                       (4)

Then either V~=T or dim End_B(V)>dim End_B(T).

Proof over an algebraically closed field. Write the injection in (4)
as (p,q):W->W plus T. Replace it by

    (p-t id_W,q):W->W plus T.

Injectivity holds on an open neighborhood of t=0. The cokernels form
a locally free family there. This can be seen directly by choosing a
nonzero full-rank minor at t=0 and using it to identify the quotient
vector spaces with one fixed complement. Their B-actions are regular
on that neighborhood. Whenever p-t id_W is invertible, the cokernel is
isomorphic to T: subtracting q(p-t id_W)^(-1) times the W-coordinate
identifies the quotient with T. The exceptional t form a finite set.
Thus V belongs to the orbit closure of T in the module variety.

The orbit of an m-dimensional module Y has dimension
m^2-dim End_B(Y), because its stabilizer is the open unit group of
End_B(Y). An orbit is open in its irreducible closure. Every distinct
orbit in that closure has strictly smaller dimension. This proves the
assertion if V is not isomorphic to T.

For an arbitrary field, extend scalars to an algebraic closure.
Dimensions of endomorphism spaces are unchanged by scalar extension.
If V and T become isomorphic, the isomorphism is defined over some
finite extension L/k. Restricting scalars gives V^[L:k]~=T^[L:k],
so Krull--Schmidt implies V~=T already over k. Otherwise the strict
inequality over the algebraic closure proves it over k.

The degeneration implication used here is the classical
Riedtmann direction of the exact-sequence criterion. The argument was
included to make the needed special case and its field descent explicit.
Zwara, *Degenerations of Finite-Dimensional Modules are Given by
Extensions*, Compositio Mathematica 121 (2000), 205--218,
[DOI 10.1023/A:1001778532124](https://doi.org/10.1023/A:1001778532124), introduction pp.205--206 and Theorem 1,
records both exact-sequence forms and attributes this direction to
Riedtmann. The local derivative is
references/derived/text/zwara-2000-degenerations-given-by-extensions.txt,
pages 1--2. No converse degeneration theorem is needed here.

## 3. Uniform length and size bounds

Theorem. If a balanced certificate exists, one exists with at most

    L=(K+1)Z+K                                          (5)

steps. Every intermediate T_i has dimension at most D_i. Every balanced
step can be chosen with

    a_l<=h D_i D_l<=N^3 for every l,
    c_l<=h D_i dim(e_lB)<=N^3 for every l,
    b<=D_i<=N.                                         (6)

Proof. Both forms give dim T_i'=dim T_i+b dim T_j. Every tuple entry
starts nonzero, and no dimension ever decreases. The endpoint bounds
therefore hold at every step. A step with b>0 increases the total tuple
dimension by at least one, so there are at most K such steps.

Delete steps with b=0 whose output is isomorphic to their input, using
the isomorphism to transport subsequent maps. A remaining b=0 step is
of form (1), since (2) with b=0 is an isomorphism. By Section 2 it
strictly increases sum_i dim End_B(T_i). Between consecutive b>0 steps,
the tuple dimensions are constant and this invariant is an integer
bounded above by Z. Each such interval therefore has at most Z steps.
There are at most K+1 intervals, giving (5). Section 1 reduces a_l,c_l in
each surviving step without changing its endpoints or b, proving (6).
The bound for b follows from dim T_i'=dim T_i+b dim T_j and dim T_j>=1.

These are deliberately coarse bounds, not an efficient search estimate.
They also control the zero-growth steps, which cannot be bounded merely
by counting positive elementary factors of the relative Cartan matrix.

## 4. Consequences for the contraction problem

Let A be split basic of dimension N, with fixed primitive idempotents.
For each choice of right A-submodules M_i subset rad(e_iA), set

    B=direct_sum_i (k e_i plus M_i),  X_i=(e_iA)_B.

If a Claim 110 certificate exists for this B, it has the bounds above,
with h=dim B and D_i=dim(e_iA). In particular a single coarse bound
depending only on N suffices for every candidate subalgebra:

    length <= (N+1)N^2+N,   every a_l,c_l<=N^3,   b<=N.  (7)

Over a finite field, existence of a strict contraction of this exact
kind is decidable. Enumerate the finitely many candidate submodules
M_i, excluding the choice with every M_i=rad(e_iA). For each candidate,
enumerate B-module structures on vector spaces of dimensions at most
D_i and actual B-linear exact-sequence maps, using (7). Endpoints are
checked by module isomorphisms. Every enumerated set is finite and every
check is finite linear algebra. The size bounds prove termination.
Alternatively use reachability on the finite set of module tuples,
with (3) bounding the matrices needed to decide each edge.

This decision procedure does not need a finite-global-dimension oracle
for B or A. When the supplied source A has finite global dimension,+a successful certificate proves the contraction conclusions by Claim
110. Failure proves only absence of this particular type of certificate.
No implementation or completed census is claimed.

Over an algebraically closed field, the same existence condition is
constructible on a fixed-dimensional space of split basic algebra laws
with labelled idempotents. Fix the finitely many possible row dimensions,
submodule dimensions, intermediate dimensions and integer step data in
(7). Use Grassmannian charts for the M_i and matrix coordinates for the
module structures and maps. Algebra associativity, right-ideal closure,
module laws and B-linearity are polynomial equations. Injectivity,
surjectivity and the required isomorphisms are finite rank conditions.
There are only finitely many patterns; projection of their finite-type
constructible solution spaces is constructible.

One can work in radical-law spaces A=E plus J with a fixed nilpotence
bound J^N=0, so the displayed J is indeed the radical and no implicit
varying-radical assumption is used. Restriction actions are encoded by
the original multiplication and the chosen subspace bases. The same
construction works over a base field before passing to its algebraic
closure. A certificate over that algebraic closure is defined over a
finite field extension, since it involves only finitely many algebraic
coefficients.

Constructibility is not closedness, generic existence, or universal
existence. The bounds convert an existential mechanism into a finite
algebraic question; they do not settle that question for all sources.

## 5. Unrestricted auxiliary entries lose the determinant argument

In Claim 110 the initial tuple is a basis of projective classes.
If one appends arbitrary module entries, keeps them fixed at the end,
and allows them as sources in the elementary moves, the determinant
conclusion no longer follows.

Indeed take B=k^2 with simples S_0,S_1. Start the active tuple at
(S_0,S_1), and append auxiliary entries U_0=S_0,U_1=S_1. For any
nonnegative integral matrix C with C_ii>=1, split extension moves
using the U_j produce active endpoint modules

    X_i=direct_sum_j S_j^(C_ij),

while leaving both auxiliaries fixed. The sequence simply adds C_ij
copies of U_j for i!=j and C_ii-1 copies for i=j. The auxiliary tuple
has linearly dependent classes, so its elementary transformations do
not orient the induced transformation on the two active classes.

For instance C=[[1,2],[2,3]] has determinant -1 and is produced by
three split moves: add 2U_1 to the first entry; add 2U_0 and then 2U_1
to the second entry. These are actual module sequences over every
field. They are even the restrictions of projectives from the
radical-square-zero algebra with two arrows in each direction and
two loops at vertex 1, whose Cartan matrix is C. That algebra has
infinite global dimension because its loop simple recurs in every
semisimple syzygy. This is a counterexample to the proposed auxiliary
certificate implication, not a finite-global-dimension CDC example.

There is a complementary limit on honest independent stabilization.
If B is replaced by B times k^r and the initial and final tuples are
(e_iB,k_1,...,k_r) and (X_i,k_1,...,k_r), with all X_i supported on B,
positive moves cannot add an auxiliary simple to an active entry:
its nonzero auxiliary-coordinate multiplicity could never disappear.
Nor can a positive move alter an auxiliary entry that must return to
its original dimension. Zero-growth moves are proper degenerations
or isomorphisms; a proper degeneration cannot later return because
its endomorphism dimension strictly increased. The auxiliary entries
therefore remain fixed up to isomorphism. Projecting away the k^r
factor leaves an original balanced certificate over B. This independent
product stabilization gives no extra availability.

The obstruction concerns exactly these two forms of stabilization.
It does not exclude genuine two-sided algebra enlargement or a method
with a separately justified orientation on the auxiliary relations.

## Canonical implications

Claim 110 extends to cancelling any module in add(B plus T_1 plus ... plus T_n)
inside a balanced sequence and has a uniformly bounded certificate
format over every field.
Over finite fields its strict-contraction availability is decidable for
each given source; geometrically the success condition is constructible.
Neither statement supplies universal availability. Arbitrary auxiliary
module copies lose the determinant implication, while independent
product auxiliary vertices do not enlarge availability.
