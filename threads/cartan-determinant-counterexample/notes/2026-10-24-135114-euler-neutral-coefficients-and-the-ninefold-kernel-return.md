# An Euler-zero balanced coefficient fiber with a ninefold kernel return

Date: 2026-10-24T13:51:14+09:00
Agent: /root/graded_realization (constructing agent); /root (recording)

Status: proved/agent, not independently audited or owner-checked.
All constructions and maps hold over every field. No computation.

/root supplied the balanced-fiber input and the determinant-neutralization
proposal, and identified the possible old-kernel interpretation of the omitted
projective. The explicit algebras, module maps, coefficient kernels, and
connecting map below complete those constructions. The natural Hom formula
for the common-channel modules is an input from /root/geometric_orientation,
2026-10-24-133042-common-channel-intertwiners-and-coefficient-kernels.md,
Sections 1--4. No independent audit of that input is being made.

This package gives an actual determinant-preserving coefficient operation
and an exact nonzero return to the old kernel. It does not prove that old or
new simple resolutions terminate. In particular no old-simple projective-
dimension bound from the independent-channel construction is imported into
this partial-family construction.

## 1. The left module and its endomorphisms

Let C be the product of the three-Kronecker path algebra and k. Its vertices
are 0,1,2, its arrows are a,b,c:0->1, and vertex 2 is isolated. Products
traverse paths left to right. In particular left arrow actions take the
vertex-1 component to the vertex-0 component. The Cartan matrix is

    C_C = [1 3 0]
          [0 1 0]
          [0 0 1].

Let M be the left C-module with basis m_0,m_1 at vertices 0,1 and actions

    a m_1=m_0,       b m_1=c m_1=0.

Write Q_i=C e_i. There is an exact minimal projective resolution

    0 -> Q_0^2 --(b,c)--> Q_1 -> M -> 0,                  (1)

where Q_1->M sends e_1 to m_1. Set V=C direct_sum M.

A map M->C must send m_1 to a multiple of e_1. Its commutation with the
zero b- and c-actions forces that multiple to vanish, so Hom_C(M,C)=0.
The identity a-action gives End_C(M)=k. Also Hom_C(C,M)=M. Consequently

    dim End_C(V)=dim C+dim M+1=6+2+1=9.                   (2)

Applying Hom_C(-,C) to (1) gives the injection

    k -> (e_0 C)^2,       1 |-> (b,c).

The target has dimension 8, so Ext_C^1(M,C) has dimension 7. Applying
Hom_C(-,M) gives the zero map k->k^2, so Ext_C^1(M,M) has dimension 2.
All other positive Ext groups from the projective summands of V vanish,
and C is hereditary. Hence

    dim Hom_C(V,V)=9,
    dim Ext_C^1(V,V)=9,
    Ext_C^n(V,V)=0 for n>=2.                             (3)

Thus the zero Euler value here is realized by equal nonzero Hom and Ext
spaces, rather than an acyclic coefficient fiber.

## 2. The actual coefficient algebra and the partial family

Put T=End_C(V)^op and regard W=V as a right T-module by

    v * f^op=f(v),       f in End_C(V).

It has the following ordinary presentation. Retain vertices 0,1,2 and add
one vertex *, corresponding to M. Add an arrow p:1->*. Then

    T=kQ/(bp,cp),
    Q: 0 --a,b,c--> 1 --p--> *,       2 isolated.          (4)

Indeed the three maps Q_0->Q_1 are a,b,c; the map Q_1->M is the quotient
in (1); the unique map Q_0->M is their composite through a. The composites
through b,c vanish, and there are no maps M->C. Thus a basis of T consists
of four idempotents, a,b,c,p, and ap: it has dimension 9. The four left-C
summands Q_0,Q_1,Q_2,M are pairwise nonisomorphic indecomposables with residue
field k, so T is split basic. Its global dimension is 2, directly from its
length-two relations, although finite global dimension of T is not used as
a termination claim for the final common-channel algebra.

The left C-idempotents split W into three right T-modules

    W_0=e_0V=(1,3,0,1),
    W_1=e_1V=(0,1,0,1),
    W_2=e_2V=(0,0,1,0),                                  (5)

where the coordinates are the T-vertices 0,1,2,*.
Explicitly W_0 has basis e_0,a,b,c,ap; W_1 has basis e_1,p; W_2 has basis
e_2. Thus

    W_0=e_0T, W_1=e_1T, W_2=e_2T,
    W=W_0 direct_sum W_1 direct_sum W_2.                  (6)

This is a proper projective family: it omits P_*=e_*T=S_*.
Each W_i is indecomposable with endomorphism field k and the three are
pairwise nonisomorphic.

The natural double-centralizer map is an isomorphism

    C -> End_T(W).                                       (7)

One direct proof uses V=C+M. An endomorphism commuting with End_C(V)
preserves its two summands. On C, commutation with all right multiplications
makes it left multiplication by some z in C. Every map C->M given by
1|->m then forces its action on M to be m|->zm. Thus it is exactly the
left C-action. Alternatively (6) identifies End_T(W) with eTe=C, where
e=e_0+e_1+e_2. No algebraic-closure assumption is needed.

In the common-channel source-row Hom convention,

    C_W=(dim Hom_T(W_i,W_j))=C_C^tr,
    w=(dim W_0,dim W_1,dim W_2)^tr=(5,2,1)^tr.

Both conventions give the same quadratic scalar:

    kappa=w^tr C_W^(-1) w=25+4+1-30=0,
    det C_W=1.                                          (8)

Therefore for every scalar q,

    det(C_W+q w w^tr)=1.                                (9)

Using the actual common-channel Schur formula, this coefficient pair leaves
the final endomorphism Cartan determinant equal to det C_R for every old
pairing q_R(L,K). It does not require tuning q.

## 3. The dual-fiber projective cover over C

Write F=DW=D(V), a right End_T(W)=C-module. Its dimension vector is
(5,2,1). Choose the following basis of W_0=e_0V:

    e_0, a, b, c, ap,

and call the dual coordinate functionals lambda_0,lambda_a,lambda_b,
lambda_c,lambda_m. The last functional is dual to the M-component m_0,
identified with ap in W_0. At vertex 1 there are two dual coordinates,
one from Q_1 and one from M. The right C-actions on F satisfy

    lambda_a a = q^*,    lambda_b b=q^*,    lambda_c c=q^*,
    lambda_m a=m^*,

and all other arrow actions on this basis are zero. The isolated coordinate
is independent. Thus a minimal C-projective cover is

    P_0(C)^5 direct_sum P_2(C) -> F,                    (10)

with top generators corresponding to 0,a,b,c,m and the isolated coordinate.
Its kernel is P_1(C)^13. In order, a basis of the thirteen radical relations
is

    r_1 = E_0 a,        r_2 = E_0 b,        r_3 = E_0 c,
    r_4 = E_a b,        r_5 = E_a c,
    r_6 = E_b a,        r_7 = E_b c,
    r_8 = E_c a,        r_9 = E_c b,
    r_10= E_m b,        r_11= E_m c,
    r_12= E_a a-E_b b,  r_13= E_a a-E_c c.                (11)

Here E_j denotes the top generator of the jth cover summand, not an
endomorphism or a common-channel module. The coefficient map has rank two
on the fifteen-dimensional vertex-1 radical, giving exactly (11). Thus
pd_C F=1. Its positive self-Ext in (3) shows that this coefficient fiber is
not a tilting replacement of the regular C-module.

Under Yoneda, P_i(C)=Hom_T(W,W_i). Therefore (11) is represented by an
actual T-module map

    g: W_1^13 -> W_0^5 direct_sum W_2,                   (12)

whose jth column is the indicated a,b,c combination in (11). The induced
map after Hom_T(W,-) is injective. The actual module map (12) is not.

## 4. Its actual kernel is nine copies of the omitted projective

At T-vertex 1, map (12) has rank 13, exactly as in (11). At T-vertex * its
source has basis p_1,...,p_13. Only the a-entries survive, since bp=cp=0.
The map at * sends

    p_1 -> E_0 ap,    p_6 -> E_b ap,    p_8 -> E_c ap,
    p_12 -> E_a ap,   p_13 -> E_a ap,

and the other eight basis vectors to zero. Its rank there is four. Hence
its full T-kernel is P_*^9, embedded by the nine columns

    p_2, p_3, p_4, p_5, p_7, p_9, p_10, p_11,
    p_12-p_13.                                          (13)

These formulas hold in every characteristic.

The natural map W_0^5+W_2 -> DT is determined by the same six functionals
used in (10). Explicitly, a functional lambda on W_i=e_iT determines the
T-map

    z |-> [t |-> lambda(zt)].                            (14)

Their images generate DT: its top is S_0^5+S_2. Thus (14) is its projective
cover. The composites with g vanish by (11); the cover source has dimension
26, DT has dimension 9, and g has image dimension 26-9=17. Consequently

    0 -> P_*^9 --iota--> W_1^13 --g-->
      W_0^5 direct_sum W_2 -> DT -> 0                    (15)

is an exact T-projective resolution, with iota given by (13). In particular
its last term is genuinely outside add(W).

Equivalently, tensoring (10)--(11) over C with the (C,T)-bimodule W gives

    Tor_1^C(DW,W)=P_*^9,
    DW tensor_C W=DT,
    Tor_n^C(DW,W)=0 for n>=2.                            (16)

The nine-dimensional Tor is dual to Ext_C^1(V,V) in (3). Formula (15)
retains its actual right-T-module structure and embedding, rather than
only its dimension. It is the first mixed coefficient interaction.

## 5. The omitted projective becomes an actual ninefold return to K

Now apply the shared-channel construction over an arbitrary old R with

    0 -> K -> V_R -> D -> 0,
    0 -> I -> U -> L -> 0,

as in the input note. Use V_R here to distinguish the old projective module
from the balanced left C-module V of Section 1. Write

    B=R semidirect ((D^vee tensor I) tensor T),
    G=P direct_sum E_W,       H=Hom_B(G,-),
    Lambda=End_B(G),          P=inflated R.

The functor E is exact. Since all W_i are T-projective, the supplied Hom
decomposition

    Hom_B(E_W,E_Z)=Hom_T(W,Z) + B_0 tensor Hom_k(W,Z)

also shows that H composed with E is exact on all right T-modules. The old
P component is exact as well. Therefore H composed with E takes (15) to
an exact sequence.

Moreover Hom_T(W,P_*)=0. Hence every map E_W->E_(P_*) has zero induced
coefficient intertwiner and lands in its M-annihilator. Maps P->E_(P_*)
also land there. Since dim P_*=1,

    H(E_(P_*))=H(ann_M E_(P_*))=H(U direct_sum K).         (17)

Combining (15) and (17) gives the actual exact sequence

    0 -> H(U direct_sum K)^9 -> H(E_(W_1))^13
      -> H(E_(W_0))^5 direct_sum H(E_(W_2))
      -> H(E_(DT)) -> 0.                                (18)

The two middle modules are Lambda-projective, as is H(U). Schanuel
comparison with a minimal projective resolution therefore gives

    Omega_Lambda^2 H(E_(DT)) ~= H(K)^9
                 modulo projective summands.             (19)

The connecting map in (18) is completely specified by (13). Let

    j_p:U direct_sum K -> E_(W_1),
    j_p(u,k)=(u,k) tensor p.

This is a B-map: its domain is inflated, and f(k)=0 makes its image
annihilated by M. The first map of (18) is obtained by applying H to the
13-by-9 matrix with entries j_p in rows 2,3,4,5,7,9,10,11 for its first
eight columns and entries j_p,-j_p in rows 12,13 for its last column.
Its K-part is literally k |-> (0,k) tensor p with the same matrix.

Thus the old-kernel return is nonzero and has an actual map. Nothing in
(18)--(19) asserts cancellation with another source operation. In particular
neither kappa=0 nor the finite T-resolution bounds the projective dimensions
of the final old or new simples. Their approximations may encounter this
same omitted-projective defect.

## 6. A reusable coefficient Euler-neutralization operation

The Kronecker part alone is a balanced pair

    C_K=k(0 --a,b,c-->1),       V_K=C_K direct_sum M,
    T_K=End_(C_K)(V_K)^op,     W_K=V_K.

It has det C_(W_K)=1, fiber dimensions (5,2), and

    kappa_K=25+4-30=-1.

Its Hom and Ext dimensions are respectively 8 and 9. The isolated pair
(C_+=k,V_+=k,T_+=k,W_+=k) has determinant 1 and kappa_+=1. The balanced
pair in Sections 1--5 is their direct product.

More generally, suppose a split balanced coefficient pair has invertible
coefficient Hom-Cartan matrix C_W and integer

    kappa=w^tr C_W^(-1)w.

For example kappa is integral whenever End_T(W) has finite global dimension.
If kappa>0, take its direct product with kappa copies of the Kronecker pair.
If kappa<0, take its direct product with -kappa copies of the isolated pair.
If it is zero, no auxiliary factor is needed. The new coefficient matrices
are block diagonal, their fiber vectors concatenate, and consequently

    kappa_new=0,       det C_(W_new)=det C_W.              (20)

The maps are the componentwise module actions and endomorphisms. In the
balanced presentation C_new=product C_i, V_new=direct_sum V_i, there are no
cross-factor C-module maps, so

    End_(C_new)(V_new)^op=product End_(C_i)(V_i)^op,
    End_(T_new)(W_new)=product End_(T_i)(W_i).

Thus (20) is an operation on actual coefficient pairs. In the final common-
channel construction all factors still act through the same old R. That
final algebra is not asserted to be a direct product: the Schur correction
q w_new w_new^tr has cross-factor entries. Its determinant, nevertheless,
is unchanged for every q by the ordinary determinant lemma.

Neutralization may add the nonzero homological burden (16), or other old-
kernel returns when combined with a different fiber. No preservation of
termination, finite global dimension, or cancellation is claimed.

## 7. Completed scope

The completed package consists of the split nine-dimensional coefficient
algebra (4), the actual three-object partial family (6), double-centralizer
isomorphism (7), determinant identity (9), exact maps (11)--(15), ninefold
old-kernel return (18)--(19), and the product neutralization operation (20).
No candidate census or QPA computation is used.
The next compatibility problem, if pursued separately, requires actual maps
in both the old and new simple resolutions that interact with the specified
matrix j_p. Numerical multiplicity matching alone does not solve it.

## Canonical implications

Claim 100 supplies an actual coefficient operation preserving the old Cartan determinant for every source pairing. Its exact ninefold return to K remains a homological obligation. The product neutralization lemma also applies to other integral coefficient Euler values, without asserting preservation of termination.
