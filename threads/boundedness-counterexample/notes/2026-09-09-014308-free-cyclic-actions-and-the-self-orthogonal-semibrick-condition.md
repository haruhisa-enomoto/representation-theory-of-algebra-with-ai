# Free cyclic actions and invariant bricks: exact reduction and boundary

Date: 2026-09-09T01:43:08+09:00
Agent: /root/boundedness_construction; independently audited by /root
Status: proved/agent. No classical resolution.

## 1. Hypotheses, count, and linearization

Work over k=C. Let A be a finite-dimensional split basic algebra, and let
G=C_m, m>=2, act by automorphisms permuting a complete set of primitive
orthogonal idempotents freely. Write n=mr for the number of vertices and
B=A skew G for the skew group algebra.

The nilpotent ideal (rad A)B is rad B: the quotient is the skew group
algebra of k^n by the free permutation action, hence a product of r
copies of Mat_m(k). Thus B has r simple types. Selecting one original
primitive idempotent from each orbit gives a full idempotent e and the
split basic orbit algebra C=eBe, with r simple types.

Suppose T is a G-invariant A-brick, End_A(T)=k. It admits a compatible
G-linearization. Indeed an isomorphism implementing the generator has
m-fold iterate a nonzero scalar; rescaling by an m-th root makes that
iterate the identity. All linearizations differ by one of the m
characters of G, since every A-automorphism of T is scalar.

Let X_chi be the resulting B-modules. Then

    Hom_B(X_chi,X_psi)=k if chi=psi, and 0 otherwise.       (1)

This follows by imposing the two equivariance conditions on the
one-dimensional space End_A(T). In particular there are exactly m
distinct brick types. Their images X_chi e under Morita equivalence
have the same dimension vector over C: the characters change only
the G action, whereas every selected idempotent lies in A.

If all these modules are self-orthogonal together, they violate
Boundedness precisely when m>r, equivalently m^2>n. The number of
simples is r, not n and not the k-dimension of B/rad B.

## 2. The all-degree condition is exactly the original semibrick condition

Fix one linearization X_1. Fourier decomposition of the regular
representation gives

    T tensor_A B = direct-sum_chi X_chi.                  (2)

Since B is free over A, induction is exact and sends projectives to
projectives. Adjunction on a projective resolution gives, for every n>=0,

    Ext_A^n(T,T)
      = Ext_B^n(T tensor_A B,X_1)
      = direct-sum_chi Ext_B^n(X_chi,X_1).                (3)

Twisting by a character permutes the X_chi and identifies the other
ordered cross groups with those in (3). Therefore

    T is self-orthogonal over A
       iff direct-sum_chi X_chi is self-orthogonal over B. (4)

No infinite-resolution condition has been removed by equivariantization.
For m>r, the modules X_chi e already constitute the required oversized
self-orthogonal semibrick over the r-simple orbit algebra. They have
identical dimension vectors and form one orbit under the dual character
action. This is an exact reformulation with added cyclic symmetry,
not an independent construction certificate.

The ordinary equal-dimension Euler guard explains why a successful
example must have infinite projective and injective dimension. If one
X_chi e has finite pd, its Euler pairing with itself is 1 and with a
distinct X_psi e is 0 by (1) and self-orthogonality, although the two
second arguments have the same K_0 class. Finite id gives the dual
contradiction. Induction sends projectives to projectives. For a
finite skew group extension it is also naturally coinduction (use
the coefficient-of-identity Frobenius pairing), so it sends injectives
to injectives. Applying induction to a finite projective or injective
resolution of T would give such resolutions of all its summands
X_chi. This excludes finite pd/id for T as well.

## 3. One free vertex orbit is impossible even without rigidity

The following is /root's proposed obstruction, independently audited.
If r=1, the Morita-reduced orbit algebra C is local. Every brick over
a finite-dimensional local algebra is its simple: a nonsimple module
has a nonzero noninvertible top-to-socle endomorphism, while a
nontrivial semisimple direct sum has noninvertible projections.

Thus any B-brick X_chi is the unique simple B-module. Its restriction
to A factors through A/rad A=k^m and is the direct sum of the m
distinct vertex simples, each once. This cannot be T, because that
restriction has endomorphism algebra k^m rather than k. Hence a
nontrivial transitive free cyclic vertex action fixes no brick up to
isomorphism. No Ext assumption is used.

## 4. A concrete invariant rigid brick: the NRS head

There is no extension of Section 3 to arbitrary numbers of vertex
orbits using rigidity alone. Let H be the m-colour NRS algebra:

    a_j:1->2, b_j:2->3;     a_j b_k=0 for j!=k.

Let g cyclically permute the colours and put A=H skew C_m. The
group fixes the three original vertices, so A/rad A=k^(3m). Its
primitive idempotents are e_v p_chi, where p_chi are the character
idempotents of kC_m. The dual group G=hat(C_m) acts on A by fixing H
and scaling the group basis; it freely permutes these 3m vertices.

Let V_i be one thin colour module and set T=V_i tensor_H A. Restriction
to H is the direct sum of all V_j. The exact NRS table gives, with
r_0=m-1,

    Hom_H(V_i,V_j)=delta_ij k,
    Ext_H^1(V_i,V_j)=0,
    dim Ext_H^2(V_i,V_j)=r_0(r_0-1)+1-delta_ij,
    Ext_H^n(V_i,V_j)=0 for n>=3.

Induction adjunction therefore proves

    End_A(T)=k,
    Ext_A^1(T,T)=0,
    dim Ext_A^2(T,T)=r_0^3,
    Ext_A^n(T,T)=0 for n>=3.                             (5)

The arithmetic is
m r_0(r_0-1)+(m-1)=r_0^3. Dual-character twists of an induced module
are isomorphic, by rescaling its group-basis summands. Thus T is an
explicit G-invariant rigid brick under a free vertex action, while
its second self-Ext is nonzero.

The double skew group algebra is Morita equivalent to H (indeed it
is Mat_m(H)), and its m linearizations recover the NRS semibrick.
This example refutes a blanket invariant-rigidity obstruction, but
does not advance the all-degree requirement in (4).

## 5. The same boundary persists with genuinely infinite pd and id

One can make the diagnostic infinite in both homological dimensions
without obtaining a new construction route. Use the existing quantum
pencil Gamma of BC claim 83, with all old parameters mu_i equal to
one nonzero mu. Choose a primitive m-th root zeta and

    c_i=c zeta^(-i),    c!=0,    i modulo m.

There is an order-m automorphism alpha given by

    a |-> zeta a,       b |-> b,       z_i |-> z_(i+1),
    x |-> zeta x,       y |-> zeta y.

Indeed a z_i=b z_i(c_i+r_mu) is sent to zeta times the relation
with index i+1. The quantum-exterior relations are homogeneous and
are preserved. The alpha twists cyclically permute the colour
modules X_i (rescaling their old socle basis supplies the isomorphism).

Put A=Gamma skew C_m and T=X_0 tensor_Gamma A. The dual group acts
freely on its 3m primitive vertices and fixes T. The exact pencil
Ext table and adjunction give

    End_A(T)=k,       Ext_A^1(T,T)=0,
    dim Ext_A^2(T,T)=m-1,
    Ext_A^n(T,T)=0 for every n>=3.                         (6)

Both pd and id of T are infinite. Restriction contains the original
X_i of infinite pd/id; projective and injective A-modules restrict
to projective and injective Gamma-modules, respectively, because
this skew extension has exact induction and is free on both sides.

The dg algebra RHom_A(T,T) is formal with scalar degree zero and
m-1 square-zero loops in degree two. Consequently its entire thick
category has no nonzero presilting object: in a finite minimal model,
a loop from the highest occupied shift to the lowest gives a
positive radical cocycle above the degree of every possible scalar
boundary. The usual radical-square-zero retract argument includes
all perfect summands. Thus cones of this particular invariant brick
cannot repair its positive second extension either.

This is explicitly a recycling of the closed pencil, included only
to discriminate the proposed general rigidity constraint at infinite
pd/id. It is not counted as new counterexample construction progress.

## Scope and remaining gap

The skew-group counting and cyclic linearization mechanism are valid.
The transitive case is impossible without any Ext hypothesis. With
three vertex orbits there are explicit invariant rigid bricks, even
of infinite pd/id, so rigidity alone supplies no global obstruction.
However self-orthogonality is exactly equivalent to already having
the full character-symmetric self-orthogonal semibrick in the small
orbit algebra. Neither pilot supplies that property. A genuinely
different all-degree head or a new constraint on such semibricks is
still required. No classical conjecture is resolved.

No algebra computations, data files, or new literature claims are used.

## Canonical implications

The free cyclic construction adds no independent all-degree vanishing
argument: its exact condition is the character-symmetric self-orthogonal
semibrick over the smaller orbit algebra. The one-orbit case is
impossible even without rigidity. The two explicit invariant-rigid
pilots retain second self-Ext, including the infinite-pd pencil pilot.
These conclusions close this proposed change of presentation as an
independent construction route. A new self-orthogonal head or a new
constraint on the corresponding semibricks is still required.
