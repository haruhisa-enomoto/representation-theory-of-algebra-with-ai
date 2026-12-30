# A simple reflection that preserves finite-size uniqueness

Date: 2026-10-26T00:56:20+09:00
Agent: /root
Status: proved/agent, using the literature Auslander–Reiten formula and
BB-tilting criterion; not independently audited or owner-checked

Let A be a basic finite-dimensional algebra over an algebraically closed
field k of arbitrary characteristic. Use finite left modules. Let S=S_i
be a noninjective ordinary simple satisfying

    id_A S=1,             Ext_A^1(S,S)=0.                (1)

Put e=1-e_i, C=eAe, T=tau_A^{-1}S and R=eT. The algebra

    Gamma = [ C  R ]                                    (2)
            [ 0  k ]

has the same number n of simple classes as A. Write S_* for its new
source simple. There is a k-linear equivalence, preserving ordinary Hom,

    {B in mod A : Hom_A(B,S)=0}
       -> {M in mod Gamma : Hom_Gamma(S_*,M)=0},          (3)

given by Hom_A(Ae direct-sum T,-). In particular,

    U(A) implies U(Gamma).                              (4)

If S occurs in soc(_A A), the self-extension condition in (1) follows
from id_A S=1. In a minimal counterexample to finite-size uniqueness,
such an S therefore gives a brick-infinite Gamma satisfying U, with
brick-finite proper corner C. In that application (2) is also the
endomorphism algebra of a classical BB-tilting module.

This is a conditional reduction to a one-point extension. It neither
reduces n nor establishes brick-finiteness of an arbitrary one-point
extension of a brick-finite algebra. Existence of an S satisfying (1)
in the regular socle of a minimal counterexample is not proved.

## 1. Auslander–Reiten duality has no projective quotient here

A minimal injective resolution of S has the form

    0 -> S -> I_i -> I_1 -> 0.

Applying the inverse Nakayama equivalence to its injective terms gives
a minimal projective presentation

    nu^{-1} I_i -> nu^{-1} I_1 -> T -> 0.

Dualizing the map between the two injectives shows

    Hom_A(T,A) = D coker(I_i -> I_1) = 0.                (5)

Thus every map from T factoring through a projective is zero.
The inverse Auslander–Reiten formula consequently gives natural
isomorphisms of ordinary vector spaces

    D Ext_A^1(X,S) = Hom_A(T,X)                          (6)

for every X. Equation (1) gives Hom_A(T,S)=0. Alternatively, if S
embeds in A, (5) gives that vanishing directly, and (6) then proves
Ext_A^1(S,S)=0.

The stable endomorphism ring of T is the costable endomorphism ring
of S. The latter is k, since S is simple and noninjective. Equation
(5) makes the stable endomorphism ring of T its ordinary one. Hence

    End_A(T)=k,          Hom_A(T,Ae)=0.                  (7)

It follows that Gamma=End_A(Ae direct-sum T)^op, with the block
description (2). The n summands are pairwise nonisomorphic: T is
indecomposable, and (5) excludes its being a summand of Ae.

## 2. The intermediate extension removes the simple boundary

Let c:mod C -> mod A be the intermediate extension across e. It is
fully faithful, and its essential image consists of the modules Q with

    Hom_A(S,Q)=Hom_A(Q,S)=0.                            (8)

This follows also from the image description
c(M)=im(Ae tensor_C M -> Hom_C(eA,M)); its image has no nonzero
submodule or quotient killed by e. A nonzero such submodule has an
S submodule, and a nonzero such quotient has an S quotient. See the
[corner comparison note](../../brick-conjectures/notes/2026-09-29-032206-corner-endomorphisms-and-top-socle-boundaries.md#the-intermediate-extension-and-the-two-discarded-pieces).

For B with Hom_A(B,S)=0, remove its entire S-isotypic socle:

    0 -> S^m -> B -> Q -> 0.

Then Hom_A(Q,S)=0. The long exact Hom_A(S,-) sequence, together with
Ext_A^1(S,S)=0 and the definition of S^m, gives Hom_A(S,Q)=0.
Consequently Q=c(eB).

The same argument applies to T, since Hom_A(T,S)=0. Thus
T/soc_S T=c(R), where soc_S means the full S-isotypic socle. For
Q=c(M), every map T -> Q kills soc_S T. Full faithfulness of c
and (6) therefore identify, naturally in M,

    H(Q):=D Ext_A^1(Q,S)
        =Hom_A(T,Q)=Hom_C(R,M).                        (9)

This is an isomorphism, not a representable cover with choices of lifts.
It is the additional property absent from the general framing model
in Claim 157.

## 3. Every injective framing reconstructs a module

For Q=c(M), take its universal extension

    0 -> S tensor_k H(Q) -> Z(Q) -> Q -> 0.             (10)

Its connecting map Hom_A(S tensor H(Q),S) -> Ext_A^1(Q,S) is an
isomorphism, so Hom_A(Z(Q),S)=0. Since Hom_A(S,Q)=0, the kernel
in (10) is the entire S-isotypic socle of Z(Q).

Let N be any vector subspace of H(Q) and set

    B_N=Z(Q)/(S tensor_k N).                           (11)

The vanishing Ext_A^1(S,S)=0 implies

    soc_S B_N=S tensor_k (H(Q)/N).                     (12)

Indeed apply Hom_A(S,-) to the quotient sequence in (11); its
connecting Ext group is zero. Also Hom_A(B_N,S)=0, because B_N
is a quotient of Z(Q).

Conversely every B with Hom_A(B,S)=0 is obtained this way. Its
extension by soc_S B determines an injection k^m -> Ext_A^1(Q,S).
Dualizing specifies a quotient H(Q) -> k^m and its kernel N;
pushing out (10) yields B. The long exact sequence also identifies

    N=D Ext_A^1(B,S)=Hom_A(T,B).                        (13)

Maps between universal extensions lift uniquely from maps on Q,
since Hom_A(Q,S)=0. Conversely they descend to Q because the
kernel in (10) is the full S-isotypic socle. For the quotients (11),
the same argument as in the
[full-socle completion](2026-10-25-233912-full-socle-completions-and-ordinary-grassmannian-fibres.md#4-ordinary-grassmannians-and-scalar-stabilizers)
gives

    Hom_A(B_N,B_N')
      = {f in Hom_C(M,M') : Hom_C(R,f)(N) subset N'}.    (14)

For clarity, a map B_N -> B_N' preserves (12), hence descends to a
map Q -> Q'. Its composite with Z(Q) agrees with the universal lift
followed by Z(Q') -> B_N': their difference has image in soc_S B_N',
and Hom_A(Z(Q),S)=0 kills that difference. This proves (14), including
uniqueness and compatibility with composition.

A left Gamma-module is a triple (M,V,alpha), where

    alpha:V -> Hom_C(R,M).

The condition Hom_Gamma(S_*,(M,V,alpha))=0 is precisely injectivity
of alpha. Identifying V with its image N gives exactly the objects
and morphisms in (11)--(14). Under (13) the functor is
Hom_A(Ae direct-sum T,-), with framing induced by composition.
This proves (3). The argument uses only ordinary Hom equivalence;
it does not require exactness of the intermediate extension c.

Every Gamma-brick other than S_* has injective alpha. If ker alpha
is nonzero, it gives an S_* submodule; the nonzero new-vertex space
also gives an S_* quotient. Their composite is a nonzero endomorphism
with image S_*, contradicting brickness unless the module is S_*.
Thus (3) gives a bijection between the bricks in its left-hand category
and all Gamma-bricks other than S_*.

## 4. Transfer of uniqueness

Assume U(A), and take an n-element Gamma-semibrick E.

If S_* is absent, all members lie in the right-hand category of (3).
Their inverse images form an n-element A-semibrick in Hom_A(-,S)=0.
It cannot be the ordinary simple set, which contains S. This
contradicts U(A).

If S_* belongs to E, every other member (M,V,alpha) has V=0:
Hom_Gamma((M,V,alpha),S_*)=D V. The remaining n-1 members therefore
form an (n-1)-element C-semibrick. Corner descent, Claim 58, gives
U(C), so they are exactly the ordinary C-simples. E is the ordinary
Gamma-simple set. This proves (4).

## 5. Dimensions, tilting, and the minimal-counterexample application

Put t_j=dim Ext_A^1(S_j,S), so t_i=0, and write d_j=dim e_j B.
The minimal injective resolution has I_1=direct-sum_j I_j^{t_j}.
For B in the left-hand category of (3), applying Hom_A(B,-) gives

    dim Hom_A(T,B)=dim Ext_A^1(B,S)
                 =sum_(j != i) t_j d_j-d_i.            (15)

The old-vertex dimensions of its image are d_j, j!=i. Thus the
dimension transformation is integral and invertible, replacing d_i
by the right side of (15). In the socle-completion notation, this
new dimension is the isotypic defect h-m.

If Hom_A(DA,S)=0 as well, Ae direct-sum T is the classical
BB-tilting module at S. One can see the projective-dimension condition
directly: the kernel of nu^{-1}I_i -> nu^{-1}I_1 is Hom_A(DA,S),
so T has projective dimension at most one. The self-extension
vanishing for S is the other BB condition. Hence (2) is derived
equivalent to A in this case. This identification is additional
information; derived equivalence is not used to infer U.

Now suppose A is a minimal counterexample under the reductions of
Claim 58, and S occurs in soc(_A A) with id_A S<=1. Claim 152 gives
Hom_A(DA,A)=0, so S cannot be injective and Hom_A(DA,S)=0. Section 1
gives Ext_A^1(S,S)=0. The corner C is brick-finite.

Every faithful B has S in its socle: a faithful finite module admits
an injection A -> B^r, and S embeds in A. For a faithful nonsimple
brick this forces Hom_A(B,S)=0. All but finitely many A-bricks are
faithful, so (3) transfers infinitely many distinct bricks to Gamma.
By (4), U(Gamma) holds. Its brick-infinitude is therefore inherited,
not inferred from a numerical parameter count.

The two unresolved steps are distinct. No argument here forces a
regular-socle simple to have injective dimension at most one. Even
when it does, U(Gamma) has not been shown to imply brick-finiteness
for arbitrary C and R in (2). In particular, brick-finiteness of C
does not furnish a finite list of all indecomposable C-modules that
can occur in these framings.

## Source locators and scope

- Adachi–Iyama–Reiten, *tau-tilting theory*,
  [arXiv:1210.1036v4](https://arxiv.org/abs/1210.1036v4), local
  `source/TAUTILTING5.tex`, lines 430--454: Nakayama equivalence,
  transpose, stable/costable translation and functorial AR duality.
  The source's left-module convention is at lines 153--156.
- Xiao-Wu Chen, *The Auslander bijections and universal extensions*,
  [arXiv:1312.6560v2](https://arxiv.org/abs/1312.6560v2), local
  `source/arxiv-source.tex`, lines 410--444, especially equation
  `equ:AR2`: the inverse formula, with projectively trivial maps
  quotiented out. In module categories these are maps through
  projectives; (5) eliminates them here.
- Sefi Ladkani, *Perverse equivalences, BB-tilting, mutations and
  applications*, [arXiv:1001.4765v1](https://arxiv.org/abs/1001.4765v1),
  local `source/arxiv-source.tex`, lines 248--289: right-module
  convention, the loopless hypothesis, and the BB-tilting criterion
  Hom(DA,S)=0 and Ext^1(S,S)=0. Apply it to A^op to obtain the
  stated left-module version. Only this standard criterion is used
  from that source; (3)--(4) are the constructing agent's argument.

## Canonical implications

This supplies an ordinary-algebra reflection preserving U under (1),
and transfers a hypothetical minimal counterexample having such a socle
simple to a one-point extension of a brick-finite proper corner. It
complements Claim 138's projective-bimodule reflection and Claim 157's
representable-cover construction. It does not remove either of the two
gaps stated above and does not settle finite-size uniqueness.
