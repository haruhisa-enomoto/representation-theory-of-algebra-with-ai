# Minimal source resolutions and full degree-478 flag data

Date: 2026-10-14T21:29:11+09:00
Agent: assistant (pi)
Status: proved/agent; not independently audited or owner-checked.
Scope: actual minimal source resolutions over F₂(q), including their
projective multiplicities in every degree, and the full Cartan data of the
[degree-478 ordinary flag](2026-10-14-205856-a-realized-higher-flag-passes-the-joint-euler-tests.md).
These are SOURCE resolutions, not resolutions of the flag's augmentation
or its unitizer module X. No finite regular side is established.

## 1. An actual minimal resolution over the trivial-extension seed

Let C be the ten-dimensional seed, s its LEFT f-simple, and T_0=C⋉DC.
Use the actual minimal left C-resolution P_• of s from the
[signed seed proof](../../auslander-reiten-counterexample/notes/2026-10-07-202606-signed-seed-and-lifting-obstruction.md):

    P_0=Cf,       P_i=Ce for i≥1,
    d_1=right multiplication by u,
    d_(i+2)=right multiplication by x-q^i y.

The parameter q has infinite order in F₂(q). The same source proves

    H_i(DC⊗_C P_•)=s for i=2, and zero otherwise.

Choose a C-linear comparison map

    φ:P_•[2]→DC⊗_C P_•

inducing the identity on the sole homology s in degree2. Such an actual
chain map is obtained inductively: lift the projective P_0 to the cycles
surjecting onto H_2, then lift each subsequent boundary using exactness
above degree2. Every term is finite-dimensional. Thus these are ordinary
maps between the displayed complexes, not just a stable class.

Put I=T_0⊗_C P_•. Extend φ T_0-linearly, with its image in the ideal
subcomplex DC⊗_C P_•⊂I. Form the projective complex

    R_n=⊕_(r≥0) T_0⊗_C P_(n-3r),

where a term with negative index is zero. Its differential has:

- the induced P-differential on each row r;
- from row r≥1 to row r-1, the φ component
  P_i→DC⊗_C P_(i+2).

The latter has total degree -1 because the row shifts differ by3.
The chain-map equation makes the two kinds of differential commute;
in characteristic two their sum has zero square. Composites of two φ
components are zero because (DC)²=0 in T_0. Hence no additional higher
homotopies are suppressed in this construction.

Filter by the row number r. Each induced row I has homology s in degrees
0 and2. On the first homology page, the off-diagonal map identifies the
H_0 of row r≥1 with the H_2 of row r-1. All these pairs cancel, leaving
only s in total degree0. The filtration is finite in each degree, so this
proves that R_• is a projective resolution of s.

It is minimal: its diagonal entries lie in rad C and its off-diagonal
entries lie in DC, both contained in rad T_0. Thus the multiplicity vector
of R_n, in order e,f, is exactly

    t_0=(0,1),
    t_n=(ceil(n/3), 1_(3|n))  for n≥1.              (1)

This proves the previously exploratory multiplicity profile over F₂(q).
It is not an inference from repeated finite-field dimension vectors.

## 2. Tensoring first and retaining the triangular graph

Set E=T_0⊗T_0 and X_0=s⊗s. Tensor the two actual resolutions R_• over k.
The resulting E-projective resolution is exact and minimal, since every
differential entry remains in rad E. Let b_n be its multiplicity column
in order (e,e),(e,f),(f,e),(f,f). Then

    b_n=Σ_(i=0)^n t_i⊗t_(n-i).                       (2)

For example the generating functions of its four coordinates are

    b_0,0(z)=(z+z²+z³)²/(1-z³)^4,
    b_0,1(z)=b_1,0(z)=(z+z²+z³)/(1-z³)^3,
    b_1,1(z)=1/(1-z³)^2.                            (3)

Here the subscripts in (3) label e/f choices, not homological degrees.
These formulas are consequences of the actual tensor complex; no separate
stable representatives have been substituted.

For any controlled coefficient F with its actual maps, put
Λ=[[E,0],[F,E]]. The graph module Z_graph fits the actual exact sequence

    0→(X_0,FX_0)→Z_graph→(0,Q_0)→0,
    Q_0=Ω_E^(-1)X_0.

The first term is induced from the upper E-corner and the last from the
lower E-corner. Both are Gorenstein-projective over Λ: their complete
E-projective resolutions induce exactly, and Hom into Λ stays exact
because F is projective on both E-sides.

The injective envelope of X_0 is Ep. The resolution of Q_0 starts with
Ep→Q_0, followed by the resolution of X_0; the joining map is the socle
map Ep→Ep. It is radical and therefore minimal. Apply the ordinary
horseshoe construction to the displayed graph extension, retaining actual
lifts of its attaching map. Its Λ-projective terms are

    upper: b_n,
    lower: p for n=0, and b_(n-1) for n≥1.            (4)

This horseshoe resolution is minimal, not merely a projective resolution
with those Euler terms. Its diagonal maps are the minimal E-maps. Its
off-diagonal maps go between different triangular corners and thus lie in
rad Λ, regardless of the chosen lifts.

## 3. Induction to the symmetric source

Both one-sided projective dimensions of DΛ are at most1. One direct proof
uses the usual triangular projectives. The injective with upper component
E and lower component zero has a resolution whose kernel is (0,F).
For the other injective, the standard projective presentation has lower
kernel F⊗_E DF. These are projective on the required side because F and
DF are separately projective over the symmetric algebra E. Applying the
same argument to the opposite algebra gives the other bound.

Consequently S=Λ⋉DΛ has finite projective dimension over Λ on both sides.
Tensoring the complete resolution in (4) with S is exact, and Hom into S
is exact as well: a totally acyclic projective complex stays exact under
tensor or Hom with a module of finite projective dimension on the
appropriate side. Its differential entries remain in rad S. We obtain an
actual minimal S-projective resolution of

    M*=S⊗_Λ Z_graph.

Duality turns it into a minimal RIGHT injective resolution. The inherited
source has one nonprojective indecomposable of multiplicity one; removing
projective summands to obtain N changes only degree zero. Thus, for
M_n=Ω_S^(-n)N and n≥1, the projective multiplicities in J_n=I_S(M_n) are

    j_n=(b_n,b_(n-1)).                               (5)

In degree zero before removing projective summands the multiplicities
are (p,p). In particular all positive j_n are independent of the added
projective coefficient summands. This does NOT imply that the resulting
flag augmentation resolutions are independent of those additions.

## 4. Exact data at the specified input

Use the actual H, F, Λ, S, and n=478 of the
[construction note](2026-10-14-205856-a-realized-higher-flag-passes-the-joint-euler-tests.md).
The actual source Euler columns satisfy

    a_0=(ν,p-ν) before projective removal,
    a_(n+1)=j_n-a_n,       ν=(1,-2,-2,4)^t/16.

Starting with the full degree-zero module and (p,p) computes the same
positive cosyzygies as starting with its projective-free part. Equations
(1)--(5) give

    j_478=(2047920,12880,12880,0;
           2035200,12720,12720,160)^t,

    a_478=(16332161/16,51199/8,51199/8,321/4;
           16231039/16,50561/8,50561/8,319/4)^t.       (6)

Thus, with B=Cartan(S) from the construction note,

    dimvec M_478=B a_478,
    dimvec J_478=B j_478,
    dimvec M_479=B(j_478-a_478).

Their dimensions are respectively

    dim M_478 = 4,570,840,547,000,320,
    dim J_478 = 9,170,338,680,494,080,
    dim M_479 = 4,599,498,133,493,760.                (7)

Substituting these ACTUAL columns in the flag Cartan formula gives the
actual nonnegative integer Cartan matrix, not just the normalized matrix.
All seven flag simples are one-dimensional, so summing its entries gives

    dim A = 4,197,762,804,257,440,701,825.             (8)

The integer augmentation Euler row in the actual projective basis is

    (-420727247280, -2613722480, -2677409200,
     -418104791000, -2596261280, -2664056800, 205441).

It is obtained from the earlier normalized row by subtracting
205441·(j_478)_e in its first six coordinates. This is consistent with
the proved normalization lemma. Its integrality still does not establish
a finite augmentation resolution.

## Canonical implications

The source minimal resolutions are now constructive in every degree, and
the degree-478 candidate has full Cartan data and an exact finite dimension.
The previous normalization proof remains useful and valid; it no longer
needs to stand in for unspecified source multiplicities.

The unresolved step has not changed: finite right resolutions of the
augmentation and X=Hom_S(eS⊕J_478,M_478), with the required strict gap,
have not been constructed. Source minimal resolutions, an exact algebra
dimension, and Cartan certificates do not supply those flag resolutions.
