# The ring of splittings and its two coherent Grothendieck groups

Date: 2026-12-14T11:48:48+09:00
Agent: Codex /root
Status: proved/agent. No independent audit or owner check.

Work over ℂ. Let A be basic and (C,V) a complete hereditary pair in
finite left modules, with basic core T, B=End_A(T)^op, p=s(A), i=s(B).
Take an [exact special preenvelope](2026-12-12-065537-exact-approximation-functors-and-morita-type.md)
0→Id→E→H→0 with E valued in V and H valued in C. Use the same
symbols for the bimodules of the tensor functors. Write η:A→E for
the natural injection. Define

    S = T_A(E) / (η(1)−1),

where T_A denotes the ordinary tensor algebra. This is usually an
infinite-dimensional algebra. We have the following integral
identifications, with G₀ taken on finitely presented modules and K₀
on finitely generated projectives.

    S is left and right coherent.
    G₀(S) ≅ G₀(A),             G₀(S^op) ≅ G₀(B^op),
    K₀(S) ≅ K₀(C).

Here the left-hand conventions are used on every ring, so G₀(S^op)
uses right S-modules. The first and third isomorphisms come from the
same induction functor. In particular the left Cartan map of S is
inclusion on exact classes K₀(C)→G₀(A). The three ranks are p,i
and (p+i)/2. The right Cartan map is similarly described by the dual
counterpart pair.

A finite left A-module underlies a left S-module exactly when it is
in V. A finite X belongs to C exactly when S⊗_A X is projective over S.
There is a path algebra F on p vertices inside S such that S is finite
projective as a left F-module. Under the above identifications restriction
of projectives to F is the ordinary dimension-vector map.

## A normal form

The following argument uses just that E and H are finite right
projective over A. Write D₀=⊕ ℂe_j for the vertex subalgebra and
J=rad A. Choose D₀-bilinear lifts of W=H/HJ to E. On right modules,
compatibly with the left vertex decomposition,

    E = η(A) ⊕ (W⊗_(D₀) A).

This follows by projectivity and the isomorphism on tops for H.
With F the tensor algebra of W over D₀ the multiplication map

    F ⊗_(D₀) A → S

is a vector-space isomorphism, left F-linear and right A-linear.
To check this, move coefficients past one letter by expanding a w
in the displayed decomposition of E, replacing η(b) by b. This
spans S. For independence one can act on the proposed normal words.
On the empty word with coefficient b, let a act by ab. Recursively,
on w v, if a w=η(b)+Σ w_j b_j, set

    a · (w v) = b · v + Σ w_j (b_j · v).

These maps respect vertex balancing. They give an A-action by induction
on the word length, since expanding a'(a w) in E is the expansion of
(a'a)w. Together with left concatenation by the letters they define a
bimodule map E→End_ℂ(F⊗_(D₀) A) sending η(1) to the identity, by the
same rule. Acting on the empty word with coefficient 1 recovers every
normal word. This proves independence.

In the filtration by number of letters the associated graded algebra
is T_A(H). Indeed the natural homogeneous surjection from it is
bijective in each degree by the normal form and H≅W⊗_(D₀) A on the
indicated sides. In particular S is right A-projective, and finite
projective on the left over F.

## Coherence and presentations

Here are details for arbitrary finite W, allowing oriented cycles and
sinks. A finitely generated left submodule of a finite free path-algebra
module is finite projective. Use a word order by length then
lexicographic order with the module position as final tie-breaker,
compatible with prefixing by the same path. Take homogeneous vertex
components of the generators. If a leading monomial is a left multiple
of another, subtract the corresponding multiple to reduce it, deleting
zeros. This terminates by descent in the finite initial segments of
the order. The remaining generators freely generate copies of F e_j
since all their leading monomials have disjoint sets of left multiples.
The same reasoning works inside a finite sum of F e_j. In particular
F is coherent and every finitely presented F-module has a finite
projective resolution of length at most one. Its G₀ and K₀ are the
free group on the vertices, with independence by taking tops of
projectives modulo positive paths.

Kernels between finite free S-modules are finitely generated over F,
since the modules restrict to finite projectives over F. This proves
left coherence. An S-module is finitely presented over S if and only
if it is so over F. In the reverse direction take a finite free
S-surjection and use coherence of F on its kernel.

For such an S-module M choose the increasing filtration M_n induced
by a finite free S-surjection, with M_(−1)=0. It is by finite A-modules.
For all large n multiplication gives an isomorphism

    H⊗_A (M_n/M_(n−1)) → M_(n+1)/M_n.                          (1)

Indeed as an F-module the presentation has finitely generated kernel
in the normal words, and the word reduction just proved supplies a
finite list with disjoint leading multiples. Monomials not among those
multiples freely span the quotient as a vector space by division and
independence of leading terms. Above the maximum leading length, a
word survives exactly when its suffix obtained by removing its first
letter survives. This proves (1) since H is W⊗_(D₀) A as a right module
with left vertex action. The filtration used by the word argument is
exactly the quotient filtration just defined.

For n sufficiently large there is an exact sequence

    0 → S⊗_A H⊗_A M_(n−1) → S⊗_A M_n → M → 0,                 (2)
    s⊗ē⊗m ↦ s e⊗m − s⊗e m.

The last map is evaluation. The difference is independent of the lift
of ē to E and is balanced. To check exactness, filter the middle term
by word degree d, the first term by word degree d−1 and the last
by M_(n+d), starting with M_n at d=0. In degree zero the map to
M_n is the identity. In degree d≥1 the first graded map is inclusion
of H^d⊗M_(n−1) into H^d⊗M_n, with powers taken over A. Its cokernel
maps isomorphically to M_(n+d)/M_(n+d−1) by (1) and right flatness.
Exactness follows by finite descent on each element's degree.

## Two induction statements

Left S-modules are left A-modules M with an A-linear retraction
E M→M of η_M, by the definition of the tensor algebra. For finite
modules this is equivalent to membership in V, since H M is in C.
All choices of retraction are allowed.

Write L X=S⊗_A X. It is exact in X and takes finite modules to
finitely presented ones. For X in C take a finite projective
presentation 0→X₁→P→X→0 with X₁ in C. The map X→E X lifts to
X→E P since E X₁ lies in V. Composing with the action on L P
after induction gives a section of L P→L X, by the relation η(1)=1.
Conversely, if L X is projective then for each V₀ in V give it a
splitting action. Induced projective resolutions give

    Ext¹_A(X,V₀) ≅ Ext¹_S(L X,V₀) = 0.

This proves the projectivity test without needing a statement about
infinite cotorsion pairs.

Sequence (2) shows that G₀(A)→G₀(S) is onto. Restriction to F
followed by the vertex coordinates above takes L X to the class of
F⊗_(D₀) X, precisely the dimension vector of X. This gives injectivity.
If M is projective, (2) splits and its first term is projective since
H takes values in C. Thus L M_n is projective, so M_n is in C.
This proves surjectivity of K₀(C)→K₀(S). Pairing the induced projectives
against arbitrary finite S-modules via dimension of Hom recovers the
perfect [pairing with V](2026-10-21-005957-perfect-hom-pairing-and-exact-ranks.md).
It follows that this induction is also injective.

## The other side

Put U=Hom_A(T,E(A)), W'=U⊗_A T and μ:B→W' as in the
[dual preenvelope argument](2026-12-14-113207-trace-spaces-on-the-core-and-the-injectives.md).
Use

    S' = T_B(W') / (μ(1)−1).

On right B-modules the pointed bimodule W' gives an exact special
preenvelope for (DZ,DY), where (Y,Z) is the counterpart over B.
The earlier proof of left coherence and both inductions therefore
applies to (S')^op over B^op.

In fact S and S' are Morita equivalent via L T. This is a finitely
generated projective generator, since inducing a conflation
A→T₀→X with T₀ in add T and X in C exhibits S as a summand of L T₀.
We have

    S⊗_A T ≅ T⊗_B S'.

Indeed E=T⊗_B U so E⊗_A T=T⊗_B W', and under these identifications
η T=T μ by evaluation on T. In every tensor length the two spaces
identify, and all insertions of the point agree by moving the chosen
T factor to the corresponding position. Hence the identifications
pass to the quotients by the relations, with the two actions commuting.
As a left B-module S' is a sum of projectives by the opposite normal
form. Full faithfulness of T⊗_B− on projectives, extended to direct
sums using finite generation of T, gives

    End_S(L T) ≅ Hom_A(T,T⊗_B S') ≅ S'

as vector spaces. The isomorphism from S' is precisely right
multiplication on L T, so it identifies S' with the opposite endomorphism
ring. This proves the asserted Morita equivalence and the right-hand
conclusions.

## Canonical implications

For this class of coherent rings, equality of left and right G₀ ranks
is equivalent to resolving PIC over ℂ. One universal inequality suffices
by passing to the counterpart. Equivalently it suffices to prove that
restriction of projectives to the indicated path algebra is rationally
injective on K₀ when the ambient Cartan is nonsingular, by the
[normalization](2026-12-14-110311-cartans-of-an-unequal-pair-and-a-graded-exponent.md).
No such injectivity is assumed here.
