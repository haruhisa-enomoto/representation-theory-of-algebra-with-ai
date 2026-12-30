# Controlled Tachikawa coefficients and projective-free bounds

Date: 2026-10-14T11:37:57+09:00
Agent: assistant (pi)
Status: proved/agent; not independently audited or owner-checked.
Scope: an actual finite bimodule construction over F₂(q), its retained
branch maps, and bounds on its projective-free part. No finite regular
side or GSC counterexample is obtained.

## 1. The coefficient to be constructed

Use the existing source over k=F₂(q): C is the ten-dimensional signed
seed, T_0=C⋉DC, E=T_0⊗T_0, B=C⊗C, and X_0=s⊗s. The two twists are
H_1=q and H_2=q². We retain the characteristic-two construction and
provenance of the [symmetric Tachikawa source](../../auslander-reiten-counterexample/notes/2026-10-09-081633-symmetric-tachikawa-over-infinite-order-fields.md).
In particular its nonzero evaluated twist maps and triangular/symmetric
transfer are inherited agent proofs, not independently audited here.

Order the E-vertices by (e,e),(e,f),(f,e),(f,f), writing p for the last.
The Cartan matrix and its normalization are

    T=16K,       K=[[4,2,2,1], [2,2,1,1],
                   [2,1,2,1], [1,1,1,1]].

We construct a finite E-bimodule F_* with actual branch maps such that

    dimmat F_*=6T+T H_* T,

    H_*=[[1,1,1,0], [1,0,0,2],
         [1,0,0,2], [0,2,2,-2]].                    (1)

All maps below are bimodule maps. F_* is projective separately on its
left and right E-sides, but is not asserted projective-free over E^e.
This is not a declaration that an arbitrary integer correction matrix
is realizable: (1) will follow from a specific finite construction.

## 2. The top two homology degrees of the actual induction complex

We need the actual bimodule induction complex

    I=E⊗_B^L E.

For one factor, T_0=C⊕DC as a C-bimodule. In positive degrees
Tor_i^C(T_0,T_0)=Tor_i^C(DC,DC). We verify the portion needed here directly
from the seed, rather than extrapolating the finite-field pilot.

For RIGHT C-modules write P_e=eC and P_f=fC. The signed corner bases are

    eCe=<e,x,y,z>, eCf=<u,v>, fCe=<t,j>, fCf=<f,n>.

Among the products used below are

    xy=qz, yx=z, xu=yu=v, tx=j, ty=q²j,
    ut=y+qx, vt=qz, uj=z, tu=(1+q)n, un=v.

The socle of P_e is the e-simple kz, and dim P_e=dim D(Ce)=6, so
P_e≅D(Ce). The other right injective has the actual resolution

    0→P_f --u--> P_e --(x-y)--> P_e→D(Cf)→0.        (2)

Here the first two maps are left multiplication. The first is injective:
its image has basis u,y+qx,z,v. The next has image <x-y,z> and this
four-dimensional kernel. The last map sends the generator e to the
functional v* in D(Cf); its images span that four-dimensional injective.
Thus all identifications in (2) can be made as actual module maps.

Applying Hom_C(-,C), the nontrivial part of the dual complex is

    Ce --right (x-y)--> Ce --right u--> Cf.

The first image and the second kernel are both <x-y,z,j>. The last
image is <u,v,n>. The coefficients 1+q and 1-q² are nonzero in F₂(q).
Consequently

    Ext_C^1(DC,C)=0,       Ext_C^2(DC,C)=k_(f,f),
    Ext_C^i(DC,C)=0 for i>2.                         (3)

The last nonzero space is a bimodule simple: its target-side vertex is f
by the displayed cokernel, and its source-side vertex is f because only
the D(Cf)-summand contributes. Both radicals act as zero.

Both one-sided projective dimensions of DC are at most two. For the other
side, C(q)^op is the same signed seed with parameter q^(-1), using

    x'=x, y'=q^(-2)y, u'=q^(-1)t, t'=q^(-1)u,
    z'=q^(-1)z, v'=q^(-1)j, j'=q^(-1)v, n'=q^(-1)n.

Its multiplication table gives (2) on the opposite side. No GSC
implication is used to pass from one side to the other.

Duality identifies Tor_i^C(DC,DC) with the dual of (3). The extra dual
ideal of T_0 annihilates positive Tor, because those groups come from the
DC--DC summand and (DC)²=0. Hence the degree-two homology is the actual
T_0-bimodule simple at (f,f), and degree one vanishes.

Tensor the TWO ACTUAL factor complexes over k, with their tensor
differential. Künneth gives

    H_i(I)=0 for i>4,       H_3(I)=0,
    H_4(I)=L_(p,p),                                     (4)

where L_(p,p) is the E-bimodule simple at (p,p). This uses tensor product
of derived complexes, not tensor product of separate stable module
representatives. The latter shortcut remains invalid as explained in
the [previous note](2026-10-14-094056-minimal-coefficient-kernels-and-full-envelope-flag-mutation.md).

## 3. Three controlled cosyzygies

Choose a projective B-bimodule resolution P_•→B whose first two terms are
the standard vertex and arrow presentation. Induce it to E-bimodules:

    K_i=E⊗_B P_i⊗_B E,       d_i:K_i→K_(i-1).

Every K_i is E^e-projective. The first two projective-multiplicity
matrices are

    Q_0=I_4,
    Q_1=A⊗I_2+I_2⊗A,
    A=[[1,1],[1,0]].                                  (5)

For an arrow a:v→w, the first differential sends its generator to
 a⊗e_w-e_v⊗a. Higher terms may be obtained by finitely many ordinary
projective covers, with their actual differentials retained.

Put N_0=im d_5⊂K_4. Because (4) vanishes above degree four, this is the
fifth-cokernel representative of I, so its stable image is I[-5]. It is
projective separately on both E-sides: the restrictions of E to B have
projective dimension at most four, so the induced complex on either
side is homotopy equivalent to a bounded projective complex of that
length and this high cycle splits on that side.

Set N_1=K_4/N_0. The induced map δ:N_1→K_3 has kernel H_4(I)=L_(p,p).
Let

    0→L_(p,p) --j--> I^0 --v--> I^1

begin its actual injective resolution over symmetric E^e. Extend j to
an E-bimodule map a:N_1→I^0. Then

    (δ,a):N_1→K_3⊕I^0                              (6)

is injective. Write N_2 for its cokernel.

The map va vanishes on ker δ, so it gives a map im δ→I^1. Extend that map
to b:K_3→I^1. The actual matrix differential

    D:K_3⊕I^0→K_2⊕I^1,
    D(x,y)=(d_3 x, b x-v y)                         (7)

kills (6). Its kernel is exactly the image of (6): if D(x,y)=0, then
H_3(I)=0 gives x=δz. Next v(y-a(z))=0, so y-a(z) lies in jL_(p,p).
Adding the corresponding element of ker δ to z gives the required
preimage. Thus (7) induces an injection N_2→K_2⊕I^1. Let N_3 be its
cokernel.

All extensions in this paragraph take place over E^e and exist because
the targets are injective. They retain both E-actions. The three actual
short exact sequences give

    [N_3]=-[K_3]-[I^0]+[K_4]-[N_0]+[K_2]+[I^1].     (8)

### The two small injective terms

The two-sided socle of C is kz at (e,e), so T_0 has only one additional
quiver arrow, a loop at e. In particular its f-vertex has no loop, and
has exactly one arrow to and from e. It follows that I^0 has projective
multiplicity E_(p,p), and I^1 has multiplicity matrix

    W_p=E_(1,p)+E_(2,p)+E_(p,1)+E_(p,2).             (9)

Indices 1,2 here mean (e,f),(f,e), not one-based indexing. This follows
from the first extensions of the simple at (p,p) in E^e. Symmetry makes
the corresponding injectives and projectives have the same types.

No minimality of (6) or (7) is asserted or needed. Possible projective
summands of N_3 are retained.

## 4. The last cosyzygy and the actual coefficient

Embed N_3 in a finite free E-bimodule Q; this is possible since E^e is
symmetric. Put Y=coker(N_3→Q). Thus Y represents I[-1]. All successive
modules are projective on each E-side: the embeddings split on each
side over symmetric E, though not generally over E^e.

Transport the two specified stable maps U_(H_i)→I[-1] to actual maps
 g_i:U_(H_i)→Y. Projective bimodule factorizations evaluate on X_0 through
E-projectives, so the nonzero evaluated classes and comparison data are
preserved. Retain these maps and form the actual surjection

    h=(g_1,g_2,π):U_(H_1)⊕U_(H_2)⊕Q→Y,
    F_*=ker h,                                      (10)

where π:Q→Y is the quotient just constructed. The two branch maps of F_*
are its coordinate maps to U_(H_1), U_(H_2). The separate projectivity of
Y makes F_* projective on each E-side.

For the graph map, choose nonzero scalars λ_1,λ_2 so that the evaluated
combination λ_1(g_1⊗X_0)+λ_2(g_2⊗X_0) is zero in the one-dimensional
stable degree-zero comparison space. Retain a factorization of that
combination through a finite E-projective V. Lift V→Y⊗_E X_0 along the
actual surjection Q⊗_E X_0→Y⊗_E X_0. Subtracting this lift gives an actual
map v_0:X_0→F_*⊗_E X_0 with branch components λ_1 id and λ_2 id.
The inherited graph (v_0,j_0), where j_0 is the chosen cosyzygy embedding
of X_0, and the triangular/symmetric transfer now use these actual maps.
Λ, S and N must be rebuilt, rather than changing a numerical class in
an already constructed algebra.

The source Euler identity is [I]=4T in dimension-matrix notation.
From the induced resolution through degree four,

    dimmat N_0=K_0-K_1+K_2-K_3+K_4-4T,

where K_i on the right denotes its dimension matrix. Equation (8) gives

    dimmat N_3=4T-K_0+K_1-I^0+I^1.

Finally (10) and the definition of Y give

    dimmat F_*=2T+dimmat N_3
                 =6T+T(-Q_0+Q_1-E_(p,p)+W_p)T.

Using (5) and (9), the parenthesized matrix is exactly H_* in (1).
This proves the claimed realization. Its dimensions are

    dim E=400,    dim F_*=119392,
    dim([[E,0],[F_*,E]]⋉D[[E,0],[F_*,E]])=240384.

These are dimensions of the symmetric SOURCE, not a successful GSC
algebra.

For every entrywise nonnegative integer matrix Z, adjoin the actual
projective bimodule

    P_Z=⊕_(i,j)(E e_i⊗e_j E)^(Z_ij)

to F_*, with zero extra branch maps. Equivalently adjoin P_Z to the
projective term in (10), mapping it to zero in Y. This realizes

    H=H_*+Z.                                        (11)

The comparison data change only through a projective factorization.
The inherited stable comparisons remain valid. Thus (11) is a genuine
cone of realizable coefficients, not a search over arbitrary matrices.

The matrix H_* is not positive semidefinite: (H_*)_(p,p)=-2. Moreover,
for ν=T^(-1)p,

    ν^t(D-2T)ν=4ν_p+(H_*)_(p,p)=-1.

Here D=6T+T H_*T, and the inequality concerns ordinary real matrices.
This coefficient escapes the positive-class obstruction of claim104.
Escaping it is not a finite projective-dimension certificate.

## 5. Bounds on the original projective-free coefficient

The transported g_i can be chosen to be the SAME stable maps as for the
older all-free model. Thus (10) has the same stable fiber as that kernel.
By Krull--Schmidt its projective-free part is the F_min of the preceding
checkpoint. For some nonnegative integer projective-multiplicity matrix P,

    F_*=F_min⊕P_P,       H_min=H_*-P.                (12)

This does not assert that P is diagonal, or that it is determined solely
by the two maps on tops. The controlled intermediate N_3 can have
projective summands as well.

Separate projectivity of F_min makes both matrices

    6I+16K(H_*-P),       6I+16(H_*-P)K

entrywise nonnegative. Since 6<16 and all matrix entries are integers,

    KP≤KH_*,       PK≤H_*K                          (13)

entrywise. In particular, because the last row and column of K are all
ones, each row and column of P has sum at most the corresponding entry
of (3,3,3,2). The important consequences are

    0≤P_(p,p)≤2,
    P_(p,p)=2 ==> every other entry in row/column p is zero.  (14)

Thus (H_min)_(p,p)≤-2. The projective-free coefficient cannot lie in the
positive symmetric class. The following note uses the sharper bounds
(14) to close its proposed finite-gap route; merely escaping positivity
was not sufficient.

## 6. Flag/unitizer identification needs no generation assumption

Let S be any finite-dimensional symmetric algebra, 0≠M a finite right
S-module embedded in a finite projective P, and R=End_S(P). The symmetric
trace gives a perfect pairing

    Hom_S(M,P) × Hom_S(P,M) → k,
    (a,g) ↦ tr_P(ag).

If an endomorphism b of P satisfies b i g=0 for every g:P→M, this pairing
implies b i=0. The converse is immediate. Hence

    Ann_left,R(Hom_S(P,M))={b∈R : b i=0}.             (15)

In particular every flag F(S,M,e), with P=eS⊕I_S(M), is the unitizer in
(15), with its actual multiplication and right ideal. P need not generate
M. The earlier progenerator and generation hypotheses were sufficient,
not necessary. This strengthens the applicability of claim99 without
changing its finite-projective-dimension hypotheses.

## Canonical implications

There is now an explicit action-preserving coefficient with class H_*,
and the entire cone (11) is realizable by finite constructions. The
projective-free coefficient is outside the positive regime and satisfies
the stronger bounds (12)--(14); its full class has not been identified.

The auxiliary finite-field module calculations and integer-matrix scans
remain scratch diagnostics. They are not used as evidence for the
arguments in this note. No finite regular side is established.
