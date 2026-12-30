# The actual quotient socle row and further product obstructions

Date: 2026-10-10T07:17:49+09:00
Agent: /root
Status: proved/agent, using the specified exact rational finite calculations

The 106-dimensional module previously used as a test object is the actual
mixed-vertex left-socle row of the 7708 connecting bimodule. This holds for
every normalized branch extension and every embedding of the same
1980-dimensional pushout. Every left-socle row of the quotient is
projective-free as a right R-module.

It follows that no nonzero external product with a projective right factor
embeds in the quotient. A finite calculation excludes all 121 products
Omega^a J_l tensor Omega^b J_r for -5≤a,b≤5 as well. The first bimodule
syzygy and cosyzygy of the old pushout also cannot replace it inside the
original coefficient. None of these results supplies a smaller ARC algebra.
The record remains 7708; independent audits remain deferred.

The [finite manifest](../../../results/auslander-reiten-counterexample/quotient-socle-row.md)
states the computation, inputs, exact scope and reproduction command.
Tensors without subscripts are over Q.

## 1. The left-socle functor identifies a small coefficient

Retain A, R=hAh, F'=hFh and D from the
[7708 construction](2026-10-09-222659-arc-7708-compatible-quotients.md).
Write F_bar=F'/Phi(D), where Phi is any bimodule embedding of the displayed
pushout D. Its dimension is 7328. Define the right R-module

    C_i(M)=Hom_R(S_i,M)

for an R-bimodule M, using the left simple S_i in the Hom argument.

The left restriction hAe_j has socle S_j at a retained vertex j, and
hAe_q=J_l has socle S_m. Consequently Hom_R(S_m,hA), as a right A-module,
is the two-dimensional module K with top S_q, radical S_m, and a14
acting nontrivially. Indeed right multiplication by a14 carries the
socle of J_l nontrivially to the socle of Re_m by the established
inclusion J_l→Re_m. All other radical actions vanish. For i≠m,

    Hom_R(S_i,hA)=S_i^r.

Since F is left A-projective, evaluation gives natural isomorphisms

    C_m(F')=(K tensor_A F)h,
    C_i(F')=(S_i^r tensor_A F)h,       i≠m.               (1)

Put P_l=Re_m and P_r=e_mR. The pushout
D=(P_l tensor J_r)+(J_l tensor P_r) lies inside P_l tensor P_r.
Its entire left socle already lies in J_l tensor P_r. Thus

    C_m(D)=P_r,       C_i(D)=0 for i≠m.                  (2)

The [all-boundary splitting theorem](2026-10-10-021734-all-compatible-boundaries-and-left-splitting.md)
makes 0→D→F'→F_bar→0 split on the left. Applying C_i is therefore exact,
and (1)–(2) give

    C_m(F_bar)=(K tensor_A F)h / P_r,
    C_i(F_bar)=C_i(F') for i≠m.                          (3)

The copy of P_r in (3) is the image of the actual socle map of Phi.
It is not assumed to be a separately chosen copy.

## 2. The universal extension splits after restriction

Let H=K tensor_A V be the certified 188-dimensional arrow extension.
The two branch twists fix K: they only scale the dual ideal, which
annihilates K. Hence every normalized F gives an exact sequence

    0→H→K tensor_A F→K²→0.                              (4)

The finite calculation gives Ext_A^1(K,H)=Q². Form its universal
extension

    0→H→E_u→K²→0

using a basis of this Ext space. Any sequence (4) is its pullback along
a scalar matrix K²→K², because End_A(K)=Q.

The certificate exhibits an embedded P_r in Hh. Put C=Hh/P_r and
W=E_u h/P_r. Their dimension vectors and socles, in order 0,1,m,p, are

    C: (28,20,38,18),       soc C=(1,0,2,2);
    W: (28,20,40,18),       soc W=(1,0,4,2).

Since Kh=S_m^r, there is an exact sequence

    0→C→W→(S_m^r)²→0.                                  (5)

The S_m-socle dimension increases by exactly two in (5).
Thus Hom_R(S_m^r,W)→Hom_R(S_m^r,(S_m^r)²) is onto, so (5) splits.
The copy of P_r in Hh is injective-projective and splits too. Therefore
the restriction to R of each universal Ext class is zero, and so is the
restriction of every class defining (4). It follows that

    (K tensor_A F)h ≅ Hh+(S_m^r)² ≅ P_r+W.              (6)

The finite calculation also checks that every map from each indecomposable
right projective to W kills its socle. Hence W is projective-free.
Equivalently, a map nonzero on such an essential simple socle would split
a projective summand into W.

Every embedding P_r→P_r+W splits as a right R-map. By Krull–Schmidt its
quotient is isomorphic to W. Equations (3) and (6) therefore prove

    C_m(F_bar)≅W,                                       (7)

uniformly for every Phi and every normalized branch choice under
consideration. In particular the particular copy of P_r used to construct
the numerical model of W does not restrict the assertion to one boundary.

## 3. All the left-socle rows are projective-free on the right

The full side-projective A-bimodule F has no projective A-bimodule
summand, by the
[corner projective-freeness proof](2026-10-09-184811-corner-projective-freeness-and-perpendicular-module.md)
and its antecedent. Thus each simple tensor row S_i^r tensor_A F has
no right A-projective summand. To recall the argument, a projective
summand of a simple tensor row lifts, by right projectivity of that
summand, to the corresponding idempotent row of F. Left projectivity
identifies the simple tensor row with multiplication by a primitive left
socle element. The resulting map from an external product of two
projectives is nonzero on its simple essential bimodule socle; it would
split a projective A-bimodule from F, a contradiction.

Restriction by h preserves projective-freeness for this Nakayama-stable
corner, as proved in the cited note. Hence the three modules C_i(F_bar)
with i≠m are projective-free, by (1) and (3). The remaining one is W,
which is projective-free by Section 2. Their dimensions are

    i:                    0     1     m     p
    dim C_i(F_bar):       6     8    106    88.

The dimensions at 0,1,p also follow from the previously recorded left
decomposition of F_bar.

If N_l and Q_r are nonzero, with Q_r right projective, an embedding

    N_l tensor Q_r → F_bar

would restrict on any simple left-socle summand of N_l to an embedding
of Q_r into some C_i(F_bar). This is impossible. Therefore **no such
external product embeds**, with no condition on the size, socle or
perpendicularity of N_l. This strengthens the projective-right-factor
case of the
[earlier simple-socle bound](2026-10-10-065311-simple-socle-product-bound.md).

There is a related obstruction for non-product modules. If an R-bimodule
M is nonzero and projective-free on the left, a bimodule projective cover
P→M kills the whole left socle of P. Its kernel Omega_(R^e) M therefore
has that same left socle, whose nonzero rows are right projective.
Consequently Omega_(R^e) M cannot embed in F_bar either.

## 4. One hundred twenty-one nonprojective products

Let N_b=Omega^b J_r, using minimal syzygies and cosyzygies. The finite
certificate covers exactly -5≤b≤5. It gives

| b | dim N_b | dim Hom_R(N_b,W) | Rank of all socle images |
|---:|---:|---:|---:|
| -5 | 150 | not needed | dimension obstruction |
| -4 | 122 | not needed | dimension obstruction |
| -3 | 96 | 49 | 0 |
| -2 | 72 | 42 | 0 |
| -1 | 46 | 31 | 0 |
| 0 | 18 | 14 | 0 |
| 1 | 46 | 29 | 0 |
| 2 | 72 | 42 | 0 |
| 3 | 96 | 51 | 0 |
| 4 | 122 | not needed | dimension obstruction |
| 5 | 150 | not needed | dimension obstruction |

Every one of these right modules has S_m in its top. Frobenius duality
identifies J_l with D J_r up to the vertex-preserving Nakayama twist and
interchanges syzygies with cosyzygies. Hence S_m belongs to the socle of
Omega^a J_l for every -5≤a≤5.

An embedding Omega^a J_l tensor N_b→F_bar would then restrict to an
embedding N_b→C_m(F_bar)=W. The table excludes it, either by dimension
or because every map kills its nonzero socle. This excludes all 121
displayed products, including the earlier twenty-five products for which
only lifting had been established. No infinite syzygy pattern is inferred.

## 5. Neither adjacent bimodule shift can replace D

Put I=P_l tensor P_r, of dimension 4096. The essential embedding D→I
is an injective envelope, and

    Omega_(R^e)^(-1) D = I/D = L_l tensor L_r,
    L_l=P_l/J_l,       L_r=P_r/J_r.

Both L modules have dimension 46. The socle of L_l contains S_0, so the
left S_0-row of this cosyzygy contains L_r. It cannot embed in F', whose
S_0-row has dimension only six. The 2116-dimensional cosyzygy would
numerically give dimension 7572 if it embedded; its embedding is what
fails.

The minimal projective cover of D is I². Its two top generators come
from P_l tensor J_r and J_l tensor P_r; their intersection is radical
in both pieces. Thus

    dim Omega_(R^e) D = 2·4096−1980=6212.

On the left S_m-socle, one projective-cover component is the right
projective cover P_r→J_r, followed by J_r→P_r; the other is zero because
P_l→J_l kills the left socle. Therefore

    C_m(Omega_(R^e) D)=Omega J_r + P_r.                  (8)

An embedding of this syzygy into F' would embed (8) into P_r+W by (6).
Split off the injected P_r. Its quotient is W by Krull–Schmidt, so
Omega J_r would embed in W, contrary to the b=1 row of the table.
The 6212-dimensional syzygy therefore cannot replace D either.

## 6. A generated ideal fails the complete-resolution condition

A separate non-product candidate is

    I_q=R r R=hAe_qAh,
    r=a8 a3−a9 a7−a11 a12,

where the arrow names are those of the thirteen-arrow presentation of R.
The expression for r is a12 a14 in the full algebra A. Native QPA gives

    dimvec I_q=(11,22,30,10),       dim I_q=73,
    top I_q=(S_m^r)^8,            soc I_q=S_0^r+S_1^r+S_m^r+S_p^r.

This ideal lies in rad R, so it has no projective summand on either side:
a projective submodule would split in the injective regular module and
would give a direct summand of R contained in rad R, which is impossible.
Its p-socle is the primitive Frobenius socle element at p and is also a
left S_p-socle element. Consequently

    stableHom_R(X,I_q)≠0,       X=S_p.

Thus Hom_R(P_X,I_q) is not exact for the fixed complete resolution P_X.
The ideal fails the complete-resolution quotient criterion already in
degree zero; a positive Ext prefix cannot repair this obstruction.

## Canonical implications

The actual mixed socle row is now known, and no right splitting of D→F'
was needed. Projective right factors of arbitrary size, the 121 displayed
two-nonprojective-factor products, both adjacent bimodule shifts of D,
and the displayed generated ideal do not give the desired further quotient.
These conclusions hold in their stated scopes, not for all non-product
bimodules or all ARC constructions. The active target remains below 7708.
