# Joint trace finiteness forces the tensor matrix to vanish

Date: 2026-09-16T23:19:13+09:00
Agent: /root
Status: proved/agent

## Statement

Keep the negative-determinant rank-two global-dimension-four setting
of Claim 63, with right minimal modules H_1,...,H_s, left duals
L_i=Hom_A(H_i,A), and simultaneous trace ideal I. Put R=A/I and

    T_ij=dim_k(H_i tensor_A L_j).

Then the earlier nilpotence criterion strengthens to

    gl.dim R<infinity iff T=0.                       (1)

When (1) holds, all dimension vectors of the H_i are proportional,
and all dimension vectors of the L_i are proportional. In particular,
two nonproportional H_i dimension vectors force the joint quotient
to have infinite global dimension, even if the individual trace
quotients have finite global dimension.

In the finite case gl.dim R<=6. More precisely, put d_i=pd H_i
and e_i=pd L_i, using the respective module sides.

- If some d_i=e_i=2, then gl.dim R=6.
- Otherwise all pairs (d_i,e_i) are (1,2), or all are (2,1).
  Then gl.dim R<=5, and it is at most four exactly when the
  connecting map described below is surjective.

No vanishing of T, proportionality in the unrestricted negative
branch, or surjectivity of that connecting map is proved here.

## 1. A rank-two factorization lemma

Let B be an invertible rational 2-by-2 matrix, V a nonnegative
s-by-2 matrix with no zero row, and W a nonnegative 2-by-s matrix
with no zero column. Suppose T=VBW is entrywise nonnegative.
Then

    T nilpotent implies T=0.                        (2)

A nonnegative nilpotent matrix has an acyclic directed support
graph: a directed cycle would give a positive diagonal entry in
arbitrarily high powers. Thus it has a zero row, say row i.
The nonzero row vector v_i B annihilates every column of W.
Consequently W has rank one. Its nonnegative nonzero columns are
positive rational multiples of one fixed nonzero column w, so

    W=w alpha,       alpha_j>0 for every j.

It follows that T=z alpha, where z=VBw. Nilpotence makes all
diagonal entries zero. Thus z_j alpha_j=0 for every j, and z=0.
This proves (2). The converse is immediate.

Moreover, if T=0 then rank W=rank V=1. Rank W=1 follows as
above using any row of V. Since Bw!=0, all rows of V lie in
its one-dimensional annihilator. They are nonzero and nonnegative,
so are positive multiples of one another.

For Claim 63, take B=C(A)^(-1), the rows of V to be the H_i
dimension vectors, and the columns of W to be the L_i dimension
vectors. Every H_i is nonzero, and every L_i is nonzero because
H_i embeds in P_d. The factorization T=VC(A)^(-1)W and
nonnegativity are already proved. Combining (2) with the exact
nilpotence criterion proves (1) and both proportionality statements.

This is stronger than the rank bound rank T<=2 by itself.
A nonzero nilpotent nonnegative matrix of rank at most two can
exist, but it cannot have this factorization with all module
vectors nonzero. The earlier note did not use this extra condition.

## 2. Structure when the individual diagonal tensors vanish

There is a useful sharper description if T_ii=0 for all i.
In the present setup each H_i and L_i has both coordinates positive.
For H_i this follows from its top at a, nonzero socle at d, and
nonprojectivity. For L_i, it has pd<=2 and nonzero d-coordinate;
a module supported only at d would be a sum of left simples of
projective dimension four. Thus its a-coordinate is also nonzero.

Write u_i=h_i C(A)^(-1). The equation u_i ell_i=0 forces
the two coordinates of u_i to have opposite signs. Divide the
indices into their two possible sign patterns. For suitable c_i>0,

    ell_i=c_i epsilon_i (-u_(i,2),u_(i,1))^T,
    epsilon_i=sign(u_(i,1)).

Consequently

    T_ij T_ji
       =-c_i c_j epsilon_i epsilon_j det(u_i,u_j)^2.  (3)

If epsilon_i=epsilon_j, nonnegativity forces det(u_i,u_j)=0;
both cross entries vanish and the h_i are proportional.
If the signs differ, the determinant cannot vanish: proportional
u_i would have to be negative multiples, making the nonnegative
nonzero h_i negative multiples as well. Both cross entries in (3)
are therefore strictly positive.

Thus there are at most two rays of H_i dimension vectors. If
there is one, T=0. If there are two, T has zero blocks within
the two classes and strictly positive blocks in both directions
between them. There is no case of nonzero, acyclic cross tensors
when all diagonal tensors vanish.

This classifies the residual reciprocal-pair alternative but does
not exclude it.

## 3. The finite joint quotient has global dimension at most six

Assume T=0. Use Gamma=End_A(A direct_sum H_1 direct_sum ...
direct_sum H_s), let f be its A idempotent, and let S_i be the
added simple corresponding to H_i. The proof of Claim 63 gives

    Hom_Gamma(S_i,S_j)=k if i=j and zero otherwise,
    Ext_Gamma^n(S_i,S_j)=0 for n>0.

There are exact sequences

    0 -> H_i tensor_A f Gamma -> e_i Gamma -> S_i -> 0.

For an R-module Y they imply

    RHom_Gamma(S_i,Y)=RHom_A(H_i,Y)[-1].

For an R-module X form the counit triangle
X tensor_A^L f Gamma -> X -> C_X -> . Its cohomology is

    H^(-q-1)(C_X)=direct_sum_i Tor_q^A(X,L_i) tensor_k S_i.

All higher Ext between the S_i vanish, so this bounded cone splits
as the sum of its cohomology objects. As in the single-trace proof,

    Ext_Gamma^n(C_X,Y)
      =direct_sum_(i,q) D Tor_q^A(X,L_i)
                           tensor_k Ext_A^(n-q-2)(H_i,Y).      (4)

The top-degree identifications are independent of the choice of
splitting. The counit triangle yields

    Ext_A^(n-1)(X,Y) -> Ext_Gamma^n(C_X,Y)
      -> Ext_R^n(X,Y) -> Ext_A^n(X,Y).                         (5)

Since d_i,e_i<=2 and gl.dim A=4, (4)--(5) show gl.dim R<=6
and give, for all R-modules X,Y,

    Ext_R^6(X,Y)
      =direct_sum_i D Tor_2^A(X,L_i) tensor_k Ext_A^2(H_i,Y).
                                                                    (6)

In the negative terminal setup the only possible simple corner
in (6) is (T_a,T_d). Each index with d_i=e_i=2 contributes the
positive product of its two last Betti multiplicities. Thus the
global dimension is exactly six if any such index exists.

## 4. The remaining dimension-five connecting map

Both H_i and L_i are nonprojective. Claim 62 further proves that
d_i=1 implies e_i=2. Hence, if no (2,2) pair occurs, every pair
is (1,2) or (2,1).

These two types cannot coexist in the finite joint quotient.
If some d_i=1, its dimension vector comes from
0 -> P_d^b -> P_a^t -> H_i -> 0. The zero tensor condition
gives ell_i=alpha(b,t), alpha>0. As calculated in Claim 62,

    C(A)^(-1) ell_i=alpha(h_(i,d),-h_(i,a)).

The coefficient at Ae_d is negative. All ell_j are positive
multiples of ell_i by Section 1, so the same is true for every
j. A left module of projective dimension at most one has a
nonnegative Ae_d coefficient: its last projective is supported
at a, leaving only its projective cover at d. Thus every e_j=2.
If there is no (2,2) pair, every d_j=1. If no d_i=1 to begin
with, all pairs are instead (2,1).

In either case, (4) in degree five is exactly

    direct_sum_i D Tor_(e_i)^A(X,L_i)
                          tensor_k Ext_A^(d_i)(H_i,Y).

By (5), Ext_R^5(X,Y) is the cokernel of the natural map from
Ext_A^4(X,Y) to this space. On simples the target is supported
only at (T_a,T_d). If b_i,c_i are the terminal right and left
Betti multiplicities, the criterion is surjectivity of one map

    k^m -> direct_sum_i k^(b_i c_i),
    m=dim Ext_A^4(T_a,T_d).                             (7)

The inequality m>=sum_i b_i c_i is necessary but not sufficient.
If (7) is surjective the global dimension is at most four;
otherwise it is exactly five. No assertion of surjectivity is made.

## Canonical implications

- Strengthen Claim 63's finite joint quotient criterion from nilpotence
  to T=0 and retain the resulting proportionality obstruction.
- The former possibility of a finite joint quotient with nonzero
  nilpotent T is excluded. Consequently the single-trace upper bound
  six extends to the canonical simultaneous trace.
- The joint quotient still need not stay within global dimension
  four. Its degree-six alternative and degree-five connecting map
  are now explicit, with no unresolved nonzero-nilpotent case.
- Tensor vanishing and the Cartan determinant target remain open.

## Dependencies

- [Finite minimal family and its tensor matrix](2026-09-16-223221-finite-minimal-family-and-tensor-matrix.md).
- [Single-trace quotient dimension and adjunction cone](2026-09-16-221419-global-dimension-after-vanishing-trace-quotient.md).
- [Ext-one description of the tensor obstruction](2026-09-16-225420-minimal-trace-nonvanishing-and-ext-one-obstruction.md).
