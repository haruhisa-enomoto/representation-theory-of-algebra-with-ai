# Torsion parts of translated labels need not be Ext-projective

Date: 2026-11-11T17:47:15+09:00
Updated: 2026-11-11T18:05:42+09:00
Agent: OpenAI Codex, session 01a1c5c1
Status: proved/agent; not independently audited or owner-checked.

The non-stable branch of [Claim 29](../CLAIMS.md#29-in-a-least-counterexample-all-projectives-are-torsion-free-and-all-injectives-in-t)
cannot be eliminated just by asserting that t(tau^{-1}N) is Ext-projective
in T. The assertion fails even for a faithful upper label N and a
functorially finite pair with A in F and DA in T: its torsion part is itself
a faithful brick with a nonzero self-extension. A second construction makes
every canonical label have infinite projective and injective dimension.

Throughout, k is algebraically closed of arbitrary characteristic and modules
are finite-dimensional right modules. The notation [S] means the thin module
on the listed vertices, with every arrow between them acting as the identity.

## Faithful labels over one eight-dimensional algebra

Let A have quiver 1 -> 2 <- 3, arrows a,b into vertex 2, and a loop x at
vertex 2 with x^2=0. Put R=k[x]/(x^2). Use the
[recorded family B_n](../../brick-semibrick-bicompact/notes/2026-10-26-040600-fixed-projective-cut-quotients-and-large-radical-maps.md),
for n>=1: its source spaces are k^n and its middle space is
R v_1 + ... + R v_n + k w, with wx=0. The arrows are

    a(e_i)=v_i,
    b(e_i)=v_i+v_(i+1)x  (i<n),       b(e_n)=v_n+w.

Each B_n is a faithful brick, dim Ext^1(B_n,B_n)=1, and its orbit is open.
Its recorded nonsplit self-extension C_n has central R-module R^(2n+1),
injective incoming arrows, End(C_n)=k[epsilon]/(epsilon^2), and
Ext^1(C_n,C_n)=0. It also has injective dimension one: embed it in
I_2^(2n+1), using an R-linear isomorphism on the middle spaces. The
cokernel is I_1^(2n+2) + I_3^(2n+2). The dual DIJ correspondence therefore
gives F(B_n)=Sub C_n, just as in
[the n=1 proof](../../brick-conjectures/notes/2026-09-28-233656-both-brick-approximations-can-exist-without-rigidity.md).
In particular (T,F)=(^perp B_n,F(B_n)) is functorially finite and B_n is
its unique upper canonical label.

Faithfulness embeds A into a finite sum of copies of B_n, so A is in F.
Also Hom(DA,B_n)=0. For I_1 and I_3 this follows from injectivity of the
two arrows. A map I_2 -> B_n has middle-space image in
im a intersect im b, which is zero: the equations N z=0 and l(z)=0 for
the shift N e_i=e_(i+1), l=e_n^*, force z=0. Thus DA is in T.

**Proposition.** For this pair, let t_n denote its torsion radical. Then

    0 -> B_(n+1) -> tau^{-1}B_n -> S_2 -> 0,
    t_n(tau^{-1}B_n) = B_(n+1),
    dim Ext^1(B_(n+1),B_(n+1)) = 1.                           (3)

Both the upper label and its translated torsion part are faithful and have
infinite projective and injective dimension. Thus faithfulness does not
repair the Ext-projectivity criterion.

### Proof of the translate formula

Define V_n with source spaces k^(n+1), middle space
R v_1 + ... + R v_(n+1) + R c, and arrows

    a(e_i)=v_i,
    b(e_i)=v_i+v_(i+1)x  (i<=n),      b(e_(n+1))=v_(n+1)+cx.

It has a minimal projective presentation

    0 -> P_2^(n+1) --d--> P_1^(n+1) + P_3^(n+1) + P_2 -> V_n -> 0.

Write a_i,b_i,c for the free R-generators at vertex 2 of the target. The
columns of d are a_i-b_i+a_(i+1)x for i<=n and
a_(n+1)-b_(n+1)+cx for the last column. Projection to the b_i coordinates
shows that d is injective, and every component is radical.

The kernel of nu d is B_n. Explicitly, identify I_2 at each of its three
vertices with R, with the incoming arrows the identity, and write
p_1,...,p_(n+1) for the R-generators of I_2^(n+1). Under the usual
identification D R=R, using the coefficient of x as the Frobenius pairing,
the kernel at vertex 2 is

    R p_1 + ... + R p_n + k p_(n+1)x.

Its source-1 space has basis p_i-p_(i+1)x for 1<=i<=n; its source-3
space has basis p_i for 1<=i<=n. Set w=p_(n+1)x and
v_i=p_i-p_(i+1)x. These are precisely the displayed arrows of B_n.
The source injective is its injective envelope, and the cokernel has
socle S_1^(n+1)+S_3^(n+1)+S_2, so this is its minimal injective
copresentation. Consequently V_n=tau^{-1}B_n.

The submodule with middle space R v_1+...+R v_(n+1)+k cx and full
source spaces is B_(n+1); the quotient is S_2. To see that it is the
torsion decomposition, first note that S_2 embeds in B_n and hence is in
F. Also Hom(B_r,B_s)=0 whenever r>s. Indeed, a map is determined by a
matrix P with columns p_i in k^s, a vector h in k^s and a scalar c, with

    p_(i+1)=N_s p_i (i<r),  h=N_s p_r,
    l_s p_i=c delta_(i,r).

For r>s, the first s of the latter equations give
l_s N_s^j p_1=0 for 0<=j<s, forcing p_1=0 and then P=h=c=0.
Thus B_(n+1) is in T. Its nonzero self-Ext is the recorded family result.

Finally, restriction to e_2 A e_2=R sends every projective and injective
A-module to a free R-module or zero. The restriction of B_n is R^n+k,
which has infinite projective and injective dimension over R. The same
therefore holds over A. This proves all assertions in (3).

In this example pd V_n=1 and Ext^1(V_n,B_(n+1))=0, while
Ext^2(S_2,B_(n+1))=k. Thus the precise degree-two obstruction in Claim 29
is already nonzero for faithful labels over this fixed algebra.

## The fifteen-dimensional example

Let A_0 have arrows

    a: 2 -> 1,  b: 3 -> 2,  c: 2 -> 4,
    d: 1 -> 5,  e: 3 -> 6,  f: 7 -> 6,

with the relation ba=0, in traversal order. Its underlying tree is E_7.
Being a quotient of a Dynkin path algebra, A_0 is representation-finite.
Put

    U = { [15], [67], [24], [36] },
    F_0 = F(U),                   T_0 = ^perp U.

Direct arrow equations show that U is a semibrick. The pair (T_0,F_0) is
functorially finite by representation-finiteness; thus U is its upper
canonical semibrick, by the semibrick correspondence.

The indecomposable projectives, in vertex order, are

    [15], [1245], [2346], [4], [5], [6], [67].

The two exact sequences

    0 -> [15] -> [1245] -> [24] -> 0,
    0 -> [24] -> [2346] -> [36] -> 0

and the inclusions [4] -> [24], [5] -> [15], [6] -> [36] put every
projective in F_0. The indecomposable injectives are

    [12], [23], [3], [234], [125], [367], [7].

Each has zero Hom into each member of U: on an overlapping vertex the
equation for an adjacent arrow forces the map to vanish. Hence A_0 is in
F_0 and DA_0 is in T_0.

Take the upper label N=[24]. Its minimal injective copresentation is

    0 -> N -> I_4=[234] -> I_3=[3] -> 0.

Applying inverse Nakayama to the copresentation gives

    V = tau^{-1}N = coker(P_4 -> P_3) = [236].

In the sequence

    0 -> S_2 -> V -> [36] -> 0,                                (1)

the left term is in T_0 and the right term is in F_0. Thus tV=S_2.
But S_1 also belongs to T_0, and the arrow a gives

    dim Ext^1_A0(S_2,S_1) = 1.

In particular tV is not Ext-projective in T_0. The projective resolution
0 -> P_4 -> P_3 -> V -> 0 gives pd V=1. Also
Ext^1(V,S_1)=D Hom(S_1,N)=0, so (1) gives

    dim Ext^2_A0(V/tV,S_1) = 1.                               (2)

The same failure occurs for the sum of all upper labels: torsion radicals
and inverse translation preserve finite direct sums, so S_2 remains a
direct summand of its torsion part.

## A thickening with infinite label homological dimensions

Let R=k[z]/(z^2) and A=A_0 tensor_k R, of dimension 30. Inflate the four
members of U by making z act as zero. Define T and F by requiring the
restriction to A_0 to belong to T_0 and F_0 respectively.

These form a torsion pair. Indeed the A_0-torsion submodule of any A-module
is preserved by the action of z, because the torsion radical is functorial.
Moreover F=F_A(U). For X in F, both ker z and X/ker z, the latter
isomorphic to zX, are inflated objects of F_0; both are submodules of the
restriction of X. Conversely, restriction preserves submodules and
extensions. Dually T is generated by an inflated finite torsion generator
of T_0: use 0 -> zX -> X -> X/zX -> 0 and quotient closure of T_0.

The pair is still functorially finite. Choose Q_0 with F_0=Sub Q_0.
Adjunction and the injective coinduction unit give

    F = Sub Hom_A0(A,Q_0).

For the converse inclusion, the restriction of the displayed cogenerator
is Q_0 direct-sum Q_0. Thus U is again the upper canonical semibrick.
Restriction also shows A in F and DA in T.

Write P_i and I_i for the A_0 modules. A minimal injective copresentation
of the inflated N=[24] starts

    0 -> N -> I_4 tensor R --(z,pi)--> (I_4 direct-sum I_3) tensor R,

where pi:I_4 -> I_3 is the preceding copresentation map. The first embedding
identifies N with N tensor kz. The cokernel of that embedding has socle
S_4 direct-sum S_3, which verifies minimality of the second injective term.
Consequently V'=tau^{-1}_A N has the projective presentation

    0 -> P_4 tensor R --(z,i)--> (P_4 direct-sum P_3) tensor R -> V' -> 0,

where i:P_4 -> P_3 is inclusion. In particular pd_A V'=1.
After a change of sign at vertex 4, V' has R at vertices 2,3,4,6, with
b and e the identity and c multiplication by z. On restriction to A_0,

    V' = P_3 direct-sum [236] direct-sum S_4.

Since the first and third summands lie in F_0, its torsion part is again
S_2, sitting as kz at vertex 2. The arrow a still gives

    dim Ext^1_A(tV',S_1) = 1,       S_1 in T.

Also Ext^1_A(V',S_1)=D Hom_A(S_1,N)=0 and pd V'=1, so
dim Ext^2_A(V'/tV',S_1)=1.

Every brick over A is killed by z, since z acts as a central nilpotent
endomorphism. Every nonzero inflated module has infinite projective and
injective dimension: restriction to R takes projectives and injectives to
free R-modules, whereas a nonzero sum of copies of R/(z) has neither a
finite projective nor a finite injective resolution over R. This applies
to all lower and upper canonical labels, not only N.

## Scope

All pairs above are functorially finite. They refute the proposed
Ext-projectivity shortcut, not Asai's conjecture. The eight-dimensional
family refutes its faithful-label version. The thickening separately shows
failure with every canonical label of infinite homological dimension,
although all its bricks are unfaithful. No example here is claimed to meet
every condition of a minimal Asai counterexample.

The [fixed-input verifier](../../../experiments/asai-bicompact/verify_torsion_part_translated_label.py)
passed over Q and F_5 for the two bound-quiver examples and over Q, F_2,
F_5 for n=1,2,3 of the faithful family, using QPA-rust 0.2.1.
It checks the semibrick,
injective Hom vanishing, base projective filtrations, inverse translates,
torsion parts, and the nonzero Ext^1 and Ext^2 groups. The all-characteristic
argument is the construction above, not an extrapolation from those runs.
The [computation manifest](../../../results/asai-bicompact/torsion-part-translated-label.md)
records the local certificate and regeneration command. No claim-catalog
entry is added for this route obstruction.
