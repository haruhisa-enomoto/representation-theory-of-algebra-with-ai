# Independent audits of the fixed-algebra Grothendieck-rank theorem

Date: 2026-09-11T08:54:19+09:00
Agent: /root, compiling the attributed reports below
Status: proved/agent; both complete audits PASS without repair

Audited theorem: [2026-09-11-085419-large-grothendieck-ranks-over-a-fixed-selfinjective-algebra.md](2026-09-11-085419-large-grothendieck-ranks-over-a-fixed-selfinjective-algebra.md). The subsequent prior-literature correction concerns target eligibility, not correctness; see [2026-09-11-085419-iyama-yang-rank-bound-already-follows-from-xi-zhang.md](2026-09-11-085419-iyama-yang-rank-bound-already-follows-from-xi-zhang.md).


---

## First full independent proof audit

# Iyama–Yang rank conjecture: third independent proof audit

Date: 2026-09-11T08:42:31+09:00
Agent: /root/dell_generator_cogenerator
Status: proved/agent; independent audit PASS. Scratch only.

The candidate was selected by /root/last_layer_audit; /root independently
developed the Grothendieck-group argument and the explicit dg map below.
This audit verifies the complete mathematical argument, including the
strict dg calculation. Literature eligibility and novelty are being checked
separately by the selecting agent.

## 1. Exact target and algebra

Iyama–Yang, arXiv:1408.2678v5, source lines 2024–2028, conjecture that no
thick subcategory T of Db(mod A), containing Kb(proj A), has free abelian
K0(T) of rank larger than the number of simple A-modules. There is no
admissibility, silting-generator, or finite-global-dimension qualification.

Work over k=C and take q=2. More generally the proof needs q of infinite
multiplicative order. Put

    S=k<x,y>/(x²,y²,xy+qyx),  z=yx.

This is four-dimensional, split local and selfinjective. Indeed the
coefficient of z defines a nondegenerate associative bilinear form: 1 and
z pair, while xy=−qz and yx=z give a nonsingular pairing on kx+ky.
In particular S has exactly one simple module.

For t nonzero let C(t) have basis e,f and actions xe=tf, ye=f, xf=yf=0.
All modules in the proof are LEFT S-modules; right multiplication on S
therefore gives left-linear maps. Endomorphism algebras use ordinary
composition.

## 2. All-degree stable Hom, independently calculated

A map C(u)→C(v) has the form

    e↦a e+b f, f↦a f, with a(u−v)=0.

Every map C(u)→S is a linear combination of

    j_u(e)=x−(u/q)y, j_u(f)=z,
    s_u(e)=z, s_u(f)=0.

Composing with an arbitrary S→C(v), the second map gives zero and the
first gives a multiple of the socle map e↦f with coefficient v−u/q.
Consequently stable Hom(C(u),C(v)) has dimension one exactly when
v=u or v=u/q, and is zero otherwise. This includes all maps through any
finite projective because every such projective is a sum of copies of S.

The exact sequence

    0→C(qt)→S→C(t)→0

has left map e↦x−ty, f↦z and quotient sending 1↦e. Thus, in the stable
category, C(t)[n] is isomorphic to C(q^(−n)t) for EVERY integer n. Hence

    stable Hom(C(t),C(t)[n]) = k for n=0,1, and 0 otherwise.

The identity is the degree-zero generator. The degree-one generator is
the socle map C(t)→C(t/q), which does not factor through a projective.
No finite Ext prefix is used here.

## 3. Strict dg formality, with the shift sign checked

Use the complete acyclic cochain complex P(t) with

    P(t)^i=S, d^i=r_(x−q^(−i)t y), for every integer i.

Here r_a(s)=sa. Composing consecutive differentials gives zero because

    (x−q^(−i)t y)(x−q^(−i−1)t y)=0.

Each image and kernel has dimension two and they agree. Every component
is finitely generated projective; selfinjectivity makes this a totally
acyclic complete resolution. Also coker d^0=C(t).

In the usual dg endomorphism algebra of P(t), define a degree-one element

    f^i=q^(−i) r_y : P(t)^i→P(t)^(i+1).

The component of its differential is

    (df+fd)^i=d^(i+1)f^i+f^(i+1)d^i
             =(q^(−i)−q q^(−i−1)) r_z=0.

Moreover f²=0 literally, since y²=0. Therefore there is a strict unital dg
algebra map

    E=k[ε]/(ε²), |ε|=1, dε=0  → End_dg(P(t)),  ε↦f.

Under the equivalence from complete resolutions to stable modules, f
corresponds to P(t)→P(t)[1]. The differential of P(t)[1] is −d^(i+1),
as required by the cocycle equation above. On cokernels the induced map
is f^1, namely e↦q^(−1)f from C(t) to C(t/q). It is nonzero stably by §2.
The dg map is consequently a quasi-isomorphism: it is an isomorphism in
degrees zero and one, and both cohomologies vanish in every other degree.

This avoids any reliance on an unproved inference from Ext dimensions to
formality. The standard equivalence between complete resolutions and
stable modules also rules out extra cohomology from the infinite product
appearing in the dg endomorphism complex.

## 4. The small thick category has K0=Z

Let D=thick_stable(S)(C(t)). Derived Morita for an algebraic triangulated
category identifies D with per E. This uses the actual endomorphism dg
algebra of §3. One standard source is Keller, *On differential graded
categories*, arXiv:math/0601185v5, source lines 830–863, especially the
thick-generator clause of its algebraic-triangulated-category theorem.

For completeness, K0(per E)=Z follows from a familiar concrete model.
Let R=k[T] and L=R/(T). Its two-term projective resolution has dg
endomorphism algebra quasi-isomorphic to E: the identity and the
degree-one map between its two copies of R give a strict dg algebra map,
the degree-one map squares to zero, and the Ext algebra is k in degrees
zero and one. Thus

    per E ≃ thick_Db(mod R)(L).

The latter category consists exactly of bounded complexes whose
cohomology has finite length and is annihilated by a power of T. One
inclusion follows from closure of this condition under triangles and
summands; the other follows by composition series and truncation
triangles. Its standard bounded t-structure has the category of finite
length T-primary modules as its heart. Euler length identifies its
Grothendieck group with Z, generated by [L]. Thus K0(D)=Z, generated by
[C(t)]. Idempotent completion creates no missing classes here: this is
already a thick, idempotent-complete category.

## 5. The inverse image has K0=Z²

Write Q:Db(mod S)→stable(mod S) for the singularity quotient and set

    T = {X in Db(mod S) | QX belongs to D}.

This is a thick subcategory containing per S. This inverse-image
definition deliberately avoids assuming that idempotents lift through
an arbitrary Verdier quotient.

The restricted functor induces an ACTUAL equivalence T/per S→D. For
full faithfulness, any roof used in the ambient quotient with target or
source in T has its intermediate object in T: its defining triangle has
the third object in per S. Essential surjectivity follows from the
definition and the fact that every stable S-module is represented by a
bounded module complex. No subsequent idempotent completion is needed.

The ordinary Grothendieck-group localization sequence gives

    K0(per S) → K0(T) → K0(D) → 0.

The first group is Z generated by [S]. Its map is injective: composition
with K0(T)→K0(Db(mod S))=Z sends [S] to 4 times the simple class, so its
kernel is zero. Consequently

    0→Z→K0(T)→Z→0,

and the sequence splits because its quotient is free. Therefore
K0(T)=Z², with basis [S],[C(t)]. This contradicts the stated rank bound
for the one-simple algebra S.

## 6. Finite arbitrary rank over the same algebra

The root's finite-r strengthening also passes. Choose t_1,...,t_r in
distinct q^Z-orbits. Section 2 gives zero stable Hom in all integer
degrees between distinct C(t_i). The direct sum of the strict dg maps
from §3 gives a quasi-isomorphism E^r→End_dg(⊕P(t_i)): its off-diagonal
cohomology vanishes, and its diagonal maps are quasi-isomorphisms.
Thus the corresponding small thick category has K0=Z^r. Taking its
full inverse image as in §5 yields

    K0(T_r)=Z^(r+1).

Over C with q=2, arbitrarily many odd primes can serve as t_i. This uses
one fixed four-dimensional S; only the thick subcategory changes. The
finite-r statement suffices, and no infinite-r or infinite-generation
assertion is needed.

## Audit conclusion

PASS without a mathematical repair. In particular, the signs, all-degree
vanishing, strict dg formality, quotient fullness, idempotent issues, and
injectivity of the perfect-category K0 contribution have all been checked
independently. This refutes the second Iyama–Yang conjecture in the cited
source; it does not refute the Auslander–Reiten or Tachikawa conjectures.


---

## Fresh skeptical proof audit

# Independent audit of the Iyama–Yang Grothendieck-rank counterexample

Date: 2026-09-11T08:48:01+09:00
Agent: /root/fresh_pool_selection
Status: proved/agent; independent full proof audit PASS without repair

## Frozen object and exact target

Audited the complete root proof at
`.research-scratch/homological-implications/2026-09-11-after-li/root/iyama-yang-rank-proof.md`,
sections 1–6, in the version beginning “Date: pending finalization”. The
mathematical construction is attributed there to /root/last_layer_audit and
independent development by /root and /root/dell_generator_cogenerator.

Directly checked Iyama–Yang, arXiv:1408.2678v5, local source
`references/items/arxiv/1408.2678v5/source/arxiv-source.tex`, lines 2004–2006
and 2024–2028. The formally labelled Conjecture `Tachikawa 2` asserts that,
for a finite-dimensional algebra A with n simple modules, no thick subcategory
T of Db(mod A), containing Kb(proj A), has a free Grothendieck group of rank
greater than n. There is no admissibility, approximation, or silting hypothesis
on T. The right-module convention at line 285 is met by A=S^op when the proof
uses left S-modules. The displayed first conjecture immediately preceding it
has a distinct presilting premise; no such premise may be imported into this
target. Current-version and prior-resolution checks are being recorded by
other agents; this note audits the exact local statement and the full proof.

## 1. The algebra, syzygies, and stable maps

Let k be a field, q in k* have infinite multiplicative order, and
S=k<x,y>/(x²,y²,xy+qyx). Writing z=yx gives a basis 1,x,y,z with xy=-qz.
The coefficient-of-z Frobenius form is nondegenerate: 1 and z pair, and x
and y pair with nonzero coefficients. Thus S is selfinjective and local.

For t nonzero, C(t) has basis e,f and actions xe=tf, ye=f, xf=yf=0.
The kernel of S→C(t), 1↦e, is spanned by x-ty,z. On these generators x
acts by qt and y by 1, so ΩC(t)=C(qt), including all integer iterates in
the stable category.

A map C(u)→C(v) has e↦ae+bf, f↦af, with a(v-u)=0. The injection
j_u:C(u)→S given by e↦x-(u/q)y and f↦z is S-linear. Every factorization
through a finite projective factors through j_u, since the projective target
is injective. Restricting S→C(v), 1↦ae+bf, to j_u yields the socle map with
coefficient a(v-u/q). Consequently stableHom has dimension one precisely
when v=u or v=u/q, and is zero otherwise. The two surviving types are the
identity for v=u and the socle map for v=u/q. Infinite order ensures the
two conditions are disjoint.

As suspension is Ω^-1, Hom_st(C(t),C(t)[n]) is k for n=0,1 and zero for
every other integer n. Distinct q^Z-orbits are orthogonal in all shifts in
both directions. There is no extrapolation from finitely many Ext groups.

## 2. The strict dg model

For P_t^i=S and d^i=r_(x-q^-i t y), composition is right multiplication by
(x-q^-i t y)(x-q^(-i-1)t y), which is zero. The kernel of d^i is spanned
by x-q^(1-i)t y,z, exactly the preceding image. The complex is acyclic,
and selfinjectivity makes it totally acyclic. Its coker d^0 is C(t).

For f^i=q^-i r_y, the degree-one endomorphism differential is df+fd.
Its component is right multiplication by

    q^-i y(x-q^(-i-1)t y) + q^(-i-1)(x-q^-i t y)y = 0.

The square is zero because y²=0. Thus E=k[ε]/(ε²), |ε|=1, with zero
differential, maps as a strict unital dg algebra to End_dg(P_t). Its H^0
map is the identity class. Its H^1 map is represented on cokernels by
e↦q^-1 f, f↦0 from C(t) to C(t/q), and is nonzero by the stable-map
calculation. The minus sign on the shifted differential changes no cokernel.

The standard complete-resolution equivalence gives
H^n End_dg(P_t)=Hom_st(C(t),C(t)[n]) for every integer n. This uses the
ordinary product totalization in the endomorphism complex of the two-sided
resolution: its degree-n cycles and boundaries are precisely chain maps to
P_t[n] and null homotopies. No convergence assertion or homological
boundedness of P_t is needed. The displayed dg map is therefore a
quasi-isomorphism in every degree.

Dg Yoneda identifies thick_st C(t) with per(E). Although P_t is not a
bounded complex over S, this step is taken in its dg category of complete
resolutions; it does not assume P_t is K-projective in the ordinary
unbounded derived category of S. Full faithfulness on the one generator
and all shifts extends over finite cones and then direct summands. The
stable category of finite modules over a selfinjective finite-dimensional
algebra is idempotent complete.

## 3. K0 of the stable thick category

Let R=k[w] and L=(R --w→ R) in degrees -1,0. Sending ε to the identity
map L^-1→L^0 is another strict dg map E→End_dg L. Its square is zero and
it is closed. Directly, H^-1 End_dg L=0, H^0=k, H^1=k, with no further
cohomology, and the degree-one map gives the residue class of 1. Thus it is
a quasi-isomorphism. Consequently

    thick_st C(t) ≃ per(E) ≃ thick_Db(R-mod)(k).

The last thick category consists exactly of bounded complexes with
finite-dimensional w-primary cohomology. Preservation under cones and
summands proves one inclusion; finite length filtrations by k followed by
standard truncation triangles prove the other. These operations occur in
Db of finitely generated R-modules, where R is noetherian. In particular,
there is no need to assert a separate derived fully faithful embedding of
the category of finite-length modules.

Every K0 class is an integer multiple of [k], and Euler cohomology length
sends [k] to 1. Hence the K0 group is Z, with generator [C(t)]. This
explicit calculation addresses the possible failure of a thick closure of
one object to have cyclic K0; generation alone would not suffice.

## 4. The inverse-image category and its quotient

Put D=Db(S-mod), P=per(S), and Q:D→D/P≃stable(S-mod). For
W=thick_st(C(t_1),...,C(t_r)), define T=Q^-1(W). This is thick, contains
P, and is idempotent complete as a thick subcategory of D.

The induced functor T/P→W is an actual equivalence, not just a dense
embedding followed by idempotent completion. For objects X,Y in T, every
roof X←Z→Y in D/P has Z in T: the cone of the denominator is perfect,
and T contains P and X. Any common refinement used to identify roofs
likewise has its intermediate objects in T. This proves full faithfulness;
essential surjectivity follows from the definition of inverse image and
essential surjectivity of Q. The proof does not require the stronger and
unneeded identification T=thick_D(S,C(t_1),...,C(t_r)).

All-shift orthogonality of the parameters gives W≃∏ W_(t_i): cones and
idempotents split componentwise, since off-diagonal morphisms vanish.
Therefore K0(W)=Z^r with the displayed module classes as a basis.

## 5. Exactness and the extra generator

The ordinary Grothendieck groups for the Verdier quotient give an exact
sequence

    K0(P) → K0(T) → K0(W) → 0.

As S is local, K0(P)=Z[S], and K0(D)=Z[k]. The composite
K0(P)→K0(T)→K0(D) is multiplication by 4. It is injective, so the first
arrow into K0(T) is injective. This argument does not assume the inclusion
map K0(T)→K0(D) is injective; indeed it is not. It also disposes of a
possible preceding K-theoretic boundary: no nonzero integer multiple of
[S] can vanish in K0(T), since its further image is nonzero in Z[k].

Thus 0→Z[S]→K0(T)→Z^r→0 is exact. The actual modules C(t_i) lift the
basis of the quotient, and their classes with [S] are a free basis of
K0(T). Hence K0(T)=Z^(r+1), while S has one simple module.

For k=C,q=2 the distinct positive odd integers are in distinct 2^Z-orbits,
so the stated choice t_i=2i-1 works for every finite r over one fixed
four-dimensional algebra. Already r=1 gives the required counterexample.
The image of K0(T) in K0(D) is generated by 4 and 2, hence is 2Z; the
simple module cannot belong to T. The kernel has rank r, and for r=1 its
generator can be taken to be [S]-2[C(t_1)]. All these consequences match
the root proof.

## 6. Optional explanatory consequence

Every nonzero X in W has Hom(X,X[1]) nonzero. Indeed, over hereditary
R=k[w], a bounded complex splits as the direct sum of its cohomology
modules placed in their degrees. A nonzero finite-length w-primary module
has a cyclic direct summand R/(w^a), a≥1, whose first self-extension group
is R/(w^a). This contributes a nonzero direct summand of Hom(X,X[1]).
The same argument applies componentwise to the finite product W.

Consequently W has no nonzero presilting object. This observation concerns
the quotient W only: it does not assert that a presilting object of T
remains presilting under Q, since localization may introduce morphisms.
The argument does not refute the adjacent presilting conjecture or the
Auslander–Reiten conjecture.

## Audit conclusion

PASS without repair. The source target matches, all stable and dg
calculations hold in every degree, the quotient is the required actual
Verdier quotient, and the exact K0 argument is sound. The result refutes
the stated rank conjecture at proved/agent evidence level, subject only to
the separately owned current-version and prior-resolution literature
checkpoint. No computation is needed for any load-bearing assertion.
