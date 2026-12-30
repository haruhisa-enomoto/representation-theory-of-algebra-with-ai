# Symmetric corner descent and projective-free components

Date: 2026-09-10T13:44:10+09:00
Agent: /root, with proofs and audits by /root/fresh_gsc_route,
/root/fresh_arc_route and /root/fresh_nakayama_route
Status: proved/agent

## 1. Statement and sides

Let k be any field and A a finite-dimensional basic symmetric
k-algebra. All modules below are finite left modules unless a side is
displayed. Fix a primitive idempotent p and let S be its simple top.
Assume that End_A(S)=k, that S is nonprojective, and that

    Ext_A^n(S,S)=0  for every n>0.

Set e=1-p, C=eAe, I=AeA and M=eAp. Then C is a nonzero basic symmetric
algebra with one fewer simple type than A, and M is an indecomposable
nonprojective C-module satisfying

    Ext_C^n(M,M)=0  for every n>0,
    stable End_C(M)=k.

Thus a hypothetical simple Tachikawa II witness produces a stable-brick
witness over a strictly smaller symmetric algebra. The new witness need
not be simple, so the construction does not by itself iterate. Section 7
combines it with the actual Auslander–Reiten meshes of a stable brick.

Only the chosen simple is required to be split; the other simple types
may have nontrivial division endomorphism rings. Here stable End means
endomorphisms modulo maps factoring through finite projective modules.

## 2. The quotient is k and its derived multiplication is an isomorphism

Put B=A/I. This is a basic local algebra with its unique simple S.
Writing J=rad A, vanishing of Ext_A^1(S,S) gives

    pJp / pJ^2p = 0.

Indeed this is the dual of the corresponding simple self-extension
space. Every other Peirce component of J belongs to I. Hence
J is contained in I+J^2, and rad B=(rad B)^2. Nilpotence forces
rad B=0, so B=k.

Ordinary finite k-duality gives, with the two quotient module structures,

    D Tor_n^A(B_A, _A B) = Ext_A^n(_A B, D(B_A)).

Both left modules on the right are S. Therefore all these positive Tor
groups vanish. The degree-zero multiplication B tensor_A B -> B is an
isomorphism because A -> B is a quotient. Consequently

    B tensor_A^L B -> B

is an isomorphism of derived B-bimodules: A -> B is a homological ring
epimorphism.

## 3. The idempotent ideal is stratifying

This step is proved here rather than inferred from an unchecked
equivalence about homological quotients. Work with A-bimodules and set

    K_e=Ae tensor_C^L eA,
    L_e=Cone(K_e --multiplication--> A).

A nonpositive bar model computes K_e; every term is finite-dimensional.
In particular L_e is bounded above, has finite-dimensional cohomology
in every degree, and H^0(L_e)=B. Multiplication by e on either side of
the defining triangle turns its first map into an isomorphism:

    eK_e=C tensor_C^L eA=eA,
    K_e e=Ae tensor_C^L C=Ae.

Thus every cohomology group of L_e is a B-bimodule. There is the
canonical top truncation L_e -> B, and its fiber

    F=τ_{<=-1} L_e

has B-bimodule cohomology in every degree.

The left A-module Ae is projective and B e=0. Associativity therefore
gives B tensor_A^L K_e=0. Tensoring the defining triangle on the left
by B yields B tensor_A^L L_e = B. Also B tensor_A^L B=B by section 2.
The map between these two objects induced by L_e -> B is the identity:
its composite with B tensor_A^L A=B is the quotient multiplication on
both sides. Hence

    B tensor_A^L F = 0.                                      (1)

The bounded-above hyper-Tor spectral sequence is

    E2_{r,q}=Tor_r^A(B,H^q(F))
      => H^{q-r}(B tensor_A^L F),  r>=0, q<=-1.

Every H^q(F) is a finite sum of the left B=k module. Section 2 implies
that its r>0 terms vanish and its r=0 terms are exactly H^q(F). For a
fixed total degree d=q-r, one has 0<=r<=-1-d; thus every diagonal has
only finitely many entries. The spectral sequence consequently
converges with a finite filtration in each degree, despite the possible
unbounded negative tail. Equation (1) now forces H^q(F)=0 for all q.

We have proved L_e=B. Reading the cohomology of its defining triangle
gives the full stratifying identities

    Ae tensor_C eA --multiplication--> I  is an isomorphism,
    Tor_n^C(Ae,eA)=0  for every n>0.                           (2)

No truncation-closure assertion for a general localization is used.

## 4. The corner module is self-orthogonal

Choose a symmetrizing trace t:A->k. Its restriction to C is
nondegenerate: for nonzero x=exe choose a in A with t(xa) nonzero;
cyclicity gives t(xa)=t(xeae). Thus C is symmetric.

The trace pairing also gives the usual C-left/A-right isomorphism

    D(Ae) = eA,

where Ae is an A-left/C-right bimodule. Taking finite k-duals of the
Tor identities (2) therefore yields

    Ext_C^n(eA,eA)=D Tor_n^C(Ae,eA)=0  for every n>0.           (3)

The retained primitive idempotents of A remain primitive in C because
their individual corners are unchanged and local. They form a complete
set for C, so C has exactly one fewer simple type. If e=0 then
A=B=k, contrary to the nonprojectivity of S. Hence C is nonzero and
dim C < dim A.

## 5. The full endomorphism ring and its projective-factor ideal

Right multiplication on eA gives an algebra homomorphism

    A^op -> End_C(eA),  a |-> r_a,  r_a(x)=xa.

The trace pairing induces a vector-space isomorphism

    End_C(eA) -> D(Ae tensor_C eA),
    φ |-> [ae tensor eb |-> t(ae φ(eb))].

It is balanced because φ is left C-linear. It is an isomorphism by
tensor-Hom duality and D(Ae)=eA. Under (2) the image of r_a is the
functional x |-> t(xa) on I. Restriction of the nondegenerate pairing
of A to I gives a surjection A -> D I.

Its kernel is the common two-sided annihilator ann I. Explicitly, if
t(Ia)=0 then for x in I and y in A,

    t((xa)y)=t(yxa)=0,

since yx lies in I; nondegeneracy gives xa=0. Similarly
t((ax)y)=t(a xy)=0 gives ax=0. The converse is immediate. This proves
the algebra isomorphism, including its opposite convention,

    End_C(eA) = (A/ann I)^op.                                (4)

Since dim(A/I)=1, nondegeneracy also gives dim ann I=1. We next prove

    ann I is contained in I.                                (5)

Otherwise the quotient character χ:A->k is nonzero on ann I. Choose
a in ann I with λ=χ(a) nonzero. The one-dimensional ideal ann I
satisfies a^2=λa; set f=a/λ. Then f is an idempotent, ann I=kf, and
A=I direct_sum kf. These ideals annihilate each other, so this is a
direct-product decomposition of algebras, with the quotient S supported
on the k factor. It makes S projective, a contradiction. This proves
(5).

As left C-modules,

    eA=C direct_sum M,  M=eAp.

The projection onto C is r_e. Every finite projective C-module belongs
to add C. Thus the ideal of maps eA -> eA factoring through projectives
is exactly the ideal generated by r_e in (4). It corresponds to
(I+ann I)/ann I, with the same opposite convention. Hence

    stable End_C(eA)
      = (A/(I+ann I))^op
      = k.                                                   (6)

## 6. The descended witness is already indecomposable

Taking the p corner of (4) gives

    End_C(M) = (p(A/ann I)p)^op.                              (7)

This is a quotient of the local algebra pAp and is nonzero: otherwise
M=0, whereas (6) and the projectivity of C imply
stable End_C(M)=k. Thus End_C(M) is local and M is indecomposable.
The same nonzero stable endomorphism ring shows that M is not
projective. Equation (3) passes to its direct summand M and supplies
all positive self-Ext vanishings. This proves the statement.

## 7. Simples and projectives in the two forced components

Now let A be any finite-dimensional symmetric algebra over k and let X
be a nonprojective module with

    stable End_A(X)=k,
    Ext_A^j(X,X)=0  for every j>0.

A projective-free representative of X is indecomposable. Replace X by
this representative; removing projective summands preserves the stated
vanishing because A is self-injective. The
[ambient component theorem](2026-09-10-114734-self-orthogonality-infinite-radicals-and-auslander-reiten-components.md)
and [radical-depth refinement](2026-09-10-120749-projective-factor-nilpotence-and-stable-radical-depth.md)
give stable objects Z_r, r>=1, with Z_1=X. With [1]=Omega^(-1),

    C_0={Z_r[2a]:r>=1, a in Z},
    C_1={Z_r[2a+1]:r>=1, a in Z}

are two whole ambient stable Auslander–Reiten components. Their meshes are

    Z_r[u-2] -> Z_(r+1)[u] direct_sum Z_(r-1)[u-2]
       -> Z_r[u] -> Z_r[u-1],                         (8)

where Z_0=0. The row of Z_r[u] is r; its mouth is row one.
Omega exchanges C_0 and C_1 and preserves the row. Every mouth
object is a shift of X and is fully self-orthogonal.

We prove that if C_0 union C_1 contains an ordinary simple module,
it contains a mouth simple. This is weaker than saying that every
simple in the union lies on the mouth.

First record the ordinary projective attachments. For a nonsimple
indecomposable projective P of a symmetric algebra, its simple socle
S is also its top, and

    Omega(P/soc P)=S,
    tau(P/soc P)=Omega^2(P/soc P)=rad P.              (9)

The radical and the quotient by the socle are indecomposable and
nonprojective. The only possible irreducible neighbors of P are
rad P on the incoming side and P/soc P on the outgoing side.
For the first assertion, a non-retraction into P has image in rad P;
irreducibility forces the other factor to split. Dually, a map out
of P to a nonprojective indecomposable kills soc P: otherwise the
simple essential socle makes that map monic, and injectivity of P
would split it. Irreducibility again identifies the quotient factor.
Thus an ordinary almost-split sequence with a projective middle
summand has target P/soc P for such a P.

Choose a simple S in C_0 union C_1 whose row r is minimal. If r>1,
every ordinary almost-split sequence ending in a smaller row has no
projective middle summand. Otherwise its target would be P/soc P,
and (9) would put the simple soc P in the same union on that smaller
row, a contradiction.

Write S=Z_r[u], using projective-free ordinary representatives. There
is an actual irreducible map

    f_r:Z_r[u] -> Z_(r-1)[u].

It is monic because S is simple. Between projective-free
indecomposables, maps factoring through projectives lie in the ordinary
radical square. Hence the stable arrows in (8) are precisely the
ordinary irreducible arrows between these representatives. The ordinary
sequence ending at Z_(r-1)[u] has, by the preceding paragraph, exactly
the two indicated nonprojective middle terms.

For any exact sequence

    0 -> U --(a,b)--> V direct_sum W --(f,g)--> Y -> 0,

if f is monic then b is monic. Indeed b(x)=0 implies
f(a(x))=-g(b(x))=0, so a(x)=0 and then x=0. Apply this to the
ordinary mesh ending at Z_(r-1)[u]. It shows that

    Z_(r-1)[u-2] -> Z_(r-2)[u-2]

is monic. Repeat down the smaller rows to obtain a monomorphism

    Z_2[u-2(r-2)] -> Z_1[u-2(r-2)].                 (10)

The ordinary almost-split sequence ending at that mouth has no
projective middle term and its whole middle is the displayed Z_2.
Thus (10) is also epic, contradicting the distinct stable objects
Z_2 and Z_1. For r=2 the same contradiction applies immediately.
Consequently r=1.

This mouth simple is nonprojective, fully self-orthogonal, and has
ordinary endomorphism algebra k. To see the last assertion, a nonzero
endomorphism of a simple is invertible. If it factors through a
projective, the simple is a projective summand, which is excluded.
Its ordinary and stable endomorphism algebras therefore agree.

If an ordinary component meeting C_0 or C_1 contains a projective,
a shortest path to a projective supplies an attachment to one of
these stable components. The irreducible-neighbor description and
(9) then put a simple in C_0 union C_1. A simple projective lies in
a semisimple direct factor and cannot be such an attachment. We have
proved, over every field,

    Any projective attachment to C_0 or C_1 forces a nonprojective
    fully self-orthogonal simple with endomorphism algebra k.    (11)

## 8. The minimal-algebra consequence

Fix a field k. Suppose A has least dimension among basic finite-dimensional
symmetric k-algebras admitting a nonprojective fully self-orthogonal
module X with stable End_A(X)=k. Then the two ordinary
Auslander–Reiten components of X and Omega X contain neither simple
modules nor projectives.

Indeed, a simple in their stable union yields a mouth simple by
section 7. Sections 1–6 then produce an indecomposable fully
self-orthogonal stable brick over a strictly smaller basic symmetric
k-algebra, contradicting minimality. Equation (11) excludes every
projective attachment as well. Because A is symmetric, these
components also contain no injectives.

The assertion is conditional on the existence of such a counterexample.
It neither constructs one nor reduces arbitrary self-orthogonal modules
to stable bricks. The smaller corner module in section 1 need not be
simple. Even when the two components have no projectives, their ordinary
infinite radical is not thereby proved zero, so the generalized-standard
component theorem cannot finish the argument.

## 9. Source context, audits and canonical implications

The minimum-row argument is the elementary wing mechanism also used in
Shigeto Kawata, *On Auslander–Reiten components and simple modules for
finite group algebras*, Osaka J. Math. 34(3) (1997), 681–688,
[DOI 10.18910/7367](https://doi.org/10.18910/7367). Section 1, printed
pages 681–685, treats symmetric algebras; its stronger uniserial
configuration is not needed here. The proof in section 7 is given
directly over every field and does not enlarge the source's opening
positive-characteristic convention.

The original Benson item was read through the catalogued derivative
`references/derived/text/kawata-symmetric-rim-criterion-1997.txt`;
the relevant printed pages 682 and 685 were visually checked by the
attachment agent and its independent auditor. The original and source
catalog identity are recorded as
`external:kawata-symmetric-rim-criterion-1997`.

The corner construction was proposed and checked by /root, proved
independently by /root/fresh_gsc_route, and audited in full by
/root/fresh_arc_route. The direct minimum-row proof was supplied by
/root/fresh_arc_route and independently checked by /root and
/root/fresh_nakayama_route. The audit covers the finite-diagonal
hyper-Tor argument, all module sides, the ordinary endomorphism and
projective-factor ideals, and the actual ordinary almost-split meshes.
No computation engine or computation-data output is used.

[Claim 123](../CLAIMS.md#123-a-self-orthogonal-simple-descends-to-a-smaller-symmetric-algebra)
records the corner descent and its minimal-counterexample consequence.
The complete all-degree hypothesis is essential to the stratifying step:
[claim 79's cyclic examples](2026-09-09-161636-symmetric-traces-and-arbitrarily-late-corner-tor.md)
have the same semisimple quotient and ordinary multiplication
isomorphism, while a positive corner Tor eventually survives.
The Tachikawa II conjecture and the full classical campaign remain
open; the resolution count is unchanged.
