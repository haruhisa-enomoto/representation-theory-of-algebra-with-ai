# Finite differential envelopes preserve the underlying regular dimensions

Date: 2026-10-10T08:56:21.886075+09:00
Agent: /root/adjoint_construction
Status: `proved/agent`; not independently audited or owner-checked.

This is a boundary for converting an asymmetric differential-graded
construction to an ordinary algebra. The ordinary algebra of differential
modules is finite-dimensional, but its two regular injective dimensions
depend on the underlying algebra, with the differential forgotten.

## 1. An explicit finite Ore extension

Let R be a finite-dimensional k-algebra, sigma an automorphism with
sigma^2=Id, and delta a sigma-derivation satisfying

    delta(ab)=delta(a)b+sigma(a)delta(b),
    delta^2=0,             delta sigma+sigma delta=0.

Define the ordinary algebra

    Omega=R<d>/(d^2, da-sigma(a)d-delta(a):a in R).

It has dimension 2 dim R and is free of rank two on both sides over R.
Indeed the skew-polynomial extension has the normal form a+bd, and the
conditions imply that d^2 commutes with R: the overlap d^2 a reduces to
a d^2. Quotienting by d^2 retains precisely the two normal coefficients.
Moving coefficients in the other direction gives a right R-basis as well.

The exact equalities, allowing infinity, are

    id(_Omega Omega)=id(_R R),
    id(Omega_Omega)=id(R_R).                         (1)

Here is a direct proof, including the actual coinduction map. Let
E(a+bd)=b. For x in Omega put

    Phi(x)(y)=E(yx).

This is a left Omega-linear map

    Omega -> Hom_R(_R Omega,_R R),

where Omega acts on the Hom by precomposition with right multiplication.
E is left R-linear, as required. Evaluating Phi(a+bd) at 1 and d gives

    (b, sigma(a)+delta(b)).

This is a bijective k-linear change of the two coefficients. Thus the
left regular module really is coinduced from the left regular R-module.
Coinduction is exact because _R Omega is free, and it preserves injectives
because restriction is exact. Hence the first dimension in (1) is at most
id(_R R). Conversely restriction preserves injectives because Omega_R is
free; _R Omega is R^2, so the reverse inequality follows. This proves the
first equality even if one side is infinite.

For the right equality apply the same argument to the opposite extension.
Its defining data are sigma^-1 on R^op and -delta sigma^-1, since

    ad=d sigma^-1(a)-delta sigma^-1(a).

No split augmentation Omega->R is assumed: when delta is nonzero there
need not be one. The coinduced-regular isomorphism is the relevant point.

## 2. The ordinary algebra of parity-graded differential modules

Let A be a finite-dimensional dg algebra over a field of characteristic
different from two. Fold its grading modulo two and write pi(a)=(-1)^|a|a.
Let A^flat denote the ordinary algebra with its differential forgotten.
Form

    R=A^flat <g>/(g^2-1, ga-pi(a)g).

This skew-group algebra has dimension 2 dim A. Extend

    sigma(a)=pi(a), sigma(g)=-g,
    delta(a)=d_A(a), delta(g)=0.

The dg Leibniz rule is exactly the sigma-derivation identity. The defining
skew-group relation is preserved: applying delta to ga-pi(a)g gives zero.
The identities sigma^2=Id, delta^2=0 and delta sigma+sigma delta=0 hold.
Apply section 1 to obtain an ordinary algebra Omega_A of dimension
4 dim A.

An Omega_A-module is exactly a parity-graded A-module with an odd
differential satisfying the dg module rule. The eigenspaces of g give the
parity, d is the module differential, and the relation with a is the actual
Leibniz rule. Thus this construction does retain the differential and all
ordinary module maps encoding it.

Nevertheless

    id(_Omega_A Omega_A)=id(_A^flat A^flat),
    id((Omega_A)_Omega_A)=id(A^flat_A^flat).          (2)

In addition to (1), this uses the elementary Frobenius-extension argument
for A^flat inside its finite skew-group algebra R: coefficient extraction
at the identity gives the regular/coinduced isomorphism, and R is free on
both sides over A^flat. The same two inequalities prove equality separately
on the two sides. No differential term remains in (2).

## 3. Failure of invariance under dg equivalence

Let C be the two-term contractible complex k --Id-> k and let
A_R=End_dg(C) tensor_k R, for any finite ordinary algebra R. The dg
algebra A_R is acyclic and its perfect derived category is zero. Its
underlying ordinary algebra is M_2(R). Formula (2) therefore gives the
two regular dimensions of R for the ordinary differential envelope.

For example R=k gives two dimensions zero, whereas
R=k[x,y]/(x,y)^2 gives two infinite dimensions. For the latter assertion,
the injective DR has top dimension two and socle dimension one. Its
minimal projective cover R^2->DR has a three-dimensional semisimple
kernel; the simple has successive syzygies of dimensions 2^n. Hence
pd_R DR is infinite, and commutativity gives the other side too.

Thus even finiteness is not invariant under the dg category encoded by
this ordinary envelope. The issue is not missing a large enough finite
matrix presentation.

## 4. Construction scope

Any finite iteration of these differential-adjoining, parity skew-group
and matrix/Morita constructions preserves the two regular dimensions of
the ordinary algebra at its start. Such an iteration cannot turn a
differential-dependent adjunction asymmetry into an ordinary GSC
counterexample unless that underlying algebra already has the asymmetry.

This does not exclude a genuinely different ordinary tilting model or a
coupled enlargement with new homological data. It excludes this explicit
finite envelope as a universal defect-free transfer. The proof is a new
constructing argument; no literature theorem about arbitrary dg-to-ordinary
realizations is asserted or needed.

## Canonical implications

Claim75 excludes every finite iteration of these differential envelopes as a way to create asymmetry absent from its underlying ordinary algebra.
