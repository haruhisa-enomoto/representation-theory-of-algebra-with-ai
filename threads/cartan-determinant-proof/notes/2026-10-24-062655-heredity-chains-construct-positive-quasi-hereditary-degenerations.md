# Constructing a positive quasi-hereditary degeneration from a heredity chain

Date: 2026-10-24T06:26:55+09:00
Agent: /root
Status: proved/agent; not independently audited or owner-checked.

Let A be a split basic finite-dimensional algebra over any field. Suppose
A is supplied with a split heredity chain refined to remove one primitive
idempotent at each step. Write n for the number of simple modules.

We construct a finite multiplicative descending filtration F with
F^0 A=A and F^1 A=rad A such that B=gr_F A is split quasi-hereditary for
the corresponding heredity order. In particular B has semisimple degree
zero, C(B)=C(A), and finite global dimension. If M_n is the largest
basis weight used by the construction, then

    M_1=0,       M_n<=4 M_(n-1)+2,
    M_n <= 2(4^(n-1)-1)/3.                                      (1)

This is an explicit sufficient construction from a heredity chain. It
neither assumes that A itself admits a positive grading nor identifies
B with the ordinary radical-graded algebra. It does not supply a
heredity chain for an arbitrary algebra of finite global dimension.

## 1. The algebra at one heredity step

Let e be the primitive idempotent removed at the first step, f=1-e,
and I=AeA. Thus eAe=k and I is projective as a left A-module. The
multiplication map

    Ae tensor_k eA -> I                                        (2)

is an isomorphism. Indeed it is surjective and splits since I is
projective. Its kernel is a projective summand of a finite sum of Ae,
hence a sum of copies of the indecomposable projective Ae. Applying e
to (2) gives the identity eAe tensor eA -> eA, so the kernel has zero
e-part and must vanish.

Put

    L=fAe,       U=eAf,       C=fAf,       N=fIf.

Both L and U lie in rad A. Since e(rad A)e=0, we have UL=0. Restricting
(2) to f-f blocks identifies N with L tensor_k U, by multiplication.
It follows that N^2=0, NL=0, and UN=0. Therefore the actions of C on
L and U factor through

    R=C/N ~= A/I.

Choose a linear section sigma:R->C preserving the identity and the
primitive idempotents of R and respecting their Peirce blocks. Such a
section exists by choosing vector-space complements separately in each
block. The section is not asserted to be multiplicative. Its defect is

    phi(r,s)=sigma(r)sigma(s)-sigma(rs) in N.                    (3)

Thus, as a vector space with its displayed blocks,

    A = ke direct_sum L direct_sum U direct_sum sigma(R)
        direct_sum (L tensor_k U).                             (4)

The multiplication involving these blocks is completely controlled by
R, its left module L and right module U, the tensor product L U=N,
the zero product U L=0, and the bilinear defect phi. In particular the
actions on N are the outside actions on its tensor factors.

## 2. Lift an arbitrary positive quotient filtration

Suppose G is already a finite multiplicative filtration of R, with
G^0 R=R, G^1 R=rad R, and largest basis weight at most M. Extend it by
R in nonpositive degrees. Put

    L^p=G^p R L,       U^p=U G^p R                 for p>=0,

and extend both by L,U for p<=0. These are compatible filtered modules:
G^a R L^b is contained in L^(a+b), and U^b G^a R is contained in
U^(a+b). They vanish in degrees above M. Give N=L tensor U the
convolution filtration

    N^r=sum_(p,q>=0, p+q>=r) L^p tensor U^q,

with N^r=N for r<=0; the sum is finite after dropping zero terms.
Finite filtered vector spaces have

    gr N ~= (gr L) tensor_k (gr U).                             (5)

Choose K=M+1 and define, using the direct decomposition (4),

    F^r A = (ke if r<=0, otherwise 0)
            direct_sum sigma(G^r R)
            direct_sum L^(r-K)
            direct_sum U^(r-K)
            direct_sum N^(r-2K).                               (6)

The internal basis weights are 0 on e; between 0 and M on sigma(R);
between K and K+M on L and U; and between 2K and 2K+2M on N.
In particular F^0 A=A, and F^1 A consists of sigma(rad R), L, U, N,
which is exactly rad A. Indeed rad C=f(rad A)f and N is contained
in rad C, so rad R=(f(rad A)f)/N. Every lift under sigma of an element
of rad R therefore belongs to rad C. Together with L,U and N these
are precisely the radical blocks of (4); (6) leaves the original
primitive idempotents in degree zero.

The filtration is multiplicative. Quotient-module actions and the
product L U=N are compatible by their definitions. The products U L,
N^2, NL and UN are zero. It remains to check (3). For two adapted
basis vectors of R their weights sum to at most 2M, whereas every
nonzero vector of N has weight at least 2K>2M. Therefore every defect
term is strictly deeper than the required product degree. This proves
multiplicativity for products of section elements as well.

## 3. The heredity multiplication survives exactly

In B=gr_F A, the defect phi disappears from multiplication. The
remaining quotient is B_R=gr_G R. The e-incident modules are shifted
copies of gr L and gr U, and their product is their tensor product,
by (5). Thus

    B e tensor_k e B -> B e B

is an isomorphism: on the four vector blocks it is the identity on
ke, gr L, gr U and gr L tensor gr U, with the shifts from (6).
Also e B e=k. Consequently B e B is a heredity ideal: it is generated
by e, is projective as a left B-module, and satisfies
(BeB) rad(B) (BeB)=0. Its quotient is B_R.

This step therefore extends any positive quasi-hereditary quotient
filtration to a positive quasi-hereditary filtration of A. It gives
an actual construction of the multiplicative filtration, rather than
only a condition saying that heredity would be preserved if certain
unknown multiplication maps remained injective.

## 4. Induction and bounds

Start with the one-simple quotient k and its degree-zero grading.
Apply Sections 1--3 successively backwards through the supplied
heredity chain. At each stage the new heredity ideal and the already
constructed quotient chain give a split heredity chain in B.
The maximum new weight in (6) is

    2K+2M=4M+2,

which proves (1). All choices are finite vector-space splittings and
module images determined by the supplied algebra and heredity chain.
No source or target projective resolution needs to be guessed.

For completeness, the resulting global dimension is at most 2n-2.
At one step let h=gldim(B/BeB). The projective ideal sequence gives
pd_B(B/BeB)<=1, hence every quotient-algebra module has B-projective
dimension at most h+1. For any B-module X, the evaluation map

    Be tensor_k eX -> X

has image BeB X and a kernel K_X with eK_X=0, since its e-component
is the identity. Thus K_X is a quotient-algebra module. The domain is
B-projective, so pd_B(BeB X)<=h+2. The exact sequence with quotient
X/(BeB X), another quotient-algebra module, gives pd_B X<=h+2.
Inducting from k proves the stated bound.

Every primitive-idempotent block keeps its total vector-space
dimension under (6), so C(B)=C(A). The resulting finite graded simple
resolutions give det C_B(t)=1, and therefore det C(A)=1. The latter
conclusion is the already known quasi-hereditary case of CDC; the
content here for the current construction problem is the explicit
Cartan-preserving positively graded degeneration and its weight bound.

## 5. Relation to the current examples and the unrestricted goal

For the five-dimensional cyclic example, take e at the vertex with
one-dimensional corner. Its quotient is k, L and U are one-dimensional,
and K=1. Construction (6) assigns the two arrows weight one and their
nonzero composite weight two. It gives the usual finite-global-dimension
path grading. Unlike a Rees enlargement from weights (1,1,3), this
construction is free to choose a new filtration and need not include
that old one.

A heredity chain is an additional hypothesis. The supplied Happel
algebra of dimension eight has primitive-corner dimensions (2,2), so
it has no split primitive heredity ideal at which to start (2), although
its global dimension is three and it already has a suitable path
grading. Thus this induction cannot be the universal CDC proof.

The theorem does not claim that every finite global dimension algebra
has a quasi-hereditary Cartan-preserving replacement, that arbitrary
radical filtrations preserve heredity, or that the constructed B is
derived equivalent to A. The universal source construction remains open.

No computation or data output is used.

## Canonical implications

Claim 92 gives a source construction of a positive Cartan-preserving
finite-global-dimension fibre from a supplied split primitive heredity
chain, including a bound on its weights. The quasi-hereditary case of
CDC is already known; this result supplies a filtration constructor for
the present route, not a new unrestricted case or a universal target.
