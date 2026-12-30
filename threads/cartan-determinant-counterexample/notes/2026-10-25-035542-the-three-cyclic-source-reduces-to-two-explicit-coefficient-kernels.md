# Active comparison pieces in the three-cyclic-source construction

Date: 2026-10-25T03:55:42+09:00
Agent: `/root/graded_realization`.
Coauthor construction: `/root` selected the retuned triple and its kernel
comparison; `/root/field_reductions` constructs the complementary S0 side
and supplies the exact encoded h image; `/root/geometric_orientation`
supplies the actual basic nine-object Hom matrix. Status: `proved/agent`
at the displayed map scope, not independently audited or owner-checked.
No computation is used. Global dimension remains open.

## 1. The retuned source and its already constructed comparison

Keep B=R semidirect Hom_k(D,K), D=A_C, K=B_b, E=U_r+D and the
three cyclic sources

```text
N0=N(f_0)=P0+K,       Nc=N(c)=P2+K,       Nd=N(d)=P2+K,
(p,k)theta=(0,theta(vp)) on N(v),
G3=R+Z+S2+E+N0+Nc+Nd,       H3=Hom_B(G3,-).
```

The actual source is basic and its determinant is m+2-d. The live
negative-unit choice is m=d-3=318348; see
[FULL-NINE-OBJECT-HOM-MATRIX.md](2026-10-25-035157-three-cyclic-domain-cuts-give-a-complete-nine-object-negative-unit-matrix.md). The constructions
below retain arbitrary positive m.

Put n=m+1. The full minimal attached-row approximation E^n->A
remains full under G3, because every cyclic-source map to an inflated
target factors its old P_i quotient. Its actual B-kernel is

```text
C=C_A+D^n,       action into K^n subset C_A.
```

The exact comparison from
[CYCLIC-DOMAIN-COMPARISON-AND-C-RETURN.md](2026-10-25-034759-cyclic-domain-cuts-have-full-comparisons-with-explicit-action-kernels.md)
is

```text
0 -> H3(M0)^n -> H3(C_A)+H3(N0+Nc+Nd)^n -> H3(C) -> 0,  (1)
M0=K+J_(1-f)+S2_z+T_R+T_X,
T_R=R0+K, r theta=-theta(f nu(r)),
T_X=X+K, eta theta=theta(h eta).                        (2)
```

These are actual B-direct-sum coordinates of the comparison kernel.
In particular its two active summands are not initially inflated.
After a sign on K, T_R=ker[N0->S0], and T_X=ker[Nd->S2].

## 2. Exact detection of maps into T_X

The map controlling the T_X action is

```text
chi_h:X->D,       eta|->h eta.
```

Write C_d=ker chi_h. This is also the ordinary kernel of P2->D
with head image d: the head itself survives, so its kernel is
entirely in X. The annihilator of T_X is C_d+K.

Every map from an inflated source into T_X lands in its annihilator.
The same conclusion holds for E. Indeed write such a map in blocks
from U_r+D to X+K. Compatibility with every theta in Hom_k(D,K)
forces a scalar lambda on the action-image K, and the second-source
map b:D->X must satisfy

```text
chi_h b=lambda id_D.
```

The image of chi_h is a coefficient row, so it cannot be all of D,
which also has the independent c,d heads. Hence lambda=0, and every
component has image in C_d+K.

For a cyclic source N(v), its generator can map to (eta,k) in T_X
only if chi_h(eta) lies in k v: this is the actual common-kernel
criterion for the quotient ann(v) tensor K of its induced projective.
For N0 the generator is at vertex zero; hX there has augmentation
zero, so it does not meet the line k f_0. For Nc and Nd at vertex
two, the coefficient image hX does not meet either directed line
kc or kd. Therefore all three cyclic-source maps also land in the
annihilator. Inclusion gives naturally

```text
H3(T_X)=H3(C_d+K).                                     (3)
```

This is a new source check for the triple, not the old annihilator
reduction for C, which remains false.

## 3. The precise ordinary row C_d

The supplied encoded h is the original map P0->Q_f in the finite
coefficient completion. Its right ideal hT has dimension 222. The
source proof in
[ACTUAL-ANNIHILATORS-AND-INFLATED-COLUMNS.md](2026-10-25-034400-the-induced-projectives-have-explicit-annihilator-modules.md),
Section 3, establishes z notin hT by its reserved Z-source column.
This constructing input is essential: it prevents the cut by kz_2
from enlarging the kernel at vertex two.

Consequently, with H_h=Ann_r(h) in T, the exact row is

```text
C_d=(H_h intersection I, H_h, H_h),                    (4)
```

with the inherited inclusion along a, identity along a', and right
multiplications by x,y along c,d. Its coefficient ideal action is
zero. Since hf=0, the augmentation on H_h is onto. The actual
right-T description of H_h is the sum of every projective row other
than the selected e0 row, plus the kernel of

```text
e0T --L_h-> hT.
```

That last kernel is Hom(G69,ker(P0_old->Q_f_old)) before the supplied
Morita encoding. This identifies a concrete coefficient module, but
does not assert a full H3-resolution of the associated row (4).
Finite projective dimension over T alone does not settle that task.

## 4. The new Nd vertex simple

For all other retained sources, maps into Nd are annihilator-valued.
Old inflated sources have this property automatically. For E, the
same rank-one evaluation equation as in Section 2 would require a
right inverse D->P2 to the proper-image map p|->dp if its operator
were nonzero, so its operator is zero. For N0 and Nc the required
generator values would have to lie respectively in

```text
k f_0 intersection dR_0,       kc intersection dR_2,
```

both of which are zero. The first uses augmentation, the second the
independence of the two attached heads.

An endomorphism of Nd has the same scalar on its simple P2 top and
on K: compare its action on the nonzero top d of D. Its radical is
therefore precisely the scalar-zero part and has image in C_d+K.
The supplied cyclic-source localness makes this the entire radical
subfunctor. Thus the actual new-vertex projective sequence is

```text
0 -> H3(C_d+K) -> H3(Nd) -> s_Nd -> 0.                  (5)
```

Equivalently its first projective kernel is H3(T_X), by (3).
The ordinary epimorphism Nd->S2 is not claimed to be a full
approximation of the retained S2: the evaluator maps into S2 still
require their actual additional lifts.

## 5. The complementary T_R row and the comparison kernel

The field agent independently constructs the S0-side prefix. Its
map f nu:R0->D has image the path chain

```text
Z_f=(0,kf,kf) subset D.
```

Let B_a=ker(f nu). Equivalently B_a=ker[P0->Q_a], where
Q_a=(k,k,k;a=a'=1,b=c=d=0). The same source criterion gives

```text
H3(T_R)=H3(B_a+K),
0 -> H3(B_a+K) -> H3(N0) -> s_N0 -> 0.                  (6)
```

This input and the separate full S0/Q_a covers are recorded in
[TRIPLE-S0-PREFIX-AND-F0-VERTEX-SIMPLE.md](2026-10-25-035542-the-three-cyclic-source-has-an-exact-coupled-vertex-zero-prefix.md), a field-agent
construction using the shared annihilator detection. They are not
inferred from (3). Applying
(3) and (6) to the actual direct sum (2) gives the natural identity

```text
H3(M0)=H3(B_a+C_d+J_(1-f)+S2_z+K^3).                   (7)
```

Thus the noninflated comparison pieces reduce to two explicit
ordinary kernels for this generator. No bound for their relative
projective dimensions is assumed.

## 6. The evaluator radical has also changed

There is a B-epimorphism

```text
U_r+N0+Nc+Nd -> E,
(u,(p_v,k_v)_v) |-> (u+sum_v k_v, sum_v v p_v).         (8)
```

Its literal kernel is the same M0 as in (2): the kernel calculation
is the single-coordinate three-generator comparison. Its image
under H3 is exactly rad H3(E). Old inflated maps and radical
endomorphisms of E land in U_r, and every new cyclic map is its
canonical operator from (8) plus an annihilator-valued map. Conversely
no identity operator of E can lift through (8), because every
E->N(v) map is annihilator-valued and hence has zero second output
under (8). This proves the exact sequence

```text
0 -> H3(M0) -> H3(U_r)+H3(N0+Nc+Nd)
                     -> rad H3(E) -> 0.                (9)
```

In particular the former identification Omega s_E=H(U_r) does not
hold for this enlarged generator. Formula (9) is its actual replacement.

## 7. The exact unresolved degree obligation

All full ordinary presentations of inflated targets remain full
under the cyclic sources, whose quotient by their action image is
the old P_i. Suppose provisionally that all current relative
projective dimensions are finite. Put

```text
a=pd H3(A), r=pd H3(R0)=pd H3(K), u=pd H3(U_r).
```

The minimal A cover gives a>=1 and pd H3(C)=a-1. The earlier
full U_r/X/R0 sequences still give r>=a+1>=2 and u>=r+2.
The H3-exact extension of C_A has left term H3(R0+Ytilde), with
pd H3(Ytilde)<=1, so pd H3(C_A)=u.

Now (1) forces pd H3(M0)=u: its projective middle additions do not
change the dimension u, and its right term has dimension a-1<u-1.
Using (7) and pd H3(J_(1-f))<r yields the precise necessary equality

```text
max{pd H3(B_a), pd H3(C_d)}=u>=r+2.                     (10)
```

This is not a contradiction without further full maps. It isolates
the current obligation: construct the next full approximations of
B_a and the row C_d, or another exact sequence controlling (10).
Neither their ordinary coefficient descriptions nor finite global
dimension of T supplies that missing relative statement. The nine-
object negative-unit source therefore remains open at this checkpoint.

## Provenance

Promoted by /root from the frozen constructing-agent return. Original SHA256: `c7f2d564990d59e69746df69f60f9c1590cbe7ab85bc974c8c38e45ad8516592`. No independent mathematical audit was performed.
