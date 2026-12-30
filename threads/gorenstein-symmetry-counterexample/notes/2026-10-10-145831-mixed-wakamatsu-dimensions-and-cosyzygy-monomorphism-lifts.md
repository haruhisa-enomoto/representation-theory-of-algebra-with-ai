# Mixed Wakamatsu dimensions and cosyzygy monomorphism lifts

Date: 2026-10-10T14:58:31+09:00
Agent: assistant (pi; constructing agent)
Status: proved/agent; not independently audited or owner-checked
Scope: finite-dimensional algebras over a field k; finite right modules unless a side is displayed

The owner asked for a creative attack through consequences of GSC. The
mixed-dimension consequence is: a right Wakamatsu module T with
pd(T_A)<infinity and id(_End_A(T) T)<infinity must be tilting if GSC holds.
Its ordinary four-corner transfer is already recorded in
[the dimension note](../../homological-implications/notes/2026-09-17-120405-four-corner-injective-dimensions-and-the-wakamatsu-gap.md).

This note identifies a necessary rank condition for reusing the known
witness, then constructs Wakamatsu counterexamples of every prescribed
positive finite projective dimension and injective dimension one. Their
endomorphism-side injective dimension is nevertheless infinite. The new
construction tests a mixed projective--injective approach rather than
another finite cycle. It is not a GSC counterexample.

## 1. The endomorphism-side finiteness has its own rank cost

Let T_A be finite Wakamatsu tilting, E=End_A(T), with the natural
faithfully balanced bimodule _E T_A. Suppose

    pd(T_A)<infinity,       id(_E T)<infinity.

Duality gives a finite-pd self-orthogonal right E-module DT. Faithful
balance identifies End_E(DT) with A. Consequently

    |DT as a right E-module| = s(A),
    s(E) = |T as a right A-module|.                    (1)

If the original witness has |T_A|<s(A), then DT has strictly more
indecomposable types than E has simples. Thus completing this mixed
finite-dimension transfer while preserving the original rank loss would
also refute finite-pd Boundedness. This is not an exclusion based on an
unproved conjecture; it identifies the additional result such a
construction would establish. The same rank cost found for finite
cycles is therefore not confined to cycles.

There is also an unconditional endpoint condition. If T is not tilting,
then both A and E must have infinite RIGHT little finitistic dimension.
For A this follows from finite-pd Wakamatsu tilting under finite findim.
If findim_R(E) were finite, DT would be classical tilting over E.
Its end algebra A would then be derived equivalent to E and would have
finite right findim as well, making T tilting. This is a contradiction.
Here the classical tilting equivalence and the finiteness invariance of
findim have the same role as in
[the preceding cycle note](2026-10-10-140934-wakamatsu-cycle-obstructions-and-coupled-corner-reductions.md).

In particular, finite pd and finite id on the ORIGINAL A-side are not
a substitute for the mixed condition. The known projective-injective
counterexample already demonstrates that distinction at pd=id=0.
The following construction preserves this distinction at every positive pd.

## 2. Input and the new ordinary algebra

Take a symmetric S with a nonprojective self-orthogonal right module N.
Use basic representatives, with no projective summand in N, and set

    G=S direct_sum N,   A=End_S(G),   W=Hom_S(G,S).

Then W_A is a basic faithful projective-injective Wakamatsu module,
End_A(W)=S, and |W|<s(A). The audited source input and its all-degree
coresolution are in
[the audit consequences](../../openai-homological-counterexample-audit/notes/2026-10-07-085615-consequences-and-repository-impact.md).
The construction below uses those results, without independently
auditing them. In particular A has two infinite regular injective
dimensions and infinite dominant dimension.

Write its minimal right injective coresolution as

    C_0=A,     0 -> C_n --u_n--> I^n -> C_(n+1) -> 0,
    I^n in add(W).

All C_n are nonzero and pd_A(C_n)=n. The injective embeddings are
essential. Fix n>=0, abbreviate L=C_n and X=I^n, and form

    B_n=[[A,0],[L,k]].                                 (2)

A right B_n-module is (Z,V,h:V tensor_k L -> Z). Let

    jZ=(Z,0),    Q=(L,k,id),
    Y=(X,k,u_n),
    T_n=jW direct_sum Y.                               (3)

All these are finite ordinary objects over the original field. There
is no size restriction or unexpanded infinite algebra in the construction.

## 3. Projective and injective dimensions of T_n

The inflation j is exact, sends A-projectives to B_n-projectives, and
preserves projective dimensions. There is an exact projective presentation

    0 -> jL -> jX direct_sum Q -> Y -> 0,               (4)

where the first map is (j u_n,-inclusion) and the map to Y is the sum of
the identity on X and the map (u_n,id) on Q.

For n>=1, dimension shifting in (4) gives pd_B(Y)=n+1. For n=0 it gives
pd_B(Y)<=1. The module Y is indecomposable: its k component is one
dimensional, and a summand with zero k component would be a nonzero
summand of X disjoint from u_n(L), contradicting essentiality. If Y were
projective at n=0, it would be isomorphic to the new indecomposable
projective Q, since its k component is nonzero. That would identify the
injective X with A, which is not injective. Therefore

    pd_B(T_n)=n+1.                                    (5)

For injective dimension, the right adjoint to restriction at A is

    H(Z)=(Z,Hom_A(L,Z),evaluation).

For injective Z this is B_n-injective. The modules (0,V) are injective
for every finite k-vector space V. Thus

    0 -> jW -> H(W) -> (0,Hom_A(L,W)) -> 0

shows id_B(jW)<=1. In fact Ext_B^1((0,k),jW)=Hom_A(L,W) is nonzero,
because L embeds into the nonzero object X in add(W). Hence id_B(jW)=1.
The map k->Hom_A(L,X), 1 |-> u_n, is injective. It gives

    0 -> Y -> H(X) -> (0,Hom_A(L,X)/k u_n) -> 0,

so id_B(Y)<=1. Consequently

    id_B(T_n)=1.                                      (6)

Both finite dimensions (5)--(6) are on the original B_n side.

## 4. Wakamatsu tilting and failure of classical tilting

The module jW is projective, so Ext_B^{>0}(jW,T_n)=0.
Applying Hom_B(-,jW) to (4), the degree-one obstruction is the cokernel
of Hom_A(X,W)->Hom_A(L,W), which vanishes because W is injective.
All higher groups vanish for the same reason. For Ext_B^{>0}(Y,Y),
the degree-one map contains

    Hom_A(X,X) -> Hom_A(L,X),    a |-> a u_n,

which is surjective since X is injective. The higher groups are
Ext_A^{>0}(L,X), again zero. Thus T_n is self-orthogonal.

The old coresolution of A inflates to a coresolution of jA by add(jW).
There is also an exact sequence

    0 -> Q --(u_n,id)--> Y -> jC_(n+1) -> 0,

followed by the inflated old coresolution of C_(n+1). These give an
add(T_n)-coresolution of B_n=jA direct_sum Q. It is proper: for every
old C_m, the groups Ext_B^{>0}(jC_m,jW) and
Ext_B^{>0}(jC_m,Y) equal the corresponding A-Ext groups with targets
W and X, and vanish by injectivity. Hence T_n is Wakamatsu tilting.

The old types jW remain distinct from Y, which is indecomposable and has
a nonzero new-vertex component. Therefore

    |T_n|=|W|+1 < s(A)+1=s(B_n).                       (7)

A classical tilting module has exactly as many types as its algebra has
simples. Thus every T_n is a Wakamatsu counterexample. Since id(T_n)=1,
it admits a classical cotilting completion by dual Bongartz completion;
it is not itself cotilting, again by (7).

## 5. The endpoint has right finitistic dimension at most two

Put E_n=End_(B_n)(T_n), and let e select jW and f select Y. Then

    e E_n e=S,
    f E_n e=Hom_A(W,X),

and the second module is projective on the right over S because
X belongs to add(W). Restriction of right E_n-projectives to e therefore
lands in projective right S-modules.

Taking the k component of an endomorphism of Y gives a surjection
End_B(Y)->k. Its kernel consists of maps (a,0), with a u_n=0; these
factor through jX in add(jW). Consequently

    E_n/E_n e E_n = k.                                (8)

The inclusion jX->Y gives a projective resolution of the right quotient
module k:

    0 -> Hom_B(T_n,jX) -> Hom_B(T_n,Y) -> k -> 0.       (9)

Surjectivity follows from id_Y, and the kernel description is exactly
that just used in (8). In particular pd_(E_n)(k)<=1.

Let Z be any right E_n-module of finite projective dimension. Since
restriction at e preserves projectives, Ze has finite pd over the
self-injective S and is projective. The evaluation map

    Ze tensor_S e E_n -> Z

has projective domain. Its kernel and cokernel have zero e component,
so (8) makes each a finite sum of copies of k. Each has pd at most one
by (9). The two short exact sequences of this evaluation map therefore
give pd_(E_n)(Z)<=2. Hence

    findim_R(E_n)<=2.                                 (10)

No bound on the injective dimension of E_n is inferred from (10).

Now id(_E_n T_n) cannot be finite. If it were, DT_n would be a
finite-pd Wakamatsu right E_n-module and thus tilting by (10).
But faithful balance gives

    |DT_n|=s(B_n)>s(E_n)=|T_n|,

contrary to the summand count for a classical tilting module. Thus

    id(_E_n T_n)=infinity.                            (11)

The proposed mixed-dimension transfer fails for this entire family.
Also B_n itself has two infinite regular dimensions: it is an IG
triangular cap on the two-infinite-side A, covered by
[the cap theorem](2026-10-09-205300-ig-caps-and-regular-orthogonal-syzygy-mixtures.md).

## 6. Consequence for the next construction

This is a genuine family of ordinary Wakamatsu modules of arbitrary
positive finite pd and id exactly one. It shows that moving away from
the pd-zero witness and supplying both finite dimensions on its original
side still does not address the mixed endomorphism-side condition.
The obstruction is explicit: the endpoint's right findim is at most two,
and the Wakamatsu dual would have too many summand types.

A transfer avoiding the finite-pd Boundedness problem must replace the
rank-deficient input by a rank-neutral one, rather than merely raise its
projective dimension or complete it on one side. This does not prove that
such a replacement is impossible or that general GSC follows from
finite-pd Boundedness.

No computation or new data file was used. The new proofs are not
independently audited or owner-checked, and no novelty claim is made.

## Canonical implications

Extend the mixed-dimension/cycle boundary with the endomorphism-side
rank cost and the necessary infinite right findim of both endpoints.
Record the cosyzygy-monomorphism family as a reusable construction,
including (5), (6), (7), (10), and the failure (11). The GSC target
remains unresolved; this is not a finite regular-side construction.
