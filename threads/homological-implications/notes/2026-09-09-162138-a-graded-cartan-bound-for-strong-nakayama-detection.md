# Uniform detection of graded modules by Ext into the algebra

Date: 2026-09-09T16:21:38+09:00
Agent: /root
Status: proved/agent; no publication-novelty claim.
Provenance: /root/fresh_nakayama_route supplied the argument and checked the source images. The lead and /root/fresh_arc_route independently derived and audited the bound.


This is a finite detection statement for gradable modules. It does not prove
the Strong Nakayama Conjecture for arbitrary modules over graded algebras.
The completed Cartan argument is classical; no novelty assertion is made.

## Statement and conventions

Let A be a finite-dimensional positively graded k-algebra with
A_0 = k^r and radical A_{>0}. Let e_1,...,e_r be its degree-zero primitive
idempotents. All modules in the proof are finite-dimensional LEFT modules,
except Hom and Ext into A, which are RIGHT modules. Put

    L = max { j : A_j != 0 },
    C(z)_{ij} = sum_d dim_k(e_i A_d e_j) z^d,
    d = deg det C(z),
    g = max degree of the nonzero entries of adj C(z),
    D = L + g - d.

Thus C(0)=I_r. Degrees here are ordinary largest exponents of nonzero
polynomials. Since det C(0)=1, d is defined. The adjugate is nonzero.
Expansion of the determinant along a row gives d <= L+g, so D >= 0.
Also g <= (r-1)L, so D <= rL-d <= rL.

**Proposition.** For every nonzero finite-dimensional graded left A-module M,
there is an integer i with 0 <= i <= D and Ext_A^i(M,A) != 0. Consequently the
same assertion holds for every finite-dimensional ungraded module admitting
such a grading. No finite self-injective dimension assumption is made.

The coefficient field is arbitrary; split degree-zero semisimplicity is part
of the hypothesis. The proof does not require A to be generated in degree one.

## Completed Euler identity

For a graded left module M, let H_M(z) be the column whose ith entry is the
Hilbert polynomial of e_i M. For a graded right module N use the column of
the Hilbert polynomials of N e_i. A homogeneous homomorphism of degree q
sends M_j into N_{j+q}; this fixes the internal grading on Hom and Ext.

Take a minimal graded projective resolution P_* of M. Write b_i(z) for the
column of multiplicities of its projective generators: a copy of A e_j with
generator in degree s contributes z^s in component j. If
a = min { j : M_j != 0 }, minimality gives

    min generator degree of P_i >= a+i.

Indeed the differential has image in rad P_{i-1}, and all nonzero radical
degrees are at least one. Therefore

    b(z) = sum_{i>=0} (-1)^i b_i(z)

exists coefficientwise in Q((z))^r. At any fixed internal degree the
resolution has only finitely many nonzero terms. Its Euler identity is

    H_M(z) = C(z) b(z),
    b(z) = C(z)^{-1} H_M(z).

The inverse is defined at z=0 since C(0)=I. For a single projective generator
in component j and degree s, Hom_A(A e_j,A) is e_j A with shift -s. Hence

    H_{Hom_A(P_i,A)}(z) = C(z)^T b_i(z^{-1}).

Its largest internal degree is at most L-a-i. In particular, at any fixed
internal degree only finitely many terms of Hom_A(P_*,A) are nonzero. The
ordinary Ext module is the direct sum of its internal degree pieces: every
map between finite-dimensional graded modules is a finite sum of homogeneous
maps, and the differentials preserve internal degree. Thus the completed
cohomological Euler vector

    E_M(z) = sum_{i>=0} (-1)^i H_{Ext_A^i(M,A)}(z)

is well-defined in Q((z^{-1}))^r. Taking Euler characteristics separately at
each internal degree is legitimate and gives the exact identity

    E_M(z) = C(z)^T C(z^{-1})^{-1} H_M(z^{-1}).             (1)

Both matrices in (1) are invertible over Q((z^{-1})): C(z^{-1}) has constant
matrix I, and det C(z) is a nonzero Laurent series with leading term
c z^d, c != 0. In particular E_M != 0 when M != 0. Rewriting gives

    H_M(z^{-1}) = C(z^{-1}) C(z)^{-T} E_M(z).               (2)

This uses square matrices of size r throughout; no rank argument involving
nonsquare matrices or divergent alternating sums is used.

## The degree estimate

For a nonzero Laurent-series vector bounded above, use its largest exponent
among all entries as its degree. The left side of (2) has degree -a.
The entries of C(z^{-1}) have degree at most zero. The adjugate formula and
expansion at infinity give

    degree of each entry of C(z)^{-T} <= g-d.

Indeed (det C(z))^{-1} is z^{-d} times a power series in z^{-1} with nonzero
constant coefficient. If e = deg E_M, equation (2) therefore implies

    -a <= e+g-d,  hence  e >= d-g-a.                       (3)

If Ext_A^i(M,A)=0 for every 0 <= i <= D, only indices i >= D+1 contribute
to E_M. Every such summand has largest internal degree at most

    L-a-i <= L-a-D-1 = d-g-a-1.

The same bound holds for their completed sum, contradicting (3). This proves
the proposition.

## Elementary checks

1. Local A: r=1, C(z)=H_A(z), d=L, g=0, D=0. This agrees with the elementary
   fact that every nonzero finite module over a finite-dimensional local
   algebra maps nontrivially into its regular module: take a simple quotient
   and embed the unique simple into the socle of A.

2. A semisimple split algebra has L=d=g=D=0.

3. A radical-square-zero algebra of an oriented r-cycle, with every arrow
   in degree one, has C(z)=I+zP where P is a cyclic permutation matrix.
   Its determinant has degree r and its adjugate has maximum degree r-1.
   Hence D=0, as required by self-injectivity. The case r=1 is included.

4. An acyclic path algebra with positive arrow weights has C=(I-Q(z))^{-1}
   for the matrix of weighted arrows in these conventions. Here det C=1
   and adj C=C^{-1}=I-Q(z). Thus D=L+w, where w is the largest arrow weight
   and L the largest path weight, when there is an arrow. This is generally
   coarse compared with hereditary global dimension one, but consistent.
   Rescaling the positive grading can enlarge D; the bound is not claimed
   optimal or invariant under regrading.

5. For the single arrow 1 -> 2 of weight one, choose the multiplication
   convention in which its action carries e_1 M to e_2 M. Then

       C(z) = [[1,0],[z,1]], H_{S_1}(z) = [1,0]^T,
       E_{S_1}(z) = [0,-z^{-1}]^T.

   Thus Hom_A(S_1,A)=0 and Ext^1_A(S_1,A) is one-dimensional in internal
   degree -1. This checks the transpose and inverse in (1). The bound is
   D=2; with arrow weight w it is D=2w, while the actual first Ext degree
   remains one.

## Consequence and exact unresolved step

Over an algebraically closed field, a nonzero finite-dimensional module M
with Ext_A^i(M,A)=0 for all i>=0 must be nongradable. Moreover it must have
Ext_A^1(M,M) != 0. The latter follows from Amiot--Oppermann's gradability
theorem for rigid modules, applied to A or its opposite to match handedness.
This is a conditional restriction on a hypothetical Strong Nakayama witness,
not a proof that such a witness exists or cannot exist.

There is currently no argument here that a minimal-dimensional witness in
the total left perpendicular of A is rigid, a brick, or has a gradable
subquotient still in that perpendicular. The transfer tests below explain why the elementary reductions tried do not supply that argument.

## Literature and scope audit

* George V. Wilson, *The Cartan Map on Categories of Graded Modules*,
  J. Algebra 85 (1983), 390--398. Local derivative:
  `references/derived/text/wilson-cartan-graded-modules.txt`.
  Lines 418--487 construct the inverse completed Cartan map from minimal
  graded resolutions; lines 512--535 give Theorem 2.1, Generalized Nakayama
  for positively graded finite-dimensional algebras. The mechanism used
  above is therefore classical. The checked passages do not state the
  numerical bound L+g-d for arbitrary gradable modules.

* K. R. Fuller and B. Zimmermann-Huisgen, *On the Generalized Nakayama
  Conjecture and the Cartan Determinant Problem*, Trans. Amer. Math. Soc.
  294 (1986), 679--691. Local derivative:
  `references/derived/text/fuller-huisgen-zimmermann-gnc-cartan-1986.txt`.
  Lines 398--412 state Theorem A and its positive-grading/radical-cube-zero
  corollary; lines 413--480 start the completed filtered Grothendieck-group
  proof. They prove occurrence of each indecomposable projective in the
  resolutions of indecomposable injectives (and dually Generalized Nakayama).
  This is not an asserted Strong Nakayama theorem for every ungraded module.
  No assertion of novelty for the qualitative graded consequence is made.

* Claire Amiot and Steffen Oppermann, arXiv:1010.1129v1, local source
  `references/items/arxiv/1010.1129v1/source/arxiv-source.tex`.
  The standing algebraically closed hypothesis is at line 264. The twisting
  dichotomy is at lines 446--489; the rigid-implies-gradable corollary and
  its proof are at lines 491--496. The statement uses right modules, which
  poses no issue after passing to the opposite algebra.

* The existing [Gorenstein-symmetry claim 67](../../gorenstein-symmetry-proof/CLAIMS.md#67-euler-matrices-strong-nakayama-detection-and-the-evaluation-kernel-gap) is an ordinary Euler argument
  under finite left self-injective dimension. Here positivity and gradability
  make the completed Euler sums converge and make C(z) invertible without
  a finite self-injective dimension assumption. The gradability restriction
  cannot simply be dropped from the present proof.

The source check identifies the classical antecedent and distinguishes its
stated theorem. It is not an exhaustive novelty search for the numerical
bound.

### Source-image verification after the proof audit

The Wilson derivative has garbled mathematical symbols. The following
published pages were therefore rendered with `tools/render_pdf_pages.py`
and inspected directly, without rerunning text extraction:

* Wilson PDF pages 5--7, printed pages 394--396: Theorem 1.5 and its preceding
  coefficientwise convergence argument; its proof; Theorem 2.1 and its proof.
  Images are under `references/derived/pages/wilson-cartan-graded-modules/`,
  with basename `the-Cartan-map-on-categories-of-graded-modules_p5.png`,
  respectively `_p6.png` and `_p7.png`.
* Fuller--Zimmermann-Huisgen PDF page 8, printed page 686: Theorem A, the
  positive-grading/radical-cube-zero corollary, and the opening of the proof.
  Image: `references/derived/pages/fuller-huisgen-zimmermann-gnc-cartan-1986/paper_p8.png`.

The images confirm the stated source boundary. Wilson constructs the inverse
Cartan coefficients from the alternating graded Ext multiplicities of simples;
the positive generator-degree bound makes each coefficient finite. Theorem 2.1
then uses injective/projective bases of the completed Grothendieck group to
prove occurrence of all indecomposable injectives. Fuller--Zimmermann-Huisgen
likewise prove the dual occurrence assertion using expansions of injectives
in projective classes. Neither inspected theorem asserts the quantitative
bound above or Strong Nakayama for arbitrary ungraded modules.

The images were rendered at 160 dpi from the cataloged originals. Targeted
`tools/reference_metadata.py` runs were completed for
`external:wilson-cartan-graded-modules` and
`paper:fuller-huisgen-zimmermann-gnc-cartan-1986` after rendering.

## Vanishing Hom into A can disappear under degeneration

Let A be the path algebra of the Kronecker quiver 1 ->> 2. Use LEFT modules
represented by vector spaces at the vertices and arrow maps from vertex 1
to vertex 2; multiply paths so that an arrow belongs to e_2 A e_1. Fix a
scalar lambda. Consider the algebraic family R_t with dimension vector (1,1)
and arrow maps

    alpha = t, beta = t lambda.

For t != 0, all these modules are isomorphic to R_1. For t=0 the module is
S_1 direct-sum S_2. The indecomposable projectives are

    P_1 = (k,k^2; e_1,e_2), P_2 = (0,k),

where e_1,e_2 in this display denote the two standard vectors of k^2.

There is no nonzero homomorphism R_1 -> P_2: compatibility with alpha=1
forces its component at vertex 2 to vanish. For a map R_1 -> P_1, let c be
its scalar at vertex 1 and v its vector at vertex 2. Arrow compatibility
requires v=c e_1 and lambda v=c e_2, hence c=v=0. Therefore

    Hom_A(R_t,A)=0 for t != 0.

On the other hand S_2=P_2 embeds in A, so Hom_A(R_0,A) != 0; in fact its
dimension is three. Thus membership in the degree-zero left perpendicular
of A is not preserved by this degeneration.

Each R_1 is itself gradable and Ext_A^1(R_1,A) has dimension two, by applying
Hom(-,A) to 0 -> P_2 -> P_1 -> R_1 -> 0. Thus this family is not a witness
against the full conjecture or against the adjacent graded proposition.
It only invalidates the proposed general implication that one can pass to
an orbit-closure limit while retaining Hom(-,A)=0. A special degeneration
argument for a hypothetical total-perpendicular witness would need more
information than this naive implication.

## Minimal dimension does not formally give a brick or rigidity

Write

    T = { M in mod A : Ext_A^i(M,A)=0 for every i>=0 }.

The category T is closed under direct summands and has the two-out-of-three
property for short exact sequences. It follows directly from the long exact
Ext sequence. In particular T is extension closed. These closure properties
alone do not imply that a nonzero member of smallest dimension is rigid or
a brick.

Two elementary exact-category tests show the logical issue. Set
R=k[epsilon]/(epsilon^2).

* In mod R the unique simple module k has minimum positive dimension, but
  Ext_R^1(k,k)=k. Thus minimum dimension in a category with all the stated
  closure properties does not imply rigidity.
* The full subcategory add R also has those closure properties: short exact
  sequences with two projective-injective terms split in the required
  directions. Its minimum-dimensional nonzero object R has endomorphism
  ring R, which is not a division ring. Thus the same properties do not
  imply a brick.

These are tests of an inference from categorical closure, not examples of
the category T for these algebras. For this self-injective R the actual T is
zero. No counterexample to a special theorem about minimum-dimensional
objects in the actual total perpendicular is asserted.

For an endomorphism f of M in T, put K=ker f, I=im f, C=coker f. Neither
short exact sequence

    0 -> K -> M -> I -> 0,
    0 -> I -> M -> C -> 0

contains a second term already known to lie in T. Consequently the
two-out-of-three property alone cannot be used to place K, I, or C in T.
If their grades are finite, the long exact sequences instead give

    grade I = grade K + 1, grade C = grade I + 1,

where grade N = min { i>=0 : Ext_A^i(N,A) != 0 }. These equalities have no
immediate contradiction with dimension minimality. They follow from
Hom(I,A)=Hom(C,A)=0 and Ext^q(K,A) = Ext^{q+1}(I,A), respectively
Ext^q(I,A) = Ext^{q+1}(C,A), for q>=0.

In particular an argument that factors a noninvertible endomorphism and
then chooses its image as a smaller total-perpendicular witness currently
has a missing membership assertion. Likewise a self-extension of M gives
a larger object of T, not a smaller one, so its existence alone contradicts
no minimum-dimension assumption.

## A valid limited reduction

If a finite module M has a finite filtration all of whose nonzero factors
are isomorphic to one fixed module N, then

    grade M = grade N,

with infinity allowed. For finite grade g, all lower Ext groups of every
partial filtration vanish by induction. Applying the long exact sequence
to a final quotient N then injects Ext_A^g(N,A) into Ext_A^g(M,A). If grade
N is infinite, extension closure gives grade M infinite. Thus such a
self-filtration of a total-perpendicular module really does give a smaller
witness N unless the filtration has length one.

In particular, a minimum-dimensional nonzero M in T cannot have a nonzero
endomorphism f with ker f = im f: this would give a proper exact sequence
0 -> I -> M -> I -> 0 and hence I in T. An arbitrary nilpotent endomorphism
need not have this property, nor need its filtration factors be isomorphic.
The valid lemma therefore stops short of a brick or rigidity reduction.

## Canonical implications

The bound applies without finite self-injective dimension, but requires a
positive grading on the algebra and a compatible grading on the module.
Over an algebraically closed field a hypothetical nonzero Strong Nakayama
witness on such an algebra is nongradable and has a nonzero self-Ext in
degree one. The arbitrary-module passage remains open. This comparison
adds no classical resolution and does not replace Tachikawa II as the
current target.
