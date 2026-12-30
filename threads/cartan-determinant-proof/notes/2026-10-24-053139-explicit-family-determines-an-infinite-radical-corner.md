# An explicit family determines the fourth infinite-radical corner of A4

Date: 2026-10-24T05:31:39+09:00
Agent: /root/field_reductions; recorded by /root
Status: proved/agent; not independently audited or owner-checked.

Let k be any field and A=A4=Aus(k[t]/(t^4)). The explicit family below
proves

    rad_modA^infinity(P4,P4)=(t).

In particular q3:P4->P3 itself lies in the infinite radical. This improves
the previous alternative (t^2) or (t), and removes the finite-field
restriction from this conclusion. The full projective infinite-radical
ideal and the global dimension of its graded quotient are not determined
by this note.

## 1. Presentation and conventions

Use the doubled line with arrows

    ai:i->i+1,       bi:i+1->i,       1<=i<=3,

and relations, with paths written in traversal order,

    a1 b1=0,       b1 a1=a2 b2,       b2 a2=a3 b3.

We use right modules, so an arrow i->j acts as a linear map Xi->Xj.
Matrices need not be chosen: all maps below are specified as linear
functions. The projectives are Pi=ei A. This presentation is isomorphic
to the usual Auslander algebra; opposite conventions are related by
the arrow-reversing anti-isomorphism.

The corner End_A(P4) is k[t]/(t^4), where t corresponds to b3 a3.
Under Hom_A(P4,X)=X4, precomposition with t is right action by b3 a3.

## 2. The family

For n>=1 put U=k^n, W=k^(n-1), with bases e1,...,en and
f1,...,f_(n-1), respectively. For n=1, W=0. Set v=en and define

    L:U->W,     L(ei)=fi for i<n,     L(en)=0,
    R:W->U,     R(fi)=e_(i+1).

Thus J=RL is one nilpotent Jordan block on U, with J(ei)=e_(i+1)
for i<n and J(v)=0. In particular L is onto and ker L=kv.

Define a representation X(n) by

    X1=U,
    X2=U_C direct_sum U_G,
    X3=k_B direct_sum U direct_sum W,
    X4=k_A direct_sum U_E direct_sum U_H.

The U direct_sum W part of X3 is denoted F. The arrow maps are

    a1(u)       = (0,u),
    b1(c,g)     = c,
    a2(c,g)     = (0,c,0),
    b2(b,u,w)   = (b v,u),
    a3(b,u,w)   = (0,b v,u+R w),
    b3(a,e,h)   = (a,e,L e).

The first relation is immediate. Both sides of b1 a1=a2 b2 send
(c,g) to (0,c). Both sides of b2 a2=a3 b3 send (b,u,w) to
(0,bv,0), because L(v)=0. Hence these maps define an A-module.
Its dimension vector and total dimension are

    dim X(n)=(n,2n,2n,2n+1),       dim_k X(n)=7n+1.

On X4, t and t^2 act by

    t(a,e,h)=(0,a v,e+J e),
    t^2(a,e,h)=(0,0,a v).

The term J(av) is zero. Thus t^2 acts nontrivially for every n.

## 3. Indecomposability

Give A the Z-grading deg ai=0, deg bi=1. Its defining relations are
homogeneous. Give the displayed summands of X(n) the following degrees:

    X1: U in degree 3;
    X2: C in degree 2, G in degree 3;
    X3: B in degree 1, F=U direct_sum W in degree 2;
    X4: A in degree 0, E in degree 1, H in degree 2.

Every arrow map has the stipulated degree. The finite-dimensional
endomorphism algebra decomposes into homogeneous maps,

    End_A(X(n))=direct_sum_d End_A(X(n))_d.

### There are no negative-degree endomorphisms

For a map of degree -1, the component at X1 is zero. Commuting with
a1 forces its possible G->C component at X2 to be zero. A possible
F->B component beta at X3 must then vanish: commuting with b2 sends
f in F on one side to (beta(f)v,0), and on the other side to zero.
Since v is nonzero, beta=0.

At X4, a degree -1 component E->A must vanish by commuting with b3,
since b3 maps A isomorphically to B and the F->B component is zero.
Its H->E component must vanish by commuting with a3, since

    a3|F:F->H, (u,w)|->u+Rw

is onto, while the component at X3 is zero. This exhausts degree -1.

In degree -2 the only possible component is H->A. It also vanishes
by the same surjectivity of a3|F. There are no possible components in
smaller degrees. Therefore all homogeneous endomorphisms have degree
at least zero.

### The degree-zero algebra is local

Let phi be homogeneous of degree zero. Commuting with a1 and b1
forces its components on X1,C,G to be a common T in End_k(U).
Commuting with a2 and the restriction b2|F forces its component on F
to be diag(T,S), where S is in End_k(W).

Write lambda for the scalar on B. The scalar on A is also lambda,
by b3|A. The B->C part of b2 gives

    T v=lambda v.

If T_E and T_H are the components on E and H, commuting with b3|E
and a3|F gives, respectively,

    T_E=T,       S L=L T,
    T_H=T,       T R=R S.

The B->E part of a3 gives the already recorded equation on v.
Combining the two equations involving L and R shows T J=J T.
Because J is a single nilpotent Jordan block, its centralizer is
exactly k[J]. Thus T=p(J), for a unique polynomial modulo t^n.
Since L is onto, S is then uniquely determined and equals p(LR);
the scalar lambda is p(0). Conversely these formulas satisfy every
commuting condition. Consequently

    End_A(X(n))_0 ~= k[t]/(t^n).

The positive-degree part is a nilpotent two-sided ideal: degrees add
under composition and only finitely many degrees occur. Quotienting
the whole endomorphism algebra by this ideal gives the displayed
local algebra. Hence End_A(X(n)) is local and X(n) is indecomposable.
The argument works over every field, including F2.

The total dimensions 7n+1 are distinct. We have therefore constructed
infinitely many pairwise nonisomorphic indecomposables on which t^2
acts nontrivially.

## 4. Consequences for the infinite radical

The previous finite-support annihilator theorem applies to P4, which
is projective-injective with nu P4=P4. In that theorem set

    I=rad_modA^infinity(P4,P4),
    F={a in End(P4): Hom(P4,X)a is nonzero for only finitely many
       indecomposable isomorphism classes X}.

It gives F=ann(I). The present family proves t^2 is not in F.
Since End(P4)=k[t]/(t^4), I is a power of (t), and I is contained
in its radical (t). If I were contained in (t^2), then I t^2=0,
contrary to t^2 not belonging to F. Therefore

    I=(t),       F=(t^3).

This also agrees with the direct observation that t^3 has support
only at P4: its image is the essential simple socle of P4, so a map
out of P4 that does not kill this image is a monomorphism, hence a
split monomorphism because P4 is injective.

Let j3:P3->P4 be the radical inclusion and q3:P4->P3 the map with
j3 q3=t, using usual right-to-left map composition in this formula.
The same right-almost-split argument as in the previous note gives

    rad^infinity(X,P4)=j3 rad^infinity(X,P3)

for every X. Since t is in rad^infinity(P4,P4) and j3 is injective,
it follows that

    q3 is in rad^infinity(P4,P3).

Thus the two-sided projective-map ideal K=(q3) is contained in the
full projective infinite radical, over every field. With row i the
source Pi and column j the target Pj, its block dimensions are

    [0 0 0 0
     0 0 1 1
     0 1 2 2
     1 2 3 3].

Indeed a factorization Ri->R4->R3->Rj through q3 has minimum
valuation 4-i+max(0,j-3), and all higher allowed valuations occur.
The ideal has dimension 16. Subtracting from C(A)=(min(i,j)) gives

    C(A/K)=[1 1 1 1
            1 2 1 1
            1 1 1 1
            0 0 0 1],

with determinant zero. As before, containment alone does not settle
the Cartan matrix of A/I_projective, since a larger ideal may change
its determinant. No equality I_projective=K is claimed here.

## 5. Provenance and evidence scope

The finite-support annihilator theorem and the radical-inclusion
identity used in Section 4 are in the constructing agent's previous
note, promoted as

[the finite-support note](2026-10-24-045809-finite-support-actions-detect-an-infinite-radical-corner.md).

The explicit family, endomorphism calculation and resulting exact
corner equality are new construction arguments. No representation-type
classification or field-descent theorem is needed for them.

A targeted scratch calculation helped discover the family: QPA-Rust
0.2.1 over F2 followed images of t^2 under left almost split maps for
twelve steps. The files support_probe.py, support-probe.log and
family-{2,6,10}.json in this directory retain that exploratory trace.
It was not an exhaustive census and is not used as proof of an infinite
statement. The proof above specifies the modules and endomorphism
calculation for all n and all fields. No data/ files were produced.

The [subsequent explicit factorization theorem](2026-10-24-053530-explicit-factorizations-make-the-auslander-radical-limit-hereditary.md) proves q1 has infinite depth and settles the limit: it is hereditary of global dimension one over every field. The complete projective infinite-radical ideal remains unnecessary for that conclusion.
