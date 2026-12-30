# Dual approximations, purity, and the cover kernel

Date: 2026-09-14T00:54:45+09:00
Agent: /root
Status: proved/agent for the deductions; proved/literature for the specified covering theorem

Let A be finite-dimensional over any field k, D=Hom_k(-,k),
W=DA, and assume Ext_A^{>0}(W,A)=0. Use the classes

    P = {Y in A-Mod : Ext_A^{>0}(W,Y)=0},
    S = {Z in Mod-A : Ext_Aop^{>0}(Z,A)=0}.

Both include arbitrarily generated modules. Write

    0 -> M --eta_M--> H_M -> C_M -> 0                       (1)

for the construction of [Claim 9](2026-09-14-004052-descending-ext-corrections-and-the-finite-factorization-gap.md).
Here M is finite, H_M belongs to P, and Ext_A^{>0}(C_M,Y)=0
for every Y in P. The classes P and S below are not being
identified with Gorenstein-injective or Gorenstein-projective
modules.

## 1. Duality for arbitrary modules

For any right module Z, tensor-Hom adjunction and exactness of D
give

    Ext_Aop^r(Z,A) ~= D Tor_r^A(Z,W)
                   ~= Ext_A^r(W,DZ).                       (2)

For any left module Y, the resolution of W has finite projective
terms, and hence

    Tor_r^A(DY,W) ~= D Ext_A^r(W,Y).                        (3)

It follows, without assuming Y or Z finite, that

    Z in S iff DZ in P,
    Y in P iff DY in S.                                   (4)

For the second assertion use (3), (2), and faithfulness of D.
No identification Y=DDY is made for an infinite module.

Dualizing (1) produces

    0 -> DC_M -> DH_M --p_M--> DM -> 0.                    (5)

Its middle term belongs to S. For every Z in S and every r>0,

    Ext_Aop^r(Z,DC_M) ~= D Tor_r^A(Z,C_M)
                      ~= Ext_A^r(C_M,DZ) = 0.              (6)

Thus (5) is a special right S-approximation, tested against
all modules in S: every map Z->DM with Z in S lifts to DH_M.
Moreover DH_M and DC_M are pure-injective. Indeed, Hom into
a k-dual is the k-dual of a tensor functor, which is exact
on pure short exact sequences. Pure-injectivity here does
not assert finite-dimensionality or projectivity.

## 2. Finite factorization reflects across a pure embedding

We use an elementary finite-diagram observation. Suppose
j:H->H' is a pure monomorphism, M and F are finite, a:M->F
is monic, and maps eta:M->H and b:F->H' satisfy

    b a = j eta.

Then eta factors through the same finite module F with maps
landing in H. To see this, let q:F->F/a(M) and pi:H'->H'/H
be the quotient maps. The composite pi b descends to
c:F/a(M)->H'/H. Purity and finite presentation of F/a(M)
give a lift l:F/a(M)->H' of c. The map b-lq lands in H and
still agrees with j eta on a(M). It supplies the required
factorization through F. No splitting of j is required.

For every module H, evaluation delta_H:H->DDH is pure. One
direct verification is that D(delta_H) is split surjective,
with section delta_(DH). Tensor-Hom adjunction and faithfulness
of D then show that X tensor delta_H is injective for every
right module X, which is the purity criterion.

Consequently the two finite-factorization conditions

    eta_M factors through a finite Y in P,
    p_M factors through a finite Z in S                    (7)

are equivalent. The forward implication follows by dualizing.
For the reverse, write p_M=v u with DH_M->Z->DM and Z finite
in S. The map v is surjective because p_M is, so Dv is a
monomorphism M=DDM->DZ. Naturality of evaluation gives

    (Du)(Dv) = delta_(H_M) eta_M.

Apply the preceding observation to delta_(H_M) and F=DZ.
By (4), F is a finite member of P, and the factorization
reflects from DDH_M back to H_M.

Combining (7) with Claim 9 gives the exact criterion

    p_M factors through a finite module in S
      iff Ext_A^r(W,M)=0 for all sufficiently large r.       (8)

The maps in (7)--(8) are ordinary module maps. No continuity
assumption on a map out of the inverse limit DH_M is needed;
the purity argument is what justifies this point.

In particular, put R=A/rad A. In a hypothetical Tachikawa
counterexample, (5) for M=R is a special S-precover of DR
with pure-injective middle term, but its map cannot factor
through any finite module in S. There can therefore be no
finite S-precover of DR when precovers are tested against
all, possibly infinite, members of S. This conclusion does
not replace that test class by its finite members.

## 3. What the covering theorem actually supplies

Henrik Holm and Peter Jorgensen, *Cotorsion pairs induced by
duality pairs*, [arXiv:0905.0776v1](https://arxiv.org/abs/0905.0776v1),
proves that the left class of a coproduct-closed duality pair
is covering; product closure gives preenveloping. If the left
class also contains the regular module and is extension-closed,
it is the left class of a perfect cotorsion pair. These are
statements in the category of all modules. They do not assert
finite covers of finite modules or heredity of the cotorsion pair.

The exact convention is character duality X^+=Hom_Z(X,Q/Z),
not just k-duality. The needed match can nevertheless be
checked directly. Since W has a resolution by finite projectives,

    Ext_A^r(W,Y)^+ ~= Tor_r^A(Y^+,W),
    Tor_r^A(Z,W)^+ ~= Ext_A^r(W,Z^+).

Together with (2), these make (P,S) and (S,P) duality pairs
in the source's precise sense. Both classes are closed under
products and coproducts: compute Ext from W, or Tor with W,
using its finite projective terms and exactness of products,
coproducts, and character duality as appropriate. They are
extension-closed. The class S always contains the right
regular module, and P contains the left regular module by
the Tachikawa hypothesis. The source theorem therefore yields
perfect cotorsion pairs

    (P, P^perp_1) in A-Mod,
    (S, S^perp_1) in Mod-A.                                (9)

The subscript 1 is essential: these right classes are defined
by first Ext. In particular, one must not silently replace
P^perp_1 by the all-degree perpendicular.
The second pair is hereditary because S is resolving: its
all-degree orthogonality follows by shifting to syzygies in S.
This does not give heredity of the first pair.

Source verification: the official arXiv history checked on
2026-09-14 lists only v1. Its versioned source was fetched
with the repository helper. In
references/items/arxiv/0905.0776v1/source/arxiv-source.tex,
lines 469--481 identify the authors and title; lines 626--666
give the all-module conventions, covers, and first-Ext
cotorsion pairs; lines 771--793 define character-duality pairs
and perfection; lines 1044--1094 contain the stated theorem
and its proof. These portions were read. The proof invokes
the authors' earlier *Covers, precovers, and purity* for the
pure-quotient covering theorem; no stronger finite assertion
is imported from that citation. The general theorem has
proved/literature scope; its specialization above is proved/agent.

## 4. The exact higher-Ext defect of a P-precover

The existence in (9) suggests using a cover of R instead of
the embedding eta_R. It has an explicit limitation. Let
f:X->R be any P-precover with X in P. It is onto because
A belongs to P. Write K=ker f. Since W belongs to P by
injectivity, Hom_A(W,f) is surjective. The long exact
sequence gives

    Ext_A^1(W,K)=0,
    Ext_A^r(W,K) ~= Ext_A^(r-1)(W,R) for every r>=2.        (10)

Thus in a hypothetical counterexample the kernel has first
Ext zero and every higher Ext from W nonzero. In particular
it does not belong to P. Existence of a cover has not supplied
an all-degree resolution inside P.

For completeness, the first pair in (9) is hereditary exactly
when A is self-injective under the Tachikawa hypothesis.
If it is hereditary, its left class P is resolving. Since
W and its projective cover belong to P, so does Omega W.
Then Ext_A^1(W,Omega W)=0 splits that projective cover,
making W projective. Conversely self-injectivity makes
P=A-Mod, and the pair is (A-Mod,Inj A), which is hereditary.

Its degree-one core does not repair this failure. Indeed,

    P intersect P^perp_1 = Inj A.

For X in the intersection, embed X in an injective I.
The quotient belongs to P because P is coresolving, and
the sequence splits by first-Ext orthogonality of X. The
reverse inclusion is immediate. Knowing this core identifies
relative injectives, not all of P, and does not establish
the missing resolving property.

## Canonical implications

Claim 9's finite-factorization test survives dualization even
for ordinary, not necessarily continuous, maps. The special
right approximation has a pure-injective middle term, but
finite factorization of its map to D(A/rad A) is still equivalent
to the required self-injectivity. General covering theorems
do apply; they do not settle this finite-factorization issue.
The alternative P-cover construction stops at the explicit
degree-two defect (10), and making its cotorsion pair hereditary
would already require the conclusion.

No finite-factorization theorem or universal Tachikawa proof
has been obtained. No novelty claim, computation engine,
data files, or manuscript edits are involved.
