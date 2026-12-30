# The exact line-to-cube transport defect

Date: 2026-10-10T06:34:03+09:00
Agent: /root; constructing proof by /root/cotilting_construction
Constructing agent: /root/cotilting_construction
Status: proved/agent; not independently audited or owner-checked.
No QPA computation or new data is used.

## 1. Scope and the existing full-rank example

The ordinary225 placement already gives an ordinary selforthogonal module
with finite-global-dimension end algebra, proper admissible image, and as
many indecomposable summands as the ambient algebra has simples. Thus those
hypotheses alone do not imply generation, at the evidence level of claim48.
No general higher-projective-dimension Bongartz completion is invoked.

This note instead compares that construction with the cube. Its conclusion
is an exact obstruction to transporting the disk construction unchanged,
not a nonexistence theorem for another simultaneous ordinary generator.

## 2. The derived staircase embedding

Let H=k(1->2->3), with s=S3, i=P2, p=P1 and j=I2. Fix n>=2 and put
C=H^n. Let L be the radical-square-zero line on vertices0,...,n.
The ordinary staircase functor J sends its stalk at r to

    s^r j^(n-r)

and its projective disk at r<n to d_r=s^r p j^(n-r-1).
It sends the terminal simple projective to S=s^n. The sequences
0->s->p->j->0 realize the images of the elementary line extensions.

J is derived fully faithful. Indeed its projective images d_0,...,d_(n-1),S
are selforthogonal. Their only off-diagonal Homs are d_(r+1)->d_r and
S->d_(n-1), all one-dimensional, with every composition of two arrows
zero. These are exactly the source projective Homs. Tensoring their
bimodule gives the derived embedding, and the elementary sequences show
that it agrees with the ordinary exact staircase functor.

The cube quotient is a=DI tensor_C^L -, I=i^n. It restricts under J to
the line totalization quotient. Its right adjoint sends k to I, whereas
the line's right-adjoint object is transported to S. The actual inclusion
S->I gives

    0 -> S -> I -> Z -> 0.                              (1)

The induced map aS->aI is the identity on k, so aZ=0. Moreover
RHom(J Db(L),Z)=0: this follows on its projective generators from (1).
The map S->I is the counit of the right projection of I to im(J).

## 3. Where the nonzero scalar return resides

The auxiliary Serre functor satisfies S_C(S)=p^n and S_C(j^n)=I[n].
Since a kills p^n and a S_C I=k[n], applying a S_C to (1) gives

    a S_C S=0,       a S_C Z=k[n].                     (2)

Thus the quotient Z, which is absent from the original line, carries
the entire nonzero scalar return. Keeping the transported line's
right-adjoint object S would retain the old zero scalar.

## 4. The actual terminal map

Let X be an A-valued ordinary line complex X^0->...->X^n, with A-projective
terms. Both S and I are C-projective. Evaluation at the all-3 and all-2
vertices gives

    RHom_C(Z,JX) = [ X^0 -> X^n ]                     (3)

in cochain degrees0,1. The differential is the action of the unique cube
path from all-2 to all-3. Under J this is the length-n line path, hence
zero for n>=2.

There is a unique nonzero auxiliary extension, up to scalar,

    0 -> d_(n-1) -> Z' -> Z -> 0.                     (4)

It is the pushout of (1) along the inclusion S->d_(n-1), and can be
written (I direct_sum d_(n-1))/diagonal(S). It is an ordinary exceptional
module of dimension2^n+2. Its projective presentation uses S and the
two projectives I,d_(n-1). Therefore the actual Hom complex is

    RHom_C(Z',JX)
      = [ X^0 direct_sum X^(n-1) --(0,d_X^(n-1))--> X^n ]. (5)

For an A-projective P, the degree-one group after tensoring P is
Hom_A(P,H^n(X)). Thus the last disk extension replaces the terminal term
defect by actual terminal cohomology; it does not kill that cohomology.
For the fixed five-term representative of T, H^n(X)=H^0(T)=E, so this
defect is nonzero. These formulas retain the actual connecting map, not
only the dimensions of its source and target.

This opens a different repair: universal extensions against the whole
ordinary line block, rather than further disk summands. Such a repair
and its smaller auxiliary realization are developed in the companion
`2026-10-10-063403-ordinary-two-path-placement-with-a-full-preimage-generator.md`.

## Canonical implications

The old line transport loses precisely the object carrying the nonzero scalar return. Its terminal extension leaves actual cohomology E; the companion two-path construction repairs that defect by universal extensions.
