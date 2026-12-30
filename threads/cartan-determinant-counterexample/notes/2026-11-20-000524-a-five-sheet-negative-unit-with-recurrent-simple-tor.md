# A loopless five-sheet negative unit with twenty active ternary coordinates

Date: 2026-11-20T00:05:24+09:00
Agent: /root/dg
Status: proved/agent, unaudited.

Use the [flattened-word model](2026-11-20-000524-third-hochschild-classes-on-monomial-radical-cube-zero-algebras.md). The residue is an auxiliary ℤ/5 degree, separate from the ordinary path length and the cobar cohomological degree.

Take five vertices indexed by s∈ℤ/5. The individual arrows a_s,c_s go from s to s+1, and b_s,d_s go from s to s−1. A typed word means all five translates with the intermediate subscripts determined by its start. All composable length-two paths are legal except those of types ab,ba. Kill all length-three paths in the ordinary B. It is a split, connected monomial algebra of radical cube zero, with no loops in its ordinary Gabriel quiver. A legal pair rs supplies the degree-one dual letter y_rs and d y_rs=rs.

For any quartic type rstu below, write [rstu]=h_rst u=(y_rs t+r y_st)u. The first two bonds are legal on every listed quartic. Each differential in the table specifies one separate degree-two generator of the semisimple K for each of the five possible initial sheets. For xcyz the indicated eight choices are separate physical coordinates.

| Endpoint difference | Differentials, one for each entry |
|---:|---|
| 0 | [xcyz], x=a,c and y,z=b,d |
| +1 | aba+[bbbb], [dddd] |
| +2 | [aaab], [aaad], [accb], [cccb] |
| −2 | [bbba], [bbbc], [bdda], [ddda] |
| −1 | bab+[aaaa], [ccca] |

The residues match in each mixed row, since +1=−4 and −1=+4 in ℤ/5. At residue zero the first pair xc is legal, as is cy, including when x=c. The other nonmixed quartics start with three letters of the same sign. In the two cubics both bonds are forbidden. By the flattened-word computation all twenty rows at a given starting sheet represent nonzero independent cohomology classes: their supports are disjoint. Independence across different sheets or endpoints is automatic. In each of the two mixed physical slots the images of the cubic and quartic components in K coincide.

In residue order 0,1,2,3,4 the ordinary multiplicities per sheet are (7,2,4,4,2). Indeed there are two arrows of each nonzero step ±1, four quadratic words of each step ±2, and six legal zero-step pairs together with the vertex. K has multiplicities (8,2,4,4,2). The signed matrix is therefore −I₅, with determinant −1. A hypothetical positive weight assignment to the displayed arrows and outputs may even vary by sheet. Average it over the five translations. The resulting positive invariant weights still satisfy the equality of the weights in each mixed row, giving 2w_a=3w_b and 2w_b=3w_a. Thus this presentation admits no such positive weighting. This assertion concerns the displayed path coordinates.

The scalar path quotient of the dual obtained by setting all y,z to zero and imposing their differentials has no path of length ≥3. The legal pairs are all set to zero there. The only surviving two-letter types are ab and ba, and their only possible continued triples, aba and bab, both vanish by the mixed equations.

For a direct calculation of true Tor, retain only c_s and y_cc,s on the five sheets. Their differential is d y_cc,s=c_s c_(s+1). Killing all other letters defines a dg retraction onto this subalgebra. Indeed every other y resolves a quadratic containing a,b or d. Every ordinary cubic in the table uses a or b. Each quartic in the table contains an arrow other than c. Both terms of its representative therefore have zero image: if the other arrow is absorbed into its dimer, the corresponding y is discarded as well. The inclusion on the retained arrows gives the section.

In the target consider the closed degree-two classes represented by u_s, the lift starting at s of y_cc c+c y_cc. Its endpoint is s+3. Concatenate 5n successive composable copies, beginning at any s, to return to s. The term of typed word (c y_cc)^(5n) has coefficient one and contains no adjacent cc. Every boundary has coefficient zero at this word, since the differential replaces a y_cc by cc. The class survives in cohomological degree 10n in the full dual by the retraction, at each old diagonal and for every n≥1. The assigned two-degree source thus has infinite simple Tor. This calculation is for the displayed physical cocycle, and uses no conclusion about unspecified coefficients on the same cover.
