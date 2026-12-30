# Balanced restriction sequences certify a nonserializable simultaneous contraction

Date: 2026-10-24T09:49:08+09:00
Agent: /root/field_reductions (construction); /root (integration)
Constructing agent: /root/field_reductions
Status: proved/agent over every field; not independently audited or
owner-checked.

A finite sequence of actual balanced module presentations can certify
the sign of a simultaneous radical-row contraction even when the
source-resolution dependency graph is cyclic. The theorem below also
proves finite global dimension of the contracted algebra; it does not
assume that finiteness or a determinant identity as part of the certificate.

The entire thirteen-dimensional family A_t of Claim 109 has such a
contraction onto one fixed five-dimensional algebra B. For t!=0 no
single Claim 108 contraction can start, so this is an actual mechanism
beyond serializable source quotients. The bimodule A_t/B is not derived
tensor-nilpotent, ruling out that separate proposed explanation of this
particular cancellation.

Universal availability of a balanced restriction certificate remains
open. This note constructs and proves a sufficient method and its
all-field example; it does not redefine the CDC goal.

We use right modules, traversal-order path multiplication, and Cartan
matrices C_A(i,j)=dim e_iAe_j with projectives indexing rows.

## 1. Balanced moves are actual exact-sequence certificates

Let B be any finite-dimensional split basic algebra, with right
projectives P_i=e_iB. No global-dimension hypothesis on B is imposed.
Consider an indexed tuple (T_1,...,T_n) of finite right B-modules.
For distinct indices i,j and integers a,b>=0, allow the following move:

    0 -> T_i^a -> T_i^(a+1) direct_sum T_j^b
      -> T_i' -> 0,                              (1)

where the displayed sequence is required to be actually exact. Replace
T_i by T_i' and leave the other entries fixed. We call this a balanced
presentation move. The maps in (1), including injectivity and exactness,
are part of the certificate.

One may also use an actual extension move

    0 -> T_i -> T_i' -> T_j^b -> 0.               (2)

This second kind is included to allow the usual extension construction;
the new feature is (1) with a>0. Such a presentation may contain the
module being replaced in both the kernel and the middle term. It need
not be an extension of T_i by copies of T_j.

Both moves imply, in the Grothendieck group of finite B-modules,

    [T_i']=[T_i]+b[T_j].                          (3)

Thus their row operation is I+bE_ij, with nonnegative b. This is a
consequence of an actual sequence, not a hypothesis on an Euler matrix.

They also preserve finite projective dimension when it is already
known for the current tuple. More precisely, (1) gives

    pd_B T_i' <= max(pd_B T_i+1, pd_B T_j),        (4)

and (2) gives pd_B T_i'<=max(pd_B T_i,pd_B T_j). Starting from the
projective tuple, after q balanced presentation moves every module
in the tuple therefore has projective dimension at most q. Split
cases can give sharper bounds, but no sharp bound is needed here.

The difference from an extension-only criterion is real. In the
example below the first endpoint is P_0^2 direct_sum S_1 and is not
projective. An extension of one projective by another is projective
and split, so a sequence of extension moves starting from the
projective tuple cannot produce that endpoint. The balanced move can.

## 2. The simultaneous contraction theorem

Let A be finite-dimensional and split basic with gldim A=d<infinity.
Choose right A-submodules

    M_i subset rad(e_iA)

and form the unital subalgebra

    B=direct_sum_i (k e_i direct_sum M_i).         (5)

Its closure follows because direct_sum M_i is a right A-ideal stable
under left multiplication by the e_i. Its radical is direct_sum M_i,
and B/rad B=k^n. In particular the A-simples restrict to all the
B-simples with the same labels. Put

    X_i=(e_iA)_B.

Theorem. Suppose a finite sequence of moves (1)--(2), starting from
the indexed tuple (e_iB)_i, ends in a tuple isomorphic, entry by entry,
to (X_i)_i. If the sequence uses q balanced presentation moves, then

    pd_B A<=q,
    gldim B<=d+q,
    C_A=R C_B,       det C_A=det C_B,              (6)

where R is a positive elementary word. If the moves occur in order
1,...,r and have factors F_l=I+b_l E_(i_l,j_l), then precisely

    R=F_r ... F_2 F_1.                            (7)

The later operations multiply on the left. If some M_i is proper in
rad(e_iA), the construction also has the strict dimension decrease

    dim B=dim A-sum_i dim(rad(e_iA)/M_i)<dim A.   (8)

Proof. Equations (3) and (7) follow successively from the actual exact
sequences. Taking dimension vectors gives C_A=R C_B; no inverse of
C_A or C_B is used to define the certificate. Every factor F_l has
determinant one, proving the sign equality.

Equation (4) and its extension counterpart prove pd_B X_i<=q, hence
pd_B A<=q. Restrict a finite A-projective resolution of a simple.
Its terms are direct summands of finite sums of A_B and have projective
dimension at most q. A length-d resolution by modules of projective
dimension at most q gives projective dimension at most d+q. The
restricted simples exhaust the B-simples, so B has the asserted finite
global dimension. Finally (8) is the row-by-row dimension calculation
from (5).

The theorem does not assume that B already has finite global dimension,
that the source Q_i=rad(e_iA)/M_i resolve away from their own vertices,
or that their dependency graph is acyclic. Its finite objects and maps
live in the restriction category over the proposed subalgebra B.

For a compact two-row instance, it is enough to give actual sequences

    0 -> P_s^a -> P_s^(a+1) direct_sum P_t^b
      -> X_s -> 0,
    0 -> P_t -> X_t -> X_s^m -> 0,               (9)

and leave other rows unchanged. They give the ordered factor

    R=(I+mE_ts)(I+bE_st),

whose s,t block is [[1,b],[m,1+mb]]. This is a finite module certificate
for the cyclic correction, not an assumption that the block has that
Euler matrix.

## 3. One fixed subalgebra in the whole no-quotient family

Use the supplied family from Claim 109:

    a,b:0->1,    c,d:1->0,
    A_t=kQ/(ac,ad,bc,db+t ca),    t in k.         (10)

Its supplied common normal bases are

    e_0A_t: e_0,a,b,bd,bda,
    e_1A_t: e_1,c,d,ca,cb,da,cbd,cbda.            (11)

The constructing proof in Claim 109 gives dimension thirteen and
gldim A_t=4 over every field and for every t. For t!=0 it also rules
out every nonzero quotient eligible for a first Claim 108 contraction.
These supplied facts are used without an independent audit.

Set x=cbd and y=cbda and choose the actual right A_t-submodules

    M_0=aA_t=ka,
    M_1=xA_t=span(x,y).                           (12)

For the second equality, x a=y and
x b=cbdb=-t cbca=0 by bc=0; the remaining products of x,y with arrows
are zero by composability or ac=ad=0. Thus (12) holds in every fibre,
including t=0. The first equality follows from ac=ad=0.

The corresponding subalgebra has basis

    B=span(e_0,e_1,a,x,y).

Its only nonzero radical product is x a=y. In particular a x=0,
and it is exactly the five-dimensional bound path algebra

    0 --a--> 1 --x--> 0,       ax=0.              (13)

This multiplication is independent of t. Its projectives are

    P_0=e_0B=span(e_0,a),
    P_1=e_1B=span(e_1,x,y).

Writing S_1=top P_1, there is the actual exact sequence

    0 -> P_0 --iota--> P_1 --pi--> S_1 -> 0,
    iota(e_0)=x,   iota(a)=y.                     (14)

Also rad P_0=aB=S_1. Consequently pd_B S_1=1, pd_B S_0=2, and
gldim B=2. This direct calculation is not needed as an assumption for
Theorem 2, but fixes the sharp global dimension of the endpoint.

## 4. Parameter-independent actions and the two exact moves

Let X_0=(e_0A_t)_B and X_1=(e_1A_t)_B. Their following decompositions
are actual right B-module decompositions, not only dimension identities:

    X_0 ~= P_0 direct_sum P_0 direct_sum S_1,
    X_1 ~= P_1 direct_sum P_0 direct_sum P_0
                     direct_sum S_1.             (15)

For X_0 the two projective copies have bases (e_0,a) and (bd,bda),
and the simple copy is kb. Right multiplication by a sends e_0 to a
and bd to bda; right multiplication by x is zero on the whole module.
For example b x=b c b d=0 by bc=0.

For X_1 the projective copies have bases (e_1,x,y), (c,ca), and (d,da),
and the simple copy is k cb. Right multiplication by a sends c to ca,
d to da, and x to y. Right multiplication by x sends e_1 to x and
kills the other basis vectors. The latter assertions use ac=bc=0;
for example (cb)x=cb cbd=0. These actions do not use the value of t.
The disjoint basis lists in (11) prove directness and exhaust both
modules, proving (15).

The first balanced move is

    0 -> P_0 -> P_0^2 direct_sum P_1 -> X_0 -> 0. (16)

The injection is (0,0,iota). The surjection sends the generators of
the first and second P_0 copies to e_0 and bd, and the generator e_1
of P_1 to b. Its restriction to that last summand is the quotient
pi from (14), followed by the identification of S_1 with kb.
Its kernel is exactly the copy span(x,y) of P_0 in the P_1 summand.
Thus (16) has the balanced parameters a=b=1 and is completely explicit.

The second move is split. The map

    P_1 direct_sum X_0 -> X_1                     (17)

sends the P_1 basis e_1,x,y to those same basis vectors in X_1 and
sends the X_0 basis by

    e_0 |-> c,     a |-> ca,
    bd  |-> d,     bda |-> da,     b |-> cb.

The action formulas just given prove that (17) is a B-module map.
Its images form the basis (11), so it is an isomorphism. Equivalently
there is an actual split sequence

    0 -> P_1 -> X_1 -> X_0 -> 0.                 (18)

Starting from (P_0,P_1), sequence (16) replaces the first entry with
X_0 and contributes I+E_01. Sequence (18) then replaces the second
entry with X_1 and contributes I+E_10 on the left. Hence

    C(A_t)=(I+E_10)(I+E_01) C(B),
    R=[[1,1],[1,2]],
    det C(A_t)=det C(B)=1.                        (19)

The proof of (19) is the pair of actual exact sequences, not the
previously known determinant or Cartan matrix of A_t. The maps apply
uniformly over every field and every parameter t.

Here pd_B A_t=1: both modules in (15) have projective dimension at
most one, and X_0 contains the nonprojective S_1. The simultaneous
contraction lowers dimension from thirteen to five. Both source rows
change, with quotient dimensions three and five.

For t!=0 this construction cannot be serialized into Claim 108 steps,
because the supplied no-quotient theorem excludes every possible first
step. The balanced restriction certificate therefore applies beyond
that obstruction. In the notation C_B=(I-Z)C_A, its correction is

    Z=[[-1,1],[1,0]],

as follows from I-Z=R^(-1) in (19). Its support is cyclic, and Z is
not nilpotent. No acyclic source-resolution argument is being used.

## 5. The relative bimodule is not derived tensor-nilpotent

Put N=A_t/B, with its actual B-bimodule structure. The left radical
action is zero: rad B=M_0 direct_sum M_1 is a right A_t-ideal, so
(rad B)A_t subset B. Thus its left-simple decomposition is compatible
with the row quotients. On the right, the canonical decompositions in
(15) give

    e_0N ~= P_0 direct_sum S_1,
    e_1N ~= P_0^2 direct_sum S_1.                 (20)

In particular N has finite projective dimension on both sides because
B has global dimension two. Its actual Peirce matrix is

    L=dim_Peirce N=[[1,2],[2,3]],
    C_B=[[1,1],[1,2]].                            (21)

The functor N tensor_B^L - on left modules acts on the simple
Grothendieck group by

    W=L C_B^(-1)=[[0,1],[1,1]].                   (22)

This action follows by evaluating on the projectives B e_i and then
using their finite resolutions, just as for the derived tensor
criteria in Claim 104. Since det W=-1, every power of W is nonzero.
If some positive derived tensor power of N over B vanished, the
corresponding power of its tensor functor, and therefore of W, would
vanish. This contradiction proves

    N is not derived tensor-nilpotent.            (23)

Thus the successful cyclic contraction is not secretly an instance
of a tensor-nilpotent A/B extension. Its sign is supplied instead by
the balanced cancellation inside (16), followed by the row extension
(18). The actual restricted modules are not all projective, either.

## 6. Exact scope and constructing provenance

Theorem 2 is a reusable finite certificate: actual short exact
sequences produce its positive relative word and its restriction
dimension bound. Unlike the older extension-only method, balanced
presentations can begin at projectives and create nonprojective
restriction modules. Unlike the acyclic block theorem, they need not
serialize into source radical quotients. Unlike a tensor-nilpotence
criterion, they permit the nonnilpotent relative bimodule in (23).

The availability result established here covers every field and the
whole supplied A_t family. No method has been proved for choosing
the M_i or producing the finite sequence universally. The result
does not claim every finite-global-dimension source has a proper
balanced contraction or a positive elementary Cartan word.

The balanced restriction theorem, the subalgebra (12)--(13), the
parameter-independent actions and exact maps, and the nonnilpotence
argument are new constructions by /root/field_reductions. The source
family, its uniform finite-global-dimension proof and its no-quotient
property are supplied from Claim 109, with the constructing provenance
of /root/graded_realization, /root/geometric_orientation and /root:

- [2026-10-24-093158-radical-quotient-contractions-fail-in-a-flat-quadratic-family.md](2026-10-24-093158-radical-quotient-contractions-fail-in-a-flat-quadratic-family.md).

The earlier boundaries used for comparison are supplied from:

- [2026-10-24-091819-radical-quotient-subalgebras-preserve-cartan-determinants.md](2026-10-24-091819-radical-quotient-subalgebras-preserve-cartan-determinants.md);
- [2026-10-24-093158-acyclic-blocks-and-triangular-stabilizations-do-not-create-contractions.md](2026-10-24-093158-acyclic-blocks-and-triangular-stabilizations-do-not-create-contractions.md);
- [2026-10-24-083442-positive-elementary-cartan-replacements-and-source-extensions.md](2026-10-24-083442-positive-elementary-cartan-replacements-and-source-extensions.md).

Those proofs were not independently audited. No new literature assertion
or software computation is used as a premise of this note.

## Canonical implications

Claim 110 records the balanced exact-sequence certificate, its finite
restriction-dimension bound and determinant equality. It overcomes
Claim 109's obstruction on the entire supplied family without contradicting
the absence of a first one-vertex contraction. The result also distinguishes
this mechanism from extension-only constructions and derived tensor
nilpotence of A/B. Universal certificate availability remains open.
