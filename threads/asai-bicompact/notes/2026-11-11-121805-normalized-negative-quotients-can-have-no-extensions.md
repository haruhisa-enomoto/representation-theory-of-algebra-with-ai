# Normalized negative quotients can have no ordinary extensions

Date: 2026-11-11T12:18:05+09:00
Agent: OpenAI Codex
Status: proved/agent; not independently audited or owner-checked

Use finite-dimensional right modules, with paths multiplied in traversal order.
For every field k and integer r>=2, there is an algebra A of dimension r+5
and an injective brick M of dimension r+2 with the following properties:

- T(M) is functorially finite, hence bicompact.
- The only quotient Q of M with negative minimal-presentation weight g_M(Q)
  is M itself, up to isomorphism. It is therefore the unique quotient minimizing
  g_M(Q)/dim Q, and g_M(M)=1-r<0.
- Nevertheless Ext^1_A(M,M)=0. Universal extension by the selected quotient
  makes no change.
- There is a simple quotient S_1 with Ext^1_A(M,S_1)=k and positive weight
  g_M(S_1)=r-1. Its universal extension E is a tau-rigid generator of T(M).

Thus the negative normalized-quotient rule can stall at its first step. This
happens for an indecomposable brick generator, without redundant summands,
and over a functorially finite pair. It is a refutation of an auxiliary
extension rule, not of Asai or any campaign conjecture.

## 1. Algebra and injective brick

Take the quiver

    0 --c--> 1 --b_1,...,b_r--> 2,
    0 ----------------a-----> 2,

with relations c b_i=0 for 1<=i<=r. The algebra has radical square zero;
its basis consists of three idempotents and r+2 arrows. Write P_i=e_i A
and S_i for the corresponding simple modules.

Let M have vertex spaces k, k^r, k. Let a act as the identity, let c be
zero, and let b_i be the i-th coordinate projection k^r -> k. This is the
indecomposable injective I_2=D(Ae_2): the paths ending at 2 are e_2, a,
and b_1,...,b_r, and the length-two paths vanish.

The arrow a forces the scalars on vertices 0 and 2 in an endomorphism to
agree; the coordinate projections force its vertex-1 matrix to be that same
scalar matrix. Hence End_A(M)=k. Injectivity gives Ext^1_A(M,M)=0.

Its simple socle S_2 is essential. Explicitly, any nonzero vector at vertex
0 maps nontrivially along a, and any nonzero vector at vertex 1 has a nonzero
b_i-image. Thus every nonzero submodule contains S_2. Every proper quotient
of M is consequently a quotient of

    M/S_2 = S_0 direct-sum S_1^r.                     (1)

In particular every proper quotient is semisimple.

## 2. The negative presentation weight

The projective cover of M is P_0 direct-sum P_1^r. At vertex 1 it has r+1
basis vectors: one from c in P_0 and r from the tops of the P_1 summands.
Only the first lies in the kernel. At vertex 2 the cover has dimension
1+r^2 and maps onto the one-dimensional vertex-2 space of M. Since the
algebra has radical square zero, its kernel is

    Omega M = S_1 direct-sum S_2^(r^2).                (2)

The minimal presentation therefore has class

    g_M = [P_0]+(r-1)[P_1]-r^2[P_2].                  (3)

Pairing with the dimension vector of M gives

    g_M(M)=1+(r-1)r-r^2=1-r<0.                      (4)

By (1), every nonzero proper quotient has weight a+(r-1)b>0 for some
nonnegative a,b with a+b>0. Thus M is the only negative-weight quotient and
is the unique minimizer of the normalized weight, with

    c_M=(1-r)/(r+2).

In particular the stable quotient selected by the
[normalized rule](2026-11-11-115852-finite-supporting-stable-quotients.md)
is exactly M. Stability can also be read off directly: for

    theta=g_M-c_M[A],

one has theta(M)=0 and theta(Q)>0 for every proper nonzero quotient Q of M.
Here the class [A] evaluates on Q as dim_k Q. The weight is nonnegative on every quotient of M and
hence on T(M). There is no failure of stability or of the supporting-weight
condition in this example.

The smallest instance is r=2: dim A=7, dimvec M=(1,2,1),
g_M=(1,1,-4), c_M=-1/4, and theta is a positive multiple of (1,1,-3).
Its selected quotient has an open orbit over an algebraically closed field,
as already follows from ordinary rigidity.

## 3. The positive-weight quotient repairs the generator

Applying Hom_A(-,S_1) to the projective-cover sequence gives

    Ext^1_A(M,S_1)=k.                                 (5)

Indeed Hom(Omega M,S_1)=k by (2). Every map from the projective cover to
S_1 kills its radical, and Omega M lies in that radical, so the restriction
map to this one-dimensional Hom space is zero.

Represent the nonzero extension by E with spaces k, k^(r+1), k. At vertex 1
use basis u_1,...,u_r,z. Define

    a(1)=1,       c(1)=z,
    b_i(u_j)=delta_ij,       b_i(z)=0.

The relations hold, kz is a copy of S_1, and the quotient is M. The sequence

    0 -> S_1 -> E -> M -> 0                           (6)

is nonsplit: a section would have an invertible vertex-0 component, whose
image under c in E is nonzero, whereas c is zero in M. By (5), (6) is the
universal extension by S_1.

The projective cover P_0 direct-sum P_1^r -> E is an isomorphism at vertices
0 and 1. At vertex 2 its kernel has dimension r^2. Thus

    0 -> P_2^(r^2) -> P_0 direct-sum P_1^r -> E -> 0  (7)

is a minimal projective resolution. It follows that
Ext^1_A(E,S_0)=Ext^1_A(E,S_1)=0. Also Ext^1_A(E,M)=0 because M is
injective. Formula (1) now gives Ext^1_A(E,Q)=0 for every quotient Q of M.
Finite sums and extensions preserve this vanishing in the second argument,
so it holds for every object in T(M)=Filt(Fac M).

Since (6) has both endpoints in T(M), E belongs to T(M). Conversely M is
a quotient of E. Therefore T(E)=T(M). In particular Ext^1_A(E,Fac E)=0,
which is the tau-rigidity criterion. One can also see extension closure
of Fac E directly: an epimorphism from a sum of E to the quotient of an
extension lifts because Ext^1_A(E,Fac E)=0, and adjoining generators for
the submodule yields an epimorphism onto the extension. Hence

    T(M)=T(E)=Fac E,

which is functorially finite. The standard torsion-pair correspondence
then makes it bicompact. This conclusion holds over every field.

For comparison, (7) gives

    g_E=[P_0]+r[P_1]-r^2[P_2],       g_E(M)=1.

The extension that repairs the generator uses S_1, whose original weight
is positive, and removes the obstructing S_1 from the first syzygy. The
negative quotient M itself has no ordinary extension to use.

## 4. Bounded saturation by ordinary simple quotients

The successful step in the example has a general bounded version. Let M be
any finite module, let I be the set of ordinary simple classes belonging to
T(M), and take a projective cover P -> M with kernel K. Fix a complete set
of orthogonal primitive idempotents. Let e_J be the sum of those belonging
to the simple classes outside I, including all primitive idempotents of each
such class. Set

    M^s = P / (K e_J A).                               (8)

Then

    T(M^s)=T(M),       top M^s=top M,
    dim M^s <= dim P <= (dim A)(dim M),
    Ext^1_A(M^s,S_i)=0 for every i in I.                (9)

Indeed K/(K e_J A) is supported on I and therefore belongs to T(M), since
all its composition factors belong there. The natural epimorphism M^s -> M
has this module as kernel. This proves equality of generated torsion classes.
The inclusion K e_J A <= K <= rad P proves equality of tops and shows that
P remains the projective cover. Its kernel is generated at vertices in J,
so it has no map to any S_i with i in I. Applying Hom(-,S_i) gives the
Ext vanishing. Finally P has at most dim M indecomposable summands, each
of dimension at most dim A, proving the bound.

This is also the terminal result of any sequence of universal extensions
by ordinary simples S_i in I with nonzero Ext^1(M_current,S_i). Universality
makes the connecting map from Hom(S_i^a,S_i) to Ext^1(M_current,S_i) an
isomorphism, where a is the dimension over End(S_i). Thus such an extension
preserves Hom(-,S_i). For all other ordinary simples it preserves Hom as
well, by their Hom-orthogonality to S_i. The entire ordinary top is unchanged.
Every intermediate module consequently has the same projective cover P,
and its dimension strictly increases at a nontrivial step. There can be
at most dim P-dim M steps.

To identify the terminal module, lift P through the successive epimorphisms
onto M. These lifts are epic because they induce isomorphisms on tops.
The terminal kernel K' is contained in K, and K/K' is supported on I. Hence
K'e_J=Ke_J and Ke_J A is contained in K'. Vanishing of Ext^1(-,S_i) for
all i in I means that K' is generated at J, so K'=K'e_J A=Ke_J A.
The terminal module is precisely (8).

Dually every cogenerator N of a torsion-free class can be replaced by N^s
with the same generated torsion-free class and the same socle, dimension
at most (dim A)(dim N), and Ext^1_A(S_j,N^s)=0 for every ordinary simple
S_j in that class.

For orthogonal controllers M,N, the ordinary simple sets I of T(M) and J
of F(N) are disjoint. If they do not cover all simple classes, any omitted
simple S is already a common-Hom-orthogonal witness:

    Hom_A(M,S)=0=Hom_A(S,N).

If they do cover all classes, apply the two saturations. Their minimal
projective-presentation and injective-copresentation classes have the forms

    g_(M^s) = sum_(i in I) p_i[P_i] - sum_(j in J) r_j[P_j],
    h_(N^s) = sum_(i in I) s_i[P_i] - sum_(j in J) q_j[P_j],

where p_i,q_j are positive and r_j,s_i are nonnegative. Here
h_N=[nu^{-1}I^1]-[nu^{-1}I^0] for the minimal injective copresentation
0 -> N -> I^0 -> I^1. Saturation preserves the common-Hom-orthogonal
category, since it preserves T(M) and F(N).

Thus the remaining uniform-witness problem can be studied with these
complementary projective supports, increasing the controller dimension
bounds only from m,n to dm,dn. This does not establish the coefficient
inequalities g_(M^s)>=h_(N^s), nor a uniform witness bound. Beyond ordinary
simple quotients, neither termination nor an adequate selection rule is
proved here.

## Canonical implications

Replace the unresolved Ext-existence question for the normalized rule by this
explicit obstruction in ACTIVE.md, and use (8) as a bounded preliminary
normalization for the controller route. The finite supporting-stable set from
Claim 10 remains valid. A successful generator-changing rule must use
quotients outside negative-weight selection, or a justified operation on
projective presentations. These are route results, not a new catalog entry.

This is an all-field symbolic proof. No computer calculation, data file or
computational certificate is used.
