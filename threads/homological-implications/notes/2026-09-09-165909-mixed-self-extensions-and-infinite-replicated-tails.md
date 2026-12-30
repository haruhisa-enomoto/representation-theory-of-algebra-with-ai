# Mixed self-extensions and infinite replicated tails

Date: 2026-09-09T16:59:09+09:00
Agent: /root; /root/fresh_gsc_route
Status: proved/agent
Provenance: The mixed Ext proof is due to /root/fresh_gsc_route; /root and that agent independently obtained the induction reduction. /root/fresh_arc_route audited the mixed strand and the strip identification; /root checked the synthesis.

## Part I: the mixed self-extension

### Setting

Let A and B=T(A) have the presentation and bigrading in the canonical
note [the endpoint note](2026-09-09-161636-extremal-layers-and-dual-ideal-action-in-every-dimension.md).
Thus A is local, and B has DA degrees zero and one. Work with finite
left modules. We retain the internal A grading but suppress its index
when writing the direct sum of all homogeneous maps of a given DA degree.

For a module Z supported in DA degrees 0 through m, m>=1, with both
endpoints nonzero, write

    C_Z = Z_m / (DA Z_(m-1)),
    K_Z = {z in Z_0 : DA z=0}.

The bigraded Euler symmetry E_X(s,t)=t E_X(s^(-1),t^(-1))
forces a nonzero endomorphism of DA degree one, since the identity has
degree zero. Thus every self-orthogonal module considered below has DA
width at least one. This is the two-grading form of the Euler argument
in the endpoint note.

All syzygies are the literal minimal graded syzygies. No independently
chosen shifts are inserted between successive terms.

### 1. The mixed endpoint map

For two such modules Y and X, having the same support endpoints [0,m],
there is a natural identification

    Hom_B(Y,X)_(DA degree -m) = Hom_A(C_Y,K_X).          (1)

Indeed, the only possible component of a map of DA degree -m is
Y_m -> X_0. A-linearity is required. Compatibility with the DA action
on Y_(m-1) requires that the map kill DA Y_(m-1), and compatibility
on Y_m requires that its image be killed by DA. These are precisely
the factorization through C_Y and the image condition in K_X.
All other compatibility equations are zero. The identification is
also valid in each internal A degree.

Because A is local, if C_Y and K_X are both nonzero, their Hom space
is nonzero: compose a quotient of C_Y onto the unique simple module
with an inclusion of that simple module into soc_A K_X. At least one
internal homogeneous component of this map is nonzero.

### 2. The projective boundary vanishes

Let X_j=Omega_B^j X_0 for j=0,...,r, where r>=1. Assume all these
modules have support endpoints [0,m], and assume

    C_(X_j)=0 for j=0,...,r-1.                         (2)

Let P_(r-1) be the minimal graded projective cover of X_(r-1).
Condition (2), just at j=r-1, says all its free generators have DA
degree at most m-1. Therefore

    Hom_B(P_(r-1),X_0)_(DA degree -m)=0:                (3)

a generator in degree j<=m-1 would have to map to degree j-m<0.

Apply Hom_B(-,X_0) to

    0 -> X_r -> P_(r-1) -> X_(r-1) -> 0.

The usual exact sequence, followed by dimension shifting, gives

    Ext_B^r(X_0,X_0)
      = coker[Hom_B(P_(r-1),X_0) -> Hom_B(X_r,X_0)].

Taking the DA-degree -m component and using (1) and (3) proves

    Ext_B^r(X_0,X_0)_(DA degree -m)
        = Hom_A(C_(X_r),K_(X_0)).                      (4)

All equalities between Ext and a cokernel or Hom space mean the
natural isomorphisms. Formula (4) is exact, including each internal
degree. It does not use an Euler characteristic or merely compare
dimensions. For r=1 it is an explicit non-split self-extension; for
r>1 it is the corresponding Yoneda class obtained by pushout at the
last kernel and splicing with the preceding projective sequence.

Since B is self-injective, (3) also checks stable nonvanishing directly.
Any map X_r -> X_0 factoring through a projective Q extends from X_r
to P_(r-1), because Q is injective. The zero Hom component in (3)
therefore prevents every such factorization.

Consequently, if both K_(X_0) and C_(X_r) are nonzero, (4) gives

    Ext_B^r(X_0,X_0) != 0.                             (5)

This is the missing interaction between the two different endpoint
defects. The separate positive groups Ext_A^i((X_j)_0,(X_j)_m)
do not detect it.

### 3. Every finite minimum plateau is impossible

Now suppose X is projective-free and self-orthogonal. Let
w_j=width_DA(Omega_B^j X) for every integer j, using minimal graded
syzygies and cosyzygies. The earlier exact support lemma gives

    width(Omega Z)<width(Z) iff the bottom A-layer is projective,
    width(Omega^-1 Z)<width(Z) iff the top A-layer is injective,

and every adjacent difference belongs to {-1,0,1}. Write
g_Z=1 if C_Z=0 and c_Z=1 if K_Z=0. At a term of globally minimum
width neither endpoint can be projective or injective. At such a
term of width m, the update formulas simplify to

    width(Omega Z)=m+1-g_Z,
    width(Omega^-1 Z)=m+1-c_Z.                         (6)

Suppose a finite component of the set of minimum-width indices is
[u,v], so w_u=...=w_v=m and w_(u-1)=w_(v+1)=m+1.
If u=v, the endpoint alternative already forbids this strict local
minimum. Otherwise put r=v-u>=1 and X_j=Omega_B^(u+j)X.

The left boundary in (6) gives K_(X_0) nonzero. All forward steps
within the plateau give C_(X_j)=0 for j<r. The right boundary gives
C_(X_r) nonzero. Along the plateau the bottom A-layer is nonprojective,
so the exact support formulas show that both support endpoints remain
literally fixed at every step. A single common grading shift makes
these endpoints [0,m]. All hypotheses of (4) now hold, and (5)
contradicts self-orthogonality.

Thus the minimum-width indices have no finite connected component.
In particular, they contain an infinite half-line. After replacing X
by a syzygy translate, at least one of the following holds:

    width(Omega^j X)=m for every j>=0;
    width(Omega^-j X)=m for every j>=0.

The argument does not show that there is only one component of the
minimum set: two infinite rays separated by a higher-width region
are not excluded here. Nor does it bound dimensions or Betti numbers
on an infinite constant-width tail.

In the forward-tail case, every term is top-generated, and every
term after the first is also bottom-cogenerated, by the automatic
bottom-adjoint update for a syzygy that keeps its bottom degree.
The dual statement holds on a backward tail. Thus an eventual
sequence of modules satisfying both endpoint conditions is the
remaining configuration for this method.

### 4. Exact scope of the advance

The former two-term plateau was compatible with the separate endpoint
alternatives and width formulas. It is incompatible with the full
self-Ext vanishing, because (4) supplies a nonzero mixed class that
cannot factor through a projective. The same argument treats every
finite plateau length at once and uses no dimension census.

This proves a new necessary condition on any nonprojective
self-orthogonal module on the host: a syzygy or cosyzygy tail has
constant global minimum DA width. This argument alone does not make that width
decrease, prove projectivity, or resolve Tachikawa II. No existence
of a self-orthogonal module with such a tail is asserted.

## Part II: induction through a finite replicated algebra

### 1. The replicated algebra and its two boundary modules

Keep A and B=T(A) from Part I; set C_0=A. For m>=1 let C_m
be the finite algebra with A at vertices 0,...,m, DA in each position
(j+1,j), and zero products of two adjacent DA blocks. These are the
m-replicated algebras: the identical matrix definition for an arbitrary
finite-dimensional algebra is in Assem--Brustle--Schiffler--Todorov,
arXiv:math/0608727v1, local source
`references/items/arxiv/math-0608727v1/source/abst2.tex`, lines 852--870.
Their later hereditary hypotheses are not used here.

Write P_j=C_m e_j for the indecomposable left projectives. For j<m,
P_j has layers A at j and DA at j+1. It is also the injective I_(j+1).
The remaining projective P_m is A concentrated at vertex m. Dually,
I_0 is DA concentrated at vertex zero. Thus

    Q=P_0 direct_sum ... direct_sum P_(m-1)

is the sum of all indecomposable projective-injectives. The internal
grading shifts required to identify a projective with an injective
are harmless for Ext vanishing and can be retained throughout.

Set R=C_(m-1), e=e_0+...+e_(m-1), and let M be the right R-module DA
supported at vertex m-1, with the evident left A-action. Then

    C_m = [[R,0],[M,A]],       e C_m e=R,
    C_m e = R direct_sum M as a right R-module,
    e C_m = R as a left R-module.

As a right R-module, D(R) decomposes as a projective module plus M.
Indeed the left projectives of R other than its last one are injective,
so their duals are right projective; the dual of the last left
projective A at vertex m-1 is exactly M. Therefore for every left
R-module V and every i>0,

    Tor_i^R(M,V)=0 iff Ext_R^i(V,R)=0.                  (1)

This is the usual vector-space duality
D Tor_i^R(DR,V)=Ext_R^i(V,R), together with the decomposition of DR.

### 2. Infinite codominant dimension is an exact semiGP category

Let F(V)=C_m e tensor_R V. A finite left C_m-module X has its entire
minimal projective resolution in add Q if and only if

    X=F(V) for some V with Ext_R^{>0}(V,R)=0.           (2)

For the forward implication, restricting the resolution by e gives
a projective R-resolution of V=eX. Inducing its first presentation
back gives X, since F(eP_j)=P_j for every j<m. Inducing the whole
resolution gives the original exact resolution, proving
Tor_i^R(C_m e,V)=Tor_i^R(M,V)=0 for i>0. Apply (1).

Conversely, if V is semi-Gorenstein-projective, (1) says that applying
F to any projective resolution of V remains exact. All induced
projectives belong to add Q. The resulting resolution is minimal
when the R-resolution is minimal; or one may cancel redundant
projectives without ever introducing P_m. This proves (2).

The functor F is fully faithful, with inverse e on this image. It is
exact on the extension-closed category of semi-Gorenstein-projective
R-modules, because the relevant Tor_1 vanishes. For a semiGP V and
an arbitrary W, the induced resolution and adjunction give

    Ext_Cm^i(F(V),F(W)) = Ext_R^i(V,W),    i>=0.        (3)

Here F(W) need not itself have an induced exact projective resolution;
only the resolution of the first argument is being used.

By definition, a module with its whole minimal projective resolution
projective-injective has infinite codominant dimension. Thus (2)
identifies that category for C_m with the semiGP category of C_(m-1).
Terminology can be checked in Marczinzik, arXiv:1608.04212v2, local
source `references/items/arxiv/1608.04212v2/source/arxiv-source.tex`,
lines 163--168 and 205--213. No gendo-symmetric theorem from that paper
is invoked for C_m.

There is also a simple perpendicular description. Let S_m be the simple
at the last vertex. A minimal resolution has no P_m term precisely when

    Ext_Cm^i(X,S_m)=0 for every i>=0.                  (4)

Minimality makes all differentials after applying Hom(-,S_m) zero;
Hom(P_j,S_m) is zero unless j=m. This proves (4).

Every X in (2) is itself semiGP over C_m. Hom(Q,P_m)=0, while every
summand of Q is injective. Applying Hom(-,C_m)=Hom(-,Q direct_sum P_m)
to its Q-resolution consequently has no positive cohomology.
This conclusion alone is not a complete Gorenstein-projective
resolution: a backward Q-coresolution of X has not been supplied.

### 3. Consequence for a Tachikawa witness

Suppose a nonprojective self-orthogonal B-module has a forward infinite
minimum-width tail with fixed support [0,m]. Its B-projective covers
have generators only at vertices 0,...,m-1, so that same resolution is
a projective Q-resolution in C_m. Its degree-zero-in-DA Ext vanishing
is ordinary C_m self-Ext vanishing. Under (2), V=eX therefore satisfies

    Ext_R^i(V,V direct_sum R)=0 for every i>0.          (5)

Moreover V is not R-projective, since then F(V) would be in add Q,
and hence B-projective. Thus V is an actual ARC witness for the finite
replicated algebra R, conditional on the original Tachikawa witness.

For m=1 this is especially explicit: R=A and

    X = B tensor_A U,
    Tor_A^{>0}(DA,U)=0,
    Ext_A^{>0}(U,A)=Ext_A^{>0}(U,U)=0.

Only forward tails give this left-module statement. A backward tail
gives the dual statement over A^op and its replicated algebras.
The algebra A is not identified with A^op.


## Part III: the present boundary

The [all-replicated theorem](2026-09-09-170642-semi-gorenstein-projective-freeness-of-all-finite-replicates.md) proves that every
finite left semi-Gorenstein-projective C_r-module is projective, over
every field and for every r>=0. It excludes every forward tail in Part II.
Consequently the minimum-width indices of any hypothetical nonprojective
self-orthogonal module form exactly a left infinite half-line. No finite
component is allowed by Part I, and no right infinite component is allowed
by the all-replicated theorem. After a syzygy translate the remaining
configuration is therefore a backward infinite minimum-width tail.

Ringel--Zhang's checked two-Ext detector for A on both sides, in the
[base note](2026-09-09-165909-semi-gorenstein-projective-freeness-of-the-duplicated-algebra.md), excludes minimum width one. Thus the
remaining backward width is at least two. Dualizing such a tail gives a
forward tail over T(A^op), requiring right semi-Gorenstein-projective
freeness of the original replicated algebras. The left theorem does not
supply that assertion, and A is not isomorphic to A^op.

The all-positive boundary-Ext annihilation shortcut is false, but its
uniform eventual version is proved in the all-replicated note. This
resolves the propagation issue on the left. No bound on dimensions,
Betti numbers, or total internal grading widths follows from constant
DA width.

## Canonical implications

A finite component of globally minimum DA width is impossible for a
nonprojective self-orthogonal bigraded module on B. A forward tail would give a nonprojective module V over C_(m-1)
with Ext^i(V,V direct_sum C_(m-1))=0 for every i>0, which is now
excluded. The remaining tail is backward with minimum width at least two.
This is a restriction on the Tachikawa host, not a classical resolution.
The previous endpoint note's separate width tests allowed finite plateaux;
the mixed self-extension now rules them out. Tachikawa II remains open,
including its unrestricted assertion on this host. No new allocation,
classical resolution, computation, or data artifact is asserted.

The [opposite-algebra proof](2026-09-09-170933-the-symmetric-host-is-not-isomorphic-to-its-opposite.md) excludes identifying the replicates, or the characteristic-two symmetric host, with their opposite algebras to remove this side distinction.

## Subsequent refinement

The [b-action detector](2026-09-09-173121-the-b-action-detects-right-projectivity.md) now excludes backward minimum width two. The current remaining minimum is at least three; the infinite-backward-tail argument above is unchanged.
