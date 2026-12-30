# Local recognition of the actual corner tau-sequence

Date: 2026-10-24T03:52:02+09:00
Agent: /root/geometric_orientation; recorded by /root
Status: proved/agent for the stated deductions, not independently audited or
owner-checked. No universal finite enlargement is proved.

This continues Claim 75 by replacing one of its ambient-category requirements
with finite injective and extension-class data.

## 1. Sources and the exact scope of Iyama's grading theorem

The local catalog contains the needed versioned source:

- Iyama, *The relationship between homological properties and representation
  theoretic realization of Artin algebras*, arXiv:math/0307392v1, local file
  `references/items/arxiv/math0307392v1/source/TAU4new.tex`.
- Lines 451–470 give Theorem 2.1, including the implication from a strict
  tau-category of projectives to global dimension at most two.
- Lines 477–496 give the representation-theoretic realization/grade-two
  criterion.
- Lines 561–568 state Theorem 2.5 and Lemma 2.5.1. Their hypothesis is that
  the entire algebra is a strict tau-algebra. The lemma is not stated for
  isolated simple-module resolutions at selected vertices.

Chen–Guo, arXiv:2610.14638v2, `source/main.tex`, lines 183–224, uses precisely
this global hypothesis before obtaining the abelian realization. The local
stable-Hom recovery is at lines 285–327.

For the translation and duality used below:

- Iyama, *Auslander–Reiten theory revisited*, arXiv:0803.2841v2,
  `references/items/arxiv/0803.2841v2/source/iyama.tex`, lines 405–446,
  defines transpose, identifies `tau^-=Tr D`, states AR duality, and gives
  existence of almost split sequences. Lines 349–362 give the two Hom
  characterizations of almost split sequences.

The field agent's separate constructing note
[2026-10-24-035202-corner-realization-and-projective-factorization-defect.md](2026-10-24-035202-corner-realization-and-projective-factorization-defect.md) identifies the
targetwise grade-two condition with support of the first two injectives.
The local translation calculation below uses that support condition; the
field agent's proof is not independently audited here.

## 2. A finite global-completion obstruction

Proposition. Let A be a finite-dimensional algebra and let M be a finite
generator-cogenerator: `A direct_sum D(A)` belongs to add M. If
`Gamma=End_A(M)` has global dimension at most two, then

`add M=mod A`.

In particular A is representation-finite.

Proof. For any finite A-module X choose an injective copresentation

`0 -> X -> I^0 -> I^1`.

The two injectives are in add M. Applying `Hom_A(M,-)` yields

`0 -> Hom(M,X) -> Hom(M,I^0) -> Hom(M,I^1) -> N -> 0`.

The middle two terms are projective right Gamma-modules, so Hom(M,X) is a
second syzygy of N. Global dimension at most two makes it projective.
Therefore `Hom(M,X) ~= Hom(M,Y)` for some Y in add M. The functor Hom(M,-)
is fully faithful on mod A because M contains the generator A: restriction
to the A summand recovers a module map, and precomposition with all maps
`A->M` shows that the recovered map induces the original natural map.
Thus X is isomorphic to Y, proving the proposition.

Consequently, after including A and D(A), one cannot force Iyama's global
strict-tau-algebra hypothesis on a finite endomorphism algebra in the
representation-infinite case.

There is an even more concrete corollary. Suppose a finite full add M contains
A and D(A), and for every indecomposable X in add M it also contains all terms
of the actual ambient right tau-sequence ending at X, including `rad P` at
projective vertices. Applying Hom(M,-) to these sequences gives projective
resolutions of length at most two for every simple Gamma-module. Hence the
proposition applies. Thus a recursive completion of all ambient right-tau
neighborhoods cannot terminate in a finite generator-cogenerator unless A
is representation-finite. Completing neighborhoods only at the original
finite syzygy family is not ruled out by this argument.

## 3. Local injective support determines the actual corner translate

Use finite-dimensional left modules over a field k. Let Lambda be a basic
finite-dimensional algebra, e a sum of primitive idempotents, and
`B=e Lambda e`. Let Q be a nonzero indecomposable Lambda-module; the intended
application is `Q=Lambda epsilon_X` at one selected vertex.

Take its minimal injective copresentation

`0 -> Q -> I^0 --d--> I^1`.

Assume the following local support condition:

`I^0, I^1 belong to add D(e Lambda)`.                 (IS)

Equivalently, every simple in their socles is indexed by an idempotent
contained in e. No assumption on global dimension of Lambda is imposed.

Let

`nu_Lambda = D Hom_Lambda(-,Lambda): proj Lambda -> inj Lambda`

be the Nakayama equivalence, and use `nu_Lambda^(-1)` only on injectives.
Put

`U=nu_Lambda^(-1)(I^0)`, `V=nu_Lambda^(-1)(I^1)`,
`a=nu_Lambda^(-1)(d):U->V`.

Then U,V belong to add Lambda e. The following conclusions hold.

1. `X=eQ` is a nonzero indecomposable B-module, and
   `End_B(X) ~= End_Lambda(Q)`.
2. `0->X->eI^0->eI^1` is the minimal B-injective copresentation of X.
3. X is injective over B if and only if Q is injective over Lambda.
4. If X is not injective, its actual inverse AR translate in mod B is

   `tau_B^-(X) ~= coker(eU --ea--> eV)`.              (8)

This is an actual module representative computed from a minimal
copresentation, not merely a stable isomorphism modulo projectives.

### Proof

For a primitive idempotent epsilon_i contained in e,

`e D(epsilon_i Lambda) ~= D(epsilon_i Lambda e)`
`                        = D(epsilon_i B)`.

Thus restriction e sends the relevant indecomposable injective Lambda-modules
to the corresponding indecomposable injective B-modules, and is fully
faithful on their additive categories. Their simple socles are preserved.

Since Q->I^0 is an injective envelope, Q contains soc I^0. This socle survives
under e and becomes the entire B-socle of eI^0. Hence eQ->eI^0 is again
essential. Apply the same argument to the injective envelope of I^0/Q to see
that the second injective term remains minimal. This proves assertion 2.
It also shows that eQ is nonzero and that the cokernel eI^0/eQ is zero exactly
when I^0/Q is zero, proving assertion 3.

For any Lambda-module Z and an injective I in add D(e Lambda), duality gives

`Hom_Lambda(Z,I) ~= Hom_B(eZ,eI)`.

Taking kernels in the two Hom sequences for the copresentation therefore
gives `Hom_Lambda(Z,Q) ~= Hom_B(eZ,eQ)`. With Z=Q this proves the
endomorphism-ring assertion. Its locality gives indecomposability of eQ.

On the selected projectives and injectives, restriction commutes with the
Nakayama equivalences:

`e nu_Lambda(P) ~= nu_B(eP)` for P in add Lambda e.

This follows first for P=Lambda epsilon_i from the displayed dual formula,
and then for sums and maps. Consequently applying `nu_B^(-1)` to the
minimal B-injective copresentation gives the projective map `eU->eV`.
By the defining minimal-presentation construction of `Tr D`, its cokernel
is tau_B^-(X). This proves (8).

The criterion is local in the relevant homological sense: it uses one
selected module, its first two injective terms, and a map between
projectives supported on e. The injective terms themselves may have support
throughout Lambda; no bounded graph-radius claim is made.

## 4. A finite extension-socle test for the actual almost split sequence

Retain (IS), and suppose Q, hence X=eQ, is not injective. Compute

`Y=coker(eU->eV)=tau_B^-(X)`.

Let

`eta: 0 -> X -> E -> Y -> 0`

be a proposed short exact sequence in mod B. Then eta is an almost split
sequence if and only if its class in Ext_B^1(Y,X) is nonzero and

`r_* eta=0` for every `r in rad End_B(X)`.             (9)

It suffices to test a k-basis of that finite-dimensional radical. This is a
test of the extension class, not only of its three module dimensions or
of relative factorization among selected objects.

Proof. Since X is indecomposable noninjective, maps X->X factoring through
injectives lie in rad End_B(X). Thus its costable endomorphism ring is a
nonzero local algebra with the same residue division algebra. AR duality
identifies Ext_B^1(tau_B^-X,X), as a module under pushout by End_B(X), with
the k-dual of this costable endomorphism ring. Its socle is simple and is
exactly the subspace annihilated by rad End_B(X).

An actual almost split extension starting at X exists by the cited theorem.
Its class is nonzero and belongs to this socle, since every noninvertible
endomorphism of X factors through its left almost split map and therefore
kills the extension by pushout. Every other nonzero element of the same
simple socle is obtained from it by a unit in End_B(X): the socle is
one-dimensional over the residue division algebra. Pushout by a unit gives
an isomorphic short exact sequence. This proves the sufficient direction;
the necessary direction was just observed.

For injective X, the actual left tau-sequence is the boundary sequence
`X->X/soc X->0`; this case needs no extension-class test.

## 5. Applying the recognition theorem after categorical radical grading

In the finite-category route set

`Gamma=End_A(M)^op`, `Lambda=gr_(rad Gamma) Gamma`,
`Q_X=Lambda epsilon_X`, `B=e Lambda e`.

For every selected source vertex X, condition (IS) is precisely the local
injective-support issue attached to Q_X in the graded algebra. The field
agent's targetwise relative-grade criterion supplies an equivalent finite
Hom/Ext formulation. Once (IS) holds, the actual B-translate of X# is given
by (8).

Therefore the assertion that sharp images of the source left-tau objects
form an actual B-left tau-sequence can be checked through the following
finite data:

1. Compute (8) and identify it with the proposed `(tau_A^- X)#`.
2. Produce an actual short exact sequence with middle object
   `(theta_A^- X)#` and these endpoints.
3. Check the nonzero extension-socle condition (9).

These checks recognize an ambient mod-B tau-sequence, not merely a relative
sequence in add M#. They do not require global dimension Lambda<=2 or an
equivalence proj Lambda=mod B. They also do not require the sequence maps
to be principal symbols of the source maps.

What remains unproved is a universal finite enlargement ensuring (IS), the
endpoint/cokernel identification, and existence of the required socle
extension with the proposed middle term. Stable-Hom trace preservation is
a separate input addressed in the field agent's note. The local recognition
theorem makes the missing tau input finite and homological; it does not
make it automatic.

## 6. Exact radical-layer gap for a fixed finite category

There is a useful elementary separation in the proposed local AR-neighborhood
construction. Suppose

`0 -> T --f--> E --g--> Z -> 0`

is an actual almost split sequence in mod A and all its terms belong to a
finite full additive category C. Write J_C for its intrinsic radical.
Then for every Y in C and r>=0,

`J_C^(r+1)(Y,Z)=g J_C^r(Y,E)`.                       (10)

Indeed every radical map into Z factors through g. In a product of r+1
radical maps, factor the final one through g; the preceding r factors remain
in J_C^r after composition. The reverse inclusion follows because g is
radical. Thus surjectivity in the candidate radical-layer sequence is
automatic.

The additional assertion needed for the kernel is exactly

`{h:Y->T : f h in J_C^r(Y,E)} = J_C^(r-1)(Y,T)`,      (11)

with `J_C^(-1)=Hom_C`. Because f is monic, (11) is equivalent to the left
exactness in the radical-layer short exact sequence. It is a finite check
for fixed C: only r up to a nilpotence bound for J_C matters. Testing only
Y among the A-projectives suffices for exactness of the corresponding
sharp sequence as B-modules; it does not by itself establish that the
sequence is almost split in all of mod B. Sections 3–4 provide a separate
finite ambient recognition test for that last step.

Iyama's Lemma 2.5.1 guarantees (11) under the global strict-tau-algebra
hypothesis. Its statement does not say that adjoining the first neighborhood
of this one AR sequence guarantees (11). A proposed finite-depth ladder
construction must specify the needed ladder sequences and establish the
same equalities in the enlarged category. Even a fixed-depth construction
does not automatically terminate a repair process: enlarging C changes its
radical and can increase its Loewy length, so the required depth is moving.
No uniform bound controlling that iteration has been proved here.

This identifies two distinct local burdens: radical-layer kernel exactness
inside the finite source scaffold, and ambient tau recognition after corner
restriction. One cannot replace the latter with the former.

## Canonical implications

Actual local tau-sequences can be recognized from the same first-two-injective
support condition that controls corner realization, followed by a finite
cokernel and extension-class test. No global strict-tau-algebra hypothesis
is needed for this local recognition. Requiring such a global hypothesis
from a finite generator-cogenerator would instead force representation
finiteness. The universal finite-enlargement step remains open.
No computation or data output is used here.
