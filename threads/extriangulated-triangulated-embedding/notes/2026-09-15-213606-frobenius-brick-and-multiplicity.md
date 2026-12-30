# The nonprojective brick case and projective multiplicity

Date: 2026-09-15T21:36:06+09:00
Agent: Codex

## Outcome

Let C be a connected Hom-finite, idempotent-complete k-linear Frobenius
extriangulated category with exactly two indecomposables: the
projective-injective Q and the nonprojective X.

If End_C(X)=k, there are exactly two possibilities up to k-linear
extriangulated equivalence:

- the usual exact category mod(k[t]/(t²));
- the square-zero two-cycle extriangulated category realized by an
  exact-category quotient in the preceding note.

Both embed with their specified structure in an algebraic triangulated
category. This classification is `proved/agent`; no novelty is claimed.
In particular, the first nonzero radical composition in the brick case
produces the ordinary dual-numbers module category, not an obstruction.

For the remaining nonbrick case we prove bounds and a restriction on
projective multiplicity. These are structural reductions, not embedding
theorems. In particular, stable semisimplicity alone is not used to
infer an embedding of C.

## 1. A minimal projective conflation

There is a conflation

    X --i--> Q^m --p--> X --δ⇢                                    (1)

with p a minimal right add Q-approximation and i a minimal left add
Q-approximation. Connectedness implies m≥1.

Here is why the first endpoint can be taken to be X, rather than a
larger object. Choose a minimal projective deflation to X. The stable
category C/[Q] is triangulated and has just one nonzero indecomposable,
represented by X: the ideal [Q](X,X) is contained in rad End(X), so
the image of X remains indecomposable and nonzero. Its loop functor
therefore takes X to X up to isomorphism. Thus the first endpoint of
the chosen conflation is X⊕Q^r. Any Q summand there splits off as the
split conflation Q→Q→0, since Q is injective. This would give a zero
summand in the deflation, contrary to minimality. Hence r=0.

Injectivity of Q makes i a left add Q-approximation; its left minimality
also follows from the indecomposable last endpoint of a nonzero
conflation. If m=0, Hom–E exactness applied to X→0→X gives both
C(Q,X)=0 and C(X,Q)=0, contrary to connectedness.

The literature inputs here are Nakaoka–Palu,
[arXiv:1605.05607v4](https://arxiv.org/abs/1605.05607v4), local
`arxiv-source.tex` lines 6063–6072 (`CorStable` and the following
remark), and Iyama–Nakaoka–Palu,
[arXiv:1805.03776v3](https://arxiv.org/abs/1805.03776v3), local
`arxiv-source.tex` lines 613–637 (syzygies) and 846–853
(`PropARSeq2`, minimality). The source files lie under their versioned
`references/items/arxiv/` directories. The stable construction uses
syzygies of projective conflations as the inverse suspension.

The (WIC) condition in the stated stable-category corollary is harmless
here. In an idempotent-complete category, if gf is a deflation, adjoining
g gives a deflation [g,gf], isomorphic to [g,0]. The zero-summand deletion
argument in Section 3 of the previous finite-type note makes g a
deflation. The inflation assertion is dual. Thus (WIC) holds without an
extra assumption.

## 2. Dimension bounds from (1)

Put

    R=End(X),       S=End(Q),       I=[Q](X,X) ⊆ rad R,
    U=C(Q,X),       V=C(X,Q),
    d=dim_k R,      e=dim_k S,      u=dim_k U,      v=dim_k V.

Maps through Q are noninvertible endomorphisms of X, so I is a proper
ideal. Hom–E exactness, approximation, and projective-injectivity give

    E(X,X) ≅ R/I                                                    (2)

as a vector space and as the appropriate one-sided modules via δ.
No assertion that its two actions are untwisted is intended.

In more detail, the image of C(X,p):V^m→R is exactly I: every map through
Q factors its last leg through p. Dually, every first leg X→Q factors
through i. The connecting maps from R onto E(X,X) therefore have kernel I.

Exactness of R→V^m→R and its dual shows

    m v ≤ d+dim_k I ≤ 2d−1,
    m u ≤ d+dim_k I ≤ 2d−1.                                       (3)

Minimality of the two approximations gives v≥m and u≥m: the m
components generate V as a left S-module and U as a right S-module
minimally, and hence are k-linearly independent. In particular

    m² ≤ 2d−1.                                                     (4)

Applying C(Q,-) and C(-,Q) to (1), using projective-injectivity, gives

    m e ≤ 2u,       m e ≤ 2v.

Thus the entire two-object endomorphism algebra is bounded in terms of
the nonprojective corner:

    e ≤ (4d−2)/m²,
    dim_k End(X⊕Q) ≤ d + (4d−2)/m² + 2(2d−1)/m.                   (5)

These are uniform inequalities, not a computational census or a finite
classification over an infinite field.

## 3. Complete classification when End(X)=k

For d=1, (3)–(4) force m=u=v=1. Choose the maps of (1) as bases
i:X→Q and p:Q→X. Their composite p i is zero, and I=0 because rad R=0.
Hence E(X,X)=k δ, and E vanishes on all other indecomposable pairs.

Write t=i p in End(Q). Since U=k p, right composition defines a unital
k-algebra map χ:S→k with p s=χ(s)p. Hom–E exactness gives

    ker χ = k t.

Consequently S=k if t=0, while S=k·1⊕k t with t²=0 if t≠0. The Hom
spaces and all compositions have therefore been determined:

    End(X)=k,       C(X,Q)=k i,       C(Q,X)=k p,
    p i=0,         End(Q)=k·1 + k(i p).

If t≠0, this is the additive category of finite-dimensional modules over
L=k[t]/(t²), with X the simple L/(t) and Q=L. Under this equivalence
(1) is the usual nonsplit short exact sequence

    0 → L/(t) → L → L/(t) → 0.

Both extension bifunctors are k in the (X,X) position and zero elsewhere.
Every extension between arbitrary sums is a matrix over k; rank normal
form and additivity express its realization as copies of (1) and split
conflations. Thus the equivalence respects the entire specified
extriangulated structure, not just the displayed conflation. The ordinary
inclusion mod L→D^b(mod L) gives the desired realization.

If t=0, the category and its structure are exactly the square-zero
two-cycle of Sections 3–4 of
[the two-object note](2026-09-15-211858-two-indecomposable-realizations.md).
That note realizes it as B/[R₃], where R₃=k[t]/(t³) and B is mod R₃
with the relative exact structure making R₃/(t²) projective-injective.
The resulting ambient category is D^b(B)/thick(R₃).

This proves the asserted two-case classification. In particular, End(Q)
automatically has residue field k here; it was not a separate hypothesis.

## 4. Multiplicity one forces an almost-split projective conflation

We return to arbitrary d and assume m=1 in (1). Then

    I=rad R,       E(X,X) ≅ R/rad R.                               (6)

In particular the stable endomorphism ring is a division ring. If
R/rad R=k, E(X,X) is one-dimensional. We prove this without assuming
End(X)=k or (rad C)²=0.

Choose an almost-split conflation

    X --a--> Q^r⊕X^b --g--> X --η⇢.

Its two maps are minimal and all their components are radical, as in
the preceding two-object note. Write g=[q,h_1,...,h_b], where the h_j
are radical endomorphisms of X.

We first prove that q:Q^r→X is a right add Q-approximation. Projectivity
of Q gives lifts T_j in S of h_j p, so h_j p=p T_j. Each T_j is
noninvertible: otherwise nilpotence of h_j would give
0=h_j^N p=p T_j^N and force p=0. Hence T_j belongs to rad S.

Lift p through g, again by projectivity of Q. Each component of the
lift into an X-summand has the form p R_j, since p is a right add
Q-approximation. Thus

    p = q s + p Σ_j T_j R_j.

The element 1−Σ_j T_j R_j is invertible in S. Hence p factors through q,
which proves the assertion about q. Minimality of g now forces r=1:
write q=p[c_1,...,c_r]. Since p factors through q, some combination of
the c_i is a unit (otherwise p times a unit would be zero). Thus one c_i
is a unit, and elementary source operations turn q into [p',0,...,0]
with p' a minimal approximation isomorphic to p. Any additional Q
summand would be a zero summand of g, contrary to right minimality.

The surjection S→U induced by p gives e≥u>0. Applying C(Q,-) to the
almost-split conflation gives e+b u≤2u. Hence b≤1. Suppose b=1.
Then e=u, so C(Q,p):S→U is an isomorphism. The first map in (1)
therefore satisfies C(Q,i)=0 by exactness.

Write the first map of the almost-split conflation as [a_Q,ℓ]^T.
Since Q is injective, a_Q factors through i. Thus C(Q,a_Q)=0. The
other component ℓ is a radical, hence nilpotent, endomorphism of X.
Its action on U is nilpotent and cannot be injective. But exactness of

    U → S⊕U → U → 0

would require the first map to have rank e=u. Its Q-component is zero
and its other component is nilpotent, a contradiction. Therefore b=0.

The almost-split conflation is X→Q→X. Its last map is a right add
Q-approximation, and Hom–E exactness identifies E(X,X) with R/I via
its connecting map. Every element of rad R annihilates its almost-split
extension. Hence rad R⊆I. The reverse inclusion was already known,
proving (6). Comparing minimal projective approximations shows that
(1) is isomorphic to this almost-split conflation up to endpoint
automorphisms.

## 5. The small-corner consequence

In fact d≤3 forces m=1. For d≤2 this follows at once from (4).
For d=3, the only alternative is m=2; then (3) and v≥m force v=2.
Since the two components of i minimally generate the two-dimensional
left S-module V, its radical rad(S)V is zero.

For v₀ in V and any element of I written as a sum of composites
u_j v_j with u_j:Q→X and v_j:X→Q,

    v₀ (Σ_j u_j v_j) = Σ_j (v₀ u_j) v_j = 0:

each v₀ u_j is a radical endomorphism of Q. Thus V I=0. The map
C(X,i):R→V² annihilates I, and has rank at most d−dim I. Exactness
at V² then implies

    4 = 2v ≤ (d−dim I)+dim I = d=3,

a contradiction.

Therefore, for d≤3 the stable endomorphism ring is a division ring by
Section 4. If R/rad R=k, the whole extension bifunctor is determined
by E(X,X)=k, and every conflation is a sum of a single almost-split
conflation X→Q→X and split ones. This is not a classification of the
possible Hom spaces and their composition laws when d=2 or d=3.

## 6. Exactness test and the remaining obstruction

For m=1 and R/rad R=k, the structure is exact if and only if the first
map i of (1) is monomorphic and the second p is epimorphic in C.
Indeed, every conflation is a direct sum of copies of (1) and split
ones, up to isomorphism. The converse criterion for an extriangulated
structure to be exact is Nakaoka–Palu, the same versioned source,
lines 1967–1972 (`CorExTraExact`). Exact structures already have the
required triangulated realization.

These two categorical properties can be checked by injectivity of the
four maps C(W,i) and C(p,W), for W=X,Q. Their failure, however, is
not a nonembedding certificate: the square-zero model fails both
properties and nevertheless embeds.

What remains in this attack is therefore genuinely about lifting a
nonexact two-object structure. Even when E(X,X)=k and the stable
category is semisimple, the radical ideal I=rad End(X) can be nonzero.
It consists of composites through Q, and killing it loses morphisms
required by full faithfulness. Neither (6) nor the dimension bounds
construct an exact cover or a compatible triangulated target for
that case. Conversely, specifying a weak-kernel/weak-cokernel pair
with the right dimensions would still require an (ET4) verification
before it defines an extriangulated counterexample candidate.

No computation or finite census was performed, and no data files were
produced. The general embedding problem remains open.

## Canonical implications

Extend the two-object realization criteria by the complete End(X)=k
Frobenius classification. Keep the multiplicity and small-corner results
in this proof note as reductions, not separate embedding claims. A
remaining split two-object counterexample must have rad End(X)≠0;
for dim End(X)≤3 its extension data are already one-dimensional,
but realizing its nonzero composites through Q remains unresolved.
