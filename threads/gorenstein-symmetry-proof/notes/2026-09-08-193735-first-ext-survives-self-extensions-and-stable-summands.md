# First self-Ext survives self-extensions and stable summand extraction

Date: 2026-09-08T19:37:35+09:00
Agent: codex /root/gsc_n2; independently audited by /root, who supplied and checked the Iyama--Yang realization
Status: proved/agent

Let A be a finite-dimensional algebra and W a finite right module satisfying

    Ext_A^1(W,W) != 0,   Ext_A^2(W,W)=0.

Write Filt(W) for objects filtered by copies of the whole module W, not
the potentially larger extension closure of the indecomposable summands
of W.

**Proposition.** Every nonzero X in Filt(W) has nonzero first self-Ext.
More precisely, any choices of bottom and top filtration factors
i:W -> X and p:X -> W give a surjection

    i^* p_* : Ext_A^1(X,X) -> Ext_A^1(W,W).

**Proof.** Devissage in both variables gives Ext_A^2(Y,Z)=0 for all
Y,Z in Filt(W). Put K=ker p and Q=coker i. Both are in Filt(W).
The two long exact sequences give surjections

    Ext^1(X,X) -> Ext^1(X,W), because Ext^2(X,K)=0,
    Ext^1(X,W) -> Ext^1(W,W), because Ext^2(Q,W)=0.

Their composite is the stated natural pushout-pullback map. For X=W
use identity maps. QED.

In particular, no finite iterated universal self-extension starting from
W can produce a rigid whole module: every such module remains filtered
by copies of W. This does not require W to be a brick or indecomposable.

For comparison, if a universal extension is written

    0 -> W -> E -> W^r -> 0

with Hom(W,W^r) -> Ext^1(W,W) onto, then exactness even identifies

    Ext^1(W,E) = Ext^1(W,W)^r.

Thus the first-argument W defect is replicated rather than killed.

## Canonical n=2 application

Under the high branch of gorenstein-symmetry-proof claim 88, the minimal
injective-approximation kernel W lies in B=(DA)^{perp>0}, has pd W=2,
and has exactly the positive self-Ext pattern in the proposition.
The extension closure of W stays in B and has projective dimension at
most two. Every injective belongs to add(DA), is injective in B, and
is also projective for B's inherited exact structure. Adding injective
factors therefore only adds split injective summands: inductively any
module filtered by whole copies of W and injectives is I direct-sum X
with I injective and X in Filt(W). When a W factor occurs, X is
nonzero and the whole module still has nonzero self-Ext.

This closes finite universal-self-extension constructions which retain
their whole resulting modules. It does NOT rule out extracting a rigid
direct summand of such a module. Filt(W) has not been shown to be closed
under direct summands, and a decomposition can distribute the original
defect among cross-Ext groups. Nor does this argument control extension
constructions using selected indecomposable summands of W instead of
the whole W.

If a noninjective rigid summand were found, it would still lie in B,
have pd at most two and no higher self-Ext. Adjoining DA would then
give a finite-pd Boundedness counterexample. No such summand is
constructed here, and there is no GSC resolution.

## Stable division endomorphisms close noninjective summand extraction

The ordinary endomorphism ring need not be a division ring for the
following argument. Only its quotient by maps through injectives is
used. The conclusion about summand extraction is stronger than the
whole-module statement above, but it still has this additional
stable-division hypothesis.

### A triangulated lemma

Let C be a Hom-finite idempotent-complete triangulated category and
S an object such that

    End_C(S) is a division ring,
    Hom_C(S,S[1]) != 0,
    Hom_C(S,S[2]) = 0.                                  (8)

Let F be the finite extension closure of S, including zero: its objects
admit triangles corresponding to finite filtrations with every factor
isomorphic to S. Then F is closed under direct summands, and every
nonzero object of F has nonzero Hom_C(X,X[1]).

Here is a proof, including the summand step.

1. Devissage in both variables shows Hom_C(F,F[2])=0. A nonempty
   filtration of X has a bottom triangle S --i--> X -> V -> S[1].
   Its map i cannot be zero. Otherwise V is isomorphic to
   X direct-sum S[1], contradicting Hom_C(V,S[2])=0 and
   Hom_C(S[1],S[2])=Hom_C(S,S[1])!=0. In particular a nonempty
   filtration cannot produce the zero object.

2. If X has an l-step S-filtration and f:S->X is nonzero, then
   Cone(f) has an S-filtration of at most l-1 steps. Prove this by
   induction using a top-factor triangle X' --j--> X --p--> S -> X'[1].
   If pf is nonzero, it is invertible by the division-ring assumption.
   The triangle splits and Cone(f) is isomorphic to X'. If pf=0,
   exactness lifts f to a nonzero g:S->X' with jg=f. By induction,
   Cone(g) has at most l-2 steps. The octahedral axiom gives a triangle
   Cone(g) -> Cone(f) -> S -> Cone(g)[1], proving the assertion.
   For l=1 a nonzero endomorphism of S is invertible and has zero cone.

3. Induct on the filtration length to prove closure under summands.
   Write X=Y direct-sum Z and choose its nonzero bottom map i:S->X.
   At least one projected map is nonzero, say f=(i_Y,0):S->Y direct-sum Z.
   By step 2, Cone(f) has a shorter filtration, and

       Cone(f) = Cone(i_Y) direct-sum Z.

   The induction hypothesis puts both Cone(i_Y) and Z in F. The
   triangle S -> Y -> Cone(i_Y) -> S[1] then puts Y in F as well.
   This proves the claim; the case of a one-step filtration follows
   from End(S) being a division ring.

4. The first proposition has a triangulated proof too. Using a top
   quotient X->S and a bottom inclusion S->X, the two long Hom
   sequences and Hom(F,F[2])=0 give a surjection

       Hom_C(X,X[1]) -> Hom_C(S,S[1]).

   This proves nonvanishing for every nonzero X in F, and hence for
   every nonzero direct summand of any object of F. QED.

The lemma does not assume vanishing of negative Hom groups, an
ordinary abelian semibrick theorem, or a t-structure.

### A primary realization of the quotient C

Let T=DA with pd T=2, and take the triangulated category D^b(mod A).
The presilting subcategory add(T) is functorially finite because the
category is Hom-finite. For every bounded complex X, both
Hom(X,T[l]) and Hom(T,X[l]) vanish for l sufficiently large: T is
injective and has finite projective dimension. Thus conditions (P1)
and (P2) of Iyama--Yang apply.

Put Z={X:Hom(X,T[l])=Hom(T,X[l])=0 for every l>0}. Their theorem
identifies Z/[add(T)] with the triangulated quotient

    C=D^b(mod A)/thick(T).

This quotient is Hom-finite and Krull--Schmidt, hence idempotent
complete: Z has these properties as a summand-closed subcategory of
D^b(mod A), and quotienting a Hom-finite Krull--Schmidt category by
maps through a summand-closed subcategory preserves them.

Every module in B=T^{perp>0} belongs to Z, since T is injective.
The same source identifies, for X,Y in B,

    Hom_C(X,Y)=Hom_A(X,Y)/(maps through injectives),
    Hom_C(X,Y[l])=Ext_A^l(X,Y), l>0.                    (9)

Short exact sequences in B give triangles in C. In particular all
module filtrations used above become triangulated filtrations. A
noninjective module summand has nonzero image in C: its stable identity
cannot factor through an injective without making it injective.

The exact source is Osamu Iyama and Dong Yang, *Silting reduction and
Calabi--Yau reduction of triangulated categories*,
[arXiv:1408.2678v3](https://arxiv.org/abs/1408.2678v3). In the local
versioned TeX, lines 1035--1063 give (P1), (P2), Z and the additive
equivalence; lines 1149--1158 give the ordinary and positive-degree
Hom identifications; lines 1252--1266 give the triangle equivalence.
The dual projective version of this application is also discussed at
lines 1401--1410. These hypotheses use neither GSC nor the assertion
that B is Frobenius.

Now suppose additionally that the canonical W has division stable
endomorphism ring End_A(W)/(maps through injectives). The image S of
W in the quotient C satisfies (8) by claim 88 and (9). The image
of every module in Filt(W) belongs to F. Every noninjective direct
summand Y of such a module is nonzero in the quotient C, so
the triangulated lemma and (9) give

    Ext_A^1(Y,Y) != 0.                                 (10)

The same conclusion holds after adjoining arbitrary split injective
summands. Thus under the stable-division assumption, finite iterated
universal self-extension followed by extraction of noninjective
direct summands cannot produce a self-orthogonal module.

This argument proves summand closure for the extension closure of
the image of W in C. It
does not assert that the literal subcategory Filt(W) of A-modules
is closed under direct summands. Such a literal lifting statement is
unnecessary for (10). In particular, injective summands may be
discarded without being mistaken for counterexamples to the lemma.

The hypothesis on the stable endomorphism ring is not established
for the general canonical W. Multiple indecomposable types, nondivision
stable endomorphism rings, or constructions using other modules
remain outside this obstruction. No GSC resolution is claimed.

## Canonical implications

Claim 89 records the general first-Ext survival and the stable-division
summand obstruction. Universal self-extensions of the whole canonical
W do not resolve its defect; stable division also excludes extracting
noninjective rigid summands. General stable endomorphism algebras and
constructions using selected summands remain outside the theorem.
