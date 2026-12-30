# A one-point submodule variety at a nonvertex

Date: 2026-09-28. Constructing author: `/root/paper_candidates`.
Evidence: complete elementary constructing argument, not independently
audited or owner-checked. Target eligibility and current-source comparison
are being screened separately by the lead. No computation is used.

## Recorded target and exact interpretation

The pre-existing ninth-campaign inventory
`.research-scratch/homological-implications/2026-09-27-ninth-campaign/papers/local-formal-conjectures.json`,
zero-based entry 60, records Jiarui Fei, *Combinatorics of F-polynomials*,
arXiv:1909.10151v3. In its source
`references/items/arxiv/1909.10151v3/source/Combinatorics-of-F-polynomials-07-31-21.tex`,
lines 790–792, formal `conj:onept` says: for a finite-dimensional Jacobian
algebra and M=Coker(delta), Gr_gamma(M) is a point if and only if gamma is
a vertex of N(M).

Here Coker(delta) is the cokernel of a general projective presentation
(lines 424–437); N(M) is the convex hull of dimensions of submodules
(lines 338–343); and Gr_gamma(M) is explicitly a variety parametrizing
subrepresentations (lines 323–326). The standing base field is C
(lines 310–314). General bound quivers may have oriented cycles
(lines 278–279). No nondegeneracy hypothesis on the potential appears in
the displayed conjecture or standing conventions.

The witness below addresses exactly that variety formulation. Its
natural quiver-Grassmannian **scheme** is nonreduced; it does not refute a
statement requiring that scheme to be a reduced point. The potential is
degenerate. Thus it also does not refute a restriction to nondegenerate
potentials. Both boundaries must accompany any use of the construction.

## Witness

Work over C. Let Q be the oriented triangle

    1 --a--> 2 --b--> 3 --c--> 1,

write paths in their traversal order, and set W=(abc)^3. Its cyclic
derivatives are

    partial_a W = 3bcabcabc,
    partial_b W = 3cabcabca,
    partial_c W = 3abcabcab.

Each is three times the unique path of length eight starting at its
specified vertex. If J denotes the arrow ideal, they therefore generate
J^8. The Jacobian algebra, whether formed from the ordinary or completed
path algebra, is

    A = C Q / J^8.

It is a connected, basic, 24-dimensional algebra: for each starting
vertex its nonzero path lengths are exactly 0,1,...,7.

Take right modules and put P=e_1 A. Let p_j be the path starting at 1 of
length j, for 0<=j<=7. Then these eight paths form a basis of P. Their
endpoint vertices, in order, are

    1,2,3,1,2,3,1,2.

Put t=a+b+c in A. Right multiplication by t acts by

    p_j t=p_(j+1) (0<=j<7),    p_7 t=0.

Consequently P is the cyclic C[t]-module C[t]/(t^8). Every A-submodule
of P is a C[t]-submodule. The latter are exactly the ideals
(t^r)/(t^8), 0<=r<=8. Conversely each corresponding tail

    P J^r = span_C(p_r,...,p_7)

is an A-submodule. This proves that the displayed tails are **all**
submodules of P, not merely all submodules in a chosen normal form.

In particular L=PJ^5 is the unique length-three submodule, and its
dimension vector is gamma=(1,1,1). Every submodule with dimension vector
gamma has total dimension three, so it equals L. Thus the algebraic
variety Gr_gamma(P) consists of one point, and as a reduced variety over
C is isomorphic to Spec C.

But PJ^2 has dimension vector (2,2,2), and the zero submodule has
dimension vector (0,0,0). Both vectors belong to N(P), and

    gamma = (1/2)(0,0,0) + (1/2)(2,2,2).

They are distinct, so gamma is not an extreme point of N(P).

Finally, choose delta=e_1 in the source's projective weight lattice.
Then PHom(delta)=Hom_A(0,P) is a one-point affine space. Its only
presentation is general in the source's exact definition, and its
cokernel is P. Thus the general-presentation hypothesis is satisfied
without an exceptional specialization.

This proves the asserted failure of the displayed variety conjecture.
Changing left/right convention merely replaces the oriented triangle by
its opposite and gives the same construction.

## Scheme boundary

The distinction above is material. A nonzero A-linear map

    L = span(p_5,p_6,p_7)  -->  P/L

is given by p_5 |-> [p_2], p_6 |-> [p_3], p_7 |-> [p_4]. The endpoints
match and the path actions commute. Thus Hom_A(L,P/L) is nonzero, and
the natural Grassmannian scheme has a nonzero tangent space at its sole
closed point. The source itself refers to the tangent-space formula
explicitly "as a scheme" at line 841, while its general definition
and conjecture use the variety. The construction is not a claim about
the reducedness of that scheme.

## Internal screen and scope

The PCR settled index, HI claim catalog, and exact author/title/label
search of thread records produced no matching closure or allocation for
this conjecture. The related cluster-monomial F-polynomial conjectures
are not selected. This target concerns generic module presentations,
unique submodules, and their dimension vectors; the example needs no
cluster algebra or mutation claim.

The elementary proof itself is complete. Whether the target's current
published formulation retains this exact scope, and whether a prior
matching resolution exists, remain the separate source-status screen.

## Source-scope clarification (same-day constructing-author check)

The full source contains no occurrence of "nondegenerate" or
"non-degenerate", and no standing restriction on potentials beyond the
finite-dimensional Jacobian hypothesis in this conjecture. Its primary
MSC is 16G20 (source line 133); the abstract explicitly studies modules
over arbitrary finite-dimensional basic algebras (line 140). The
introductory restatement of this particular conjecture at line 192 again
requires just Jacobian algebras and general-presentation cokernels.
The separate cluster-monomial conjecture is introduced at lines 203–207
and is not our target. The mutation-reachable examples beginning at
lines 1089–1095 do not supply a standing assumption for the earlier
conjecture. No discussion of the present cyclic truncated example, or
an exclusion of uniserial/projective modules, was found.

Our interpretation is therefore the printed variety statement for all
finite-dimensional Jacobian algebras. We do not infer that its author
intended either a nondegenerate-potential restriction or a scheme-point
restriction. If a current/published source adds either restriction,
this witness must be recorded only against the older formulation.
