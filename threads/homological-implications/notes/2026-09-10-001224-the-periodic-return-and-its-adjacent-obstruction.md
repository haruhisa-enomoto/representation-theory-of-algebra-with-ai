# The periodic return and its adjacent dg obstruction

Date: 2026-09-10T00:12:24+09:00
Agent: /root/fresh_nakayama_route; integrated by /root
Status: proved/agent for the exact obstruction calculation. No lifting theorem or conjecture resolution is asserted.
Audit: /root/fresh_gsc_route independently checked Sections 1–5 in full, including the evaluation action, signs, product-Hom totalization, all-degree powers, exact completion and covering-degree convention. No correction was requested. /root independently checked all six sections before integration.

## 1. Actual hypotheses and passage to a late core

Use the six-dimensional A and R=C_m(A) of HI108. The intended field is an algebraic extension of F_2. Write I_i=D(e_iR), so I_0 is exceptional and I_i is projective-injective for i>=1. Suppose M is a finite LEFT R-module satisfying the full conditions

    Ext_R^n(DR,M)=0 and Ext_R^n(M,M)=0 for every n>0.   (1)

These are the dual semi-Gorenstein-projective and self-orthogonality hypotheses supplied by the actual backward-plateau construction. The first condition is equivalent to Ext_R^{>0}(I_0,M)=0. The additional vanishing for every covering translate will be retained explicitly in Section 5, not inferred from (1).

Let 0 -> M -> I -> M' -> 0 be an injective-envelope sequence. For every injective J and n>0, dimension shifting gives

    Ext_R^n(J,M') = Ext_R^(n+1)(J,M)=0.

Moreover the two long exact sequences give, for n>0,

    Ext_R^n(M',M') = Ext_R^(n+1)(M',M)
                   = Ext_R^n(M,M).

For the first equality the middle second-variable term I is injective; for the second, Ext_R^{>0}(I,M)=0 is used. Thus both parts of (1) persist under every finite cosyzygy. We may replace M by a late cosyzygy and its core by the corresponding tail of the original minimal core.

Assume the nonzero exceptional-boundary branch of HI108. Make this replacement far enough that its coherent periodicity holds from degree zero onwards. Put

    I^n = U^n direct_sum V^n,
    U^n = I_0^(r_0(n)),
    V^n = direct_sum_(i>=1) I_i^(r_i(n)).

Here r_0(n)=t>0. Every ungraded Hom_R(U^n,V^q) is zero. Consequently U is a subcomplex, V is the quotient complex, and the differential of I has the form

    d_I = [[d_U, alpha],[0,d_V]],
    d_U alpha + alpha d_V=0.                          (2)

Thus alpha is a degree-one cocycle in the Hom complex Hom_R^bullet(V,U). The quotient V generally is not exact; it is not being treated as an injective resolution of a finite module.

The periodic map of the free boundary C=Hom_R(I_0,I) transfers to U through the evaluation identification

    I_0 tensor_A C = U.

Choose an even positive period p, enlarging the HI108 period if necessary. It gives a degree-p cocycle psi in End_R^bullet(U), whose component U^n -> U^(n+p) is an isomorphism for every n>=0. In the graded setting psi has internal degree -p, using Hilb(V<d>)=z^d Hilb(V). Taking p even avoids a sign change between the periodic-chain convention and the cohomological shift convention; in characteristic two that change is already absent.

The class [psi] is nonzero. If psi=d_U h+h d_U (with the usual degree signs), each component would belong to the radical of the category of finite injective R-modules, since d_U is radical. An isomorphism between nonzero sums of I_0 cannot belong to that radical. This checks nonvanishing before any obstruction is formed.

## 2. The exact lifting obstruction and its variance

For cochain complexes X,Y use the product total Hom complex

    Hom_R^q(X,Y)=product_n Hom_R(X^n,Y^(n+q)),
    D(f)=d_Y f-(-1)^q f d_X.

All grading refinements below fix the internal degree of a homogeneous map and use this same product over cochain degrees. They do not replace the product by a direct sum.

The vanishing Hom(U,V)=0 gives a degreewise split exact sequence of complexes

    0 -> K -> E -> F -> 0,                            (3)
    K=Hom_R^bullet(V,U),
    E=End_R^bullet(I),
    F=End_R^bullet(U) direct_sum End_R^bullet(V).

The splitting by block-diagonal matrices need not be a chain map. Its defect is precisely the connecting map

    partial_q:H^q(F) -> H^(q+1)(K),
    partial_q([f],[g])=[alpha g-(-1)^q f alpha].        (4)

This is a first-variable V, second-variable U Hom group. It is not Ext_R^(q+1)(U,V), and neither U nor V is being substituted for a module resolution.

For example, prescribing psi as the U block of a degree-p map I -> I[p] means seeking a degree-p cocycle chi on V and an off-diagonal degree-p map h:V -> U[p]. The chain-map equation is

    D(h) + alpha chi - psi alpha=0.                  (5)

Such a lift exists, allowing changes of the prescribed diagonal blocks by homotopy, exactly when partial_p([psi],[chi])=0 for some [chi]. Formula (5) also gives a direct representative of its obstruction.

## 3. Full self-orthogonality forces this obstruction to survive

The bounded-below complex I consists of injectives and resolves M. Hence it is K-injective, and

    H^q(E)=Ext_R^q(M,M)=0 for q>0.                   (6)

Indeed precomposition by the quasi-isomorphism M -> I identifies End(I) with the usual derived Hom from M to I. No compactness of the source I is required; the product totalization is the appropriate one.

By the long exact sequence of (3), both adjacent groups in (6) vanish, so

    partial_q:H^q End(U) direct_sum H^q End(V)
             -> H^(q+1) Hom(V,U)

is an ISOMORPHISM for every q>0. In particular

    [psi alpha] != 0 in H^(p+1) Hom_R(V,U),           (7)

and partial_p([psi],[chi]) is nonzero for every [chi]. Thus the full self-orthogonality hypothesis forces the periodic boundary return to have a nonzero obstruction; it does not by itself supply a lift. A proof of lifting from additional structure would contradict (1), as desired, but it must genuinely use that additional structure.

All positive powers of psi remain nonnull by the same minimality argument. Thus for each r>=1,

    [psi^r alpha] != 0 in H^(rp+1) Hom_R(V,U).        (8)

In the graded setting this class has internal degree -rp. These are exact all-degree consequences, rather than a finite-window calculation.

## 4. Only the first adjacent corner enters K

For i>=2 one has Hom_R(I_i,I_0)=0 by vertex support. The only nonzero maps from V to U therefore are I_1 -> I_0. They are DA-valued matrix maps: I_1 has A at vertex zero and DA at vertex one, whereas I_0 has DA at vertex zero.

Composition of a map I_2 -> I_1 with a map I_1 -> I_0 is zero. More generally Hom(I_i,I_0)=0 for i>=2 ensures that the differential on K uses only the diagonal complexes on I_1 and I_0. Thus (7) is an ACTUAL ADJACENT obstruction, with all left/right DA actions inherited from composition. The higher projective-injective terms remain present in End(V) and in the full resolution; they cannot be removed from (3) by declaring V exact.

## 5. What all covering-translate vanishings say about this class

Here retain the additional hypothesis of the actual symmetric-host construction: the completion Y of M is self-orthogonal as a B=T(A)-module in every DA and internal grading component. The completion of the R core is an actual B-injective core J, as follows from the usual exact coinduction used in HI81: adjoining the vertex -1 replaces I_i by the projective-injective with A at vertex i-1 and DA at vertex i. Coinduction is Hom_R(eS,-), where eS=R direct_sum I_0 as a left R-module, so the first vanishing in (1) makes the completed core exact. This justifies using the actual core, not an arbitrary matrix complex.

Index its summands by i=0,...,m. A homogeneous B-map of DA degree ell between the i-th source and j-th target summands has an A component if

    j=i+ell,

and a DA component if

    j=i+ell-1.

These follow by comparing the generator at degree i-1 with the target A layer at j-1 and DA layer at j. In particular an I_1 -> I_0 DA map belongs to DA degree ZERO.

Let E_ell be the full Hom complex of DA degree ell from J to itself. It has a subcomplex L_ell of all its DA-valued components and quotient K_ell of all its A-valued components:

    0 -> L_ell -> E_ell -> K_ell -> 0.                (9)

Products of two DA entries are zero, so the differentials within L_ell and K_ell use only the diagonal A blocks. The connecting map uses the actual adjacent DA blocks alpha_i:i -> i-1. On a degree-q family f_i:i -> i+ell, its component i -> i+ell-1 is

    alpha_(i+ell) f_i - (-1)^q f_(i-1) alpha_i.       (10)

Every expression is composition of the indicated actual maps. Thus no identification of left and right DA actions or opposite algebras is being made.

Full covering-translate self-orthogonality gives H^q(E_ell)=0 for q>0 and every ell, in each fixed internal degree. Hence the connecting maps

    H^q(K_ell) -> H^(q+1)(L_ell)

are isomorphisms for q>0. The class (7) is the first adjacent component of the ell=0 instance of (10): take f_0=psi and every other f_i=0. It is not the cohomology of a separate translated self-Ext complex. The total class in E_0 vanishes because this adjacent cocycle is the connecting image of a nonzero diagonal class.

For other ell, (9) retains other pairs of diagonal complexes; it does not identify them with the first adjacent pair. In particular, merely invoking all covering-shift vanishings cannot identify (7) with a positive self-Ext class and declare it zero. Such an identification would require additional comparison maps between the different diagonal complexes, not supplied by HI108 or (1).

## 6. Precise remaining step

The periodic return is global after the justified late-cosyzygy replacement. Its obstruction is (7), lies in the actual first adjacent Hom complex, and is necessarily nonzero under full self-orthogonality. The all-covering version is the family of exact connecting isomorphisms (9)--(10).

A closing argument must show that the canonical DA action and the fixed short-local A force this particular connecting class to vanish, or force a comparison with a genuinely vanishing covering self-Ext group. Neither vanishing is proved here. No generic different-base example, finite-window substitute, bound on higher multiplicities, or periodicity of the complete core is asserted.

Canonical inputs: HI108, `threads/homological-implications/notes/2026-09-09-234817-full-ext-vanishing-and-periodic-exceptional-boundaries.md`; the actual strip/induction construction and its backward dual in HI81, `threads/homological-implications/notes/2026-09-09-165909-mixed-self-extensions-and-infinite-replicated-tails.md`. This note introduces no new literature theorem or discovery claim.


## Canonical implications

Claim 108 now records the actual nonzero adjacent obstruction carried by
every positive power of a periodic boundary return under full
self-orthogonality. All covering-translate vanishings produce connecting
isomorphisms, not vanishing of the individual adjacent class.

The [graded Cartan and strand proof](2026-09-10-001224-graded-cartan-cancellation-and-linear-exceptional-strands.md)
supplies a more explicit boundary model but does not remove this
obstruction. A closing argument must use the particular adjacent DA action
to contradict its nonvanishing. The classical target and resolution count
remain unchanged. No computation data is produced.
