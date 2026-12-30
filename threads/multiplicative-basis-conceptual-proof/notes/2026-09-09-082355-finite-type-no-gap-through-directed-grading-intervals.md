Date: 2026-09-09T08:23:55+09:00
Agent: Codex
Status: proved/agent; fresh independent correctness and dependency audit passed

# Finite-type no-gap through a directed grading cover

Work over an algebraically closed field k of arbitrary characteristic. Modules
are finite-dimensional right modules. Composition length is denoted by l.

## The theorem

If a finite-dimensional representation-finite k-algebra A has an indecomposable
of composition length d>1, it has an indecomposable of length d−1. More
precisely, after making A basic, each indecomposable dimension vector v admits
an indecomposable dimension vector v−e_i for some i with v_i>0. This asserts
existence of a module of that vector, not a submodule or quotient of the
particular original indecomposable.

The external structural input is the associated-grading and abelian-realization
part of Iyama's tau-category theory already used in the conceptual basis proof.
The elementary geometric inputs are that r equations in affine N-space have
every component of dimension at least N−r, and the dimension formula for an
algebraic group orbit. No no-gap, accessibility, or simple-plus-indecomposable
theorem is assumed.

## 1. The graded companion preserves all dimension vectors

Make A basic by Morita equivalence, which preserves composition length.
Put E=ind(mod A), let J be its categorical radical, and put C=gr_J E.
There are finitely many indecomposables and J is nilpotent. The graded category
C has the same objects and finite Hom spaces, with degree-zero part consisting
of the scalar identities.

Iyama's associated-grading theorem preserves the strict tau-category structure
and the objects of its left and right tau-sequences. The original function
l(X) is additive on nonboundary meshes, with positive right defect exactly at
projectives and positive left defect exactly at injectives. Consequently the
abelian-realization theorem applies to add C, and its projectives are the
original projective labels P_i. Projective evaluation identifies add C with
mod A0 for its basic projective endomorphism algebra A0.

For every object X put X0(i)=C(P_i,X), with its grading. Full faithfulness of
evaluation gives

    Hom_A0(X0,Y0)_r = C(X,Y)_r.

These are all indecomposable A0-modules. Moreover

    dim_k X0(i) = sum_r dim_k J^r(P_i,X)/J^(r+1)(P_i,X)
                = dim_k Hom_A(P_i,X) = dim_k X e_i.

Thus the object correspondence preserves every labelled dimension vector and
its multiplicity, not only total composition length. It uses the categorical
radical, not an ordinary radical splitting. It requires no isomorphism A≅A0.

The normalized graded modules X0 satisfy

    Hom_A0(X0,Y0)_r=0 for r<0;
    Hom_A0(X0,Y0)_0=k if X=Y and 0 otherwise.

This step precedes scalar normalization, the ray comparison, ADE correction
calculations, and every characteristic-two marking construction.

Source interface: [COMPLETE-PROOF.md](../COMPLETE-PROOF.md), Part A §7, up to the abelian realization
and before the concluding normalization; Iyama, Tau-Categories I, Theorem 5.2;
Iyama, The relationship between homological properties and representation
theoretic realization of artin algebras, arXiv:math0307392v1, Theorem 3.3,
(5)⇒(3),(6). The actual projective evaluation is also written in
[the projective-evaluation note](2026-09-07-151801-projective-ray-comparison-without-zero-detection.md), §§1,6.

## 2. A finite interval of the grading cover is representation-directed

Every finite-dimensional graded A0-module decomposes as a sum of grading
shifts of the normalized X0. Here is the argument. Let Z be indecomposable
in the graded category and decompose it ungraded into normalized indecomposables.
The splitting of its identity is a finite sum of compositions f_i g_i through
these modules. Take homogeneous degree-zero components:

    1_Z = sum_(i,r) (f_i)_r (g_i)_(-r).

End_gr(Z) is local, by Fitting's lemma. One summand of this finite sum is a
unit. It makes Z a graded direct summand of a shift of one X0. Since X0 is
ungraded indecomposable, Z is that whole shift. Conversely every shift of X0
is graded indecomposable. In particular forgetting grading preserves
indecomposability here.

Choose integers p≤q. The finite grading-cover algebra B_[p,q] has primitive
vertices (i,a), p≤a≤q, and the homogeneous degree-r part of A0 goes from
grade a to grade a+r. Its multiplication is that of A0 wherever the grades
lie in the interval. Modules are exactly graded A0-modules supported in this
interval. Positivity of the algebra grading makes interval truncation valid:
a composition with both end grades in the interval has its intermediate
grades there as well. There are finitely many vertices and Hom spaces.

Its indecomposables are precisely the shifts X0<s> that fit in the interval.
There are finitely many. With shift convention (X<s>)_a=X_(a−s),

    Hom_gr(X0<s>,Y0<t>) = Hom_A0(X0,Y0)_(s−t).

Any nonzero nonisomorphism between indecomposables therefore has s>t.
There is no cycle of such maps: B_[p,q] is representation-directed.

Choose the interval to contain the support of the normalized module under
consideration. Forgetting grading preserves indecomposability and total
dimension, and sums dimension-vector coordinates over the grade fibres.
No universal-cover theorem or free fundamental group is used.

In fact choose one interval containing all the finitely many normalized X0.
Then the forgetful functor mod B_[p,q]→mod A0 is exact and faithful, is
dense on objects, and preserves indecomposability and total dimension.
Density follows by giving each indecomposable summand its normalized grading.
This stronger construction still requires no identification of A with A0.

## 3. A sincere directing module gives a small homological bound

Let B be a finite-dimensional basic representation-directed algebra and let
U be a sincere indecomposable, meaning Ue_i≠0 at every primitive vertex.
Then

    gldim B≤2,   pdim U≤1,   End_B(U)=k,   Ext^1_B(U,U)=0.

Use the elementary projective-dimension criterion

    pdim V≤1  iff  Hom_B(DB,tau V)=0.

For completeness, start with a minimal projective presentation
P1→P0→V→0. The definition of tau=DTr gives tau V=ker(nu P1→nu P0).
The natural identifications Hom_B(DB,nu P_i)≅P_i, for projective P_i,
identify Hom_B(DB,tau V) with ker(P1→P0). This proves the criterion.

For every indecomposable projective P and injective I, sincerity gives
nonzero maps P→U and U→I. If pdim U>1, choose a nonzero map I→tau U.
Together with the two arrows in any middle summand of the almost split
sequence ending at U, this gives a cycle

    U → I → tau U → Z → U.

Isomorphisms in the displayed chain may be suppressed; the almost split
arrows are nonisomorphisms, so a directed cycle remains. This is impossible.

More generally let V be an indecomposable submodule of a projective module.
Some component V→P of its inclusion is nonzero. If pdim V>1, the same
criterion gives I→tau V≠0 and the cycle

    U → I → tau V → Z → V → P → U,

again impossible. Every indecomposable summand of any first syzygy is such
a submodule, so its projective dimension is at most one. Thus gldim B≤2.

A radical endomorphism of U would already be a directed cycle, so End(U)=k.
Also Hom(U,tau U)=0 by the almost split path tau U→Z→U. The ordinary
Auslander–Reiten formula gives Ext^1(U,U)=0. Since pdim U≤1, Ext²(U,U)=0.

For an arbitrary indecomposable U over a representation-directed algebra,
replace the algebra by its quotient by the ideal generated by the primitive
vertices outside supp U. Its module category embeds fully and exactly in
the original one, so it remains representation-directed and U becomes
sincere. This is a quotient, not induction from a possibly nonconvex corner;
it preserves composition length and the retained dimension coordinates.

## 4. Unit roots can be shortened and are realized

Let B be the sincere-support quotient from §3. Its ordinary quiver has no
oriented cycles. Let a_ij be its arrow counts and r_ij its minimal relation
counts. Set

    q(v)=sum_i v_i² − sum_(i,j) a_ij v_i v_j
                      + sum_(i,j) r_ij v_i v_j.

The standard beginning of the minimal projective resolutions of the simples
identifies a_ij with the appropriate Ext¹ dimensions and r_ij with Ext²
dimensions. Since gldim B≤2, bilinearity on the Grothendieck group gives

    q(dim V)=dim End(V)−dim Ext¹(V,V)+dim Ext²(V,V).

Consequently q(dim U)=1 by §3. Since the quiver is acyclic, q(e_i)=1.

The following elementary orbit count proves both weak positivity and root
realization. For a nonzero dimension vector v, put g=sum_i v_i². The affine
representation variety has sum a_ij v_i v_j coordinates and is cut out by
at most sum r_ij v_i v_j equations, so its dimension is at least g−q(v).
It has finitely many base-change orbits because B is representation-finite.
Each orbit has dimension g−dim End(V)≤g−1. Hence q(v)≥1. If q(v)=1,
some orbit has dimension g−1, so its module has End(V)=k and is indecomposable.

Put b(v,w)=q(v+w)−q(v)−q(w). Let v be a root with |v|>1. For each
i with v_i>0 the vector v−e_i is nonzero, so

    b(v,e_i)=q(v)+q(e_i)−q(v−e_i)≤1.

But sum_i v_i b(v,e_i)=2q(v)=2. Thus one of these integers is positive,
hence is one. For that i, q(v−e_i)=1. The orbit count supplies an
indecomposable of dimension v−e_i. Inflating it from the support quotient
proves no-gap for the representation-directed algebra.

The root deletion is elementary. The orbit-count argument is also the one
in Bongartz, Algebras and quadratic forms, J. London Math. Soc. (2) 28 (1983),
461–469, §2.1. It is reproduced here rather than importing a root
classification or his no-gap theorem. No geometric assertion that the
new module is a submodule or quotient of U is required.

## 5. Assembly and exact scope

Start with X over basic A. Transfer its dimension vector to X0 over A0
by §1, and regard X0 as a module over a finite grading-cover interval by §2.
Apply §§3–4 there to obtain an indecomposable whose vector differs from
that of X0 by one graded primitive coordinate. Forget grading. It remains
indecomposable, and its A0-vector is dim X−e_i for the underlying vertex i.
The inverse object correspondence in §1 gives an indecomposable A-module
of that vector, hence of length l(X)−1. Morita transport proves the stated
composition-length theorem for nonbasic algebras.

The argument is characteristic-independent. It does not use the new
characteristic-two correction analysis or normed basis construction, nor any
identification of A with its graded companion. Its structural cost is the
graded abelian-realization theorem. Its remaining inputs are ordinary AR
theory, elementary projective presentations, and the two dimension facts for
affine varieties and algebraic group orbits used in §4.

## 6. The representation-infinite boundary

The directed grading-cover step requires normalized indecomposables with no
negative Hom degrees and only scalar degree-zero endomorphisms. Positive
grading of the algebra alone does not supply this condition.

For a concrete obstruction, give both arrows of the Kronecker algebra degree
one. The module with source and target k² and maps I and N, where N is the
nonzero square-zero 2×2 Jordan block, is indecomposable: its endomorphism ring
is the centralizer of N, namely k[N]. Place its source in grade zero and
target in grade one. The nonzero radical endomorphism (N,N) has degree zero.
Thus the finite grading interval already contains a nondirected
indecomposable. Indeed this interval contains the entire Kronecker module
category. The argument above cannot be extended merely by grading a
minimal representation-infinite algebra.

Conditionally, a length-preserving construction from representation-directed
finite algebras with indecomposable lengths unbounded, preserving
indecomposability of the shortened modules, would give all lengths by §§3–4.
Our finite-type realization supplies such a construction only at its stated
finite-type scope. It does not establish the required exhaustive alternative
for minimal representation-infinite algebras, and it does not construct BT II
parameter families.

## Audit and canonical implications

The [fresh independent audit](2026-09-09-082355-independent-audit-of-finite-type-no-gap.md) passed the complete finite-type
argument, the common-interval strengthening, and the corrected Kronecker
boundary. It inspected the used Iyama proof branches and the elementary
quadratic-form argument at the scopes recorded there. This is a new proof
record of a known theorem, not a novelty claim or owner verification.

The initial no-gap goal is complete in every characteristic: no characteristic-two
restriction was needed. The reusable result is the finite directed grading
interval and dimension-vector transport. The next program frontier is
consecutive-length construction at the representation-infinite boundary.
The full no-gap theorem and BT II are not proved by this note.

Literature comparison used Bongartz, *Indecomposables over representation-finite
algebras are extensions of an indecomposable and a simple*, Math. Z. 187
(1984), 75–80, DOI 10.1007/BF01163167, as a comparison source only.
Its simple-extension theorem, covering reduction, tilted-algebra input and
geometric extension realization are not imported. The forward-citation
lookup `uv run python tools/reference_citations.py doi:10.1007/BF01163167 --json`
completed both enabled providers and returned twelve distinct records; this
was a literature check, not evidence of novelty.
