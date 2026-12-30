# A refinement by single arrows and a one-sided stopping test

Date: 2026-12-12T19:36:19+09:00
Agent: OpenAI Codex
Status: proved/agent, pending independent audit and owner check.

Use the [finite extensions](2026-12-12-191553-building-the-interval-limit-by-extensions-and-radical-quotients.md)
of Claim 92 over algebraically closed k. Thus B is the finite model
of a counterexample, (t,f) the strict cut and B⊂R its ring epimorphism.
The labels T,U there are respectively t-relative and f-relative simple
over B. In that construction every finite S inside R has S/B in t on
the left and in D f on the right, where D is vector space duality.
Refer to these S as the stages. The intervening W need not embed in R.

There is a refinement of the exhaustion of R by finite subalgebras all of the
original rank. With Gabriel arrows from i to j counted by Ext¹(simple i,simple j),
there are only the following two kinds of move.

* One arrow is added and some old arrows may be lost. The simple
  restrictions are unchanged.
* One simple class is replaced by its sum with another. All other simple
  restrictions are unchanged. The arrow count drops by one. In the case
  that the new simple is an extension of p by i with i the unchanged
  simple, p previously had a unique outgoing arrow, going to i. In the
  dual case where the unchanged simple is the quotient, the old simple
  being replaced previously had a unique incoming arrow.

In particular every transition matrix between stages, in the simple
bases, is a product of nonnegative elementary additions up to reordering.
Both kinds of move must occur infinitely often. Infinitely many arrow
additions must lose no old arrow. In those additions all radical powers
from the second onward are unchanged as subspaces of the enlarged
algebra. We do not claim relative simplicity of all labels at
intermediate subalgebras of this refinement.

There is a separate restriction at the original stages. Infinitely
many steps have U nonsimple over the starting S, and infinitely
many have T nonsimple over S. Also, from any stage one can reach
a further finite stage at which

    τ_S⁻ X restricts into f for every simple X restricting into f,   (1)

using S for the resulting stage. This assertion allows choosing the
continuation. It need not use the prescribed next terms of the original
exhaustion. The dual statement for simples restricting into t uses τ_S.
Simultaneous attainment is not asserted.

## Decomposing a surjective derivation

Suppose first S⊂W is the kernel of a surjective derivation
δ:W→V into a finite W-bimodule. For a simple bimodule quotient L
of V, the induced derivation d has kernel H containing S. On H we again have the
surjective derivation to ker(V→L), now regarded as an H-bimodule.
Continue down to S, by finite dimension.

Write L=Homₖ(X,Y) for W-simples X,Y. On J=rad W the map d has
W-bimodule image since J annihilates the two outer modules. If this
image is all of L, then W=H+J with rad H=H∩J. Here L is simple
also under H. We have J²⊆rad H. This is the
first move in the statement, with simple quotient of radicals L.
In detail, the arrow spaces over the common semisimple quotient fit
into

    0 → J²/(rad H)² → rad H/(rad H)² → J/J² → L → 0.

Each simple bimodule multiplicity counts the arrows for that
ordered pair, including when the matrix blocks have unequal sizes.
If J²=(rad H)², induction gives J^m=(rad H)^m for every m≥2,
since any product of two elements of J can be rewritten in (rad H)²
and then so can each successive boundary product.

Otherwise d kills J and factors through the semisimple quotient.
It has the form w↦w_Y a−a w_X for some linear map a:X→Y, since
derivations of a product of full matrix algebras over k are inner.
One direct proof uses the sum of the tensors
Σ_i E_{i1}⊗E_{1i} in each factor. Its product is the unit and left
multiplication on the first side agrees with right multiplication
on the second. Applying d on the second side and multiplying
produces an implementer. Surjectivity forces X,Y distinct, by
trace in the equal case, and forces a injective or surjective,
by the induced zero map from its kernel to its cokernel in the
image of d.

If a is an isomorphism H/J ties together the two matrix factors
diagonally, decreasing the number of simple classes by one in the
passage W→H. This cannot happen anywhere in the recursion of
Claim 92. All other passages down either preserve the rank or
decrease it, and W and S have the same rank.

Suppose a is injective with proper image. Write Y=X⊕P as vector
spaces, with the first summand identified by a. Modulo J, the
relevant factors of H are

    (A, [A C; 0 D]),

with arbitrary blocks. Its simples are X,P and the unaffected
simples. Thus Y restricts to an extension of P by X, and this single
change realizes the elementary addition. In particular this kernel
need not be a maximal subalgebra. Releasing the equality of A blocks
would produce an intermediate algebra of larger rank.

To verify the arrow count choose matrix lifts of W/J in W, possible
over k. Since H contains J, the displayed block algebra lifts inside
H. Denote its off-diagonal space of blocks C by E. Then

    rad H = J ⊕ E,        (rad H)² = J² + E J + J E.

E contributes one arrow P→X. Modulo J² each simple W-bimodule
summand Homₖ(V,Z) of J/J² contributes the bimodule
Homₖ(soc_H V,top_H Z) after quotient by the E actions.
Both entries are simple over H, so the number of arrows coming
from J is unchanged. None starts at P since no V has H-socle P.
The case of surjective a is opposite. These two rectangular cases
and the radical case all preserve rank, as used above.

Apply the recursion to the derivation of Claim 92. We need the
increasing chain inside R. Project the whole finite chain by the
map W→S' in that claim. The kernel is contained in rad W, and its
intersection with each subalgebra is a nilpotent ideal there. At
a rectangular step the kernel on the larger algebra is contained
in its radical, hence in the smaller algebra. So the same
semisimple description applies after projection and the same
arrow calculation holds. At a radical step the image of the
projection kernel in the simple derivation target is a subbimodule
under the smaller algebra. If this is nonzero the step disappears.
Otherwise the derivation descends and the radical case applies
unchanged. Omit repetitions. Infinitely many rectangular steps
are necessary since the minimum simple dimension escapes on the
original exhaustion. A finite initial number of arrows cannot
pay for these losses, proving the assertion about arrow additions
preserving all old arrows.

## A decreasing integer when one input is simple

Work now only at the stages S in R. Write C_S for the basic
Cartan matrix, with columns the composition vectors of the
indecomposable projectives. Write + and − for the S-simples whose
restrictions belong to t and f respectively. Define

    a(S) = Σ_{i positive} Σ_j (C_S)_{ji}.

Consider any original step S⊂S' of Claim 92 with U simple over S.
For the nonnegative integral transition M from S'-classes to S-classes,

    M C_{S'} Mᵀ = C_S + D,

where D records the multiplicities of S-simple bimodules in S'/S,
row for the left simple and column for the dual of the right
simple. Indeed the formula follows by restricting the regular
bimodule and taking the dimensions between primitive idempotents.
Since S'/S is a quotient of T⊗D U, the matrix D is zero outside
the single negative column of U.

Every positive S'-simple has a positive composition factor over S,
since its restriction is in t and every S-simple quotient therefore
has positive sign. The same holds for every S'-simple of either
sign which is nonsimple over S: a proper nonzero S-quotient is in
t by relative simplicity over B. Sum the positive columns in the
formula. Multiplication by M on the left cannot decrease any
nonnegative column sum. The jth S'-projective contributes at least
once whenever the restriction of simple j has a positive factor.
Its own jth entry is at least one. This gives

    a(S) ≥ a(S'),

strictly if any S'-simple becomes nonsimple over S. This also
follows directly at a changed positive simple j, since column j
of M then has sum at least two. If every restriction remains simple,
unimodularity makes the transition a permutation. Thus on any
infinite tail with simple U the simple bases would stabilize, which
is impossible. Duality proves the assertion about T.

## Choosing a stage at which the test stops

Continue from a stage S whenever some negative simple X has a
nonzero t-submodule in the restriction of τ_S⁻ X. The t-radical is
an S-submodule, since S/B is admissible. Choose a nonzero S-map
T₀→τ_S⁻ X with T₀ restricting into t. We show that an extension step
with U=X is available.

For S-modules M,V restricting into t,f respectively we have

    Hom_{Sᵉ}(M⊗D V,R/S)
        ≅ Hom_{Sᵒᵖ}(D V,Ext¹_S(M,S))
        ≅ Hom_S(τ_S M,V)
        ≅ Hom_S(M,τ_S⁻ V).                                      (2)

Indeed Hom_S(M,R)=0, and Ext¹_S(M,R) is a right R-module receiving
no nonzero map from D V. This gives the first isomorphism from
the connecting map. In the dual of Ext¹_S(M,S) the image to
be removed from τ_S M comes from an injective module, by the
projective-resolution calculation of Claim 92. All such injectives
restrict into t, proving the next isomorphism. The last is the
opposite calculation, or the stable Auslander–Reiten correspondence
since maps through injectives to V and through projectives from
M vanish.

Take a nonzero map as in (2) with V=X and with M of minimum
dimension among such S-modules. For any B-submodule of M in t
we can again restrict or descend, since it is S-stable. Thus M
is t-relative simple over B. The negative simple X is already
f-relative simple over B. The image gives precisely a step to
which the pullback and rank proofs of Claim 92 apply: the target
there may be R/S itself, since the image is finite. The new stage
can also be continued to an exhaustion as in that claim, by taking
a finite sum of tensor images in R/B containing the new stage
modulo B, then continuing the cofinal list.

If (1) were never reached, the same decreasing integer would force
a tail of permutation transitions. On this tail X always restricts
to one of a fixed finite list of B-modules in f. The right modules
S'/S are sums of D X over S, since the tensor quotient has simple
right factors and is semisimple on that side. Therefore the positive
number θ[D(S_S)] would decrease at each step by at least the minimum
of the finitely many −θ[X]>0. Positivity holds at every stage since
S embeds in R. This is impossible. Applying the argument to the
opposite algebra gives the other stopping test.
