# A faithful corner obstructs all determinant-unit filtrations

Date: 2026-10-24T07:34:46+09:00
Agent: /root
Recorded by: /root; constructing provenance retained.

Status: proved/agent over every field, not independently audited or
owner-checked. All module identifications below are explicit. No algebra
or module computation is used.

There is an eleven-dimensional split basic algebra with Cartan determinant
one which admits no positive determinant-unit filtration. Its Cartan matrix
is also realized by an algebra of global dimension two. Thus a successful
weighted lift of the Cartan matrix does not by itself solve the filtration
problem for a particular multiplication. The no-U algebra has infinite
global dimension; it does not refute universal existence on finite-global-
dimension sources.

Use right modules and let Cartan rows index projectives. Transposition
changes none of the determinant assertions.

## 1. A general faithful-module obstruction

Let R be a finite-dimensional split local k-algebra with radical L, and
let M be a faithful left R-module with

    dim M=dim L=r>0.

Let N=k be the right R-module through R/L=k. Form the generalized matrix
algebra

    A = [ R  M ]
        [ N  k ],

with both pairings M tensor_k N -> R and N tensor_R M -> k zero. The
usual block multiplication is associative. Its radical is

    J = [ L  M ]
        [ N  0 ],

which is nilpotent, and its Cartan matrix is

    C(A) = [ r+1  r ]
           [  1   1 ],         det C(A)=1.               (1)

Suppose F were a positive multiplicative radical filtration with graded
Cartan determinant one. Restrict to the four blocks. Write P(t) for the
Hilbert polynomial of L, Q(t) for that of M, and let b>=1 be the single
filtration degree of N. Then

    det C_F(t)=1+P(t)-t^b Q(t).

Thus determinant one forces

    P(t)=t^b Q(t),       maxdeg L=b+maxdeg M.             (2)

Choose a nonzero x in the top filtration layer of L. Every element of
M lies in F^1. By multiplicativity,

    xM subset F^(maxdeg L+1) M=0,

using (2). This contradicts faithfulness. Hence no such F exists.

The argument uses dimensions and multiplication of actual filtered
subspaces, not an assumption that a selected basis is homogeneous.
Changing primitive idempotent lifts cannot evade it: complete systems
of lifts of the two simple idempotents are conjugate, and transporting a
filtration by that inner automorphism restores the displayed blocks.

## 2. The eleven-dimensional example and its infinite resolutions

Take U=W=k^2, L=Hom_k(U,W), and R=k direct_sum L with L^2=0. Let

    M=U direct_sum W,

with a scalar acting by that scalar and l in L acting by l on U and
by zero on W. This representation of R is faithful. Here dim R=5,
dim M=4 and dim N=1, so dim A=11 and

    C(A)=[[5,4],[1,1]].                                (3)

The only nonzero products of radical vectors are the action L times U
into W. Thus J^2 is W in the 1,2 block and J^3=0.

For the right projectives P_i=e_i A, one has

    rad P2=N ~= S1.

The radical of P1 consists of L at vertex 1 and U direct_sum W at
vertex 2. The subspace U at vertex 2 is a direct summand S2^2: no
radical multiplication starts nontrivially from it, since both matrix
pairings vanish. Its complementary submodule is

    K=(L at vertex 1, W at vertex 2),

with the displayed L-times-U action. Consequently

    Omega S1=K direct_sum S2^2,       Omega S2=S1.         (4)

Minimal projective covers preserve direct sums, so Omega^2 S1 contains
S1^2 as a direct summand. Iterating gives nonzero syzygies in arbitrarily
high degrees. Both simples therefore have infinite projective dimension.
This proves the needed singularity directly, independently of a no-loop
theorem or the Cartan determinant.

There is an unbounded family with the same mechanism. For any r>=4 let
U=k^2 and W=k^(r-2). In Hom(U,W) take the r-dimensional subspace spanned
by all r-2 elementary maps from the first basis vector of U to W, and
by the two maps from the second basis vector to the first two basis
vectors of W. Put R=k direct_sum L and M=U direct_sum W as before.
The representation remains faithful, dim M=dim L=r, and (1)--(4) apply,
with dim A=2r+3 and the same S2^2 summand. Every algebra in this family
has determinant one and no determinant-unit positive filtration.

## 3. The same Cartan matrix has a finite-global-dimension realization

For any r>=1 take arrows a_1,...,a_r:1->2 and b:2->1. Retain precisely
the length-two paths a_i b and kill every b a_i. All paths of length
three are zero. The algebra H_r has basis

    e1,e2, a_1,...,a_r,b, a_1b,...,a_rb,

dimension 2r+3 and Cartan matrix (1). Its projective radicals are

    rad P1=direct_sum_i a_i H_r ~= P2^r,
    rad P2=bH_r ~= S1.

Hence pd S1=1, pd S2=2 and gldim H_r=2. The usual path grading gives

    C_(H_r)(t)=[[1+r t^2,r t],[t,1]],
    det C_(H_r)(t)=1.                                  (5)

The square-zero law with the same Peirce dimensions also has a unit
filtration: put weight two on its r loops and weight one on its r+1
off-diagonal basis vectors. Thus the faithful example's obstruction
cannot be read from C or from its cofactor signs.

## 4. Why this pair does not refute the universal filtration route

There is an exact reason the two examples cannot be used as the good
and bad points of a single irreducible fixed-Cartan family with a
finite-global-dimension point. In fact every finite-global-dimension
split basic algebra with Cartan matrix (1) is isomorphic to H_r.

To prove this last assertion, write its four blocks as R,M,N,k. The
radical of R has dimension r, M has dimension r, and N has dimension
one. The reverse pairing NM is zero, since a product of radical
vectors lies in rad A and the 2,2 radical block is zero. Let I=MN,
a two-sided ideal of R. Associativity gives

    I^2=0,        IM=0,        NI=0.                   (6)

The no-loop theorem for finite-dimensional split algebras of finite
global dimension says e1 J e1=e1 J^2 e1. Thus

    rad R=(rad R)^2+I.

In R/I its nilpotent radical equals its square, so it is zero. Hence
rad R=I. The map M tensor_k N -> rad R is now a surjection between
r-dimensional spaces and therefore an isomorphism. Equation (6) makes
all remaining radical actions zero. Choosing a basis of M and a
nonzero basis vector of N identifies the multiplication with H_r.

Conversely the full-rank condition on this pairing defines an open
subset of the fixed-Cartan radical-law space, and every law in it is
H_r by the same argument. Thus H_r has an open orbit, and all
finite-global-dimension points in this stratum lie in that orbit.
Its orbit closure satisfies the closed identity

    (e1 J e1)(e1 A e2)=0.                              (7)

The faithful example violates (7). Any irreducible component containing
a finite-global-dimension point has the H_r orbit as a nonempty open
subset and hence as a dense subset. It is therefore contained in that
orbit closure and cannot contain the faithful example.

The no-loop input is Igusa--Liu--Paquette, *A proof of the strong no loop
conjecture*, arXiv:1103.5361v1, local source
`references/items/arxiv/1103.5361v1/source/arxiv-source.tex`, lines 509--530.
It is used only for this classification of the finite-global-dimension
stratum. The no-U obstruction and the singularity proof in Sections 1--2
are independent direct arguments.

The component observation was suggested by /root/geometric_orientation
after the faithful-module construction was supplied by /root. This is
constructing proof development, not an independent audit.

## 5. Consequence

The multiplication-dependent obstruction supplies an exact test case
beyond the cofactor criterion. Its Cartan matrix has a unit polynomial
lift and a finite-global-dimension realization, but that does not supply
compatible weights for every multiplication. The open finite-global-
dimension orbit is contained in the closed U locus, whereas the faithful
no-U laws lie on other components. Neither Cartan data alone nor finding
a singular no-U law settles the universal source question.

## Canonical implications

Claim 96 now includes a multiplication-dependent obstruction even when the
Cartan matrix has a finite-global-dimension realization. The source in the
obstruction has infinite global dimension; the explicit component separation
prevents it from supplying a counterexample to universal source existence.
