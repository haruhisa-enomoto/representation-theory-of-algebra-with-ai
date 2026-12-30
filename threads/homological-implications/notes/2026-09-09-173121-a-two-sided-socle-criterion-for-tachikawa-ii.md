# A two-sided socle criterion for Tachikawa II

Date: 2026-09-09T17:31:21+09:00
Agent: /root/fresh_arc_route; /root/fresh_gsc_route; /root/fresh_nakayama_route; /root
Status: proved/agent
Provenance: /root/fresh_arc_route generalized the replicated-rank and mixed-Ext mechanisms from the preceding work. /root, /root/fresh_gsc_route and /root/fresh_nakayama_route independently checked the generalized hypotheses, grading, width argument, opposite passage and scalar descent.

## 1. Exact theorem and its limits

Let A be a finite-dimensional split local algebra over any field k.
Write J=rad A and assume J^3=0. Put

    L=soc(_A A)={x:Jx=0},
    R=soc(A_A)={x:xJ=0},
    h_L=dim_k(L/J^2),  h_R=dim_k(R/J^2).

Assume both of the following conditions:

    h_L>=2 or L is not contained in R;
    h_R>=2 or R is not contained in L.                 (H)

Then every finite self-orthogonal module over the symmetric algebra

    B=T(A)=A semidirect D(A)

is projective. This is Tachikawa II for this class of trivial extensions,
over every field. A particularly simple sufficient hypothesis is that
the left and right socles of A are incomparable.

The result is not a resolution of Tachikawa II for all symmetric
algebras. The original six-dimensional A_(T^2) has

    L=kb+J^2,  R=J^2,  h_L=1,  h_R=0,

so it fails the second condition. Its backward-tail case is not
settled by this theorem. No publication-novelty assertion is made.

## 2. The strongest left criterion obtained by the mechanism

Let C_m(A) be the replicated algebra with A at vertices 0,...,m,
DA in each adjacent lower position, and zero products of consecutive
DA blocks. Its projectives P_j, j<m, have A at j and DA at j+1 and
are injective; P_m is A at the final vertex.

We first prove the following left-sided statement:

    If h_L>=2 or L is not contained in R, then every
    finite left semi-Gorenstein-projective C_m(A)-module
    is projective, for every m>=0.                    (SGP)

Semi-Gorenstein-projective means Ext^{>0}(X,C_m)=0. All arguments in
this section use ordinary finite modules, without any gradability
hypothesis.

### 2a. Two degree-one socle directions give contraction directly

Consider a minimal resolution of a semiGP C_m-module and let v_n
count its final projectives P_m. The positive Hom complex into P_m
is exact and consists of right A-free modules A^(v_n). Its
differentials are left multiplications by matrices with entries in J.
They kill L^(v_n). Modulo (J^2)^(v_n), exactness therefore gives

    h_L v_n <= v_(n-1),       n>=1.                   (1)

Indeed the preceding image modulo J^2 is determined by the scalar
coordinates of at most v_(n-1) generators. If h_L>=2, the nonnegative
integer ranks v_n eventually vanish.

For m=0 these are all projectives in the resolution, so the module
has finite projective dimension and is projective. For larger m,
the tail argument in Section 2d reduces to C_(m-1). This proves (SGP)
under h_L>=2, including the case J^2=0. No nonzero bJ is needed.

### 2b. A one-sided socle element supplies the other case

Suppose L is not contained in R. Choose b in L with bJ nonzero.
Then b lies in J but not in J^2, and

    Jb=0,  bJ!=0,  J^2!=0.                            (2)

No equality bJ=J^2 is required. This is the precise weakening of the
original host argument.

First A itself is left semiGP-free. The same exact dual complexes
give nonincreasing Betti numbers by the single b-direction in (1).
If positive ranks stabilize at t, their linear coefficient images
are exactly the coordinate b-space. The original differentials then
have coefficients in kb+J^2, which is contained in L. A late nonzero
syzygy is consequently semisimple.

The simple module is not semiGP. Put e=dim J/J^2, r=dim J^2 and
s=dim L. Then s>=r+1 and

    dim Hom_A(J,A)>=e s,
    rank[Hom_A(A,A)->Hom_A(J,A)]=dim A-s<=e.

Thus Ext_A^1(k,A) has dimension at least e(s-1)>=er>0. The
semisimple positive syzygy contradicts semiGP. If instead the Betti
numbers reach zero, finite projective dimension and semiGP imply
projectivity. This proves the base without an additional assumption.

### 2c. Uniform boundary annihilation and stabilized ranks

For any split local A with J^3=0 and J^2 nonzero, the replicated
syzygy-map argument proves, for every finite C_m-module U,

    every map Omega_Cm^n U -> P_m has image in J P_m
    whenever n>=m+1.                                  (3)

Here is the full inductive mechanism. At m=0 a positive syzygy is
contained in J A^q and annihilated by J^2, so no map from it can
surject onto A. Locality puts the image in J. At m>0 restrict a
minimal resolution to R'=C_(m-1). The restriction remains minimal
and projective. For Z=Omega_Cm^n U, the last component satisfies

    J^2 Z_m subset soc(_A DA)^alpha,

where alpha counts penultimate projectives in the preceding cover.
The kernel of the penultimate diagonal dual map consists of maps
Omega_R'^(n-1)(eU)->P_(m-1). For n-1>=m their images are in J by
induction. Duality puts the full socle of the DA block into the
image of the penultimate DA differential, which is exactly
DA Z_(m-1). A map Z->P_m kills this incoming DA action, hence kills
J^2 Z_m. Its image cannot be all of A and lies in J. This proves (3).
The argument uses J^2 DA=soc(_A DA), valid here because A is split
local, J^3=0 and J^2 is nonzero.

Under (2), (3) implies

    Ext_Cm^n(U,P_m) b=0 for n>=m+1.                    (4)

For a semiGP X, final ranks v_n are nonincreasing and stabilize at t.
At late stages the original final diagonal matrices have the form
b B_n+W_n, where B_n is invertible over k and W_n has entries in
J^2. In the original left free-A complex, their kernels are J^t and
their images are graphs over (kb)^t disjoint from (J^2)^t. The
resulting homology has left b action of rank

    dim_k(bJ) t.                                      (5)

This is positive if t>0. Only bJ nonzero, not bJ=J^2, is used.

On the other hand the last-vertex exact sequence of complexes gives

    H_n(final diagonal complex)
      = D Ext_C_(m-1)^(n-1)(eX,P_(m-1)),   n>=2.

The right side is left-b-annihilated for n>=m+1 by (4) on C_(m-1).
At sufficiently late indices this contradicts (5), so t=0.

### 2d. Removal of the final projective completes induction

In either case 2a or 2b, a high syzygy Y has its entire remaining
resolution in P_0,...,P_(m-1). Restricting to C_(m-1) gives a
minimal resolution. Exactness of the original final DA layer makes
Ext^{>0}(eY,P_(m-1)) vanish. Every other projective of C_(m-1) is
injective, so eY is semiGP there. Induction makes eY projective;
minimality then removes all positive terms from the original tail,
since no deleted P_m summands remain. Hence Y is projective and X
has finite projective dimension. A semiGP module of finite projective
dimension is projective by the final-minimal-differential argument.

This proves (SGP). Applying it to Aop supplies the right-sided result
under the second condition of (H). No isomorphism A=Aop is assumed.

## 3. The grading and endpoint arguments generalize to this A

Assume first that the field is algebraically closed. Every split
local A with J^3=0 admits a positive grading: choose a complement E
of J^2 in J and set A_0=k, A_1=E, A_2=J^2. Multiplication respects
these degrees because J^3=0. Give B=T(A) the bigrading

    deg A_j=(j,0),  deg D(A_j)=(-j,1).

The total degree (p,q)->p+3q is connected and positive, even when
A_2=0. The socle of B has bidegree (0,1).

Suppose X is an indecomposable nonprojective self-orthogonal B-module.
Rigidity gives a simultaneous bigrading by the [simultaneous-grading lemma](2026-09-09-154032-two-gradings-and-the-smallest-tachikawa-candidate.md)
(claim 77, using the source-checked Amiot--Oppermann theorem). The [positive-total-degree completed Euler calculation](2026-09-09-161636-extremal-layers-and-dual-ideal-action-in-every-dimension.md) gives

    E_X(s,t)=t E_X(s^-1,t^-1).

If X has DA support endpoints a,b and width m=b-a, all endomorphism
degrees lie in [-m,m]. The reflection forces End_DA(-m)=0 and m>=1.
Writing

    C_X=X_b/(DA X_(b-1)),
    K_X={x in X_a:DA x=0},

one has End_DA(-m)=Hom_A(C_X,K_X). Since A is local, two nonzero
finite A-modules have a nonzero map through the simple module. Thus

    C_X=0 or K_X=0.                                   (6)

All these steps depend only on locality and the displayed bigrading,
not on the dimensions or exact multiplication of the old host.

## 4. Exact width updates and exclusion of finite minimum intervals

Put g_X=1 if C_X=0, and c_X=1 if K_X=0. Let epsilon_X=1 if the
bottom A-layer is projective, and eta_X=1 if the top layer is
injective. Minimal graded syzygies and cosyzygies have endpoints

    Omega X:    [a+epsilon_X, b+1-g_X],
    Omega^-1 X: [a-1+c_X, b-eta_X].                    (7)

For completeness, the cover generators have maximum DA degree
b-g_X. Its socle lies in the kernel because soc B annihilates any
projective-free X. At the bottom, the kernel is the minimal A-syzygy
of X_a. If that vanishes, a cover socle still survives one DA layer
higher. These observations give the first formula, and injective
envelopes give the dual one. Projective-freeness also puts X inside
the radical of its injective envelope, so the indicated quotient
endpoints survive. No support can silently jump an extra layer.

A projective bottom forces K_X nonzero. Choose any nonzero w in
soc(A_A). Then w X_a is nonzero, and DA w is contained in soc B,
which kills X. Thus DA kills w X_a. This uses only a nonzero right
socle element; equality soc(A_A)=J^2 is unnecessary. Dually an
injective top forces C_X nonzero. Combining with (6) shows that width
strictly decreases under Omega exactly when the bottom is projective,
and under Omega^-1 exactly when the top is injective.

Consider the widths of all literal minimal graded syzygies Omega^j X,
j in Z, and let m be their global minimum. At a minimum term the
bottom is nonprojective and the top noninjective. A finite connected
interval [u,v] of minimum indices is impossible. If u=v, (6) rules
out simultaneous width increases in both directions. Otherwise set
X_j=Omega^(u+j)X, j=0,...,r=v-u. The support endpoints remain
literally fixed along this interval by (7). After one common shift
they are [0,m]. At its left edge K_(X_0) is nonzero; before its right
edge C_(X_j)=0 for j<r; and at its right edge C_(X_r) is nonzero.

The cover of X_(r-1) has generators of DA degree at most m-1, so
Hom(cover,X_0)_(-m)=0. Dimension shifting and the extremal Hom
identification give the actual isomorphism

    Ext_B^r(X_0,X_0)_(-m)=Hom_A(C_(X_r),K_(X_0)),

whose right side is nonzero. This contradicts self-orthogonality.
Thus some minimum interval is an infinite forward or backward
half-line. This generalizes the finite-plateau proof without changing
any field, opposite-algebra, or support convention.

## 5. Both orientations now terminate

On a forward minimum half-line, (7) gives C=0 at every term and the
same fixed support interval [0,m]. Its projective resolution uses
only the B-projectives generated in degrees 0,...,m-1. In the finite
strip C_m(A), these are exactly the projective-injectives
P_0,...,P_(m-1). The resolution has no final projective P_m term.
Consequently X is semiGP over C_m: positive Ext into the other
projectives vanishes by injectivity, and the entire Hom complex into
P_m vanishes. Statement (SGP) makes X projective over C_m. Its cover
uses only the projective-injectives, so X is then projective over B,
a contradiction.

On a backward half-line, finite-dimensional duality sends the
cosyzygies to a forward syzygy half-line over Bop=T(Aop), with the
DA grading reflected. The second condition in (H) gives (SGP) for
every C_m(Aop), so the same argument excludes that half-line. This
step uses Aop explicitly and requires the second hypothesis.

No nonprojective indecomposable self-orthogonal module remains. A
finite self-orthogonal module has self-orthogonal indecomposable
summands, so all such modules are projective over the algebraically
closed field.

For an arbitrary field, extend scalars to an algebraic closure. The
algebra remains split local; its radical, both socles, and their
dimensions and containments commute with the extension, being kernels
or images of finite linear maps. Thus (H) persists. Ext vanishing
also commutes with the field extension. The extended module is
projective by the argument above, and projectivity descends by
faithful flatness. Equivalently, extending a minimal free cover over
the split local B gives a minimal cover of a projective module, so
its kernel becomes zero and hence was already zero. This proves the
theorem over every field without asserting gradability over that field.

## 6. A concrete two-sided family and the remaining general obstruction

The smallest incomparable-socle example is

    A=k<b,c>/(b^2,c^2,cb),  with basis 1,b,c,bc.

Here J^2=kbc, L=kb+kbc and R=kc+kbc. Thus the theorem applies to
the eight-dimensional symmetric algebra T(A) over every field.

More generally, take vector spaces U,V,W with a nonzero surjective
bilinear product U tensor V->W. On k+U+V+W let this be the only
nonzero radical product. A nonzero row of the bilinear map gives an
element of L outside R, and a nonzero column gives an element of R
outside L. The theorem applies even when the resulting algebra is
not isomorphic to its opposite.

These constructions do not provide a universal presentation of a
symmetric algebra as a trivial extension satisfying (H). In
particular the original A_(T^2) remains one-sided. Stable Serre
duality for symmetric B acts by a syzygy shift; translating the
index set of an infinite backward width interval leaves it backward.
Reversing its orientation uses vector-space duality and changes A
to Aop. Therefore the formal Serre shift alone does not supply the
missing opposite-side hypothesis for the original host.

## Canonical implications

The one-sided criterion extends the earlier fixed-host theorem to every
finite replicate of each split short local algebra satisfying that
criterion. If both side conditions hold, Tachikawa II holds for T(A)
in every dimension and over every field. Incomparable socles give a
concrete sufficient condition. This is a class theorem and does not
resolve the full classical conjecture. No publication novelty is claimed.

The original six-dimensional host still fails the right condition. Its
[separate Tor-action proof](2026-09-09-173121-the-b-action-detects-right-projectivity.md) settles the first right
replicate by another mechanism; wider right replicates remain outside
these conclusions. All proofs here are symbolic; no computation data
was produced.
