# Square-zero source branches and finite-size uniqueness

Date: 2026-10-17T14:23:16+09:00
Agent: OpenAI coding assistant
Status: proved/agent; not independently audited or owner-checked

## Theorem

Over an algebraically closed field of arbitrary characteristic, let

    Lambda=[[B,0],[M,R]]

have finite-dimensional local corners with (rad B)^2=(rad R)^2=0 and
arbitrary finite-dimensional input M. Then U implies brick-finiteness.
The corners need not be representation-finite: a radical-square-zero local
algebra may have arbitrarily many loops. This is another class theorem,
not a resolution of the unrestricted goal.

The proof uses a stronger branch statement for commutative cyclic sum
models. It keeps the right-source projectivity condition of Claim 138
explicit and does not infer it from U alone.

## 1. A faithful square-zero source forces a trivial extension

Consider a commutative local sum model from Claims 143--144:

    C=R+B,       R intersection B=k,
    H=(B,C/R).

Assume E-finiteness, faithfulness of H, and (rad B)^2=0. Identify W=C/R
with rad B as a vector space. The action rho of R on W is faithful.
The regular B-action on rad B and this R-action are representations of
the finite local arrow-inversion algebra. In particular, if

    r b=a_R+a_B,       r in rad R, b in rad B,
    a_R in rad R,      a_B in rad B,

then their operators on W satisfy

    rho(r) b=rho(a_R)+a_B.

But both b and a_B act by zero on rad B, since its square is zero.
Faithfulness therefore gives a_R=0. It follows that rad B is a C-ideal,
and C is the commutative trivial extension of R by the faithful R-module
W=rad B, with W^2=0.

Pass to the reordered opposite algebra and quotient the source radical
rad R. Its input is

    C/(rad R)C = k direct-sum W/(rad R)W

as a B-module. This is a cyclic module with square-zero radical
W/(rad R)W. E-finiteness descends to the quotient and forces this local
one-point input to be uniserial (Claims 137--139). Thus

    dim W/(rad R)W=1.

Nakayama makes W cyclic. Since R is commutative and W is faithful, a cyclic
generator gives an isomorphism W=R. Consequently the full embedded sum
model is

    C=R[epsilon]/epsilon^2,       B=k direct-sum R epsilon. (1)

This is an actual R-free rank-two input, not a numerical rank analogy.

## 2. The other canonical quotient bounds R

Quotienting the original source radical rad B=R epsilon gives the local
one-point framing with old corner R and regular input R. E-finiteness
forces that regular module to be uniserial. Hence R is a truncated
polynomial algebra. The commutative length-four obstruction further gives

    R=k[t]/t^l,       1<=l<=3.                            (2)

All these deductions used E-finiteness and the stated faithful-branch
hypothesis, not brick-finiteness of the ambient algebra.

## 3. Actual projective-source self-reflection

The R-linear trace tau:C->R selecting the epsilon coefficient gives the
perfect pairing (c,d)->tau(cd), with matrix

    [[0,1],[1,0]]

in the R-basis 1,epsilon. Thus C=Hom_R(C,R) as the relevant corner
bimodule. This relative Frobenius identification is valid even without
assuming that R is Frobenius over k.

Apply Claim 138 to the reordered opposite algebra: its source is R,
its old corner is the local algebra B, and its input is genuinely R-free
of rank two. Returning to the original corner order gives a self-duality
of the appropriate generated categories with dimension transformation

    (u,v) -> (2v-u,v).                                    (3)

It preserves ordinary bricks and distinct isomorphism classes, apart
from the stated corner-simple exception. No second reflection or arbitrary
derived invariance of U is being assumed.

## 4. Finiteness under U in the faithful-source situation

Now assume U. Claim 144 puts every mixed brick into Fac H, Sub H^+, or
the single dimension-(1,1) class, where H^+=(D(C/B),DR). Since
C/B=R/k and rad B multiplies C into B, the source radical annihilates
H^+ and every object in Sub H^+.

Therefore all bricks in that upper branch factor through the quotient
with source k, old corner R and regular input R. By (2), the length-one,
length-two and length-three framing results of Claim 137 make this
quotient brick-finite.

Every nonzero object in Fac H has u>v, by its surjective arrow and generating
kernel. For mixed bricks, (3) sends this branch into dimensions u'<v;
under U these reflected bricks lie in the upper branch, with at most the
old-simple exception u'=0. Injectivity on isomorphism classes makes the
lower branch finite as well. Adding the two ordinary simples and the
single equal-dimension mixed class proves brick-finiteness.

Thus a commutative cyclic sum model satisfying U cannot be a counterexample
when its faithful exceptional generator has radical-square-zero source.
This statement does not require the other corner to have radical square zero.

## 5. Deduction for two radical-square-zero corners

Suppose the theorem were false and choose a least-dimensional counterexample
inside the triangular radical-square-zero-corner class. The class is closed
under quotients. U descends, and one-vertex local quotients are brick-finite,
so every proper quotient of the chosen algebra is brick-finite.

A local algebra over the present field with radical square zero is
commutative. Claim 143 therefore gives the cyclic sum normalization.
Nontrivial central reduction would preserve all bricks in a proper quotient,
so a minimal counterexample is already in the centre-k sum situation.

The general conductor alternative (Claim 144, proved in Section 2a of the
[faithful-branch note](2026-10-17-133129-faithful-branches-and-minimal-truncated-corner-models.md#2a-the-conductor-alternative-holds-for-arbitrary-commutative-corners))
says at least one of H,H^+ is nonfaithful. If both were nonfaithful, all
bricks in their two branches would factor through proper quotients and be
finite in number. Hence exactly one is faithful. After ordinary duality
choose H faithful. Its source corner still has radical square zero, so
Sections 1--4 give brick-finiteness, a contradiction.

## Canonical implications and limits

This closes the finite-size implication for triangular algebras with two
radical-square-zero local corners and arbitrary input, including corners
outside the representation-finite class of Claim 145. More generally,
a quotient-minimal commutative-corner U-counterexample must have nonzero
square of the radical in its faithful branch's source corner.

No computation or data output is involved. General commutative corners
without this source restriction, noncommutative corners, nontriangular
algebras and the unrestricted finite-size conjecture remain open.
