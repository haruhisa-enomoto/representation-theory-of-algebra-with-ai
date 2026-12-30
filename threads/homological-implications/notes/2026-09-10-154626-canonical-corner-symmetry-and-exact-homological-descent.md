# Canonical corner symmetry and exact homological descent

Date: 2026-09-10T15:46:26+09:00
Agent: /root, /root/fresh_gsc_route, /root/fresh_arc_route, /root/fresh_nakayama_route
Status: proved/agent; independently audited as specified in section 8
Scope: nonzero basic finite-dimensional algebras over an arbitrary field satisfying the full Auslander condition

## 1. The canonical corners

Use finite left modules unless a side is specified. Suppose the minimal
regular injective resolution of A satisfies pd_A I^q(A)<=q for every q>=0.
Let T be the basic sum of the finite-pd left injectives, and define

    T=D(eA),       d=pd_A T,
    f=sum of primitive labels with id_A(Af_i)<infinity,
    Gamma=eAe,     B=fAf,     N={}_Gamma eA_A.

The idempotent e labels the finite-grade left simples, while f labels
the finite-grade right simples. Their equality is not assumed.
The [finite homological core theorem](2026-09-10-152237-the-finite-homological-core-and-its-two-regular-duals.md)
gives the actual equality and count

    H=thick_A(T)=thick_A(Af),       |e|=|f|.

The ordinary modules in H are exactly those of both finite projective
and finite injective dimension. The [corner comparison](2026-09-10-152237-the-injective-corner-retains-the-positive-ext-degree.md)
gives a fully faithful exact triangulated functor

    F=e(-):per(A) -> D^b(Gamma-mod),
    F(A)=N,       F(Ae)=Gamma,       F(T)=D Gamma,
    End_Gamma(N)=A^op,       Ext_Gamma^{>0}(N,N)=0.

These are the actual corner action and restriction functor. In
particular, F is not assumed to take all perfect A-complexes to perfect
Gamma-complexes.

The main conclusion is the following exact dichotomy:

    id_A(Af)=d,

    (id_left Gamma,id_right Gamma)
      = (id_left B,id_right B)
      = (d,d)                    if e=f,
      = (infinity,infinity)      if e differs from f.       (1)

Thus both canonical corners satisfy Gorenstein symmetry. When e=f,
they are Auslander--Gorenstein algebras of dimension d. Neither e=f
nor termination of the regular resolution of A is proved here.

There is also an ordinary exact equivalence. Write L X=Ae tensor_Gamma X.
Without assuming equality of the two supports, L and restriction give

    {finite-pd Gamma-modules}
      <--> thick_A(Ae) intersect A-mod.                    (2)

Both projective and injective dimensions are preserved, including
infinite injective dimensions. When e=f, the right side is exactly
{A-modules with both finite pd and finite id}.

## 2. The two finite maxima agree

The two-sided Auslander condition gives the HI94 estimates

    pd_A I^q(M)<=pd_A M+q       when pd_A M is finite,
    id_A P_q(M)<=id_A M+q       when id_A M is finite.       (3)

Set delta=id_A(Af), finite by definition. The length-d minimal
projective resolution of the injective module T has its q-th term
of injective dimension at most q. Thus all its terms are in add(Af).
Every primitive f-label must occur among these terms. Otherwise the
simple S_i for an omitted label would be orthogonal to all their
shifts under Hom(-,S_i), whereas Hom_A(Af_i,S_i) is nonzero. This
contradicts Af_i in thick(T). Hence every Af_i has id at most d,
and delta<=d.

Conversely, the length-delta minimal injective resolution of the
projective module Af has its q-th term of projective dimension at
most q. All these terms lie in add(T), and every injective type in T
must occur. If the type with socle S_i were absent, Hom(S_i,-) and
all its shifts would vanish on the entire resolution and therefore
on thick(Af), but not on that T-summand. Hence d<=delta, proving

    id_A(Af)=pd_A T=d.                                     (4)

Both label tests use actual finite resolutions and the known equality
of thick subcategories. They do not deduce generation from ranks.

## 3. Ext comparison with arbitrary sources

For every finite A-module M one has naturally

    Hom_A(M,T)=D(eM)=Hom_Gamma(eM,D Gamma).                 (5)

If Y has finite projective dimension over A, every term of its
injective resolution lies in add(T), by HI94. Applying e gives an
actual Gamma-injective resolution of eY. The summand versions of
(5) identify the two Hom complexes, including their differentials.
Consequently, for every finite M, every finite-pd Y, and q>=0,

    Ext_Gamma^q(eM,eY)=Ext_A^q(M,Y).                       (6)

The source need not be perfect. Naturality retains existing source
and target actions. There is no unbounded totalization in this
calculation: the source is a module and the target is an injective
resolution in nonnegative degrees.

Restriction is essentially surjective on finite modules: for any
finite Gamma-module X, ordinary induction satisfies e(LX)=X.
Together with (6), this proves the exact equality

    id_Gamma(eY)=id_A Y                                   (7)

for every finite-pd A-module Y, including infinite values. Indeed
finite sources detect injective dimension, and every Gamma-source
can be represented by LX. In particular

    id_left Gamma=id_A(Ae),       id_Gamma N=id_A A.        (8)

For arbitrary X, without any Tor assumption, (6) also gives

    Ext_Gamma^q(X,N)=Ext_A^q(LX,A),
    Ext_Gamma^q(X,Gamma)=Ext_A^q(LX,Ae).                   (9)

The different A-targets in these two formulas must be retained.

## 4. Exact induction on finite-pd modules

Since N is self-orthogonal and contains Gamma as a direct summand,
Ext_Gamma^{>0}(N,Gamma)=0. The degree-zero case of (6) identifies

    N^*=Hom_Gamma(N,Gamma)=Ae

as the actual A-Gamma bimodule: ae corresponds to the map x->xae
on x in eA. Dualizing a projective resolution of N therefore gives
an infinite exact coresolution of the right Gamma-module Ae by
finite projectives. Write its successive short exact sequences as

    0 -> Z_j -> Q_j -> Z_(j+1) -> 0,       Z_0=Ae.

If X is a finite-pd left Gamma-module, then for i>0,

    Tor_i^Gamma(Z_j,X)=Tor_(i+1)^Gamma(Z_(j+1),X).

Iteration farther than pd_Gamma X makes the right side zero. Thus

    Tor_i^Gamma(Ae,X)=0       for all i>0.                 (10)

This uses an actual infinite projective coresolution of Ae; it does
not assume that Ae is projective or that Gamma is Gorenstein.

Inducing a finite minimal Gamma-projective resolution of X now gives
an exact A-projective resolution with terms in add(Ae). It stays
minimal because rad(Gamma)=e(rad A)e, so its entries remain radical
between the corresponding A-projectives. Its last nonzero term stays
nonzero, as applying e recovers that term. Hence

    pd_A(LX)=pd_Gamma X,
    id_A(LX)=id_Gamma X.                                  (11)

The second equality is (7), applied to the now finite-pd module LX.

Derived induction identifies per(Gamma) with thick_A(Ae), with inverse
e. For an ordinary M in this thick subcategory, eM is an ordinary
perfect Gamma-module, hence has finite pd. The derived counit is an
isomorphism; (10) makes it the ordinary multiplication isomorphism

    Ae tensor_Gamma eM -> M.

This and eLX=X prove (2). Induction is exact on the finite-pd
subcategory by (10), and restriction is exact on all modules. Both
subcategories have their inherited exact structures. Formula (11)
therefore proves preservation of both ordinary homological dimensions
under an exact equivalence.

## 5. Gorenstein symmetry and the full matched condition

First suppose id_left Gamma is finite. Equation (8) makes every
summand of Ae have finite A-injective dimension, so e is contained
in f. The already established count |e|=|f| gives e=f.

Next suppose id_right Gamma is finite. Equivalently D Gamma belongs
to per(Gamma)=thick_Gamma(Gamma). The fully faithful functor F from
section 1 sends thick_A(T) onto thick_Gamma(D Gamma), and
thick_A(Ae) onto thick_Gamma(Gamma). It reflects thick membership:
fullness lifts cones and maps, idempotents lift and split in per(A),
and an isomorphism between image objects lifts to an isomorphism.
Thus F(T)=D Gamma in thick(F(Ae)) implies T in thick_A(Ae).
Since Af belongs to thick(T), every f-label must belong to e, by
the projective-label test in section 2. Again e=f follows.

Conversely suppose e=f. The length-d projective resolution of T has
terms in add(Ae); applying e makes it a length-d projective resolution
of D Gamma. The length-d injective resolution of Ae has terms in
add(T); applying e makes it an injective resolution of Gamma. Thus
both corner self-injective dimensions are at most d. More precisely,
(8) and (4) give id_left Gamma=d. Also T is in thick_A(Ae), so the
exact equivalence (2) takes D Gamma to T. Equation (11) gives

    pd_Gamma D Gamma=pd_A T=d,

hence id_right Gamma=d. This proves the Gamma dichotomy in (1).
Apply the same argument to A^op: its two supports are f and e,
and its finite parameter is pd_right-A D(Af)=id_A(Af)=d. Its
canonical corner is (fAf)^op. This proves the B dichotomy as well.

The matched corner satisfies the full Auslander condition, not only
finite self-injective dimensions. Apply e to the actual minimal
injective resolution of Ae. Each I^q(Ae) has A-projective dimension
at most q by (3), and lies in the finite homological core. Its finite
projective resolution uses add(Af)=add(Ae), by the dual estimate in
(3), since it is injective. Restriction therefore gives

    pd_Gamma(eI^q(Ae))<=q.

The modules eI^q(Ae) are Gamma-injective and resolve Gamma. Passing
to a minimal injective resolution only removes summands, so the same
bounds hold for its minimal terms. Thus Gamma=B is an actual
Auslander--Gorenstein algebra of dimension d. No Auslander-condition
transfer is proved for the unmatched corners.

In the matched case, (2) identifies finite-pd Gamma-modules with
exactly the A-modules of both finite pd and finite id. It sends
Gamma to Ae and D Gamma to T, preserving both dimensions.
This excludes the hypothetical late regular cosyzygies C_n, n>d:
they have pd_A C_n=n. If one had finite id, its finite injective
resolution through add(T) would imply pd_A C_n<=d by successive
kernel inequalities. Thus a nonzero such C_n has infinite id and
cannot be put into this exact equivalence.

## 6. Ambient Nakayama invariance and relative grade

Let nu_A=DA tensor_A^L - denote the equivalence from per(A) to
K^b(inj A). The finite core H lies in both categories. Then

    nu_A(H) contained in H
      iff e=f
      iff nu_A^(-1)(H) contained in H.                    (12)

Indeed nu_A(Af_i)=D(f_i A) is perfect precisely when its label
belongs to e. Thus forward invariance implies f is contained in e.
Conversely equality sends the generator Af of H to its generator T.
The inverse statement follows from nu_A^(-1)(T)=Ae and the same
projective-label test. Under equality these are inverse
autoequivalences. Membership of H in the intersection of the two
ambient categories alone would not prove either invariance.

There is a uniform relative Ext-detection statement without e=f.
For a Gamma-simple label i put g_i=grade_A S_i. These are finite
integers between zero and d. Define grade_N X as the least q>=0
with Ext_Gamma^q(X,N) nonzero. For every nonzero finite X,

    grade_N X=min{g_i : simple i is a composition factor of X}<=d.
                                                                    (13)

Indeed e(LX)=X identifies precisely the e-label composition factors
of LX; all its other simple factors have infinite A-grade. Apply
the [exact grade theorem](2026-09-10-152237-exact-grade-and-the-missing-simple-derived-kernel.md)
and the first equality in (9). Ordinary induction need not be exact
on arbitrary X, but neither that equality nor the composition-factor
argument uses exactness of induction. The target in (13) is N,
not Gamma; this is not an SNC theorem for the unmatched corner.

## 7. What remains for a hypothetical counterexample

If the regular resolution of A does not terminate, e is proper:
e=1 would make every injective have finite pd, and the established
Auslander-stratum symmetry would force finite self-injective
dimensions. Thus Gamma is strictly smaller than A. The actual N=eA
is a self-orthogonal generator with End_Gamma N=A^op. It cannot be
projective, since a projective generator would make A and Gamma
Morita equivalent despite their different numbers of simple types.
It has a nonprojective indecomposable ARC summand of infinite pd.

When e=f, this summand is Gorenstein-projective over the smaller
Auslander--Gorenstein corner. For completeness, the needed implication
from regular Ext vanishing can be proved directly. Over Gamma,
all injectives have finite pd. If Ext_Gamma^{>0}(M,Gamma)=0, finite
target resolutions give Ext_Gamma^{>0}(M,L)=0 for every finite-pd L.
Embed M into an injective J. A projective epimorphism P->J has
finite-pd kernel, so the embedding lifts to a monomorphism M->P.
Enlarge it by a finite left add(Gamma)-approximation. Its cokernel
again has all positive regular Ext zero. Iterating and adjoining an
ordinary projective resolution gives a totally acyclic complex of
finite projectives with cycle M. Apply this to N and its summands.

Even under equality, this Gorenstein-projective ARC witness has not
been shown projective. For d=0 the corner is self-injective, and
this is a Tachikawa II witness. For d>0, the existing corner comparison
retains Ext_Gamma^d(D Gamma,N)=Ext_A^d(T,A) nonzero, so adjoining
D Gamma does not produce a self-orthogonal generator-cogenerator.

Finally let C=A/AeA in the matched case. Every nonzero finite left
or right C-module has both infinite pd and infinite id over A.
The missing-simple theorem puts it in the full regular-dual kernel
on its own side, and puts its k-dual in the opposite-side kernel.
The terminal minimal-resolution test rules out finite pd of either
module, including pd zero. Duality then rules out finite id. This
applies to every nonzero cohomology group of the derived quotient
from HI125. It proves neither C=0 nor the vanishing of higher Tor.

The new conclusion is therefore a symmetry theorem for the actual
canonical corners and an exact comparison of ordinary finite-pd
categories. Finiteness of the corner dimensions, absence of missing
simple types, and the remaining self-orthogonal module obstruction
have not been resolved. No unrestricted classical conjecture is
claimed proved or refuted.

## 8. Evidence and scope

The inputs are HI94's two resolution estimates and the three
HI125 proofs linked above. All arguments here use the original
algebra, actual resolutions, and natural corner functors.

The finite-maxima and corner-dimension proof was produced by
/root/fresh_gsc_route. The lead independently identified the two
one-sided converses and checked the complete argument; both companion
agents also checked it. The all-source Ext, unconditional Tor, and
ordinary exact-equivalence proof was produced by /root/fresh_arc_route
and independently checked by the lead and /root/fresh_gsc_route. The
matched Auslander-condition
transfer was identified by /root/fresh_nakayama_route and checked by
the lead and /root/fresh_arc_route. The quotient dimension corollary
was proposed by the lead and checked independently by
/root/fresh_nakayama_route. The final synthesis is by the lead; /root/fresh_arc_route checked its
complete text and found no regression. The relative-grade comparison
was also independently checked by /root/fresh_nakayama_route.

Local catalogs were checked before focused literature comparisons.
Finite-grade duality bijections do not identify the primitive supports;
for example, Dawei Shen, *Symmetry of self-injective dimensions under
Auslander condition*, arXiv:2608.15974v2, source
selfinjective_dimension_symmetry_revised.tex, lines 592--610, supplies
such a bijection. It is not a missing support-equality proof and is not
needed as an additional input above. Publication novelty has not been
certified. No algebra computation or new data artifact is involved.

## Canonical implications

HI claim 126 records the two canonical-corner dimension dichotomies,
the matched Auslander condition, and the ordinary dimension-preserving
exact equivalence. The original classical campaign remains active;
there is no new allocation or completed classical resolution.
