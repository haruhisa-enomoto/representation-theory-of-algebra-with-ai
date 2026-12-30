# A path of single pairs in arbitrary rank

Date: 2026-12-29T17:11:05+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check.

Use the [two attained extrema](2026-12-29-164622-attainment-at-real-weights-and-extreme-rays-with-one-sided-lists.md) and the
[orientation of mixed faces](2026-12-29-164622-orienting-changes-of-active-labels-at-the-two-slopes.md). In every rank
in the minimum model the infinite sequence of changes there may
be chosen to have one maximal positive and one maximal negative
at every step.

Indeed take a strictly positive length d with rationally independent
coordinates. Start with g chosen generically near a nonzero
separator off Z+ℝd in the notation of the support estimates.
The hypotheses for attainment are open there. The normalization
z=(g−m(g)d)/(M(g)−m(g)) can be taken arbitrarily far out,
having active labels of arbitrarily large length. Active
constraints correspond to single extrema for generic g:
equality of two slopes lies on a proper hyperplane unless
the two vectors are proportional. At the relevant large lengths
proportional classes on either one side are impossible. Indeed
a positive multiple relation would give maps both ways by the
oriented test on direct sums, forcing isomorphism by the label
properties. Thus a generic choice gives exactly one active label
of each sign. Both maximal sizes are then permanently one by
the nonincrease theorem, with no need to start at a vertex.

The resulting path consists of orthogonal pairs (P,U) of true
positive and negative labels. At each step one of them is
replaced by a larger label of the same sign, and all lengths
tend to infinity. This uses two-simple subcategories inside the
given category, without any rank hypothesis on the ambient
minimum model.

## At a positive change

Use [the change-of-basis comparison](2026-12-29-164622-first-extensions-along-changes-of-active-labels.md) with
one ordinary simple P and one other simple R of the two-simple
wide category C. Thus R∈f and the new maximum X is positive,
with a proper epimorphism X→P. The tilted simples of C at its
restricted pair are X and M[1]. There are integers

    [X]=a[P]+b[R],        [M]=c[P]+e[R],
    a,b,e>0,               c≥0,                  ae−bc=1.

In particular

    p(P)=e p(X)+b p(M),            p(R)=c p(X)+a p(M).

Positivity of the determinant follows either from the given
signs of the inverse matrix or from these opposite signs relative
to θ and [P]. The unique nonsplit extension

    0 → R → D → P → 0                                            (1)

exists. Indeed if Ext¹(P,R) vanished, all occurrences of P in
any C-object could be moved to the bottom of a composition
series by splitting adjacent pairs. This is impossible for X,
a positive label properly surjecting onto P. Uniqueness uses
the semibrick of P and R. The middle D lies in t or f:
inside C, every proper nonzero subobject of D is R. Thus
p(P)≠p(R).

For the unchanged negative U, if p(R)≤p(P)+p(U) then

    hom(R,U) ≤ 1.

When this Hom is nonzero, pushing out (1) along any nonzero map
R→U then gives the unique nonzero class in Ext¹(P,U) up to scalar.
Indeed D admits no nonzero map to U. This holds by signs if D∈t.
If D∈f then p(D)≤p(U). A nonzero map D→U would have image of
absolute weight at least p(U), strictly greater on a proper
submodule, whereas a nonzero kernel strictly decreases the weight
of the image. An isomorphism is impossible by the distinct
slopes for the two active lists at the change. Thus Hom(R,U)
injects into Ext¹(P,U).

In all cases a nonzero map R→U implies Ext¹(P,U)≠0 by
[the representing-object calculation](2026-12-29-164622-first-extensions-along-changes-of-active-labels.md),
which used the presence of R in a t-object of C. If p(P)>p(R)
then D lies in t, so pushout of this generator along any
monomorphism of U into a member of f remains nonzero, by the
same connecting map test on D.

## Transport through the smaller endpoint

Independently of the last test, if Ext¹(P,U)≠0 and p(P)<p(U),
then

    hom(X,P) = ext¹(X,U) = 1

and pulling the generator back along any epimorphism X→P gives
a generator. Indeed any nonsplit extension of P by U has middle
in f since its θ-value is negative and the two endpoints are
opposite true labels. Equivalently its map P→U[1] is monic in
the strict tilted heart. It follows that Hom(X,P) injects into
Ext¹(X,U); use the size bound on an orthogonal pair. In
particular the generator survives every consecutive positive
change while U stays fixed under these inequalities.

All assertions have dual versions for negative changes.

## A uniserial quotient and the first interaction with U

Take T of minimum C-length among t₀-objects having R as a
composition factor. Then

    0 → R → T → Q → 0,           Q∈Filt P.

The object T is an active positive label. Indeed by minimality
no nonzero proper t₀-subobject can have R as a factor. But
if such a subobject only had P as a factor, quotienting it
out would give a smaller candidate. This proves the restricted
label property and the global one by semistability. As each
simple subobject of T must be R and T/R cannot contain R, we
get the displayed sequence.

In fact Q is uniserial in C. Write T_D for the inverse image
of any proper C-subobject D of Q. These T_D lie in f. Every map
T_D→T is determined by restriction to R since Hom(D,T)=0.
Here Hom(P,T)=0 by positivity and the shorter length of P.
Also hom(R,T)=1 by the unique R factor. Consequently if D,D′
have equal C-length, the oriented test gives a nonzero map
T_D→T_D′ which, followed by inclusion in T, is proportional
to the inclusion of T_D. Thus D=D′. There is a subobject at
each length and all lie on one chain.

Write r for the C-length of Q, and write R_i for inverse images
of the subobjects of lengths 0≤i≤r. Thus

    R=R₀ ⊂ R₁ ⊂ … ⊂ R_r=T,           R_i/R_(i−1)≅P.

For i<r each R_i is a negative label of the restricted pair
since any nonzero subobject contains R and the quotient is
filtered by P. In particular

    (r−1)p(P) < p(R) < r p(P).

For every i<r the restriction Hom(R_(i+1),U)→Hom(R_i,U)
is injective and its cokernel embeds in Ext¹(P,U). The last
Hom space Hom(T,U) is zero. Hence

    hom(R,U) ≤ #{ i≥0 : p(R)−i p(P)>p(U) }.

Indeed a map from an R_i in f to U is zero when its absolute
weight is at most p(U), by the image argument above. If any
term is nonzero, take the last such R_i. Its Hom to U has
dimension one, and pushing the extension by the next P along
any nonzero map gives the generator of Ext¹(P,U).
