# Actual syzygy maps, finite projective dimension and fixed enlargements

Date: 2026-09-10T10:41:26+09:00
Agent: /root/fresh_gsc_route; integrated and independently checked by /root
Status: proved/agent; full independent proof audit by /root/fresh_arc_route
Conventions: finite-dimensional algebras over every field; finite left modules; pd(0)=0.

## 1. A fixed-algebra construction retaining the map

Let A be fixed. Write underline(mod A) for the category modulo morphisms
factoring through finite projective modules. Minimal syzygy induces a
functor Omega on this stable category. For an actual A-map f:U->V, put

    s(f)=min{n>=0 : Omega^n(f) is an isomorphism in underline(mod A)},

with s(f)=infinity when this set is empty. This requires a specified map;
isomorphic objects Omega^n U and Omega^n V alone do not define s(f).

Choose a finite projective epimorphism p:P->V and form the actual module

    K_f=ker((f,p):U direct_sum P -> V).                    (1)

The algebra has not changed. In particular this construction is uniform
over one fixed finite-dimensional algebra, independent of the putative
syzygy delay. We use pd(0)=0 in the formulas below.

**Theorem.** The following are equivalent:

    s(f)<infinity;              pd_A K_f<infinity.

If d=pd_A K_f is finite, then

    d <= s(f) <= d+1.                                    (2)

Thus a sequence of actual comparison maps with unbounded finite s(f)
would already give unbounded finite projective dimensions over A itself.
No relative generator or auxiliary endomorphism algebra is required for
this transfer.

The construction is independent of p up to adding projectives. Indeed,
for another projective epimorphism p':P'->V, lift p' through p. An
elementary change of coordinates in U direct_sum P direct_sum P' identifies
the kernel of (f,p,p') with K_f direct_sum P'. Reversing p and p' gives

    K_(f,p) direct_sum P' ~= K_(f,p') direct_sum P.

The resulting finite projective dimension is consequently unchanged.

## 2. Elementary proof of the exact transfer

First, an epimorphism q:X->Y which is an isomorphism modulo projectives
splits and has projective kernel. Choose a stable inverse h:Y->X and
write qh-id_Y=ab through a projective P. Lift a:P->Y across q, obtaining
a':P->X. Then h-a'b is a genuine section. The split kernel has zero stable
identity because q was stably invertible; its identity therefore factors
through a projective, so the kernel is projective.

Apply the horseshoe lemma to

    0 -> K_f -> X=U direct_sum P -> V -> 0.              (3)

Choose projective resolutions of K_f and V and the resulting, possibly
nonminimal, horseshoe resolution of X. For every n>=0 their syzygies fit
into an actual short exact sequence

    0 -> Omega^n K_f -> X_n -> V_n -> 0.                 (4)

Here X_n and V_n represent the minimal syzygies of X and V modulo
projectives, and the epimorphism in (4) represents Omega^n f. This is
the actual comparison map furnished by the horseshoe resolution, not an
isomorphism inferred from equality of object classes.

If Omega^n f is stably invertible, the preceding epimorphism lemma makes
Omega^n K_f projective. Thus pd K_f<=n. This proves one direction and
the lower bound in (2).

Conversely, if pd K_f=d, choose its projective resolution terminating
in degree d. Its (d+1)-st syzygy is zero. At n=d+1 the sequence (4)
therefore makes X_(d+1)->V_(d+1) an actual isomorphism. In the stable
category this is Omega^(d+1) f. This proves the other direction and the
upper bound in (2). The proof also covers projective or zero K_f.

Equivalently, the actual derived mapping cone of f is perfect precisely
when K_f has finite projective dimension. One can see this directly by
comparing f with (f,p): adding the projective summand P changes its cone
by a perfect object, while Cone(f,p)=K_f[1]. This observation is not
needed for the horseshoe proof and does not substitute a complex for the
ordinary module (1).

## 3. The precise failure on the Hanson--Igusa pairs

The current canonical source check is HI39 and
[the current-version source and independent proof](2026-09-09-185059-positive-syzygy-nilpotence-and-frobenius-transport.md).
For Hanson--Igusa's fixed 54-dimensional algebra S, over every field,

    findim S=0,
    Omega^(3k+1) M_k ~= Omega^(3k+1) N_k,
    Omega^(3k) M_k not~= Omega^(3k) N_k,       k>=1.       (5)

These are the current-version statements already checked there; no old
v1 multiplicities enter the argument. The earlier fixed-generator
obstruction is in the companion canonical note
[the fixed-generator note](2026-09-09-185059-fixed-relative-generators-and-the-hanson-igusa-chains.md).

**Corollary.** For k>=1, no actual map M_k->N_k can induce a stable
isomorphism after any finite number of syzygies. In particular, no
isomorphism in (5) is in the image of

    underline Hom_S(M_k,N_k)
       -> underline Hom_S(Omega^(3k+1) M_k,
                            Omega^(3k+1) N_k).           (6)

Here the assertion means that the image contains no invertible morphism,
not that (6) is the zero map.

If such f existed, (1)--(2) and findim S=0 would imply that Omega f is
a stable isomorphism. Stably isomorphic finite modules have isomorphic
minimal first syzygies: adjoining projective summands realizes a stable
object isomorphism, and minimal syzygy removes those summands. Thus
Omega^2 M_k and Omega^2 N_k would be actually isomorphic. Iterating gives
the forbidden degree-3k isomorphism in (5), since 3k>=2. This proves the
corollary, including the claim about every later finite degree.

Consequently the new map-retaining construction succeeds as a general
transfer theorem, but cannot be applied to these delayed object
collisions. The missing datum is an initial comparison map inducing the
eventual isomorphism. It is not merely an omitted choice of matrices:
no such map exists for these pairs. Choosing new modules over a genuinely
different auxiliary algebra might change this obstruction; that has not
been excluded or constructed here.

## 4. Sharp one-syzygy delay when findim is zero

The extra one in (2) cannot be dropped even when findim A=0. Let

    A=k<x,y>/(x,y)^2.

Its only simple module is S=k, with Omega S=S^2. Every first syzygy is
semisimple, so every finite-pd module is projective and findim A=0.

Let U have basis u,v,v_x,v_y with nonzero arrow actions

    xu=v_x,    xv=v_x,    yv=v_y.

All other x and y actions are zero. The span of v,v_x,v_y is a copy
of the regular left module A, and the map f:U->S sending u to 1 and
the other basis vectors to zero gives

    0 -> A -> U --f--> S -> 0.                           (7)

It does not split. A lift of 1 in S has the form
u+a v+b v_x+c v_y; its x and y images are (1+a)v_x and a v_y, which
cannot both vanish over any field. The epimorphism lemma therefore
shows that f is not a stable isomorphism. Its projective kernel and
the horseshoe argument show that Omega f is a stable isomorphism.
Thus s(f)=1. For (1), taking p:A->S, projective lifting through f
gives K_f~=A direct_sum A, so d=0 and s(f)=d+1.

## 5. Arbitrary fixed triangular bimodules still give a bound

Let A and B be finite-dimensional algebras and M any finite A--B bimodule.
No projectivity, flatness, or finite projective dimension of M is assumed.
Set

    Lambda = [ B  0 ] .
             [ M  A ]

A left Lambda-module is a triple Z=(X,Y,phi), where X is a left B-module,
Y a left A-module, and phi:M tensor_B X->Y is A-linear. Write f_A and f_B
for the little left finitistic dimensions. Then

    findim_L Lambda <= f_A+f_B+1                       (1)

whenever f_A and f_B are finite.

**Proof.** The indecomposable projective types come from

    F(P)=(P,M tensor_B P,id),   P projective over B,
    G(Q)=(0,Q,0),              Q projective over A.

Upper-vertex restriction Z->X is exact and preserves projectives.
Thus pd_B X<=pd_Lambda Z. For a finite-pd Z, put r=pd_B X, with r=0
if X=0. After r steps of any projective Lambda-resolution, the upper
component of its syzygy W is projective over B. Denote it X'.

For W=(X',Y',phi') choose an A-projective epimorphism q:Q->Y'. The map

    F(X') direct_sum G(Q) -> W

is identity on X' and (phi',q) on the lower vertex. It is an epimorphism
from a Lambda-projective, and its kernel has the form G(K). The module
G(K) has finite Lambda-projective dimension because W does.

For every finite A-module K, including infinite projective dimensions,

    pd_Lambda G(K)=pd_A K.                             (2)

Indeed a projective A-resolution becomes a projective Lambda-resolution
under G, and applying Hom into G(N) gives exactly the original Hom complex
over A. Consequently all Ext groups with targets G(N) are the corresponding
A-Ext groups, proving the reverse inequality as well. Hence pd_A K<=f_A,
so pd_Lambda Z<=r+1+f_A<=f_B+1+f_A. This proves (1).

Only the upper restriction was asserted to preserve projectives. Lower
restriction need not do so when M has infinite A-projective dimension.
The argument uses (2) only after the entire upper component has vanished.

In particular, any triangular gluing of two copies of the Hanson--Igusa
algebra S, with ANY fixed finite S--S bimodule M, has findim at most one.
The same conclusion holds if one corner is semisimple and the other is S.
The nonprojectivity of the off-diagonal bimodule does not evade this bound.

The bound is attained for M=S and both corners S: the arrow module
(S,0,0) has the nonsplit projective resolution

    0 -> (0,S,0) -> (S,S,id) -> (S,0,0) -> 0.

Thus findim(S tensor_k k(1->2))=1. The actual-map theorem then bounds the
finite syzygy-invertibility delays of every map over this algebra by two.
There is no assertion that an arbitrary delayed object isomorphism lifts.

Iterating (1) also treats any finite directed block-triangular enlargement:
if it has r corners A_i, then

    findim_L Lambda <= sum_i findim_L A_i + r-1.

The induction regards the remaining blocks as a single algebra and the
off-diagonal row or column as its actual bimodule; their multiplication
relations need not be trivial. In particular finitely many findim-zero
corners cannot create unbounded finite projective dimensions this way.

## 6. A genuinely two-way, nonprojective cyclic enlargement

Here is a fixed construction outside both triangular gluing and the
projective/Frobenius tensor-extension test. For any finite-dimensional
algebra A put J=rad A, T=A/J, and D=A direct_product A. Set

    Lambda = [ A  T ]
             [ T  A ]

with the usual diagonal multiplication, the A-actions on both copies of
T induced by A->T, and BOTH off-diagonal products set equal to zero.
Equivalently Lambda=D direct_sum X is a split square-zero extension, where
X is the two-copy swapping T-bimodule. This multiplication is associative.
Its radical is

    rad Lambda = rad D direct_sum X,
    X(rad Lambda)=(rad Lambda)X=0.                      (3)

No splitness of A/J over k is required.

**Theorem.** For this Lambda,

    findim_L Lambda=0.                                (4)

There is an explicit return summand in the actual syzygies, as follows.

If N is a D-module inflated along Lambda->D and P->N is its minimal
D-projective cover, then Lambda tensor_D P->N is its minimal
Lambda-projective cover. Its top map is exactly that of P->N because

    rad Lambda (Lambda tensor_D P)
       = rad D P direct_sum (X tensor_D P).

Its actual kernel is

    Omega_Lambda N
      ~= inflation(Omega_D N)
           direct_sum (X tensor_D top_D N).              (5)

To check the splitting as Lambda-modules, first decompose
Lambda tensor_D P=P direct_sum(X tensor_D P) as D-modules.
The covering map is P->N on the first summand and zero on the second.
Since Omega_D N is contained in rad D P and X rad D=0, X kills this
first kernel summand. It also kills the second because X^2=0. Thus the
kernel splits as displayed in the Lambda-module category, not merely
after restriction. Finally X tensor_D P=X tensor_D top_D P, and the
cover identifies top_D P with top_D N.

The last summand in (5) swaps the two semisimple components of top_D N.
It is nonzero semisimple whenever N is nonzero. If L_i is any simple
module in one copy of A, let L_i' denote the corresponding simple in the
other copy. Formula (5) gives

    L_i' | Omega_Lambda L_i,
    L_i  | Omega_Lambda L_i'.                           (6)

Both are nonprojective: their projective covers have the nonzero cross
radical in (5). If either had finite projective dimension, (6) would
force its dimension to decrease by at least two after this return to
itself. Therefore every simple Lambda-module has infinite projective
dimension.

For an arbitrary finite Lambda-module Z, its minimal first syzygy
Omega_Lambda Z is contained in the radical of a projective module. By
(3) this syzygy is annihilated by X, hence is an inflated D-module.
If it is nonzero, (5) shows that Omega_Lambda^2 Z has a nonzero
semisimple direct summand. Such a summand has infinite projective
dimension by (6). Thus every nonprojective Z has infinite projective
dimension, proving (4).

The same conclusion can also be seen directly from (3): every positive
minimal syzygy is annihilated by X, while X acts nontrivially on every
nonzero projective Lambda-module. Hence a nonzero positive minimal
syzygy can never be projective. Formula (5) records the stronger actual
return responsible for the chosen construction's failure.

## 7. The fixed Hanson--Igusa enlargement

Take A=S, the fixed 54-dimensional split Hanson--Igusa algebra from HI39.
It has twelve simple types, so dim(S/rad S)=12. The construction in §6
is an explicit fixed algebra of dimension

    2*54 + 2*12 = 132.

Both off-diagonal bimodules are nonprojective over S on the relevant
sides. One way to verify this without computation is to use the
presentation S=A0 tensor_k C3 from the existing source note. Every
left or right simple of A0 has infinite projective dimension: A0 has
radical square zero, and its displayed quiver and its opposite have no
sink. Restriction along A0->S preserves projectives. A simple S-module
restricts to a nonzero simple A0-module, so it cannot have finite
projective dimension over S. Thus S/rad S is nonprojective on both sides.

In particular D->Lambda is not a Frobenius extension: its regular module
restricts to D direct_sum X, with the nonprojective semisimple summand X.
The cross bimodule has X tensor_D X nonzero (it returns the regular
semisimple diagonal), although its multiplication inside Lambda is zero.
Thus zero multiplication must not be confused with vanishing tensor
products or with a Tor-acyclic gluing hypothesis.

All finite-pd modules over this 132-dimensional algebra are projective,
and the actual-map theorem bounds every finite syzygy-invertibility delay
by one. An encoded Hanson--Igusa comparison cannot become a terminating
kernel of unbounded finite projective dimension here. The reason is the
explicit simple return in (5)--(6), even though the construction is
two-way and its off-diagonal modules are nonprojective.

## 8. Source and evidence scope

The elementary proofs above retain actual maps and projective covers. They
use no bounded algebra computation. No publication-novelty claim is made for
the mapping-kernel lemma or the triangular finitistic-dimension bound.

Eric J. Hanson and Kiyoshi Igusa, *A Counterexample to the phi-Dimension
Conjecture*, [arXiv:1911.00614v2](https://arxiv.org/abs/1911.00614v2), is the
primary source for the input pairs. The checked local source is
`references/items/arxiv/1911.00614v2/source/phi_dim_final.tex`:
lines 84–109 specify the arbitrary field, tensor algebra and findim zero;
lines 618–622 state the two syzygy assertions. The present comparison uses
this version, with M_k=WX_k and N_k=WY_k. The existing
[source note](2026-09-09-185059-positive-syzygy-nilpotence-and-frobenius-transport.md),
sections 3–6, supplies a separate all-field proof of its finitistic dimension.

## Canonical implications

The actual-map construction converts any unbounded finite delays into
unbounded finite projective dimensions over the same algebra. The specified
Hanson–Igusa collisions have no initial maps to which it applies. Arbitrary
fixed triangular gluing of finitistic-dimension-zero corners gives a finite
bound; the explicit cyclic semisimple gluing has finitistic dimension zero
for every base algebra. These statements add a reusable restriction beyond
the previous fixed-generator and Frobenius tests. They neither bound
finitistic dimension for arbitrary algebras nor exclude other cyclic
constructions. The classical resolution goal and counts remain unchanged.
