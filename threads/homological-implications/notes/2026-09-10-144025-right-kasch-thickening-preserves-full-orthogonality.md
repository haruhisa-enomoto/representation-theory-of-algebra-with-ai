# Full regular orthogonality inside a right-Kasch square-zero extension

Date: 2026-09-10T14:40:25+09:00
Agent: /root/fresh_nakayama_route; canonical integration and proof check /root; independent audit /root/fresh_arc_route
Status: proved/agent
Scope: every field, finite-dimensional algebras, and hypothetical full Strong Nakayama witnesses

## 1. Construction and conclusions

Let B be a nonzero finite-dimensional k-algebra, d=dim_k B, and define
the B-bimodule and split square-zero extension

    W=B tensor_k DB,
    b (x tensor phi) b'=(bx) tensor (phi b'),
    A=B semidirect W,
    (b,w)(b',w')=(bb',bw'+wb').                              (1)

Here (phi b')(x)=phi(b'x) is the usual right B-action on DB.
Thus dim A=d+d^2, W^2=0, and A/W=B. No grading, self-injectivity,
finite projective dimension, or split-simple hypothesis is imposed.

Suppose a finite nonzero left B-module M satisfies the full
regular-orthogonality condition

    RHom_B(M,B)=0,
    equivalently Ext_B^q(M,B)=0 for every q>=0.                (2)

Then its inflation iM along A->B is another full left SNC witness:

    RHom_A(iM,A)=0.                                         (3)

Put C=thick_(D^b(B-mod))(M). Derived induction
F=A tensor_B^L - is fully faithful on C, its image is exactly
thick_(D^b(A-mod))(iM), and it agrees there with inflation. In particular,

    thick_A(iM) intersect A-mod
       = i(thick_B(M) intersect B-mod).                     (4)

Every ordinary module in (4) is annihilated by the nonzero ideal W.
Hence none is faithful over A. This includes every finite extension
built from M, and every other construction which remains in its thick
subcategory and returns an ordinary module. The result does not assume
self-orthogonality of M, and it keeps all regular Ext vanishings.

Independently of (2), the algebra A is right Kasch: every simple right
A-module embeds in A_A. In fact

    soc(A_A)=B tensor_k D(B/J_B),
    soc(_A A)=soc(_B B) tensor_k DB.                         (5)

Thus A is left Kasch exactly when B is left Kasch. The right SNC
statement for A holds already in degree zero, while (2) would make
its left SNC statement fail. Its left little finitistic dimension is
zero, by the last-differential argument in Section 4.

Consequently, over any fixed field, universal left SNC is equivalent
to left SNC restricted to right-Kasch finite-dimensional algebras.
The same universal reduction holds for GNC, by taking M simple.
Moreover, for each of SNC and GNC, its universal validity over a fixed
field is equivalent to its left and right versions having the same
truth value for every finite-dimensional algebra over that field.
These are equivalent-strength reductions, not proofs of the remaining
one-sided class or of the asserted side symmetry.

## 2. Both required vanishing identities are canonical

Choose a bounded-above left B-projective resolution P of M with finite
terms. The finite-dimensional tensor-dual identity gives

    DB tensor_B P = D Hom_B(P,B),                            (6)

with the usual reversal of cohomological degrees and compatible signs.
The right side is acyclic by (2), including its degree-zero cohomology.
Therefore

    W tensor_B^L M
       =B tensor_k (DB tensor_B^L M)=0.                      (7)

The first B-factor supplies the left B-action on W; no projectivity of
DB as a right B-module is assumed. In particular (7) proves both the
ordinary tensor vanishing and every higher Tor vanishing required by
the actual derived induction.

As a left B-module W is B tensor_k DB. The same finite-term resolution
and finite-dimensionality of DB give

    RHom_B(M,W)=RHom_B(M,B) tensor_k DB=0.                    (8)

Thus the two needed facts follow separately from the full regular
target. Neither is inferred merely from annihilator faithfulness or
from stability of Tor-acyclicity under ordinary tensor products.

The map induced by the augmentation A->B,

    A tensor_B^L M -> iM,

is an isomorphism in D(A-Mod): after restriction to B its cone is the
acyclic summand W tensor_B^L M in A_B=B_B direct_sum W_B. Induction-
restriction adjunction now proves

    RHom_A(iM,A)
       =RHom_B(M,Res_B A)
       =RHom_B(M,B direct_sum W)=0,                         (9)

which is (3). The action on the actual target A is retained; acyclicity
of the underlying complex implies its vanishing also with the target
right A-action.

## 3. The entire thick subcategory still ignores W

The class of objects X with RHom_B(X,B)=0 is thick. Thus every X in C
satisfies the analogues of (7) and (8). The same augmentation identifies

    F(X)=A tensor_B^L X = iX.                               (10)

Although derived induction need not carry every bounded B-complex to
a bounded A-complex, it does so on C: (10) supplies a bounded complex
with finite cohomology. Equivalently, this follows from its exactness
and preservation of finite sums, shifts, cones and retracts starting
at M.

The adjunction unit X->Res_B F(X) is an isomorphism for X in C.
Consequently, for X,Y in C,

    Hom_(D(A))(F(X),F(Y))
       =Hom_(D(B))(X,Res_B F(Y))
       =Hom_(D(B))(X,Y),                                   (11)

and the same holds for every shift. Thus F is fully faithful.

Its essential image is closed under retracts. An idempotent on F(X)
lifts by (11) to one on X; it splits in the thick subcategory C of the
idempotent-complete finite bounded derived category. The lifted summand
maps to the required summand of F(X). The image is therefore thick,
contains iM, and consists of objects obtained from iM by precisely
these operations. It is exactly thick_A(iM).

Finally suppose an ordinary A-module N belongs to this image, so
N=F(X)=iX for some X in C. Inflation is exact and faithful, hence X
has cohomology only in degree zero. It is isomorphic in D(B) to
H^0 X, which consequently belongs to C, and N=i(H^0 X). This proves
(4), as well as the claimed annihilation by W.

This is a genuine conditional obstruction to a proposed universal
faithfulization inside thick(M): from any SNC witness one obtains a
new finite-dimensional algebra and witness for which that operation
cannot work. It is not a counterexample to SNC, nor does it show that
every possible SNC witness has this property.

## 4. Exact one-sided socles

The radical of A is J_A=J_B direct_sum W. Both outside B-actions on
W are faithful: left faithfulness follows from the regular first
factor, and right faithfulness follows from the faithful right
cogenerator DB.

If (b,w) lies in soc(A_A), multiplication by every (0,w') gives
b w'=0. Left faithfulness forces b=0. The remaining condition is
w J_B=0, since W^2=0. Hence

    soc(A_A)=B tensor_k soc((DB)_B)
            =B tensor_k D(B/J_B).

The dual of the semisimple left regular B/J_B contains every right
simple type, including in the nonsplit and nonbasic cases. Since the
simple A-modules are precisely the inflated simple B-modules, A is
right Kasch.

The analogous left-socle argument starts from w' b=0 for every w',
so right faithfulness forces b=0. Its remaining condition is J_B w=0,
giving the second equality in (5). The support of the left socle is
therefore unchanged from that of _B B. This proves the exact left-
Kasch assertion and does not imply left Kasch or self-injectivity
without those additional hypotheses.

For any nonzero finite right A-module X, choose a simple quotient S
and an embedding S->A_A. Their composite is nonzero, so
Hom_(Aop)(X,A)!=0. Thus right SNC for A holds without invoking any
positive Ext group. If (2) holds, B cannot be left Kasch, and (5)
shows that A is not left Kasch either.

There is a further elementary side distinction. Every finite left
A-module of finite projective dimension is projective, so the left
little finitistic dimension of A is zero. If a minimal finite left
projective resolution had positive length, take a nonzero summand
A e_i of its final term. Right Kasch supplies a nonzero element
x in A e_i with x J_A=0: use the component supported at e_i of an
embedded right simple of that type. Every entry of the final minimal
differential lies in J_A. Evaluating that differential on x in the
chosen source summand therefore gives zero, contradicting its
injectivity. This reasoning is valid for primitive representatives
also in the nonsplit case.

This does not prove left SNC. Its usual finitistic-dimension sufficient
condition is finiteness of the opposite, right little finitistic
dimension, which a left SNC witness would force to be infinite.
The last-differential argument was independently checked in the delta audit.

## 5. Universal scope and the precise residual problem

If left SNC holds for all right-Kasch finite-dimensional k-algebras,
then it holds for every finite-dimensional k-algebra B: a witness
violating it for B would give the witness (3) for the right-Kasch A.
The converse is immediate by restricting a universal assertion to a
subclass. If the starting M is simple, inflation remains simple, so
the same proof gives the stated universal GNC reduction.

The exact logical consequence for side symmetry is as follows. Fix k
and write SNC_L(C) and SNC_R(C) for the corresponding assertions for
one finite-dimensional k-algebra C. Then the following statements
are equivalent:

1. SNC_L(C) holds for every finite-dimensional k-algebra C.
2. For every finite-dimensional k-algebra C,
   SNC_L(C) holds if and only if SNC_R(C) holds.

For (1) implies (2), apply (1) to C and C^op: both sides are true.
For the converse, if (1) fails, take a left witness M over B. The
constructed right-Kasch A has SNC_R(A) true in degree zero but
SNC_L(A) false by (3), contradicting (2).

Precisely the same equivalence holds with GNC in place of SNC.
A failure of universal left GNC has a simple witness M over some B;
inflation preserves simplicity, so the constructed A has right GNC
true in degree zero and left GNC false.

The symmetry statements above quantify over all algebras over the
fixed field. No assertion about side symmetry for a single prescribed
algebra is equated with the universal conjecture. Nor has such a side
switch been proved: the construction demonstrates that establishing
it uniformly would already resolve the corresponding conjecture.

There is also no obstruction here to first minimizing the dimension
of the counterexample algebra and then trying to remove an annihilator.
Our A is larger than its original B, and the original witness over B
is retained. The full derived quotient dual of A/W=B is still the
one required for arbitrary annihilator descent. No claim that it can
be truncated or replaced by B is needed for (9): the proof uses the
actual induction and adjunction maps.

The new result therefore rules out a universal reduction to a faithful
module by finite thick-subcategory operations inside the fixed enlarged
algebra, while supplying an exact all-algebras reduction to a one-sided
Kasch class. It does not extract a simple or brick witness from an
arbitrary module, settle the minimal-algebra case, or resolve SNC/GNC.

## Evidence and scope

The proof was constructed by /root/fresh_nakayama_route. The lead checked
the actual induction, adjunction, socle actions and universal quantifiers;
/root/fresh_arc_route independently audited the whole argument and the
last-differential and side-symmetry additions. The opposite finitistic-
dimension consequence of the Kasch condition is also recorded in
[gorenstein-symmetry-proof claim 71](../../gorenstein-symmetry-proof/CLAIMS.md).
No publication-novelty assertion is made. The construction needs no
computational evidence and supplies no actual Strong Nakayama witness.

## Literature boundary

A bounded source check by /root/fresh_nakayama_route did not locate the
exact square-zero construction or the SNC/GNC equivalences proved here.
It did identify close antecedents, so no publication novelty is certified.

- Charley Cummings, *Left-right symmetry of finite finitistic dimension*,
  [arXiv:2211.04394v1](https://arxiv.org/abs/2211.04394v1), proves the
  analogous equivalence for universal FDC using an asymmetric triangular
  cover. Exact source: `references/items/arxiv/2211.04394v1/source/content_files/intro.tex`,
  lines 9–20; `content_files/construction.tex`, lines 3–19. The checked
  cover is defined for basic algebras over an algebraically closed field.
- Henning Krause, *On the symmetry of the finitistic dimension*,
  [arXiv:2211.05519v2](https://arxiv.org/abs/2211.05519v2), constructs
  right-Kasch triangular covers over arbitrary rings, increasing right
  finitistic dimension and making left finitistic dimension zero.
  Exact source: `references/items/arxiv/2211.05519v2/source/arxiv-source.tex`,
  lines 340–443. Its semilocal cover is Morita equivalent to
  [[B,0],[B/J_B,(B/J_B) semidirect (B/J_B)]], lines 447–477.
  This differs from the present same-simple-type square-zero extension.
- Robert R. Colby and Kent R. Fuller, *A note on the Nakayama conjectures*,
  Tsukuba Journal of Mathematics 14(2) (1990), 343–352,
  [official source](https://tsukuba.repo.nii.ac.jp/record/15726/files/8.pdf),
  printed p.347 immediately before Proposition 4, explicitly raises GNC
  side symmetry. This historical passage was checked against the source
  image. Reusable text: `references/derived/text/colby-fuller-nakayama-1990.txt`,
  lines 770–807. It does not certify the question's current status.

The classical Kasch consequence should not be attributed as new: Krause's
lemma at lines 411–428 credits earlier work of Bass and Krause. The
checked Cummings and Krause statements concern FDC and injective generation;
they do not state the full regular-orthogonality transport proved here.
The search did not exhaust forward citations or every published version.

## Canonical implications

For any fixed field, proving left Strong Nakayama on right-Kasch algebras
would prove it for every finite-dimensional algebra. The same reduction
holds for Generalized Nakayama. Uniform left-right symmetry of either
conjecture is equivalent in strength to its universal validity. These
reductions do not resolve either conjecture or increase the classical
campaign's resolution count.
