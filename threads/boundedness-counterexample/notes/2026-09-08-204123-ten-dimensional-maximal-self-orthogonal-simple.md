# A self-orthogonal simple with infinite pd and id, and its bi-perpendicular modules

Date: 2026-09-08T20:41:23+09:00
Agent: /root and /root/gsc_n2; lead-curated after independent normal-form and resolution checks
Status: proved/agent over every field; supporting computation verified over GF(2) and Q

All path products below are in traversal order, and modules are right
modules unless a left module is explicitly indicated.

## 1. The algebra and the all-degree counterexample to the dichotomy

Let k be any field. Take vertices 0,1, arrows

    a:0->1,  c:1->0,  x:1->1,  y:1->1,

and define the monomial algebra

    A=kQ/(ax, x^2, yx, y^2, yc, ca).                    (1)

The surviving paths are

    e_0,e_1,a,c,x,y,ay,ac,xy,xc.

Thus dim A=10, and rad(A)^3=0. All displayed quadratic paths have
no surviving continuation, so there are no omitted longer basis
paths.

Let S=S_0. The two indecomposable right projectives have bases

    P_0=e_0A: e_0,a,ay,ac,
    P_1=e_1A: e_1,x,y,c,xy,xc.

The radical of P_0 is aA=span(a,ay,ac). The projective cover
P_1->aA is left multiplication by a, and its kernel is
xA=span(x,xy,xc). Left multiplication by x gives a projective
cover P_1->xA whose kernel is again xA. The map

    a |-> x,  ay |-> xy,  ac |-> xc

is an isomorphism aA->xA. Hence the following is an exact minimal
projective resolution:

    ... -> P_1 --x--> P_1 --x--> P_1 --a--> P_0 -> S -> 0.
                                                               (2)

Every differential has radical image, and every displayed projective
is nonzero. Therefore pd_A S is infinite. But Hom_A(P_1,S)=0, so
applying Hom_A(-,S) to (2) gives

    Ext_A^i(S,S)=0 for every i>0.                         (3)

The injective dimension is infinite as well. To check the other
side directly, the left projectives have bases

    Ae_0: e_0,c,ac,xc,
    Ae_1: e_1,a,x,y,ay,xy.

The radical of Ae_0 is Ac=span(c,ac,xc), isomorphic to
Ay=span(y,ay,xy). Right multiplication by c has kernel Ay, and
right multiplication by y on Ae_1 has image and kernel Ay. Thus
the left simple DS has minimal resolution

    ... -> Ae_1 --y--> Ae_1 --y--> Ae_1 --c--> Ae_0 -> DS -> 0.
                                                               (4)

Consequently id_A S=pd_{A^op}(DS) is infinite.

This is a self-orthogonal module with both projective and injective
dimension infinite over a two-simple quadratic monomial algebra.
It refutes extending the pd<=1 or id<=1 dichotomy to the infinite-
global-dimension monomial case. It is not a Boundedness counterexample:
S has one indecomposable type whereas A has two simple types.

## 2. Exact conditions for simultaneous positive-Ext orthogonality

For any finite right module N write N_i=Ne_i and use a,c,x,y also
for its arrow maps. From (2),

    Ext_A^1(S,N) = ker(x:N_1->N_1) / im(a:N_0->N_1),
    Ext_A^i(S,N) = ker x / im x,  i>=2.                 (5)

Dualizing (4) gives

    Ext_A^{>0}(N,S)=0
       iff ker y=im y and ker c=im y.                  (6)

For example the degree-one dual quotient is ker(Dy)/im(Dc), so
its vanishing is exactly ker c=im y. Thus N is simultaneously
positive-Ext orthogonal to S in both directions precisely when

    ker x=im x=im a,
    ker y=im y=ker c.                                  (7)

These are all-degree equivalences, not finite Ext-window tests.

## 3. Complete linear normal form of this bi-perpendicular category

Assume (7). Both x and y are exact square-zero operators, so
dim N_1=2r and rank x=rank y=r. The relation yx=0 implies
im y is contained in ker x. Equal dimensions therefore give a
single subspace

    L=im x=ker x=im y=ker y.

In particular xy acts as zero too. Choose a complement V of L in
N_1. Both x and y induce isomorphisms V->L. Choosing bases through
x puts the operators in row-action form

    N_1=V direct-sum L,
    x = [[0,I],[0,0]],
    y = [[0,B],[0,0]],   B in GL_r(k).                 (8)

The map a is onto L, and c has kernel L and is injective on V.
The relation ca=0 gives im c contained in ker a. Therefore choose

    N_0=C direct-sum Z direct-sum A_0,

where C=im c, Z complements C in ker a, and a maps A_0 isomorphically
to L. Normalize c:V->C and a:A_0->L to identities. The space Z is
a split direct sum of copies of S. Hence every such N has the form

    N = S^z direct-sum N(B),                            (9)

where N(B) has dimension vector (2r,2r), vertex spaces
N(B)_0=C direct-sum A_0 and N(B)_1=V direct-sum L, with matrices

    a = [[0,0],[0,I]],       c = [[I,0],[0,0]],
    x = [[0,I],[0,0]],       y = [[0,B],[0,0]].          (10)

Conversely these matrices satisfy (1) and (7) for every invertible
B, so the normal form is exact over every field. The case r=0
is just N in add(S).

## 4. Every nonzero matrix part has a first self-extension

For D in M_r(k), keep a,c,x fixed and replace the y block B by
B+epsilon D over k[epsilon]/(epsilon^2). All relations in (1)
remain satisfied, so this defines a self-extension of N(B).

Determine when this extension splits. An infinitesimal change of
basis at the two vertices which preserves the fixed maps x,a,c
must have the form

    f_1 = [[P,Q],[0,P]],
    f_0 = [[P,0],[R,P]],                                (11)

where P,Q,R are arbitrary r-by-r matrices. This follows directly:
commuting with x forces the lower-left block of f_1 to vanish
and its two diagonal blocks to agree; the a and c equations force
the displayed diagonal blocks and zero block of f_0.

The resulting y variation is PB-BP. Thus the deformation above
is split precisely when D lies in im(ad_B), and it yields an
injection

    Coker(ad_B:M_r(k)->M_r(k)) -> Ext_A^1(N(B),N(B)).    (12)

The blocks Q and R do not change y. Matrix trace kills every
commutator and is surjective, using a matrix unit of trace one.
Therefore the cokernel in (12) is nonzero whenever r>0. This
argument also works when char k divides r: it does not divide
by r or use the trace of the identity matrix.

Consequently every rigid module simultaneously positive-Ext
orthogonal to S in both directions belongs to add(S). Since S
is self-orthogonal, it follows that

    S direct-sum N self-orthogonal  =>  N in add(S).    (13)

Thus S is maximal with respect to adjoining new self-orthogonal
summands, with just one type over a two-simple algebra. This
terminology is the explicit property (13); it is not an asserted
counterexample to any differently formulated maximal-self-
orthogonality conjecture.

The example therefore both refutes the pd/id route and closes
the direct attempt to obtain a Boundedness witness by enlarging S.

## 5. Finite exact QPA checks and their scope

The [computation record](../../../results/boundedness-counterexample/ten-dimensional-simple.md)
records a completed exact check over GF(2) and Q, using the QPA Rust port
through its Python bindings, package qpa-rust 0.1.0. The
[verifier](../../../experiments/boundedness-counterexample/verify_ten_dimensional_simple.py)
recomputes both the right-module and opposite-algebra certificates from the
presentation. The machine-readable output is
data/boundedness-counterexample/ten-dimensional-simple.json.

In both fields and on both sides the engine verifies dimension 10,
syzygy dimension vector (1,2), and an explicit nonzero period-one
syzygy model. Projective terms in degrees zero through six have dimension
vectors (2,2), then six copies of (2,4). Self-Ext in degrees one through
six vanishes. For N(B) with r=1 and B=1, both perpendicular Ext windows
through degree four vanish and first self-Ext has dimension one.
The written resolutions and normal-form proof establish the all-degree,
all-field statements; the finite checks are supporting evidence.

## Canonical implications

The finite-global-dimension hypothesis in claim 64 cannot be removed from
its projective/injective dimension dichotomy. Moreover S cannot be enlarged
to a Boundedness witness. Its maximality concerns adjoining summands; it
is not a counterexample to the Maximal Self-Orthogonal Conjecture, which
asserts maximality for Wakamatsu tilting modules. See Haruhisa Enomoto,
*Maximal self-orthogonal modules and a new generalization of tilting modules*,
arXiv:2301.13498v2, local source
`references/items/arxiv/2301.13498v2/source/arxiv-source.tex`, lines 993--1019.
The unrestricted Boundedness Conjecture remains open. Publication novelty
has not been checked.
