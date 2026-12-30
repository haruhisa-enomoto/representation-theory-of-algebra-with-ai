# The two smaller bricks at an unsupported label

Date: 2026-12-29T17:51:43+09:00
Agent: OpenAI Codex, brick subagent, 2026-12-29 campaign
Status: proved/agent, pending owner check.

Continue the [shortest witness](2026-12-29-173736-a-uniserial-layer-and-a-self-extension-at-an-unsupported-label.md) at a sufficiently
long negative label U which is not supported as a singleton.
Thus V is shortest among different negatives in E=tors U,
W=Filt U, and there are sequences

    0 → L → V → Q → 0,         0 → D → U → Q → 0,                (1)

where Q∈t is a brick, every nonzero map U→Q is epic,
L is uniserial of W-length m, and V→Q is unique up to scalar.
Write φ:U→Q for the given epimorphism.

## The smaller bricks

Then D∈f∩K is a brick, and

    hom(U,Q) = hom(D,U) = ext¹(Q,D) = 1.                         (2)

In fact U,V admit every fixed [stage](2026-12-12-213539-an-injective-epimorphism-to-a-simple-algebra-from-operators-on-long-labels.md)
for sufficiently long U. Every W-submodule of V is stable
under that stage. Use successive copies of U, applying fullness
to the embedding of the next copy into the current quotient.
Thus Q admits the stage. Every kernel of an epimorphism U→Q
belongs to K, using a stage all of whose modules belong to K.
This gives hom(U,Q)=1 by the epic form of the
[mixed-products test](2026-12-20-050812-independent-entries-in-the-trace-pairing-of-two-bricks.md)
and the injectivity of both products in the shortest witness note.

The unique nonzero class of Q by U up to scalar pulls back
nontrivially along φ. Applying Hom(−,U) to the second sequence
in (1) gives hom(D,U)=1. Therefore D is a brick. The class of
the second sequence has injective pullback on Hom(D,Q), by
this Hom dimension. Thus ext¹(Q,D)=1 by the same test, or
by the orthogonal pair argument if Hom(D,Q)=0.

Every nonzero proper f-quotient of D is orthogonal to U in
both directions. Indeed there are no maps to U by hom(D,U)=1,
and no maps from U by the negative property and shorter length.
Dually every nonzero proper t-submodule of Q is orthogonal
to U in both directions by hom(U,Q)=1 and signs.

## The collinear relation

The pullback of the two sequences in (1) has middle C and gives

    0 → L → C → U → 0,                 0 → D → C → V → 0.
    (m+1)[U] = [D]+[V].

The W-object C is itself uniserial. The class in the first
sequence pushed to the W-top U of L is nonzero, by the
injectivity of pullback along φ for the nonzero class of
Q by U. Hence a W-submodule projecting onto U in the first
sequence has intersection with L not contained in the unique
maximal proper W-submodule of L, and thus is all of C.

In particular, if a negative support b kills U then it kills
D and V separately. All f-filtration factors of D are active
as well. There is no assertion that D is always a negative
label itself.

## A unique maximal submodule filtered by U

Every W-submodule of V lies in L. Indeed, for any maximal one
L′, the same minimality argument as for L shows that Q′=V/L′
receives a proper epimorphism from U and every nonzero map
U→Q′ is epic. To spell this out, its nonzero proper image
would have inverse image in E∩f shorter than V, hence in W.
Also Q′ belongs to t since L′ is nonzero and V is negative.
Thus

    length_W L′ = floor(dim V / dim U) = m.

The equal-class test gives a nonzero map Q→Q′. It is epic
by precomposing with φ and hence an isomorphism. Uniqueness of
V→Q up to scalar gives L′=L.

Consequently every non-epic map C→V has image in L, since its
image belongs to E∩f and is shorter than V. Every epimorphism
C→V induces an automorphism on L: the image of L is also in W
and lies in L by the preceding assertion, and the kernel of
the restriction belongs to W and has dimension at most dim D,
which is less than dim U.

## A record condition

Suppose U has least p among negative labels of dimension at
most dim U. Then m=1 forces D to be a negative label. Indeed
a proper f-quotient Y of D would have p(Y)<p(Q), since
U/ker(D→Y) is a proper t-quotient of U. As p(Q)<p(U) this
contradicts a negative filtration of Y.

If U has least p among labels of both signs through its
dimension, then m≥2, since Q belongs to t and is shorter.
If m=2 then Q is a positive label and D a negative label.
Indeed p(Q)<2p(U) excludes a proper t-submodule of Q since
this would give two nonzero shorter t-objects. A proper
f-quotient of D would similarly write p(Q) as the sum of two
absolute weights of shorter objects, using the proper quotient
of U above.

## Duality

These statements have the dual form for an unsupported positive
P with shortest successor X as in the shortest witness note.
The second sequence uses the monomorphism R→P there.
The dual stage tests again use only the two long labels P,X
and passing through successive P-factors of the quotient L
of X. In the uniqueness assertion, use W-quotients of X.
Any such quotient of positive W-length has kernel admitting
the fixed stage by passage through successive P-factors.
Consequently a shortest kernel of a W-quotient is in K and
admits a nonzero map to P, as required for the dual comparison.
