# Graded cluster-tilting bricks have unit Hilbert classes and linearize

Date: 2026-09-11T18:10:03+09:00
Agent: /root
Status: proved/agent

The [independent audit](2026-09-11-181003-graded-cluster-linearization-independent-audit.md) and repaired integration review pass.
No owner verification or publication-novelty certification is claimed.

## Result and relation to the fixed conjecture

Let k be a field and A a finite-dimensional nonnegatively graded
Frobenius algebra with A_0=k, A_1=0 and one-dimensional homogeneous
socle A_L, where L>=2. Regard A as a dg algebra with zero differential.
All modules are right modules. Write

    S(A)=pvd A/per A,
    h_X(t)=sum_j (dim_k X^j)t^j,
    N(s)^i=N^(i+s),
    F=Omega(1) on grstab A.

Here grstab A is the stable category of finite graded A-modules,
and Omega is its syzygy autoequivalence. The grading shift (s) and
the triangulated suspension in grstab are different functors.
They become related after passing to S(A), where F becomes the identity.

Suppose a finite graded module M, viewed with zero differential, has
image a d-cluster-tilting brick in S(A), with d>=2. Thus its endomorphism
ring there is k and add(M) is its orthogonal in degrees 1,...,d-1.
Remove its graded projective summands. Then:

1. h_M(t) is a unit in Z[t,t^-1]/(h_A(t)). In particular, the nonzero
   integers dim_k M^j have greatest common divisor one.
2. If a finite group G acts on A by grading-preserving k-algebra
   automorphisms and fixes M up to isomorphism in S(A), it fixes M up
   to actual graded-module isomorphism.
3. If also |G| is invertible in k, M admits a genuine graded
   G-linearization: the chosen semilinear isomorphisms can be made to
   satisfy the group law exactly.

For the cluster-category application, assume k is algebraically closed,
L>=3, DA=A[L] as dg bimodules, |G| is invertible in k, and G preserves
the symmetrizing trace.
Put B=A#kG and r=#Irr_k(G). Then S(B) is a generalized (L-1)-cluster
category of a smooth connective L-Calabi-Yau dg algebra with H^0=k^r.
If M is a graded representative of an (L-1)-cluster-tilting brick in
S(A), every cluster-tilting induction I(M)=M tensor_A B has exactly r
nonisomorphic indecomposable summands. Invariance need not be assumed
separately when the induction is cluster-tilting: its rigidity forces it.

This is progress on the existing Hanihara-Iyama constant-summand
conjecture, not a resolution. Its exact source is Norihiro Hanihara and
Osamu Iyama, *Silting correspondences and Calabi-Yau dg algebras*,
[arXiv:2508.12836v2](https://arxiv.org/abs/2508.12836v2),
`source/correspondence.tex:1755-1757`. The prior fixed-pool locator is
the final paragraph of the
[12:20 Hopf note](2026-09-11-122030-hopf-counterexample-to-silting-liftability.md).

## 1. The positive graded orbit calculation

For finite graded modules X,Y there is a natural isomorphism

    Hom_S(A)(X,Y)
      = direct_sum_(n in Z) Hom_grstab A(X,F^n Y).              (1)

The sum has finite support, and the isomorphism is induced by the
canonical orbit functor, so it respects composition. This identifies
the orbit category fully faithfully with its image. Essential
surjectivity onto S(A) is not asserted.

Take minimal graded projective covers and injective envelopes, using
representatives with no projective summands. Since rad A has degrees
at least two,

    min(Omega X)>=min(X)+2.                                  (2)

The graded injective envelope is a sum of shifts of A. Each summand's
socle is contained in X. Every other homogeneous component of that
summand is at least two degrees below its socle: the Frobenius pairing
and A_1=0 imply A_(L-1)=0. Quotienting the envelope by X therefore gives

    max(Omega^-1 X)<=max(X)-2.                               (3)

It follows that, for r>=0,

    min(F^r X)>=min(X)+r,
    max(F^-r X)<=max(X)-r.                                  (4)

The bounds imply finite support on the right of (1). They also show
that F acts freely on isomorphism classes of nonprojective graded
indecomposables. A stable isomorphism between projective-free modules
is an actual isomorphism, so stable periodicity cannot evade (4).

For the morphism calculation put Y_r=Omega^r Y(r), r>=0. The short
exact syzygy sequences yield maps Y_r to Y_(r+1) with perfect cones.
For every perfect P and every fixed integer j,

    Hom_D(A)(P,Y_r[j])=0 for r sufficiently large.             (5)

Indeed min(Y_r) tends to infinity. This proves (5) first for each shift
of A, and then for its finite extensions and direct summands. Hence

    Hom_S(A)(X,Y)=colim_r Hom_D(A)(X,Y_r).                     (6)

For completeness, a roof X<-Z->Y with perfect cone P of Z->X can
be mapped into Y_r. The obstruction to extending Z->Y_r to X lies
in Hom(P[-1],Y_r), which eventually vanishes. This gives surjectivity
in (6). A map killed by the quotient factors through a perfect object
by the roof criterion. Its composition with a sufficiently late Y_r
to Y_s is zero by (5), proving injectivity.

Let P_X^bullet be a minimal graded projective resolution of X, in
degrees -p, p>=0. Its total dg module has underlying graded module

    direct_sum_(p>=0) P_X^(-p)(p).

It is a semifree resolution of X. Its free generators have degrees
at least min(X)+p, and its differential lowers the resolution-filtration
index p. Totalization preserves exactness: the underlying vector-space
complex is the direct sum of the complexes of fixed internal degree,
with their degree translations.

For a finite graded Z and integer r, decomposition of its Hom complex
against this resolution by internal degree gives

    Hom_D(A)(X,Z[r])
      = direct_sum_(p>=0) Ext_gr A^p(X,Z(r-p)).                (7)

There are finitely many relevant summands in each total Hom degree,
because the generator lower bound tends to infinity while Z is bounded.
The differential preserves internal degree, so this decomposition
commutes with taking cohomology and with the syzygy connecting maps.

Apply (7) with Z=Omega^r Y. For p>0, ordinary graded Ext equals
Tate Ext, and dimension shifting gives

    Ext_gr A^p(X,Omega^r Y(r-p))
      = TateExt_gr A^(p-r)(X,Y(r-p)).                        (8)

The transition r to r+1 also sends p to p+1, keeping q=p-r fixed.
For p>0 it is an isomorphism. At p=0 its kernel consists exactly of
maps through graded projectives: every such map lifts through the
chosen projective cover, and that cover is injective. Each fixed
integer q eventually has p>0. Equations (6)-(8) therefore give

    direct_sum_(q in Z) TateExt_gr A^q(X,Y(-q))
      = direct_sum_(n in Z) Hom_grstab A(X,Omega^n Y(n)),

where n=-q. These are the canonical maps to the singular quotient,
which proves (1) with its composition compatibility.

Jeremy Brightbill proves an orbit embedding for nonpositive grading in
*The differential graded stable category of a self-injective algebra*,
[arXiv:1811.08992v2](https://arxiv.org/abs/1811.08992v2),
`source/The_Dg_Stable_Category_of_a_Negatively_Graded_Self-Injective_Algebra_v8.tex:253,408,610-615`.
The proof above treats positive grading with A_1=0. Brightbill's stated
theorem does not directly supply this case.

## 2. Finite invariance lifts through the orbit functor

Let X be a projective-free graded indecomposable. If X and Y are
isomorphic in S(A), with Y also graded indecomposable, compose an orbit
isomorphism with its inverse and take its degree-zero component.
This expresses id_X as a finite sum of maps factoring through
individual F^n Y. The ring End_grstab A(X) is local, so one composition
is a unit. It splits X off an indecomposable F^n Y; hence X is
isomorphic to F^n Y in grstab. The integer n is unique by (4).

Now suppose every gX is isomorphic to X in S(A). Twisting commutes
with F up to the canonical stable isomorphism. Thus the unique integers
with gX isomorphic to F^n(g) X form a homomorphism G to Z. A finite
group has no nonzero homomorphism to Z, so all n(g) are zero.
Projective-free cancellation gives actual graded isomorphisms gX to X.
Invertibility of |G| is not needed for this step.

## 3. Cluster-tilting approximation gives a unit Hilbert class

The projective-free representative M in the statement is graded
indecomposable: each nonprojective graded summand has nonzero image by
(1), and a brick has no nontrivial direct-sum decomposition.

We construct a finite approximation tower in grstab. Put X_0=k.
For each X_i, rewrite (1) as the finite direct sum

    Hom_S(A)(M,X_i)
      = direct_sum_n Hom_grstab A(F^n M,X_i).

Choose a k-basis of every summand and take the sum of those maps.
It is a graded stable map E_i to X_i, where E_i is a finite sum
of F^n M. Its image in S(A) is a right add(M)-approximation.
Complete it in grstab to a triangle

    X_(i+1) -> E_i -> X_i -> X_(i+1)[1]_grstab.               (9)

The natural functor grstab to S(A) is triangulated: graded short exact
sequences give dg-derived triangles, and the stable suspension is
identified with dg suspension using the projective sequences. Thus
(9) becomes the usual cluster-tilting approximation tower.

Successive right approximation makes
Hom_S(A)(M,X_i[j]) vanish for 1<=j<=min(i,d-1).
After d-1 steps the image of X_(d-1) belongs to add(M).
Each nonprojective graded indecomposable summand Y of X_(d-1) is
isomorphic in grstab to some F^n M. Indeed a split inclusion and
retraction of its image through a finite sum of copies of M give,
in degree zero of (1), an expression of id_Y as a finite sum through
individual F^n M. Locality again forces one unit composition.

Graded composition series and the projective relations identify

    K0(grstab A)=Z[t,t^-1]/(h_A(t)).                          (10)

With the chosen Hilbert variable, [N(s)]=t^-s[N]. Syzygy acts by
minus one, so [F^n M]=(-t^-1)^n[M]. Taking Grothendieck classes of
the finite tower (9) gives

    1=q(t)h_M(t) modulo h_A(t)                               (11)

for an integral Laurent polynomial q. This proves that h_M is a unit.
It uses the actual finite tower, including its terminal summands;
no conclusion about K0 generation is drawn merely from thick generation.

If an integer prime ell divided every coefficient of h_M, reduction
of (11) modulo ell would make h_A a unit in F_ell[t,t^-1]. But its
constant and leading coefficients are both one, in distinct degrees
0 and L. It is not a monomial and therefore not a Laurent unit.
This proves gcd_j dim_k M^j=1. The auxiliary prime ell need not
equal the characteristic of k.

## 4. Determinants and successive corrections give linearization

The following general fact explains the role of the greatest common
divisor. Let M be a finite graded module with E=End_gr A(M) local,
E/R=k for R=rad E, and gcd_j dim M^j=1. Suppose a finite group G
of invertible order fixes M up to actual graded isomorphism.
Then M admits a graded G-linearization.

Write the action in right-module notation. Choose degree-preserving
k-linear bijections u_g with u_g(ma)=u_g(m)g(a) and u_1=id.
The defect c(g,h)=u_g u_h u_(gh)^(-1) belongs to E^times.
Its residue alpha(g,h) in k^times is a normalized scalar two-cocycle,
because conjugation by u_g acts trivially on E/R=k.

Put m_j=dim M^j and d_j(g)=det(u_g restricted to M^j). Each element
of R acts nilpotently on M and on its graded pieces. Therefore

    d_j(g)d_j(h)d_j(gh)^(-1)=alpha(g,h)^(m_j).                (12)

Choose integers z_j with finite support and sum_j z_j m_j=1.
Then b(g)=product_j d_j(g)^(z_j) satisfies delta b=alpha.
Replace u_g by b(g)^(-1)u_g. All defects now lie in 1+R.

Suppose they lie in 1+R^s. On V_s=R^s/R^(s+1), conjugation by
u_g gives an honest linear G-action: inner conjugation by 1+R
acts trivially on this quotient. The class a(g,h) of c(g,h)-1
satisfies the additive cocycle identity

    a(g,h)+a(gh,l)=g a(h,l)+a(g,hl).

Set v(g)=|G|^(-1)sum_l a(g,l). Summing that identity gives
a(g,h)=v(g)+g v(h)-v(gh). Choose lifts v_tilde(g) in R^s and
replace u_g by (1-v_tilde(g))u_g. The new defects lie in 1+R^(s+1).
Because R is nilpotent, this procedure terminates with u_g u_h=u_gh.
All corrections preserve grading and semilinearity.

For the cluster-tilting brick M, (1) embeds End_grstab A(M) into
End_S(A)(M)=k. Thus End_grstab A(M)=k, and the proper ideal of
projective-factor maps in the local ring End_gr A(M) is its radical.
Consequently E/R=k over the original field, without algebraic closure.
Sections 2 and 3 now supply the other hypotheses of this general fact.

## 5. Consequence for induced cluster-tilting objects

Assume the additional symmetric, algebraically closed, nonmodular and
trace-preserving hypotheses in the statement. The skew group algebra B=A#kG is finite
graded symmetric of shift L: its trace is the coefficient of the identity
group element followed by the trace of A. Trace invariance gives symmetry
and nondegeneracy. Passing to a full basic degree-zero idempotent gives
a Morita-equivalent graded algebra C with C_0=k^r, C_1=0, and DC=C[L].

The strict-symmetry cobar theorem and contravariant Koszul duality give
the claimed smooth connective L-CY model of S(B), exactly as in
the general construction in the
[equivariant-count note](2026-09-11-174154-equivariant-cluster-summand-counts.md).
The source ingredients are Han-Liu-Wang, arXiv:1810.05969v1,
`source/arxiv-source.tex:1426-1438,1650-1719`, and Fushimi,
arXiv:2409.08842v2, `source/main.tex:856-860,904-929,1191-1201`.
Use the opposite cobar convention if needed to obtain right-module
categories. Neither this construction nor the next adjunction argument
requires A to be a Hopf algebra.

Induction I and restriction U between A and B preserve pvd and per,
and their two adjunctions descend to the singular quotients. The counit
I U to id splits by averaging. If M is invariant, the adjunctions and
this splitting show that I(M) is cluster-tilting. Conversely, rigidity
of I(M) forces Hom_S(A)(M,gM[j])=0 for all g and 1<=j<=L-2.
Since M is cluster-tilting, gM belongs to add M; it is indecomposable,
so gM is isomorphic to M.

Sections 2-4 give an honest graded linearization. The endomorphism
algebra of I(M) in the singular quotient is consequently kG, up to
opposite convention, rather than a nontrivially twisted group algebra.
Maschke's theorem gives exactly r simple blocks, and hence exactly r
distinct indecomposable summands of I(M). The same argument applies
to the canonical brick k. The adjunction and counting calculations
are those of claim 159 with the scalar cocycle now proved trivial.

## 6. Scope and literature checks

The theorem closes the unequal-count construction from finite graded
representatives of cluster-tilting bricks over these connected graded
symmetric algebras. It applies to homogeneous endotrivial modules as
a special case, and no longer needs a cyclic action or a Hopf structure.

It does not prove that every cluster-tilting object has a finite graded
representative. Nor does it classify cluster-tilting objects upstairs
that are not induced from a downstairs brick. Modular group actions,
actions that do not preserve grading, and nonformal dg models remain
outside this result. The full constant-summand conjecture stays open.

Three adjacent literature leads were checked for scope. Reid's
*Tropical duality in (d+2)-angulated categories*,
[arXiv:1908.11600v3](https://arxiv.org/abs/1908.11600v3),
`source/introduction.tex:14-26,66-68,111-113`, treats Oppermann-Thomas
objects in a (d+2)-angulated category, not the ordinary d-cluster-tilting
objects in the conjecture. Van den Bergh's
*Non-commutative crepant resolutions, an overview*,
[arXiv:2207.09703v2](https://arxiv.org/abs/2207.09703v2),
`source/icm_2022.tex:1561-1578`, discusses twisted NCCRs and a separate
summand-count conjecture; its example supplies no two cluster-tilting
objects with unequal counts in a single category. Amiot-Oppermann,
*The image of the derived category in the cluster category*,
[arXiv:1010.1129v1](https://arxiv.org/abs/1010.1129v1),
`source/arxiv-source.tex:536-545`, proves its rigid-object
lifting result for tau_2-finite cluster categories. No general higher
dg-singular gradability theorem is inferred from that result.

The same-day correct-target forward-citation report for Hanihara-Iyama
is reused from claim 159. No new assertion about publication novelty
is made. The source files were fetched into the local catalog; no
computational evidence or new data files were produced.

## Canonical implications

Add the orbit, Hilbert-unit and linearization theorem to the claim catalog.
The constant-summand attack must pass beyond induced graded
cluster-tilting bricks of the class above to produce unequal counts.
The active free goal and the resolution counts are unchanged.
