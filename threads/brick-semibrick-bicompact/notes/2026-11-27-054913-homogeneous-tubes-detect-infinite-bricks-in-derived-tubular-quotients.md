# Homogeneous tubes detect brick-infinitude in quotients of derived tubular algebras

Date: 2026-11-27T05:49:13+09:00

Agent: Codex, lead

Status: proved/agent, pending independent audit and owner check.

Let k=ℂ and let H be a finite-dimensional algebra with Dᵇ(mod H) equivalent, k-linearly, to the bounded derived category of coherent sheaves on a tubular weighted projective line X. No positioning assumption on the projectives under the equivalence is needed. Let I be any two-sided ideal.

**Theorem.** H/I is brick-infinite if and only if there is a slope and a shift at which the quasi-simples in all but finitely many homogeneous tubes give H/I-modules under the derived equivalence. In that case they form an infinite semibrick of H/I. In particular Demonet holds for every quotient of every derived tubular algebra. The proof also applies to the full subcategory of H-modules cut out by the vanishing of any fixed finite list of finitely presented additive functors. At a fixed algebra this is a stronger detection statement than excluding a counterexample.

We use the usual tubular slope on coherent sheaves, with positive rank for vector bundles and slope +∞ for torsion. The structural inputs are the tubular classification of [Lenzing and Meltzer, *Sheaves on a weighted projective line of genus one, and representations of a tubular algebra*](https://www.researchgate.net/profile/Helmut-Lenzing/publication/266244927_Sheaves_on_a_weighted_projective_line_of_genus_one_and_representations_of_a_tubular_algebra/links/55ba416008aec0e5f43e9769/Sheaves-on-a-weighted-projective-line-of-genus-one-and-representations-of-a-tubular-algebra.pdf), the description in [Gregory, sections on the global picture of a tubular algebra](https://arxiv.org/abs/1603.03284v2), and the canonical tilting equivalence. Each indecomposable sheaf is semistable, τ preserves slope, and Hom from higher to lower slope is zero. Serre duality then kills Ext¹ from lower to higher slope. Gregory’s work on pp-pairs already uses linear formulas on slope intervals and distinguishes uniform closure from its failure at exceptional tubes. We apply that principle to bricks and their images in an arbitrary derived heart. At each rational slope, including torsion slope, the semistable category is a family of uniserial tubes, only finitely many of nontrivial rank. Different tubes of the same slope are Hom- and Ext-orthogonal. In a tube of rank e the bricks have length at most e, because at greater length composition through the periodic segment gives a proper nonzero endomorphism; the homogeneous bricks are its quasi-simple. In the proof we use that a finite collection of test sheaves only meets finitely many tubes at any fixed slope.

## A rational two-dimensional space for limiting classes

The sheaf Grothendieck group is a lattice. For x in this lattice put q(x)=χ(x,x) for the derived Euler pairing. The form q is positive semidefinite with a two-dimensional rational nullspace K. Indeed transport to the standard canonical algebra with t arms of lengths w_i. In its simple basis write d_{ij} for the difference between consecutive entries on arm i (including its endpoints), and Δ for the difference from the common initial to the common final vertex. There are t−2 relations between these endpoints. The Euler square is
```
q = (Σ_{ij} d_{ij}²−(t−2)Δ²)/2
  = Σ_{ij}(d_{ij}−Δ/w_i)²/2,
```
since Σ_i 1/w_i=t−2 in tubular type. Hence the entries interpolate linearly between the two endpoints in K. This is also a direct proof that the quadratic form descends to a positive definite form modulo K.

All homogeneous quasi-simples have Euler square zero, by their endomorphisms and their self-extension in a homogeneous tube. Their classes lie on K. Rank and degree give a rational isomorphism K→ℝ²: a homogeneous torsion quasi-simple gives a nonzero degree class of rank zero and a homogeneous quasi-simple of any finite slope has positive rank. Hence at each rational slope the homogeneous classes span the unique corresponding positive ray of K. The Euler square of any sheaf brick is ≤1 by heredity and End=k. It follows that every nonzero limit of unbounded brick classes normalized to norm one belongs to K.

## Linear tests for a fixed ideal and heart

Let T_v be the image of the projective H-module P_v. Include in a finite list these objects, the maps f:T_v→T_w representing a k-basis of the ideal in the projective category, and their cones. Heredity splits each object of the list as a finite sum of shifts of indecomposable sheaves. The slopes of these constituents give a finite list of breakpoints.

Fix an integer shift l. A sheaf Y[l] is the image of an H-module precisely when Hom(T_v,Y[l+j])=0 for all v and j≠0. Projectives detect cohomology in the standard heart. Only a fixed finite number of these degrees can contribute. For such modules the ideal I acts by zero precisely when all the precomposition maps f* on Hom into Y[l] have rank zero. These are homogeneous tests in dimensions of derived Hom spaces. In detail, put r_j=rank(Hom(T_w,Y[j])→Hom(T_v,Y[j])) for f:T_v→T_w with cone C_f. The long exact sequence gives
```
r_j = dim Hom(T_w,Y[j])−dim Hom(C_f,Y[j])
      + dim Hom(T_v,Y[j−1])−r_{j−1}.
```
The starting ranks below the finite range vanish. The identical construction handles vanishing of a finitely presented functor presented as the cokernel of a map of representables: for modules it asks that one rank equal the dimension of its target. Include the corresponding objects and cones in the list.

On each open interval of finite slopes between the breakpoints every such test is a homogeneous rational linear equation in y=[Y]. Indeed for each constituent sheaf E of strictly smaller slope the Hom is χ(E,y) in degree zero and Ext¹ vanishes; for strictly larger slope Ext¹ is −χ(E,y) in degree one and Hom vanishes. Shift degrees accordingly. Write L(y)=0 for the combined system on the interval at the chosen shift. At a finite endpoint s the same linear formulas are valid for a homogeneous quasi-simple Y of slope s in any tube away from the finitely many tested there. All Hom and Ext¹ from test constituents at the equal slope vanish, so their Euler values also vanish, as required for either incident formula.

At slope +∞ the upper end of the finite slope line is handled by the same reasoning: vector bundle tests contribute Hom, and torsion constituents have zero groups to a quasi-simple in another tube. At the lower end −∞ a limiting rank-degree vector is a *negative* torsion direction. Evaluate the interval formulas on −[S] for a homogeneous torsion quasi-simple S in an untested tube. The actual matching object is S[−1]: for a vector bundle E its only nonzero group is Hom(E,S) in test degree one, of dimension χ(E,[S])=−χ(E,−[S]), just as for sheaves of sufficiently negative slope. Torsion tests again give zero. This accounts for the shift change at this endpoint.

## Extraction at a rational slope

Suppose infinitely many pairwise nonisomorphic bricks pass the tests, and represent them by indecomposable sheaves Y[l]. Only finitely many l can occur because at least one Hom(T_v,Y[l]) is nonzero for any nonzero module. Pass to one fixed l. If one slope carries infinitely many, discard the finitely many bricks of the exceptional tubes there. The remainder includes infinitely many homogeneous quasi-simples, whose Hom tests at that slope agree off the finitely many tested tubes up to positive scaling of their common class ray. Thus all but finitely many pass. This also proves the assertion when the slope is a breakpoint.

We may otherwise take distinct slopes avoiding the finitely many breakpoints and lying in a single open interval. Their integral classes y have unbounded norm because the slopes are different. Along a subsequence their normalized classes converge to some nonzero w∈K with L(w)=0. If w spans a rational line, its rank-degree pair selects a rational slope in the closure of the interval, or a signed torsion direction. At positive rank choose all untested homogeneous quasi-simples of that slope. Their classes are on the ray of w, so they pass by the interval and endpoint formulas. The two rank-zero cases were treated above. If w has irrational slope, ker L∩K is a rational subspace of a rational plane and must be that whole plane. Choose any finite rational slope inside the interval. Again all homogeneous quasi-simples away from the test slopes pass. They are pairwise Hom-orthogonal sheaf bricks and the fixed common shift preserves Hom; inflation from an algebra quotient preserves Hom as well. This gives the promised infinite semibrick and hence E-infinitude by the fixed-algebra equivalences. The reverse implication is immediate from the family.

In particular, for fixed finite tests and fixed shift the slopes where a general homogeneous tube passes form, in the slope circle with its signed shift convention, a finite union of rational intervals and rational points: on each of the finitely many open cells the equations restrict to homogeneous rational linear equations in K. The exceptional directions are evaluated separately. This finite control of slopes is the reason an irrational limit in the null plane still supplies a rational witness in this class.

## Finite-dimensional ring epimorphisms

In fact the target of any k-algebra epimorphism H→B with B finite-dimensional satisfies the same brick and semibrick conclusion, even if the map is not surjective as a linear map. Restriction is fully faithful and exact. Its essential image consists of the modules Y for which the adjunction unit Y→B⊗_H Y, y↦1⊗y, is an isomorphism. These are finitely many of the Hom-rank tests above. Indeed choose a finite presentation Hᵇ→Hᵃ→B→0 of right H-modules and a preimage c of 1_B in Hᵃ. After tensoring with Y, call the first map D:Yᵇ→Yᵃ. The unit sends y to the class of cy modulo im D. It is an isomorphism exactly when the block map (D,c):Yᵇ⊕Y→Yᵃ is surjective and a dim Y−rank D=dim Y. The ranks of these matrices of H-elements are ranks of Hom applied to fixed projective maps, and dim Y is itself a projective Hom dimension. Thus the same slope proof applies. The image homogeneous modules correspond to finite B-modules, since the underlying k-spaces are unchanged, and restriction preserves their Hom spaces. This also covers quotients as a special case.

## Canonical implications

Every finite-dimensional ring-epimorphic image of an algebra derived equivalent to a tubular weighted projective line satisfies Demonet over ℂ. Finitely many Hom-rank conditions cut out a rational slope test for homogeneous witnesses.
