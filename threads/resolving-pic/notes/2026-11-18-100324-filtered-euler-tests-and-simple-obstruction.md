# Filtered Euler tests and a pair of simples with infinite graded Ext

Date: 2026-11-18T10:03:24+09:00
Agent: /root
Status: proved/agent. No independent audit or owner check.

## An upper bound over an arbitrary Artin base

Let (C,V) be a complete hereditary pair of finite modules over an Artin
algebra A, let p=s(A), and write i for the number of basic core summands.
Choose finite lists X in C and Y in V spanning their respective exact
Grothendieck groups rationally. Claim 22 supplies such lists. The following
criterion does not require a grading on A.

Filter A by powers of J=rad A and put G=gr A. For each test module choose a
bounded exhaustive separated descending filtration by submodules satisfying
J^a F^b ⊆ F^(a+b). Choices on the two lists can differ. Suppose for every
X,Y on opposite lists the groups

    Ext^n_G(gr X, gr Y)

vanish for all sufficiently large n (all internal degrees, with a bound
allowed to depend on the pair). Then i ≤ p. If the ambient Cartan matrix
is nonsingular over the rationals this gives i=p. Alternatively, the
upper-bound criterion for both this pair and its good Wakamatsu counter-pair
gives equality by opposition. Universal validity of the sufficient
condition, with some choice of lists and filtrations per pair, would thus
imply resolving PIC.

Here is the filtered comparison. Work blockwise over local factors of the
commutative Artin base R; cross-factor Hom and Ext vanish. Put k=R/rad R
on each factor. Since (rad R)A ⊆ J, all filtration layers are k-spaces and
G is a finite-dimensional graded k-algebra with semisimple degree zero.
Use the column of graded composition multiplicities x(t) for gr X. Let
D(t) have as columns those of the radical-graded ambient projectives,
and W be diagonal with entries length_R End_A(S_a). Thus D(0)=I when one
takes one projective cover per simple. Assemble independent blocks on
different local factors by direct sum.

There is a filtered projective resolution of X whose associated graded
resolution is minimal projective over G. To construct one term, take
homogeneous generators for the graded projective cover of gr X. Lift
their images to the prescribed filtration degrees, projecting by the
lifted primitive idempotents. This gives a map from a sum of shifted
radical-filtered projectives. Its associated graded is the chosen cover,
so it is a strict surjection by descending induction through the finite
filtration. Give the kernel its intersection filtration and iterate. The
graded projectives used here are precisely G times the images of the
primitive idempotents. Their least generator degree increases at least
one per step because the graded radical is in positive degrees.

Filter Hom_A(P_n,Y) by the increase in filtration degree of a map. For a
shifted projective summand evaluation at its generating idempotent makes
the associated graded canonically the graded Hom from gr P_n to gr Y
in all internal degrees. Thus the first cohomology page of the filtered
Hom complex consists of the internal components of Ext^n_G(gr X,gr Y).
It converges degreewise to the associated graded of Ext^n_A(X,Y): for
each total degree the three adjacent cochain terms have finite filtrations,
so filtered cycles and boundaries stabilize at their actual values.
The hypothesis makes this first cohomology page finite in total length.
A page differential raises the total cohomological degree by one. Taking
the alternating sum over all degrees and filtration indices therefore
preserves length from this page to the limit. All groups on the pages are
measured in R-length, equal to k-dimension for graded pieces.

Write E_XY(t) for the alternating sum of the graded Ext dimensions on that
first cohomology page, weighting an internal map degree d by t^(-d).
It is a Laurent polynomial by the hypothesis. Before specializing, the
graded projective resolution gives

    E_XY(t) = y(t^(-1))^tr W D(t)^(-1) x(t).

Indeed, in each internal degree the graded Hom cochains have only finitely
many terms by the generator-degree bound. Their Euler sum is the displayed
product by the projective Hilbert-vector identity of claim 46. At t=1
the spectral sequence gives E_XY(1)=length_R Hom_A(X,Y), since the original
pair has no positive cross-Ext. The matrix of the E_XY factors through p
coordinates over Q(t), hence all (p+1)-minors also vanish after evaluation
at one. Claim 22 identifies the specialized rank as (p+i)/2. This proves
the upper bound. For the nonsingular Cartan case, the pairing of ambient
projectives in C against ambient injectives in V has rank p by Nakayama
duality, giving the opposite inequality.

## An obstruction for simple approximation and coapproximation tests

The eventual vanishing can fail even for a simple in C tested against a
simple in V, over any field. The following argument uses exact sequences
of path modules throughout.

Use left modules and compose paths from right to left. Take the quiver with
two routes from 0 to j and one outgoing arrow from j:

    0 --d--> i --a--> j --x--> u
    0 --e--> h --c--> b --g--> j
    u --l--> u.

Put A=kQ/(ad−gce, xa, lx, l²). Write P_v=Ae_v and S_v for its top.
Let M=rad P_0. There is a minimal resolution

    0 → P_j → P_i ⊕ P_h → P_0 → S_0 → 0,

where the first generator goes to (a,−gc) and the middle map uses d,e.
Indeed the bases of P_i,P_h are (e_i,a) and (e_h,c,gc,xgc).
The only kernel vectors needed are (a,−gc) and (0,−xgc), images of the
basis e_j,x of P_j. This follows directly by listing the surviving paths
from 0: e_0,d,e,ce and the single class ad=gce. In particular
Ext_A^n(S_0,S_u)=0 in all positive degrees, since none of the projectives
in the resolution has top S_u.

These tests occur in an actual complete hereditary pair. Set
V={Y : Ext^1(M,Y)=Ext^1(S_0,Y)=0}. The resolution shows that this is
the full positive perpendicular of S_0, hence coresolving. We have

    Ext^1(M,M)=Ext^1(M,S_0)=Ext^1(S_0,S_0)=0.

For the first group apply Hom(-,M) to the presentation of M. Its space
at j is the single span of ad=gce, reached by mapping P_i into M using d,
so restriction to P_j is surjective. The other groups follow from the
tops in the displayed resolution.

For any Y, take an extension of a finite sum of M by Y whose component
classes form a basis of Ext^1(M,Y). The middle term has zero first Ext
from M by the connecting map and Ext^1(M,M)=0. Do the same for S_0
against that middle term. Vanishing from M persists since Ext^1(M,S_0)=0,
and vanishing from S_0 now holds. This constructs 0 → Y → V' → C' → 0
with V' in V and C' filtered by M and S_0. Both filtering objects lie in
C={}^perp_1 V. Pushing out such a sequence for the kernel of a projective
cover of an arbitrary object produces its special C-precover: its domain
is an extension of C' by the projective. The two families of special
approximations give completeness by splitting on perpendicular objects;
coresolving closure gives heredity. In particular S_0 belongs to C and
S_u belongs to V by the displayed resolution and dimension shifting.

In the radical-associated graded algebra the monomial relations are

    ad,  xgce,  xa,  lx,  l².

Indeed replacing ad by gce increases path length and gives the longest
representative for the only identified nonzero pair of paths. Its
continuation xgce vanishes. Away from paths starting at 0 the original
relations were already monomials. This also verifies the presentation by
the path bases above. Now the second syzygy of S_0 is the direct sum of
the ideals generated by a in P_i and xgc in P_h. These are S_j and S_u
up to grading shifts. Since the kernel of P_u → S_u is the copy of S_u
generated by l, each syzygy from degree two onward has S_u as a summand.
Minimality shows Ext^n_G(S_0,S_u) is nonzero for every n ≥ 2. Any
compatible submodule filtration on either simple gives only an overall
degree shift, so no choice of those filtrations repairs this test.

In the left spanning list one may use the domains of minimal special
precovers of simples together with the core summands. Dually one may use
on the right the targets of minimal special preenvelopes of simples together
with the core: in the amalgamated presentation these preenvelopes give
lifts of the ambient simple basis by their cokernel and target. These
natural choices include S_0 and S_u. The example rules out automatic
eventual vanishing for those lists. Other spanning lists or a different
filtration on A can change the tests. In fact A itself is positively
graded by assigning degree two to a and degree one to the other arrows,
so claim 46 proves PIC for this example.

## Canonical implications

The filtered criterion extends the upper-bound method to ungraded Artin
algebras under a cross-Ext tail hypothesis. A complete pair alone does
not provide that hypothesis for the natural two-sided simple tests.
