# Commutative projectivity at the regular Hilbert vector

Date: 2026-09-13T04:54:17+09:00
Agent: /root
Status: proved/agent

The proofs have been checked by their author, not independently or by the
owner. Publication novelty is unassessed. This closes the first possible
module dimension in the indicated commutative family; the universal
Tachikawa II target remains open.

All modules are finite left modules over an arbitrary field k. All
gradings are internal integer gradings. Write H_M(z) for the Hilbert
series and E_M(z)=sum_d dim_k End_A(M)_d z^d, with degree-d maps
raising degree by d.

## 1. Projectivity from two finite graded dimension lists

**Theorem.** Let A be a connected nonnegatively graded commutative
Frobenius k-algebra with

    H_A(z)=1+ez+ez^2+z^3,      e>=1.

If a finite graded A-module M satisfies

    H_M(z)=E_M(z)=H_A(z),                              (1)

then M is isomorphic to the graded regular module A.

The theorem does not assume self-orthogonality, a linear resolution,
Koszulity, generation of A in degree one, or a restriction on k.
Its hypothesis consists of the two finite graded dimension lists in
(1). The use of commutativity in the proof is explicit.

**Corollary.** Suppose e>=5. Every ordinary self-orthogonal module M
over A with dim_k M<=dim_k A is projective. In particular, a nonzero
projective-free self-orthogonal module, if one exists, must satisfy

    dim_k M >= 2 dim_k A = 4e+4.                       (2)

The factor two in (2) uses Hilbert divisibility, proved in section 4;
it is not a claim of existence at the next dimension. The corollary
also holds for bicharacter twists of such algebras when their positive
grading is a coarsening of the free-abelian grading being twisted.

## 2. A cut inequality without commutativity

For this section A need only be connected graded Frobenius with the
displayed Hilbert series. Suppose a nonprojective graded M satisfies
(1). Its dimension equals dim A, so it has no projective summand.
The simple essential socle A_3 annihilates M: otherwise a map A->M
nonzero on soc A is injective and splits, making M projective.

We have End_A(M)_0=k and no negative-degree endomorphisms. Every
linear map top(M)_i->soc(M)_j gives an endomorphism of degree j-i.
The case j<i is therefore impossible. The case j=i would give a
nonzero noninvertible degree-zero endomorphism and is also impossible.
Here M is not semisimple: (1) gives End_0 dimension one while M
has nonzero components in several degrees.

The degree-zero top and degree-three socle are one-dimensional. If
there were no other top degree, A would surject onto M; if there
were no other socle degree, M would embed in a shift of A. Equality
of dimensions would make either map an isomorphism. The strict
top/socle separation therefore forces

    H_top(M)=1+r z,       H_soc(M)=s z^2+z^3,
    r,s>=1,              r+s<=e,       rs<=e.            (3)

The last two inequalities count top-to-soc maps in degrees two and
one. These are the earlier necessary conditions from
[the mixed-generation note](2026-09-13-042726-syzygy-invariant-euler-defects-and-mixed-generation.md),
section 4.

There is a further restriction. Put U=A M_0 and V=M/U. Since A_3 M=0,

    H_U=1+(e-r)z+u z^2,
    H_V=r z+(e-u)z^2+z^3,           1<=u<=s.            (4)

Indeed U_2 is contained in soc(M)_2. If u=0 and e-r>0, then U_1
would be a nonzero degree-one socle of M. But e-r>=s>=1 by (3).
The quotient V is generated in degree one, with r generators.

Every degree-zero map V->U gives a square-zero endomorphism of M
by quotient and inclusion. Since End_A(M)_0=k, this gives

    Hom_(gr A)(V,U)=0.                                 (5)

The defining extension 0->U->M->V->0 does not split in gr A, since
otherwise End_A(M)_0 would contain a nontrivial idempotent.

Take the graded projective cover P->V, where P consists of r copies
of A generated in degree one, and put K=ker(P->V). Then K has no
component below degree two, and

    dim K_2=er-(e-u)=e(r-1)+u.

Because U has no component above degree two, every linear map
K_2->U_2 extends uniquely to a degree-zero A-map K->U by setting
all higher components to zero. This is A-linear: positive-degree
elements kill U_2 and take K_2 to higher degrees. Hence

    dim Hom_(gr A)(K,U)=u[e(r-1)+u],
    dim Hom_(gr A)(P,U)=r(e-r).

Apply Hom_(gr A)(-,U) to 0->K->P->V->0. Equation (5) gives

    dim Ext^1_(gr A)(V,U)
      =u[e(r-1)+u]-r(e-r) >= 1.                        (6)

Since the expression increases with u>=1, replacing u by its upper
bound s gives the useful symmetric inequality

    r^2+s^2+e(rs-r-s) >= 1.                            (7)

In particular r=s=1 is impossible: (3) requires e>=2, whereas (7)
would require 2-e>=1. This exclusion does not require commutativity
or any Ext vanishing for M.

## 3. Commutativity forces precisely the excluded case

Now suppose A is commutative. Multiplication by any element of A_1
is an A-linear degree-one endomorphism of M. Evaluation at a fixed
nonzero m_0 in M_0 therefore gives a linear map

    ev: End_A(M)_1 -> M_1

whose image contains A_1 m_0=U_1, of dimension e-r.

On the other hand, the rs-dimensional space of top-to-soc maps

    top(M)_1 -> soc(M)_2

embeds in ker(ev): all these endomorphisms kill M_0. Therefore

    e = dim End_A(M)_1 >= (e-r)+rs,

so s<=1. As s>=1, it follows that s=1.

Apply the same argument to the vector-space dual DM, shifted to
have support in [0,3]. Commutativity makes it a left A-module again;
its Hilbert and endomorphism Hilbert series still equal H_A.
Duality exchanges top and socle, so its corresponding top multiplicity
is s and its socle multiplicity is r. The same inequality gives r=1.
This contradicts section 2. Thus M cannot be nonprojective, proving
the theorem. Its Hilbert support fixes the grading shift of the free
rank-one module to be zero.

For a noncommutative algebra, multiplication by a general element of
A_1 is not an endomorphism of a left module. Thus the dimension
estimate in this section cannot be used merely because A is symmetric
or Frobenius. Inequality (7) remains available in that setting.

## 4. Divisibility and the smallest possible ordinary dimension

This section extends the earlier odd-e coefficient argument to every
integer e>=5. Commutativity is not needed until applying section 1.
Let A be connected graded Frobenius with H_A=1+ez+ez^2+z^3, and let
M be a nonzero graded self-orthogonal module. The Euler identity gives

    E_M(z)=z^3 H_M(z)H_M(z^-1)/H_A(z).                  (8)

Put c=e-1>=4. The factors in

    H_A(z)=(1+z)q(z),       q(z)=1+cz+z^2

are distinct, irreducible over Q, and reciprocal up to Laurent units.
For q, c^2-4 lies strictly between (c-1)^2 and c^2. Primality and
reciprocity in (8) force both factors to divide H_M. Since H_A is
monic with constant coefficient one, Gauss's lemma gives

    H_A divides H_M in Z[z,z^-1],
    2e+2 divides dim_k M.                              (9)

Suppose dim M=2e+2. Write H_M=qS with integral Laurent S and S(1)=2.
Let P be the sum of the positive coefficients of S and N the sum of
the absolute values of the negative coefficients. Thus P-N=2.
At a negative coefficient s_j, nonnegativity of [z^(j+1)]qS implies

    c|s_j| <= max(s_(j-1),0)+max(s_(j+1),0).

Sum over all negative coefficients. Each positive coefficient is
counted at most twice, so cN<=2P and (c-2)N<=4.

For c>=5, a nonzero N must equal one. Its single -1 coefficient
would require neighboring positive coefficients of total at least c,
although P=3, a contradiction. For c=4, N<=2. The cases N=1 or a
single -2 likewise require more positive mass than is available.
If there are two -1 coefficients, their positive neighbors require
total mass at least eight unless they share a neighbor. In the latter
case their positions differ by two, and P=4 forces that shared
neighbor to be 4 and all other positive coefficients to vanish.
The extremal coefficients of S, and hence of qS, are then negative.
This is again impossible. Thus S has no negative coefficient.

It follows that S is a sum of two Laurent monomials. Divisibility
by 1+z and q(-1)!=0 force their exponents to have opposite parity.
After an overall shift,

    H_M=q(z)(1+z^d),        d>=1 odd.

Equation (8) then gives

    E_M=z^(1-d) q(z)(1+z^d)^2/(1+z).

For odd d>=3, the coefficient of z^2 in
q(z)(1+z^d)/(1+z) is 2-c<0. Multiplication by 1+z^d leaves that
coefficient unchanged, contradicting nonnegativity of E_M.
Therefore d=1 and

    H_M=z^a H_A,          E_M=H_A.                      (10)

These arguments use integer dimensions; they do not reduce dimension
identities modulo the characteristic of k.

For an ordinary self-orthogonal M, rigidity supplies a compatible
grading over its original field by
[the all-field grading proof](2026-09-13-000457-bicharacter-twists-and-tachikawa-for-quantum-complete-intersections.md),
sections 1–2. Equations (9)–(10) therefore apply. In the commutative
case, section 1 proves projectivity when dim M=dim A, while (9)
excludes every positive smaller dimension. This proves the corollary.

For a bicharacter twist, use rigidity to grade M by the full
free-abelian grading group and untwist it. Claim 164 preserves its
ordinary positive self-Ext and its vector-space dimension. Apply the
commutative corollary and transport projectivity back. The positive
coarsening of the algebra grading is needed to apply section 1 to the
untwisted algebra.

## 5. What this closes and what remains

The preceding stable-defect note showed that repeating the Euler
identity on syzygies adds no new equation. The present proof uses
information that identity does not encode by itself: the canonical
submodule generated by M_0, its extension by the quotient, and the
endomorphisms supplied by commutative multiplication.

The commutative regular-Hilbert case is now closed, including modules
whose generators lie in different degrees. Without commutativity,
(7) excludes r=s=1 but need not exclude r,s>=2. In the commutative
case, modules of larger dimension may have a nontrivial degree-zero
endomorphism radical; the proof does not make that radical disappear.
No reduction of all self-orthogonal modules to the case (1) has been
proved. No general proof or counterexample to C is claimed.

## Canonical implications

Claim 76 is strengthened by the all-e>=5 divisibility statement and
the commutative projectivity theorem at the regular Hilbert vector.
The cut inequality remains in this proof note, not a separate claim
or campaign resolution. The universal goal and resolution counts
are unchanged. No manuscript or data/ file was produced.
