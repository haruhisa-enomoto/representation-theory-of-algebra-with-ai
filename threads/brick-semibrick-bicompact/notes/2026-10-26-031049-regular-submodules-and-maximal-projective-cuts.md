# Regular submodules and bounded brick quotients after maximal projective cuts

Date: 2026-10-26T03:10:49+09:00
Agent: OpenAI coding assistant (/root)
Status: proved/agent; not independently audited or owner-checked.

Use finite left modules over a nonzero finite-dimensional algebra A over an
algebraically closed field k, in arbitrary characteristic. Write D=dim_k A
and A^vee=Hom_k(A,k), with its left module structure obtained by dualizing
the right regular module. All extension groups below are over A.

The action-rank bound of Claim 59 implies that a large faithful brick
contains many copies of A and has a quotient consisting of many copies of
A^vee. Taking maximal such copies gives a further conclusion: the
remaining quotient has only bounded-dimensional brick quotients, and the
remaining kernel has only bounded-dimensional subbricks. Neither remaining
module is asserted to be a brick or to have bounded dimension.

## 1. A minimum action rank gives regular submodules

For an A-module M, define

    rho(M)=min_{0 != a in A} rank_k(a:M -> M),
    s=dim_k soc(_A A),       t=dim_k soc(A_A).

Thus rho(M)>0 exactly when M is faithful. For every integer m>=1,

    ms <= rho(M)  implies  A^m embeds in M,                 (1)
    mt <= rho(M)  implies  M surjects onto (A^vee)^m.        (2)

In (1), the injections form a nonempty Zariski-open subset of
Hom_A(A^m,M). The surjections in (2) likewise form a nonempty open subset.
The weaker common hypothesis mD<=rho(M) suffices for both statements.

Here is a dimension proof of (1). Identify Hom_A(A^m,M) with M^m. A map
from A^m is injective if and only if its restriction to soc(A^m) is
injective: every nonzero submodule of a finite-length module meets its
socle. Consider the closed incidence set

    Z={(f,[x]): f(x)=0}
      subset Hom_A(A^m,M) x P(soc(A^m)).

For x=(a_1,...,a_m)!=0 in soc(A^m), evaluation at x is the linear map

    M^m -> M,       (v_1,...,v_m) |-> sum_j a_j v_j.

At least one a_j is nonzero, so this map has rank at least rho(M).
Consequently every fibre of Z over P(soc(A^m)) has dimension at most
m dim M-rho(M). Since that projective space has dimension ms-1,

    dim Z <= m dim M-rho(M)+ms-1 < m dim M.

The projection of Z onto Hom_A(A^m,M) is closed, because the other
factor is projective, and has smaller dimension. Its complement is
the required nonempty open set of injections.

Duality proves (2). The action matrices on the right A-module M^vee
are transposes of those on M, so rho(M^vee)=rho(M). Apply (1) over
A^op and dualize the resulting injection A_A^m -> M^vee.

## 2. Consequence for a minimal brick-infinite algebra

Assume that every nonzero proper quotient of A is brick-finite. Use the
constants c_D and ell_D from Claim 59 and its evidence: faithful bricks B
satisfy

    rho(B) >= dim B/(D c_D),                              (3)

and every unfaithful brick has dimension at most ell_D. These are
inherited proved/agent inputs; the uniformity in algebra dimension is
used exactly as recorded in that claim.

Combining (1)--(3), every faithful brick B admits both

    A^m -> B  injective,       B -> (A^vee)^m  surjective,
    m=floor(dim B/(D^2 c_D)).                             (4)

The zero value of m is allowed in (4). The socle dimensions s,t give
the sharper common choice floor(dim B/(D c_D max{s,t})).

Thus along an unbounded sequence of faithful bricks the number of
regular copies available on both sides grows at least linearly. For
any fixed projective P and injective I, all sufficiently large bricks
contain P and surject onto I. Indeed P is a summand of some A^r, I
is a summand of some (A^vee)^r, and all sufficiently large bricks are
faithful by the bound ell_D.

These embeddings are not asserted to split: their source is projective,
not necessarily injective. The epimorphisms need not split either.

## 3. Maximal regular copies leave bounded brick quotients and subbricks

Put

    R_D=max{ell_D,D^2 c_D}.

Every brick of dimension greater than R_D contains A and surjects onto
A^vee. Let M now be any finite A-module. Choose an injection A^p -> M
with p as large as possible, and let C be its cokernel. Then

    every brick quotient of C has dimension at most R_D.  (5)

Indeed, C cannot contain A. If it did, projectivity of A would lift
that injection through M -> C, producing a copy of A disjoint from
the chosen A^p and an injection A^(p+1) -> M. Furthermore, no quotient
of C can contain A: an injection of A into that quotient lifts to an
injection into C. A brick quotient of dimension greater than R_D
would contain A by (4), which proves (5).

Dually, choose a surjection M -> (A^vee)^q with q maximal, and let K
be its kernel. Then

    every brick submodule of K has dimension at most R_D. (6)

For clarity, K has no quotient A^vee. An epimorphism K -> A^vee
would extend to a map M -> A^vee by injectivity; combining it with
the chosen quotient gives an epimorphism onto (A^vee)^(q+1).
An epimorphism from any submodule of K onto A^vee also extends to
an epimorphism from K. The dual half of (4) now proves (6).

Suppose in addition that A is brick-discrete, as holds under U(A).
There are only finitely many brick classes of dimension at most R_D;
call their set E_D. The torsion class T(C) is generated by a subset
of E_D, and the torsion-free class F(K) is generated by a subset of
E_D. In particular each of these classes has at most 2^|E_D| possible
values, independently of M and the chosen maximal maps.

Here one uses the elementary minimum-image characterization: a module
and its brick quotients have the same right Hom-perpendicular, since
a minimum nonzero image of a map from that module is a brick. This
identifies their generated torsion classes. The dual statement uses
brick submodules and left Hom-perpendiculars.

For a brick B with dim B>R_D, both p and q are positive. Its two
maximal cuts consequently satisfy

    Hom_A(T(C),B)=0,       Hom_A(B,F(K))=0.                 (7)

For example, any map C -> B would compose with B -> C to give a
nonzero noninvertible endomorphism of B. Thus Hom(C,B)=0, and the
vanishing extends to T(C). The other assertion is dual.

Finitely many possible generated classes does not imply that those
classes have finitely many bricks, or that C and K lie in a fixed
finite additive closure. No such implication is used here.

## 4. Open-orbit self-extensions pass to either remainder

Let B have an open orbit, and consider any two exact sequences

    0 -> P -> B --pi--> C -> 0,
    0 -> K --i--> B -> I -> 0,

where P is projective and I is injective. Then

    dim Ext^1_A(B,B)
      <= min{dim Ext^1_A(C,C), dim Ext^1_A(K,K)}.          (8)

This applies in particular to the maximal cuts of Section 3, without
assuming that C or K has an open orbit.

For the first inequality, Ext^1(P,B)=0 makes

    pi^*:Ext^1(C,B) -> Ext^1(B,B)

surjective. Claim 154, applied to pi with its source B open, gives
ker pi_* subset ker pi^*, where pi_* has target Ext^1(C,C). Therefore
pi_*(xi) |-> pi^*(xi) is a well-defined surjection from im pi_* onto
Ext^1(B,B). This proves the first bound. For the second,
Ext^1(B,I)=0 makes i_*:Ext^1(B,K) -> Ext^1(B,B) surjective; the same
kernel comparison with target B open proves the bound by Ext^1(K,K).

There are also projective and injective cuts that retain faithfulness
and reduce dimension by a definite proportion. Write delta=1/(D c_D),
b=dim B, and take m=floor(delta b/(2D)) in (4). The cokernel C of
any injection A^m -> B and the kernel K of any surjection
B -> (A^vee)^m satisfy

    rho(C),rho(K) >= rho(B)-mD >= delta b/2,
    dim C=dim K=b-mD <= (1-delta/2)b+D.                    (9)

For the quotient, rank(a_C)>=rank(a_B)-dim A^m; for the submodule,
rank(a|K)>=rank(a_B)-codim K. Thus both are faithful, and for
b>=4D/delta their dimensions are at most (1-delta/4)b. If B is
open, (8) applies to these cuts as well. These chosen cuts need not
be maximal, so (5)--(6) are not asserted for them.

## Canonical implications

Strengthen Claim 59 by regular submodules, dual regular quotients, and
the bounded brick quotients or subbricks after maximal cuts. Record
the projective/injective-cut consequence alongside Claim 154. The
argument works in arbitrary rank and all algebraically closed
characteristics, hence in the campaign's chosen field C.

The new self-extension descent reaches smaller modules, including
faithful ones by (9), but those modules need not be bricks or have
open orbits. It therefore cannot be iterated as a descent among open
bricks without an additional argument. Nor do the finite torsion
profiles in Section 3 bound their dimensions or their self-extensions.
Finite-size uniqueness remains unresolved. No computation, data output,
manuscript edit, or independent audit was performed.
