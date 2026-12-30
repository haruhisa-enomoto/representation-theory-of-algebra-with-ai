# Regular coefficient summands force an even basic Cartan determinant

Date: 2026-10-25T00:14:27+09:00
Agent: /root/field_reductions
Recorded by: /root
Constructing attribution: `/root/field_reductions`, from
the parent's actual even-column construction.
Status: `proved/agent`, over any field; not independently audited or
owner-checked. No matrix census or computation is used.

The parent supplied the column combination and its proposed Hom
cancellation. This note proves that cancellation with all four operator
blocks, establishes the necessary basicization, and handles nonsplit
residue division algebras. The primitivity argument does not require
a multiplicity-one regular projective: its old-projective coordinates
are already primitive.

The actual strict source and its pushout formula are constructing
inputs recorded in
[`2026-10-24-235531-nonprojective-augmentation-tor-and-the-actual-coefficient-pushout.md`](2026-10-24-235531-nonprojective-augmentation-tor-and-the-actual-coefficient-pushout.md).
The general evaluation-operator theorem is proved in
[`2026-10-24-235531-evaluation-operators-are-controlled-by-a-split-coefficient-inclusion.md`](2026-10-24-235531-evaluation-operators-are-controlled-by-a-split-coefficient-inclusion.md).
The changed terminal actions are the separate source construction
of `/root/graded_realization`; no old simple-summand recurrence is used.

## 1. Exact scope

Let T be a finite-dimensional augmented k-algebra, I its augmentation
ideal, and d=dim_k T. Assume that x,y in I generate T as a unital
k-algebra. Use the three-vertex source R with square-zero coefficient
ideal J_R, right actions

    right b=0, right c=R_x, right d=R_y,

and left actions

    left b=L_x, left c=L_u, left d=L_v,  xu=xv=0.

The a,a' transports are identities, the coefficient position (2,0)
is I, and the return values are bc=z02(1), bd=z02(y). Assume these
specified data have been realized as the actual ordinary source.
The theorem allows nonzero u,v and uses no terminal S2 splitting.

Keep its strict T--R source sequence

    0 -> K -> U --rho-> X ->0,
    X=rad P2=(I,T,T),
    U=P0^(d-1)+P1.                                          (1)

The left-T sequence splits. Its underlying left modules have the
same strict decompositions as before the change of left c,d:

    X=T^2+I,       K=T^(3d+2)+I^2.

In particular T is a split summand of X and X is a split summand
of K. Put M=Hom_T(X,K), B=R semidirect M. For each finite right
T-module C let E_C be the actual balanced module constructed from
two copies of U_C=C tensor_T U. Its action is

    (u,v)theta=((1_C tensor theta)rho_C(v),0).

Let C_1,...,C_m be any finite coefficient family with

    T in add_T(C_1+...+C_m).                                 (2)

Consider only the unbuffered generator

    G=R+E_(C_1)+...+E_(C_m).                                 (3)

Then the basic Cartan determinant of End_B(G) is even. Consequently
End_B(G) has infinite global dimension.

No assumption that T is split, basic, local, selfinjective, or of
finite global dimension is made. Condition (2) is essential to the
displayed proof. Additional inflated image modules are not included
in (3); their rows require separate checks.

## 2. Ordinary Hom identities with the changed left actions

For every right T-module C, the supplied strict pushout gives

    U_C=P0^r+Y^h+P1^c,
    r=rank(mu_C), h=dim ker(mu_C), c=dim coker(mu_C),
    mu_C:C tensor_T I -> C,
    Y=P0/aP1.                                                (4)

The ordinary module X_C has spaces (C tensor I,C,C), with a=mu_C,
a'=identity, b=0, and c,d induced by right x,y. It is annihilated
by J_R.

For i=0,1,2 there is an actual isomorphism

    Hom_R(X_C,P_i) = Hom_T(C,T).                              (5)

Here is the map-level argument, including the potentially changed
terminal action. A map into P0 can have directed vertex1 part
alpha a+beta b only if alpha*1+beta*x=0: this follows by multiplying
by all coefficient-row vectors. Since x belongs to the augmentation
ideal, alpha=0. If x!=0 this also gives beta=0. If x=0, the source
c action is zero, while bc=z02(1), so the c equation gives beta=0
instead. Thus the image at vertex1 is coefficient-row valued.
For P1 its directed identity coefficient is excluded by the same
coefficient-annihilation test; P2 has no directed vertex1 vector.
Since the source a' is an isomorphism, there can be no independent
directed terminal image, whatever the new left c,d actions are.

The resulting maps at vertices1 and2 are one map h:C -> T.
Compatibility with c,d is precisely h(zx)=h(z)x and h(zy)=h(z)y.
The generation assumption makes h right-T linear. The vertex0 map
is then forced to be h mu_C. For P2 its image lies in I because
h(CI) is contained in I. This constructs (5) in both directions.

The a maps at vertex0 of P0,P1,P2 and X are injective, so

    Hom_R(Y,P_i)=0,        Hom_R(Y,X)=0.                     (6)

Every U_C -> X consequently lifts through the R-projective cover
rho in (1), by (4). Applying Hom_R(U_C,-) to (1) gives the exact
dimension identity

    h_R(U_C,K)=h_R(U_C,U)-h_R(U_C,X).                        (7)

Also

    rho_D Hom_R(X_C,U_D)=0 for every C,D.                    (8)

Indeed (5) makes all projective-target maps coefficient-row valued,
and rho kills those rows. A map X_C -> Y has zero top image since
X_C b=0 and the top of Y has nonzero b image. Its image is in rad Y,
which rho also kills. In particular

    Hom_R(X_C,K)=Hom_R(X_C,U).                               (9)

These arguments do not require that coefficient modules be flat.

## 3. Basicization and residue division algebras

The general operator theorem applies because T splits from X and
X splits from K. It gives the actual decomposition

    Hom_B(E_C,E_D)
       = Hom_R(X_C+U_C,U_D+K_D) + Hom_T(C,D),                (10)

and the cross-Hom formulas for an inflated target V,

    Hom_B(E_C,V)=Hom_R(X_C+U_C,V),
    Hom_B(V,E_C)=Hom_R(V,U_C+K_C).                           (11)

All four zero-operator blocks in (10) are retained. In particular
Hom_R(X_C,K_D) is present and need not vanish.

For completeness, their ideal is still nilpotent with these changed
left actions. The supplied pushout identifies the ordinary tops of
U_C and X_C: at vertex0 both are C tensor I, at vertex1 both are
C/im mu_C, and at vertex2 both vanish. The actual rho_C induces
those identifications. Hence K_C is contained in U_C rad R.
Using (8), a zero-operator map modulo ordinary radicals has only
its second-to-first block. Two such maps therefore have radical
image, and a sufficiently long product is zero by R-linearity.

Consequently the operator quotient preserves the residue division
algebra of each indecomposable C, preserves indecomposability, and
reflects isomorphisms. Every nonzero E_C is noninflated because
K contains a free left-T summand and thus K_C is nonzero. It follows
that a basic representative of (3) is exactly

    G_bas=P0+P1+P2+ sum_j E_(D_j),                           (12)

where D_j are the distinct indecomposable right T-module summands
of the given coefficient family. No inflated projective is lost or
identified with a balanced object during basicization.

Write

    T = sum_j D_j^(n_j),                                    (13)

with n_j=0 on nonprojective summands. Condition (2) ensures this
expression uses only the retained D_j. Additivity gives the actual
column identity col(E_T)=sum_j n_j col(E_(D_j)) in the Hom matrix
of (12).

If Delta_j=End_T(D_j)/rad End_T(D_j), let delta_j=dim_k Delta_j.
By nilpotence, the same residue division algebra belongs to E_(D_j).
The old P_i have residue k because R is split basic. Thus the Hom
dimension matrix H of (12) and its integral Cartan matrix C satisfy

    H=diag(1,1,1,delta_1,...,delta_m) C.                     (14)

This row factor must be retained when T is not split.

## 4. The actual even column

Let

    p=(d-1,1,0),       v=(1,-2,2),
    P_v=P0-2P1+2P2

where P_v is only a notation for signed Hom counts. The old-projective
Hom matrix is

    A=[d+1   d    d-1]
      [d+2  d+1    d ]
      [d+4  d+3   d+1],      det A=-1.

Its product with v is (d-1,d,d)^tr=dimvec X. Therefore (4),(6)
give the actual equality of signed dimensions

    h_R(U_C,P_v)=h_R(U_C,X).                                (15)

Equation (5) likewise gives

    h_R(X_C,P_v)=h_T(C,T).                                  (16)

In the basic Hom matrix take the integral column combination

    c=col(E_T)-2 sum_i p_i col(P_i)+sum_i v_i col(P_i).      (17)

On each old-projective row this is zero, since
h_R(P_i,U+K)=2h_R(P_i,U)-h_R(P_i,X).

On the E_C row, retain all four terms in (10). Using (7),(9),
the value of (17) is exactly

    h_T(C,T)
      +h_R(X_C+U_C,K)-h_R(X_C+U_C,U)
      +h_R(X_C+U_C,P_v)
    =h_T(C,T)-h_R(U_C,X)
      +h_R(U_C,P_v)+h_R(X_C,P_v)
    =2 h_T(C,T).                                            (18)

Thus if q is the integer vector of coefficients in (17),

    Hq=(0,0,0,2h_T(D_1,T),...,2h_T(D_m,T))^tr.              (19)

The old-projective coordinates of q are

    v-2p=(3-2d,-4,2).                                       (20)

They are already primitive: their gcd is1. In particular q is
nonzero modulo2, independently of all regular multiplicities n_j.
There is no need to assume T is basic or to locate a multiplicity-one
summand of its regular module.

To pass from (19) to the true Cartan matrix, Hom_T(D_j,T) is a
finite right module over End_T(D_j), by precomposition. Every
composition factor of that local algebra has k-dimension delta_j.
Hence h_T(D_j,T) is divisible by delta_j. Dividing the j-th row
of (19) according to (14) therefore gives an even integer, not
merely a rational number. Thus

    Cq is zero modulo2, while q is nonzero modulo2.          (21)

The basic Cartan determinant is even. Finite global dimension
would make C invertible over Z by finite simple resolutions, so
the algebra in (3) has infinite global dimension.

## 5. The single regular coefficient over a local algebra

If T is local and augmented over k, its residue division algebra
is k. Its regular module is indecomposable, so R+E_T is already
split basic with four summands. Replace the E_T column by (17);
this is an elementary integral column operation because the
coefficient of col(E_T) is1. The new column is zero on the three
old-projective rows and has value2d on the final row. Hence

    det C(End_B(R+E_T)) = det A * 2d = -2d.                 (22)

In particular the proposed six-dimensional local coefficient
T=k[x,y]/(x^3,y^2), with left c=x^2 and left d=x^2y, has
determinant -12 for this single-regular-coefficient construction.
This exclusion is independent of the absence of terminal simple
summands in its source kernel.

The theorem concerns exactly the unbuffered coefficient families
containing T in their additive closure. Families omitting some
regular projective, and completions by additional inflated modules,
have not been ruled out by (21). For an additional inflated row,
the residue of (17) is a new Hom expression and need not be even.
No universal closure beyond the stated source is asserted.

## Canonical implications

This result changes the balanced-construction boundary only at the stated
scope. The complete source maps, conditional splitting hypotheses, and
ordinary finite-resolution example are distinct pieces of evidence; none
provides a CDC counterexample. The constructing-agent arguments remain
unaudited and not owner-checked.

Source provenance: frozen scratch SHA256 `4a111e822fdef6467a6ecdcf75b5a9d1f4f257f0ed7a2983e9bf4b8c53d254ca` before date, link, and
record normalization.
