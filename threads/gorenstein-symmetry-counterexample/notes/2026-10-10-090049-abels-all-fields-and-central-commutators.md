# The Abels source over every field of characteristic different from two

Date: 2026-10-10T09:00:49.065430+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.

This extends the source and proper-target conclusions of the rational
Abels construction. It does not assert homological smoothness, a
finite-host counit, or a GSC counterexample.

## The central subgroup is made of commutators

Keep the group G of the source note, defined over Z[1/2] and independent
of the coefficient field. Its central Prüfer2-subgroup N is the image
of z(t)=I+tE14, t in Z[1/2], modulo z(Z). In the matrix group before
quotienting, put u(t)=I+tE12 and v=I+E24. Direct multiplication gives

    u(t) v u(t)^(-1) v^(-1)=I+tE14=z(t).

Both matrices belong to the Abels group. Thus every element of N is a
commutator in G, not merely a product of a number of commutators which
might depend on a representation.

## Every finite-dimensional representation kills N

Let k be any field of characteristic different from2 and let V be a
finite-dimensional k-representation of G. Extend scalars to an algebraic
closure. Every element of N has finite2-power order, so its minimal
polynomial divides a separable polynomial X^(2^r)-1. Its action is
semisimple. The commuting family of these actions is simultaneously
diagonalizable even though N is infinite: the algebra it generates in
End(V) is finite-dimensional, finitely many of its generators suffice,
and commuting semisimple matrices admit a common eigenspace
decomposition. Thus

    V=direct_sum_chi V_chi,

with finitely many nonzero summands, where N acts on V_chi by a character
chi:N→kbar^*. Since N is central, each V_chi is G-stable. Write
d_chi=dim(V_chi). The displayed commutator identity, restricted to this
G-representation, gives

    chi(z)^d_chi=det(z|V_chi)=1 for every z in N.

The image of chi therefore has bounded exponent dividing d_chi. But N
is divisible, so that image is also divisible. A divisible group of
bounded exponent is trivial: if its exponent divides d, every element
is the d-th power of another element and hence equals1. Consequently
every chi is trivial and N acts identically. Scalar extension is
faithful, so the original representation over k also kills N.

In particular the conclusion holds over C; it does not depend on
bounding the orders of rational roots of unity. Divisibility alone
would not suffice over C without the central-commutator argument.

## Exact source and proper-target consequences

For R_k=kG the finite group averages e_n=2^(-n) sum_(g in N_n)g are
still defined, as char(k) differs from2. The formulas for their
products, the split quotient psi:e_1R_k→R_k, its inverse theta, and
the actual exact compact adjunction H=R_(k,psi) tensor_Rk - dashv
J=Res_psi are unchanged. In particular its counit is globally
invertible and

    P_n=R_k(e_n-e_(n+1)) != 0,
    H P_0=0,  H P_(n+1)=P_n,  J P_n=P_(n+1).

Nonvanishing follows from the identity coefficient2^(-n-1), which is
nonzero in k. All opposite eventual units fail as in the source note.
Finite presentability follows from the same finite group presentation.

The representation argument shows that all q_n=e_n-e_(n+1) act by zero
on every finite-dimensional R_k-module. Thus each nonzero P_n is
infinite-dimensional over k.

More generally let U:Perf(R_k)→D be a k-linear exact functor such that
End_D(U R_k) is finite-dimensional. The natural R_k^op action on U R_k
lands in that endomorphism algebra. Its regular representation is a
finite-dimensional representation of G^op, which has the same central
Prüfer-commutator property. All q_n therefore map to zero. Since P_n
is the image of the corresponding split idempotent, U(P_n)=0.
The same proof works after tensoring with a fixed compact coefficient
Z, using the R_k^op action on U(R_k tensor Z).

This strengthens the proper-target obstruction uniformly over all
fields of characteristic different from2. The rational trace argument
for integer-linear independence in K0 is not automatically transferred
to positive characteristic; no such claim is made here.

## Input and canonical implications

The group presentation and exact adjunction construction are in
[the exact source construction](2026-10-10-085519-abels-finitely-presented-exact-compression.md).
The finite-presentation literature input remains precisely the one
identified there. The new argument is the explicit commutator and its
finite-dimensional determinant obstruction.

Claim73 now holds over every field of characteristic different from2,
with all proper targets killing every witness. Changing the coefficient
field to C does not restore finite-dimensional source witnesses. The
finite-host construction under investigation continues over Q.
