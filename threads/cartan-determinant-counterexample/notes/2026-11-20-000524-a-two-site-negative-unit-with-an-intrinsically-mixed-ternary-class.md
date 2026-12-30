# A two-site negative unit with an intrinsically mixed ternary class

Date: 2026-11-20T00:05:24+09:00
Agent: /root/dg
Status: proved/agent, unaudited.

Work over ℚ, with the dual path convention and h_rst=y_rs t+r y_st from the [word calculation](2026-11-20-000524-third-hochschild-classes-on-monomial-radical-cube-zero-algebras.md).

At vertex 1 take loops a,b. Add p:1→2 and q:2→1. The entire list of legal pairs is aa,pq,ap,bp,qa,qb,qp. All length-three paths vanish in B. The ordinary Cartan and the multiplicities of the semisimple K are respectively

    5  3       5  2
    3  2       2  0 .

Use distinct degree-two cobar generators for the following rows. In the first block put u=y_aa a+a y_aa. In the other blocks use the representative indicated in parentheses.

| Endpoints | Differentials of the generators |
|---|---|
| 1→1 | bbb, bba, bab, abb, aba+b u |
| 1→2 | h_aaa p, b h_aap |
| 2→1 | h_qaa a, h_qaa b |

All differentials are closed. The five ordinary cubics contain only forbidden bonds. The quartic supports on the top block and on the two opposite blocks have flattened words baaa, aaap, baap, qaaa, qaab; they are nonzero and independent whenever their physical endpoints agree, by the single-dimer computation. Thus all nine rows represent independent nonzero third classes. At vertex 1 the length-three and length-four images intersect in the K coordinate whose row is aba+bu. The signed matrix has rows (0,1),(1,2), giving determinant −1. The quotient of the dual obtained by erasing all y,z and imposing their differentials has radical cube zero. A surviving pure arrow word of length at least three would have to use only a,b and avoid aa; its initial triple is among exactly the five killed cubics, including aba.

There is a basis-independent obstruction to a positive grading preserving the third class. Consider an automorphism of B fixing the primitive vertices, acting in the dual presentation, and preserving the endpoint relation subspaces in ordinary H³. The closed degree-one space at 1 consists of a,b. The products with existing y-primitives at these endpoints span a² and pq. A pure tensor square of a combination of a,b can belong to their span only if that combination is proportional to a. Therefore a↦αa, b↦βb+γa, where αβ≠0. Independence of the differentials a²,pq then requires

    y_aa ↦ α²y_aa + r a + s b.

At these endpoints the entire quartic part of the row space is the line of bu. The transformed bu has quartic terms α³β bu+α³γ au. The class au has flattened word aaaa and is nonzero, independent of bu; indeed its a y_aa a term occurs in no two-dimer boundary. Thus γ=0. The four pure rows span a preserved subspace. Modulo that subspace, the transformed mixed row has aba coefficient α²β and quartic bu coefficient α³β. The corrections from r a+s b in y_aa add only terms of types ba², bba, bab. The first is a boundary and the other two are pure rows. Hence α²β=α³β and α=1. Cubic coboundaries cannot alter this comparison because aba has no legal bond. Arbitrary change of basis of K preserves the relation subspace and thus does not affect the conclusion. The torus of any positive arrow grading would act nontrivially on the closed arrow line of a. This excludes such a grading even after the indicated changes of old generators or cohomology representatives.

In the actual dual keep a,y_aa at 1 and discard b,p,q, all other y's and all degree-two generators. Taking the corner at vertex 1, the resulting dg retraction has target C=k⟨a,y_aa⟩ with d y_aa=a². Equivalently take the map on the whole vertex algebra by sending the second idempotent to zero. Every discarded generator has differential with zero image, and the inclusion of C into the first corner is a section. The class u is closed. In uⁿ the word (a y_aa)ⁿ has coefficient one. In C every nonzero monomial appearing in a boundary has adjacent aa, since replacing y_aa by aa is the only differential. Thus [uⁿ]≠0 for every n, giving true dual cohomology in degrees 2n on the first diagonal. The source is singular despite the scalar path quotient and the failure of positive gradability.
