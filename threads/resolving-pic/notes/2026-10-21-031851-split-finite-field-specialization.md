# Split finite-field specialization of complete-pair certificates

Date: 2026-10-21T03:18:51+09:00
Agent: /root/nakayama_extension

Status: proved/agent, using the finite-certificate theorem constructed by
/root. No independent audit or owner check has been performed.

This note works with finite-dimensional algebras over fields and finite left
modules. It makes no assertion for general Artin coefficient rings or for
nonsplit semisimple quotients. The certificate theorem is used as an input
from
[the finite certificate note](2026-10-21-031616-finite-completeness-certificates.md);
its proof is not independently rechecked here.

## The specialization statement

For a finite-dimensional algebra A over k, write s(A) for its number of
isomorphism classes of simple modules. For a finite module T, write |T| for
its number of isomorphism classes of indecomposable direct summands, ignoring
multiplicity. Say that a finite-dimensional k-algebra B is split if

    B / rad B is a product of full matrix algebras over k.

**Theorem.** Let A be a split finite-dimensional algebra over a field k.
Let C be a contravariantly finite resolving subcategory of mod A with
injective cogenerator T, and assume that End_A(T) is also split.

There exist a finitely generated integral subring R of k, a finite free
R-algebra A_R, an A_R-module T_R that is finite free over R, and finite
certificate data over R, with the following properties.

1. Base change from R to k recovers A, T and a finite complete-pair
   certificate for C.
2. For every field F equipped with a ring map R -> F, the specialized
   certificate defines a contravariantly finite resolving subcategory
   C_F of mod A_F whose injectives are exactly add T_F.
3. Both A_F and End_{A_F}(T_F) are split, and

       s(A_F) = s(A),       |T_F| = |T|.

4. The dimensions of A and all modules explicitly occurring in the
   certificate are unchanged under specialization.

The ring R is of finite type over Z in characteristic zero and of finite
type over F_p in characteristic p. It has maximal ideals, all of whose
residue fields are finite. Thus any counting defect |T| - s(A) is realized
over a finite field. If char k = p > 0, that finite field has characteristic p.

The claim concerns the category reconstructed from the specialized finite
certificate. It does not assert that all objects or all approximation maps
of the original infinite category have been specialized individually.

## The finite certificate input

The theorem of /root supplies a finite module G with

    C = add Filt(add G)

and the following finite data.

- Membership witnesses for A, T and K in C, where

      0 -> K -> Q -> G -> 0

  is exact and Q is finite projective. Any finite projective epimorphism
  is permitted; the map need not be a projective cover.
- Ext_A^1(G,T) = 0.
- An exact sequence

      0 -> G -> T_0 -> G' -> 0

  with T_0 in add T and a membership witness for G' in C.
- For one representative S_i of every simple A-module, an exact sequence

      0 -> V_i -> C_i -> S_i -> 0

  with a membership witness for C_i in C and Ext_A^1(G,V_i) = 0.

All the membership witnesses are finite. A witness for X in
add Filt(add G) consists of an object Y containing X as a direct summand,
a finite filtration of Y, and split summand presentations of its factors
inside finite sums of copies of G. Finite direct sums of filtered objects
can be combined into one such witness by padding the filtrations.

We also choose a split summand presentation of Q inside A^q and one of
T_0 inside T^t. Thus projectivity and additive membership have explicit
finite inclusion and retraction maps.

## Constant-rank Hom equations

The following elementary device will be used finitely many times.

Suppose U,V are finite A-modules with chosen vector-space bases. A
k-linear map h:U -> V is A-linear precisely when

    h rho_U(a_j) - rho_V(a_j) h = 0

for every member a_j of a fixed basis of A. These are finitely many
linear equations in the entries of h. Write their matrix as D_{U,V}.
If dim_k Hom_A(U,V) = h and
d = (dim_k U)(dim_k V), then rank_k D_{U,V} = d-h.

Choose a basis h_1,...,h_h of Hom_A(U,V). Let H be the d-by-h matrix
of its columns. Choose a nonzero maximal-rank minor of D_{U,V} and
a nonzero h-by-h minor of H. Rank-zero cases use the determinant 1.

Include all entries in the coefficient ring and invert these two
nonzero minors. Every larger minor of D_{U,V} is zero over k and
therefore is already zero in the coefficient ring, which is a subring
of k. For every field specialization:

- the rank of D remains exactly d-h;
- the columns h_j remain independent and satisfy D h_j = 0;
- consequently they form a basis of the specialized Hom space.

This proves Hom base change for the chosen pair. It does not assume
that Hom always commutes with arbitrary nonflat specialization.

The same basis spans the Hom kernel over the localized ring itself.
Indeed, its invertible minor gives a left inverse with entries in the
ring. For any vector in the kernel, use that left inverse to extract
its coordinates in the displayed basis; the difference is zero over k,
hence zero over the subring.

Only finitely many pairs are needed below, so one finite localization
simultaneously enforces every required Hom base change.

## Preserving the two split radical quotients

Put J = rad A. Since A is split, fix an isomorphism

    A/J = product_{i=1}^n M_{a_i}(k).                (1)

Choose a basis of J and lift the standard matrix-unit basis of the
right side to A. Together these form a basis of A. In this basis,
include all multiplication and unit coefficients in the coefficient
ring. The span J_R of the chosen radical basis is then a free
R-submodule and a two-sided ideal, and

    A_R/J_R = product_{i=1}^n M_{a_i}(R).            (2)

All these assertions are finite identities in the structure constants.
Choose ell with J^ell = 0. Products of ell basis elements of J vanish;
these finite identities give J_R^ell = 0.

For every field F over R, J_F is nilpotent and the quotient in (2)
becomes a split semisimple algebra. Therefore

    J_F = rad A_F,
    A_F/rad A_F = product_{i=1}^n M_{a_i}(F).        (3)

Here a nilpotent ideal is contained in the Jacobson radical, while a
semisimple quotient forces the radical to lie in that ideal. Thus
s(A_F) = n = s(A), with a specified complete list of simple modules:
the standard column modules F^{a_i} inflated along (3).

We choose the S_i in the finite certificate to be these standard column
modules over k. This is harmless: transport their approximation
sequences along chosen isomorphisms. Their spread-out versions are
the standard column modules R^{a_i} for (2), so every specialized
simple module is explicitly present in the certificate.

Now put E = End_A(T). Choose a basis of rad E and lifts of the
standard matrix units for a fixed split quotient

    E/rad E = product_{j=1}^m M_{b_j}(k).            (4)

Represent every basis element of E as a matrix on T. Apply the
constant-rank Hom construction to (T,T), with this prescribed basis
of E. Include the multiplication coefficients and identity coefficients
of E in the coefficient ring.

The span E_R of these matrices is then an R-algebra and

    E_R = End_{A_R}(T_R),
    E_R tensor_R F = End_{A_F}(T_F)                 (5)

for every field F over R. In particular, no additional endomorphisms
appear in any of these fibers.

The span N_R of the chosen basis of rad E is a nilpotent two-sided
ideal, and the same multiplication identities give

    E_R/N_R = product_{j=1}^m M_{b_j}(R).

After specialization, nilpotence and semisimplicity again identify
N_F with the actual Jacobson radical. Hence

    End_{A_F}(T_F)/rad = product_{j=1}^m M_{b_j}(F). (6)

For any finite module, the number of simple blocks of the semisimple
quotient of its endomorphism algebra equals the number of distinct
indecomposable summands. Equation (6) therefore proves

    |T_F| = m = |T|.

It also proves that End_{A_F}(T_F) remains split. If A was basic, the
numbers a_i were all 1 and A_F remains basic. If T was basic, the
numbers b_j were all 1 and T_F remains basic. Neither basicness
assumption is required for the theorem.

## Spreading the finite module diagrams

Choose bases of every module in the certificate and all its finite
membership witnesses. Include in the coefficient ring:

- every action matrix for each basis element of A;
- every matrix of a module homomorphism in the finite diagrams;
- every split inclusion and retraction witnessing additive membership;
- the vector-space splitting maps for every short exact sequence.

The first three kinds of data satisfy finite matrix identities expressing
the module axioms, A-linearity and the splitting identities. Since the
ring embeds in k, the identities hold over the ring and in every fiber.

For exactness, a short exact sequence

    0 -> X --i--> Y --p--> Z -> 0

admits k-linear maps r:Y -> X and s:Z -> Y such that

    r i = 1,    p s = 1,    i r + s p = 1,    p i = 0.

These splitting maps need not be A-linear. Include their entries as
well. The identities ensure exactness as R-modules and after every
field specialization, while i and p remain A-linear. Thus all the
short exact sequences in the certificate and its filtrations remain
short exact.

The split summand presentation of Q inside A^q makes Q_R projective
over A_R and makes every Q_F projective over A_F. In particular the
specialized exact sequence

    0 -> K_F -> Q_F -> G_F -> 0

is an allowed first syzygy sequence for the certificate theorem.
No specialization claim about minimal projective covers is needed.

The filtration and split summand witnesses now prove every required
membership in

    C_F := add Filt(add G_F).

All underlying module spaces are free over R with their chosen bases,
so the dimensions of the displayed modules are constant in every fiber.

## Preserving the finite Ext vanishing tests

The only required Ext tests are

    Ext_A^1(G,N) = 0

for N in the finite list T,V_1,...,V_n.
Use the single specified projective sequence

    0 -> K --u--> Q -> G -> 0.

Its Hom sequence identifies Ext_A^1(G,N) with the cokernel of

    Hom_A(Q,N) -> Hom_A(K,N).

Choose a basis h_1,...,h_c of Hom_A(K,N). Vanishing of Ext^1 means
that each h_j has an A-linear extension l_j:Q -> N satisfying

    l_j u = h_j.

For each N, include these finitely many matrices in the coefficient
ring. Apply the constant-rank Hom construction to (K,N), using the
chosen h_j. Their specialized matrices then form a basis of
Hom_{A_F}(K_F,N_F), and the same identities l_j u = h_j show that
each basis vector extends across Q_F.

Therefore the specialized Hom restriction map is surjective and

    Ext_{A_F}^1(G_F,N_F) = 0.

There is no infinite projective-resolution condition to preserve:
these finite bases and lifts suffice for every Ext test in the
certificate. In particular, no unproved openness assertion for all
higher Ext groups is being used.

## Constructing the coefficient ring and applying the certificate

Start with the prime subring of k and adjoin the finitely many
coefficients just described. Include coefficients used to express
algebra multiplication, endomorphism multiplication, module actions,
all witness maps, the selected Hom bases, and their extension maps.
Finally invert the finitely many nonzero minors used in the Hom
construction. If necessary include the coordinate inverses used for
the chosen algebra and quotient bases.

This gives a nonzero finitely generated integral ring R contained in k.
Inverting finitely many elements is still a finite-type operation,
since the inverses can be adjoined as finitely many additional
generators. All the required polynomial identities already hold
because R is a subring of k.

For any map R -> F to a field, the preceding construction supplies:

- the complete list of simple A_F-modules;
- all required membership and additive membership witnesses;
- the projective syzygy sequence;
- the core inflation sequence and the simple approximation sequences;
- all required degree-one Ext vanishings.

The finite-certificate theorem of /root consequently applies over F.
It proves that C_F is contravariantly finite resolving, has injectives
exactly add T_F, and belongs to a complete hereditary pair in finite
modules. Equations (3) and (6) preserve the two counts. This proves the
specialization assertion.

## Finite residue fields

A nonzero finitely generated ring over Z has maximal ideals, and each
maximal residue field is finite. Here is the required elementary
argument, including the characteristic-zero exclusion.

Let L be a field finitely generated as a ring over Z. If char L = p,
then L is a finitely generated F_p-algebra which is a field. Zariski's
lemma makes it a finite extension of F_p.

Suppose instead that char L = 0. Write L = Z[x_1,...,x_d]. Since L
contains Q, it also equals Q[x_1,...,x_d]. Zariski's lemma makes each
x_i algebraic over Q. For some nonzero integer N, every x_i is
integral over Z[1/N], so L = Z[1/N,x_1,...,x_d] is integral over
Z[1/N]. A subring over which a field is integral must itself be a
field: applying a monic equation for a^(-1) shows a^(-1) belongs to
the subring for every nonzero a. This contradicts the fact that
Z[1/N] is not a field.

Thus every such residue field has positive characteristic and is finite.
The characteristic-p version follows directly from Zariski's lemma.
Applying this to a maximal ideal of R gives the promised finite-field
specialization. If R has characteristic p, so does every residue field.
In characteristic zero no particular residue characteristic is asserted.

## Consequences and limits

1. Any counterexample over k for which both A and End_A(T) are split
   gives a counterexample over a finite field with the same two counts
   and the same numerical defect.
2. Every finite-dimensional algebra over an algebraically closed field
   is split, as is End_A(T). Therefore any algebraically closed-field
   counterexample gives a split finite-field counterexample.
3. In characteristic p, the finite-field counterexample can be chosen
   over a finite extension of F_p. Extending a split certificate to an
   algebraically closed field of characteristic p preserves both counts,
   by the same finite witnesses and ordinary flat Hom/Ext base change.
   Consequently, for each fixed prime p, the following three universal
   assertions are equivalent: PIC for split pairs over all fields of
   characteristic p; PIC for split pairs over all finite fields of
   characteristic p; and PIC over all algebraically closed fields of
   characteristic p. Here a split pair means that A and End_A(T) are
   both split.
4. Across all characteristics, the corresponding three universal
   assertions are also equivalent: PIC for split pairs over arbitrary
   fields; PIC for split pairs over finite fields; and PIC over
   algebraically closed fields. For the direction from finite fields,
   apply the specialization theorem to a proposed split counterexample,
   including one in characteristic zero. For the direction from
   algebraically closed fields, extend a split certificate and preserve
   both split radical quotients and their block counts.

The characteristic-zero specialization direction is one-way: a positive
characteristic counterexample need not lift to characteristic zero.
No reduction of nonsplit counts to split counts has been proved here;
scalar extension can change each count. No unrestricted Artin-algebra
reduction has been proved. This construction does not itself prove the
finite-field counting assertion.

