# Restricted faithful cuts and a decomposable generic-cut boundary

Date: 2026-10-04T18:38:11+09:00
Agent: /root/brick_nogap_structure; Codex /root (integration)
Status: proved/agent; not independently audited or owner-checked

## Faithful quotients of simple-top bricks

Let A be basic and representation-finite over an algebraically closed field,
and let M be a faithful brick with simple top S_i. Then every faithful
quotient N of M is a brick. Dually every faithful submodule of a faithful
simple-socle brick is a brick.

Use left modules in this proof. The [simple-top theorem](2026-10-04-163515-simple-top-bricks-have-no-dimension-gaps.md) provides
R=e_i A e_i=k[t]/(t^n), n<=3. Write P=Ae_i, M=P/K, N=P/K' with K subset K'.
Faithfulness and uniseriality of R give K_i=K'_i=0: a nonzero such kernel
contains t^(n-1), which then annihilates the whole module since this element
acts only on its i-component.

Every endomorphism of N lifts to right multiplication by an element of R on
P. Since K'_i=0, this identifies End(N) with the subalgebra

    E={r in R: K' r subset K'}.

For n<=3 every subalgebra of R strictly larger than k contains
q=t^(n-1). For n=2 this is immediate. For n=3, a nonconstant element has
nilpotent part at+bt^2; either a=0, or its square is a^2t^2. This works in
every characteristic. The case n=1 is already scalar.

Suppose N is not a brick, so q belongs to E. Consider B_j=e_jAe_i. By
distributivity this bimodule is cyclic on at least one side; its nonzero
submodules on a cyclic side form a chain.

If B_j is cyclic as a left e_jAe_j-module, right multiplication by q is an
endomorphism of that uniserial module, so preserves every left submodule,
including K_j.

Otherwise B_j is right-cyclic. If B_j q=0 there is nothing to prove. If it
is nonzero, its right R-length is n, so B_j is free of rank one over R;
write B_j=b_j R. If K'_j contains a vector b_j r with r a unit, its
q-stability implies b_j q lies in K'_j. But then the nonzero algebra element
b_j q annihilates N: its domain is N_i=R, and b_j q R=k b_j q has zero
image in N_j. This contradicts faithfulness. Hence K'_j is contained in
B_j t, and q annihilates K_j subset K'_j.

Thus q preserves K at every vertex and descends to a nonzero nilpotent
endomorphism of M, contrary to End(M)=k. The result follows. The proof
uses the established distributivity and n<=3 inputs from the prior
simple-top theorem; it makes no claim for general nonsimple tops.

## Generic faithful cuts can be decomposable in hereditary finite type

Let Q be the Dynkin D5 quiver with arrows c->a, c->b, c->d, d->e.
Let M_c=M_d=k^2 and M_a=M_b=M_e=k. Set c->d to the identity and let the
other three arrow maps be functionals f1,f2,f3 with distinct kernels
L1,L2,L3. For example f1=(1,0), f2=(0,1), f3=(1,1).

Commutation with c->d identifies the two central endomorphism matrices.
Preservation of three distinct functional lines forces that matrix to be
scalar, so End(M)=k. Every oriented path acts nontrivially; since a tree
has at most one oriented path in each source-target block, M is faithful.
Its dimension is seven and its top is S_c^2.

For a line L in M_c avoiding L1,L2,L3, let N_c=L and keep every other space
unchanged. This is a codimension-one submodule. Every oriented path still
acts nontrivially, so N is faithful. At d split

    M_d=L direct-sum L3.

The summand L together with all other vertex spaces forms a thin faithful
brick B, and L3 at d is a simple direct summand S_d, since the arrow d->e
kills it. Thus N=B direct-sum S_d. In fact the two summands are Hom-orthogonal:
c->d kills any map B->S_d, while d->e kills any map S_d->B. Hence
End(N)=k x k.

Over an algebraically closed field the allowed lines form a nonempty open
subset of P^1. Therefore even in hereditary Dynkin type, generic faithful
codimension-one submodules at a top type of multiplicity two can all be
decomposable. Faithfulness alone cannot bridge a generic-cut argument to
an assertion applying only to indecomposable cuts.

The [finite-type inaccessible brick](2026-10-04-183811-faithful-finite-type-brick-without-simple-cuts.md)
shows that the faithful-cut conclusion cannot be extended to bricks with
arbitrary top and socle.
