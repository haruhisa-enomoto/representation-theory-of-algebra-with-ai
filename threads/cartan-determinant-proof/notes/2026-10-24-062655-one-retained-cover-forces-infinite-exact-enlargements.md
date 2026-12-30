# One retained cover can force an infinite exact category

Date: 2026-10-24T06:26:55+09:00
Agent: /root/field_reductions (construction); /root (promotion)
Strongly connected source example: supplied by /root from the existing
Happel record, with that provenance retained.
Status: proved/agent; not independently audited or owner-checked.

This note tests two proposed weakenings of the finite torsionfree-class
construction in Claim 89. The first keeps only selected source covers
as conflations in a finite full exact category. The second allows extra
projective-boundary objects in a finite strict tau-category. Both have
an obstruction already for the supplied eight-dimensional, two-simple
algebra of global dimension three. The obstruction uses an explicit
pushout tower, not a determinant calculation.

A separate corner lemma identifies the actual homological condition
needed to eliminate extra projective objects when an enlargement does
have finite global dimension.

## 1. Pushouts of a retained ordinary cover

Let A be a finite-dimensional algebra over any field. Let C be a full
additive subcategory of mod A, closed under isomorphisms and summands.
Suppose C has a Quillen exact structure whose conflations are ordinary
short exact A-module sequences. No closure under all ambient extensions
is assumed.

Suppose C contains an ordinary projective-cover conflation

    0 -> K --i--> P --pi--> M -> 0,               (1)

where P is A-projective. Then, for every N in C, every ambient extension
of M by N is represented by a conflation in C. In particular, every
middle term of such an extension belongs to C.

To prove this, choose an ambient extension

    0 -> N -> E -> M -> 0.

Projectivity of P gives a lift P->E. Its restriction to K factors
through N, giving a map h:K->N. The extension is isomorphic to the
ordinary pushout of (1) along h, whose middle module is

    E_h=(P direct_sum N)/{(i(x),-h(x)):x in K}.    (2)

Because C is full, h is a morphism in C. Quillen's pushout axiom
produces a pushout conflation in C with end terms N and M. Its middle
term is also E_h as an A-module. Indeed the commuting maps induce an
ambient map from (2) to that middle term; it is the identity on both
end terms, hence an isomorphism by the short five lemma.

Thus restricting the exact structure does not restrict these extension
classes once their ordinary cover is retained. If ordinary covers of
every object of C are conflations, C is closed under all ambient
extensions between its objects.

There is also an immediate boundary consequence. If ordinary covers
of all objects of C are conflations, then every relative projective
object of C is A-projective: its ordinary cover must split. Conversely
every A-projective in C is relative projective. Therefore extra
relative projectives require dropping at least their own ordinary
cover conflations.

## 2. A single cover forces all Jordan lengths in the cyclic example

Use the supplied Happel algebra with right-module convention:

    1 --a1,a2--> 2 --b--> 1,
    a1 b=0,       b a2=0,

with paths in traversal order. The existing record establishes that
this algebra has dimension eight and global dimension three. Its
ordinary quiver is strongly connected. Those source facts are imported
with /root's provenance; they are not independently rechecked here.

Write P_i=e_i A and let

    M=bA=rad P2.

The supplied module and its cover are

    dimvec M=(1,1),   a1=1, a2=0, b=0,
    0 -> P2 --i--> P1 --pi--> M -> 0,             (3)

where i(e2)=a2 and pi(e1)=b. This is the ordinary cover sequence of
the first syzygy M of the simple S2.

For l>=1 let R_l have k^l at each vertex, with

    a1=I,       a2=J_l,       b=0,

where J_l(e_j)=e_(j+1) for j<l and J_l(e_l)=0. These satisfy the
displayed relations. An endomorphism has the same matrix at both
vertices because a1=I, and it must commute with J_l. Hence

    End_A(R_l)=k[J_l] ~= k[t]/(t^l).

Thus R_l is indecomposable, over every field. Their dimensions 2l
are distinct. We have R_1=M and exact sequences

    0 -> R_l -> R_(l+1) -> M -> 0,               (4)

where the submodule uses the span of e2,...,e_(l+1) at both vertices.

The sequences (4) are explicit pushouts of the single retained cover
(3). Define h_l:P2->R_l by sending e2 to the first Jordan basis vector
at vertex 2. Then h_l(b)=h_l(ba1)=0 because b acts as zero. In (2),
the relation identifies a2 with that first Jordan vector and kills
a2b and a2ba1. At vertex 1 the resulting basis consists of the new
generator e1 of P1 and the l old vectors; at vertex 2 it consists of
a1 and the l old vectors. The action of a1 identifies these bases,
the action of a2 sends the new vector to the first old vector and
then follows the old Jordan chain, and b acts as zero. The pushout
is therefore exactly R_(l+1).

Consequently:

**No finite full C containing (3) can carry an inherited Quillen
exact structure in which (3) is a conflation.**

Starting from R_1=M, the pushout axiom forces R_2, then R_3, and
inductively every R_l. This uses only one retained cover, not all
source covers and not an imposed closure under arbitrary extensions.

In particular, a finite full exact category cannot retain the first
two source-cover steps of the minimal resolution of S2 in this
example. The obstruction occurs for a strongly connected algebra of
finite global dimension; it is not caused by a triangular decomposition.

## 3. Extra projective boundaries do not avoid strict-tau rigidity

Let C be a finite full additive subcategory of mod A containing A.
Choose Gamma with proj Gamma equivalent to C. If C is a strict
tau-category, then C is closed under ambient kernels of morphisms
between its objects and under ambient extensions.

This is a direct application of Iyama's realization lemma, not an
assumption that the original A-projectives are the only tau-projective
objects. The original inclusion C->mod A gives a fully faithful
realization of proj Gamma, and its image contains A. Strictness means
that Gamma satisfies global dimension at most two and the two-sided
(2,2)-condition. Iyama's Lemma 2.3 applies to every such realization
and concludes that its image is closed under kernels and extensions.
It does not require the realization to be minimal.

Apply this to the algebra in Section 2. If C contains A and S2,
kernel closure gives

    ker(P2->S2)=M in C.

Extension closure then forces every R_l by (4). Hence:

**There is no finite full strict tau-category inside mod A that
contains A and S2 for this source algebra, even when additional
tau-projective boundary objects are allowed.**

The same conclusion holds if one directly requires M instead of S2.
Thus a strict-tau enlargement retaining these source probes cannot
be made finite simply by adding projective-boundary objects. One
must change the retained probes, the full embedding, or the kind of
additive/homological comparison used after grading.

This is stronger than the earlier torsionfree-class obstruction in
the indicated direction: no submodule closure is assumed, and extra
boundary objects are explicitly permitted. It does not prohibit
arbitrary finite full categories with successful graded corners.

## 4. An actual homological test for eliminating extra projectives

Let R be a finite-dimensional algebra of finite global dimension r,
let e be a nonzero idempotent, and set B=eRe. Regard eR as a left
B-module. Then

    gldim B<infinity  iff  pd_B(eR)<infinity.       (5)

If c=pd_B(eR)<infinity, one has the explicit bound

    gldim B<=r+c.                                 (6)

The forward implication is immediate. For the reverse implication,
take any finite left B-module X and form the ordinary induced module

    N=Re tensor_B X.

There is a canonical isomorphism eN~=X. Choose a projective R-resolution
of N of length at most r, and apply the exact restriction functor e(-):

    0 -> eQ_r -> ... -> eQ_0 -> X -> 0.            (7)

Each term eQ_i belongs to add(eR), so has B-projective dimension at
most c. Resolving these finitely many terms and applying the usual
comparison/horseshoe construction gives a B-projective resolution of
X of length at most r+c. Equivalently, dimension shifting in (7)
gives Ext_B^n(X,-)=0 for n>r+c. This proves (5)--(6).

If e selects the original projective objects in an enlarged algebra R,
then eR is the sum of the original B-projectives and the restrictions
of all extra R-projectives. Thus (5) reduces elimination of the extra
boundary to a finite list of actual projective-dimension problems.
It is not enough that the corresponding ungraded source A-modules
have finite projective dimension: after radical grading, these are
new B-modules with new kernels.

The construction (7) uses an ordinary induction module followed by
an actual R-projective resolution. It does not identify the derived
kernel of restriction with the derived category of R/ReR, and does
not assume a homological idempotent ideal or a derived recollement
by that ordinary quotient. No determinant or Euler-form argument
substitutes for the finite projective dimensions in (5).

## 5. Source locators, provenance, and remaining scope

The pushout obstruction, its exactness argument, and the explicit
maps h_l are new constructing-agent arguments. The cyclic source
and its stated global dimension were supplied by /root from

    threads/cartan-determinant-proof/notes/
    2026-10-24-053139-selective-rees-repair-and-necessary-terminal-torsion.md,

in its Scope barrier section. The all-l Jordan family was supplied
by /root as the useful strengthening; its displayed endomorphism
calculation and pushout realization are included here.

For the strict-tau realization assertion, the primary source is
Osamu Iyama, *The relationship between homological properties and
representation theoretic realization of Artin algebras*,
arXiv:math/0307392v1, published Trans. Amer. Math. Soc. 357 (2005),
709--734, DOI 10.1090/S0002-9947-04-03482-8.

Local TeX:
`references/items/arxiv/math0307392v1/source/TAU4new.tex`.
Theorem 2.1, lines 451--466, identifies strict tau-algebras with the
global-dimension-two/two-sided-(2,2) condition. Definition 2.2,
lines 473--476, permits any fully faithful realization containing
the target regular module. Lemma 2.3, beginning at line 508, proves
kernel and extension closure for this realization. In the published
prepared text the lemma is on page 717, under Section 2.3. This is
the exact scope used in Section 3; minimality is not among its
hypotheses. Passing to opposite algebras handles the right-module
convention of Section 2.

The local catalog and source had already been checked for Claim 89.
The source statement is used here for a new application, not as an
independent audit of that claim. No computation or data files were used.

The completed conclusions are obstructions to the two specified
category constructions and the conditional finite test (5). They
do not rule out a universal finite repair using different covers,
different kernels, and a homological certificate outside those
category assumptions. No general finite repair theorem is asserted.

## Canonical implications

Claim 90 records the retained-cover and strict-tau obstructions. They
exclude these two finite exact-category replacements for Claim 89's
finite torsionfree hypothesis, even for a strongly connected source.
Section 4 retains a separate conditional test for an idempotent corner;
ordinary source projective dimension does not discharge that test.
