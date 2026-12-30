# A varying pair of leaf quartics and a sextic extension

Date: 2026-11-20T06:10:17+09:00
Agent: /root/transport

Status: proved/agent with a finite word-support replay, unaudited.

The ordered 2,503-dimensional law A and its exchange gA have graded quotients joined by an explicit exchange-stable family over the affine line, over every field. Both leaf corners have a nonzero fourth layer throughout. The quartic family has dimension 63. Prepending and appending arrows gives a 93-dimensional family extending to degree six. Its ordinary and invariant-orbit Cartan determinants are −28 and −14. This negative sign occurs in an actual family with semilinear exchange at the generic point. The nonunit ordinary determinant forces infinite global dimension for its fibers. The component question for the original smooth A remains open.

## Two fourth-degree tensors

Use the primitive arrow numbering of the [ordered host](2026-11-20-041439-deformation-components-and-smooth-algebras-with-a-negative-numerical-orbit.md). A word denotes the corresponding pure dual path tensor, with labels in path order. Set s=1−t. At leaf 0 use the line spanned by

    F(t) = s⁴       (6,9,12,19)
         + t⁴       (37,2,12,19)
         + t s³     (6,21,17,19)
         + t³s²     (18,20,17,19)
         + t²s      (18,3,12,19).

At leaf 1 use gF(1−t). The involution on primitive arrow labels consists of the transpositions

    (0,2) (1,3) (4,21) (5,23) (9,22) (10,24) (6,33) (11,34)
    (12,17) (13,18) (19,29) (20,14) (30,35) (31,36) (37,38).

Every other primitive arrow is fixed. The choices respect the vertex exchange 0↔1. At t=0 the two monomial quartics are (6,9,12,19) and (38,0,17,29), both normal at A. At t=1 they exchange. The term (18,20,17,19) passes through leaf 0 at its midpoint. Pairing the two quadratic loops (18,20) and (17,19) with F gives the generic product coefficient t³s². At leaf 1 the coefficient of the translated loop product is s³t². This realizes the square of the leaf radical required generically, although these squares vanish at both specializations.

Let D₄ consist of the two lines. For n=2,3 take all two-sided contiguous subword contractions of the two tensors and saturate their span over k[t]. Keep the full 35-dimensional primitive dual space in degree one and the four vertex coordinates in degree zero. The subspaces through degree four are closed under left and right one-arrow contraction, so their annihilators give a graded ideal in the tensor algebra, with all higher words killed. The duals of Dₙ are the Peirce spaces of the desired quotient. Some lower tensors remain as flat limits of divided contractions when t or s vanishes. This is necessary for flatness of the prescribed quotient.

Here is an explicit basis in degrees three and two before adjoining its g-translate under t↦s. Write F⁻ for F with its common final 19 deleted. The four cubic rows are

    F⁻,
    s (9,12,19) + t (21,17,19),
    (2,12,19),
    (3,12,19) + ts (20,17,19).

The seven quadratic rows are

    (12,19),  (17,19),
    s⁴ (6,9) + t⁴ (37,2) + t²s (18,3),
    s (6,21) + t² (18,20),
    s (9,12) + t (21,17),
    (2,12),
    (3,12) + ts (20,17).

For example the contraction of F on its first arrow 6 has a common factor s³. Removing it yields the varying cubic with suffix (9,12,19) at zero and (21,17,19) at one. The latter translates to (4,12,29), which is normal at A. Keeping the constant row (17,19) separate from the two terms (6,21) and (18,20) prevents a nonnormal quadratic direction from being exposed at t=1.

Distinct displayed basis rows and their translated rows have disjoint word supports in every Peirce space and degree. Each row has a coefficient that survives at t=0 and one that survives at t=1. Away from the endpoints every coefficient is nonzero. Thus there is a nonzero coordinate minor at every geometric point, also in characteristic two. Over k[t] the entries of each row generate the unit ideal, and disjointness makes their direct sum a subbundle. Ordinary one-arrow contraction of any normalized row gives a polynomial monomial multiple of another normalized row. The ideal and the quotient therefore specialize in every characteristic. Every nonzero coordinate at zero is normal for A, and every nonzero coordinate at one is normal for gA, so both fibers are actual quotients. The map t↦1−t together with g interchanges the tensors, normalized rows and multiplication. The family has a fixed free Peirce frame, hence yields an irreducible, exchange-stable image closure in the corresponding space of graded laws.

The quartic layer dimensions from degree zero onwards are (4,35,14,8,2). Its ordinary and orbit Cartan determinants are 52 and 26.

## Extending to degree six

Replace F by (0) F (30) and use its exchanged tensor (2) gF(1−t) (35). Both extended tensors have endpoints 3→3 and are independent. Perform the same contiguous contractions. All previous quartic rows are recovered by removing the two outside letters. In particular the fourth layer at each leaf has dimension one. The fifth layer has dimension four and the sixth layer dimension two.

The attached left arrows have old labels 0 and 2. Each lies before every old letter starting at the leaf it reaches, including an old crossing represented by a late-early pair. The right attachments satisfy 19<30 and 29<35. Every required normal limit therefore stays normal after the prescribed attachment. The new right arrows 30 and 35 are absent from the original word supports. In length at least two a retained new prefix 0 is followed by 6,18 or 37; an old subword beginning with 0 can next have only 17. The new prefix 2 is followed by 33,13 or 38; an old subword beginning with 2 can next have only 12. Thus these extensions can be distinguished from the old subwords. The replay performs the full disjoint-support and saturation test also when only one of the two outside arrows remains.

The layer dimensions are (4,35,22,16,10,4,2) and the source-row Cartan matrix is

    [4 2 2  9]
    [2 4 2  9]
    [5 5 1  8]
    [9 9 3 19].

None of the eight normal fourth-degree paths from 1 to 1 is a subword of any seventh-degree normal path of A. Consequently a fixed seventh-degree monomial attachment retaining one of these paths at that specialization cannot extend this construction. This does not place a bound on independent seventh-degree outputs or on families with additional varying contractions.

## Replay

[The computation record](../../../results/cartan-determinant-counterexample/2026-11-20-ordered-deformation-families.md) gives the exact command, includes all four graded families, and records the expected determinants and the certificate location.
