# A periodic projective resolution over the Green ring

Date: 2026-09-12T18:31:07+09:00
Agent: /root
Status: proved/agent, with the two literature inputs specified below

Let k be algebraically closed of characteristic p>0, and let G be a
finite group whose Sylow p-subgroup has order p. We explicitly continue
the projective resolution in Auslander–Carlson Proposition 4.10 through
every degree. Its positive-degree tail repeats two rank-one projective
modules and two maps. The construction works for every such G and k.

## Original question and scope

Maurice Auslander and Jon F. Carlson, *Almost-Split Sequences and Group
Rings*, Journal of Algebra 103 (1986), 122–140,
[DOI](https://doi.org/10.1016/0021-8693(86)90173-0), is AUS-F011.
The remark after Proposition 4.10, printed p. 134 (PDF p. 13), asks
whether one can “write down a complete resolution in this fashion.”
The preceding sentence calls the displayed sequence the first two
steps of a minimal projective resolution over the split Grothendieck ring.
The question is now AUS-077.

Here a full resolution means a projective resolution through all
nonnegative homological degrees, continuing that display. The source
allows any field of characteristic p. We impose the owner's algebraic
closure assumption and answer the question for all groups in its
stated class under that assumption. The group algebra kG is
finite-dimensional over k. Its integral Grothendieck rings below are
auxiliary rings; they are not themselves finite-dimensional k-algebras.
No assertion about arbitrary nonsplitting fields is made.

The term “projective” matters: the repeated projective module need not
be identified with the free module. We prove local minimality precisely
where the ordinary Grothendieck ring is not projective. A global
projective-cover interpretation of “minimal” is inappropriate without
additional assumptions on these integral rings, and is not needed to
continue the two original maps. The example below already explains this
point for the source's own initial display.

## Rings and literature inputs

Write R for the split Grothendieck ring of finite-dimensional kG-modules,
with multiplication induced by tensor product over k and diagonal G-action.
Write S for the ordinary Grothendieck ring, q:R→S for its quotient map,
and P⊂R for the ideal generated additively by indecomposable projective
module classes. Tensoring a projective kG-module with any module is
projective, so P is indeed an ideal. These rings are commutative.

For the almost split sequence 0→Ω²k→E→k→0 put

    u=[k]+[Ω²k]−[E],       I=uR.

Auslander–Carlson Proposition 4.10 gives

    0 → P → R --u--> R --q--> S → 0.                 (1)

In particular ker q=I and Ann_R(u)=P. The source also uses the finite
representation type of kG in this situation. Thus R is a finite free
abelian group. S is free on the simple module classes, and P is free
on the indecomposable projective classes, with the same rank as S.

The Cartan map c=q|_P is injective, and its image J=c(P) satisfies

    pS ⊆ J ⊆ S.                                    (2)

The input is David J. Benson, *Modular Representation Theory: New Trends
and Methods*, Lecture Notes in Mathematics 1081 (1984), Theorem 2.16.5,
printed p. 75 (PDF p. 87). The theorem makes the Cartan determinant a
power of p; its proof explicitly puts |G|_p·1 in the Cartan image, hence
|G|_p S in that image. Here |G|_p=p. The nonzero determinant gives
injectivity, since the Cartan map is a square integral matrix. We use
both the theorem and this explicit assertion in its proof.

Consequently I∩P=0. Put

    T=R/P,                 D=S/J=R/(I+P).

The canonical maps identify

    R = S ×_D T.                                    (3)

Indeed R→S⊕T has kernel I∩P=0, and a pair of residue classes lifts
exactly when its images in R/(I+P) agree. Under (3),

    P={(a,0):a∈J},         I={(0,ūt):t∈T},

where ū is the image of u in T. Multiplication by ū on T is injective:
if ur∈P, then ur∈I∩P=0, whence r∈P by (1). Also T/ūT=D.

## The Cartan ideal is locally free of rank one

First S/pS is a finite product of finite fields. To see this directly,
let V₁,…,V_r be the simple kG-modules. The trace map

    S⊗_ℤ k → k^G,        [V] ↦ (g↦tr(g|V))

is a ring map: trace is additive on exact sequences and multiplicative
on tensor products. It is injective. Indeed

    kG/rad(kG) ≅ ∏ᵢ End_k(Vᵢ),

and the trace functionals on these matrix factors are linearly
independent, by evaluating at a matrix unit E₁₁ in a single factor.
The elements of G form a k-basis of kG, so their restrictions to G
are still independent. This is exactly injectivity of the displayed map.
Thus S⊗k is reduced. Faithful scalar extension from F_p to k shows
that S/pS is reduced; a finite reduced F_p-algebra is a product of fields.

Now localize S at a maximal ideal n. If p∉n, (2) gives J_n=S_n.
If p∈n, then S_n/pS_n is a field. The ideals between pS_n and S_n
are therefore just these two ideals, so

    J_n = pS_n or S_n.                              (4)

Multiplication by p is injective on S and on its localizations because
S is free over ℤ. Thus both alternatives in (4) are free rank-one
S_n-modules. The finitely generated ideal J is consequently an
invertible S-module.

There is a canonical isomorphism

    δ:D → J/J²,          s+J ↦ ps+J².               (5)

It is well-defined by (2). To check it is an isomorphism, localize
over S. Where J_n=S_n both sides vanish. Otherwise J_n=pS_n,
and it is the isomorphism S_n/pS_n→pS_n/p²S_n supplied by
injectivity of multiplication by p. This proves (5) without any
choice of generators or trivialization.

## The projective module and its two maps

Define an R-module, using (3), by

    L = {(a,t)∈J⊕T : a+J²=δ(t mod ūT)}.            (6)

The componentwise action (s,b)(a,t)=(sa,bt) preserves (6), since
s and b have the same image in D and δ is D-linear. Both projections
L→J and L→T are surjective: use T→D in the first case, and (5) in
the second.

We check that L is projective of rank one. It is a subgroup of the
finite free abelian group J⊕T, so is finitely generated over ℤ and
over the noetherian ring R. It suffices to check maximal localizations.

If a maximal ideal m of R does not contain P, then I_m=0 because
IP=0. In the localized pullback T_m=D_m=0 and R_m=S_m;
the image J_m of P_m=R_m is S_m. Hence L_m=R_m.
If m does not contain I, the same argument gives S_m=J_m=D_m=0
and L_m=T_m=R_m.

It remains to consider m⊇I+P. Here S_m and T_m mean the local
quotient rings of R_m, and D_m is their common quotient. In S_m
the ideal J_m is proper, so (4) gives J_m=pS_m. Formula (5)
then shows that

    R_m → L_m,            (s,t) ↦ (ps,t)            (7)

is an isomorphism. In detail, a=ps is unique for a∈J_m, and
the compatibility in (6) is equivalent to s and t having the same
image in D_m. Thus L is finite locally free of rank one, as claimed.

Define R-linear maps

    j:L→R,                j(a,t)=(a,0),
    v:R→L,                v(s,t)=(0,ūt).            (8)

Their targets are correct: a∈J has zero image in D, as does ūt.
The surjectivity of L→J and regularity of ū on T give

    im j=P=ker v,
    ker j={(0,ūt):t∈T}=im v.                       (9)

These identities verify exactness in every degree, not just a finite
initial segment.

## The full resolution

Together (1), (8) and (9) give

    ⋯ → R --v--> L --j--> R --v--> L --j--> R --u--> R --q--> S → 0.
                                                                   (10)

Precisely, F₀=R, F_{2n+1}=R for n≥0, and F_{2n}=L for n≥1.
The differentials are d₁=u, d_{2n}=j for n≥1, and d_{2n+1}=v
for n≥1. All F_i are rank-one projective R-modules. The first two
maps to S are exactly the maps in the original proposition.
The part with F_i for i≥1 is strictly two-periodic.

With syzygies defined by this resolution,

    Ω_R^{2n+1} S ≅ I  (n≥0),
    Ω_R^{2n} S ≅ P    (n≥1).

For m⊇I+P, the generator (p,1) in (7) represents j by
w=(p,0)∈R_m and v by u=(0,ū). Both w and u belong to mR_m:
w∈P_m and u∈I_m. Consequently (10) localized at m is a
minimal free resolution, with every Betti number equal to one.
In particular S_m has infinite projective dimension there.

Outside V(I+P), S_m is either R_m or zero, and the positive part
of (10) contracts by its alternating isomorphisms. This describes
the exact minimality boundary. The locus V(I+P) is nonempty:
projective kG-modules have dimensions divisible by p (restrict to
a Sylow p-subgroup), so dimension modulo p factors through a
surjection D→F_p. Thus the infinite resolution is substantive.

For example, take G=C₂ and p=2. With x=[kG],

    R=ℤ[x]/(x²−2x),       S=ℤ,       q(x)=2,
    u=2−x,                P=xR,      J=2ℤ.

Here L≅R by (s,t)↦(2s,t), j is multiplication by x, and v
is multiplication by 2−x. We recover the free periodic resolution
alternating x and 2−x. At maximal ideals where 2−x is a unit,
the original source display already contains a contractible pair.
Thus even in this example its description as minimal cannot mean
minimal at every maximal ideal of the integral ring.

## Source verification and literature boundary

The original proposition, its hypotheses, and the following remark were
checked in both the reusable text and the rendered source image:

- `references/derived/text/benson-auslander-carlson-almost-split-sequences-and-group-rings.txt`, page 13;
- `references/derived/pages/almost-split-sequences-and-group-rings_p13.png`.

Benson's Cartan theorem and the |G|_p assertion in its proof were checked
in the owner's archive, using the repository preparation and rendering
tools. The source is
`[local literature archive: be/benson_dj/modular-representation-theory-new-trends-and-methods.pdf]`.
The reusable derivative is `references/derived/text/benson-modular-1984-cartan.txt`,
page 87, with preparation metadata. The checked image is
`references/derived/pages/modular-representation-theory-new-trends-and-methods_p87.png`.
The [author-hosted copy](https://homepages.abdn.ac.uk/d.j.benson/pages/papers/b/benson/sln1081.pdf)
also identifies this source. The reference metadata catalog was refreshed.

The local catalog was searched before public discovery. The source's
forward citations were obtained with

```bash
uv run python tools/reference_citations.py 'doi:10.1016/0021-8693(86)90173-0' --json
```

The saved output is
`data/auslander-questions/citations/auslander-carlson-group-rings-1986.json`.
Both providers completed: Semantic Scholar returned 54 records and
OpenAlex 50; the helper merged them into 57 records. The title screen
found mostly work on tensor products, almost split sequences and
endotrivial modules. Focused searches for the Proposition 4.10 resolution
and for Cartan ideals in Green rings identified no matching settlement.
Louise Archer's 2005 thesis *Hall algebras and Green rings* was screened
through its [Oxford abstract](https://ora.ox.ac.uk/objects/uuid%3A960af4b3-8f32-4263-9142-261f49d52405),
which concerns different quotients and comparisons; the full thesis was
not audited. Citation-provider completion is not a complete literature
audit. Publication priority is not certified.

No finite computation supports the proof, and no QPA run is required.
The two input theorems are literature evidence; the trace argument,
Cartan-ideal construction, projectivity proof, and full exact complex
above are agent proofs, not owner-checked.

## Canonical implications

AUS-077 is answered affirmatively for every algebraically closed k of
characteristic p and every finite G with Sylow p-subgroup of order p.
This resolves the selected original question at the owner's field scope
and completes the current free-choice goal. It does not resolve AUS-035,
AUS-036, or the arbitrary-field extension of AUS-077. The result is
Claim 61; no publication-priority claim is made.
