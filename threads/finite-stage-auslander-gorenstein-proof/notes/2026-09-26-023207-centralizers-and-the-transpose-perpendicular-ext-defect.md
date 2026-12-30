# Centralizers and the transpose-perpendicular Ext defect

Date: 2026-09-26T02:32:07+09:00
Agent: codex
Status: proved/agent; no resolution of the Auslander--Gorenstein conjecture
Scope: finite-dimensional algebras over arbitrary fields; the finite family
uses odd m over arbitrary fields, or any m>=2 in characteristic two

## 1. The missing preservation condition

Let Gamma be basic symmetric, let M be nonzero, basic and projective-free,
and suppose Ext_Gamma^1(M,M)=0. Use ordinary composition in endomorphism
algebras. Write

    N=Gamma direct_sum M,       A=End_Gamma(N),
    e=projection onto Gamma,    B=A/AeA (a RIGHT A-module),
    K=Omega_Gamma M,            E=End_Gamma(K),
    I=tr_K(Gamma),              C=(Gamma/I)^op,
    X=Tr B,                    G=Ae.

Modules over A and E in this note are LEFT modules. In particular E acts
on K by evaluation: an endomorphism h sends x to h(x). The Gamma action
commutes with this E action and defines a homomorphism

    rho:Gamma -> End_E(K),      rho(a)(x)=a x.                  (1)

By [Claim 6's proof](2026-09-26-020037-the-trace-quotient-of-the-transpose-perpendicular.md),
the category

    W={Y : Hom_A(X,Y)=Ext_A^1(X,Y)=0}

is exactly equivalent to C-mod by e(-). Let i:C-mod -> A-mod be the
inverse equivalence followed by inclusion. Then:

- i preserves all Ext groups if and only if rho is onto and
  Ext_E^n(K,K)=0 for every n>0.
- More precisely, for q>=2, it preserves Ext in degrees 0 through q
  if and only if rho is onto and Ext_E^n(K,K)=0 for 1<=n<=q-2.
- Put U=G/tr_X(G) and V=U tensor_C DC. Then

      Ext_A^2(U,V) ~= coker(rho)                               (2)

  as k-vector spaces. Under the equivalence, U and V correspond to
  the left C-modules C and DC, whose second Ext is zero.

The self-Ext condition in the first two assertions is over E, acting on K
by its own endomorphisms. It is not the self-Ext condition over Gamma.
Even all-degree self-orthogonality over Gamma has not been shown to imply
either condition here.

There is a finite-family obstruction inside this exact symmetric-generator
setup. For arbitrarily large m there are symmetric Gamma_m and a simple M
with Ext_Gamma_m^j(M,M)=0 for 1<=j<m such that C fails the Auslander
condition in degree zero and

    dim_k Ext_A^2(U,V)=(2^m-1)^2-m 2^(m-1)>0.                  (3)

In these examples E=k, so every positive Ext over E already vanishes.
The evaluation map, equivalently the surjectivity of rho, is the failing
condition. Thus arbitrarily long finite self-orthogonality windows do not
supply the proposed descent.

## 2. Tilting identifies the relevant idempotent quotient

The preceding proof gives

    X=Hom_Gamma(K,N),       T=G direct_sum X,

where T is a classical tilting A-module of projective dimension one.
The contravariant functor Hom_Gamma(-,N) is fully faithful because N
contains an injective cogenerator. It identifies G with the image of Gamma
and X with the image of K. Consequently

    A'=End_A(T)^op ~= End_Gamma(Gamma direct_sum K).            (4)

Let f in A' project onto K. The other diagonal corner is Gamma^op.
Factoring maps Gamma->Gamma through K gives exactly the trace ideal I,
so

    A'/A'fA' ~= C.                                             (5)

The classical tilting equivalence RHom_A(T,-) sends every Y in W to a
module concentrated in degree zero. Its Gamma component is
Hom_A(G,Y)=eY; its K component is Hom_A(X,Y)=0. Higher cohomology vanishes
because G is projective, pd X=1, and Ext_A^1(X,Y)=0. Its degree-zero
action is exactly inflation of the C-module eY along (5).

Therefore the comparison map for Ext between objects in W identifies,
under the tilting equivalence, with the comparison map from C to A'.
This applies to each degree, not just to objects or first extensions.
It proves that all-degree preservation is equivalent to homologicality
of the quotient map A'->C. This is a statement about a quotient of the
tilted endomorphism algebra; it is not a statement about Gamma->Gamma/I.

## 3. The second defect is a double-centralizer cokernel

Write K*=Hom_Gamma(K,Gamma). This is a right E-module by precomposition.
The multiplication map for the idempotent f is

    A'f tensor_E fA' -> A'fA'.                                 (6)

Relative to Gamma direct_sum K, every matrix block of (6) is an
isomorphism except possibly the Gamma-to-Gamma block. That block is

    mu:K* tensor_E K -> Gamma^op,
    mu(h tensor x)=r_(h(x)),                                   (7)

where r_a denotes right multiplication by a on the left regular Gamma
module. Its image is I, viewed in Gamma^op. The general idempotent
calculation in [Claim 3's proof](2026-09-25-234347-the-second-tor-of-a-gendo-symmetric-quotient.md)
gives

    Tor_2^(A')(C,C) ~= ker(mu).                                (8)

Choose a symmetrizing trace t:Gamma->k. The map h |-> t composed with h
identifies K* with DK as right E-modules. Finite tensor--Hom duality
therefore identifies

    D(K* tensor_E K) ~= End_E(K).

Under this identification and the trace identification of D(Gamma^op)
with Gamma, the dual of (7) is rho. Indeed its value on h tensor x is

    t(a h(x))=t(h(a x)),

which is the functional corresponding to x |-> a x. Thus dualizing
the map, not merely its image, gives the exact sequence

    Gamma --rho--> End_E(K) -> D ker(mu) -> 0.                  (9)

This proves that D Tor_2^(A')(C,C) is coker(rho). Since
Ext_(A')^2(C,DC)=D Tor_2^(A')(C,C), the tilting equivalence in Section 2
proves (2). Here i is U tensor_C -, as in Claim 6, so its values on
C and DC are precisely U and V.

## 4. The higher obstruction is self-Ext over the centralizer

For n>0, all summands involving the regular E-module disappear from
Tor over E, leaving

    Tor_n^E(A'f,fA') ~= Tor_n^E(K*,K),
    D Tor_n^E(K*,K) ~= Ext_E^n(K,K).                           (10)

For an idempotent ideal A'fA', preservation of Ext through degree q>=2
is equivalent to injectivity of (6) and vanishing of its positive corner
Tor in degrees 1 through q-2. The multiplication map is already onto its
specified image. Combining this criterion with (9)--(10) proves the two
preservation assertions of Section 1, including the empty range for q=2.

The idempotent criterion is the Auslander--Platzeck--Todorov criterion.
Its exact scope and indexing were checked in Hongxing Chen, Ming Fang and
Changchang Xi, *Mirror-reflective algebras and Tachikawa's second
conjecture*, [arXiv:2211.08037v2](https://arxiv.org/abs/2211.08037v2),
local source
references/items/arxiv/2211.08037v2/source/arxiv-source.tex,
lines 283--315. That source defines n-idempotence by comparison of Ext,
identifies strong idempotence with homological quotient maps, and states
the multiplication-and-Tor criterion with its proof. The present
calculation specializes it to the actual transpose perpendicular.
The degree-two identification (8) also has the independent elementary
proof already in this thread.

## 5. Symmetric examples with arbitrarily long finite windows

Use the exterior cover from
[homological-implications:88](../../homological-implications/notes/2026-09-09-181902-exterior-covers-and-unbounded-compatible-rigid-syzygies.md).
Take m>=3 odd over any field k, or m>=2 if char(k)=2. Let

    H=Lambda_k(x_1,...,x_m),
    e_j Gamma_m e_i=H_(j-i mod m),      i,j in Z/mZ.

The degree-zero residue block includes ordinary degrees zero and m.
Multiplication is matrix multiplication using multiplication in H.
In this convention an arrow i->i+1 belongs to e_(i+1) Gamma_m e_i.
The algebra is symmetric, with symmetrizing trace the sum of the
top-degree coefficients in the diagonal blocks, and has dimension m 2^m.

Take M=S_0, the left simple at vertex zero. Its minimal projective
resolution has nth term

    (Gamma_m e_(n mod m))^binomial(n+m-1,m-1).

Thus its first nonzero positive self-Ext is in degree m:

    Ext_Gamma_m^j(M,M)=0       for 1<=j<m,
    dim Ext_Gamma_m^m(M,M)=binomial(2m-1,m-1).                 (11)

The cited construction proves exactness by the multidegree decomposition
of the exterior Koszul complex, including in characteristic two. No
semisimplicity of a cyclic group algebra is used.

Here K=rad(Gamma_m e_0), with dimension 2^m-1, and

    End_Gamma_m(K)=k.                                          (12)

To prove (12), extend a map K->K along K->Gamma_m e_0, using injectivity
of Gamma_m e_0 as the target. It extends to an endomorphism of that
projective. The corner e_0 Gamma_m e_0 is spanned by its identity and
the top exterior monomial. Multiplication by the latter kills the radical,
so every endomorphism of K is scalar.

Every map K->Gamma_m also extends across K->Gamma_m e_0. Consequently

    I=tr_K(Gamma_m)=rad(Gamma_m)e_0 Gamma_m.                    (13)

Let C_0=Gamma_m/I, so the perpendicular algebra is C=C_0^op.
Equation (13) kills precisely the arrows 0->1 and every path containing
one of them. Thus C_0 is the exterior line algebra on

    1 -> 2 -> ... -> m-1 -> 0,

with m arrows at every step and the exterior quadratic relations.
The basis in each surviving path-length d consists of the exterior
monomials of degree d. There are m-d starting vertices for such a path.
Hence

    dim C_0=sum_(d=0)^(m-1) (m-d) binomial(m,d)
           =m 2^(m-1),
    dim I=m 2^(m-1).                                          (14)

This also checks which side of vertex zero is cut in (13).

## 6. Both preservation failures in the finite family

Consider LEFT C_0-modules. The projective at distance ell from the sink
zero has socle

    S_0^binomial(m,ell),          0<=ell<=m-1.                 (15)

Its socle is exactly the last path-length layer. For a smaller degree
d<m, a nonzero exterior element is not annihilated by every exterior
generator: choose a nonzero monomial coefficient and a generator outside
its support. Until the sink is reached the relevant arrows are available.
This rules out extra socle elements in earlier layers and proves (15).

The only projective in (15) with simple socle is the simple projective
S_0 itself. On the other hand the injective envelope J(S_0) has dimension

    dim J(S_0)=sum_(d=0)^(m-1) binomial(m,d)=2^m-1>1.

It is indecomposable with simple socle, so it is not any projective.
Every projective in (15) has socle supported at S_0. Hence the injective
envelope of the left regular C_0-module is a nonzero direct sum of copies
of J(S_0) and is not projective. This violates the degree-zero Auslander
inequality. Reversing the order of the line and reversing paths defines
an isomorphism C_0^op~=C_0, because the exterior quadratic relations are
preserved by reversal. Thus C=C_0^op fails in degree zero as well.

By (12), the domain of (7) has dimension (2^m-1)^2. Its image has
dimension m 2^(m-1) by (14). Equations (8)--(9) prove (3).
For example m=3 works over every field and gives dimensions

    dim Gamma_3=24,       dim K=7,       dim C_0=12,
    dim Ext_A^2(U,V)=37.

All higher corner Tor in (10) vanishes because E=k. Thus degree two
detects a genuine failure of evaluation injectivity, rather than a missing
higher-Tor verification over E.

The original endomorphism algebra A also has arbitrarily long finite
Auslander windows here. Applying Hom_Gamma_m(N,-) to an injective
coresolution of N gives projective-injective terms. By (11) the resulting
complex is exact through its term in degree m-1, providing m+1
projective-injective terms in a partial coresolution of the RIGHT regular
A-module. Its first m+1 minimal injective terms are therefore projective.
No full Auslander condition for these A is asserted.

## 7. Scope of the result

This gives an exact description of the previously unresolved higher-Ext
question for the perpendicular category. It does not prove that a
nonprojective fully self-orthogonal M exists, that rho is onto under that
hypothesis, or that the smaller algebra inherits the Auslander condition.
Nor does it show that Gorensteinness of that smaller algebra would remove
the original obstruction.

The finite family invalidates any uniform finite-window substitute for
those assertions inside the symmetric-generator setup. It does not
invalidate the actual all-degree statement or exclude a cutoff that
depends on the algebra. In particular it supplies
neither a counterexample nor a proof for the campaign target.

The lead checked the tilting orientation, the natural left E action,
the dual evaluation map, the q-2 indexing, the line-algebra basis and both
socle computations. The exterior-cover construction is inherited from the
cited earlier agent proof; its symmetry and explicit resolution were read
and checked for this use. There was no new independent-agent or owner
audit, no algebra-engine calculation, and no data output.

## Canonical implications

Claim 7 records the centralizer criterion and the failure for arbitrarily
long finite windows in the same symmetric-generator setting. Claim 6
continues to own the general reflection and exact smaller-algebra
description; it is not subsumed by the new symmetric specialization.
The ledger replaces an unspecified higher-Tor issue with this precise
criterion. The Auslander--Gorenstein conjecture and campaign goal remain
open.
