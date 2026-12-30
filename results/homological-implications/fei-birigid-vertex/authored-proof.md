# Hom-orthogonality does not characterize vertex submodules

Date: 2026-09-28. Constructing author: `/root/paper_candidates`.
Evidence: complete symbolic constructing-agent proof, not independently
audited or owner-checked. No computation is used.

## Target and theorem

The existing ninth-campaign inventory
`.research-scratch/homological-implications/2026-09-27-ninth-campaign/papers/local-formal-conjectures.json`,
zero-based entry 60, records Jiarui Fei, *Combinatorics of F-polynomials*,
arXiv:1909.10151v3. The formal conjecture `conj:vertex` (Conjecture 4.9)
is in
`references/items/arxiv/1909.10151v3/source/Combinatorics-of-F-polynomials-07-31-21.tex`,
lines 825–827. It asserts: if M is E-birigid and L is a submodule of M,
then L is a vertex subrepresentation if and only if Hom(L,M/L)=0.

The standing setting is finite-dimensional basic algebras over C, with
relations permitted (lines 278–283, 312–320). E-birigid means both
E-rigid and dual-E-rigid (lines 391–406). A vertex subrepresentation is
the unique submodule whose dimension vector is a vertex of the convex
hull of all submodule dimension vectors (lines 336–342, 782–784).

**Theorem.** Over every field k, there is a connected basic
15-dimensional k-algebra A with four simple modules, an indecomposable
six-dimensional projective-injective left module P, and a submodule
L such that Hom_A(L,P/L)=0 but dim L is not a vertex of N(P). In
particular, over C this refutes the stated Conjecture 4.9.

Unlike the previously treated Conjecture 4.5, this argument has no
potential or variety-versus-scheme qualification: its contradiction is
the Hom-vanishing assertion itself. No Jacobian hypothesis is imposed
by this conjecture.

## The middle algebra and module

Let B be the path algebra of the Kronecker quiver

    u ==a,b==> v.

We use left modules represented by vector spaces at vertices and maps
in the displayed arrow directions; thus a=e_v a e_u and similarly for
b. The algebra B has basis e_u,e_v,a,b and dimension four.

For lambda in k let N_lambda be the representation with k at both
vertices and arrow maps a=1, b=lambda. We use only lambda=0,1, which
are distinct over every field. Put

    V = N_0 direct-sum N_1.

In bases respecting this decomposition, V_u=V_v=k^2, a acts by the
identity, and b by diag(0,1). In particular dim_k V=4.

We have Hom_B(N_0,N_1)=0. Indeed, a homomorphism is a pair of scalars
(r_u,r_v). Compatibility with a gives r_u=r_v, while compatibility
with b gives r_u=0.

## The framing algebra

Let DV=Hom_k(V,k), with right B-action defined by

    (f b)(x)=f(bx).

Define A as the vector space of block matrices

         [ alpha   0    0 ]
         [   m     b    0 ]
         [   r     f   beta],

where alpha,beta,r belong to k, b belongs to B, m belongs to V and
f belongs to DV. Multiplication is block multiplication, using the
balanced evaluation pairing DV tensor_B V -> k, f tensor m |-> f(m).
Explicitly, if primed letters denote a second element, its components
after multiplication are

    top diagonal:       alpha alpha'
    middle diagonal:    b b'
    bottom diagonal:    beta beta'
    middle/top block:   m alpha' + b m'
    bottom/middle:      f b' + beta f'
    bottom/top block:   r alpha' + f(m') + beta r'.

This multiplication is associative: the only mixed associativity
condition involving all three blocks is (f b)(m)=f(bm), which is
exactly the specified right action. The identity is diag(1,1_B,1).
Thus dim_k A=3+dim_k B+2dim_k V=15.

Write e_t and e_s for the top and bottom diagonal idempotents. Together
with e_u,e_v in the middle block, these form a complete set of four
primitive orthogonal idempotents. Indeed, their corners are all k.
The ideal consisting of the strictly lower block entries together
with rad B in the middle diagonal is nilpotent and its quotient is
k^4. It is therefore rad A, and A is basic with precisely four simples.

## A sincere indecomposable projective-injective

Take the left projective

    P=Ae_t=(k,V,k).

For x,z in k and y in V, the action is

    [alpha,0,0; m,b,0; r,f,beta] (x,y,z)
       = (alpha x, m x+b y, r x+f(y)+beta z).

This notation also specifies all module maps below. Since e_t A e_t=k,
P is indecomposable. Its dimension vector, in order (t,u,v,s), is
(1,2,2,1), so it contains every simple composition factor. An
indecomposable module lies in one block; its sincerity therefore shows
that A has only one block. Hence A is connected.

To prove injectivity explicitly, pair the right projective e_s A with
Ae_t by multiplication into e_s A e_t=k. In coordinates this pairing is

    <(r,f,beta),(x,y,z)> = r x+f(y)+beta z.

It is nondegenerate because it is the direct sum of two scalar
pairings and the vector-space duality DV times V. It is associative
with respect to A multiplication, so the map

    P -> D(e_s A),  p |-> (q |-> q p)

is an isomorphism of left A-modules. The target is injective, proving
that P is projective-injective.

In the source's definitions E(P,P)=0 follows from the minimal
projective presentation 0 -> P. Dually, dual-E(P,P)=0 follows from
the minimal injective presentation P -> 0. Thus P is E-birigid.

## The Hom-orthogonal nonvertex submodule

For any B-submodule U of V the subspace

    L_U=(0,U,k) subset (k,V,k)=P

is an A-submodule, as is immediate from the displayed action: its
middle component stays in U, and its bottom component may absorb the
arbitrary value f(y). Set L=L_(N_0). Then

    L=(0,N_0,k),       P/L=(k,N_1,0).

An A-linear map L -> P/L has zero components at t and s. Its middle
component must be B-linear N_0 -> N_1. Conversely every such B-map
extends by zero at t and s to an A-linear map: the off-diagonal
actions impose no further condition because the source t-component
and target s-component are zero. Therefore

    Hom_A(L,P/L) = Hom_B(N_0,N_1) = 0.

Now consider the two other submodules L_0=(0,0,k) and L_V=(0,V,k).
Their dimension vectors satisfy

    dim L_0 = (0,0,0,1),
    dim L   = (0,1,1,1),
    dim L_V = (0,2,2,1),
    dim L = (1/2)dim L_0 + (1/2)dim L_V.

The two endpoint vectors are distinct and both belong to N(P).
Consequently dim L is not a vertex of N(P), as claimed. Notice also
that L_(N_1) is a distinct submodule of the same dimension vector;
the failure is not an infinitesimal scheme effect.

This completes the theorem and the counterexample over C. All
arguments use just 0 and 1 and are valid over every field. If right
modules are preferred, replace A by A^op and retain the same module
spaces and maps under the standard left/right identification.

## Evidence and eligibility boundary

This proof was constructed for Conjecture 4.9 during the twenty-fourth
campaign. It does not inspect or reprove the previous Conjecture 4.5
closure. The framing construction, multiplication, duality and Hom
calculation are all explicit and symbolic; no finite computation or
machine certificate is a dependency.

The compact settled index and exact conjecture/author searches in
canonical ledgers and claim catalogs had no matching closure or
separate allocation for Conjecture 4.9. Current-source and forward
citation eligibility are handled separately. The theorem above is the
constructing author's completed argument, not an independent audit or
an owner-checked result.
