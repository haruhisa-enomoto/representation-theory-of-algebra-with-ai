# Idempotent traces and arbitrarily late canonical Ext

Date: 2026-09-14T02:32:39+09:00
Agent: /root
Status: proved/agent

For every field and every prescribed finite initial Ext range, there
is a connected non-self-injective algebra whose canonical Ext vanishes
through that range, whose two canonical traces are equal and idempotent,
and whose regular dual Hom_A(DA,A) is the regular bimodule. Even the
ordinary square DA tensor_A DA is DA itself. The exact calculation
below locates the two positive degrees where vanishing fails.

This is a countertest to replacing the full hypothesis by a fixed
finite range plus these multiplication properties. It is not a
Tachikawa I counterexample or a proof of the conjecture.

The symmetric cycle algebra used before in
[homological-implications:79](../../homological-implications/notes/2026-09-09-161636-symmetric-traces-and-arbitrarily-late-corner-tor.md)
supplies the source algebra. Here we delete one projective-injective
socle and calculate the quotient's canonical modules, rather than
the source's corner Tor. All quotient calculations are proved below;
the earlier note's traversal-order convention is replaced explicitly.

## 1. The quotient and its projective-injectives

Fix n>=2. Let Q_n be the oriented cycle with vertices 1,...,n and
arrows alpha_i:i->i+1, with indices modulo n. Products are
right-to-left: beta alpha traverses alpha first. Let c_i be the
length-n cycle starting at i, and define

    C_n = kQ_n / (all paths of length n+1),
    A = A_n = C_n / (c_1),
    e = e_2+...+e_n,       I = AeA,       W = DA.

The basis of A consists of all paths of lengths 0,...,n-1 and
c_2,...,c_n. Thus dim_k A=n^2+n-1. Put P_i=Ae_i and let S_i
be its simple top. These are uniserial modules:

    length P_1=n,        length P_i=n+1 for i>=2.

The composition factors follow the cycle from the top. For i>=2,
both the top and socle of P_i are S_i, and the injective D(e_i A)
has this same uniserial description. Thus these P_i are injective.
The remaining indecomposable injective is

    T=D(e_1 A)=P_2/soc P_2,
    W = T direct_sum P_2 direct_sum ... direct_sum P_n.       (1)

Here T has length n and top S_2, so it is not projective. In
particular A is not self-injective. The projective P_1 has socle
S_n and is not injective. Hence add(Ae) is exactly the class of
finite projective-injective left modules. The right-hand statement
has the same retained idempotents, as is seen from the paths ending
at each vertex.

The ideal I contains every basis element except e_1: every
positive-length path meets a retained vertex. Consequently

    A/I=k at vertex 1,           I^2=I.                     (2)

The source C_n is symmetric. The functional which is one on every
c_i and zero on other paths is a nondegenerate symmetric trace,
as complementary paths show. Its indecomposable projective C_n e_1
has socle kc_1. Thus A is precisely a projective-injective socle
deletion from a symmetric source satisfying full Tachikawa vanishing.

## 2. The entire canonical Ext calculation

Only T in (1) requires a projective resolution. Its projective cover
is P_2, with kernel S_2. Successively,

    Omega^(2r-1) T = S_(r+1),
    Omega^(2r) T = rad P_(r+1),            1<=r<=n-1.

For r=n-1 the second module is rad P_n=P_1 and is projective.
For every smaller r the projective cover of rad P_(r+1) is
P_(r+2), with its simple socle as kernel. Thus a minimal resolution
has terms

    R_(2r)=R_(2r+1)=P_(r+2),              0<=r<=n-2,
    R_(2n-2)=P_1.

Its odd differentials are right multiplication by c_(r+2).
Its even differentials R_(2r)->R_(2r-1), 1<=r<=n-1, are right
multiplication by alpha_(r+1), including alpha_n at the last step.
Their images and kernels are exactly the socles and radicals just
listed. All entries are radical, so the resolution is minimal
and pd_A W=2n-2.

Applying Hom_A(-,A) gives successive terms

    e_2 A -> e_2 A -> e_3 A -> e_3 A -> ...
          -> e_n A -> e_n A -> e_1 A.                      (3)

The maps are left multiplication by the corresponding cycles and
arrows. These path-basis ranks verify every cohomology group:

- Multiplication by c_i, i>=2, has image kc_i and kernel the
  n-dimensional span of all positive-length paths ending at i.
- Multiplication by alpha_i for 2<=i<n has image the full
  n-dimensional radical of e_(i+1) A and kernel kc_i.
- Multiplication by alpha_n has image rad(e_1 A), of dimension
  n-1. Its kernel is spanned by c_n and the path of length n-1
  from vertex 1 to vertex n: multiplying the latter by alpha_n
  gives the deleted cycle c_1.

It follows, including the endpoint n=2, that for every i>0,

    dim_k Ext_A^i(W,A) = 1  if i=2n-3 or i=2n-2,
                        0  otherwise.                     (4)

Both nonzero groups are the right simple at vertex 1. In particular
all degrees 1,...,2n-4 vanish. Finite duality gives precisely the
same dimension formula for Tor_i^A(W,W).

The kernel of the first cycle map in (3) also gives
dim Hom_A(T,A)=n. The projective summands in (1) therefore give

    dim_k Hom_A(W,A) = n+(n-1)(n+1) = dim_k A.              (5)

## 3. A bimodule map which generates all regular Hom

For a basis path p of length r with 1<=r<=n, let p^c be the
unique path of length n-r from the endpoint of p back to its
starting point. It is nonzero in A. For length-zero paths put
e_i^c=c_i when i>=2, and e_1^c=0. Using the dual path basis,
define

    lambda: W -> A,             lambda(p^*)=p^c.           (6)

This is a bimodule map for the canonical actions
(a phi b)(x)=phi(b x a). For idempotents the assertion follows
from the reversed endpoints. Left multiplication of a dual path
by alpha_i deletes its first arrow when that arrow is alpha_i;
left multiplication of the complementary path appends exactly
that arrow. Right multiplication is the analogous last-arrow
identity. At length zero, the resulting products have length
n+1 and vanish. The other boundary identity is the missing
cycle c_1=0 on both sides. This checks the generators of A and
proves bimodule linearity in every characteristic.

Complementation permutes the basis paths other than e_1, so

    ker lambda = k e_1^* = D(A/I),
    im lambda = I.                                        (7)

Both annihilators of I in A are zero. If I a=0, then e_i a=0
for i>=2, so a belongs to e_1 A. Multiplication by alpha_1
is injective on e_1 A: it takes its n path basis elements to
distinct allowed paths ending at 2. As alpha_1 is in I, a=0.
For a I=0, use a in Ae_1 and right multiplication by alpha_n
in the same way; its longest image is c_n, not c_1.

Let E=Hom_A(W,A), with (a h b)(w)=h(w a)b. The map

    A -> E,                a |-> [w |-> lambda(w)a]        (8)

is consequently injective. It is a bimodule map because lambda
is one. By (5), it is an isomorphism. Therefore

    E ~= A as A-bimodules.                                (9)

Every left regular map has image in I by (8), and lambda is
onto I. Thus the left canonical trace is I. Complementation
is an involution on the retained basis, so Dlambda=lambda
under the canonical double-dual identification. Dualizing all
the maps in (8) gives the right trace I as well. In the usual
notation, tau_L=tau_R=I.

Finite tensor-Hom duality identifies D(W tensor_A W) with E,
including its outer actions. Equation (9) gives

    W tensor_A W ~= W,
    W^(tensor_A m) ~= W for every m>=1.                    (10)

Even the maps induced by (6),

    lambda tensor W: W tensor_A W -> W,
    W tensor lambda: W tensor_A W -> W,

are isomorphisms. Their images are IW and WI. The duals of
W/IW and W/WI are the two annihilators of I, proved zero
above. The maps are therefore surjective, and (10) gives
equality of dimensions. These are ordinary tensor isomorphisms;
(4) records the failure of derived concentration.

## 4. The surviving factorization defect

Under (8), multiplication of E by its canonical trace satisfies

    IE=E I=I != E,             E/IE ~= A/I=k.              (11)

This quotient has a direct factorization meaning. Maps W->A
factoring through finite projective-injective modules are exactly
E e A: a map into Ae lies in E e, and a map Ae->A is determined
by an element of eA. Since E=A under (8), this subspace is AeA=I.
Thus lambda itself represents the nonzero class of 1 in (11).

In particular lambda has image in the projective-injective trace
I, but it does not factor through a projective-injective module.
Equality and idempotence of both trace ideals do not supply this
lifting. All powers of I have already stabilized, while their
action on E never reaches E. This persists with arbitrarily
long initial canonical Ext vanishing by (4).

## Canonical implications

This strengthens Claim 5's ordinary-power countertests. Unlike the
earlier four-dimensional example, the square here is the original
faithful DA, both traces are already equal and idempotent, and
the first higher-Tor defect can be delayed beyond any fixed range.
The same family shows that the new canonical Ext introduced
by socle deletion in Claim 10 need not be visible in first Ext,
or in any fixed initial range.

The result does not disprove IE=E under the full Tachikawa
hypothesis. It disproves substituting trace stabilization and
any fixed finite Ext range for that hypothesis, even with E a
regular bimodule. No new nilpotence or factorization consequence
of all-degree vanishing has been established. The universal
Tachikawa I proof remains open.

The cyclic source and its complementary-path trace retain the
provenance of homological-implications:79. The quotient resolution,
regular-dual bimodule map, and factorization defect are proved
directly here. No literature novelty claim, algebra-engine run,
data file, or manuscript edit is involved.
